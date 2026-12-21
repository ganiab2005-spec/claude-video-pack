#!/bin/bash
# Usage: make_image.sh <prompt_file> <out_file_without_ext> [model] [ref_image ...]
# Reference images are copied into Gemini's workspace (it cannot read files outside it).
# Gemini generates ONE image with its built-in image-generator (no terminal commands needed).
# The image is copied to <out>.<jpg|png>; the full path is printed. Log: <out>.log
set -e
AGY="$HOME/.gemini/bin/agy"
[ -x "$AGY" ] || AGY=$(command -v agy)
PFILE="$1"
MODEL="${3:-gemini-4-neon-high}"
OUT="$2"; mkdir -p "$(dirname "$OUT")"
WORK=$(mktemp -d)
REFS=""
shift 3 2>/dev/null || shift $#
for r in "$@"; do cp "$r" "$WORK/"; REFS="$REFS $WORK/$(basename "$r")"; done
PROMPT="Use your built-in image-generator subagent to generate exactly one raster image for the prompt below. Wait until it has finished. Do not run any terminal commands (they are blocked and would end your turn), do not edit files, no SVG, no HTML, no script drawing. Reference images: ${REFS:- none} (pass them to the image generator as references).
When done, reply with exactly: IMAGE_PATH: <absolute path of the generated image>

Image prompt:
$(cat "$PFILE")"
cd "$WORK"
"$AGY" -p "$PROMPT" --model "$MODEL" --mode accept-edits --output-format stream-json > "$OUT.log" 2>&1 || true
CONV=$(grep -o '"conversation_id":"[^"]*"' "$OUT.log" | tail -1 | cut -d'"' -f4)
[ -n "$CONV" ] || { echo "No Gemini conversation, see $OUT.log" >&2; exit 3; }
BRAIN="$HOME/.gemini/antigravity-cli/brain/$CONV"
# the image subagent may still be writing: wait up to 3 minutes
for i in $(seq 1 36); do
  IMG=$(find "$BRAIN" -maxdepth 1 -type f \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.webp' \) 2>/dev/null | head -1)
  [ -n "$IMG" ] && break
  sleep 5
done
[ -n "$IMG" ] || { echo "Gemini made no image, see $OUT.log" >&2; exit 4; }
sleep 2
EXT="${IMG##*.}"; EXT=$(echo "$EXT" | tr 'A-Z' 'a-z')
cp "$IMG" "$OUT.$EXT"
echo "$OUT.$EXT"
