#!/usr/bin/env bash
# Bake the 4 phone-screen states to 1179x2556 PNG textures with headless Chrome.
cd "$(dirname "$0")"
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for v in blank post profile link; do
  "$C" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --user-data-dir=/tmp/claude-501/chrome-bake --no-first-run --no-default-browser-check \
    --window-size=1179,2556 --screenshot="$PWD/scr_$v.png" "file://$PWD/screen.html?v=$v" >/dev/null 2>&1
done
ls -la scr_*.png
