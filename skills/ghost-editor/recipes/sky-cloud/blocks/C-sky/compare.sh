#!/usr/bin/env bash
# compare.jpg: reference (After window content, cropped + scaled to 1080x1920) | ours, at 6 matching moments.
set -e
cd "$(dirname "$0")"
FF=~/.local/ghost-mamba/envs/ghost/bin/ffmpeg
REF=~/reels/clone-skycloud/ref/after_crop.mp4
T=$(mktemp -d)
PAIRS="16.5:1.13 17.8:2.3 25.6:3.35 29.6:4.6 45.0:4.97 46.8:6.77"
i=0; ins=""
for p in $PAIRS; do
  r=${p%%:*}; o=${p##*:}
  $FF -v error -y -ss $r -i $REF -frames:v 1 -vf "crop=1066:1830:6:76,scale=540:960,drawtext=text='ref $r':x=16:y=16:fontsize=30:fontcolor=yellow:box=1:boxcolor=black@0.5" $T/r$i.png
  $FF -v error -y -ss $o -i out.mp4 -frames:v 1 -vf "scale=540:960,drawtext=text='ours $o':x=16:y=16:fontsize=30:fontcolor=yellow:box=1:boxcolor=black@0.5" $T/o$i.png
  $FF -v error -y -i $T/r$i.png -i $T/o$i.png -filter_complex "[0][1]hstack,pad=iw+12:ih+12:6:6:white" $T/p$i.png
  ins="$ins -i $T/p$i.png"; i=$((i+1))
done
$FF -v error -y $ins -filter_complex "[0][1][2]hstack=3[a];[3][4][5]hstack=3[b];[a][b]vstack" -q:v 3 compare.jpg
rm -rf $T; echo compare.jpg
