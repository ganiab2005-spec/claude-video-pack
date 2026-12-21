"""style-chalkboard: build a reel from content.json.

usage:  python make.py <project_dir> [--draft] [--no-render]
  <project_dir> holds content.json. The template (index.html, assets/) is copied in if missing.
  Steps: patch data-duration + emoji <video> clips -> HyperFrames render (out.mp4, silent)
         -> SFX track from content.json "sfx" ("auto" = derived from the marks, or a list) mixed to -14 LUFS
         -> final.mp4 (1080x1920, 30 fps, AAC) + sheet.jpg (1 fps contact sheet).
"""
import json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.expanduser("~/.local/ghost-mamba/envs/ghost/bin")
FF, FP = f"{BIN}/ffmpeg", f"{BIN}/ffprobe"
HF = os.path.expanduser("~/.claude/skills/ghost-editor/scripts/hf.sh")
SFX = os.path.expanduser("~/.claude/skills/ghost-editor/library/sfx")
T_DEF = dict(perLetter=0.165, wordGap=0.12, unwrite=0.30, pulse=0.95, textOut=0.5)


def run(cmd, **kw):
    print("+", " ".join(cmd) if isinstance(cmd, list) else cmd)
    return subprocess.run(cmd, check=True, **kw)


def prep(d, C):
    if os.path.abspath(d) != HERE:
        shutil.copy(f"{HERE}/index.html", f"{d}/index.html")
        os.makedirs(f"{d}/assets", exist_ok=True)
        for f in ("plate.png",):
            shutil.copy(f"{HERE}/assets/{f}", f"{d}/assets/{f}")
        shutil.copytree(f"{HERE}/assets/fonts", f"{d}/assets/fonts", dirs_exist_ok=True)
    html = open(f"{d}/index.html", encoding="utf-8").read()
    html = re.sub(r'data-duration="[\d.]+" data-fps', f'data-duration="{C["duration"]}" data-fps', html, count=1)
    html = re.sub(r"\n  <!-- emoji:begin -->.*?<!-- emoji:end -->", "", html, flags=re.S)
    vids = []
    for si, s in enumerate(C["scenes"]):
        for ei, e in enumerate(s.get("emoji", [])):
            name = f"assets/emoji_{si}_{ei}.webm"   # one file per clip: HyperFrames never plays a media file twice
            src = os.path.expanduser(e["file"])
            if not os.path.isabs(src):   # relative to the job folder, else to the template (assets/mind-blown.webm)
                src = os.path.join(d, src) if os.path.exists(os.path.join(d, src)) else os.path.join(HERE, src)
            shutil.copy(src, f"{d}/{name}")
            vids.append(f'<video id="emoji_{si}_{ei}" class="clip emoji" src="{name}" data-start="{e["at"]}" '
                        f'data-duration="{e.get("dur", 1.0)}" muted playsinline style="left:{e.get("x", 404)}px;top:{e.get("y", 1120)}px"></video>')
    block = "\n  <!-- emoji:begin -->\n  " + "\n  ".join(vids) + "\n  <!-- emoji:end -->" if vids else ""
    html = html.replace('  <!-- emoji videos (optional) are written here by the build step: see README -->',
                        '  <!-- emoji videos (optional) are written here by the build step: see README -->' + block, 1)
    open(f"{d}/index.html", "w", encoding="utf-8").write(html)


def auto_events(C):
    """SFX on the visual events (the reference itself has voice only; these replace it quietly)."""
    T = {**T_DEF, **C.get("timing", {})}
    ev = []
    for s in C["scenes"]:
        if s.get("card"):
            if s.get("enter") == "pulse":
                pass
            else:
                ev.append(("whoosh-2.wav", s.get("cardAt", s["start"]), 0.9, 0.22))
            for h in s["card"].get("highlights", []):
                ev.append(("marker-scribble.wav", h["at"], min(0.54, h.get("dur", 1.0)), 0.30))
            if s.get("exit") == "pulse":
                ev.append(("whoosh-2.wav", s["end"] - T["pulse"] / 2, 0.9, 0.18))
        for a in s.get("arrows", []):
            ev.append(("marker-scribble.wav", max(0, a["at"]), 0.35, 0.40))
        for n in s.get("notes", []):
            words = n["text"].split(" ")
            pl = n.get("perLetter", T["perLetter"])
            dur = sum(len(w) for w in words) * pl + (len(words) - 1) * T["wordGap"]
            t0 = max(0.0, n["at"]); dur -= t0 - n["at"]
            ev.append(("pencil-write.wav", t0, max(0.2, dur), 0.55))
            if n.get("underline"):
                ev.append(("marker-scribble.wav", n.get("ulAt", n["at"] + dur + 0.47), 0.4, 0.45))
            if n.get("out") is not None:
                ev.append(("marker-scribble.wav", n["out"], T["unwrite"], 0.22))
        for e in s.get("emoji", []):
            ev.append(("pop-1.wav", e["at"], 0.22, 0.5))
    return ev


def audio(d, C):
    ev = auto_events(C) if C.get("sfx", "auto") == "auto" else [(x["file"], x["at"], x.get("dur", 1.0), x.get("vol", 0.5)) for x in C["sfx"]]
    if not ev:
        return None
    inputs, parts = [], []
    for i, (f, at, dur, vol) in enumerate(ev):
        path = f if os.path.isabs(f) else f"{SFX}/{f}"
        inputs += ["-i", path]
        fo = min(0.12, dur / 3)
        parts.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:{dur:.3f},asetpts=N/SR/TB,"
                     f"afade=t=in:d=0.02,afade=t=out:st={max(0, dur - fo):.3f}:d={fo:.3f},volume={vol},adelay={int(at * 1000)}:all=1[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(ev))) + f"amix=inputs={len(ev)}:normalize=0:duration=longest,apad,atrim=0:{C['duration']}[m]"
    raw = f"{d}/sfx_raw.wav"
    run([FF, "-v", "error", "-y", *inputs, "-filter_complex", ";".join(parts) + ";" + mix, "-map", "[m]", raw])
    # two-pass loudnorm to -14 LUFS integrated
    r = subprocess.run([FF, "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    out = f"{d}/sfx.wav"
    run([FF, "-v", "error", "-y", "-i", raw, "-af", af, "-ar", "48000", out])
    return out


def main():
    d = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else HERE)
    C = json.load(open(f"{d}/content.json", encoding="utf-8"))
    prep(d, C)
    if "--no-render" not in sys.argv:
        q = ["--quality", "draft"] if "--draft" in sys.argv else []
        env = {**os.environ, "PATH": f"{BIN}:{os.environ['PATH']}"}
        run(["bash", HF, "render", "-o", "out.mp4", *q], cwd=d, env=env)
    a = audio(d, C)
    final = f"{d}/final.mp4"
    if a:
        run([FF, "-v", "error", "-y", "-i", f"{d}/out.mp4", "-i", a, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
             "-c:a", "aac", "-b:a", "192k", "-shortest", final])
    else:
        shutil.copy(f"{d}/out.mp4", final)
    run([FF, "-v", "error", "-y", "-i", final, "-vf", "fps=1,scale=270:480,tile=6x4:padding=6:color=white", "-frames:v", "1", f"{d}/sheet.jpg"])
    print("done:", final)


if __name__ == "__main__":
    main()
