# serif-diagram: measured spec (ref Dfnr84ERjTo, @eigenquest "stir your coffee")

Clone segment: source 7.2-17.2 s (10.0 s), the "1D: a string on a ruler" scene. It shows the whole anatomy:
caption hand-over, Manim "Write" title, wave string falling onto a ruler that strokes on, scrunch/tangle/S morph,
measurement labels, hatched "off the ruler" walls, karaoke captions with 4 sentence swaps, grey citation.
Clone time T = source - 7.2 (= seg.mp4 time - 0.2). Measured from full-res PNGs (ref/s_*.png), 10 fps strips
(ref/diag_strip.jpg, ref/morph5.jpg), 30 fps strips (ref/ruler30.jpg, ref/title30.jpg) and a 30 fps caption
luminance track (ref/cap_track.txt). Static camera, no grain, no vignette, pure black.

## Layout (1080x1920, centred on x 540)
| element | measured |
|---|---|
| background | #000000 |
| title "1D" (upright, yellow #efdeaf) | ink x 275-338, cap top 193, baseline 229 (cap 36 px -> 54 px) |
| title phrase (italic, white #fdfdfd) | ink x 384-811, x-height top 202, baseline 229/230 (~56 px); gap 1D->phrase 46 px; whole line centred |
| caption, 1 line | ink y 1363-1411, baseline 1399, cap 33 px, x-height 24 -> 50 px; centred (x 278-798 for 25 chars) |
| caption, 2 lines | baselines 1369 / 1435 (pitch 66), balanced line breaks (text-wrap: balance), max width 896 |
| citation (italic, #8a8a8a) | ink y 1510-1534, baseline 1529, x-height 12 -> ~26 px, centred (x 286-794) |
| string | stroke 8 px #f0f0f0, round caps/joins; end dots r 10 white |
| wave (T 0-1.0) | x 150-930, centre y 620, amplitude 40, wavelength 520, travelling left 160 px/s; y = cy - A cos(k(x-400+160T)) |
| ruler | rect x 124-955 (831x57), y 1008-1065, border 3 px #bababa, fill #131618; 0 at x 150, 10 at x 930 (78 px/cm) |
| ruler ticks | major 3 px x 24 px (y 1008-1032), half-cm minor 3 x 14 (1008-1022), #b5b5b5; numerals ~20 px upright #8a8c8e, baseline ~1056 |
| flat string on ruler | y 995 (touches ruler top) |
| dashed baseline (after lift) | y 995, 3 px, dash 14 / gap 5, #6c6c6c, x 135-944 |
| final S | rows y 960 / 867.5 / 775.5; left end dot (321,960); right bend outer x 823; left bend outer x 271; right end dot (727,776) |
| teal group | arrow y 960 x 150->305 (5 px, #6cbbc2) + head 16 px; dot r 10 #5bbcce at (321,960); dashed vertical x 150 960->994; dashed ring r 13 at (150,994); label "+2.2 cm" italic 36 px #95bfc3, ink x 170-303, baseline ~926 |
| red group | line y 775 x 930->745 (5 px, #d8625f) + head; dot r 12 #f65a53 at (729,775); dashed vertical x 930 775->982 (2.5 px, dash 9/5, #c0606a); dashed ring r 13 at (930,994); label "-2.6 cm" italic 36 px #cf7680, ink x 763-894, y 716-742 |
| walls | hatched rects x 18-118 and 962-1062, y 680-1063; 45 deg "/" lines 2 px #3e2d2f every 22 px (horizontal pitch) on #040000; labels "off the ruler" italic ~32 px #cf7680, ink y 639-666, x 14-155 / 925-1067 |

## Type
One family: transitional text serif (ref looks like Source Serif). Clone: **Source Serif 4** (Google, opsz 8-60,
roman + italic, has cyrillic-ext: Kazakh letters OK). Width test: ref caption w/cap = 15.8, Source Serif 4 = 16.2
(closest of 20 serif fonts tried, see fonttest/). Lowercase titles, sentence-case captions, italic for labels,
section phrase and citation.

## Colours
black #000, line white #f0f0f0, text lit #fdfdfd, caption unlit #6d6d6d, yellow tag #efdeaf, citation #8a8a8a,
teal line #6cbbc2 / dot #5bbcce / text #95bfc3, red line #d8625f / dot #f65a53 / text #cf7680,
ruler border #bababa, ruler fill #131618, numerals #8a8c8e, dashed base #6c6c6c, hatch #3e2d2f.

## Timing (clone T, seconds; 30 fps measurements)
| T | event |
|---|---|
| 0-0.90 | previous 2-line caption fully lit; wave travels |
| 0.90-0.97 | previous caption fades out (opacity, no move) |
| 0.93-1.07 | old citation fades out; new citation fades in 1.17-1.30 |
| 0.97-1.67 | title Write: "1D" outline 0.97, fill by 1.10; phrase glyphs start 1.07-1.53 (~34 glyph/s), each outline 0.05 s then fill 0.12 s |
| 1.00-2.25 | wave amplitude 40 -> 0 (power2.inOut) |
| 1.05-2.35 | string centre y 620 -> 995 (power2.inOut) |
| 1.10 | caption 1 in: opacity 0->1 in 0.10 s, y +13 -> 0 in 0.20 s power2.out |
| 1.27-2.59 | ruler border strokes on clockwise from top-left (power3.inOut, perimeter 1776 px) |
| 1.50-1.95 | ruler fill + ticks + numerals fade in |
| 2.70-3.00 | small wiggle grows on the flat string |
| 2.90-3.70 | string lifts y 995 -> 750 (power2.inOut), loops grow into "Ω" loops |
| 3.00-3.20 | dashed baseline fades in |
| 3.60-4.10 | tangle holds, knot in the middle slowly twists |
| 4.10-4.95 | untangle into the S (power2.inOut) |
| 6.17-6.37 | teal measure group fades in (0.2 s), left dot tints white -> teal |
| 6.95-7.20 | hatched walls + "off the ruler" labels fade in |
| 8.20-8.40 | red measure group fades in, right dot white -> red (r 10 -> 12) |
| caption swaps | out 0.07 s (opacity) / ~0.1 s black / in (0.10 s fade, 0.20 s 13 px rise): C1 2.77 out, C2 2.93 in, 5.73 out, C3 5.90 in, 8.10 out, C4 8.27 in, 9.80 out |
| word lights | grey -> lit in 0.12 s sine.inOut. C1 1.13 1.67 1.77 1.97 2.23 2.37; C2 3.00 3.27 3.40 3.97 4.10 4.37 4.47 4.63 4.83 5.00 5.30; C3 5.97 6.40 6.60 6.87 7.20 7.40 7.50 7.67; C4 8.37 8.53 8.70 8.93 9.20 |

No bounce, no blur, no camera move, no cuts. Everything is a stroke draw-on, a fade, or a path morph.

## Sound (whole ref)
-14.3 LUFS; calm VO ~3.5 words/s; soft chord pad ~10 dB under the voice; one low boom on the key reveal; no whooshes,
no clicks on word lights.
