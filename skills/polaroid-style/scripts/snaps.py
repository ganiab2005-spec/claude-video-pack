"""Review stills -> ../hf/snap: every word behind the speaker while fully lit, the card sections, the script words and
the two special placements; then compare_NN_WORD.jpg = our still | the two reference frames of ref_behind/.

  python3 snaps.py
"""
import json, os, subprocess, unicodedata
from PIL import Image

CLI = os.path.expanduser("~/.claude/skills/hyperframes/scripts/plugin-cli.mjs")
OUT = os.path.abspath("../hf/snap")
back = [e for e in json.load(open("layout.json")) if e["kind"] == "back"]
other = [5.4, 22.9, 23.7, 51.9, 59.6, 69.1, 96.3, 102.4, 111.15, 111.7]  # beside the face, cards, script words, above the book
ts = sorted([round(e["t0"] + 0.9, 3) for e in back] + other)
subprocess.run(["node", CLI, "snapshot", "--at", ",".join(map(str, ts)), "--no-end", "-o", OUT], cwd="../hf", check=True)
refs = [Image.open(f"../ref_behind/{n}").convert("RGB").resize((540, 960)) for n in ("ref_0.4.png", "ref_22.4.png")]
for k, e in enumerate(back):
    t = round(e["t0"] + 0.9, 3)
    f = next(n for n in os.listdir(OUT) if n.endswith(f"-at-{('%.3f' % t).rstrip('0').rstrip('.')}s.png"))
    sheet = Image.new("RGB", (540 * 3, 960))
    for i, im in enumerate([Image.open(f"{OUT}/{f}").convert("RGB").resize((540, 960))] + refs): sheet.paste(im, (540 * i, 0))
    name = unicodedata.normalize("NFKD", e["text"].replace("İ", "I")).encode("ascii", "ignore").decode()
    sheet.save(f"{OUT}/compare_{k + 1:02d}_{name}.jpg", quality=90)
print(len(ts), "stills,", len(back), "compare sheets ->", OUT)
