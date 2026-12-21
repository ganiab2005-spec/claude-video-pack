# Mixes the demo sound from sfx.json (music bed + SFX on visual events), loudness -14 LUFS, muxes with the video.
# usage: python mix.py silent.mp4 final.mp4
import json, os, subprocess, sys
FF = os.path.expanduser('~/.local/ghost-mamba/envs/ghost/bin/ffmpeg')
LIB = os.path.expanduser('~/.claude/skills/ghost-editor/library')
here = os.path.dirname(os.path.abspath(__file__))
video, out = sys.argv[1], sys.argv[2]
plan = json.load(open(os.path.join(here, 'sfx.json')))
dur = plan['duration']
inputs = ['-i', video, '-i', os.path.join(LIB, 'music', plan['music'] + '.mp3')]
fc = ['[1:a]atrim=0:%.3f,asetpts=PTS-STARTPTS,volume=-17dB,afade=t=in:d=0.4,afade=t=out:st=%.3f:d=1.2[m]' % (dur, dur - 1.2)]
labels = ['[m]']
for i, (name, t, gain) in enumerate(plan['events']):
    inputs += ['-i', os.path.join(LIB, 'sfx', name + '.wav')]
    k = i + 2
    ms = max(0, int(round(t * 1000)))
    fc.append('[%d:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=%ddB,adelay=%d|%d[s%d]' % (k, gain, ms, ms, i))
    labels.append('[s%d]' % i)
# British TTS (macOS say) on each English sentence
for j, (text, t, gain) in enumerate(plan.get('voice', [])):
    aiff = os.path.join(os.path.dirname(os.path.abspath(out)), '_voice_%d.aiff' % j)
    subprocess.run(['say', '-v', plan.get('voice_name', 'Daniel'), '-r', '170', '-o', aiff, text], check=True)
    inputs += ['-i', aiff]
    k = len(inputs) // 2 - 1
    ms = int(round(t * 1000))
    fc.append('[%d:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=%ddB,adelay=%d|%d[v%d]' % (k, gain, ms, ms, j))
    labels.append('[v%d]' % j)
fc.append('%samix=inputs=%d:normalize=0:duration=first,atrim=0:%.3f,alimiter=limit=0.35:attack=2:release=60:level=false[a]' % (''.join(labels), len(labels), dur))
# pass 1: raw mix -> wav, measure integrated loudness
wav = os.path.join(os.path.dirname(os.path.abspath(out)), '_mix.wav')
subprocess.run([FF, '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(fc), '-map', '[a]', '-ar', '48000', wav], check=True)
log = subprocess.run([FF, '-i', wav, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float([l for l in log.splitlines() if l.strip().startswith('I:')][-1].split()[1])
# pass 2: exact gain to -14 LUFS, brick-wall limiter at -2.4 dBFS (peak stays <= -1.5 after AAC), mux
gain = -12.9 - I  # +1.1 dB: the final limiter takes about that back
cmd = [FF, '-v', 'error', '-y', '-i', video, '-i', wav, '-filter_complex',
       '[1:a]volume=%.2fdB,alimiter=limit=0.76:attack=1:release=50:level=false[a]' % gain,
       '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', out]
subprocess.run(cmd, check=True)
print('wrote', out, 'raw I %.1f LUFS, gain %+.1f dB' % (I, gain))
