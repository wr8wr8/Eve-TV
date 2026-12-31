"""EVE TV voice search. Only fixed browser arguments and HTTPS catalogue URLs."""
import base64,concurrent.futures as cf,html,ipaddress,re,socket,subprocess as sp,threading,time
from urllib.parse import urlsplit,urljoin,quote,parse_qs
import requests

SEEDS=('lordfilm-win.biz','lordfilm.vc')
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'
def words(s):
    return ' '.join(re.findall(r'[а-яa-z0-9]+',html.unescape(s).lower().replace('ё','е')))
def parse(text):
    if not isinstance(text,str) or len(text)>180:raise ValueError()
    s=words(text)
    s=re.sub(r'\b(?:на )?(?:лорд ?фильм[ае]?|lord ?film|онлайн|бесплатно|пожалуйста|в хорошем качестве|на весь экран)\b',' ',s)
    s=words(s)
    year=re.search(r'\b(?:19|20)\d\d\b',s)
    yr=year[0] if year and year.start()>0 and re.sub(r'\b(?:фильм|сериал|посмотреть|включи|хочу|смотреть|я)\b','',s[:year.start()]).strip() else ''
    series=re.search(r'\b(?:сериал[аы]?|сезон\w*|сери[яюи])\b',s)
    kind='сериал' if series else 'фильм' if re.search(r'\b(?:фильм[аы]?|кино|мультфильм)\b',s) else ''
    s=re.sub(r'\b(?:(?:\d+|перв\w*|втор\w*|трет\w*) )?(?:сезон\w*|сери[яюи])(?: \d+)?\b',' ',s)
    if yr:s=re.sub(r'\b'+yr+r'(?: год[ау]?)?\b',' ',s)
    s=words(s)
    prefix=r'^(?:ну|эй|давай|мне|нам|я хочу|я бы хотел[аи]?|хочу|хотел[аи]? бы|можешь|включи(?:ть)?|вруби|воспроизведи|поставь|поставить|запусти(?:ть)?|покажи|найди|найти|открой|посмотреть|смотреть|посмотри|посмотрим|глянуть|сериал[аы]?|фильм[аы]?|кино|мультфильм|под названием)(?: |$)'
    while re.match(prefix,s):s=re.sub(prefix,'',s)
    s=re.sub(r' (?:сериал|фильм|кино|смотреть|посмотреть)$','',s)
    s=re.sub(r'\bгарри поттера\b','гарри поттер',s)
    s=re.sub(r'\bвластелина колец\b','властелин колец',s)
    if not s:raise ValueError()
    return s,kind,yr

def domain(host):
    return bool(re.fullmatch(r'(?:[a-z0-9-]+\.){0,2}lord-?film[a-z0-9-]*\.[a-z]{2,18}',host or ''))
def fetch(url):
    u=urlsplit(url)
    if u.scheme!='https' or u.netloc!=u.hostname or not (domain(u.hostname) or u.hostname=='www.bing.com'):return ''
    try:
        if any(not ipaddress.ip_address(a[4][0]).is_global for a in socket.getaddrinfo(u.hostname,443)):return ''
        with requests.get(url,headers={'User-Agent':UA},timeout=(4,6),allow_redirects=False,stream=True) as r:
            if r.status_code!=200 or 'text/html' not in r.headers.get('Content-Type',''):return ''
            data=bytearray()
            for chunk in r.iter_content(16384):
                data.extend(chunk)
                if len(data)>950000:return ''
            return data.decode('utf-8','replace')
    except (OSError,ValueError,requests.RequestException):return ''
def discover():
    page=fetch('https://www.bing.com/search?q='+quote('lordfilm смотреть фильмы сериалы онлайн'))
    for link in re.findall(r'<h2[^>]*>\s*<a [^>]*href="([^"]+)"',page,re.I):
        try:
            u=urlsplit(html.unescape(link))
            if u.hostname=='www.bing.com':
                encoded=parse_qs(u.query).get('u',[''])[0]
                if not encoded.startswith('a1'):continue
                u=urlsplit(base64.urlsafe_b64decode(encoded[2:]+'===').decode())
            if u.scheme=='https' and domain(u.netloc):yield u.netloc
        except ValueError:continue
def catalogue(host,query):
    title,kind,year=query
    url='https://'+host+'/index.php?do=search&subaction=search&story='+quote(title)
    page=fetch(url)
    if not re.search(r'лордфильм|lordfilm',page,re.I) or 'name="story"' not in page:return None
    candidates=[]
    for href,body in re.findall(r'<a\b[^>]*?href="([^"]+)"[^>]*>(.*?)</a>',page,re.S|re.I):
        dest=urljoin(url,href)
        if not re.fullmatch('https://'+re.escape(host)+r'/[a-zA-Z0-9_/-]*\d+-[a-zA-Z0-9_-]+\.html',dest):continue
        labels=re.findall(r'alt="([^"]+)"',body)+[re.sub('<[^>]*>',' ',body)]
        if any(words(label)==title or words(label).startswith(title+' ') for label in labels):
            candidates.append((not any(words(l)==title for l in labels),dest))
    good=[]
    for partial,dest in sorted(set(candidates))[:3]:
        if partial:continue
        if year and re.search(r'-\d{4}\.html$',dest) and not dest.endswith('-'+year+'.html'):continue
        detail=fetch(dest)
        header=' '.join(re.findall(r'<(?:title|h1)\b[^>]*>(.*?)</(?:title|h1)>',detail,re.S|re.I))
        if not header or not re.search('player|iframe',detail,re.I):continue
        if not words(header).startswith(title+' '):continue
        if not re.search(r'смотр|онлайн|фильм|сериал',header,re.I):continue
        if year and year not in words(header).split():continue
        is_series=bool(re.search(r'\b(?:сериал\w*|сезон\w*|серии)\b',header,re.I))
        if kind and is_series!=(kind=='сериал'):continue
        good.append(dest)
    return (good[0] if len(set(good))==1 else None,url,bool(candidates))
def resolve(query):
    pool=cf.ThreadPoolExecutor(4)
    fallback=None
    try:
        def search(hosts,limit):
            nonlocal fallback
            jobs=[pool.submit(catalogue,h,query) for h in hosts]
            try:
                for job in cf.as_completed(jobs,timeout=limit):
                    try:result=job.result()
                    except Exception:continue
                    if not result:continue
                    match,url,has_titles=result
                    if match:return match
                    if has_titles and not fallback:fallback=url
            except cf.TimeoutError:pass
        found=search(SEEDS,14)
        if found:return found
        if not fallback:
            others=[h for h in dict.fromkeys(discover()) if h not in SEEDS][:3]
            if others:
                # Unknown mirrors need user review, never open one automatically.
                found=search(others,10)
                if found or fallback:
                    return 'https://www.google.com/search?q='+quote(' '.join(query)+' site:'+urlsplit(found or fallback).hostname)
        return fallback or 'https://www.google.com/search?q='+quote(' '.join(query)+' lordfilm')
    finally:pool.shutdown(wait=False,cancel_futures=True)

def show(url):
    from player import open_movie
    try:
        if open_movie(url):return
    except (OSError,RuntimeError,TimeoutError,EOFError,IndexError):
        pass
    from app_windows import launch
    return launch('brave',url)

guard=threading.Lock()
def start(value):
    query=parse(value)
    if not guard.acquire(False):raise ValueError()
    def work():
        try:show(resolve(query))
        finally:guard.release()
    threading.Thread(target=work,daemon=True).start()
