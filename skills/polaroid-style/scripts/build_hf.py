"""Writes hf/index.html: the Aspan base video with the caption layer drawn in HTML/CSS + GSAP.

Timings come from texts.json and are never moved: a small word starts to appear at its `start`,
letter i of a key word on tick i of its typing sound (HITS). This file only decides type, place, lifetime and motion.

Place: front text sits in one band on the speaker's chest (cards: under the polaroids), above y 1248 and
inside x 200-880. Every front element is tested against the face boxes in faces.json (build/faces.py) padded by
PAD px: it is laid out below the lowest padded box of its own lifetime, leaves early if the face comes down,
and carries a mask that starts at that line, so no text or glow pixel can reach the padded face.

Key words with `behind` in texts.json are drawn big above the head, UNDER a cutout of the speaker
(assets/matte.webm), so the head covers the foot of some letters. Their size and baseline are fitted to the
matte alpha sampled by matte_alpha.py; verify_faces.py measures the result on rendered frames.

  python3 build_hf.py          -> ../hf/index.html
  python3 build_hf.py text     -> ../work/hf_text/index.html    (front text on mid grey, for verify_faces.py)
  python3 build_hf.py behind   -> ../work/hf_behind/index.html  (behind words, white on black, no glow, for verify_faces.py)
"""
import json, html, itertools, math, sys
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

VARIANT = sys.argv[1] if len(sys.argv) > 1 else ""
T = sorted(json.load(open("texts.json")), key=lambda o: o["start"])
for a, b in zip(T, T[1:]):  # a word whose sound was cut out of the footage starts together with the next word: it is not shown
    if b["start"] - a["start"] < 0.02: print("  not shown (no time of its own):", a["text"], a["start"])
T = [a for a, b in zip(T, T[1:] + [None]) if b is None or b["start"] - a["start"] >= 0.02]
SPEC = json.load(open("spec_notext.json"))
DUR = SPEC["duration"]
FACES = json.load(open("faces.json"))
CUTS = [g["T"] for g in json.load(open("timeline.json"))["segs"][1:]]  # jump cuts in the footage
CARDS = [(o["start"], o["start"] + o["dur"]) for o in SPEC["overlays"] if o["src"] == "navy.png"]  # navy plate covers the footage
PAD = 40          # px kept clear around the face box
MAXW = 680        # widest line: x 200-880 is inside the Reels and Shorts safe areas
FD = "../hf/assets/fonts/"

# family -> file, weight axis value used for measuring, @font-face ascent/descent overrides (em), line-height (em)
FONTS = {
    "sans":   dict(css="CapSans",   file="inter-tight-var.ttf", wght=700,  A=0.92, D=0.24, LH=1.0),
    "caps":   dict(css="CapNeon",   file="oswald-var.ttf",      wght=600,  A=1.00, D=0.14, LH=1.2),
    "back":   dict(css="CapNeon",   file="oswald-var.ttf",      wght=700,  A=1.00, D=0.14, LH=1.2),
    "script": dict(css="CapScript", file="great-vibes-kz.ttf", wght=None, A=0.90, D=0.42, LH=1.5),
}
TRACK = {"sans": -0.012, "caps": -0.008, "back": -0.02, "script": 0.0}  # letter-spacing, em
EXT_RANGE = "U+0100-0130, U+0132-017F"  # Ğ ğ İ Ş ş ...: the script family takes these from its latin-ext file
HITS = [0, .081, .151, .232, .294, .383, .437]  # typing ticks of polaroid-bigword-type.wav, s after the item's start

def hit(i, n):
    """When letter i of an n-letter key word appears, s after its start: on the ticks, the letters past the 7th spread up to 0.5 s."""
    return HITS[i] if i < 7 else HITS[6] + (i - 6) * (0.5 - HITS[6]) / (n - 7)

# band geometry (baselines, px). yc: optical centre line of phrase blocks
FACE = dict(p_size=48, p_pitch=50, yc=1190, solo=62, b_size=46, b_base=1230, glow=14,
            caps_cap=80, caps_base=1176, caps_low=1230, script_size=124, script_base=1170, script_low=1202)
CARD = dict(p_size=54, p_pitch=60, yc=1172, solo=76, b_size=50, b_base=1228, glow=30,
            caps_cap=112, caps_base=1172, caps_low=1172, script_size=168, script_base=1152, script_low=1152)
SOFT = {"ол", "оны", "сол", "бізге", "тек", "қана", "яғни", "енді"}  # function words: lighter and greyer inside a line
# The speaker holds the book's cover up to the camera, across the caption band (seen in the footage): front text goes on
# one line right under the padded face instead, above the book: phrases on the same line for the whole stretch.
BOOK = []
KEY_LINES = {}  # "WORD": "WO-\nRD" line breaks for a key word that is too long for one line (none in this job)
# words behind the speaker: cap height range, widest word and x range (with the 3.5 % drift they stay inside the Reels
# safe area, x 65-1015), how long they stay after the spoken word, limits of the fit, strength of the dimming behind them
BACK = dict(cap=(220, 90), maxw=880, hold=0.35, row=0.74, letter=0.5, foot=0.9, dip=0.40, dim=0.55, x=(85, 995), off=60)
FOOTLESS = set("НИЙМАКҚПТРФХЖІҮ")  # caps that still read with their foot hidden; the others (L turns into I, E into F, U into II) must keep theirs

# neon schemes by the colour in texts.json: top colour, bottom colour (first letter -> last letter), glow
NEON = {
    "#FFD45C": (("#FFF7D6", "#FFF1BF"), ("#FFC53A", "#FFA91F"), "#FFAE00"),
    "#7CFFC0": (("#EFFFF6", "#E4FFF9"), ("#5BF7A6", "#2FE8BF"), "#19E38A"),
    "#F7A1FF": (("#FFE0FA", "#EBDCFF"), ("#FF84E2", "#A97DFF"), "#D84DF0"),
    "#FF6B7A": (("#FFE2DC", "#FFD9E2"), ("#FF6257", "#FF3F70"), "#FF2A44"),
    "#C9B5FF": (("#F3EEFF", "#E0EEFF"), ("#AA8CFF", "#7FA9FF"), "#8A5CFF"),
}

_fonts = {}
def pil(kind, c="A"):
    """The 200 px PIL face of `kind` that holds glyph c (the script family is split over two subset files)."""
    F = FONTS[kind]
    for name in (F["file"], F.get("ext")):
        if name and name not in _fonts:
            f = ImageFont.truetype(FD + name, 200)
            _fonts[name] = (f, set(TTFont(FD + name).getBestCmap()))
        if name and ord(c) in _fonts[name][1]:
            if F["wght"]: _fonts[name][0].set_variation_by_axes([F["wght"]])
            return _fonts[name][0]
    raise SystemExit(f"no glyph for {c!r} (U+{ord(c):04X}) in the {kind} font")

def width(kind, text, size, letters=False):
    """Advance width in px; letters=True: each letter is its own span (no kerning)."""
    w = sum(pil(kind, c).getlength(c) for c in text) if letters else pil(kind).getlength(text)
    return (w / 200 + TRACK[kind] * len(text)) * size

def ink(kind, text, size):
    """Ink above and below the baseline, px."""
    bs = [pil(kind, c).getbbox(c, anchor="ls") for c in text if c != " "]
    return -min(b[1] for b in bs) / 200 * size, max(b[3] for b in bs) / 200 * size

for o in T:  # every character must exist in the font that draws it (Turkish: ğ ş ı İ ç ö ü)
    for c in o["text"].replace(" ", ""):
        pil({"Arimo": "sans", "OswaldK": "back" if o.get("behind") else "caps", "LobsterK": "script"}[o["font"]], c)

def rise(kind, base, size, want):
    """Entry rise in px, cut short where the line box would dip under the Reels bottom edge (y 1248)."""
    return max(0, min(want, int(1248 - base - FONTS[kind]["D"] * size)))


def row_top(kind, base, size):
    """CSS top of a line box whose baseline must land on `base`."""
    F = FONTS[kind]
    return base - ((F["LH"] - (F["A"] + F["D"])) / 2 + F["A"]) * size

def in_cards(t):
    return any(a <= t < b for a, b in CARDS)

def zone(t):
    return CARD if in_cards(t) else next((g for g in BOOK if g["high"][0] <= t < g["high"][1]), FACE)

def face_line(t0, t1):
    """Bottom of the lowest padded face box while [t0, t1] is on screen; None when the face is hidden."""
    ys = [f["box"][3] + PAD for f in FACES if t0 - 0.07 <= f["t"] <= t1 + 0.07]
    return max(ys) if ys else None

def last_clear(t0, t1, y):
    """Latest end <= t1 for something shown from t0 whose top edge (glow included) is at y (a number, or a function of time)."""
    for f in FACES:
        if t0 - 0.07 <= f["t"] <= t1 + 0.07 and f["box"][3] + PAD > (y(f["t"]) if callable(y) else y):
            return f["t"] - 0.1
    return t1

LIFT = 0.36  # s, a key word that had to start low moves up when the face has risen
def lift_y(t, at, dy):
    """GSAP power2.inOut from 0 to dy over [at, at + LIFT]."""
    u = min(1, max(0, (t - at) / LIFT))
    return dy * (2 * u * u if u < 0.5 else 1 - 2 * (1 - u) ** 2)

POLS = []  # (start, end, bottom y) of every polaroid on the navy plate
for ov in SPEC["overlays"]:
    if ov["src"].startswith("pol_"):
        a = Image.open(ov["src"]).getchannel("A").point(lambda v: 255 if v > 128 else 0)
        a = a.resize((round(a.width * ov["scale"]), round(a.height * ov["scale"]))).rotate(ov.get("rot", 0), expand=True)
        POLS.append((ov["start"], ov["start"] + ov["dur"], ov["y"] + a.getbbox()[3] - a.height / 2))

def polaroid_line(t0, t1):
    """Bottom of the lowest polaroid on screen during [t0, t1]; 0 on face shots."""
    return max([y for a, b, y in POLS if a < t1 and b > t0], default=0)

def mix(c0, c1, u):
    a, b = [int(c0[i:i + 2], 16) for i in (1, 3, 5)], [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * u):02X}" for x, y in zip(a, b))

# ---------------------------------------------------------------- phrases
def split_run(ws):
    """Small words between two key words -> phrases of up to 3 words, cut at sentence ends and section changes."""
    pieces, cur = [], []
    for i, o in enumerate(ws):
        cur.append(o)
        last = i == len(ws) - 1
        rest = next((k for k, x in enumerate(ws[i + 1:]) if x["text"][-1] in ".?!"), len(ws) - i - 2) + 1  # words left in this sentence
        cut = not last and any(o["start"] < c <= ws[i + 1]["start"] for c in CUTS)  # a comma just before a jump cut also ends the phrase
        stop = o["text"][-1] in ".?!" or (o["text"][-1] == "," and (rest >= 2 or cut))
        if last or stop or zone(ws[i + 1]["start"]) is not zone(o["start"]):
            pieces.append(cur); cur = []
    out = []
    for p in pieces:
        k = math.ceil(len(p) / 3)
        cuts = [c for c in itertools.product((1, 2, 3), repeat=k) if sum(c) == len(p)]
        def score(c):  # shortest time a phrase's last word stays before the next phrase replaces it; then even sizes
            ends = list(itertools.accumulate(c))[:-1]
            return (round(min([p[e]["start"] - p[e - 1]["start"] for e in ends], default=9), 2), -(max(c) - min(c)))
        i = 0
        for n in max(cuts, key=score):
            out.append(p[i:i + n]); i += n
    return out

blocks, run = [], []
for o in T:
    if o["font"] == "Arimo":
        run.append(o)
    else:
        blocks += [{"words": p} for p in split_run(run)] if run else []
        run = []
        blocks.append({"key": o})
blocks += [{"words": p} for p in split_run(run)] if run else []
for b in blocks:
    b["start"] = b["key"]["start"] if "key" in b else b["words"][0]["start"]

def line_w(ws, size):
    return width("sans", " ".join(o["text"] for o in ws), size)

def phrase_rows(ws, G):
    """A phrase on its own: one big word, one line, or a two-line staircase. -> [(baseline, size, dx, words)]"""
    if len(ws) == 1:
        size = min(G["solo"], G["solo"] * MAXW / line_w(ws, G["solo"]))
        return [(G["yc"] + 0.36 * size, size, 0, ws)]
    size, base = G["p_size"], G["yc"] + 0.36 * G["p_size"]
    if line_w(ws, size) <= (1 if G.get("one_row") else 0.68) * MAXW:
        return [(base, size, 0, ws)]
    k = min(range(1, len(ws)), key=lambda k: max(line_w(ws[:k], size), line_w(ws[k:], size)))
    widest = max(line_w(ws[:k], size), line_w(ws[k:], size))
    size = min(size, size * MAXW / widest)
    dx = min(30, (MAXW - widest * size / G["p_size"]) / 2)
    return [(base - G["p_pitch"] / 2, size, -dx, ws[:k]), (base + G["p_pitch"] / 2, size, dx, ws[k:])]

def fit_rows(ws, G, t0, t1):
    """phrase_rows moved down until they clear the padded face of [t0, t1]; one line, then smaller type, when two lines
    do not fit above y 1248. If the face comes down late in the phrase, it only has to clear it until 0.45 s after its
    last word (it then leaves early). None when the face leaves no room in the band."""
    if G.get("high"):
        rows = phrase_rows(ws, G)
        dy = max(face_line(t0, t1), face_line(*G["high"])) - (rows[0][0] - 0.77 * rows[0][1] - 8)
        return [(base + dy, size, dx, w) for base, size, dx, w in rows]
    for end in (t1, min(t1, ws[-1]["start"] + 0.45)):
        line = face_line(t0, end) or 0
        for g in (G, dict(G, one_row=True), dict(G, one_row=True, p_size=44, solo=44), dict(G, one_row=True, p_size=40, solo=40)):
            rows = phrase_rows(ws, g)
            dy = max(0, math.ceil(line - (rows[0][0] - 0.77 * rows[0][1] - 8)))
            if rows[-1][0] + dy + FONTS["sans"]["D"] * rows[-1][1] <= 1248:
                return [(base + dy, size, dx, w) for base, size, dx, w in rows]

def side_rows(ws, G, t0, t1):
    """No room under the face (the speaker looks down): one word per line beside it, on the wider free side of x 200-880,
    at band height. -> rows, x edge of the padded face on that side"""
    bs = [f["box"] for f in FACES if t0 - 0.07 <= f["t"] <= t1 + 0.07]
    left, right = min(b[0] for b in bs) - PAD, max(b[2] for b in bs) + PAD
    x0, x1, edge = (200, left - 16, -left) if left - 200 > 880 - right else (right + 16, 880, right)  # 16: shadow and entry blur
    size = min(G["p_size"], *(G["p_size"] * (x1 - x0) / line_w([w], G["p_size"]) for w in ws))
    last = 1247 - FONTS["sans"]["D"] * size
    return [(last - G["p_pitch"] * (len(ws) - 1 - k), size, (x0 + x1) / 2 - 540, [w]) for k, w in enumerate(ws)], edge

def under_key_row(ws, G):
    """The phrase that follows a key word, on one line under it. None if it does not fit."""
    w = line_w(ws, G["b_size"])
    if w > MAXW / 0.86: return None
    size = min(G["b_size"], G["b_size"] * MAXW / w)
    return [(G["b_base"], size, 0, ws)]

# ---------------------------------------------------------------- words behind the speaker
try: ALPHA = np.load("matte_alpha.npz")   # matte_alpha.py: t = frame times, a = alpha of the top 1300 px at half size
except FileNotFoundError: ALPHA = None
BASE0, PX = 250, 200  # baseline row and font size of the letter masks

def letter_masks(text):
    """[(x offset, ink mask)] of each letter at PX px, as the page sets them: one inline-block per letter, no kerning."""
    out, x = [], 0
    for c in text:
        f = pil("back", c); adv = f.getlength(c)
        im = Image.new("L", (math.ceil(adv) + 40, 320), 0)
        ImageDraw.Draw(im).text((20, BASE0), c, font=f, fill=255, anchor="ls")
        out.append((x - 20, np.asarray(im, np.float32) / 255)); x += adv + TRACK["back"] * PX
    return out, x

def back_word(o):
    """Size and place of a word behind the speaker: as big as BACK allows, its foot as far behind the top of the head
    (its median height while the word shows) as it can go, up to BACK["dip"] of the cap height, while in every sampled
    frame BACK["row"] of the word stays visible, BACK["letter"] of each letter that reads without its foot and
    BACK["foot"] of each other letter, and no word pixel shows inside the face box (the cutout must cover it there).
    It moves off centre (up to BACK["off"] px, inside BACK["x"]) when that lets it go deeper."""
    s, text = o["start"], o["text"]
    t1 = s + o["dur"] + BACK["hold"]
    masks, w200 = letter_masks(text)
    frames = [(a, [v // 2 for v in min(FACES, key=lambda f: abs(f["t"] - t))["box"]]) for t, a in zip(ALPHA["t"], ALPHA["a"]) if s - 0.02 <= t <= t1 + 0.02]
    assert len(frames) > 5, ("no matte for", text)
    tops = [2 * int(np.argmax((a[:, x0:x1] > 127).any(axis=1))) for a, (x0, _, x1, _) in frames]  # top of the head: first matte row in the columns of the face box
    def seen(size, base, cx):
        """Smallest visible share of the word and of each letter over the frames; word pixels that show inside a face box."""
        k = size / PX / 2  # the alpha is at half size
        x0 = (cx - w200 * size / PX / 2) / 2; ya = round(base / 2 - BASE0 * k)
        small = [(round(x0 + dx * k), np.asarray(Image.fromarray(m).resize((round(m.shape[1] * k), round(m.shape[0] * k)), Image.BILINEAR))) for dx, m in masks]
        row, let, on_face = 1, [1] * len(small), 0
        for a, (fx0, fy0, fx1, fy1) in frames:
            tot = vis = 0
            for i, (xa, m) in enumerate(small):
                show = m * (1 - a[ya:ya + m.shape[0], xa:xa + m.shape[1]] / 255)
                tot += float(m.sum()); vis += float(show.sum()); let[i] = min(let[i], float(show.sum() / m.sum()))
                on_face += int((show[max(0, fy0 - ya):max(0, fy1 - ya), max(0, fx0 - xa):max(0, fx1 - xa)] > 0.2).sum())
            row = min(row, vis / tot)
        return row, let, on_face
    for cap in range(BACK["cap"][0], BACK["cap"][1] - 1, -10):
        size = cap / 0.81; w = width("back", text, size, letters=True)
        if w > BACK["maxw"]: continue
        room = int(min(540 - w / 2 - BACK["x"][0], BACK["x"][1] - 540 - w / 2))
        for dip in range(int(BACK["dip"] * cap), -60, -6):  # down to just above the head when he moves a lot
            base = int(np.median(tops)) + dip
            for cx in [540 + d * side for d in range(0, min(room, BACK["off"]) + 1, 20) for side in ((1, -1) if d else (1,))]:
                row, let, on_face = seen(size * 1.035, base + round(cap * 0.0175) + 2, cx)  # as it ends its drift (scaled about its middle), 2 px to spare
                if not on_face and row >= BACK["row"] and all(v >= BACK["letter" if c in FOOTLESS else "foot"] for c, v in zip(text, let)):
                    return dict(kind="back", t0=s, t1=t1, o=o, lines=[text], size=size, base=base, cx=cx, pitch=0, G=FACE, cap=cap, dip=dip,
                                seen=(round(row, 3), round(min(let), 3)), top=base - ink("back", text, size)[0])
    raise SystemExit(f"no place behind the speaker for {text}")

# ---------------------------------------------------------------- lay out every element
els = []   # dict(kind, t0, t1, top (ink top incl. glow), ...)
i = 0
while i < len(blocks):
    b = blocks[i]
    nxt = blocks[i + 1]["start"] if i + 1 < len(blocks) else DUR
    G = zone(b["start"])
    if "words" in b:
        rows = fit_rows(b["words"], G, b["start"], nxt)
        els.append(dict(kind="phrase", t0=b["start"], t1=nxt, rows=rows, G=G))
        if not rows:
            els[-1]["rows"], els[-1]["edge"] = side_rows(b["words"], G, b["start"], nxt)
            print("  beside the face:", " ".join(w["text"] for w in b["words"]), f'{b["start"]:.2f}-{nxt:.2f}, size {els[-1]["rows"][0][1]:.0f}')
        i += 1; continue
    o = b["key"]; s = o["start"]
    if o.get("behind"):
        els.append(back_word(o))
        i += 1; continue
    script = o["font"] == "LobsterK"
    kind = "script" if script else "caps"
    text = KEY_LINES.get(o["text"], o["text"])
    lines = text.split("\n")
    follow = blocks[i + 1] if i + 1 < len(blocks) and "words" in blocks[i + 1] and zone(blocks[i + 1]["start"]) is G else None
    base_hi, base_lo = G[kind + "_base"], G[kind + "_low"]
    if len(lines) > 1: base_hi = base_lo = 1232
    # cards: as big as the room under the polaroids allows
    room = base_hi - polaroid_line(s, blocks[i + 2]["start"] if follow and i + 2 < len(blocks) else nxt) - 8
    if script: size = min(G["script_size"], max(FACE["script_size"], room / 0.82))
    else: size = min(G["caps_cap"], max(FACE["caps_cap"] * (0.9 if len(lines) > 1 else 0.85), room / (1 + 1.32 * (len(lines) - 1)))) / 0.81
    size = min(size, *(size * MAXW / 1.035 / width(kind, ln, size, letters=True) for ln in lines))  # 1.035: room for the drift
    size0 = size * (0.8 if G.get("high") else 1)
    def fit(sz):
        """Sets the word's size and what follows from it."""
        global size, up, pitch, tilt
        size, pitch = sz, sz * 1.07
        up = max(ink(kind, lines[0], sz)[0], sz * (0.80 if script else 0.81))
        tilt = math.sin(math.radians(3)) * max(width(kind, ln, sz, letters=True) for ln in lines) / 2 if script else 0  # the script line is turned 3 degrees: its left end sinks, its right end rises
    def key_el(base, t1):  # base: baseline of the last line
        return dict(kind=kind, t0=s, t1=t1, o=o, lines=lines, size=size, base=base, pitch=pitch, G=G,
                    top=base - pitch * (len(lines) - 1) - up - G["glow"] - tilt)
    # 1) key word above, the next phrase on one line under it
    row = under_key_row(follow["words"], G) if follow and len(lines) == 1 and not G.get("high") else None
    if follow and len(lines) == 1 and row is None and len(follow["words"]) > 2 and not G.get("high"):  # too long for one line: its last word becomes its own phrase
        blocks[i + 1:i + 2] = [{"words": follow["words"][:-1], "start": follow["start"]}, {"words": follow["words"][-1:], "start": follow["words"][-1]["start"]}]
        follow = blocks[i + 1]; row = under_key_row(follow["words"], G)
    placed = False
    for k in (1, 0.9, 0.8) if row and G is FACE else (1,):  # on a face shot a smaller word, if that lets it stand above its phrase
        fit(size0 * k)
        if not row: break
        end_b = blocks[i + 2]["start"] if i + 2 < len(blocks) else DUR
        for shift in (0, 6, 12):
            e = key_el(base_hi + shift, end_b)
            clear = last_clear(s, end_b, e["top"])
            if clear >= min(end_b, follow["start"] + 0.45):
                e["t1"] = min(end_b, clear)
                els.append(e)
                els.append(dict(kind="phrase", t0=follow["start"], t1=end_b, rows=row, G=G))
                i += 2; placed = True; break
        if not placed and base_lo != base_hi:  # start low, then lift over the arriving phrase once the face is out of the way
            e = key_el(base_lo, end_b); at = follow["start"] - 0.1; dy = base_hi - base_lo
            if last_clear(s, end_b, lambda t: e["top"] + lift_y(t, at, dy)) >= end_b:
                e["lift"] = (at, dy)
                els.append(e)
                els.append(dict(kind="phrase", t0=follow["start"], t1=end_b, rows=row, G=G))
                i += 2; placed = True
        if placed: break
    # 2) key word alone until the next thing starts: high if the face allows it, else low (never under y 1248);
    #    smaller when the face leaves less room than the word is tall
    for k in () if placed else (1, 0.9, 0.8, 0.7):
        fit(size0 * k)
        lo = min(base_lo, int(1247 - ink(kind, lines[-1], size)[1] - tilt))
        hi = min(base_hi, lo)
        if G.get("high"): hi = lo = math.ceil(face_line(s, nxt) + up + G["glow"] + tilt)
        e = key_el(hi, nxt)
        if last_clear(s, nxt, e["top"]) < nxt:
            e = key_el(lo, nxt); e["t1"] = min(nxt, last_clear(s, nxt, e["top"]))
        if e["t1"] >= min(nxt, s + hit(len(text) - 1, len(text)) + 0.35) or k == 0.7:
            els.append(e); i += 1; break

for e in els:
    if e["kind"] == "phrase":
        base, size = e["rows"][0][0], e["rows"][0][1]
        e["top"] = base - 0.77 * size - 8
    last_on = max(w["start"] for r in e["rows"] for w in r[3]) if e["kind"] == "phrase" else e["o"]["start"] + hit(len(e["o"]["text"]) - 1, len(e["o"]["text"]))
    if e["kind"] == "back" or "edge" in e:  # no mask from above: the cutout of the speaker lies over it / it stands beside the face
        e["line"] = None
    elif "lift" in e:  # its mask travels with it
        e["line"] = e["top"]
    else:
        if e["t1"] < DUR - 0.01 and e["t1"] - 0.17 - last_on < 0.20:
            e["t1"] += 0.14  # the last word came late: let the exit cross-fade with the next entrance
        e["t1"] = min(e["t1"], last_clear(e["t0"], e["t1"], e["top"]))
        e["line"] = face_line(e["t0"], e["t1"])
    assert e["kind"] == "back" or e["line"] is None or e["top"] >= e["line"], (e["kind"], e["t0"], e["top"], e["line"])
    assert e["t1"] > last_on + 0.15, ("leaves before it is complete", e["kind"], e["t0"], e["t1"], last_on)

# ---------------------------------------------------------------- html + timeline
def mask(e):
    if "edge" in e:  # beside the face: the mask starts at the padded face's edge (a negative edge: text on the left)
        g = f"linear-gradient(to {'left' if e['edge'] < 0 else 'right'},transparent {abs(e['edge']) if e['edge'] > 0 else 1080 + e['edge']}px,#000 {(abs(e['edge']) if e['edge'] > 0 else 1080 + e['edge']) + 10}px)"
        return f"-webkit-mask-image:{g};mask-image:{g};"
    if e["line"] is None: return ""
    g = "linear-gradient(to bottom,transparent var(--m),#000 calc(var(--m) + 10px))"
    return f"--m:{e['line']:.0f}px;-webkit-mask-image:{g};mask-image:{g};"

out, js, busy = [], [], {}
for n, e in enumerate(els):
    if (VARIANT == "text" and e["kind"] == "back") or (VARIANT == "behind" and e["kind"] != "back"): continue
    eid = f"e{n}"
    body = []
    if e["kind"] == "phrase":
        k = 0
        for base, size, dx, ws in e["rows"]:
            spans = []
            for o in ws:
                wid = f"{eid}w{k}"; k += 1
                soft = " s" if o["text"].strip(".,?!").lower() in SOFT and len(ws) > 1 else ""
                spans.append(f'<span id="{wid}" class="w{soft}">{html.escape(o["text"])}</span>')
                js.append(f'tl.fromTo("#{wid}",{{opacity:0,y:{rise("sans", base, size, 14)},filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.3,ease:"power3.out"}},{o["start"]:.3f});')
            body.append(f'<span class="row" style="top:{row_top("sans", base, size):.1f}px;left:{dx:.0f}px;font-size:{size:.1f}px">{" ".join(spans)}</span>')
        track = 2
    else:
        o, size, kind = e["o"], e["size"], e["kind"]
        script = kind == "script"
        chars = o["text"]; n_ch = len(chars); idx = 0
        for li, ln in enumerate(e["lines"]):
            base = e["base"] - e["pitch"] * (len(e["lines"]) - 1 - li)
            letters = []
            for c in ln:
                if c == " ":
                    letters.append(" "); idx += 1; continue
                lid = f"{eid}l{idx}"; t = o["start"] + hit(idx, n_ch)
                style = ""
                if kind == "back":  # lights up like a sign: a flash of blur and brightness on its tick
                    js.append(f'tl.fromTo("#{lid}",{{opacity:0}},{{opacity:1,duration:0.14,ease:"power1.out"}},{t:.3f});')
                    js.append(f'tl.fromTo("#{lid}",{{filter:"blur(16px) brightness(2.6)"}},{{filter:"blur(0px) brightness(1)",duration:0.5,ease:"power2.out"}},{t:.3f});')
                elif not script:
                    (a0, a1), (b0, b1), _ = NEON[o["color"]]
                    u = idx / max(1, n_ch - 1)
                    style = f' style="--a:{mix(a0, a1, u)};--b:{mix(b0, b1, u)}"'
                    js.append(f'tl.fromTo("#{lid}",{{opacity:0,y:{rise("caps", base, size, 8)}}},{{opacity:1,y:0,duration:0.26,ease:"power2.out"}},{t:.3f});')
                    js.append(f'tl.fromTo("#{lid}",{{filter:"blur(12px) brightness(2.2)"}},{{filter:"blur(0px) brightness(1)",duration:0.42,ease:"power2.out"}},{t:.3f});')
                else:
                    js.append(f'tl.fromTo("#{lid}",{{opacity:0,x:-10,filter:"blur(7px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.36,ease:"power2.out"}},{t:.3f});')
                # the letter boxes overlap a little (tight tracking, joined script); their gradient is clipped to the glyph
                letters.append(f'<span id="{lid}" class="l" data-layout-allow-occlusion{style}>{html.escape(c)}</span>'); idx += 1
            body.append(f'<span class="row key {kind}{" card" if e["G"] is CARD else ""}" style="top:{row_top(kind, base, size):.1f}px;left:{e.get("cx", 540) - 540}px;font-size:{size:.1f}px;'
                        + ("" if kind != "caps" else f'--g:{NEON[o["color"]][2]};') + f'">{"".join(letters)}</span>')
        if "lift" in e:
            at, dy = e["lift"]
            js.append(f'tl.to("#{eid} .key",{{y:{dy},duration:{LIFT},ease:"power2.inOut"}},{at:.3f});')
            js.append(f'tl.to("#{eid}",{{"--m":"{e["top"] + dy:.0f}px",duration:{LIFT},ease:"power2.inOut"}},{at:.3f});')
        js.append(f'tl.fromTo("#{eid}x",{{scale:1}},{{scale:1.035,duration:{e["t1"] - e["t0"]:.3f},ease:"none"}},{e["t0"]:.3f});')
        track = 3
    origin = f' style="transform-origin:{e["cx"]}px {e["base"] - e["cap"] / 2:.0f}px"' if e["kind"] == "back" else ""
    track = next(k for k in range(track, 9) if busy.get(k, 0) <= e["t0"] + 1e-6); busy[track] = e["t1"]  # clips on one track never overlap
    if e["kind"] == "back" and VARIANT == "":  # the room behind the speaker goes darker around the word, so the sign reads on the bright shelves
        out.append(f'<div id="{eid}d" class="clip dim" data-start="{e["t0"]:.3f}" data-duration="{e["t1"] - e["t0"]:.3f}" data-track-index="40" style="--x:{e["cx"]}px;--y:{e["base"] - e["cap"] / 2:.0f}px"><span id="{eid}dx"></span></div>')
        js.append(f'tl.fromTo("#{eid}dx",{{opacity:0}},{{opacity:1,duration:0.3,ease:"power1.out"}},{e["t0"]:.3f});')
        js.append(f'tl.to("#{eid}dx",{{opacity:0,duration:0.19,ease:"power1.in"}},{e["t1"] - 0.2:.3f});')
    out.append(f'<div id="{eid}" class="clip el{" under" if e["kind"] == "back" else ""}" data-start="{e["t0"]:.3f}" data-duration="{e["t1"] - e["t0"]:.3f}" data-track-index="{track}" style="{mask(e)}">'
               f'<span id="{eid}x" class="x"{origin}>{"".join(body)}</span></div>')
    if e["kind"] == "back" and VARIANT == "":  # the cutout of the speaker over the word; the matte runs from 0.5 s before the word to 0.5 s after its spoken end
        a = e["t0"] - 0.1
        out.append(f'<video id="{eid}m" class="clip matte" src="assets/matte.webm" data-start="{a:.3f}" data-media-start="{a:.3f}" data-duration="{e["t1"] - a + 0.05:.3f}" '
                   f'data-track-index="41" muted playsinline data-layout-allow-occlusion></video>')
    if e["t1"] < DUR - 0.01:  # leave: soft blur and fade, done just before the next thing starts
        js.append(f'tl.fromTo("#{eid}x",{{opacity:1,filter:"blur(0px)"}},{{opacity:0,filter:"blur(8px)",duration:0.16,ease:"power2.in",immediateRender:false}},{e["t1"] - 0.17:.3f});')

faces_css = "\n".join(
    f'      @font-face {{ font-family: "{F["css"]}"; src: url("assets/fonts/{name}"); font-weight: {"100 900" if F["wght"] else "400"};'
    f' ascent-override: {F["A"] * 100:.0f}%; descent-override: {F["D"] * 100:.0f}%; line-gap-override: 0%;{rng} }}'
    for k, F in FONTS.items() if k != "back" for name, rng in [(F["file"], "")] + ([(F["ext"], f" unicode-range: {EXT_RANGE};")] if "ext" in F else []))

under = f'<video id="base" class="clip" src="assets/base.mp4" data-start="0" data-duration="{DUR:.3f}" data-track-index="0" data-has-audio="true"></video>'
if VARIANT == "":  # navy plate and polaroids over the footage (the Aspan base stalled, so they are drawn here)
    for k, ov in enumerate(SPEC["overlays"]):
        nid, s0, d = f"ov{k}", ov["start"], ov["dur"]
        if ov["src"] == "navy.png":
            under += (f'\n      <img id="{nid}" class="clip" src="assets/cards/navy.png" data-start="{s0:.3f}" data-duration="{d:.3f}" data-track-index="{10 + k}" '
                      f'style="position:absolute;z-index:1;left:0;top:0;width:1080px;height:1920px" />')
            js.append(f'tl.fromTo("#{nid}",{{opacity:0}},{{opacity:1,duration:{ov.get("fade_in", .12)},ease:"none"}},{s0:.3f});')
        else:
            sc, pin = ov.get("scale", 1), ov["preset_in"]
            w, h = 640 * sc, 730 * sc
            under += (f'\n      <img id="{nid}" class="clip" src="assets/cards/{ov["src"]}" data-start="{s0:.3f}" data-duration="{d:.3f}" data-track-index="{10 + k}" '
                      f'style="position:absolute;z-index:2;left:{ov["x"] - w / 2:.0f}px;top:{ov["y"] - h / 2:.0f}px;width:{w:.0f}px;height:{h:.0f}px" />')
            js.append(f'tl.fromTo("#{nid}",{{y:{pin["y"]},rotation:{pin["rot"]},scale:{pin["scale"] / sc:.3f}}},'
                      f'{{y:0,rotation:{ov.get("rot", 0)},scale:1,duration:{pin["dur"]},ease:"power3.out"}},{s0:.3f});')
            js.append(f'tl.to("#{nid}",{{scale:{1 + ov.get("drift", 0):.3f},duration:{d - pin["dur"] - .1:.3f},ease:"none"}},{s0 + pin["dur"]:.3f});')
        js.append(f'tl.to("#{nid}",{{opacity:0,duration:{ov.get("fade_out", ov.get("out_dur", .1))},ease:"none"}},{s0 + d - .1:.3f});')
if VARIANT in ("text", "behind"):
    under = ""
page = f"""<!doctype html>
<html lang="kk">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
{faces_css}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {dict(text="#808080", behind="#000").get(VARIANT, "#0e1626")}; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #base {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 0; }}
      .el {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 5; }}
      .el.under, .dim {{ z-index: 3; }}
      .dim {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
      .dim span {{ display: block; width: 100%; height: 100%; background: radial-gradient(ellipse 800px 340px at var(--x) var(--y), rgba(10,7,2,{BACK["dim"]}), rgba(10,7,2,{BACK["dim"] * .75:.2f}) 55%, rgba(10,7,2,0) 100%); }}
      .matte {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 4; }}
      .x {{ display: block; position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 540px 1190px; }}
      .row {{ display: block; position: absolute; width: 1080px; text-align: center; white-space: nowrap;
              font-family: "CapSans"; font-weight: 700; line-height: {FONTS["sans"]["LH"]}; letter-spacing: {TRACK["sans"]}em; color: #fff;
              text-shadow: 0 1px 2px rgba(0,0,0,.5), 0 2px 12px rgba(0,0,0,.5); }}
      .w, .l {{ display: inline-block; }}
      .w.s {{ font-weight: 600; color: #D9DEE8; }}
      .key {{ left: 0; text-shadow: none; }}
      .caps {{ font-family: "CapNeon"; font-weight: {FONTS["caps"]["wght"]}; line-height: {FONTS["caps"]["LH"]}; letter-spacing: {TRACK["caps"]}em;
               filter: drop-shadow(0 0 3px var(--g)) drop-shadow(0 0 13px color-mix(in srgb, var(--g) 70%, transparent)); }}
      .caps.card {{ filter: drop-shadow(0 0 4px var(--g)) drop-shadow(0 0 16px color-mix(in srgb, var(--g) 75%, transparent)) drop-shadow(0 0 38px color-mix(in srgb, var(--g) 45%, transparent)); }}
      .caps .l {{ background: linear-gradient(180deg, var(--a) 22%, var(--b) 80%); -webkit-background-clip: text; background-clip: text; color: transparent; }}
      .back {{ font-family: "CapNeon"; font-weight: {FONTS["back"]["wght"]}; line-height: {FONTS["back"]["LH"]}; letter-spacing: {TRACK["back"]}em;
             filter: {"none" if VARIANT == "behind" else "drop-shadow(0 0 4px rgba(255,232,150,.9)) drop-shadow(0 0 20px rgba(255,200,70,.75)) drop-shadow(0 0 56px rgba(255,170,40,.5))"}; }}
      .back .l {{ {"color: #fff;" if VARIANT == "behind" else "background: linear-gradient(180deg, #FFF8DC 12%, #FFF1BC 55%, #F6D873 96%); -webkit-background-clip: text; background-clip: text; color: transparent;"} }}
      .script {{ font-family: "CapScript"; font-weight: 400; line-height: {FONTS["script"]["LH"]}; rotate: -3deg;
                 filter: drop-shadow(0 0 2px rgba(255,214,120,.55)) drop-shadow(0 0 12px rgba(255,176,46,.5)); }}
      .script.card {{ filter: drop-shadow(0 0 2px rgba(255,214,120,.6)) drop-shadow(0 0 16px rgba(255,176,46,.55)) drop-shadow(0 0 40px rgba(255,160,30,.3)); }}
      .script .l {{ background: linear-gradient(180deg, #FFF6D6 18%, #F6CF6A 48%, #D9992B 78%, #B8771A 100%); -webkit-background-clip: text; background-clip: text; color: transparent;
                    padding: 0 .45em; margin: 0 -.45em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR:.3f}" data-width="1080" data-height="1920"
         data-layout-allow-overflow data-layout-allow-overlap>
      {under}
      {chr(10).join("      " + e for e in out)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + j for j in js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
dest = {"": "../hf/index.html", "text": "../work/hf_text/index.html", "behind": "../work/hf_behind/index.html"}[VARIANT]
open(dest, "w").write(page)
for e in els:  # ink box, for the checks
    if e["kind"] == "phrase":
        xs = [(540 + dx - line_w(ws, size) / 2, 540 + dx + line_w(ws, size) / 2) for base, size, dx, ws in e["rows"]]
        e["bbox"] = [round(min(x[0] for x in xs)), round(e["rows"][0][0] - 0.77 * e["rows"][0][1]), round(max(x[1] for x in xs)), round(e["rows"][-1][0] + 0.21 * e["rows"][-1][1])]
    else:
        w = max(width(e["kind"], ln, e["size"], letters=True) for ln in e["lines"])
        cx = e.get("cx", 540)
        e["bbox"] = [round(cx - w / 2), round(e["top"] + (0 if e["kind"] == "back" else e["G"]["glow"])), round(cx + w / 2), round(e["base"] + ink(e["kind"], e["lines"][-1], e["size"])[1])]
    if e["kind"] == "back":  # x of every letter edge, for verify_faces.py
        e["more"] = dict(cap=e["cap"], dip=e["dip"], cx=cx, seen=e["seen"], letters=[round(cx - w / 2 + width("back", e["lines"][0][:k], e["size"], letters=True)) for k in range(len(e["lines"][0]) + 1)])
json.dump([dict(kind=e["kind"], t0=round(e["t0"], 3), t1=round(e["t1"], 3), top=round(e["top"]), line=e["line"], bbox=e["bbox"], **e.get("more", {}),
                text=e["o"]["text"] if "o" in e else " / ".join(" ".join(w["text"] for w in r[3]) for r in e["rows"])) for e in els],
          open("layout.json", "w"), ensure_ascii=False, indent=0)
print(len(els), "elements ->", dest)
for e in els:
    if e["kind"] == "back": print(f'  behind: {e["o"]["text"]:10s} cap {e["cap"]} px, baseline y {e["base"]}, {e["dip"]} px behind the head top, x {e["bbox"][0]}-{e["bbox"][2]} (centre {e["cx"]}), visible {e["seen"][0]:.0%}, least visible letter {e["seen"][1]:.0%}')
