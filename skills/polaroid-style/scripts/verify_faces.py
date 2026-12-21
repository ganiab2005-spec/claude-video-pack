"""Pixel tests of the face rule on rendered frames.

1) Front text. Renders the text-only variant (work/hf_text, front text on mid grey) with `hyperframes snapshot` at the
   time of every face box in faces.json, then counts text pixels (anything that differs from the grey, so glows and
   shadows count) inside the face box padded by PAD px. Must be none.
2) Words behind the speaker. Renders them alone (work/hf_behind, white on black, no glow) while each one is fully lit,
   and holds every frame against the alpha of the cutout (hf/assets/matte.webm) at the same instant: the share of the
   word and of each letter the speaker leaves visible, word pixels that would show on the face (inside the face box
   where the cutout is not opaque: must be none), and the lowest cutout alpha inside the face (the inner 70% of the box; a hole there would let the word through).

  python3 build_hf.py text && python3 build_hf.py behind && python3 verify_faces.py [front|behind] [t0 t1]
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image

PAD = 40
CLI = os.path.expanduser("~/.claude/skills/hyperframes/scripts/plugin-cli.mjs")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
part = args.pop(0) if args and args[0] in ("front", "behind") else ""
t0, t1 = (float(args[0]), float(args[1])) if len(args) > 1 else (0, 1e9)
faces = [f for f in json.load(open("faces.json")) if t0 <= f["t"] <= t1]
name = lambda out, t: f"{out}/at-{('%.3f' % t).rstrip('0').rstrip('.')}s.png"

def snap(proj, out, ts):
    if "--measure-only" in sys.argv: return
    for i in range(0, len(ts), 120):
        subprocess.run(["node", CLI, "snapshot", "--at", ",".join(str(t) for t in ts[i:i + 120]), "--no-end", "--keep", "-o", out], cwd=proj, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("rendered", min(i + 120, len(ts)), "/", len(ts), flush=True)

if part != "behind":
    OUT = os.path.abspath("../work/verify")
    snap("../work/hf_text", OUT, [f["t"] for f in faces])
    yy, xx = np.mgrid[0:1920, 0:1080]
    bad, closest, with_text = [], (1e9, None), 0
    for f in faces:
        im = np.asarray(Image.open(name(OUT, f["t"])).convert("RGB")).astype(int)
        ink = np.abs(im - 128).max(axis=2) > 1          # any text, glow or shadow pixel
        if not ink.any(): continue
        with_text += 1
        x0, y0, x1, y1 = f["box"]
        inside = ink[max(0, y0 - PAD):y1 + PAD, max(0, x0 - PAD):x1 + PAD].sum()
        d = np.hypot(np.maximum(np.maximum(x0 - xx, xx - x1), 0), np.maximum(np.maximum(y0 - yy, yy - y1), 0))[ink].min()
        if inside: bad.append((f["t"], int(inside)))
        if d < closest[0]: closest = (float(d), f["t"])
    print(f"FRONT: {len(faces)} face frames, {with_text} with text on screen")
    print("frames with text pixels inside the padded face box:", bad or "none")
    print(f"closest text pixel to a face box: {closest[0]:.1f} px at t={closest[1]} (pad is {PAD})")

if part != "front":
    from matte_alpha import alpha
    OUT = os.path.abspath("../work/verify_behind")
    words = [e for e in json.load(open("layout.json")) if e["kind"] == "back"]
    for e in words:  # fully lit from 0.5 s after its start (the last letter's flash is over 0.5 s later) until its exit starts
        e["faces"] = [f for f in faces if e["t0"] + 0.55 <= f["t"] <= e["t1"] - 0.2]
    snap("../work/hf_behind", OUT, [f["t"] for e in words for f in e["faces"]])
    yy, xx = np.mgrid[0:1920, 0:1080]
    print("BEHIND: word, frames, visible share of the word (lowest / mean), least visible letter, word px on the face, lowest alpha inside the face")
    for e in words:
        rows, lets, on_face, hole = [], {}, 0, 255
        for f in e["faces"]:
            ink = np.asarray(Image.open(name(OUT, f["t"])).convert("L")).astype(float) / 255
            a = alpha(round(f["t"] * 30), 1, "1080:1920")[0].astype(float) / 255
            show = ink * (1 - a)
            rows.append(show.sum() / ink.sum())
            sc = 1 + 0.035 * (f["t"] - e["t0"]) / (e["t1"] - e["t0"])   # the word drifts up in scale about its centre
            xs = [round(e["cx"] + (x - e["cx"]) * sc) for x in e["letters"]]
            for k, c in enumerate(e["text"]):
                lets.setdefault(k, []).append(show[:, xs[k]:xs[k + 1]].sum() / ink[:, xs[k]:xs[k + 1]].sum())
            x0, y0, x1, y1 = f["box"]
            on_face += int((show[y0:y1, x0:x1] > 0.2).sum())
            hole = min(hole, int(a[((xx - (x0 + x1) / 2) / (x1 - x0)) ** 2 + ((yy - (y0 + y1) / 2) / (y1 - y0)) ** 2 <= 0.35 ** 2].min() * 255))  # the inner 70% of the face
        k = min(lets, key=lambda k: min(lets[k]))
        print(f'{e["text"]:10s} {len(rows):2d}  {min(rows):.0%} / {np.mean(rows):.0%}   {e["text"][k]} {min(lets[k]):.0%}   on face: {on_face}   alpha: {hole}'
              + ("   " + " ".join(f"{c}{min(lets[i]):.0%}" for i, c in enumerate(e["text"]))))
