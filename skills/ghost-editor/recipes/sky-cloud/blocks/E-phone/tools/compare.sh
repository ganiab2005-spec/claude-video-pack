#!/usr/bin/env bash
# compare.jpg: top row reference (after_crop), bottom row ours (out.mp4), at the same moments.
cd "$(dirname "$0")/.."
FF=~/.local/ghost-mamba/envs/ghost/bin/ffmpeg
REF=../../ref/after_crop.mp4
T=(${@:-66.1 69.5 71.4 72.8})
in=(); fc=""; n=0
for t in "${T[@]}"; do
  o=$(printf "%.3f" $(echo "$t - 65.5" | bc))
  $FF -v error -y -ss $t -i $REF -frames:v 1 -vf "scale=432:768,drawtext=text='ref $t':x=12:y=60:fontsize=28:fontcolor=yellow:box=1:boxcolor=black@0.5" work/c_r$n.png
  $FF -v error -y -ss $o -i out.mp4 -frames:v 1 -vf "scale=432:768,drawtext=text='ours t=$o':x=12:y=60:fontsize=28:fontcolor=yellow:box=1:boxcolor=black@0.5" work/c_o$n.png
  n=$((n+1))
done
args=(); for i in $(seq 0 $((n-1))); do args+=(-i work/c_r$i.png); done; for i in $(seq 0 $((n-1))); do args+=(-i work/c_o$i.png); done
$FF -v error -y "${args[@]}" -filter_complex "xstack=inputs=$((2*n)):grid=${n}x2" -q:v 3 compare.jpg && echo compare.jpg
