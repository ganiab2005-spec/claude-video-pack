# Hype Type (style-hype-type)

Reference: `~/reels/insta/styles/dl/Deb_h3dgvDM.mp4` (@ai.akshu, 51k views, 91 s; the kinetic type runs 0-71.5 s and is shown on a laptop
filmed by a phone). Cloned segment: 0.5-10.5 s. Work folder: `~/reels/studio/style-hype-type/`.

- 1:1 clone: `~/reels/studio/style-hype-type/clone/index.html` -> `clone/out.mp4`
- Compare (ref | ours, full frame and panel zoom, 9 moments): `~/reels/studio/style-hype-type/clone/compare.jpg`
- Measured spec: `~/reels/studio/style-hype-type/spec.md`; whole-reel notes: `~/reels/insta/styles/analysis/batch2/hypetype/notes.md`
- Demo: `~/reels/studio/style-hype-type/demo/final.mp4` (@your_vocab_account, D3 R1 "Бұл 4 сөзді жазылуынша оқысаң, қате болады"), sheet `demo/sheet.jpg`

## Measured anatomy
- **One word or one width-justified stack per screen.** Every line of a stack has the same width; each line gets its own font size
  (NO 211 px cap / FUCKING 122 / WAY. 123, all ~580 px wide). Single words fill 0.86-0.93 of the width.
- **Full stop = red dot**, 0.27 cap (single word) to 0.4 cap (stack), on the baseline; white dot on red backgrounds.
- **Backgrounds** are flat and change only on hard cuts: black 66 %, off-white 19 %, red 7 % (punch words). ~1 flip per second in the
  opening, then every ~2.6 s. Ink follows the bg: white on black (with red bloom, red radial glow #8A1622 -> #000, 26-34 px dot grid,
  soft red bokeh), black on off-white #EDECEC and on red #F2232D.
- **Type**: heavy wide grotesk caps (Montserrat 900, tracking -1 %), condensed heavy for red stack lines and long words (Oswald 700),
  outline variant (4 px stroke), small tracked labels (+12 %), small rotated accent words ("HA", "№345") that pop.
- **Motion** (all measured at 30 fps):
  - slam: scale 1.1 -> 1, blur 12 -> 0, 0.2 s expo.out
  - slide: x +35 % W -> 0 in 0.12 s power4.out, x-only blur 60 -> 0, ghost copies above/below at 10 %
  - letter stagger: 0.033 s per letter, rise 0.6 cap + blur, back.out(1.4); first letter squashes .6/1.3 then elastic
  - glitch: 3 one-frame x/skew steps + 30 px x-blur + flash, settles in 0.15 s
  - stretch: scaleX .74 -> 1.3, scaleY 1.7 -> .63 in 0.17 s, back to rest in 0.2 s expo.out
  - drop stack: lines from y +160 with y-blur, 0.1 s power3.out; the stack zooms out (1.75 -> 1) so the visible lines always fill the width
  - push-in +5 %/s on every hold, never shake
  - laser strike (line or X) draws in 0.1-0.12 s; exits: zoom-through the first letter (x12, expo.in, 0.48 s), whip (x -20 %, skew, x-blur 60,
    flash, 0.12 s), red-dot cut (dot x60 in 0.12 s into a red screen)
- **Sound**: hype VO (here British TTS for the English words) over a beatless drone, sub boom on every slam/stagger/glitch, soft thumps on
  stack lines, whoosh on slides/whips, ticks on letters and accents, zap on strikes, riser into zooms, bed drop-outs before sections; -14 LUFS.

## content.json
```json
{
  "duration": 20,                       // seconds (also the root data-duration)
  "colors": {"black":"#050505","white":"#EDECEC","red":"#F2232D"},   // optional
  "bed": true, "dropouts": [5.28],      // drone bed and its 0.22 s gaps before new sections
  "voice": [{"t": 4.15, "text": "breakfast", "voice": "Daniel"}],     // macOS say, British by default
  "screens": [
    {"t": 0.0, "bg": "black|white|red", "fx": "cut|slam|slide|stagger|glitch|stretch|drop",
     "exit": "cut|zoom|whip|dot",
     "lines": [{"text": "қате", "style": "big|cond|outline|small|ar", "color": "red", "dot": true,
                "case": "keep", "at": 0.15, "w": 900, "cap": 200}],
     "accents": [{"text": "№345", "x": 770, "y": 640, "rot": -8, "size": 70, "at": 0.35}],
     "strike": {"type": "line|x", "at": 0.25, "line": 1}}
  ]
}
```
- A screen lasts until the next screen's `t`. `*word*` inside a line paints it in the accent colour (red on black/white, white on red),
  e.g. stress in `[*БРЕК*-фэст]`.
- `case: "keep"` keeps mixed case (transcriptions); otherwise lines are uppercased.
- `at` (drop only) = seconds after the screen start when that line lands. Lines with the same `at` land together.
- Long `big` lines (>7 letters) switch to the condensed face automatically (`condenseOver` in the JSON changes the limit).
- `stackWidth` (default 820), `maxWidth` (980), `cy` (864) tune the layout.

## Render
`~/.local/ghost-mamba/envs/ghost/bin/python -I ~/.claude/skills/style-hype-type/template/make.py content.json OUT_DIR [--draft] [--no-render]`
(HyperFrames via `~/.claude/skills/ghost-editor/scripts/hf.sh`, then SFX synthesis with numpy and a two-pass loudnorm to -14 LUFS).

## Fonts (Kazakh / Russian / Arabic)
- The reference face is a wide neo-grotesk (Helvetica Black Extended / Archivo Black class) and a condensed heavy grotesk (Anton class).
  Archivo Black, Anton and Bebas have no cyrillic-ext, so: **Montserrat 900** (wide) and **Oswald 700** (condensed), both loaded from
  Google Fonts with cyrillic-ext. Checked in renders: ә ғ қ ң ө ұ ү һ і, «», №, →.
- All subsets (latin digits too) are force-loaded before measuring (`SAMPLE` string); otherwise widths are measured with a fallback font.
- Arabic: `"style": "ar"` uses Noto Naskh Arabic 700 (RTL, harakat checked in a render).
- Russian: covered by the same fonts.

## Accounts
- **@your_vocab_account**: wrong-vs-right pronunciation, "stop saying X" hooks, word lists as punches (demo). Kazakh text, English words in caps.
- **@your_ai_account**: loud intros to AI tools (the reference's own topic).
- **@your_quran_account**: only for short loud hooks, never under recitation.

## Known differences from the reference
- Fonts are Montserrat/Oswald, not the original extended grotesk: Montserrat is a little narrower per letter, so equal widths give
  slightly taller caps.
- The reference is a phone shot of a laptop; the template is full-frame 9:16 (the clone rebuilds the laptop wrapper in CSS only for the compare).
- Not in the template: the 3D extrude smear, the starburst + weight morph (outside the cloned segment), the column scroll-up of the
  "I DID NOT EVEN" stack (use a new `drop` screen instead), and product UI cards.
