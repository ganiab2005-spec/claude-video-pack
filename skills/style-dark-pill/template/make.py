#!/usr/bin/env python3
"""dark-pill: content.json -> final.mp4 (1080x1920, 30 fps, music bed + SFX on every card event, -14 LUFS).

usage: python make.py content.json OUT_DIR [--draft] [--no-render] [--no-audio] [--audio-only]  (--audio-only remixes the sound onto an existing video.mp4)
Needs: ghost env (ffmpeg, numpy), HyperFrames via ghost-editor/scripts/hf.sh, the ghost-editor sound library.
"""
import json, os, re, shutil, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.expanduser("~/.local/ghost-mamba/envs/ghost/bin")
FF = os.path.join(BIN, "ffmpeg")
HF = os.path.expanduser("~/.claude/skills/ghost-editor/scripts/hf.sh")
LIB = os.path.expanduser("~/.claude/skills/ghost-editor/library")
SR = 48000


def load(path):
    """any audio file -> mono float32 at SR"""
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def events(C):
    """(time, sfx, gain) for every visual event, mirroring the defaults in index.html."""
    ev = []; S = C["scenes"]
    for i, s in enumerate(S):
        t0 = s["t"]; ty = s["type"]
        if i > 0: ev.append((t0 - .06, "whoosh-cine", .55))
        if ty == "myth":
            if s.get("title"): ev.append((t0 + s.get("titleAt", .1), "whoosh-cine", .3))
            bt = t0 + s.get("bigAt", .2)
            ev += [(bt, "impact-1", .9), (bt, "pop-3", .5)] + ([(bt, "cinematic-cine-hit", .8)] if i == 0 else [])
            if s.get("strike"): ev.append((t0 + s["strike"].get("at", 1.1), "cc0-cartoon-zip", .7))
            if s.get("pill"): ev.append((t0 + s["pill"].get("at", 1), "pop-1", .9))
            if s.get("sub"): ev.append((t0 + s["sub"].get("at", 1.6), "whoosh-cine", .25))
        elif ty == "chart":
            ev.append((t0 + .3, "whoosh-cine", .3))
            for k in range(len(s["bars"])):
                ev.append((t0 + s.get("at", .45) + .12 * k, "pop-2", .45))
            if s.get("note"): ev.append((t0 + s["note"]["at"], "whoosh-cine", .25))
        elif ty == "tabs":
            ev.append((t0 + .13, "whoosh-cine", .35))
            for a in s.get("acts", []):
                ev.append((t0 + a["at"], "pop-1" if a.get("pop", True) else "click-1", .9))
                if a.get("pop", True): ev.append((t0 + a["at"], "impact-2", .35))
            if s.get("note"): ev.append((t0 + s["note"]["at"], "whoosh-cine", .25))
        elif ty == "list":
            for r in s["items"]:
                if r.get("at", 0) > 0:
                    ev.append((t0 + r["at"], "click-1", .9))
                    if r.get("bad"): ev.append((t0 + r["at"], "cc0-dark-sting", .5))
        elif ty == "split":
            ev.append((t0 + s.get("at", .15), "pop-3", .8))
            ev.append((t0 + s.get("growAt", 1.2), "cc0-riser-short", .35))
            ev.append((t0 + s.get("growAt", 1.2) + .1, "impact-2", .5))
            for st in s.get("then", []):
                ev += [(t0 + st["at"], "cc0-riser-short", .35), (t0 + st["at"] + .1, "impact-2", .5)]
            if s.get("note"): ev.append((t0 + s["note"]["at"], "whoosh-cine", .25))
        elif ty == "stack":
            ev.append((t0 + .15, "pop-1", .8))
            for k, ln in enumerate(s["lines"]):
                at = t0 + ln.get("at", .15 + .9 * k)
                ev.append((at, "whoosh-cine", .35))
                if ln.get("strike"): ev.append((at + ln.get("strikeAt", .6), "cc0-cartoon-zip", .7))
    ev.append((C["duration"] - 1.2, "cinematic-deep-boom", .5)) if C.get("endBoom", True) else None
    return ev


def mix(C, out_wav):
    dur = C["duration"]; n = int(SR * (dur + .3)); tt = np.arange(n) / SR
    sfx = np.zeros(n)
    cache = {}
    for t, name, g in events(C):
        if name not in cache: cache[name] = load(os.path.join(LIB, "sfx", name + ".wav"))
        s = cache[name]; s = s / max(1e-6, np.abs(s).max())
        i = max(0, int(t * SR)); j = min(n, i + len(s)); sfx[i:j] += g * s[: j - i]
    bed = np.zeros(n)
    m = C.get("music", {"file": "cyberpunk-city.mp3", "start": 0})
    if m:
        src = m["file"] if os.path.isabs(m["file"]) else os.path.join(LIB, "music", m["file"])
        a = load(src)[int(m.get("start", 0) * SR):]
        a = a[:n] if len(a) >= n else np.pad(a, (0, n - len(a)))
        rms = np.sqrt(np.mean(a[a != 0] ** 2)) if np.any(a) else 1
        a = a / rms * .07                                   # bed at a fixed RMS under the hits
        fade = np.clip(tt / .4, 0, 1) * np.clip((dur - tt) / 1.5, 0, 1)
        duck = np.ones(n)                                    # small dip under every hit
        for t, name, g in events(C):
            i = int(t * SR); duck[i: i + int(.25 * SR)] = np.minimum(duck[i: i + int(.25 * SR)], 1 - .25 * g)
        duck = np.convolve(duck, np.ones(960) / 960, "same")
        bed = a * fade * duck
    for v in C.get("voice", []):                            # optional pre-made voice files {file, t, gain}
        a = load(v["file"]); i = int(v["t"] * SR); j = min(n, i + len(a)); bed[i:j] += v.get("gain", 1) * a[: j - i]
    bus = bed + .85 * sfx                                    # hits ~5-8 dB over the bed
    bus = bus / max(1e-6, np.abs(bus).max()) * .9
    with wave.open(out_wav, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((bus * 32767).astype(np.int16).tobytes())


def main():
    src, out = sys.argv[1], sys.argv[2]; draft = "--draft" in sys.argv
    C = json.load(open(src)); os.makedirs(out, exist_ok=True)
    html = open(os.path.join(HERE, "index.html")).read()
    html = re.sub(r"/\*CONTENT\*/.*?/\*END\*/", lambda m: "/*CONTENT*/" + json.dumps(C, ensure_ascii=False) + "/*END*/", html, count=1, flags=re.S)
    html = re.sub(r'data-duration="[0-9.]+"', f'data-duration="{C["duration"]}"', html, count=1)
    open(os.path.join(out, "index.html"), "w").write(html)
    if os.path.abspath(out) != HERE:
        shutil.copytree(os.path.join(HERE, "assets"), os.path.join(out, "assets"), dirs_exist_ok=True)
    if C.get("video"):  # the talking-head file must sit under OUT_DIR/assets/
        assert C["video"].startswith("assets/"), "put the video in OUT_DIR/assets/ and reference it as assets/<file>"
    if "--no-render" in sys.argv: return
    envp = dict(os.environ, PATH=BIN + ":" + os.environ["PATH"])
    if "--audio-only" not in sys.argv: subprocess.run(["bash", HF, "render", "-o", "video.mp4"] + (["--quality", "draft"] if draft else []), cwd=out, env=envp, check=True)
    if "--no-audio" in sys.argv: return
    mix(C, os.path.join(out, "sound.wav"))
    pre = "acompressor=threshold=0.25:ratio=2.5:attack=5:release=150:makeup=1.5,alimiter=limit=0.8:level=false"
    r = subprocess.run([FF, "-hide_banner", "-i", os.path.join(out, "sound.wav"), "-af", pre + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"): r.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    vid = os.path.join(out, "video.mp4")
    has_a = "audio" in subprocess.run([BIN + "/ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", vid], capture_output=True, text=True).stdout
    fc = f"[1]{pre},{ln},aresample=48000[a]" if not has_a else f"[1]{pre},{ln},aresample=48000[m];[0:a][m]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]"
    subprocess.run([FF, "-v", "error", "-y", "-i", vid, "-i", os.path.join(out, "sound.wav"), "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(out, "final.mp4")], check=True)
    print("wrote", os.path.join(out, "final.mp4"))


if __name__ == "__main__":
    main()
