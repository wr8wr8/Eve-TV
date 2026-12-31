"""One launcher for the shell, Bluetooth receiver, and voice search on X11."""
import fcntl, os, re, subprocess as sp, sys, time
from pathlib import Path

SITES={'youtube':'www.youtube.com','soundcloud':'soundcloud.com','twitch':'www.twitch.tv'}
APPS={'files':'thunar','player':'parole','sound':'pavucontrol','brave':'brave-browser',
      'prizrak':'prizrak-box','bluetooth':'blueman-manager','wifi':'xterm'}
CLASSES={'thunar':'files','parole':'player','pavucontrol':'sound',
         'org.pulseaudio.pavucontrol':'sound','prizrak-box':'prizrak',
         'com.legiz-ru.prizrak-box':'prizrak','blueman-manager':'bluetooth',
         'blueman-manager.py':'bluetooth','eve-wifi':'wifi'}

def output(*args):
    return sp.check_output(args,stderr=sp.DEVNULL,text=True,errors='replace',timeout=3).strip()

def identify(instance,cls,role):
    instance,cls=instance.lower(),cls.lower()
    if cls=='evecinema':return 'cinema'
    if cls=='brave-browser':
        if instance in ('brave-browser','brave') and role=='browser':return 'brave'
        return next((k for k,h in SITES.items() if instance==h),None)
    return CLASSES.get(instance) or CLASSES.get(cls)

def clients():
    # Stacking order includes minimized windows and ignores EVE's own dialogs.
    prop=output('xprop','-root','_NET_CLIENT_LIST_STACKING')
    if 'window id #' not in prop:raise RuntimeError('No X11 window list')
    for wid in reversed(re.findall(r'0x[0-9a-f]+',prop)):
        try:
            data=output('xprop','-id',wid,'WM_CLASS','WM_WINDOW_ROLE','_NET_WM_WINDOW_TYPE')
        except sp.CalledProcessError:continue
        if '_NET_WM_WINDOW_TYPE_NORMAL' not in data:continue
        names=re.findall(r'"([^"]*)"',data.splitlines()[0])
        if len(names)!=2:continue
        role=re.search(r'WM_WINDOW_ROLE.*?= "([^"]*)"',data)
        key=identify(*names,role[1] if role else '')
        if key:yield key,wid

def activate(wid):
    output('xdotool','windowactivate',wid)

def spawn(args):
    sp.Popen(['systemd-run','--user','--scope','--quiet',*args],start_new_session=True,
             stdout=sp.DEVNULL,stderr=sp.DEVNULL)

def launch(key,url=None):
    if key not in APPS and key not in SITES:raise KeyError(key)
    if url is not None and (key!='brave' or not url.startswith('https://')):raise ValueError()
    # The receiver and UI are separate processes. Hold the lock through mapping.
    with (Path(os.environ['XDG_RUNTIME_DIR'])/('eve-app-'+key+'.lock')).open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX | (0 if url else fcntl.LOCK_NB))
        except BlockingIOError:return
        def find():return next((w for app,w in clients() if app==key or (key=='brave' and not url and app=='cinema')),None)
        wid=find()
        if wid:
            activate(wid)
            if not url:return wid
            for _ in range(20):
                if int(output('xdotool','getactivewindow'))==int(wid,16):break
                time.sleep(.05)
            else:raise RuntimeError('Could not focus Brave')
        if url:
            spawn(['brave-browser',url])
        elif key in SITES:spawn(['brave-browser','--start-maximized','--app=https://'+SITES[key]+'/'])
        elif key=='wifi':spawn(['xterm','-name','eve-wifi','-fa','DejaVu Sans Mono','-fs','14','-geometry','80x24','-T','EVE TV  ·  Wi-Fi','-e','nmtui-connect'])
        else:spawn([APPS[key]])
        for _ in range(60):
            time.sleep(.2)
            if not wid:wid=find()
            if wid:break
        if url and wid:
            time.sleep(.4)
            if ('FULLSCREEN' not in output('xprop','-id',wid,'_NET_WM_STATE')
                    and int(output('xdotool','getactivewindow'))==int(wid,16)):
                output('xdotool','key','--clearmodifiers','F11')
        return wid

def request(key):
    if key not in APPS and key not in SITES:raise KeyError(key)
    sp.Popen([sys.executable,__file__,key],start_new_session=True)

if __name__=='__main__':launch(sys.argv[1])
