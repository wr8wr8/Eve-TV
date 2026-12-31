#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
ver=$(cat tv/app/VERSION)
file="dist/EVE-TV-Debian-$ver.run"
printf '#!/bin/bash\n# v%s\n' "$ver" > "$file"
cat >> "$file" <<'STUB'
set -euo pipefail
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
line=$(awk '/^__ARCHIVE__$/ {print NR+1; exit}' "$0")
tail -n +"$line" "$0" | tar -xz -C "$stage"
bash "$stage/install.sh" "$@"
exit 0
__ARCHIVE__
STUB
COPYFILE_DISABLE=1 tar -czf - --exclude='__pycache__' --exclude='.DS_Store' -C tv app units eve-tv install.sh >> "$file"
chmod 755 "$file"
if [[ -n ${EVE_SIGNING_KEY:-} ]];then
 openssl dgst -sha256 -sign "$EVE_SIGNING_KEY" -out "$file.sig" "$file"
 openssl dgst -sha256 -verify tv/app/release.pem -signature "$file.sig" "$file"
fi
