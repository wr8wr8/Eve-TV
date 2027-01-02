set -eu
sdk="${SDK_ROOT:-../../../EVE-TV/work}"
export PATH="$sdk/android-15:$PATH"
jar="$sdk/android-35/android.jar"
mkdir -p out
aapt2 link -A assets -I "$jar" --manifest AndroidManifest.xml -o out/base.apk
javac -encoding UTF-8 -source 8 -target 8 -cp "$jar" -d out *.java
d8 --min-api 28 --lib "$jar" --output out out/ru/debik/portal/*.class
(cd out && zip -q base.apk classes.dex)
zipalign -f 4 out/base.apk out/aligned.apk
apksigner sign --ks "$HOME/.android/debug.keystore" --ks-pass pass:android --out Debik-Portal.apk out/aligned.apk
apksigner verify --verbose Debik-Portal.apk
aapt2 dump badging Debik-Portal.apk | head -15
