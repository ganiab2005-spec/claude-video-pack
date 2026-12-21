# apple-kinetic: anatomy, content.json, notes

Reference: alhtipu DcMCNwjEScT (1080x1350, 12.4 s, AE text-reveal preset showcase). Full measured spec:
`~/reels/studio/style-apple-kinetic/spec.md`. The ref is 4:5; our 9:16 canvas puts its 1350 band at y 285..1635,
so every `baseline` in content.json is a band y (stage y = baseline + bandTop 285).

## Measured anatomy (ref numbers)
| block | look | motion |
|---|---|---|
| build (E1) | white #FFFFFF; 55 px Inter 500 (SF Pro Display Medium in ref), tracking -0.047 em, ink #08051A, lavender shadow 0 7 14 rgba(110,60,210,.16); centred, baseline 690 | a word every 0.133 s; each word flickers 4 random hues for 4 frames (first at 60 % + 2 px blur) then settles; the line zooms 3.3 -> 1 about the FIRST word's centre, power3.out 1.05 s; exit: slides left 114 px power2.in 0.45 s, blur 6 px, fades in the last 0.12 s |
| follow (E2, light) | 220 px, baseline 755; newest word #D9C8F0 -> #6626A4 (0.3 s) -> #1C003B; grey shadow 0 10 16 | a word every ~0.167 s: opacity 0->1, blur 14->0, rise 14 % of size; camera keeps the newest word in view (measured keys in content.ref.json; rule otherwise: newest word's left edge to leftX by the next word, last word's right edge to rightX); horizontal motion blur = camera speed / 220 px (max 28) via an SVG feGaussianBlur on the 1080 wrapper |
| glitch exit | 7 frames: #E81010, #EE00F8, white 25 % blur 4, white 12 % blur 6, cyan #8CFFF0 80 % scale .9, empty, empty | hard per-frame sets |
| small | 41-42 px black + accent #4E0096, x 48..610 in the ref; star: 4-point concave, #A07CDC, white 3 px rim, drop shadow | 4 flicker frames (pink, lilac, pink, faint) then settled; zoom 2.3 -> 1 about x~540, expo.out 1.3 s; star pops back.out(2.2) and wobbles +-14 deg |
| starwipe | star grows x1.105 per frame (8.5x in 0.77 s, exponential), +10 deg, blur 16 px in the last 3 frames | lilac #B08ADC flash frame, fades to the dark plate in 0.07 s |
| dark plate | vertical gradient #2A1745 / #251440 / #1F103B / #1A0B34 / #15092F / #0D0328 / #070021 / #04001E at band y 0..1350 | - |
| line (Need them?) | 77 px, gradient #7227C3 -> #B363E9 | words blur in (0.2 s, saturated -> normal), drift left 90 px power2.in, hard out |
| follow (dark CTA) | 190 px, gradient #8532CF -> #DA8BFA across the whole line | same camera + motion blur; newest word saturated-dark -> bright; exit drifts up 44 px then hard cut |
| ctasmall | 69 px gradient line, baseline 640; sub 28 px Inter 200 italic #DCD3EC -> #A693C0 | rises 68 px power3.out 0.5 s; sub words every 0.06 s (blur 6 -> 0); pink #F780FF band (260 px) sweeps the line in 0.65 s |

Sound (ref): music bed with a drop at the E2 start; no VO. Demo: `digital-clouds` -17 dB + tick per build word,
whoosh per follow, glitch hit, pop on the small line, riser + film-flash into the star flash, clicks, swoosh + ding on the CTA.

## content.json
Top level: `duration`, `bandTop` (285), `tracking` (-0.047), `light`, `dark.stops` [[band y, colour]...], `starFill`,
`fontLoads`, `scenes` (drawn in order, later scenes on top). `words` is a string (`*x*` = accent) or a list of
`{t, accent}`. Times are seconds on the reel.
- `build`: start, end, words, size, cx, baseline, color, shadow, interval, firstAt (0 = first word on frame 0),
  zoomFrom, zoomDur, flicker [[4 colours] per word], exit {at, dx, scale, blur, fade}.
- `follow`: start, end, words, times (or interval + firstDelay), size, baseline, startX, leftX, rightX, settleDur,
  camera [[t, wordIndex, screenX]] + cameraEnd [t, rightX] (optional measured keys), blurDiv, maxBlur;
  light: enterFrom, mid, settle, accentSettle, shadow, enterDur; dark: gradient [stops].
  exit {type: "glitch", at, frames[{c,o,b,s}]} or {type: "cut", at, dy}.
- `small`: start, end, words, size, cx (or left), baseline, maxWidth + lineHeight (wrap, centred), centerY (centre the
  sentence + sub block on that band y; each sub then needs `gap` = px from the previous baseline), color, accent, shadow, originX, zoomFrom, zoomDur,
  zoomEase, flicker, star {size, gap, dy}, wobbleUntil, sub (object or list) {words, size, baseline, start, step,
  weight, italic, tracking, gradient}, subCx, exit {at, dx, scale, blur, fade}.
- `starwipe`: start, flash, scaleTo, rotate, rotFrom, blur, flashColor, flashFade (needs a `small` with a star before it).
- `line`: start, end, words, times or interval, size, cx, baseline, gradient, drift {at, until, dx}.
- `ctasmall`: start, end, words, size, cx, baseline, rise, riseDur, gradient, sweep {at, dur, width, color}, sub.
`sfx.json` (for mix.py): {duration, music, events: [[sfx name in ghost-editor/library/sfx, time, gain dB]],
voice_name ("Daniel"), voice: [[text, time, gain dB]]}. Sub lines also take maxWidth (wrap).

## Fonts
SF Pro Display (ref) is not on Google Fonts; Inter (opsz 32 = Inter Display, Google Fonts, Latin + Cyrillic + Kazakh
cyrillic-ext) at -0.047 em tracking matches the ref's cap heights exactly and its widths within ~1-2 %. Thin italic
sub-line: Inter 200 italic (ref SF Ultralight Italic). Curly quotes get a 0.18 em left gap (SF sets them wide).
Arabic: not covered; add a separate Amiri / Noto Naskh line for Quran text.

## Fits
@your_vocab_account (English sentence word by word, phrasal verb in accent, Kazakh meaning + example under it) - demo:
`~/reels/studio/style-apple-kinetic/demo/final.mp4` (D7 R1 «LOOK + 4 тіркес», 27.0 s, readable small state 92/60/56 px,
Daniel TTS on each English sentence).
@your_quran_account: Russian meaning of an ayah word by word (follow), Arabic word as a separate Amiri line under the small line;
no music with recitation.

## What is not identical to the ref
- Typeface Inter vs SF Pro (letter shapes: SF's "a", "t", quotes); widths within ~2 %.
- Camera of the big lines follows measured keys in the clone, a rule in new reels (close, not frame-exact).
- Motion blur is a horizontal Gaussian (AE uses true motion blur with ghosting); the star's shape is a hand-built path.
- The ref's music is not reused.
