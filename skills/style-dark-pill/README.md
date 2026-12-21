# Dark Pill (style-dark-pill)

Reference: `~/reels/learn/watch-tml784rd/download/run-k2xuz8kv/video.mp4` (Timochko, «95 000 рилс», YouTube 16:9, 36 min,
downloaded at 1280x720; measured upscaled to 1920x1080). Work folder: `~/reels/studio/style-dark-pill/`.

- Measured spec: `~/reels/studio/style-dark-pill/spec.md`
- 1:1 clone (1920x1080, 4 reference moments, 22.1 s): `~/reels/studio/style-dark-pill/clone/index.html` -> `clone/out.mp4`
- Compare (ref | ours, 9 moments): `~/reels/studio/style-dark-pill/clone/compare.jpg` (earlier rounds: `compare_r1*.jpg`, `compare_r2*.jpg`)
- Demo (@your_ai_account, Kazakh, 46 s): `~/reels/studio/style-dark-pill/demo/final.mp4`, `demo/sheet.jpg`, `demo/kz_check.jpg`
- Procedural mist plates: `template/make_bg.py OUT W H [seed]` (portrait 1188x2112 plates are already in `template/assets/`)
- Compare sheet copy: `compare.jpg` (this folder)

## Measured anatomy (1920x1080 reference; template scales it to 1080x1920)
- **Background**: dark smoky mist (corners ~#080808, warm grey streaks rising left to right at -8..-17 deg, brightest
  band left-centre ~60-68 luma, mean luma 26) + ~40 tiny orange dust sparks (2-5 px, glow) drifting and twinkling.
  Rebuilt procedurally; the mist drifts a few px/s. Scenes change by hard cuts over the same plate.
- **Palette**: yellow #F4FA49 (pills, active tab, numbers, outline), red #E54E50 (strike, worst item), white text,
  bars #E1E1E1, chart labels #CBCBCB, baseline #B4B2B3 4 px, gridlines white 7.5 %, inactive tab #201E1B / text #8D8A81,
  list rows #1A1817 with 2 px #2E2C2A border, dotted rule 8 px dots every 18 px #5E5955.
- **Type**: condensed grotesk caps (Bebas Neue Cyrillic class) -> Oswald 600 squeezed to 86 % width (cap = 0.81 em);
  heavy grotesk lowercase body (Gilroy ExtraBold class) -> Inter Tight 800, tracking -0.02 em.
  Reference sizes: card titles cap 58 px, myth number cap 142, pill text cap 76 in a 218x123 pill (r 12, text sits
  high: 15 px above / 32 below), tab text cap 67 in 386x222 tabs (r 20), list numbers cap 54, list text x-height 27,
  bar % cap 37, chart labels 21 px digits.
- **Motion** (30 fps measurements):
  - pop (numbers, active tab, split bar): scale 0.1 -> 1.15 at +0.20 s -> 1 at +0.37 s, `back.out(2.6)`, blur 10 -> 0 on numbers
  - pill pop: scale 0.25 -> 1.165 -> 1, `back.out(2.6)` 0.5 s
  - strike: tilted (-5.9 deg) 21 px red bar overshooting the word ~55 % each side, draws left to right `power3.out` 0.36 s;
    on footage / stack lines: horizontal 8 px bar, word turns grey #C8C9CA
  - bars: grow from the baseline `power3.out` 0.5 s, stagger 0.12 s; % label blur-pops when its bar lands
  - card title: 0.1 s fade with 8-14 px blur, 0.1-0.3 s after the cut
  - tabs intro: all tabs blurred (14-22 px) half visible, sharpen 0.24 s staggered 0.07 s; activation = grey box vanishes,
    yellow box pops (first tab: instant)
  - list item: x -55 -> 0 `expo.out` 0.38 s + 0.12 s fade, yellow outline (glow) switches off 1.6 s later; worst item:
    red down-arrow + red outline that stays
  - split bar: pops in white («КАМЕРА 100%»), then the yellow half grows `power3.out` 0.55 s while both % count; a second
    state slides the split again and swaps the left label
  - stack (lower third): pill + first line blur-in together, strike 0.6 s later, next line every ~1 s
- **Sound** (template): music bed (Mixkit `cyberpunk-city.mp3` by default) ducked 25 % under hits; whoosh on every cut and
  title, cinematic hit + pop on the hook number, impact on other numbers, zip on strikes, pop on pills/tab pops,
  click on list items, dark sting on the worst item, riser + impact on split moves, pops on bars, deep boom at the end;
  compressor + two-pass loudnorm to -14 LUFS / -1.5 dBTP.

## content.json
```json
{
  "duration": 46,
  "credit": "дерек: М. Тимочко, 95 000 рилс зерттеуі",     // small grey line at y 1490 (creditY)
  "music": {"file": "cyberpunk-city.mp3", "start": 0},      // ghost-editor library name or absolute path; null = no bed
  "video": "assets/face.mp4", "videoAudio": true,            // optional talking head (file inside OUT_DIR/assets/)
  "colors": {"yellow": "#F4FA49", "red": "#E54E50"},         // optional
  "scenes": [
    {"t": 0, "type": "myth", "title": "optional heading", "big": "95 000", "bigSize": 300, "bigAt": 0.05,
     "strike": {"at": 1.2, "dim": false}, "pill": {"text": "миф", "at": 2.0, "color": "#E54E50"},
     "sub": {"text": "first line, 10-14 words", "at": 1.6, "size": 46}},
    {"t": 5, "type": "stack", "pill": "әсер етпейді", "over": false,
     "lines": [{"text": "хэштегтер", "at": 0.5, "strike": true, "strikeAt": 0.6}, {"text": "уақыт", "at": 1.7}]},
    {"t": 9.5, "type": "split", "title": "heading (cards only)", "label": "small line above the bar",
     "left": {"text": "телефон", "pct": 50, "pct0": 0}, "right": {"text": "камера"}, "unit": "%", "growAt": 0.9,
     "then": [{"at": 2.6, "pct": 67, "ltext": "new left label"}], "note": {"text": "line under the bar", "at": 3.4}},
    {"t": 19, "type": "chart", "title": "...", "unit": "%", "bars": [{"l": "<10 с", "v": 24}, {"l": "2–3 м", "v": 28, "hi": true, "label": "28%"}],
     "note": {"text": "...", "at": 2.8}},
    {"t": 24, "type": "tabs", "title": "...", "tabs": ["тақырып", "хук", "іші", "соңы"],
     "acts": [{"i": 0, "at": 0.9, "pop": false}, {"i": 1, "at": 2.0}], "note": {"text": "...", "at": 4.9}},
    {"t": 30, "type": "list", "title": "...", "pad": false,
     "items": [{"text": "shown from the start", "at": 0}, {"text": "enters at 1.6 s", "at": 1.6}, {"text": "worst", "at": 5, "bad": true}]}
  ]
}
```
- Every time inside a scene is relative to its `t`; a scene lasts until the next `t`.
- `over: true` (only when `video` is set) turns `stack` and `split` into lower thirds over the face (stack at x 70 / y 1060,
  split bar at y 1250) and hides the mist for that span.
- `pad: true` numbers the list 01, 02 ... (the 01-09 programme list of the reference).
- Long texts shrink to fit 940 px automatically; titles wrap to two lines (keep them under ~30 characters).
- Layout: every card's body is centred between its title and y 1450 (`bottomY`); `"center": false` on a scene keeps the raw
  positions. Phone sizes (1080x1920): titles 100 px (cap 81), big numbers 300-360 px (fit to 940 px), pills 104 px,
  body/sub lines 56 px, list rows 140 px with 56 px text, split bar 150 px with 72 px text and a 48 px label (texts shrink
  together so every state fits its half), chart value labels 42+ px and axis labels 30-36 px, notes 50-52 px, credit 32 px.
- Layout keys: `titleY` (cap top of titles, 300), `bottomY` (1450), per scene `y`, `bigY`, `baseY`, `maxH`, `rowH`, `textSize`.
- A list item's outline stays 1.6 s or until the next item enters, whichever is first.

## Render
`~/.local/ghost-mamba/envs/ghost/bin/python -I ~/.claude/skills/style-dark-pill/template/make.py content.json OUT_DIR [--draft] [--no-render] [--no-audio] [--audio-only]`
(`--audio-only` remixes music + SFX onto an existing `OUT_DIR/video.mp4`). Demo mix: -14.5 LUFS integrated, -1.2 dBTP;
hits sit 4-6 dB over the bed. Tested standalone from this folder, including the talking-head slot (`over: true`).

## Fonts (Kazakh / Russian)
- Original faces: Bebas Neue (Cyrillic build) + Gilroy ExtraBold class. Google's Bebas Neue, Anton, League Gothic have
  no Cyrillic; Oswald 600 is the closest Bebas-like face with cyrillic-ext, squeezed to 86 % so widths match the
  reference within 1 % (titles 879 vs 878 px). Montserrat 800 was 21 % too wide for the body text; Inter Tight 800 is
  within ~4 %. Both are vendored as woff2 subsets (latin, cyrillic, cyrillic-ext) with `@font-face` in index.html, so the
  render does not depend on the network. Checked: ә ғ қ ң ө ұ ү һ і (and capitals) in `demo/kz_check.jpg`.

## Accounts
- **@your_ai_account**: research/statistics, AI tool comparisons, myth vs fact, rankings (demo).
- **@your_vocab_account**: word-frequency charts, "common mistakes" myth cards, ranked word lists.
- **@your_quran_account**: not a fit for ayah text (no Arabic face); usable only for numbers/statistics cards, no music under recitation.

## Known differences from the reference
- Fonts: Oswald (squeezed) instead of Bebas Neue, Inter Tight instead of Gilroy; the `≤` glyph in the clone uses Inter Tight 400.
- The mist is procedural: same luminance and drift, but the streak shapes are smoother and more regular than the
  reference's filmed smoke; dust count and size are close, individual sparks differ.
- Tabs intro: our inactive tabs are a little blurrier than the reference at the same instant (+0.25 s after the cut).
- Pop/overshoot eases are `back.out(2.6)` fits of the measured curve (peak timing within one frame).
- The reference's footage, b-roll, emoji icons (phone/camera in the split bar) and screen recordings are not rebuilt;
  the split bar has no icons unless you add them.
