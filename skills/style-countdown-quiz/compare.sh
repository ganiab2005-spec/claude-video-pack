#!/usr/bin/env bash
# usage: compare.sh ref.mp4 ours.mp4 out.jpg t1 t2 ...   (top row ref, bottom row ours, same times)
FF=~/.local/ghost-mamba/envs/ghost/bin/ffmpeg
ref=$1; ours=$2; out=$3; shift 3
tmp=$(mktemp -d); i=0
for t in "$@"; do
  $FF -v error -y -ss $t -i "$ref" -frames:v 1 -vf "scale=360:640,drawtext=text='ref $t':x=8:y=8:fontsize=22:fontcolor=red" $tmp/r$i.png
  $FF -v error -y -ss $t -i "$ours" -frames:v 1 -vf "scale=360:640,drawtext=text='ours $t':x=8:y=8:fontsize=22:fontcolor=blue" $tmp/o$i.png
  i=$((i+1))
done
n=$i; args=""; lay=""
for j in $(seq 0 $((n-1))); do args="$args -i $tmp/r$j.png"; done
for j in $(seq 0 $((n-1))); do args="$args -i $tmp/o$j.png"; done
for j in $(seq 0 $((2*n-1))); do x=$(( (j%n)*360 )); y=$(( (j/n)*640 )); lay="$lay${lay:+|}${x}_${y}"; done
$FF -v error -y $args -filter_complex "xstack=inputs=$((2*n)):layout=$lay" -q:v 3 "$out"
rm -rf $tmp
