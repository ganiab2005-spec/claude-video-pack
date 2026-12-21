# Block C "sky" — measured spec

Source: `ref/after_crop.mp4`. That file still holds the macOS window: title bar y 0-75 and a 6 px frame. The edit
itself sits at **x 6-1072, y 76-1906 (1066x1830)**. Every number below is in the edit's own 1080x1920 frame
(crop 1066:1830:6:76, then scale 1080x1920: sx 1.013, sy 1.049). Normalised stills are in `ref/n_<t>.png`.
The window is shown at about 60 % of the original resolution, so it is soft. Measure proportions from it, not fine
detail. Fixed horizontal streaks and dot moiré come from that rescaling and are noted where they matter.

## Pages and times (ref, 10 fps index = t*10+1)
| page | ref in → out | what |
|---|---|---|
| p1 clouds only | 15.37 → 18.30 (cut to speaker) | sky + cloud band, small two-line lead built word by word |
| p2 photo card | 24.70 → 31.0 | 24.7 card + note; 26.9 lead swaps to «ещё больше…»; 27.3-28.5 tiles pop in and the card pulls back (cluster) |
| p3 post cards | 44.83 → 50.6 | 3D post card + blurred card behind; lead line 1 at 44.9, tier 2 «привязанности» at 46.4 |

Cut into a sky page: a hard cut onto one near-white frame (p1 #F4F8FF, p2 the white frame with the card glowing), then
the sky. On p3 a white wash fades over 4 frames (0.13 s).

## Sky gradient (sampled 6x6 at x = 40, settled frames 25.6 / 29.6)
y 20 `#3A67CA`-`#3E6CD2` · y 220 `#4370D6` · y 520 `#517EDF` · y 720 `#5B8AE5` · y 920 `#6492EC` · y 1120 `#6B9BF5`
(just above the clouds) · gaps between cloud rows y 1620-1820 `#92B5F6`-`#A5BEEF`.
Page 1 is about 2 % greyer (`#416ACC` top, `#759FF5` at y 1120). Page 3 is about 3 % lighter at the top (`#4373D8`).

## Clouds (the signature)
- Two rows of real cumulus seen from the side, both **strongly defocused** (edges soften over 60-90 px):
  - **far row**: wavy top edge at y 1130-1250 (rises left→right on p1 and p2, flatter on p3). The lit tops are a white
    band about 150 px tall (`#E0EBF6`-`#E4EDF9`). Under it sits a blue-grey shadow belly (`#A8B1C6`-`#B9C2D8`) at
    y 1400-1520. The bottom edge fades into the sky (`#92B5F6`).
  - **near row** along the bottom, y 1700-1920: brighter puffs (`#E9F3FE`, `#DDE6F5`) with blue sky gaps between them.
- Lit from above: white tops, grey-blue undersides, no hard outlines, no visible noise detail (all blurred).
- Motion: almost static within a page. A slow horizontal drift of about 10-30 px/s, the near row a little faster
  (parallax).
- Ours: rendered in **Blender Cycles (true volumetric scattering)**, `blender/clouds.py`. Each row is a long box with
  a Principled Volume, density from 4D Perlin fBm (scale 0.42, detail 6, plus fine noise at 1.6) inside an elliptical
  tube that is flattened at the base and pushed along a 1D noise wave, so the row is wavy. Sun 6 W/m² from 12° off
  vertical, blue world light 0.9 for the shadow bellies, 24 volume bounces, transparent film. Far row: 960x430 on GPU, 40 spp. Near row:
  720x322 on CPU, 24 spp, camera 2.6 up and pitched 6° down. `blender/prep.py` scales both to 1344 px wide. It shades
  the far row's underside grey-blue: from 100 to 260 px below each column's top edge it mixes 60 % toward
  (0.68, 0.71, 0.79). Then it applies a Gaussian depth-of-field blur on premultiplied alpha (far 15 px, near 13 px).
  Placement: the far row is shown 1540 px wide at left -230, top 990 / 1040 / 870 on p1 / p2 / p3. The near row is
  1344 px wide at left -132, top 1590 / 1620 / 1600. Drift: far -40→-10 px, near 0→+50 px per page, linear. Each
  page has its own copy of each layer.
- p1 also has blotchy **dot-pattern patches** over the sky: an 11 px grid of dots about 3.5 px across, darker than
  the sky. They look like a texture or moiré of the original edit. Ours uses a dot layer (rgba(60,85,150,.75))
  masked by a random low-frequency patch mask (`assets/dotmask.png`).

## Type (grotesk, close to SF Pro Display / Inter Tight; ours: Inter Tight, which covers Cyrillic and Kazakh)
| lead | size | measured |
|---|---|---|
| p1 small lead, 2 lines, centred | Bold 74 px, line pitch 72 | x-height 40 px; line 1 baseline y 944, line 2 baseline y 1016; «тогда как» 355 px wide; tracking about -0.025em |
| p2 lead, 1 line, centred | Bold 52 px | x-height 27-28 px, baseline y 328 (y 317 after the swap) |
| p3 line 1 | Bold 52 px | x-height 28, baseline y 296, «а чтобы вызвать вот это чувство» x 87-993 |
| p3 tier 2 | ExtraBold 84 px | x-height 43, baseline y 392, «привязанности» x 213-868 |
Colour white with a faint blue glow. Word build: each word fades in from blur (10 px → 0) and from a pale blue-white
to white over about 0.25-0.3 s, rising a few px. Words fade in at their place in the final centred line (p3 line 1
starts at the line's final left x 87). Ref word onsets on p1: 15.43 / 16.00 / 16.20 / 16.35 / 16.60 / 16.75. Tier 2 on
p3 also scales down from about 1.08.

## Handle pill (every page)
x 368-712, y 1588-1688 (344x100, fully rounded). White glass: about 25 % white fill, 2 px light border, inner top
highlight. Icon plus handle in SemiBold about 44 px.

## p2 photo card
- Settled at 25.6: outer box 613 x 800, centre (572, 1085), **rotation +2.5°** (clockwise). Thick **white border 22 px**,
  outer radius about 30, inner photo radius about 12. Soft blue drop shadow plus a light halo. A slight perspective
  (left edge a few px shorter) is ignored.
- Entry: from 530 px wide (centre 540, 1075, rotation 0) to the settled size in about 0.9 s, power2.out. The first frame
  is overexposed.
- **Glass track pill** on the photo: 410 x 100, fully rounded, about 100 px above the card's bottom border. Fill runs
  from dark smoked glass (`#2A2A2E` about 90 %) to white at the right end, with an inner top highlight. White icon
  disc Ø68 with a blue ♫. Name Bold 38 px white; second line SemiBold 24 px at 75 % white («трек»).
- **3D note**: a white beamed ♫, about 230 x 270, over the card's top-left corner (its right head sits on the corner),
  with a slight grey extrusion. It flies in from off-screen left at about y 870 between 24.73 and 25.4, spinning on Y
  and growing from about 0.45 to 1.
- **Cluster** (27.3 → 29.6): the card scales to 0.84 and then to 0.67 (613 → 410 wide), centre about (505, 1005),
  rotation 3-3.5°. Tiles with a white 8-10 px border and radius 18-26 appear around it, some depth-blurred: photo
  128² at (555, 505) blurred; globe icon 78² at (775, 575) blurred; radio icon 145² at (90, 855); photo 206² at
  (815, 848); photo 207² at (48, 1245); mic icon 100² at (835, 1275) blurred; YouTube icon 110² at (470, 1640). Icon
  tiles: white tile, inner rounded square with a 6 px blue `#3D6FE0` stroke. All drift outward slowly as the camera
  pulls back.

## p3 post cards
- Main card corners at 46.8: TL (312, 640), TR (865, 545), BR (915, 1720), BL (330, 1640). The right edge is 1175 tall
  and the left 1000, so the card is turned on Y about 18-20° (right side nearer) with roll about -1°. At 45.0 it is a
  little smaller and less turned (TL 345, 690 … BR 885, 1660). It keeps turning and growing slowly over the page.
- White border 14 px, outer radius about 46. Photo full-bleed with a dark navy gradient on the lower 45 %.
- UI: blue badge (white rounded square «47» plus «день») at the top left; avatar circle, @name, blue «Подписаться» pill
  that changes into a glass «✓ Вы подписаны» at about 46.3; a two-line caption; heart on the right; send arrow at the
  bottom right.
- Back card: same design, about 0.6x, at x 870-1080, y 615-1220. Blurred about 7 px, turned the same way, cut off by
  the right edge.

## Motion summary (10 fps reading)
- Pages hard-cut through a white frame. Nothing pops: cards push in and turn continuously (sine/power2), and tiles
  fade, scale and blur in (0.45 s, power3.out).
- Clouds drift slowly with parallax. Text builds word by word.

## Ours (index.html, 7.2 s)
p1 0-2.4 «ал рилсті / бір рет көреді» · p2 2.4-4.8 card (assets/card.jpg) + note + «одан да көп» → cluster ·
p3 4.8-7.2 post cards «сезім тудыру үшін / байланыс».
Compare pairs (ref → ours): 16.5→1.13, 17.8→2.3, 25.6→3.35, 29.6→4.6, 45.0→4.97, 46.8→6.77.

## Iterations and remaining gaps (compare.jpg)
1. First render: clouds too crisp and too thin, handle text too small, the post card not turned enough, the back card
   off-screen, the p3 white wash too short, the dots invisible.
2. Real Blender near row, thicker note, handle auto width at 50 px, post card turned to rotY -20→-27, wash 0.45 s.
3. Underside shading plus a stronger blur on the far row. The row was raised and widened to 1540 px, the dots made
   darker, and the back card moved into view.

Still different:
- Clouds: the reference band is smoother and greyer, with almost no billow detail (it is very defocused). Ours keeps
  some volumetric texture, and its lit top is a little whiter and higher in contrast.
- Typeface: Inter Tight, not the original grotesk (it looks like SF Pro Display). It is close but not identical.
- Content differs by design: the user's photo, B-roll stills on the tiles, and Kazakh words.
- The note is a flat SVG with a fake extrusion, not a real 3D model. It spins on Y in CSS.
- p2 is shortened. The reference spends about 6 s on the card and then the cluster (with a lead swap); ours spends
  2.4 s and keeps one lead.
- The reference's horizontal streaks on p2 and p3 come from the window being rescaled and are not reproduced.
