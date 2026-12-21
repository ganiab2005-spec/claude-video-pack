#!/bin/bash
# usage: render.sh [out.mp4] [--quality draft]   (run from anywhere; renders the folder this script is in)
# 1) sets data-duration from content.json, 2) HyperFrames render (silent), 3) mix.py adds TTS/pop/bed at -14 LUFS.
set -e
cd "$(dirname "$0")"; OUT=${1:-final.mp4}; shift || true
export PATH=~/.local/ghost-mamba/envs/ghost/bin:$PATH
DUR=$(python3 -c "import json;c=json.load(open('content.json'));d=c.get('item',{}).get('len',2.4);print(round(c.get('duration') or sum(i.get('len',d) for i in c['items']),3))")
python3 - "$DUR" <<'PY'
import re,sys
s=open('index.html').read(); s=re.sub(r'(id="stage"[^>]*data-duration=")[0-9.]+(")', r'\g<1>'+sys.argv[1]+r'\2', s, count=1); open('index.html','w').write(s)
PY
bash ~/.claude/skills/ghost-editor/scripts/hf.sh render -o silent.mp4 "$@" --quiet
python3 mix.py content.json silent.mp4 "$OUT"
