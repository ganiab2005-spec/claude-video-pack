#!/usr/bin/env python3
"""countdown-quiz: content.json -> index.html (+ cues.json); --render also renders video, voice, ticks, -14 LUFS mix.

usage: python3 make.py [content.json] [--render out.mp4] [--draft] [--reuse-video]
Run inside the template folder (or a copy of it). Needs: ghost-editor hf.sh, ffmpeg, macOS `say` for the voice.
"""
import json, os, subprocess, sys, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
GHOST = os.path.expanduser('~/.local/ghost-mamba/envs/ghost/bin')
FF = shutil.which('ffmpeg', path=GHOST) or 'ffmpeg'
HF = os.path.expanduser('~/.claude/skills/ghost-editor/scripts/hf.sh')

TIMING = dict(period=6.35, img=0.07, imgFade=0.13, imgDur=0.35, q=0.10, qDur=0.43, ringIn=0.95, ringFadeIn=0.10,
              digit0=1.07, digit=1.0, digits=3, ringFadeOut=0.10, gap=0.16, ansDur=0.30, subAfter=-0.03, subFade=0.22,
              exitBefore=0.385, exitDur=0.37, ctaDur=0.60, ctaHold=2.90, tickLead=0.05, sayAfter=-0.10)
COLORS = dict(bg=['#bde4d7 0px', '#c6e9db 300px', '#ceebe0 600px', '#d4efe6 960px', '#dff4eb 1300px', '#e9f7f0 1800px', '#ecf7f2 1920px'],
              card='#fafcfb', cardEdge='#d4e7e0', stack='#e2edea', stackEdge='#d3e1de', ink='#0d2a26', sub='#81908b',
              handle='#698178', track='#d9eee5', arc='#38a37d', disc='#fdfdfd', digit='#0f2925')


def schedule(c):
    T = dict(TIMING, **c.get('timing', {}))
    t, out = c.get('start', 0.0), []
    for i, it in enumerate(c['items']):
        s = dict(S=t, instant=bool(it.get('instant')), img=t + T['img'], q=t + T['q'])
        if it.get('ring', True):
            s['ringIn'] = t + T['ringIn']
            s['digits'] = [t + T['digit0'] + k * T['digit'] for k in range(T['digits'])]
            s['ringOut'] = s['digits'][-1] + T['digit']
            reveal = s['ringOut'] + T['gap']
            period = it.get('hold', T['period'])
        else:
            reveal = t + it.get('revealAt', 1.0)
            period = it.get('hold', 3.0)
        s['ans'] = s['cta'] = reveal
        s['sub'] = reveal + T['ansDur'] + T['subAfter']
        last = i == len(c['items']) - 1
        if it.get('cta') or (last and c.get('lastExits') is False):
            s['exit'] = None
            s['end'] = reveal + T['ctaDur'] + T['ctaHold'] if it.get('cta') else t + period
        else:
            s['exit'] = t + period - T['exitBefore']
            s['end'] = t + period
        out.append(s)
        t += period
    return T, out


def build(path):
    c = json.load(open(path))
    T, S = schedule(c)
    c['timing'], c['schedule'] = T, S
    c['colors'] = dict(COLORS, **c.get('colors', {}))
    c.setdefault('offset', 0.0)
    c.setdefault('duration', round(S[-1]['end'] - c.get('start', 0.0) - c['offset'], 3))
    html = open(os.path.join(HERE, 'engine.html')).read()
    html = html.replace('/*CONTENT*/', json.dumps(c, ensure_ascii=False).replace('</', '<\\/'))
    html = html.replace('__DURATION__', str(c['duration']))
    folder = os.path.dirname(os.path.abspath(path))
    open(os.path.join(folder, 'index.html'), 'w').write(html)
    # sound cues (seconds on the output timeline)
    o, cues = c['offset'], []
    for it, s in zip(c['items'], S):
        for d in s.get('digits', []):
            cues.append(dict(t=d - T['tickLead'] - o, kind='tick'))
        if it.get('say'):
            cues.append(dict(t=s['ans'] + T['sayAfter'] - o, kind='say', text=it['say']))
        if it.get('sayQuestion'):
            cues.append(dict(t=s['q'] + 0.02 - o, kind='say', text=it['sayQuestion']))
    cues = [q for q in cues if 0 <= q['t'] < c['duration']]
    json.dump(dict(duration=c['duration'], voice=c.get('voice', 'Daniel'), cues=cues), open(os.path.join(folder, 'cues.json'), 'w'),
              ensure_ascii=False, indent=1)
    return folder, c


def sh(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)


def render(folder, c, out, draft, reuse=False):
    env = dict(os.environ, PATH=GHOST + ':' + os.environ['PATH'])
    silent = os.path.join(folder, '_video.mp4')
    if not (reuse and os.path.exists(silent)):
      sh(['bash', HF, 'render', '-o', silent] + (['--quality', 'draft'] if draft else []), cwd=folder, env=env)
    cues = json.load(open(os.path.join(folder, 'cues.json')))
    tmp = os.path.join(folder, '_snd'); os.makedirs(tmp, exist_ok=True)
    tick = os.path.join(tmp, 'tick.wav')
    # ~50 ms clock click, partials 2.1 + 3.4 kHz, fast decay (measured from the ref)
    sh([FF, '-v', 'error', '-y', '-f', 'lavfi', '-i',
        'aevalsrc=(0.8*sin(2*PI*2100*t)+0.5*sin(2*PI*3400*t)+0.25*sin(2*PI*5200*t))*exp(-t*95):s=48000:d=0.07', '-ac', '2', tick])
    ins, flt = [], []
    for i, q in enumerate(cues['cues']):
        if q['kind'] == 'tick':
            src = tick
        else:
            src = os.path.join(tmp, 'say%d.aiff' % i)
            sh(['say', '-v', cues['voice'], '-o', src, q['text']])
        ins += ['-i', src]
        ms = int(round(q['t'] * 1000))
        flt.append('[%d:a]aresample=48000,aformat=channel_layouts=stereo,adelay=%d|%d[a%d]' % (i, ms, ms, i))
    n = len(ins) // 2
    mix = os.path.join(tmp, 'mix.wav')
    flt.append(''.join('[a%d]' % i for i in range(n)) + 'amix=inputs=%d:normalize=0:duration=longest,apad,atrim=0:%s[m]' % (n, cues['duration']))
    sh([FF, '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(flt), '-map', '[m]', '-ar', '48000', mix])
    # loudness: the limiter eats the click peaks, so iterate gain -> limit -> measure until within 0.3 LU of -14
    def lufs(f):
        r = subprocess.run([FF, '-hide_banner', '-i', f, '-af', 'loudnorm=I=-14:TP=-1:print_format=json', '-f', 'null', '-'],
                           capture_output=True, text=True).stderr
        return float(json.loads(r[r.rindex('{'):r.rindex('}') + 1])['input_i'])
    lim = os.path.join(tmp, 'mix_lim.wav')
    gain = -14.0 - lufs(mix)
    for _ in range(5):
        sh([FF, '-v', 'error', '-y', '-i', mix, '-af', 'volume=%.2fdB,alimiter=limit=0.89:level=false' % gain, lim])
        err = -14.0 - lufs(lim)
        if abs(err) < 0.3:
            break
        gain += err
    sh([FF, '-v', 'error', '-y', '-i', silent, '-i', lim, '-map', '0:v', '-map', '1:a',
        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out])
    print('rendered', out, 'gain %.1f dB' % gain)


if __name__ == '__main__':
    args = sys.argv[1:]
    path = args[0] if args and not args[0].startswith('--') else os.path.join(HERE, 'content.json')
    folder, c = build(path)
    print('wrote', os.path.join(folder, 'index.html'), 'duration', c['duration'])
    if '--render' in args:
        out = os.path.abspath(args[args.index('--render') + 1])
        render(folder, c, out, '--draft' in args, '--reuse-video' in args)
