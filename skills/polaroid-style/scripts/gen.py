"""Builds the aspan compose spec in the polaroid/kinetic-caption style. SECTIONS and SCRIPT are per video (values below are from the Claude-skills reel)."""
import json, sys
from PIL import ImageFont

d = json.load(open("timeline.json"))
W, H = 1080, 1920
TOTAL = round(d["total"], 3)
words = [w for w in d["words"]]
for i, w in enumerate(words):
    w["i"] = i
    w["END"] = words[i + 1]["T"] if i + 1 < len(words) else TOTAL

# card sections (output seconds) and the polaroids that drop in them: (word index time, image, x, y, rot)
SECTIONS = [  # skill cards while he explains what a skill is (output seconds)
    (17.66, 27.62, [(17.75, "humanizer", 300, 400, -7), (19.35, "hyperframes", 780, 520, 6), (21.05, "ghost-editor", 320, 800, -4),
                    (23.05, "gemini-images", 790, 840, 5), (24.62, "wrap-up", 540, 560, 3)]),
]
def in_cards(t):
    return any(a <= t < b for a, b, _ in SECTIONS)

ACCENTS = [  # colour, glow colour; script words get the gold Lobster look
    ("#FFD45C", "#FFB300"), ("#7CFFC0", "#1FE08A"), ("#F7A1FF", "#D84DF0"), ("#FF6B7A", "#FF2A44"), ("#C9B5FF", "#8A5CFF")]
SCRIPT = {"нәтижелеріңізге", "«скилл»"}
TRUP = lambda t: t.upper()
HITS = [0, .081, .151, .232, .294, .383, .437]  # polaroid-bigword-type.wav ticks; first tick 0.080 s into the file
def type_on(n):
    return 0.073 if n <= 7 else round(0.5 / (n - 1), 3)

f_small = ImageFont.truetype("arimo-700.ttf", 60)
clean = lambda s: s.strip("«»,.?!")

texts, overlays, sfx = [], [], []

# --- phrases: break on punctuation, a key word, more than 3 words, or a section change
phrases, cur = [], []
for w in words:
    if w.get("key"):
        if cur: phrases.append(cur); cur = []
        phrases.append([w]); continue
    if cur and (len(cur) >= 3 or in_cards(cur[0]["T"]) != in_cards(w["T"])):
        phrases.append(cur); cur = []
    cur.append(w)
    if w["w"][-1] in ".,?!":
        phrases.append(cur); cur = []
if cur: phrases.append(cur)

acc_i = 0
for ph in phrases:
    first, last = ph[0], ph[-1]
    end = min(last["END"] + 0.05, TOTAL)
    cards = in_cards(first["T"])
    if len(ph) == 1 and ph[0].get("key"):
        w = ph[0]
        word = clean(w["w"])
        dur = max(end - w["T"], 0.9)
        y = 1020 if not cards else 1030
        if w["w"] in SCRIPT:
            texts.append({"text": word[0].upper() + word[1:], "start": w["T"], "dur": dur, "x": 540, "y": y, "font": "LobsterK", "weight": 400,
                          "size": 150, "color": "#F4C95D", "glow": [[22, 0.55], [6, 0.35]], "glow_color": "#C98A1B", "type_on": type_on(len(word)), "rot": -4,
                          "preset_in": {"blur": 10, "fade": 1, "dur": 0.25}, "preset_out": "fade", "out_dur": 0.18,
                          "sfx": "polaroid-bigword-type.wav", "sfx_at": -0.080, "sfx_gain_db": -9.4})
        else:
            col, glc = ACCENTS[acc_i % len(ACCENTS)]; acc_i += 1
            size = 150 if len(word) <= 9 else (118 if len(word) <= 13 else 92)
            texts.append({"text": TRUP(word), "behind": not cards, "start": w["T"], "dur": dur, "x": 540, "y": y, "font": "OswaldK", "weight": 700,
                          "size": size, "color": col, "glow": [[30, 0.6], [8, 0.45]], "glow_color": glc, "tracking": 0.01,
                          "type_on": type_on(len(word)),
                          "preset_in": {"blur": 12, "scale": 1.15, "fade": 1, "dur": 0.3}, "preset_out": {"blur": 14, "fade": 1, "dur": 0.2},
                          "sfx": "polaroid-bigword-type.wav", "sfx_at": -0.080, "sfx_gain_db": -9.4, "drift": 0.04})
        continue
    # small white words, one item each, laid out on one centred line, each arrives on its own spoken word
    labels = [clean(w["w"]) if w is not ph[-1] else w["w"].strip("«»") for w in ph]
    labels = [w["w"].replace("«", "").replace("»", "") for w in ph]
    widths = [f_small.getlength(s) for s in labels]
    gap = 18
    total_w = sum(widths) + gap * (len(ph) - 1)
    x = 540 - total_w / 2
    y = 1170 if not cards else 1180
    for w, s, wd in zip(ph, labels, widths):
        texts.append({"text": s, "start": w["T"], "dur": max(end - w["T"], 0.2), "x": round(x + wd / 2), "y": y,
                      "font": "Arimo", "weight": 700, "size": 60, "color": "#FFFFFF", "glow": [[10, 0.35]], "glow_color": "#000000",
                      "preset_in": {"blur": 14, "y": 16, "fade": 1, "dur": 0.26}, "preset_out": "fade", "out_dur": 0.14,
                      "sfx": "polaroid-word-tick.wav", "sfx_gain_db": -11.4})
        x += wd + gap

# --- footage: one clip per kept segment, every other one punched in
clips = []
for i, s in enumerate(d["segs"]):
    clips.append({"src": "cut.mov", "in": s["T"], "start": s["T"], "dur": s["dur"], "fit": "cover", "interpolate": False,
                  "scale": 1.0 if i % 2 == 0 else 1.13, "y": 960 if i % 2 == 0 else 1010,
                  "grade": {"temp": 0.45, "contrast": 0.12, "saturation": 0.08, "shadows": -0.05}})

# --- card sections: navy plate + polaroids that stay until the section ends
for a, b, cards in SECTIONS:
    overlays.append({"src": "navy.png", "start": a, "dur": b - a, "x": 540, "y": 960, "scale": 1.0, "fade_in": 0.12, "fade_out": 0.1, "order": 15})
    for k, (t, img, x, y, r) in enumerate(cards):
        overlays.append({"src": f"pol_{img}.png", "start": t, "dur": b - t, "x": x, "y": y, "scale": 0.9, "rot": r,
                         "preset_in": {"y": -900, "rot": r * 3 - 12, "scale": 1.25, "dur": 0.55, "ease": "out"}, "preset_out": "fade", "out_dur": 0.1,
                         "drift": 0.03, "order": 18 + k, "sfx": "polaroid-card-whoomp.wav", "sfx_gain_db": -6})

spec = {"name": "video2_polaroid", "size": [W, H], "fps": 30, "duration": TOTAL, "background": "#0E1626",
        "fonts": [{"family": "Arimo", "file": "arimo-700.ttf", "weight": 700},
                  {"family": "OswaldK", "file": "oswald-700.ttf", "weight": 700},
                  {"family": "LobsterK", "file": "lobster-kz.woff2", "weight": 400}],
        "clips": clips, "overlays": overlays, "texts": texts,
        "music": {"file": "mix.wav", "gain_db": 0},
        "sfx": [], "fx": {"vignette": 0.25, "grain": 0.04}, "lufs": -14}
if len(sys.argv) > 1 and sys.argv[1] != "--notext":  # test window: keep only items overlapping [a, b) and shift them to 0
    a, b = map(float, sys.argv[1:3])
    def win(lst, kind):
        out = []
        for o in lst:
            if o["start"] < b and o["start"] + o["dur"] > a:
                o = dict(o); s = max(o["start"], a)
                if kind == "clips": o["in"] += s - o["start"]
                o["dur"] = min(o["start"] + o["dur"], b) - s; o["start"] = s - a; out.append(o)
        return out
    spec.update(clips=win(clips, "clips"), overlays=win(overlays, "o"), texts=win(texts, "t"), duration=b - a, name="video2_test")
    spec["music"] = {"file": "mix_test.wav"}
if "--notext" in sys.argv:  # text is drawn in HyperFrames; keep the text sounds here
    import re as _re
    for o in texts:
        spec["sfx"].append({"file": o["sfx"], "at": max(0, o["start"] + o.get("sfx_at", 0)), "gain_db": o.get("sfx_gain_db", 0)})
        if o.get("letter_sfx"):
            chars = o["text"].replace("\n", "")
            spec["sfx"] += [{"file": o["letter_sfx"], "at": o["start"] + i * o["type_on"], "gain_db": o["letter_sfx_gain_db"]} for i, c in enumerate(chars) if not c.isspace()]
    json.dump(texts, open("texts.json", "w"), ensure_ascii=False, indent=0)
    spec["texts"] = []
    json.dump(spec, open("spec_notext.json", "w"), ensure_ascii=False, indent=1)
else:
    json.dump(spec, open(sys.argv[3] if len(sys.argv) > 3 else "spec.json", "w"), ensure_ascii=False, indent=1)
print(len(clips), "clips", len(overlays), "overlays", len(texts), "texts")
