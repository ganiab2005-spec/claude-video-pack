#!/usr/bin/env bash
# icon-ladder: render video from content.json, build the sound, mux -> build/final.mp4
# usage: bash render.sh [folder] [--quality draft|standard|high]   (folder = a copy of this template with its own content.json)
set -e
D="$(cd "${1:-$(dirname "$0")}" && pwd)"; shift || true
TPL="$(cd "$(dirname "$0")" && pwd)"
BIN=~/.local/ghost-mamba/envs/ghost/bin
mkdir -p "$D/build"
cd "$D"
PATH=$BIN:$PATH bash ~/.claude/skills/ghost-editor/scripts/hf.sh render -o build/video.mp4 "$@"
$BIN/python -I "$TPL/audio.py" "$D"
$BIN/ffmpeg -v error -y -i build/video.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest build/final.mp4
echo "final -> $D/build/final.mp4"
