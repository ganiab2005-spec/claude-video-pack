"""Build the icon-ladder sound from content.json: one TTS word per row on its reveal (macOS `say`), SFX on the
visual events (start, question), no music, loudness-normalised. Usage: python audio.py <folder> -> <folder>/build/mix.wav"""
import json, os, subprocess, sys
FF = os.path.expanduser('~/.local/ghost-mamba/envs/ghost/bin/ffmpeg')
d = os.path.abspath(sys.argv[1]); b = os.path.join(d, 'build'); os.makedirs(b, exist_ok=True)
C = json.load(open(os.path.join(d, 'content.json'))); A = C['audio']; T = C['timing']
n = len(C['rows']); q_at = T['first'] + T['step'] * (n - 1); total = q_at + T['qDur'] + T['hold']
events = []  # (file, at_seconds, gain_db)
for i, r in enumerate(C['rows']):
    t0 = T['first'] + T['step'] * i
    text = r.get('say') or (None if r.get('question') else r.get('word'))
    if r.get('question') and A.get('sayQuestion'): text = r.get('answer')
    if not text: continue
    raw = os.path.join(b, f'v{i}.aiff'); wav = os.path.join(b, f'v{i}.wav')
    subprocess.run(['say', '-v', A['voice'], '-r', str(A.get('voiceRate', 150)), '-o', raw, text], check=True)
    # trim the leading silence so the word starts on the reveal
    subprocess.run([FF, '-v', 'error', '-y', '-i', raw, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,aresample=48000',
                    '-ac', '2', wav], check=True)
    events.append((wav, t0 + A.get('voiceOffset', 0.05), A.get('voiceGainDb', 0)))
for s in A.get('sfx', []):
    at = {'start': T['first'], 'question': q_at}.get(s['at'], s['at'])
    events.append((os.path.join(d, s['file']), float(at), s.get('gainDb', 0)))
args = [FF, '-v', 'error', '-y', '-f', 'lavfi', '-t', f'{total:.3f}', '-i', 'anullsrc=r=48000:cl=stereo']
fil = []
for k, (f, at, g) in enumerate(events):
    args += ['-i', f]
    ms = int(round(at * 1000))
    fil.append(f'[{k+1}]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[e{k}]')
mix = '[0]' + ''.join(f'[e{k}]' for k in range(len(events)))
fil.append(f'{mix}amix=inputs={len(events)+1}:normalize=0:duration=first[out]')
pre = os.path.join(b, 'pre.wav')
args += ['-filter_complex', ';'.join(fil), '-map', '[out]', '-ar', '48000', pre]
subprocess.run(args, check=True)
# loudness: measure integrated LUFS, apply the difference as gain + a true-peak limiter (2 passes: short sparse
# speech makes one-pass loudnorm undershoot)
def lufs(f):
    e = subprocess.run([FF, '-hide_banner', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float([l for l in e.splitlines() if l.strip().startswith('I:')][-1].split()[1])
target = A.get('lufs', -14); src = pre
for k in range(4):
    g = target - lufs(src); out = os.path.join(b, f'mix{k}.wav')
    subprocess.run([FF, '-v', 'error', '-y', '-i', src, '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:level=false', out], check=True)
    src = out
os.replace(src, os.path.join(b, 'mix.wav'))
print('LUFS', round(lufs(os.path.join(b, 'mix.wav')), 1))
print('mix ->', os.path.join(b, 'mix.wav'), f'{total:.2f}s', len(events), 'events')
