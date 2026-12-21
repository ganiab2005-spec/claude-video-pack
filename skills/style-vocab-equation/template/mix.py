#!/usr/bin/env python3
"""Sound for a vocab-equation reel: TTS (macOS `say`) of each pill word ON the pill cut (like the ref, where the speaker
says the word as the pill appears), optional soft pop on the pill, optional soft pad bed; master -14 LUFS; mux.
usage: mix.py <content.json> <silent.mp4> <out.mp4>"""
import json, os, subprocess, sys, tempfile

FF = os.path.expanduser('~/.local/ghost-mamba/envs/ghost/bin/ffmpeg')
SR = 44100


def run(a):
    subprocess.run([FF, '-v', 'error', '-y'] + a, check=True)


def note(n):
    return 440 * 2 ** ((n - 69) / 12)


def make_bed(path, dur):  # soft sine pad, 4 chords x 4 s (Cmaj7 Am7 Fmaj7 G6), from the account's day-1 kit
    chords = [[48, 52, 55, 59], [45, 48, 52, 55], [41, 45, 48, 52], [43, 47, 50, 52]]
    c = 'mod(floor(t/4),4)'
    pick = lambda v, i: f"if(eq({i},0),{v[0]:.3f},if(eq({i},1),{v[1]:.3f},if(eq({i},2),{v[2]:.3f},{v[3]:.3f})))"
    pad = '+'.join(f"sin(2*PI*{pick([note(ch[k]) for ch in chords], c)}*t)" for k in range(4))
    env = "min(1,mod(t,4)/0.5)*min(1,(4-mod(t,4))/0.5)"
    run(['-f', 'lavfi', '-i', f"aevalsrc='0.06*({pad})*{env}':s={SR}:d={dur + .5}", '-af',
         f"lowpass=f=2000,aecho=0.8:0.5:240:0.25,afade=t=in:d=0.6,afade=t=out:st={dur - 1.2:.2f}:d=1.2,atrim=0:{dur}", '-ac', '2', path])


def main():
    cj, silent, out = sys.argv[1:4]
    C = json.load(open(cj)); A = C.get('audio', {}); D = {'len': 2.4, 'pillAt': 1.6, **C.get('item', {})}
    tmp = tempfile.mkdtemp()
    dur = float(subprocess.run([FF.replace('ffmpeg', 'ffprobe'), '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', silent],
                               capture_output=True, text=True).stdout)
    args, chains, n = [], [], 0
    if A.get('bed', True):
        make_bed(f'{tmp}/bed.wav', dur); args += ['-i', f'{tmp}/bed.wav']; chains.append(f'[{n}:a]volume=-9dB[a{n}]'); n += 1
    else:
        args += ['-f', 'lavfi', '-t', str(dur), '-i', f'anullsrc=r={SR}:cl=stereo']; chains.append(f'[{n}:a]anull[a{n}]'); n += 1
    pop = f'{tmp}/pop.wav'
    run(['-f', 'lavfi', '-i', f"aevalsrc='0.7*sin(2*PI*(300*t+10*(1-exp(-60*t))))*exp(-35*t)':s={SR}:d=0.16",
         '-af', 'lowpass=f=5000,afade=t=out:st=0.13:d=0.03', pop])
    t = 0.0
    for i, it in enumerate(C['items']):
        if it.get('word'):
            tp = t + it.get('pillAt', D['pillAt']); ms = int(tp * 1000)
            say = it.get('say', it['word'])
            if say:
                aiff, wav = f'{tmp}/w{i}.aiff', f'{tmp}/w{i}.wav'
                subprocess.run(['say', '-v', A.get('voice', 'Daniel'), '-o', aiff, say], check=True)
                run(['-i', aiff, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,aresample=44100', '-ac', '2', wav])
                args += ['-i', wav]; chains.append(f'[{n}:a]adelay={ms}|{ms}[a{n}]'); n += 1
            if A.get('pop', True):
                args += ['-i', pop]; chains.append(f'[{n}:a]aformat=channel_layouts=stereo,volume=-12dB,adelay={ms}|{ms}[a{n}]'); n += 1
        t += it.get('len', D['len'])
    chains.append(''.join(f'[a{k}]' for k in range(n)) + f'amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.3:attack=3:release=60:level=disabled[m]')
    raw = f'{tmp}/raw.wav'
    run(args + ['-filter_complex', ';'.join(chains), '-map', '[m]', raw])
    def lufs(f):
        p = subprocess.run([FF, '-hide_banner', '-i', f, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
        return float(json.loads(p[p.rindex('{'):p.rindex('}') + 1])['input_i'])
    gain = -14.0 - lufs(raw)                 # static gain + true-peak limiter (-1.5 dBTP); repeat until -14 +-0.3
    for _ in range(5):
        run(['-i', raw, '-af', f'volume={gain:.2f}dB,alimiter=limit=0.7:attack=1:release=50:level=disabled', '-ar', str(SR), f'{tmp}/mix.wav'])
        err = -14.0 - lufs(f'{tmp}/mix.wav')
        if abs(err) < 0.3: break
        gain += err
    run(['-i', silent, '-i', f'{tmp}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
         '-shortest', '-movflags', '+faststart', out])
    print('ok', out)


if __name__ == '__main__':
    main()
