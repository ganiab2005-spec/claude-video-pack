# Block A: speaker-text, measured spec

Source: `ref/after_crop.mp4`, hook 0.0-2.4 s (also the same system at 7.4, 12.3, 32.0 s).
after_crop is the QuickTime window content: the reel itself occupies **x 5..1069, y 14..1905** (1064x1891, scale 0.985;
the title bar overlaps its top 75 px, the player controls overlay it until 0.6 s, both belong to block F).
All numbers below are converted to our 1080x1920 frame: `x = (xr-5)/0.985, y = (yr-14)/0.985`.
Times are at 10 fps (frame index i = t*10 in `after10/`, i+1 in file names).

## Plate
- Dark studio, speaker lit warm. Background samples (6x6 avg, RGB): y100 (10,8,9); y300 (13-18,11-16,12-17);
  y500-1000 (17-23,15-19,16-20), right side +4 brighter than left; y1300 (12-16,10-11,11-12); y1500+ (3-6,1-4,2-5).
  -> near-black warm grey `#121011`, slight top fall-off, fast fade to `#030102` below y~1450.
- Skin (ref) forehead (194,123,94), cheek (179,109,83); shirt (34,30,31).
- Framing: ref head (hair top to chin) ~500 px, face centre (530, 705); shoulders fill the width.
- Ours: speaker from `talk.mp4` (copy, first 3.5 s) matted (ghost-editor `matte.py`, BiRefNet-portrait; alpha < 50
  clipped to kill curtain residue), punched in 1.8x so his face centre (535,715) lands on (530,705), graded
  (contrast 1.12, sat 1.04, warm mids), composited onto `assets/plate_bg.png` (the profile above) with
  `assets/shade.png` (top 35 % / bottom 55-80 % / side fall-off). Baked into `assets/plate.mp4` by `prep.sh`.
- Intro defocus: f00 heavy blur (~22 px), f01 ~9 px, f02 ~2 px, f03 sharp -> blur 22->0 over 0.32 s, power2.out,
  with scale 1.04->1.

## Type
Family class: neo-grotesk, Apple SF Pro Display-like (wide round о, straight-tailed у). Ours: **Inter**
(Google Fonts, covers Kazakh), text optical size (opsz 14: wider, closer to SF than Inter Display), weight 700.

Measured at t=1.6 (settled), ours px:

| # | role | ref word | ours word | colour | size | box |
|---|---|---|---|---|---|---|
| 1 | big white | Почему | Неге | #FFFFFF (П stem 253-255) | cap height 111 -> 152 px | x 157..688 (w 531), cap top 1105.6, baseline 1215 |
| 2 | blue glow | какой-то | бір ғана | #76A8F1 (118,168,241) | x-height 48 -> 88 px | x 331..706 (w 375), x-top 1209, baseline 1262.5 |
| 3 | white small | один | видео | cool white gradient top (210,222,241) -> bottom (188,201,225) | x-height ~47 -> 88 px | x 528..734 (w 206), x-top 1261, baseline 1306 |
| 4 | blue glow, typed | всего лишь | жарылады? | #76A8F1 | x-height 48 -> 88 px | x 280..755 (w 475), x-top 1316, baseline 1364.5 |

- Weight: П stem 23 px at cap 108 (0.21 cap) -> Bold-ish; small-word stems 13-15 px at x-height 48. Inter 700.
- Tracking: word 1 is 6.6 % narrower than Inter's natural width -> letter-spacing -0.055em; small words 5 % -> -0.025em.
- Leading: baselines 1215 / 1262.5 / 1306 / 1364.5 -> lines overlap (word 2's x-height sits over word 1's bottom
  ~10 px; word 4's top touches word 3's bottom). Each later word is in front of the earlier one.
- Layout: zig-zag, not aligned. Line centres x: 421 / 518 / 630 / 517 (we keep these centres for the Kazakh words).
- Stack sits on the chest, below the face, left of the raised hand.
- Blue glow (normal blend, it greys whatever white is behind it): falloff measured left of к and under всего,
  added over the dark plate: +4 px (+25,+45,+75), +12 px (+15,+30,+50), +36 px (+10,+15,+30), gone ~50 px.
  -> text-shadow 0 0 3px rgba(120,170,255,.8), 0 0 12px rgba(70,130,245,.65), 0 0 30px rgba(50,105,235,.5),
  0 0 56px rgba(40,90,220,.35).

## Motion (10 fps samples)
Group (all words) = one rig; scale + float measured on word 1 (width-based scale, centre position):

| t | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.6 | 1.7 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| scale | 1.205 | 1.155 | 1.10 | 1.075 | 1.044 | 1.033 | 1.019 | 1.01 | 1.004 | 1.0 | | | | | | | |
| dx | -44 | -44 | -34 | -40 | -35 | -31 | -33.5 | -31.5 | -23.5 | -13 | -8 | -8 | -5 | -3 | -0.5 | 0 | 0 |
| dy | -32.5 | -38.5 | 0 | +10.5 | +3 | -18 | -34 | -30 | -16.5 | -9.5 | -9.5 | -9.5 | -5.5 | +0.5 | +3 | 0 | -8 |

Scale decay fits power3.out over ~1 s; the float is a slow drift right (+44 px) with a vertical bob (+-20 px).
Ours: keyframed exactly (linear scale segments, sine.inOut position segments), then a slow drift up to (-8,-34) at 3.0 s.

- Word 1: on at frame 2 (t 0.067), motion-blurred (~6 px) -> sharp at 0.3.
- Word 2: ghost frame at 0.4 (about 35 px low, ~0.94 scale, ~50 % opacity, blurred), settled 0.5.
- Word 3: ghost at 0.7 (about 35 px low, ~0.72 scale, ~35 % opacity, grey), settled 0.8.
  -> rise: y +60 -> 0, scale 0.72 -> 1, opacity 0.2 -> 1, blur 12 -> 0, 0.2 s power2.out, start 0.35 / 0.65.
- Word 4 typed: each new letter appears oblique (italic-looking), blurred, smaller, ~50 % opacity, offset right,
  then solid on the next frame. в 0.9, с 1.0, е 1.0, г 1.1, о 1.2, л/и 1.3, ш 1.4, ь 1.45, done 1.5
  -> per letter opacity 0->1, x +12->0, scale 0.86->1, skewX -14->0, blur 5->0, 0.1 s power2.out, stagger 0.069 from 0.87.
- Light streak under word 4 (y 1375, white core ~3-5 px with glow), tail->head as fraction of word-4 width
  from its left edge: 0.9 (-.09..-.085, a dot), 1.0 (-.06..-.04), 1.1 (-.04..+.04), 1.2 (0..+.14), 1.3 (.12..34),
  1.4 (.24..51), 1.5 (.44..83), 1.6 (.62..1.13, past the word end, bright head), gone at 1.7.
  Gradient transparent tail -> white head.
- Handle pill (icon + handle), appears 0.6 (half) -> 0.7 (full), no movement.

## Handle pill
- Ref box x 371..709, y 1590..1686 -> ours centre (540, 1649), height 97, full radius.
- Padding left 31, icon 45x43 (rounded-square Instagram glyph, white 4 px stroke), gap 20, right padding 37.
- Text white bold, x-height 25 -> Inter 700 50 px (opsz 14). Ours: «@сенің_ник».
- Glass: over the black plate the fill reads (178) top, (112) middle, (147) bottom, rim (171-175) 1-2 px;
  -> white 68 % -> 43 % -> 57 % vertical gradient, 2 px rim rgba(255,255,255,.72), inner glow, backdrop blur 16, drop shadow.

## Not in this block
QuickTime title bar, player controls (0-0.6 s) and window corners = block F. Floating cards from 1.7 s and the
«двухминутный / трек» continuation are later beats of the same hook, not rebuilt here.

## Other moments of this block (seen, not rebuilt)
- 7.4 s: «А двухминутный» single white line (same white style, smaller ~60 px cap) on the chest, with a small
  glowing electric-blue "typing" icon (three dots in a pill, #5d93ff, same glow) above its left end.
- 12.3 s and 32.0 s in after_crop are sky pages (block C) at the times given in blocks.md; the speaker-text
  versions of those beats sit a little earlier/later and follow the same stack rules (white big + blue glow + white small).
