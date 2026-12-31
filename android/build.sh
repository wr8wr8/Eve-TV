#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/classes" "$tmp/dex"
javac -source 8 -target 8 -classpath "$ANDROID_JAR" -d "$tmp/classes" android/*.java
d8 --min-api 26 --lib "$ANDROID_JAR" --output "$tmp/dex" "$tmp"/classes/tv/eve/remote/*.class
java -jar "$APKTOOL" b -f -p "$tmp/fw" android -o "$tmp/base.apk"
cp "$tmp/dex/classes.dex" "$tmp/classes2.dex"
zip -q -j "$tmp/base.apk" "$tmp/classes2.dex"
zipalign -f 4 "$tmp/base.apk" "$tmp/aligned.apk"
dst=dist/EVE-TV-$(cat tv/app/VERSION).apk
apksigner sign --v4-signing-enabled false --ks "$KEYSTORE" --ks-pass file:"$PASSWORD_FILE" --out "$dst" "$tmp/aligned.apk"
apksigner verify --print-certs "$dst"
aapt2 dump badging "$dst" | grep '^package:'
