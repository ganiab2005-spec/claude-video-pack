#!/usr/bin/env python3
"""Cut the shots in plan.json together, burn in captions, lay in the voice.

assemble.py plan.json voice.wav out.mp4 [--preview] [--music bed.wav]
Each shot: {"clip": path, "seconds": number, "caption": text, "key": [words]}.
Paths are relative to plan.json. Key words are drawn larger and in gold.
"""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path


def stamp(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def ass(shots):
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Alignment, MarginL, MarginR, MarginV, BorderStyle, Outline, Shadow
Style: Cap,PT Serif,64,&H00FFFFFF,&H00000000,&H90000000,1,2,70,70,330,1,0,3

[Events]
Format: Layer, Start, End, Style, Text
"""
    lines, t = [], 0.0
    for shot in shots:
        words = []
        for w in shot["caption"].split():
            if w.strip(",.:!?«»") in shot.get("key", []):
                words.append(r"{\fs92\c&H7ACBF0&}" + w + r"{\r}")
            else:
                words.append(w)
        lines.append(f"Dialogue: 0,{stamp(t)},{stamp(t + shot['seconds'])},Cap,{{\\fad(60,40)}}{' '.join(words)}")
        t += shot["seconds"]
    return head + "\n".join(lines) + "\n", t


def main():
    p = argparse.ArgumentParser()
    p.add_argument("plan")
    p.add_argument("voice")
    p.add_argument("out")
    p.add_argument("--preview", action="store_true")
    p.add_argument("--music")
    a = p.parse_args()
    root = Path(a.plan).resolve().parent
    shots = json.loads(Path(a.plan).read_text(encoding="utf-8"))["shots"]
    missing = [s["clip"] for s in shots if not (root / s["clip"]).exists()]
    if missing:
        raise SystemExit("Missing clips: " + ", ".join(missing))
    w, h = (720, 1280) if a.preview else (1080, 1920)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        inputs, chains = [], []
        for i, shot in enumerate(shots):
            # A clip shorter than its line holds its last frame instead of leaving a gap.
            inputs += ["-i", str(root / shot["clip"])]
            chains.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,"
                          f"tpad=stop_mode=clone:stop_duration={shot['seconds']},trim=duration={shot['seconds']},setpts=PTS-STARTPTS[v{i}]")
        text, total = ass(shots)
        (tmp / "caps.ass").write_text(text, encoding="utf-8")
        joined = "".join(f"[v{i}]" for i in range(len(shots)))
        chains.append(f"{joined}concat=n={len(shots)}:v=1:a=0,drawbox=y=1400:w=iw:h=300:color=black@0.42:t=fill,subtitles=caps.ass,scale={w}:{h}[v]")
        n = len(shots)
        inputs += ["-i", str(Path(a.voice).resolve())]
        if a.music:
            inputs += ["-i", str(Path(a.music).resolve())]
            chains.append(f"[{n + 1}:a]volume=0.12[bed];[{n}:a][bed]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]")
        else:
            chains.append(f"[{n}:a]loudnorm=I=-14:TP=-1.5[a]")
        out = str(Path(a.out).resolve())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(chains), "-map", "[v]", "-map", "[a]",
                        "-t", f"{total:.3f}", "-c:v", "libx264", "-crf", "21" if a.preview else "17", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", out], cwd=tmp, check=True)
    print("done", out, f"{total:.1f}s", f"{w}x{h}")


if __name__ == "__main__":
    main()
