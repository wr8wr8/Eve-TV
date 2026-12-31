import os,json,time,subprocess as sp,select,tempfile,sys
from urllib.parse import urlsplit
class Browser:
 def __init__(self,dir,headless=True,muted=False):
  from pathlib import Path
  state=Path(dir)/'Local State'
  if not state.exists():state.write_text(json.dumps({'brave':{'p3a':{'enabled':False}}}))
  r,w=os.pipe(); a,b=os.pipe()
  self.w,self.r=w,a
  self.buf=b'';self.num=0
  args=['brave-browser','--remote-debugging-pipe','--user-data-dir='+str(dir),'--no-first-run','--no-default-browser-check','--disable-sync','--disable-background-networking','--class=EveCinema']+(['--headless=new','--window-size=1280,720'] if headless else ['--start-fullscreen'])+(['--mute-audio'] if muted or headless else [])+['about:blank']
  self.proc=sp.Popen(['bash','-c',f'exec 3<&{r} 4>&{b}; exec "$@"','eve',*args],pass_fds=(r,b),stdout=sp.DEVNULL,stderr=sp.DEVNULL)
  os.close(r);os.close(b)
  self.sessions={}
  for _ in range(25):
   pages=[x for x in self.targets() if x['type']=='page' and x['url']=='about:blank']
   if pages:break
   time.sleep(.2)
  self.main=pages[0]['targetId']
  self.page=self.attach(pages[0])
 def send(self,m,p=None,s=None):
  self.num+=1;packet=dict(id=self.num,method=m,params=p or {})
  if s:packet['sessionId']=s
  os.write(self.w,json.dumps(packet).encode()+b'\0')
  deadline=time.monotonic()+25
  while True:
   while b'\0' not in self.buf:
    if not select.select([self.r],[],[],max(0,deadline-time.monotonic()))[0]:raise TimeoutError(m)
    data=os.read(self.r,65536)
    if not data:raise EOFError(m)
    self.buf+=data
   line,self.buf=self.buf.split(b'\0',1);v=json.loads(line)
   if v.get('id')==self.num:
    if 'error' in v:raise RuntimeError(m,v['error']['message'][:100])
    return v['result']
 def targets(self):return self.send('Target.getTargets')['targetInfos']
 def attach(self,t):
  i=t['targetId']
  if i not in self.sessions:self.sessions[i]=self.send('Target.attachToTarget',{'targetId':i,'flatten':True})['sessionId']
  return self.sessions[i]
 def js(self,s,expr):
  x=self.send('Runtime.evaluate',dict(expression=expr,returnByValue=True,userGesture=True),s)
  if 'exceptionDetails' in x:raise ValueError(x['exceptionDetails']['text'])
  return x['result'].get('value')
 def navigate(self,url):
  self.send('Page.navigate',{'url':url},self.page)
 def close(self):
  try:self.send('Browser.close')
  except Exception:pass
  os.close(self.r);os.close(self.w)
  try:self.proc.wait(5)
  except sp.TimeoutExpired:self.proc.terminate()
