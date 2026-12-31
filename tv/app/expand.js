(() => {
    const host = document.querySelector('video-player#myPlayer,video-player#cdnvideohubvideoplayer');
    if (!host?.offsetWidth) return false;
    const frame = (host.shadowRoot || host).querySelector('iframe.vk-player-iframe');
    if (!frame) {
        host.scrollIntoView({block:'center'});
        return false;
    }
    if (new URL(frame.src,location.href).origin !== 'https://player.cdnvideohub.com') return false;
    const bounds = frame.getBoundingClientRect();
    if (frame.dataset.eveMax) return bounds.width >= innerWidth-2 && bounds.height >= innerHeight-2;
    const saved = [host,frame.parentElement,frame].map(n=>[n,n.style.cssText]);
    for (const [node] of saved) {
        node.style.cssText += ';position:fixed!important;inset:0!important;margin:0!important;padding:0!important;border:none!important;width:100vw!important;height:100vh!important;max-width:none!important;max-height:none!important;z-index:2147483647!important;display:block!important;background:black!important;transform:none!important;';
    }
    frame.dataset.eveMax='1';
    const old = document.documentElement.style.overflow;
    document.documentElement.style.overflow = 'hidden';
    window.addEventListener('keydown', function restore(ev) {
        if (ev.key !== 'Escape') return;
        for (const [node,css] of saved) node.style.cssText = css;
        delete frame.dataset.eveMax;
        document.documentElement.style.overflow = old;
        window.removeEventListener('keydown',restore,true);
    },true);
    return false;
})()
