# Builds demo/content.json (+ sfx.json) for @your_vocab_account D7 R1 "LOOK + 4 тіркес" in the apple-kinetic style.
# Texts are copied from ~/reels/faceless_week1.md (D7 R1). Run: python make_content.py
import json, os
F = 1 / 30
HERE = os.path.dirname(os.path.abspath(__file__))

HOOK = "LOOK = қарау. Ал мыналар?"
ITEMS = [  # (English sentence with *accent*, Kazakh line under it)
    ("*Look at* me.", "look at = қарау · Маған қара."),
    ("I'm *looking for* my key.", "look for = іздеу · Кілтімді іздеп жүрмін."),
    ("She *looks after* the baby.", "look after = қамқор болу, бағу · Ол сәбиге қарайды."),
    ("*Look up* this word.", "look up = (сөздіктен) іздеп табу · Бұл сөзді сөздіктен қара."),
    ("I *look forward to* your message.", "look forward to = асыға күту · Хабарыңды асыға күтемін."),
]
DARK_LINE = "LOOK тегін *3-сабақта*"
CTA_BIG = "Тіркестерін *сақтап* қой!"
CTA_SUB = "5 тіркес · 500 сөз тегін · example.com"

FLICK_BUILD = [["#646EE0", "#3D1A55", "#45290E", "#08703F"], ["#8CE6D2", "#101560", "#3A20C8", "#3828B0"],
               ["#9A80E8", "#3418E0", "#2848D8", "#3A2AA0"], ["#9A60E8", "#A0F080", "#F0E840", "#6A2010"],
               ["#F06078", "#F048E0", "#C8C8D8", "#707088"], ["#8A68E0", "#3090D0", "#2A7AE0", "#121060"]]
FLICK_SMALL = [{"c": "#F09090", "o": 0.75, "b": 1}, {"c": "#B8A0E8", "o": 0.55, "b": 1.5},
               {"c": "#F4B0E0", "o": 0.3, "b": 2}, {"o": 0.1, "b": 2}]
GLITCH = [{"c": "#E81010"}, {"c": "#EE00F8"}, {"c": "#D0D0D0", "o": 0.25, "b": 4}, {"c": "#D0D0D0", "o": 0.12, "b": 6},
          {"c": "#8CFFF0", "o": 0.8, "b": 3, "s": 0.9}, {"o": 0}, {"o": 0}]
GRAD = ["#8532CF", "#9042D4", "#A858E2", "#BE71F0", "#DA8BFA"]
r = lambda x: round(x, 3)
# Readable small-line state (the zoomed-out sentence + its Kazakh meaning/example). The 1:1 ref uses size 42, no wrap.
SMALL = {"size": 92, "maxWidth": 960, "centerY": 700, "meaning": 60, "example": 56}
HOLD = 2.3          # seconds the small line + meaning stay on screen
VOICE = "Daniel"    # macOS British voice reading each English sentence (sfx.json "voice")

scenes, sfx, voice = [], [], []
# 1. hook: build line, zoom out about the first word
nb = len(HOOK.split())
scenes.append({"type": "build", "start": 0, "end": 1.8, "words": HOOK, "firstAt": 0, "size": 84, "cx": 540, "baseline": 690,
               "color": "#08051A", "shadow": "0 7px 14px rgba(110,60,210,.16)", "interval": 0.1333, "zoomFrom": 3.0,
               "zoomDur": 1.05, "flicker": FLICK_BUILD, "exit": {"at": 1.4, "dx": -114, "scale": 0.97, "blur": 6, "fade": 0.12}})
sfx += [("tick-1", r(i * 0.1333), -14) for i in range(nb)] + [("whoosh-cine", 1.45, -16)]

t = 1.8
for k, (en, kz) in enumerate(ITEMS):
    n = len(en.split())
    last = t + (n - 1) * 0.167
    g = last + 0.62                     # glitch
    s0 = g + 7 * F                      # small line appears
    is_last = k == len(ITEMS) - 1
    hold = HOLD + 0.5 if is_last else HOLD
    end = s0 + hold
    scenes.append({"type": "follow", "start": r(t), "end": r(s0), "words": en, "firstDelay": 0, "interval": 0.167,
                   "size": 200, "baseline": 755, "startX": 290, "leftX": 430, "rightX": 960, "settleDur": 0.45,
                   "enterFrom": "#D9C8F0", "mid": "#6626A4", "settle": "#1C003B", "accentSettle": "#5A12B0",
                   "shadow": "0 10px 16px rgba(40,20,60,.20)", "blurDiv": 220, "maxBlur": 28,
                   "exit": {"type": "glitch", "at": r(g), "frames": GLITCH}})
    meaning, example = kz.split(" · ")
    small = {"type": "small", "start": r(s0), "end": r(end), "words": en, "size": SMALL["size"], "cx": 540, "maxWidth": SMALL["maxWidth"],
             "lineHeight": 1.1, "centerY": SMALL["centerY"], "baseline": 690,
             "color": "#000000", "accent": "#4E0096", "shadow": "0 6px 12px rgba(40,20,60,.18)",
             "zoomFrom": 2.3, "zoomDur": 1.3, "zoomEase": "expo.out", "flicker": FLICK_SMALL,
             "sub": [{"words": meaning, "size": SMALL["meaning"], "gap": SMALL["meaning"] * 2.0, "start": r(s0 + 0.3), "step": 0.06,
                      "weight": 500, "italic": False, "tracking": -0.02, "maxWidth": 1000, "gradient": ["#3A2A5E", "#5A2FA0"]},
                     {"words": example, "size": SMALL["example"], "gap": SMALL["example"] * 1.5, "start": r(s0 + 0.6), "step": 0.06,
                      "weight": 400, "italic": True, "tracking": -0.01, "maxWidth": 1000, "gradient": ["#5A2FA0", "#7A4CC0"]}]}
    if is_last:
        small["star"] = {"size": 130, "gap": 92, "dy": -30}
        small["wobbleUntil"] = r(s0 + 1.1)
    else:
        small["exit"] = {"at": r(end - 0.35), "dx": -114, "scale": 0.97, "blur": 6, "fade": 0.12}
    scenes.append(small)
    sfx += [("whoosh-2", r(t + 0.05), -22), ("tech-glitch-1", r(g), -18), ("pop-1", r(s0), -20)]
    voice.append([en.replace("*", ""), r(t + 0.1), -3])
    if not is_last:
        sfx.append(("whoosh-cine", r(end - 0.3), -18))
    t = end

# 2. star zoom-through to the dark plate
star_start = t - 0.95
flash = t - 0.18
scenes.append({"type": "starwipe", "start": r(star_start), "flash": r(flash), "scaleTo": 8.5, "rotate": 10, "rotFrom": -6,
               "blur": 16, "flashColor": "#B08ADC", "flashFade": 0.07})
sfx += [("pop-2", r(star_start - 0.9), -16), ("cc0-riser-short", r(flash - 0.75), -16), ("cinematic-film-flash", r(flash), -15)]

# 3. dark line, big follow, final CTA
t = flash + 0.1
scenes.append({"type": "line", "start": r(t), "end": r(t + 1.55), "words": DARK_LINE, "interval": 0.23, "size": 92,
               "cx": 540, "baseline": 702, "gradient": ["#7227C3", "#B363E9"], "drift": {"at": r(t + 0.85), "until": r(t + 1.5), "dx": -90}})
sfx += [("click-1", r(t + i * 0.23), -20) for i in range(len(DARK_LINE.split()))]
t += 1.65
nc = len(CTA_BIG.split())
lastc = t + (nc - 1) * 0.2
cut = lastc + 0.95
scenes.append({"type": "follow", "start": r(t), "end": r(cut), "words": CTA_BIG, "firstDelay": 0, "interval": 0.2,
               "size": 170, "baseline": 725, "startX": 420, "leftX": 300, "rightX": 1000, "settleDur": 0.5,
               "gradient": GRAD, "blurDiv": 220, "maxBlur": 28, "exit": {"type": "cut", "at": r(cut - 0.24), "dy": -44}})
sfx += [("whoosh-2", r(t + 0.05), -22), ("send-swoosh", r(cut), -18)]
end = cut + 3.0
scenes.append({"type": "ctasmall", "start": r(cut), "end": r(end), "words": CTA_BIG, "size": 80, "cx": 540, "baseline": 645,
               "rise": 68, "riseDur": 0.5, "gradient": GRAD, "sweep": {"at": r(cut + 0.75), "dur": 0.65, "width": 260, "color": "#F780FF"},
               "sub": {"words": CTA_SUB, "size": 44, "baseline": 735, "start": r(cut + 0.5), "step": 0.07, "weight": 300,
                       "tracking": 0.02, "gradient": ["#DCD3EC", "#C9B8E6", "#A98AE0"]}})
sfx += [("ding-1", r(cut + 0.75), -20)]

content = {"duration": r(end), "bandTop": 285, "tracking": -0.047, "light": "#FFFFFF",
           "dark": {"stops": [[0, "#2A1745"], [200, "#251440"], [400, "#1F103B"], [600, "#1A0B34"], [800, "#15092F"],
                              [1000, "#0D0328"], [1200, "#070021"], [1350, "#04001E"]]},
           "starFill": "#A07CDC", "fontLoads": ["500 100px Inter", "400 100px Inter", "400 italic 40px Inter", "300 italic 40px Inter"],
           "scenes": scenes}
json.dump(content, open(os.path.join(HERE, "content.json"), "w"), ensure_ascii=False, indent=1)
json.dump({"duration": r(end), "music": "digital-clouds", "events": sfx, "voice_name": VOICE, "voice": voice}, open(os.path.join(HERE, "sfx.json"), "w"), indent=1)
print("duration", r(end), "scenes", len(scenes), "sfx", len(sfx))
