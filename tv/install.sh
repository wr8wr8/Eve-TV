#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if (( EUID == 0 )); then echo 'Run from your XFCE account, without sudo.' >&2; exit 1;fi
if [[ ${1:-} != --update ]];then
 if [[ ${1:-} != --installed-deps ]];then
  sudo apt-get update
  sudo apt-get install -y python3-pyqt6 python3-dbus python3-gi python3-requests openssl bluez blueman xdotool xclip x11-utils x11-xserver-utils pulseaudio-utils pavucontrol playerctl xterm network-manager thunar parole libnotify-bin
 fi
 systemctl --user import-environment DISPLAY
 if [[ -n ${XAUTHORITY:-} ]]; then systemctl --user import-environment XAUTHORITY;fi
fi
python3 -m compileall -q app
base="$HOME/.local/opt"
units="$HOME/.config/systemd/user"
mkdir -p "$base" "$units" "$HOME/.local/bin" "$HOME/.config/autostart" "$HOME/.local/share/applications"
next=$(mktemp -d "$base/.eve-next-XXXXXXXX")
cp -R app/. "$next/"
chmod +x "$next/launch" "$next/panels"
backup="$next.old"
if [[ -d "$base/eve" ]];then mv "$base/eve" "$backup";echo "Backup $backup";fi
if ! mv "$next" "$base/eve";then mv "$backup" "$base/eve";exit 1;fi
install -m 755 eve-tv "$HOME/.local/bin/eve-tv"
install -m 644 units/* "$units/"
cat > "$HOME/.local/share/applications/eve-tv.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=EVE TV
Exec="$HOME/.local/bin/eve-tv"
Icon=$base/eve/icon.png
Terminal=false
Categories=AudioVideo;
DESKTOP
cp "$HOME/.local/share/applications/eve-tv.desktop" "$HOME/.config/autostart/"
systemctl --user daemon-reload
systemctl --user enable eve-receiver.service eve-update.timer
systemctl --user start eve-update.timer
if [[ ${1:-} != --update ]];then
 systemctl --user restart eve-receiver.service eve-bluetooth.service eve-tv.service
fi
echo "EVE TV $(cat app/VERSION)"
