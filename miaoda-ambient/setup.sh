#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
[ "$(uname -s)" = Darwin ] || { echo 'Requires macOS'; exit 1; }
case $(uname -m) in
  arm64) key=mac-arm64 ;;
  x86_64) key=mac-x64 ;;
  *) exit 1 ;;
esac
base="$HOME/.mewdex"
dest="$base/rc1-$key"
mkdir -p "$base"
if [ ! -x "$dest/python/bin/python3" ]; then
  work=$(mktemp -d "$base/setup.XXXXXXXX")
  fetch() {
    curl -q -fLsS --retry 2 --proto '=https' --max-time 300 "$1" -o "$work/$3"
    (cd "$work" && printf '%s  %s\n' "$2" "$3" | shasum -a 256 -c -)
  }
  read -r platform url hash wheel digest <<END
$(grep "^$key " runtime.lock)
END
  fetch "$url" "$hash" python.tar.gz
  fetch "$wheel" "$digest" pillow.zip
  mkdir "$work/dist"
  tar -xzf "$work/python.tar.gz" -C "$work/dist"
  unzip -q "$work/pillow.zip" -d "$work/dist/python/lib/python3.12/site-packages"
  "$work/dist/python/bin/python3" -I -B -c 'from PIL import Image, ImageFont'
  [ ! -e "$dest" ] && mv "$work/dist" "$dest"
  rm -f "$work/python.tar.gz" "$work/pillow.zip"
  rmdir "$work"
fi
exec sh run "$@"
