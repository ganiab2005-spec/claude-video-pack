#!/bin/bash
# Render this folder (index.html + content.json) to final.mp4 at -14 LUFS and make sheet.jpg (1 fps).
# usage: bash render.sh [draft]
set -e
cd "$(dirname "$0")"
B=~/.local/ghost-mamba/envs/ghost/bin; FF=$B/ffmpeg
Q=""; [ "$1" = "draft" ] && Q="--quality draft"
# the renderer reads data-duration from the HTML, so copy it from content.json first
python3 -c "import json,re;d=json.load(open('content.json'))['duration'];s=open('index.html').read();open('index.html','w').write(re.sub(r'data-duration=\"[0-9.]+\"','data-duration=\"%s\"'%d,s,count=1))"
PATH=$B:$PATH bash ~/.claude/skills/ghost-editor/scripts/hf.sh render -o raw.mp4 $Q > render.log 2>&1 || { tail -20 render.log; exit 1; }
PRE="alimiter=limit=0.55:attack=2:release=80:level=false"
if $B/ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 raw.mp4 | grep -q .; then
  J=$($FF -hide_banner -i raw.mp4 -af "$PRE,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
  M=$(echo "$J" | python3 -c "import sys,json;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
  $FF -v error -y -i raw.mp4 -c:v copy -af "$PRE,loudnorm=I=-14:TP=-1.5:LRA=11:${M}:linear=true" -ar 48000 -c:a aac -b:a 192k final.mp4
else cp raw.mp4 final.mp4; fi
$FF -v error -y -i final.mp4 -vf "fps=1,scale=270:-1,drawtext=text='%{pts\:flt}':x=4:y=4:fontsize=16:fontcolor=red,tile=5x$(( ($(printf '%.0f' $($B/ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4)) + 4) / 5 ))" -frames:v 1 sheet.jpg
$FF -hide_banner -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:" | tail -1
echo "final.mp4 + sheet.jpg ready"
