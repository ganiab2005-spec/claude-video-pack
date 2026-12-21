# Block E: phone mockup over clouds (Sky Cloud clone)

Reference: `ref/after_crop.mp4` 65.5-73.9 s (8.4 s). Comp time t = ref time - 65.5. 1080x1920, 30 fps.
(The brief said ~4 s; the reference moment is 8.4 s long, so the block keeps the full length for a 1:1 compare.
For a 4 s cut use t 0-4.0 (entrance + post) or t 4.4-8.4 (pills, flip, profile).)
after_crop includes the After-window chrome (title bar y 0-75, rounded bottom corners): that is block F, not here.

## Timeline (measured on 10 fps + 30 fps frames)
| t (s) | ref | what |
|---|---|---|
| 0.00 | 65.50 | cut from speaker: white wash over sky, opacity 0.80 -> 0.57 (0.033) -> 0.22 (0.10) -> 0.07 (0.167) -> 0 (0.233): expo.out |
| 0.10-0.55 | 65.6-66.05 | phone fades in (ghost ~0.3 at 65.6, solid by 66.0), lower half veiled by cloud haze; strong defocus |
| 0.1-1.6 | 65.6-67.1 | phone grows, expo-out: width at y=840: 320 (65.9), 404, 469, 525, 563, 583, 595 (67.1); centre x 520 -> 548; blur ~28 px -> 18 -> 9 -> 3.5 -> sharp at 66.5 |
| 0.9-1.1 | 66.4-66.6 | screen: header only -> post content fades in |
| 1.6-2.4 | 67.1-67.9 | hold (pose P671) |
| 2.4-3.4 | 67.9-68.9 | ease to P695 (right edge 846 -> 916, left fixed at 250) |
| 3.3 / 3.4 / 3.7 | 68.8 / 68.9 / 69.2 | glass reaction pills pop in (blur -> sharp): fire+count left, heart right, star-eyes+count right-bottom; counts tick 81->92->97, 21->23->25 |
| 4.6-5.4 | 70.1-70.9 | ease to P710 (moves left ~80 px: left edge 246 -> 170) |
| 5.0-5.3 | 70.5-70.8 | "доступно 14 дней" pill blurs in over the post (rotated -3.2 deg) |
| 5.6-6.4 | 71.1-71.9 | flip: Y-spin, right edge recedes, ease-in then fast (edge-on at 71.45, frame-blended), settles; screen shows the profile after; heavy motion blur |
| 5.62-5.87 | 71.1-71.35 | all floating pills fade out with blur |
| 6.2-7.0 | 71.7-72.5 | drifts right to P725 (left 124 -> 222, right 812 -> 955), ease-out |
| 6.6-6.9 | 72.1-72.4 | link line on the profile gets a blue outline + glow; "закрытая ссылка" pill blurs in (rotated -2.4 deg) |
| 7.9-8.4 | 73.4-73.9 | tiny settle down (~10 px) |

## Camera / poses (fitted, tools/fit_pose2.py, rms 0.7 px)
Pinhole, f = 869 px (29 mm on a 36 mm sensor across 1080 px), camera at origin looking -Z. Phone 70.6 x 146.6 x 8.25 mm.
Positions in cm, rotations XYZ Euler deg (Blender `rig`):
- P667 (66.7) pos (-0.17,-2.655,-10.40) rot (-6.17,-9.31,2.22)
- P671 (67.1) pos (-0.044,-2.771,-9.846) rot (-5.41,-9.83,1.94)
- P695 (69.5) pos (0.336,-3.297,-8.764) rot (-4.89,-9.39,2.33)
- P710 (71.0) pos (-0.492,-3.10,-8.712) rot (-8.05,-7.95,3.65)
- P725 (72.5) pos (0.423,-3.665,-8.353) rot (-0.33,-7.07,2.0) -> back face shown: (0.33,172.93,2.0)
Reading: phone top tilted away ~6 deg, yawed ~9 deg (right edge nearer, right side face visible), rolled ~2-3 deg (top edge rises to the right ~4-6 deg).
On screen: top edge y 554-650, width 560-735 px, bottom runs off the frame after 67.5.

## Phone body
- Silhouette: rounded rect, outer corner radius 10 mm (~75 px at 690 px width). Rim visible from the front 12-16 px
  (1.4 mm metal + rounded edge), black border 8-10 px (1.3 mm). Screen 65.2 x 141.2 mm (1179x2556 texture).
- Rim colour: lit right side #d7dbde-#d3dcdf (white titanium), left side #8d97a5 -> #54585f; bezel #030408.
- Side buttons: action + volume (left), power (right), visible only in the turn.
- Shadow on clouds: none visible in the reference (phone floats in front of the cloud band; no contact shadow).
- Screen: Telegram night #172838 (card #1a2c3c), profile #000000. Emissive, no visible glare.

## Screen content (screens/screen.html, baked to PNG)
- Post (Telegram channel): status 11:35 / 84 %, island, back + avatar + «сенің_ник», «28,7 мың жазылушы», pinned bar,
  date pill «26 қазан», post: thumbnail (card.jpg + red condensed «4 ФОРМАТ», white «Рилс үшін 2026»), bold title,
  text, «Көру», reaction chips (🔥 92 active blue #3d8af5), views/time, «5 пікір», bottom «Дыбысты қосу».
- Profile (Instagram dark): «сенің_ник», gradient-ring avatar (card.jpg), stats 1 172 / 478 мың / 767, bio, link
  (outlined state #3f7df2 + glow after 72.1), buttons, highlight «Продюсер», 3-column grid with «Басты себеп», «одан да көп», «сезім тудыру».
- UI scale: 3.15 px per pt (374 pt wide) so text sizes match the reference.

## Sky (placeholder; block C owns the clouds)
Sky stops: y100 #3e6ed3, y300 #4a77da, y600 #5988e2, y900 #6593ed, y1100 #70a0f8; cloud band y1150-1350 #dde8f5,
under-shade y1450 #b1bacf, y1600 #a8c2f2, second cloud layer y1800 #e7f0fb. Clouds roll right -> left.

## Glass pills
- Fill: frosted light grey, translucent (#797b80 over the dark screen, light over sky), 2 px white 55 % border,
  shadow 0 14 40 rgba(20,30,60,.22), backdrop blur 16 px. Text white 600 ~50 px, soft shadow. Height 104-135 px, full radius.
- Positions at 70.8: fire x 50-320 y 1390-1510 (defocused ~6 px), heart x 815-1080 y 1075-1210 (defocused),
  star x 790-1045 y 1560-1660, days x 405-970 y 920-1055 (-3.2 deg); lock (72.5) x 435-1015 y 1085-1215 (-2.4 deg).
- In: blur 14 px -> 0, opacity 0 -> 1, 0.3-0.35 s power2.out. Out: 0.25 s with blur.
- Handle pill (global overlay): centre x 540, y 1590-1685, h 95, grey glass #c8ccd2-#83868a, 2 px white border,
  white 700 ~52 px text, IG glyph. Content «@сенің_ник».

## Build (as delivered)
- `blender/phone.py`: Blender 5.3 Eevee, 1080x1920 RGBA PNG, 24 samples, motion blur (shutter 0.5), camera DOF for
  the entrance (f-stop keyed from blur targets 44/40/30/20/11/6/2 px at t 0/0.1/0.4/0.6/0.8/1.0/1.2, sharp from 1.45).
  Body = rounded-rect prism 70.6x146.6x8.25 mm, corner 11.2 mm (v2, measured from the corner drop), 1.8 mm edge
  bevel, white-titanium metal (0.80,0.81,0.83, rough 0.2); black glass; emissive screen planes on BOTH faces
  (front = post, back = profile, so the flip is one rigid 180 deg spin); side buttons. World = sky gradient on +Y with
  a bright lobe to camera-right, so the right rim reads white and the left rim grey.
- Poses: fitted ones x1.03 distance (v2, the fit was 3 % large). Flip (v2/v3): ry -7.95 -> -187.07 (left edge
  recedes, as in the reference), centre held near x 470-550 and pushed back to z -9.8 cm while edge-on so the near
  edge does not sweep out of frame.
- Measured edge check (y=840 left/right px, ref vs ours): 67.1 252/844 vs 247/837; 69.5 248/916 vs 245/911;
  71.0 168/816 vs 165/811; 71.3 284/804 vs 319/825; 71.4 428/688 vs 417/741; 71.7 124/812 vs 107/828; 72.5 220/950 vs 216/949.
- Screens: `screens/screen.html` -> `screens/bake_screens.sh` -> scr_blank/post/profile/link.png (1179x2556).
- Phone video: `assets/phone.webm` (VP9 yuva420p, alpha_mode=1, 252 frames). PNG source: `blender/frames/`.
- Comp: `index.html` (8.4 s): placeholder sky/clouds, phone video (opacity in 0.06-0.42), cloud haze veil
  (0 -> 0.55 -> 0 over 0-0.65 s), white flash 0.8 -> 0 in 0.24 s expo.out, glass pills, handle pill.
