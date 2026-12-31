<div align="center">

<img src="tv/app/icon.png" width="72" alt="EVE TV">

# EVE TV

[English](README.md)　·　[Русский](README.ru.md)　·　[简体中文](README.zh-CN.md)

### 让旧笔记本变身客厅影音中心

通过 HDMI 连接电视，用 Android 手机通过蓝牙遥控。按 Esc 即可返回 Debian 桌面。

[**↓ Debian 13**](https://github.com/wr8wr8/Eve-TV/releases/download/v1.0.0/EVE-TV-Debian-1.0.0.run)　 ·　 [**↓ Android 8+**](https://github.com/wr8wr8/Eve-TV/releases/download/v1.0.0/EVE-TV-1.0.0.apk)　 ·　 [**GitHub Releases ↗**](https://github.com/wr8wr8/Eve-TV/releases/latest)

<img src="docs/eve-public0.png" width="100%" alt="EVE TV · XFCE">

</div>

## 坐在沙发上掌控大屏

打开 YouTube、SoundCloud 和 Twitch，切回原来的 Brave 窗口，或选择 HDMI 音频输出。轻触麦克风即可用俄语搜索，长按则可输入文字。支持的网页会自动全屏播放视频。

<img src="docs/eve-public1.png" width="49%" alt="EVE TV 01"> <img src="docs/eve-public3.png" width="49%" alt="EVE TV 02">

## 下载 · 1.0.0

**01　Debian**　需要 Debian 13、XFCE、X11、蓝牙和 PulseAudio。使用网页应用前请单独安装 [Brave](https://brave.com/linux/)。Prizrak-Box 为可选应用。在下载目录中以普通用户身份运行安装程序。安装依赖需要 sudo 权限，不会重新分区。登录后自动启动。

```bash
bash EVE-TV-Debian-1.0.0.run
```

**02　Android**　在电视上打开 **Пульт**，启用蓝牙可见性。在 Android 蓝牙设置中配对，再在遥控器应用中选择电脑并输入电视上显示的验证码。

**03　GitHub Releases**　电视端每天检查更新，验证签名后自动安装并通知。Android 端启动时下载并验证新版本，安装前需要用户确认。当前界面和语音输入均为俄语。播放效果取决于第三方网站。如需合盖运行，请调整 XFCE 电源设置。

[Build & security](docs/BUILD.md) · [SHA-256](https://github.com/wr8wr8/Eve-TV/releases/download/v1.0.0/SHA256SUMS) · [Issues](https://github.com/wr8wr8/Eve-TV/issues)
