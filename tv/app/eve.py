"""eve TV receiver. Run as the X11 session user, never as root."""
import select,contextlib,hashlib,ipaddress,json,os,pathlib,re,secrets,socket,ssl,subprocess,sys,threading,time
from pathlib import Path
KEYS=dict(back='alt+Left',home='super+d',playpause='XF86AudioPlay',mute='XF86AudioMute',
          esc='Escape',tab='Tab',backspace='BackSpace',enter='Return',left='Left',right='Right',
          up='Up',down='Down',url='ctrl+l',newtab='ctrl+t',fullscreen='F11')
from app_windows import request
def run(*args,stdin=None):
    return subprocess.run(args,input=stdin,capture_output=True,text=True,timeout=5,check=True).stdout
def integer(n,lo,hi):
    if type(n)!=int or not lo<=n<=hi:raise ValueError()
    return n
class Backend:
    def __init__(self):
        self.lock=threading.RLock()
        self.pending=None
        self.state=dict(name='eve TV',power='on',volume=45,brightness=100)
        self.modes={}
        current=None
        self.output=None
        for line in run('xrandr','--query').splitlines():
            if not line.startswith(' '):
                if ' connected ' in line and re.search(r'\d+x\d+\+',line):
                    if self.modes:break
                    self.output=line.split()[0];current=True
                    geometry=re.search(r'(\d+x\d+)\+',line)[1]
                else:current=False
            elif current and re.match(r'\s+\d+x\d+\s',line):
                res,*rates=line.split()
                for r in rates:
                    hz=r.rstrip('*+')
                    if not re.fullmatch(r'[\d.]+',hz):continue
                    label=res.replace('x',' × ')+' · '+hz+' Гц'
                    self.modes[label]=(res,hz)
                    if '*' in r:self.state['mode']=label
        # After HDMI hotplug the current CRTC may no longer be in the EDID.
        # Keep pairing available, but don't offer a switch we cannot undo.
        if 'mode' not in self.state:
            self.modes.clear()
            self.state['mode']=geometry.replace('x',' × ') if self.output else 'Нет экрана'
        self.state['modes']=list(self.modes) or [self.state['mode']]
        try:self.read_volume()
        except (OSError,subprocess.SubprocessError,TypeError):pass
    def read_volume(self):
        self.state['volume']=min(100,int(re.search(r'(\d+)%',run('pactl','get-sink-volume','@DEFAULT_SINK@'))[1]))
    def switch(self,label):
        res,hz=self.modes[label]
        run('xrandr','--output',self.output,'--mode',res,'--rate',hz)
        self.state['mode']=label
    def revert(self):
        with self.lock:
            if self.pending:
                old,t=self.pending
                t.cancel();self.switch(old);self.pending=None
    def do(self,op,v):
        with self.lock:
            if op=='power':
                if v not in ('status','standby','on'):raise ValueError()
                if v!='status' and v!=self.state['power']:
                    self.revert()
                    if v=='standby':
                        self.muted='yes' in run('pactl','get-sink-mute','@DEFAULT_SINK@')
                        run('pactl','set-sink-mute','@DEFAULT_SINK@','1')
                        try:run('xset','dpms','force','off')
                        except Exception:
                            run('pactl','set-sink-mute','@DEFAULT_SINK@',str(int(self.muted)));raise
                    else:
                        run('xset','dpms','force','on')
                        run('pactl','set-sink-mute','@DEFAULT_SINK@',str(int(self.muted)))
                    self.state['power']=v
                return dict(power=self.state['power'])
            if self.state['power']!='on':raise ValueError()
            if op=='watch':
                import cinema
                cinema.start(v)
            elif op=='move':
                a,b=v
                run('xdotool','mousemove_relative','--',str(integer(a,-10000,10000)),str(integer(b,-10000,10000)))
            elif op=='scroll':
                n=integer(v,-100,100)
                if n:run('xdotool','click','--repeat',str(abs(n)),'--delay','5','5' if n>0 else '4')
            elif op=='click':run('xdotool','click',{'left':'1','right':'3'}[v])
            elif op=='key':
                if v=='home':run(str(Path.home()/'.local/bin/eve-tv'))
                elif v=='mute':run('pactl','set-sink-mute','@DEFAULT_SINK@','toggle')
                elif v=='playpause':run('playerctl','play-pause')
                else:run('xdotool','key','--clearmodifiers',KEYS[v])
            elif op=='text':
                if not isinstance(v,str) or not 0<len(v)<=2000:raise ValueError()
                subprocess.run(['xclip','-selection','clipboard','-in'],input=v.encode(),check=True,timeout=3)
                run('xdotool','key','--clearmodifiers','ctrl+v')
            elif op=='launch':
                if v=='settings':
                    run(str(Path.home()/'.local/bin/eve-tv'))
                    for _ in range(25):
                        if subprocess.run(['xdotool','search','--onlyvisible','--name','^EVE TV$'],stdout=subprocess.DEVNULL).returncode==0:
                            run('systemctl','--user','kill','--kill-whom=main','--signal=USR2','eve-tv')
                            break
                        time.sleep(.15)
                elif v in ('brave','prizrak','sound','player','files'):request(v)
                else:raise ValueError()
            elif op=='volume':
                run('pactl','set-sink-volume','@DEFAULT_SINK@',str(integer(v,0,100))+'%')
                self.read_volume();return dict(volume=self.state['volume'])
            elif op=='brightness':
                if not self.output:raise ValueError()
                run('xrandr','--output',self.output,'--brightness',str(integer(v,10,100)/100))
                self.state['brightness']=v;return dict(brightness=v)
            elif op=='mode':
                self.revert();old=self.state['mode'];self.switch(v)
                t=threading.Timer(15,self.revert);t.daemon=True;self.pending=(old,t);t.start()
            elif op=='confirm':
                if not self.pending or v!=self.state['mode']:raise ValueError()
                self.pending[1].cancel();self.pending=None
            elif op=='cancelMode':self.revert()
            else:raise ValueError()
            if op in ('mode','confirm','cancelMode'):return dict(mode=self.state['mode'])
def serve(root,ip,backend,testing=False):
    root.mkdir(exist_ok=True,parents=True,mode=0o700)
    cert,key,token=[root/x for x in ('cert.pem','key.pem','token')]
    if not cert.exists():
        subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1825','-subj','/CN=eveTV','-keyout',str(key),'-out',str(cert)],check=True,stderr=subprocess.DEVNULL)
    ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);ctx.load_cert_chain(cert,key)
    fingerprint=hashlib.sha256(ssl.PEM_cert_to_DER_cert(cert.read_text())).hexdigest()[:12].upper()
    with contextlib.ExitStack() as stack:
        servers=[]
        for address in dict.fromkeys(ip.split(',')):
            server=stack.enter_context(socket.socket())
            server.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
            server.bind((address,47471));server.listen(4)
            servers.append(server)

        pin=None;expires=0;tries=0
        while True:
            if not token.exists() and (pin is None or time.monotonic()>expires):
                pin='%06d'%secrets.randbelow(1000000);expires=time.monotonic()+120;tries=0
                if '--service' in sys.argv:
                    pending=root/'pairing.tmp'
                    pending.write_text(fingerprint+' '+pin)
                    pending.replace(root/'pairing')
                else:print(ip,fingerprint,pin,flush=True)
            ready_sockets=select.select(servers,[],[],2)[0]
            if not ready_sockets:continue
            server=ready_sockets[0]
            try:s,addr=server.accept()
            except TimeoutError:continue
            with s:
                if not ipaddress.ip_address(addr[0]).is_loopback:continue
                try:
                    s.settimeout(6)
                    with ctx.wrap_socket(s,server_side=True) as tls,tls.makefile('rb') as f:
                        def send(op,**kw):tls.sendall((json.dumps(dict(op=op,**kw),ensure_ascii=False)+'\n').encode())
                        ready=False;tls.settimeout(45 if token.exists() else 120)
                        while line:=f.readline(32769):
                            if len(line)>32768 or not line.endswith(b'\n'):break
                            j=json.loads(line);op=j['op'];v=j.get('value')
                            if not ready:
                                extra={}
                                if op=='pair' and not token.exists() and time.monotonic()<expires and tries<5:
                                    tries+=1
                                    if not secrets.compare_digest(pin,str(v)):
                                        send('error',message='Неверный код')
                                        if tries>=5:break
                                        continue
                                    extra['token']=secrets.token_urlsafe(32)
                                    token.write_text(extra['token']);pin=None
                                    (root/'pairing').unlink(missing_ok=True)
                                elif not (op=='auth' and token.exists() and secrets.compare_digest(token.read_text(),str(j.get('token')))):break
                                ready=True;tls.settimeout(None);send('ready',state=backend.state,**extra)
                            elif op=='ping':send('pong')
                            else:
                                try:
                                    result=backend.do(op,v)
                                    if result:send('state',state=result)
                                except (ValueError,TypeError,KeyError,OSError,subprocess.SubprocessError):
                                    send('error',message='Команда не выполнена: '+str(op)[:24])
                except (OSError,ValueError,TypeError,KeyError,AttributeError,IndexError):pass
                finally:backend.revert()
if __name__=='__main__':
    os.umask(0o077);os.environ['LC_ALL']='C.UTF-8'
    ip=sys.argv[1]
    if not all(ipaddress.ip_address(x).is_loopback for x in ip.split(",")) or os.getuid()==0:raise SystemExit('Use a LAN address and regular user')
    root=Path.home()/'.local/state/eve-tv'
    if '--pair' in sys.argv:(root/'token').unlink(missing_ok=True)
    print('eve TV',ip,flush=True)
    signal=__import__('signal')
    signal.signal(signal.SIGTERM,lambda *_:sys.exit(0))
    serve(root,ip,Backend())
