# Building EVE TV

The TV code is Python and JavaScript. Android combines Java with the recovered Smali implementation, resources and manifest from the original EVE TV APK. The original Kotlin project is unavailable. Kotlin and JetBrains components retain their [Apache 2.0 terms](Apache-2.0.txt). See [DejaVu](../tv/app/DejaVu-LICENSE) for font notices. Service names and icons belong to their owners. No affiliation is implied.

## Debian 13

Run from the root with Python 3, Requests, OpenSSL, Bash, tar and Node installed.

```sh
PYTHONPATH=tv/app python3 -m unittest discover -s tests
node --check tv/app/play.js
node --check tv/app/expand.js
bash tv/package.sh
```

Set EVE_SIGNING_KEY to an external private key path to produce a detached signature. Forks must replace tv/app/release.pem and both updater repository IDs before distributing their own builds. No signing material is included.

## Android 8+

Use JDK 17, Android SDK Platform 35, build tools with d8, zipalign, aapt2 and apksigner on PATH, Apktool 3.0.3 and zip. Export ANDROID_JAR, APKTOOL (JAR path), KEYSTORE and PASSWORD_FILE as absolute paths. Run `bash android/build.sh`. A different certificate cannot upgrade an existing installation. Increment versionName and versionCode in android/apktool.yml, the version text in Main.smali and tv/app/VERSION for releases.

## Update policy

The Debian user timer checks GitHub Releases daily and installs a newer version only after OpenSSL verifies the RSA signature and version. The current session continues. To opt out, run `systemctl --user disable --now eve-update.timer`. Check logs with `journalctl --user -u eve-update`. A backup of the preceding app directory is kept beside the new one. Pairing data lives separately under ~/.local/state/eve-tv.

Android checks on app creation and downloads a newer stable APK. It checks the release digest, package name, version and signing certificate before prompting. Android requires user confirmation. Update checks contact GitHub. Voice queries use the system recognizer and external search providers. Only pair trusted phones. The remote can control desktop input even after exiting the TV interface. Stop it with `systemctl --user stop eve-receiver eve-bluetooth`.
