import json,re,threading
from eve import run

lock=threading.RLock()

def pulse(*args):
    return run('pactl',*args).strip()

def choices():
    result={}
    for card in json.loads(pulse('-f','json','list','cards')):
        name=card['name']
        if not name.startswith('alsa_card.'):continue
        for profile,data in card['profiles'].items():
            if not re.fullmatch(r'output:(analog-stereo|hdmi-stereo(?:-extra\d+)?)',profile):continue
            if not data['available']:continue
            ports=[p for p in card['ports'].values() if profile in p['profiles']]
            if 'hdmi' in profile:
                port=next((p for p in ports if p['availability']=='available'),None)
                if not port:continue
                label='HDMI · '+(port['properties'].get('device.product.name') or 'Телевизор')
            else:
                label='Ноутбук · Динамики / наушники'
            key=name.replace('alsa_card.','alsa_output.',1)+'.'+profile.split(':')[1]
            active=card['active_profile']
            mic=next((p for p in active.split('+') if p.startswith('input:')),None)
            target=profile+'+'+mic if mic and profile+'+'+mic in card['profiles'] else profile
            result[key]=(label,name,target,active)
    for s in json.loads(pulse('-f','json','list','sinks')):
        key=s['name']
        if key in result or key=='auto_null':continue
        if key.startswith('alsa_output.') and '.hdmi-stereo' in key:continue
        label=('Bluetooth · ' if key.startswith('bluez') else '')+s['description']
        result[key]=(label,None,None,None)
    return result

def route(sink):
    with lock:
        _,card,profile,old=choices()[sink]
        previous=pulse('get-default-sink')
        changed=card and profile!=old
        if changed:pulse('set-card-profile',card,profile)
        try:
            pulse('set-default-sink',sink)
            if pulse('get-default-sink')!=sink:raise RuntimeError('output unavailable')
        except Exception:
            if changed:pulse('set-card-profile',card,old)
            pulse('set-default-sink',previous)
            raise
        for row in pulse('list','short','sink-inputs').splitlines():
            try:pulse('move-sink-input',row.split()[0],sink)
            except Exception:
                if any(r.split()[0]==row.split()[0] for r in pulse('list','short','sink-inputs').splitlines()):raise
