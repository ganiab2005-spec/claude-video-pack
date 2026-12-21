#!/bin/bash
# Blueprint reel: render this folder (index.html + content.json) to final.mp4 with sound at -14 LUFS.
# usage: bash render.sh            (full quality)
#        bash render.sh draft      (fast preview, no sound)
set -e
cd "$(dirname "$0")"
B=~/.local/ghost-mamba/envs/ghost/bin
D=$($B/python -I -c "import json;print(json.load(open('content.json'))['duration'])")
sed -i '' -E "s/data-duration=\"[0-9.]+\"/data-duration=\"$D\"/" index.html     # HyperFrames reads the length from the HTML
if [ "$1" = "draft" ]; then PATH=$B:$PATH bash ~/.claude/skills/ghost-editor/scripts/hf.sh render -o draft.mp4 --quality draft; exit; fi
PATH=$B:$PATH bash ~/.claude/skills/ghost-editor/scripts/hf.sh render -o video.mp4
$B/python -I sound/make_sound.py
$B/ffmpeg -v error -y -i video.mp4 -i sound/mix14.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4
$B/ffmpeg -hide_banner -i final.mp4 -af ebur128 -f null - 2>&1 | grep -A3 Summary | grep "I:" || true
$B/ffmpeg -v error -y -i final.mp4 -vf "fps=1,scale=270:-1,tile=8x4" -frames:v 1 -q:v 3 sheet.jpg
echo "done: final.mp4 + sheet.jpg (look at the sheet)"
