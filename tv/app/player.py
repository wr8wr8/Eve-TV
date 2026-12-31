"""One private Brave window for EVE TV playback. No debugging network listener."""
import re, subprocess, time
from pathlib import Path
from urllib.parse import urlsplit
from browser import Browser

HERE=Path(__file__).resolve().parent
EXPAND=(HERE/'expand.js').read_text()
PLAY=(HERE/'play.js').read_text()
ALLOWED=re.compile(r'https://(?:lordfilm-win\.biz|lordfilm\.vc)/[a-zA-Z0-9_/-]*\d+-[a-zA-Z0-9_-]+\.html')
FRAME='player.cdnvideohub.com'
current=None

def route(browser,url,verify=False):
    if not ALLOWED.fullmatch(url):raise ValueError('not a movie page')
    browser.send('Page.bringToFront',{},browser.page)
    browser.navigate(url)
    end=time.monotonic()+(115 if verify else 36)
    start=None
    previous=None
    while time.monotonic()<end:
        time.sleep(1)
        try:
            if browser.js(browser.page,'location.origin+location.pathname')!=url:continue
            if not browser.js(browser.page,EXPAND):continue
            frames=[x for x in browser.targets() if x['type']=='iframe'
                    and urlsplit(x['url']).netloc==FRAME and x['url'].startswith('https://')]
            if len(frames)!=1:continue
            info=browser.js(browser.attach(frames[0]),PLAY)
            if not info or not info['started']:continue
            if not verify:return True
            if not info['playing'] or (info['duration'] or 0)<180:continue
            if start is None:
                start=info['seconds']
                print('Main video started',info,flush=True)
            if (info['seconds']>start+1 and info['width']>=info['frameWidth']-2
                and info['height']>=info['frameHeight']-2):
                print('Main video progressing',info,flush=True)
                return True
        except (RuntimeError,ValueError):
            # A provider may replace its frame during initialization.
            continue
    return False

def open_movie(url):
    global current
    if not ALLOWED.fullmatch(url):return False
    if current:
        try:
            if current.proc.poll() is not None or not any(t['targetId']==current.main for t in current.targets()):
                current.close()
                current=None
        except (OSError,EOFError,TimeoutError,RuntimeError):
            current=None
    if current is None:
        profile=Path.home()/'.local/state/eve-tv/cinema-profile'
        profile.mkdir(mode=0o700,parents=True,exist_ok=True)
        current=Browser(profile,False)
    try:
        started=route(current,url)
    except (OSError,EOFError,TimeoutError,RuntimeError):
        started=False
    if not started:
        subprocess.run(['notify-send','EVE TV','Автозапуск недоступен. Проверьте плеер на странице.'],check=False)
    return True
