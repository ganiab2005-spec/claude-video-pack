#!/usr/bin/env bash
# Builds assets/plate.mp4 (speaker punched in 1.8x so the face matches the ref framing: face (535,715) -> (530,705)): talk.mp4 (copy, 0-3.5 s) speaker matted onto the dark studio plate (spec.md "Plate").
#   assets/talk-matte.webm  = ~/.claude/skills/ghost-editor/scripts/matte.py assets/talk.mp4 -o assets/talk-matte.webm
#   assets/plate_bg.png     = measured background profile; assets/shade.png = top/bottom/side fall-off
set -e
cd "$(dirname "$0")"
FF=~/.local/ghost-mamba/envs/ghost/bin/ffmpeg
$FF -v error -y -i assets/talk.mp4 -c:v libvpx-vp9 -i assets/talk-matte.webm -loop 1 -i assets/plate_bg.png -loop 1 -i assets/shade.png \
  -filter_complex "[1:v]format=yuva420p,split[c][a];\
[c]format=yuv420p,eq=contrast=1.12:brightness=0.01:saturation=1.04,colorbalance=rs=0.05:bs=-0.02:rm=0.05:bm=-0.02:gm=-0.02,format=yuv420p[cg];\
[a]alphaextract,lut=c0='if(lt(val\,50)\,0\,min(255\,(val-50)*255/185))'[al];[cg][al]alphamerge,scale=1944:3456:flags=lanczos,crop=1080:1920:433:582[fg];\
[2:v][fg]overlay=format=auto:shortest=1[comp];[comp][3:v]overlay=format=auto:shortest=1,format=yuv420p[v]" \
  -map "[v]" -map 0:a -t 3.2 -r 30 -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k assets/plate.mp4
echo assets/plate.mp4
