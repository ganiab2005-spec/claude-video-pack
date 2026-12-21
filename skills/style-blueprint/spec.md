# Blueprint line-art story: measured spec

Main ref: DfMg2YyzgTb (@quranreview, 1080x1920, 30 fps, 82.4 s). Cloned segment: **0.0-11.0 s**
(hook sheet 01/7 + staggered transition + sheet 02/7 with ayah block). It shows the whole anatomy: paper + grid + arrows,
logo, karaoke caption, frame label, line-art draw-on with hatch, figure hops, handwritten labels, leader line, glow,
pink "?" + pulse ring, hook title in a Figma selection box, title block table, status panel with 7-bar step chart,
fade-through-paper transition, sun/glow motif, dashed relation line, Arabic ayah block.
Older detailed notes: ~/reels/insta/styles/analysis/batch2/blueprint/notes.md (same numbers, re-checked here).
Measured stills: ref/s_*.png (full res), ref/f10/*.png (10 fps), crops ref/c_*.png.

## Static sheet (never moves, no camera)
| part | px | colour |
|---|---|---|
| paper | full frame, radial vignette | centre #2858BB, mid-left #2656B9, top-mid #254FA5, corners #173D8B |
| minor grid | 1 px every 20 px, aligned to 0 | #3365C6 on paper (= rgba(110,160,255,.16)) |
| major grid | 2 px every 100 px (px 99-100, 199-200 ...) | #4A78D6 / #4C7BD8 (= rgba(140,180,255,.36)) |
| horizontal dimension arrows | y 49-50 and 1869-1870, x 80-1000, heads ~14 px open | #BED9FB / #C6DFFF |
| vertical dimension arrows | x 39-40 and 1039-1040, y 90-1830 | #CDE8FF |
| inner border | x 61-62 / 1017-1018, y 71-72 / 1847-1848, 2 px | #5381D3 |
| logo | icon 30x31 at (80,250) + bar + wordmark to x 290, y 250-281 | white; wordmark bold+regular ~26 px |
| background doodles | ○ × + △ zigzag dots, 2 px, ~25 % white, 20-40 px | drift/twinkle |

## Caption (karaoke)
- Manrope 600 36 px, line-height 50, centred, max width 880 (x 100-980). Line 1 cap top y 413, baseline ~440; line 2 +50.
- Yellow bar 6x40 #F2CC4A, 22 px left of the first word of line 1, y 410-450.
- Colours: unspoken #749EE8 (white ~40 %), spoken #FFFFFF, active #F2CC4A + glow 0 0 12px rgba(242,204,74,.45).
- In: opacity 0->1, blur 6->0, 0.2 s power2.out (first word already active). Out: opacity ->0, 0.12 s power1.in.
- Word switch: hard, 1 frame. Ref onsets: hook line 1 = 0.10 0.63 0.93 1.70 1.90 2.20 2.70, out 3.62;
  line 2 = 3.80 4.05 4.30 4.60, out 5.10; sheet 2 = 5.70 6.10 6.50 6.90 7.70 8.10 8.50 8.70 9.10 9.90 10.30.

## Frame label
"Frame N · description": Manrope 600 18 px, #CFEFFF, x 80, cap top ~598 at sheet start, drifts up ~9 px/s
(598 -> 557 over the hook), sine. Fades in with the caption (0.2 s, blur 4->0).

## Hook title (sheet 1 only)
- Inter Tight 900, 104 px, line-height 97 px, tracking -0.03 em, CAPS, centred x 540; line 1 caps y 1384-1460,
  line 2 y 1481-1555; vertical gradient per line #F7F6F3 -> #AFACA6; shadow 0 4px 10px rgba(10,30,80,.35).
- Selection box x 72-1009, y 1353-1563 at 0.9 s (2 px #E5CD80), 8 square handles 12 px (white fill, yellow border).
  Tag "H1 · Judul" Manrope 600 14 px #CFEFFF at (69,1333).
- Box: appears 0.60 s grey, tints to yellow by 0.73 s (4 frames). Title itself visible from frame 1.
- Whole title group: scale 1 -> 1.05 and y +15 px, 1.5 -> 3.8 s, sine.inOut (box 935 -> ~980 px wide).

## Line art
- Stroke #DBFDFF 3 px, round caps/joins; yellow parts #F3D288; pink #FEB2A0 (5 px for "?").
- Hand wobble (rough-like) + boil: displacement ~2 px, redrawn every 4 frames (0.133 s, avg measured 3.75 frames).
- Hatch: 45° lines 10 px apart, white ~15 %, inside closed shapes; appears with the outline (+2-3 frames).
- Draw-on: sequential, ~linear, ~1200 px/s; hook scene 0.10 -> 1.40 s (ground line, house 0.3-0.5, stairs 0.5-1.3,
  throne 1.1-1.3, crown 1.3-1.4, chest/coins 0.7-1.0). Sheet 2 figure 6.1-6.9 s.
- Hook geometry: house x 78-312, apex (197,972), walls from y 1045 to 1248; door 143-247 x 1122-1245; chest
  148-243 x 1180-1240, knob yellow; coins yellow x 150-255 y 1265-1283; "GUDANG" Manrope 800 16 px +0.2 em at y 1025.
  Steps 100x90: step1 x 332-432 y 1157-1247, each next +100 x, -90 y (5 steps); throne base 862-968 x 735-795,
  back 870-960 x 620-735, crown 883-945 x 585-612 yellow + radial glow (from 2.8 s).
- Figure: body 70x80 rounded top, head r 17, small hat triangle; stands on step n top; hops one step per beat
  (~0.25 s power2.inOut, small arc) at ~1.65, 2.25, 2.80 s (step 1 -> 4).
- Labels: Pangolin 30-36 px, fade + unblur 8->0 in 0.3-0.5 s, power2.out. Yellow #F3D288, cyan #B7E8FF, pink #FEB2A0.
  "penguasa" (582,625) at 3.0 s; leader line (720,640)->(860,678) draws 0.3 s at 2.85 s + yellow dot r 5.
- Pink "?" x 770-855 y 525-685, stroke-written 3.75 -> 4.15 s. Pulse ring centre (545,1045), r 100 -> 230, 3 px
  #F2A9A9, 4.25 -> 4.75 s power2.out, opacity 1 -> 0 over 0.6 s.
- Sheet 2: figure head (295,880) r 40, hat 245-345 x 822-860, body 208-378 x 940-1130 hatch; "Qarun" cyan centre
  (295,1195) 36 px; dashed yellow line y 959 x 405-675 (dash 12 / gap 8) 7.0-7.5 s; "sepupu" yellow centre (535,918)
  32 px 7.3 s; sun: dashed yellow circle (775,960) r 97, 16 thin rays r 30-150 white 35 %, radial glow r ~190,
  8.0-8.5 s; "Nabi Musa a.s." yellow centre (775,1115) 36 px 8.1 s.

## Ayah block (low position on sheet 2)
- Arabic Amiri 44 px #E5FDFF centre x 540, y 1300-1350; translation Manrope 700 20 px white, y 1380-1398, in quotes;
  source Manrope 700 15 px #E1D49F y 1418-1428. In: fade + unblur 8->0, 0.3 s at 9.5 s.

## Status panel (from sheet 2)
- x 86-527, y 1639-1790 (441x151), radius 10, fill #194399, border 2 px #E0F4FD. Float ±6 px x / ±2 px y, 6 s.
- Title Manrope 800 16 px +0.2 em CAPS #DDC964 at x 110, cap top 1662. Dot (497,1668) r 7 #F7CB6D, glow.
- Step chart: 7 bars, width 22, pitch 24, x from 108, bottom y 1727, heights 7 12 16 22 27 32 36.
  Done bars: stroke #E8E2BE 2 px, fill #80867C; todo bars stroke #5D7BC1 1.5 px, no fill.
- Sub-line Manrope 700 22 px #CFE6FF, centred x 297, y 1736-1752.
- In: fade + blur 0.25 s at 5.4 s.

## Title block table (always)
- x 559-990, y 1639-1790, 3 rows of 50 px, label column 559-710, border/lines 2 px #E6FAFF, fill #194399.
- Labels Manrope 800 16 px +0.2 em CAPS #B0CCFC at x 576. Values Pangolin 30 px #E8F9FF right-aligned to x 974.
- On a sheet change LEMBAR and DETAIL values crossfade 0.3 s (5.25 s), one more step-chart bar fills.

## Transition (sheet 1 -> 2), fade through paper, no move
5.00 drawing + title + labels + frame label -> 0 in 0.27 s power1.in; 5.10 caption -> 0 in 0.12 s;
5.25 table values crossfade; 5.40 panel in (0.25 s); 5.45 new frame label in; 5.60 new caption blur-in;
6.10 new drawing starts. Total ~0.77 s of change, 4-5 frames of near-empty paper (5.30-5.45).

## Sound (ref)
Voiceover only (-14.1 LUFS) over a near-silent pad (-35 dB); no SFX. Rebuild: optional soft pencil ticks on draw-ons,
a paper swish on sheet changes, very low pad.
