# Lyric/poem edit: reference breakdown

ref.mp4: 1440x1080, 24 fps, 523 f (21.79 s), frames 0-based. Blocks named by first word; pos = centre % (x,y) ±3%.

## 0. Audio grid
- Beat 0.63 s (95 BPM, 15.12 f), triplet 0.21 s (6/8), phase 0.15 s (3.6 f).
- Lines start at 0.0 / 2.28 / 4.32 / 6.40 / 10.14 / 12.64 / 14.60 / 16.46 s. Vocal rest 8.7–10.1 s.
- Picture changes are not beat-locked. Cover or cut frames sit −7…+8 f from the nearest beat, while every one falls 0–8 f after a line start. The line start predicts a change better than the beat does.

## 1. Shots
| shot | frames | dur s | picture | in by |
|---|---|---|---|---|
| A | 0–106 | 4.4 | sky collage. Layers over the kept sky: sun f6–16 from top-left, mountain f18–30 from bottom, character f54–63 from right, motion-blurred | — |
| B | 107–160 | 2.2 | orange canvas, teal + white figures | moon wipe |
| C | 162–239 | 3.2 | white, laundry line | cloth wipe |
| D | 240–308 | 2.8 | man on chair, foreground irises | from white |
| E | 309–343 | 1.4 | backlit figure, flare | light leak |
| F | 344–392 | 2.0 | couple, field, blurred tree in front | hard cut (the only one) |
| G | 393–462 | 2.9 | man on fence, golden field | leaf wipe |
| END | 462–522 | 2.5 | black + last line | fade under text |

## 2. Camera (px at 1440 w)
| shot | move | amount | ease (rms) | parallax |
|---|---|---|---|---|
| A | pull-out | character 2.2→1.0x (f64–102); mountain −42%; sun −48%, spins 0.9°/f | power3.out (.035) | character shrinks faster than background |
| B | pull-out + pan left | −22%, pan accelerates to ≈580 px/s | expo.out | — |
| C | pull-out | −47% (f170–236), −4.8° | power2.out | text behind laundry |
| D | push-in | 1.0→1.99x (f255–305), +106 px down | power2.inOut (.027) | flowers and front words 1.5–2x faster, exit at the bottom |
| E | push, then zoom-blur | +39%, +180 px/s, −4.4°; f336–343 accelerating zoom + blur | sine.out → power2.in | flare moves against the figure |
| F | push-in | 1.0→1.48x (f355–386); blurred and rotated in, sharp by f352 | sine.out (.032) | tree exits top-left |
| G | slow push | 1.39x by f419, ≈1.6x by f454 | power2.out (.034) | defocused grass |

No shake (residual 0.35–0.9 px = noise). No still plates.

## 3. Text
Fonts:
- **F1:** heavy geometric grotesque, lowercase, Bulgarian-style Cyrillic (т→m, д→g, и→u, п→n). Shadow ≈8 px down, 15 px blur, 40%.
- **F2:** F1 in caps.
- **F3:** italic brush-pen script with a swash capital.
- **F4:** F1 with an orange gradient and bevel.
- Kazakh letters on screen: ә і ң ғ ү ұ қ ө.

| id | first word | font/colour | w% | pos | vis→settle→exit f | entrance | depth / exit | lag f |
|---|---|---|---|---|---|---|---|---|
| T1–4 | күнмен… | F1 white | 40 (line 63) | 58,44 / 58,56 | 1→7→33 … 25→31→33 | gather-rise | letter dissolve f33–41 | −9…+1 |
| T5 | теңдесе | F1 white | 65 | 59,49 | 42→50→103 | random fade | behind character | 0 |
| T6 | талап | F1 cyan, glow 25 | 54 | 37,57 | 62→75→104 | 2x fly-in, shrink | in front of character | 7 |
| T9 | 51 | F3 yellow | 54 | 27,26 | 115→121→157 | spaced gather | pans with plate | 11 |
| T10 | ғашық | F1 yellow | 30 | 16,39 | 127→138→157 | typing | — | 2 |
| T11 | Қорланға | F3 yellow | 76 | 48,64 | 146→152→157 | spaced gather | pale cyan over dark figure, behind white figure | 4 |
| T12 | 51 | F2 white | 88→48 | 50,47 | 165→169→224 | slide + blur | behind laundry | 11 |
| T13/14 | өмір / ендеше | F1 yellow, defocused | 95 / 88 | 51,22 / 50,75 | 186→198→224, 208→216→224 | rise | dip to white | 16 / 9 |
| T15 | Қорланды | F3 magenta neon | 56→92 | 47,67 | 250→257→272 | script write | fly-out f272–300 | 7 |
| T16 | ойлап | F1 white | 29 | 70,56 | 258→265→275 | random fade | fly-out | 4 |
| T17 | шықтым | F1 yellow, dark halo | 35 | 57,33 | 267→282→306 | typing | rides plate | 3 |
| T18 | Қорланды | F3 yellow, glow 30 | 66 | 33,61 | 311→321→336 | script write | zoom-blur | 8 |
| T21/22 | сірә / мендей | F4 orange | 31 | 18,61 / 20,76 | 349→356→356 | spaced gather | fly-out f356–375 | −1 |
| T23 | махаббаттан | F1 white | 52 | 61,41 | 363→372→387 | random fade | leaf wipe | 0 |
| T24 | Сірә, | F3 yellow | 50 | 51,46 | 395→415→491 | handwrite, 2 f/letter | in front of subject | 0 |
| T25 | мұңға | F1 white | 69 | 50,54 | 413→430→491 | typing | holds on black, fade f491–521 | 6 |

- Random fade starts at 12 px blur; spaced gather at +1.2 em, 6 f.
- Held text moves only with its layer.

## 4. Transitions
| frames | type | f | cover/cut vs beat |
|---|---|---|---|
| 103–114 | moon wipe: rises from bottom-centre and grows, cover f106–108, swap f107 | 12 | −2 |
| 157–165 | cloth wipe, top-right to bottom-left, cover f162 | 9 | +7 |
| 224–248 | dip to white in the vocal rest | 16 + 9 | −7 |
| 306–309 | light-leak crossfade | 4 | +1 |
| 336–352 | zoom-blur, cut at f344, deblur | 8 + 8 | mid-beat |
| 387–393 | maple-leaf wipe, cover f389–391 | 7 | −7 |
| 455–462 | fade to black under text (plate luma 110→16) | 8 | −2 |

## 5. Finishing
- No grain (high-pass std ≤0.32). No chromatic aberration (R–B < 0.05 px).
- Border sharpness 0.2–0.4x the centre. Foreground heavily defocused.
- Glow in the word's own hue. End card: 65→8 luma over 84 px.
- Grade L*/b*: A 86/+1 cyan pastel, B 66/+44 orange-teal (sat 192), C 96 white, D 67/−3 cyan-lilac, E 65/+18, F 70/+21, G 66/+28 golden.

## 6. Rhythm
- ≈39 words in 25 blocks over 18.3 s: 2.1 words/s.
- Picture changes 0.46/s.
- Intense 0–4.3, 10.4–14.7 s; calm 8.7–10.1, 16.4–21.8 s.
- Hero words: «51» caps 88% (f168), yellow 95% (f216), magenta 92%+ (f272).

## 10 rules of this style
1. One illustrated plate per lyric line, 1.4–4.4 s (2.2 s typical). Change 0–8 f after the line's first syllable. Do not lock changes to beats.
2. Build 2.5D layers: sky, subject, then 1–2 blurred foreground objects. Words go between the layers, at least once behind the subject.
3. Never lock the camera, never shake. Push-in up to 2x (power2.inOut or sine.out) or pull-out −20…−55% (power3.out). Foreground layers and front words move 1.5–2x faster.
4. Change plates with a themed foreground object (moon, cloth, leaf): blurred, growing across the frame in 7–12 f, swap at full cover. At most one zoom-blur cut, one light leak and one dip to white per piece.
5. Body text in a heavy grotesque with Bulgarian Cyrillic forms (`lang="bg"`, `locl` BGR, covers ә і ң ғ ү ұ қ ө). One key word per line in an italic brush script.
6. Gather-rise entrance: 540 px low, +0.6 em tracking, ±30 px jitter, vertical blur, settle in 7–9 f with power3.out. Rotate with random letter fade (8 f), typing behind dot leaders (1 letter/f) and script writing (2 f/letter).
7. One hero word per plate at 55–95% of the width. Secondary lines 30–50%. Small asides ≈35%, attached to the subject.
8. Colour from the plate (cyan on sky, yellow on orange or white, magenta on lilac), with a same-hue glow of 20–30 px and a soft 8 px shadow.
9. Inside a shot, text lands near its syllable (median ≈+2 f, range −9…+16; whisper ±3 f). After a wipe it lands 7–11 f late. Hold 15–55 f. Exit by riding the camera off frame, by random dissolve (8 f) or under the wipe.
10. Finish clean: no grain, no chromatic aberration, edge blur, defocused foreground. Outro: the plate fades to black in 8 f, the last line stays with a 60 px glow, holds 1.2 s, then fades linearly over 30 f.
