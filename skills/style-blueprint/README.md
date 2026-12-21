# Blueprint Line-Art Story

Cloned from DfMg2YyzgTb (@quranreview, 6.6k likes, 82 s; same family as De_lyltz9_- and DfGlrXLzWGb).
Clone job and evidence: `~/reels/studio/style-blueprint/` (ref stills, `clone/compare.jpg`, `clone/strip_*.jpg`,
`demo/final.mp4`, `demo/sheet.jpg`). All measured numbers: `spec.md` in this folder.

Compare sheet (reference left, ours right, same times): `~/reels/studio/style-blueprint/clone/compare.jpg`.

## Anatomy (1080x1920, measured)
- **Sheet (static, no camera):** paper radial #2858BB -> #173D8B corners; grid 1 px / 20 px (#3365C6) and 2 px / 100 px
  (#4A78D6); dimension arrows at y 50 / 1870 and x 40 / 1040; inner border 62-1018 x 72-1848; faint drifting doodles.
- **Logo** (80,250): crescent icon + bar + wordmark (`brand.bold` + `brand.regular`).
- **Caption** y 398 (cap top 413), Manrope 600 36/50, centred, max 880 px; unspoken #749EE8, spoken white, active
  #F2CC4A + glow, hard 1-frame switch; 6x40 yellow bar 22 px left of the first word. In: blur 6->0 + fade 0.2 s; out 0.12 s.
- **Frame label** x 80, y ~598, Manrope 600 18 #CFEFFF, drifts up ~6 px/s, boils with the art.
- **Line art** #DBFDFF 3 px, rough wobble + boil (turbulence seed swap every 4 frames, displacement ~1.6 px),
  draw-on linear ~1200 px/s, 45° hatch 10 px; yellow #F3D288, pink #FEB2A0, cyan #B7E8FF; labels fade + unblur 8->0.
- **Hook title** (sheet 1 only): Inter Tight 900 104/97, -0.03 em, CAPS, gradient #F7F6F3 -> #AFACA6, auto-fit to 890 px;
  selection box 72-1009 x 1353-1563 appears at 0.6 s (grey -> #E5CD80 in 4 frames), 8 handles; group scales 1 -> 1.05.
- **Ayah block** (low): Amiri 44 #E5FDFF at y 1290+, translation Manrope 700 20 white, source Manrope 700 15 #E1D49F;
  fade + unblur 0.3 s.
- **Status panel** (86,1639) 441x151 r 10, title Manrope 800 16 +0.2 em #DDC964, glowing dot, step chart (7 bars, or
  `panel.bars`), sub-line; floats ±6 px. **Title block** (559,1639) 431x151: 3 rows, labels Manrope 800 16 #B0CCFC,
  values handwritten (Shantell Sans 500, 28 px) right-aligned.
- **Sheet change** (fade through paper): drawing/title/ayah/label fade 0.27 s power1.in at `start`; caption out at
  start+0.27; at start+0.337 the table box, values and panel blink off for one frame and fade back in 0.23 s with the new
  values; new frame label at start+0.45; new drawing from ~start+0.5.

## content.json
```
duration          seconds (render.sh copies it into data-duration)
brand             { bold, regular }          logo + end card wordmark
table             { labels: [3 caps], project }
panel             { title, bars }            bars = steps in the chart (default = number of sheets)
total             N for "01/N"
hand, handWeight  optional hand font (default 'Shantell Sans' 500; "Pangolin, cursive" + 400 = the ref's Latin look)
outro             { at, tagline }            optional end card (everything fades 0.4 s, wordmark + tagline)
sheets[]          { start, detail, frame, title?, captions[], items[], ayah?, panel? }
  title           { tag, lines: [2 lines], boxAt }
  captions[]      { text, t: [onset per word] or [start, end] (spread by length), out? }  last caption of a sheet
                  leaves with the sheet change; set "out" for earlier ones
  panel           { sub, step }              first sheet with a panel fades it in
  ayah            { y, at, arabic, translation, source }
  items[]         drawn on at "at" (abs seconds) for "dur" (whole item) or "each" + "stagger" (parallel parts);
                  "instant": true = already on the sheet; colours: line | yellow | pink | cyan | white | #hex; "sw" = stroke px
```
Item types: `rect {x,y,w,h,hatch}`, `poly {pts,closed,hatch}`, `line {pts}`, `circle {cx,cy,r,hatch}`, `path {d,hatch,dash}`,
`dashline {pts,dashArray}`, `figure {x,y(feet),s}` (faceless person), `house {x,y,w,h,r}`, `stairs {x,y,n,w,h}`, `chest`,
`coins`, `crown`, `question {x,y,h}` (pink ?), `sun {cx,cy,r}` (rays + dashed ring), `rays {cx,cy,r0,r1,a0,a1,n}`,
`leader {pts:[[from],[to]]}` (pointer + dot), `label {text,x,y,color,size,font: hand|sans|caps|marker,anchor}`,
`glow {cx,cy,r,color}`, `ring {cx,cy,r0,r1}` (pink pulse), `group {items,hops:[{at,dx,dy}],sink,float}`.
Drawing area: y 620-1290 (keep 1290-1460 for the ayah block, 1630+ for panel/table). One idea per sheet, 4-6 s each,
~2.5-3 words/s in captions.

## Fonts (Kazakh / Russian / Arabic)
All shipped in `template/assets/fonts` (Google Fonts files, @font-face inline in index.html; the HyperFrames compiler
ignores linked CSS and only fetched the Latin subset of Pangolin, so the files are local).
- Manrope (caption, labels, table caps): Cyrillic yes, but **no ә ғ қ ң ұ** -> those letters fall back to `KzSans`
  (Inter Cyrillic) automatically; all other Kazakh letters (ө ү һ і) are in Manrope. Checked with fontTools and a render
  (`~/reels/studio/style-blueprint/tests/kz/kz.png`).
- Inter Tight 900 (hook title): full Kazakh coverage.
- Hand labels: the reference uses a Pangolin-like marker; Pangolin's Cyrillic looks like print, so the default is
  **Shantell Sans 500** (full Kazakh). Set `"hand": "Pangolin, cursive"` for Latin-only reels.
- Arabic: Amiri 400/700 (also the fallback for Arabic inside Russian lines). Quran text only from Tanzil
  (`a local Tanzil copy (tanzil.net)`), Russian meanings from Kuliev
  (`your local tools folder`).

## Render
`bash render.sh draft` (fast, silent) / `bash render.sh` (HyperFrames standard + `sound/make_sound.py`: wind bed, soft
pencil under every draw-on burst, paper flip on sheet changes, tick on pink rings, riffle on the outro, two-pass
loudnorm + limiter to -14 LUFS, peak about -1 dBFS) -> `final.mp4`, `sheet.jpg`. Edit the ambience lines in
`make_sound.py` (the demo uses wind 0-9.6 s and water 17.3-22.3 s). No music; with a Quran recitation, drop all SFX.

## Accounts
- **@your_quran_account** (main): prophet/Quran stories, ayah breakdowns in steps (demo: Д1·R3 «4 условия, чтобы не быть в
  убытке», 103:3, `examples/asr-4-conditions.json`, `~/reels/studio/style-blueprint/demo/final.mp4`).
- **@your_vocab_account**: word origins as a route map (e.g. salary <- salt), Kazakh captions (fonts covered).

## Known differences from the reference
- Fonts: Manrope for Plus Jakarta Sans (no Cyrillic), Shantell Sans for the Latin marker hand, Inter Tight for the
  title grotesk. The moon mascot and logo are replaced by a plain crescent line icon (no mascot).
- Background doodles are a fixed set (the ref re-lays them per sheet); the 1-frame blank at the sheet change is only on
  the table/panel (the ref's caption also blinks).
