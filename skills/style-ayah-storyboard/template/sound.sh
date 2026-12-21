#!/usr/bin/env bash
# Ambient bed + SFX for an ayah-storyboard reel WITHOUT recitation (no music, ever).
#   bash sound.sh OUT_DIR DURATION "WIPE_TIMES" "CHIME_TIMES"
#   bash sound.sh ../demo 19.5 "5.95 10.9" "11.9 13.4 14.9 16.4"
# Writes OUT_DIR/sound/mix.wav at -14 LUFS integrated, true peak <= -1.5 dBFS.
# With a licensed recitation: use the recitation alone (no wind, no SFX) and point content.audio at it.
set -e
FF=${FF:-~/.local/ghost-mamba/envs/ghost/bin/ffmpeg}
out=$1/sound; D=$2; W=($3); C=($4); mkdir -p "$out"; cd "$out"
$FF -v error -y -f lavfi -i "anoisesrc=color=pink:duration=$D:amplitude=0.5:seed=7" -af "highpass=f=140,lowpass=f=900,volume='0.5+0.3*sin(2*PI*t/5.3)+0.15*sin(2*PI*t/2.1)':eval=frame,afade=t=in:d=1.2,afade=t=out:st=$(python3 -c "print($D-1.2)"):d=1.2" -ar 48000 -ac 2 wind.wav
$FF -v error -y -f lavfi -i "anoisesrc=color=pink:duration=0.55:amplitude=0.8:seed=3" -af "bandpass=f=1800:width_type=h:w=1400,afade=t=in:d=0.18:curve=qsin,afade=t=out:st=0.2:d=0.35:curve=exp" -ar 48000 -ac 2 swish.wav
$FF -v error -y -f lavfi -i "aevalsrc='0.5*sin(2*PI*1046.5*t)*exp(-3.2*t)+0.3*sin(2*PI*1568*t)*exp(-4.5*t)+0.12*sin(2*PI*2093*t)*exp(-6*t)':d=1.6:s=48000" -af "afade=t=in:d=0.006" -ac 2 chime.wav
ins="-i wind.wav"; fc="[0]volume=1.0[a0];"; n=1; labels="[a0]"
for t in "${W[@]}"; do ms=$(python3 -c "print(int($t*1000))"); ins="$ins -i swish.wav"; fc="$fc[$n]adelay=$ms|$ms,volume=5[a$n];"; labels="$labels[a$n]"; n=$((n+1)); done
for t in "${C[@]}"; do ms=$(python3 -c "print(int($t*1000))"); ins="$ins -i chime.wav"; fc="$fc[$n]adelay=$ms|$ms,volume=0.25[a$n];"; labels="$labels[a$n]"; n=$((n+1)); done
$FF -v error -y $ins -filter_complex "$fc${labels}amix=inputs=$n:normalize=0:duration=first" -ar 48000 -ac 2 premix.wav
I=$($FF -hide_banner -i premix.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | awk '{print $2}'); G=$(python3 -c "print(-14-($I))")
for k in 1 2 3; do
  $FF -v error -y -i premix.wav -af "volume=${G}dB,alimiter=limit=0.84:level=false:attack=2:release=60" -ar 48000 mix.wav
  I=$($FF -hide_banner -i mix.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | awk '{print $2}'); G=$(python3 -c "print(round($G+(-14-($I)),2))")
done
echo "mix.wav integrated $I LUFS"
