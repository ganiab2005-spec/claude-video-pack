# F showcase — measured spec (source.mp4, 1080x1920, 30 fps)

Measured on full-res stills of source.mp4 at t = 0, 0.5, 1, 3, 10, 30, 60 s (work/ref_*.png), PIL samples.
The whole frame is STATIC for the full 73.9 s (mean abs diff of background / dock / labels between t=10 and t=60
is 1.3-2.9 = codec noise). Only the two window contents play. Only motion of the frame itself: the QuickTime HUD
in the After window, visible 0-0.60 s, fades to 0 by 0.73 s (frames 18-22 at 30 fps, linear).

## Layer order (back to front)
background → «Before» label → Before window → After window (covers the right part of Before) → «After» label → dock.

## Background
Anime-style night street, painterly, NOT strongly blurred (edges ~2 px soft). Vanishing point ~ (700, 1400).
- Sky (y 0-560): deep blue gradient #0a2f5c (top) → #10447c (y 300) → #135089 (y 450) → #1a5a95 (y 560); tiny stars.
- Utility pole left: x 130-185, y 0-1500, dark navy #10274b, lit edge #1d4e7f; cross-arm near y 260.
- Wires: thin dark lines from top-left / pole across to the top-right corner.
- Street lamp head at (230, 600), cyan-white glow #1fabea → white core.
- Trees left x 0-120, y 540-900 (dark teal-navy silhouettes); stone wall left x 0-200, y 1300-1920 (#18354f).
- Right: buildings / fence x 1030-1080 y 900-1550 near black #07101d; sidewalk lines.
- Road y 1450-1920: #0d2a45-#132a3d with light-blue painted markings #6c9bd0-#a9c4e0 in perspective
  (stripes at y 1560, big blocks y 1760-1920).

## After window (front)
- Box: x 371-1025 (w 654), y 194-1358 (h 1164). Corner radius 78 (squircle-ish, all four).
- Rim: 1 px light, rgb(209,209,211) left / (233,244,255) bottom → `inset 0 0 0 1px rgba(255,255,255,.55)`.
- Title bar: y 194-239 (h 45). Bands: 1 px rim, y 196-201 #2e2f2f (dark top strip 6 px), y 202-239 #585858.
- Traffic lights: d 23, centres y 220, x 423 / 462 / 501 (spacing 39). Red #FC4A46, yellow #FDD649, green #00AE33.
- Doc icon x 545-567, y 208-230 (grey #b3b3b3 page with a folded corner, a dark tab across its lower half).
- Title «Your best video ever.mp4»: x 580-811, cap height 14 px (y 213-226) → SF Pro Semibold ~19.5 px,
  colour #B3B3B3 (179). Closest: Inter 600 19.5 px, tracking -0.1 px.
- Content: y 240-1358 (654 x 1118, aspect 0.585) — the edit, object-fit cover.
- Shadow: soft dark, ~20 px falloff onto the Before window and background (Before goes 72→93 over 18 px under the
  bottom edge) → `0 14px 40px rgba(0,0,0,.55)`.

## Before window (behind, left)
- Box: x 62-520 (w 458), y 676-1491 (h 815). Radius 55 (scale 0.70 of After).
- Rim: 1 px rgb(137,143,145) → `inset 0 0 0 1px rgba(255,255,255,.45)`.
- Title bar: y 676-708 (h 32), #373737 (55), no dark strip.
- Traffic lights: d 16, centres y 693, x 98 / 125 / 153 (spacing 27).
- Doc icon x 184-197; title text from x 208, cap 9 px (689-697) → ~13 px semibold #B3B3B3, cut by the After window.
- Content: y 708-1491 (458 x 783) raw clip, object-fit cover.

## Labels (glossy 3D)
Bold grotesk (SF Pro Display Bold class) → Inter 700, tracking ~ -0.02 em. Filled with a peach/copper metallic
texture: vertical light streaks, no stroke, faint darker bottom edge, soft drop shadow.
- «Before»: x 108-292 (w 184), cap y 624-669 (cap 46 px) → ~63 px. Fill: left letters light peach #EACDAE
  (B, e), "fore" saturated copper #C4713D → #E08B4A with lighter streaks #E4A472; rows: top #DAA170, mid band
  #DA8D54, bottom lighter #E4B48C.
- «After»: x 544-751 (w 207), cap y 1374-1439 (cap 65 px) → ~90 px. Fill: peach #E0BA9C average; streaks
  #F4D3BD (x 585, 735), darker #D0987A (x 675-690); top rows lighter #EED5BB, bottom #DAA98A.

## Dock (glass pill)
- Pill: x 221-857 (w 636), y 1587-1721 (h 134), radius 67.
- Fill centre #29404D (41,60,73); inner glow rim: left/right edge #5D7A96 fading in over ~20 px, top rim #4A5F6F
  over ~12 px, bottom rim bright #6081A7 fading in over ~22 px. Outer dark shadow under it.
- Icons: 85 x 85, radius ~20, top y 1611. x: Ae 285, Pr 389, Instagram 510, YouTube 610, TikTok 711.
  - Ae / Pr: bg #000062, letters #9999FF (sampled #9495F7), bold ~44 px.
  - Instagram: gradient purple #6B46BA (top-left) → magenta #B23D9A → orange #FB763C → yellow #FDCB6B (bottom),
    white glyph (rounded square outline, ring, dot).
  - YouTube: white bg, red #FF0000 rounded rect ~62 x 44 r 12, white play triangle.
  - TikTok: black bg, white note glyph.
- Divider: x 488-491 (3 px), y 1606-1705, #A8B6C2.
- Running dots: d 7, centre y 1709, #C4D1E2, under Ae 327, Pr 431, IG 552, YT 653, TT 754.

## QuickTime HUD (After window, 0-0.73 s)
- Box x 453-947 (w 494), y 1107-1230 (h 123), radius 14, dark translucent (rgba(28,28,30,.55) + backdrop blur).
- Row 1 centre y 1146: speaker icon x 485-510, volume line 515-578 with knob d 14 at 578; rewind 615-652;
  pause (two bars 10 x 36) 686-713; fast-forward 748-785; PiP 836-862; share 872-893; » 905-927. All white,
  right group grey #c8c8c8.
- Row 2 y 1190-1197: white dot d 14 at x 543; soft blurred white scrubber glow x 590-830.
- Motion: opacity 1 until 0.60 s, linear to 0 at 0.73 s.

## Build values (index.html, after 3 iterations)
- Fonts: Inter (bundled + Google Fonts Cyrillic). Labels Inter 700: «Before» 60.5 px / -1.4 px tracking at (108, 617.5);
  «After» 92 px / -2.2 px at (539, 1361). Window titles Inter 700: 18.6 px (After), 12.6 px (Before).
- Measured on our render vs ref: «Before» bbox ours 108-295 x 622-669 (v1) → resized; «After» 546-747 x 1374-1439 (v1) → resized.
- Ae/Pr letters Inter 800 55 px / -2 px (ref letter block 68 x 38 px). TikTok glyph 57 x 68 px (viewBox stretched).
- Paint order: bg 0, «Before» 1, Before window 2, After window 3, «After» 4, dock 5.
- Background = inline SVG (sky gradient, seeded stars, pole + cross-arm + transformer, 9 wires, tilted lamp with
  radial cyan glow, leaf-cluster trees and bush from a seeded LCG, stone wall, fence, perspective road + markings with
  speckles), Gaussian blur 1.6 px, vignette 22 %.
- HUD: opacity 1 → 0, linear, 0.60-0.73 s (GSAP `ease: none`).
