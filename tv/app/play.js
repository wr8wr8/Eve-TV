(() => {
    const find = (selector, root = document) => {
        const node = root.querySelector(selector);
        if (node) return node;
        for (const e of root.querySelectorAll('*')) {
            if (!e.shadowRoot) continue;
            const inner = find(selector,e.shadowRoot);
            if (inner) return inner;
        }
    };
    const video = find('video.player-media');
    if (!video || video.clientWidth < 240) return null;
    const play = find('.playButton[role=button][aria-label="Смотреть"]');
    if (video.paused && play?.offsetWidth && !find('.ad-module-player') && !video.dataset.eveStarted) {
        video.dataset.eveStarted = '1';
        play.click();
    }
    return {started: !!video.dataset.eveStarted || !video.paused, playing: !video.paused && video.readyState >= 2,
            seconds: video.currentTime, duration: video.duration, width: video.clientWidth, height: video.clientHeight,
            frameWidth: innerWidth, frameHeight: innerHeight};
})()
