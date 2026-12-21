# Block D: footage treatments (Sky Cloud clone)

Measured on full-res stills of `ref/after_crop.mp4` (30 fps). after_crop is the whole After window: title bar
y 0-75, content x 5-1072 / y 75-1905 (1067x1830, aspect 0.583, i.e. a 9:16 edit shown slightly cropped top/bottom).
**Edit coordinates** (1080x1920) used below: `X = (x-5)*1.012`, `Y = (y-75)*1.012 + 34` (uniform scale, centred
vertical crop of 34 px). All numbers are edit px unless marked "ac" (after_crop px).

Font: the reference is SF Pro Display (Apple grotesk). Closest Google font with Kazakh: **Inter**. Metrics check: the
measured x-height / cap ratio on «На другие» is 87/119 = 0.73 (Inter 0.75), x-height / font size 0.545 (Inter 0.546).

## 1. Full-bleed footage + one small centred word (19.7-22.2 s; same caption on every footage page)
- Footage fills the frame (object-fit cover), cut on the beat; the shots carry their own look (studio grey, club blue,
  flashes to black from the source). No added grade, vignette or blur.
- Caption: one spoken word, Inter **400**, white, **56 px** (cap 40 ac → 41), tracking -0.02 em, centred x = 540, **baseline 951**
  (cap centre 931, 48.5 % of height). Shadow very soft: `0 2px 12px rgba(0,0,0,.35)`.
- Word changes are **hard cuts** (no fade, no scale), one word at a time, ~0.3-0.6 s each.

## 2. Huge bold word behind the subject (4.9 s «На другие», 34.5 s «первый взгляд»)
- The word sits **behind** the subject: the performer's body / the man's head cover letters (matte layer above the
  text). In our build: footage → text → alpha matte of the same footage (assets/matte_b.webm, VP9 yuva420p,
  24 fps, frame-exact with foot_b: alpha = 0 where the pixel equals the flat sky #A46F3A, ramp over distance 2-8,
  0.7 px blur; ffmpeg colorkey left holes in the stone, so the key is done per frame in Python).
- «первый взгляд»: two lines, Inter **700**, lower case, **202 px**; x-height 109 ac (110); **line pitch 144 ac (146)
  → line-height 0.72**; widths: line 1 721 ac, line 2 643 ac; block centred at x ≈ 565 (placed over the subject,
  not page centre); line 1 baseline 419, line 2 baseline 564 (top quarter). Tracking ≈ -0.03 em.
  Subject top sits ~10 px above line 2's x-height top (head covers the middle of line 2).
- «На другие»: one line, Inter 700, **166 px** (cap 119 ac), baseline 844, centred x 538, width 781 ac.
- Shadow: soft dark halo, darkens the background ~25 % right under the letters, gone ~30 px away:
  `0 6px 30px rgba(0,0,0,.35)`.
- Entrance (30 fps): cut to the shot at 34.267, word first visible (faint, ~30 %) at 34.567 → tween starts ~0.27 s after the cut.
  Build: opacity 0→1 0.30 s power2.out; blur 24→0 0.45 s power2.out (still slightly soft until frame 8).
  opacity 0→1 and blur ≈ 24 px→0 over 0.37 s (settled 34.933), ease-out; at the same time it rises from +30 ac px:
  most of it in the first 0.4 s, then a long tail (still 8 px off at 35.2, settled by 36.0) → y +36→0, 1.3 s, power3.out.
  «На другие» uses the fast version: appears 1 frame after a whip-pan cut, sharp after 3 frames (0.1 s).
- The footage itself keeps moving under the fixed word (slow push-in of the source shot).

## 3. Split: speaker top, footage bottom, word on the seam (36.9-44, 51.7-61.5 s)
- **Seam y = 748 ac → 715 edit (37.2 % of height)**. Hard horizontal edge, no line, no shadow on the seam.
- Top panel 1080x715: speaker, head large and centred: head (hair-top→chin) 445 px tall, head centre x ≈ 521,
  eyes at y ≈ 378 (53 % of the panel). Studio speaker, no grade change.
- Bottom panel 1080x1205: footage, cover, centred; cut freely on the beat (the speaker panel keeps running).
- Word: Inter **700**, **91 px** (x-height 49 ac → 50), white, centred x 540, x-height centred on the seam
  (x-height top 694, baseline 743). Shadow `0 6px 24px rgba(0,0,0,.45)` (darkens 25 % for ~50 px under the word).
  One word at a time, **hard cuts** between words (checked frame by frame at 38.2-38.3: no fade/scale).
- Entering the split from a full shot is a hard cut.

## Shared on these pages: handle pill
- Centre x 540, centre y 1615, h 96, w ≈ 344, radius 48. Glass: white fill alpha .69 at top → .52 at bottom
  (measured on black), light 2 px rim, top inner highlight, backdrop blur. IG glyph 45 px + text Inter 700 57 px white,
  gap ≈ 18 px. (Probably owned by the global layer; included here so the compare matches.)

## Our 6 s demo (index.html)
| t | page |
|---|---|
| 0.0-1.8 | full-bleed footage (foot_a, src 3.0 s) + small word «хайп» (hard cut in at 0.10) |
| 1.8-3.8 | gravestone footage (foot_b, src 0.0) + «бірінші / көзқарас» behind the stone (matte_b.webm), enters 0.30 s after the cut |
| 3.8-6.0 | split: talk.mp4 (src 1.0) top, foot_c (src 2.3, cuts to the 2nd shot at 4.5) bottom; seam words «хайп» → «бірінші» → «көзқарас» (hard cuts at 4.9, 5.45) |

Speaker crop for talk.mp4 (head 280 px tall at x 530 / eyes y 770 in the source): scale 1.59, video box
1717x3053 at (-322, -821) inside the top panel → head 445 px, eyes y 378, centre x 521.
