#!/usr/bin/env python3
"""Fill the ayah-storyboard template with a content.json.

  python3 fill.py                      # template/content.json -> template/index.html (in place)
  python3 fill.py my.json OUT_DIR      # -> OUT_DIR/index.html (+ OUT_DIR/assets/fonts copied)

Writes the JSON into the CONTENT block, sets data-duration and writes one <audio> tag per content.audio item
({"id","src","t","dur","vol"}; src relative to OUT_DIR). No network fetches at render time (HyperFrames rule)."""
import json, re, shutil, sys
from pathlib import Path

here = Path(__file__).resolve().parent
src_json = Path(sys.argv[1]) if len(sys.argv) > 1 else here / "content.json"
out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else here
c = json.loads(src_json.read_text(encoding="utf-8"))
html = (here / "index.html").read_text(encoding="utf-8")

blob = json.dumps(c, ensure_ascii=False).replace("</", "<\\/")
html = re.sub(r"/\*FILL:CONTENT\*/.*?/\*/FILL:CONTENT\*/", lambda m: "/*FILL:CONTENT*/window.CONTENT = " + blob + ";/*/FILL:CONTENT*/", html, flags=re.S)
fonts = (here / "assets" / "fonts" / "fonts.css").read_text(encoding="utf-8").replace("url(", "url(assets/fonts/")
html = re.sub(r"/\*FILL:FONTS\*/.*?/\*/FILL:FONTS\*/", lambda m: "/*FILL:FONTS*/\n" + fonts + "/*/FILL:FONTS*/", html, flags=re.S)
html = re.sub(r'(id="stage"[^>]*data-duration=")[^"]*"', lambda m: m.group(1) + str(c["duration"]) + '"', html)
tags = "".join(
    f'\n  <audio id="{a["id"]}" src="{a["src"]}" data-start="{a["t"]}" data-duration="{a["dur"]}" data-volume="{a.get("vol", 1)}"></audio>'
    for a in c.get("audio", []))
html = re.sub(r"<!--FILL:AUDIO-->.*?<!--/FILL:AUDIO-->", lambda m: "<!--FILL:AUDIO-->" + tags + "\n  <!--/FILL:AUDIO-->", html, flags=re.S)
if c.get("lang"):
    html = re.sub(r'<html lang="[^"]*">', f'<html lang="{c["lang"]}">', html)

out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "index.html").write_text(html, encoding="utf-8")
if out_dir.resolve() != here:
    shutil.copytree(here / "assets" / "fonts", out_dir / "assets" / "fonts", dirs_exist_ok=True)
print("wrote", out_dir / "index.html", "duration", c["duration"])
