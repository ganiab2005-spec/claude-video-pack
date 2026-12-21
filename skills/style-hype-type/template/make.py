#!/usr/bin/env python3
"""Hype Type: content.json -> final.mp4 (1080x1920, 30 fps, SFX + optional British TTS, -14 LUFS).

usage: python3 make.py content.json OUT_DIR [--draft] [--no-render]
Needs: ffmpeg (ghost env), numpy (ghost env python), macOS `say` for the optional voice lines.
"""
import json, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.expanduser("~/.local/ghost-mamba/envs/ghost/bin")
FF = os.path.join(BIN, "ffmpeg")
HF = os.path.expanduser("~/.claude/skills/ghost-editor/scripts/hf.sh")
SR = 48000


def env_exp(n, k):
    return np.exp(-np.arange(n) / (SR * k))


def synth():
    """Hype SFX kit, synthesized (no samples)."""
    rng = np.random.default_rng(3)
    t = lambda s: np.arange(int(SR * s)) / SR
    kit = {}
    # sub boom: 55 -> 38 Hz sine drop + click
    tt = t(.55); f = 38 + 30 * np.exp(-tt * 9)
    kit["boom"] = .95 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(len(tt), .16) + .25 * rng.normal(0, 1, len(tt)) * env_exp(len(tt), .006)
    # soft boom for stack lines
    kit["thump"] = .55 * kit["boom"][: int(SR * .3)] * env_exp(int(SR * .3), .08)
    # whoosh: band-passed noise swelling then fading
    tt = t(.32); n = rng.normal(0, 1, len(tt)); n = np.convolve(n, np.ones(18) / 18, "same") - np.convolve(n, np.ones(90) / 90, "same")
    kit["whoosh"] = .9 * n * np.sin(np.pi * np.clip(tt / .32, 0, 1)) ** 2
    # tick: 2.4 kHz blip
    tt = t(.05); kit["tick"] = .45 * np.sin(2 * np.pi * 2400 * tt) * env_exp(len(tt), .012)
    # glitch crunch: gated bit-crushed noise
    tt = t(.14); g = (np.floor(tt * 90) % 2); kit["glitch"] = .5 * np.round(rng.normal(0, 1, len(tt)) * 3) / 3 * g * env_exp(len(tt), .06)
    # laser zap: fast downward sweep
    tt = t(.18); f = 3200 * np.exp(-tt * 14) + 300
    kit["zap"] = .35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(len(tt), .07)
    # riser: noise + rising tone over .5 s
    tt = t(.5); f = 200 + 900 * (tt / .5) ** 2
    kit["riser"] = (.25 * rng.normal(0, 1, len(tt)) * (tt / .5) ** 2 + .25 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (tt / .5))
    return kit


def events(C):
    ev = []
    S = C["screens"]
    for i, sc in enumerate(S):
        t0 = sc["t"]; t1 = S[i + 1]["t"] if i + 1 < len(S) else C["duration"]
        fx = sc.get("fx", "cut"); bg = sc.get("bg", "black")
        if fx in ("slam", "stagger", "stretch"): ev.append((t0, "boom", 1.0 if bg == "red" else .8))
        if fx == "glitch": ev += [(t0, "boom", .8), (t0, "glitch", .8)]
        if fx in ("slide", "stretch"): ev.append((t0 - .04, "whoosh", .8))
        if fx == "cut": ev.append((t0, "thump", .8))
        if fx == "drop":
            for j, l in enumerate(sc.get("lines", [])):
                at = l.get("at", 0 if j == 0 else min(.3 * j, (t1 - t0) * .6))
                ev.append((t0 + at, "boom" if j == 0 else "thump", .8))
        if fx == "stagger": ev += [(t0 + .033 * k, "tick", .35) for k in range(0, 6)]
        for a in sc.get("accents", []): ev.append((t0 + a.get("at", .3), "tick", .8))
        if sc.get("strike"): ev.append((t0 + sc["strike"].get("at", .3), "zap", .9))
        ex = sc.get("exit", "cut")
        if ex == "zoom": ev.append((t1 - .5, "riser", .9))
        if ex == "whip": ev.append((t1 - .14, "whoosh", 1.0))
    return ev


def mix(C, out_wav, workdir):
    kit = synth(); dur = C["duration"]; n = int(SR * (dur + .5))
    bus = np.zeros(n)
    for t, name, g in events(C):
        s = kit[name]; i = max(0, int(t * SR)); j = min(n, i + len(s)); bus[i:j] += g * s[: j - i]
    # drone bed (beatless, held ~110/250/600 Hz), ducked 0.2 s before each 'section' marker
    if C.get("bed", True):
        tt = np.arange(n) / SR
        bed = (.5 * np.sin(2 * np.pi * 55 * tt) + .35 * np.sin(2 * np.pi * 110.5 * tt) + .2 * np.sin(2 * np.pi * 250 * tt) * (1 + .3 * np.sin(2 * np.pi * .13 * tt))
               + .1 * np.sin(2 * np.pi * 600 * tt) * (1 + .5 * np.sin(2 * np.pi * .21 * tt)))
        gate = np.ones(n)
        for d in C.get("dropouts", []):
            gate[int(d * SR): int((d + .22) * SR)] = 0
        gate = np.convolve(gate, np.ones(480) / 480, "same")
        bus += .07 * bed * gate * np.clip(tt / .3, 0, 1)
    # optional voice lines (macOS say, British by default)
    for v in C.get("voice", []):
        aiff = os.path.join(workdir, "v.aiff"); wavp = os.path.join(workdir, "v.wav")
        subprocess.run(["say", "-v", v.get("voice", "Daniel"), "-r", str(v.get("rate", 170)), "-o", aiff, v["text"]], check=True)
        subprocess.run([FF, "-v", "error", "-y", "-i", aiff, "-ar", str(SR), "-ac", "1", wavp], check=True)
        with wave.open(wavp) as w: s = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
        i = int(v["t"] * SR); j = min(n, i + len(s)); bus[i:j] += v.get("gain", 1.6) * s[: j - i]
    bus = np.clip(bus / max(1e-6, np.abs(bus).max()) * .9, -1, 1)
    with wave.open(out_wav, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((bus * 32767).astype(np.int16).tobytes())


def main():
    src, out = sys.argv[1], sys.argv[2]; draft = "--draft" in sys.argv
    C = json.load(open(src)); os.makedirs(out, exist_ok=True)
    html = open(os.path.join(HERE, "index.html")).read()
    html = re.sub(r"/\*CONTENT\*/.*?/\*END\*/", lambda m: "/*CONTENT*/" + json.dumps(C, ensure_ascii=False) + "/*END*/", html, count=1, flags=re.S)
    html = re.sub(r'data-duration="[0-9.]+"', f'data-duration="{C["duration"]}"', html, count=1)
    open(os.path.join(out, "index.html"), "w").write(html)
    if "--no-render" in sys.argv: return
    envp = dict(os.environ, PATH=BIN + ":" + os.environ["PATH"])
    subprocess.run(["bash", HF, "render", "-o", "video.mp4"] + (["--quality", "draft"] if draft else []), cwd=out, env=envp, check=True)
    mix(C, os.path.join(out, "sfx.wav"), out)
    # compress the hits (SFX are peaky), then two-pass loudnorm to -14 LUFS
    pre = "acompressor=threshold=0.06:ratio=8:attack=1:release=80:makeup=6,alimiter=limit=0.7:level=false"
    r = subprocess.run([FF, "-hide_banner", "-i", os.path.join(out, "sfx.wav"), "-af", pre + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"): r.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run([FF, "-v", "error", "-y", "-i", os.path.join(out, "video.mp4"), "-i", os.path.join(out, "sfx.wav"),
                    "-filter_complex", f"[1]{pre},{ln},aresample=48000[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(out, "final.mp4")], check=True)
    print("wrote", os.path.join(out, "final.mp4"))


if __name__ == "__main__":
    main()
