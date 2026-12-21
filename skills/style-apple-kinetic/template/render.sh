#!/usr/bin/env bash
# Render an apple-kinetic folder (index.html + engine.js + content.json [+ sfx.json]).
# usage: bash render.sh <folder> [--quality draft]   ->  <folder>/build/silent.mp4 and, if sfx.json exists, build/final.mp4
# Copies content.json "duration" into index.html data-duration (HyperFrames reads it statically), renders, then mixes.
set -e
dir="$(cd "$1" && pwd)"; shift
d=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['duration'])" "$dir/content.json")
sed -i '' -E "s/data-duration=\"[0-9.]+\"/data-duration=\"$d\"/" "$dir/index.html"
mkdir -p "$dir/build"
(cd "$dir" && PATH=~/.local/ghost-mamba/envs/ghost/bin:$PATH bash ~/.claude/skills/ghost-editor/scripts/hf.sh render -o build/silent.mp4 "$@" .)
if [ -f "$dir/sfx.json" ]; then
  ~/.local/ghost-mamba/envs/ghost/bin/python -I "$dir/mix.py" "$dir/build/silent.mp4" "$dir/build/final.mp4"
fi
