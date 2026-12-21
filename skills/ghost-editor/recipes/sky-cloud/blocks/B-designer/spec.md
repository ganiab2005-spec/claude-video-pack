# Block B "designer" — measured spec

Source: `ref/after_crop.mp4`. The crop still contains the macOS window chrome: the edit itself is the region
x 7-1071, y 76-1907 (1064x1831), so every number below is that region rescaled to 1080x1920
(sx 1.015, sy 1.0486). Times: 30 fps frames (`f`), ref stills `refstills/p1_NNN.png` = 3.000 s + (NNN-1)/30,
`p2_NNN.png` = 9.000 s + (NNN-1)/30. At 10 fps the same events are 3 x coarser (f/3).

| page | ref in after_crop | ref length | ours |
|---|---|---|---|
| 1 selection box | 3.133-5.367 s (p1_005 … p1_072), cut in from the hook, motion-blur cut out to concert footage | 67 f = 2.23 s | 0.0-2.5 s (tail held 8 f longer) |
| 2 spec card | 9.133-11.37 s (p2_005 … p2_072), then a photo card (block C) drops in | 67 f = 2.23 s | 2.5-5.0 s |

## Page 1 — photo in a Figma selection box

**Page:** flat light grey `#F0F0F0` (samples 239-242, no texture, no vignette).

**Box (settled, scale 1):** x 110-973, y 666-1189 → 863 x 523, centre (541.5, 927.5). No outline stroke between
the handles (the brief said "orange outline": there is none, only a ~1 px light rim from compression).
Fill = vertical gradient sampled at x 200: `#747D93` 0 % · `#687796` 7 % · `#5E6F90` 26 % · `#54617E` 50 % ·
`#4A586E` 76 % · `#43505F` 95 % (cool slate blue-grey, darker at the bottom).

**Handles:** 4 solid squares, 25 x 25 px, centred exactly on the box corners, colour `#EE6A0E` (sampled
235,99,9 on a soft frame), no border, no fill change, no side handles.

**Group entrance (box + handles + words scale together about the box centre):**
scale 0.72 → 1 over 2.0 s, ease power4.out. Measured scale: f4 0.80 · f14 0.912 · f21 0.944 · f26 0.966 ·
f35 0.985 · f45 0.997 · f50+ 1.0. First 4 frames (f0-f3) are motion-blurred (≈10 px), sharp from f4.

**Photo inside the box (one photo per step, hard swaps, centred on the box centre, slightly portrait):**

| step | from frame | size at scale 1 (w x h) |
|---|---|---|
| 1 | f0 | 133 x 136 (tiny thumbnail) |
| 2 | f5 | 251 x 257 |
| 3 | f10 | 347 x 356 |
| 4 | f14 | 378 x 388 |
| 5 | f19 | 429 x 441 |

In the reference each step is a different photo; ours uses different crops of the one user photo.

**Words under the box** (part of the scaled group): SF-Pro-like grotesk, Medium, black `#111`, lowercase.
`способен` (ref) 228 px wide, ascender-to-baseline 38 px at scale .935 → Inter 500, 57 px, tracking -0.045 em.
Left word centred x ≈ 304, baseline y ≈ 1282 (scale 1); right word centred x ≈ 781, baseline ≈ 1266 (≈ 15 px higher
than the left one). Entrances: left f1-f4 (from y +30, blur 10 px, opacity 0; power2.out); right f12-f14
(from y +50, blur 8 px, opacity 0).

**Glitch transition f22-f25 (4 frames, one look per frame, hard cuts):**
f22 over-exposed (everything near white, box only as pale shapes) · f23 black frame, box parts amber/sepia ·
f24 dark negative of the NEXT state (inverted: photo negative, handles turn blue, words still visible) ·
f25 over-exposed next state · f26 clean next state.

**Next state (f26 → end):** the photo fills the whole box (863 x 523, cover). Words gone.
- Name label: white, Inter Bold 90 px (ref `madk1d`: 317 px wide, ascender top y 730, baseline 799),
  right edge 60 px inside the box's right edge, tracking -0.02 em.
- Drawn arrow: black 3 px round stroke, a shallow U from (515, 830) dipping to y ≈ 868 and up to (710, 832),
  filled triangle head; draws on f28-f41 (power1.inOut), head appears f41.
- Crown sticker: black crown with a white band, ≈ 145 x 107 px, rotated ≈ -9°, sitting on the box's top edge at
  x 195-340, y 588-695; pops f52-f59 from 15 % with back.out overshoot.
- Yellow star `#F4EF3C` with a soft yellow glow (≈ 60 px), right tip of the crown (cx 340, cy 625); pops f60-f64.

## Page 2 — typography spec card on a pixel-dot page

**Background = sky page + white wash + dot layer (all static, no drift):**
- Sky gradient (x-independent above y 1000): `#426BCF` y 0-130 · `#4B73D4` 280 · `#5A84E0` 600 · `#6B94EB` 920 ·
  `#739DF3` 1080. Cloud band: white crest `#E3ECF8` (left y ≈ 1260, dips to ≈ 1340 at centre, rises to ≈ 1150 on the
  right), grey underside `#B5BED3` ≈ 150 px below the crest, then `#98B6F4` → `#C8D8F9` at the bottom with faint
  lower clouds. All edges very soft (blur 25-60 px).
- White wash ("pixel page"): f11-f19 in (sine.inOut), held, f31-f40 out. Colour `#F3F5F9`, fully opaque in the top
  third, ≈ 0.82 at y 1450, ≈ 0.57 at the bottom (the sky still shows faintly at the bottom).
- Dot layer: halftone dots on a 12 px grid (measured pitch 11.8 px), max dot Ø ≈ 6 px, dark grey
  (centre ≈ #B8B8BE on white, darker blue on the sky = a ~40 % dark grey over everything), grouped into static
  irregular blobs 60-250 px across with dots shrinking at blob edges. Fades in f3-f7 and stays.

**Card (settled):** x 287-798, y 818-1307 → 511 x 489, radius 16, fill `#F9F9FB`, a 16 px grey-blue slab
`#AEBAD8` under the bottom edge (y 1309-1325) + soft blue shadow.
- Entrance: f1 ghost (opacity ≈ .25, blur ≈ 8 px, scale .955), f2 frosted (~.7), f4 solid & sharp.
- Drift: x -85 → 0 from f1, power3.out over 48 f (title left edge 252 → 333; f16 287, f24 310, f28 316, f40 329).
- Top row (y 848-888): left and right two-line labels, Medium 18-19 px, line pitch 23 px, `#2A2E38`, centred at
  card-x 87 and 424. They switch every 6 frames (hard cuts): f7 «Reason/Grund · Raison/Motivo», f13
  «Причина/Ragione · 理由/Razón», f19 «Sebab/Neden · سبب/Grund», f25 «Main reason/Hauptgrund · Raison/Причина» (final).
- Centre pills: «SF Pro Display» 119 x 22 at card (195, 26) and «Medium · -56» 105 x 23 at (203, 53); 1.5 px
  `#4A4F5C` border, full radius, 12.5 px text.
- Title: 2 lines, SF Pro Display Medium, `#1A1A1E`. Ref «Главная/причина»: line 1 cap 928-1013 (85 px cap height),
  397 px wide; line 2 418 px wide, baseline 1131, descender 1149; line pitch 117 px; centred (4 px left of the card
  centre). Ours: Inter 500, 116.5 px / 117 px, tracking -0.075 em (calibrated: widths within 1 %).
- Caret: solid bar 7 x 98 px, `#5485EE`, y 1042-1140, 21 px right of line 2. **It never blinks and there is no
  typing in the reference**: the title is complete in the first frame the card is visible (f1, ghosted) and stays
  so to the end, so we do the same (typing speed = none; caret on for the whole page).
- Swatch row, centre y 1202: ● `#1B2A4E` (Ø 20) + «#1B2A4E» dark, ● `#4F87F5` + «#4F87F5» in blue; Medium 22 px.
- Description: two centred lines, ≈ 9.5 px, grey `#80848E`, y 1245 / 1259.

**Floating items (settled positions; each enters as a blurred, faded square that sharpens in 3-7 frames):**

| item | box (x, y, w x h) | look | in |
|---|---|---|---|
| dot tile | 255, 1358, 120 x 125 | white `#F8F9FB`, r 6, 6x6 grey dots pitch 19 | f16 |
| blue chip | 160, 1276, 76 x 96 | `#4F87F5`, 6 px white border, r 12 | f22 |
| music icon | 846, 586, 168 x 176 | white 17 px frame r 34, blue `#5B90F3→#4A80EE` inside, white ♫ | f26-f32 (note from f29) |
| glass rect L | 35, 1015, 203 x 175 | translucent light blue, 5 px white border, r 16 | f35 |
| glass rect top | 138, 643, 219 x 123 | same | f46 |
| blurred blue square | 745, 670, 80 x 80 | `#4F87F5`, blur 3 px, .85 | ≈ f49 |
| small glass (right) | ≈ 880, 800, 62 x 58 | pale glass with tiny text | f61 |

The items layer drifts ≈ +20 px to the right over the page.

## Shared overlay (not part of this block, kept so the compare matches)

Handle pill: centred, y 1590-1688 (98 px tall, radius 49), white glass (fill ≈ white 22 %, 2 px white 55 % border,
soft shadow), Instagram glyph + Bold 52 px white text. On the white page it is almost invisible (white on white).
Element `#handle` — drop it when the global overlay is added at assembly.

## Fonts

SF Pro (reference) is not on Google Fonts; Inter 500/600/700 (bundled + Cyrillic/Kazakh from Google Fonts) is the
closest match, calibrated by width and cap height against the reference words.
