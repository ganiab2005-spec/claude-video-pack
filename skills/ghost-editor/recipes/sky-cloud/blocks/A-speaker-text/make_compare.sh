#!/usr/bin/env bash
# compare.jpg: reference (after_crop, video area 1064x1891 at 5,14 scaled to 1080x1920) | ours, at the same times.
# Row per moment: full frame pair + 2x zoom of the text area pair.  Usage: bash make_compare.sh [times...]
set -e
cd "$(dirname "$0")"
FF=~/.local/ghost-mamba/envs/ghost/bin/ffmpeg
REF=~/reels/clone-skycloud/ref/after_crop.mp4
T=("${@:-0.1 0.4 0.8 1.2 1.6}"); T=(${T[@]})
tmp=$(mktemp -d); rows=()
for t in "${T[@]}"; do
  $FF -v error -y -ss "$t" -i "$REF" -frames:v 1 -vf "crop=1064:1891:5:14,scale=1080:1920" "$tmp/r.png"
  $FF -v error -y -ss "$t" -i out.mp4 -frames:v 1 "$tmp/o.png"
  $FF -v error -y -i "$tmp/r.png" -i "$tmp/o.png" -filter_complex \
    "[0]split[r1][r2];[1]split[o1][o2];[r1]scale=360:640[a];[o1]scale=360:640[b];\
     [r2]crop=760:400:100:1040,scale=570:300[c];[o2]crop=760:400:100:1040,scale=570:300[d];\
     [c][d]vstack[cd];[cd]pad=570:640:0:20:black[e];\
     [a][b][e]hstack=3,drawtext=text='t=$t  REF | OURS | zoom REF/OURS':x=10:y=8:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6" \
    "$tmp/row_$t.png"
  rows+=(-i "$tmp/row_$t.png")
done
n=${#T[@]}
$FF -v error -y "${rows[@]}" -filter_complex "vstack=inputs=$n" -q:v 3 -update 1 compare.jpg
rm -rf "$tmp"; echo compare.jpg
