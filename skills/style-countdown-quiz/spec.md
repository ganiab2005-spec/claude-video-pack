# countdown-quiz: measured spec (ref Ddte4Z8xGtz, @whatsitcalled.english)

Segment cloned: 5.80 → 12.80 s of the ref (`ref/seg.mp4`, 7.0 s): card 1 ("Mole") flies off, card 2 ("Freckles")
runs its whole loop, card 2 flies off. All px in 1080x1920, 30 fps. Measured from full-res stills
(`ref/s_*.png`, PIL 5x5 averages) and the 10 fps strip `ref/strip10.jpg`; cross-checked with the per-frame
analysis in `~/reels/insta/styles/analysis/batch2/quizcard/notes.md`.

## Layout
| element | px |
|---|---|
| bg | vertical gradient, no texture: y0 #bde4d7, y300 #c6e9db, y600 #ceebe0, y960 #d4efe6, y1300 #dff4eb, y1800 #e9f7f0, y1915 #ecf7f2 |
| flag | x 444–636, y 210–337 (192x128), radius 10, glossy; drop shadow under it (~0 10px 24px rgba(40,90,70,.28)) |
| card | x 74–1006 (w 932), y 432–1608 (h 1176), radius 50, fill #fafcfb, 1–2 px hairline #d0e6dd (left edge reads #d0e5de), shadow 0 12px 40px rgba(30,80,65,.10) |
| stack | two ghost cards under the card, bottoms at y 1628 and 1648 (x ≈100–980 and ≈120–960), fill ≈#dee8e5, bottom line #d2dfdd. Static |
| question | 1 line centred, ink y 566–612 (baseline 612), "What are these called?" ink x 191–886 (w 695) |
| picture | max 650x540, centre (540, 940), inside y 670–1210; soft feathered edge (photo cut-out with white halo) |
| ring | centre (540, 1423.5). Track annulus r 83–116 (#d9eee5). Arc: 10 px stroke at r 101–111 (#40a582), round caps. Inner disc r 83 #fdfdfd |
| digit | ink 519–560 x 1397–1455 (58 tall), #0f2925 |
| answer | same slot as the ring: ink y 1333–1388 (baseline 1388), "Freckles" x 384–695 (w 311) |
| sub (IPA) | ink y 1434–1473, "/ˈfrɛkəlz/" x 449–630, #81908b |
| handle | centred, ink x 308–772, y 1701–1739, #698178 |

## Type (one text serif, ref looks like Source Serif class)
| role | font | size | colour |
|---|---|---|---|
| question | Source Serif 4 700, sentence case, tracking 0 | 64 px | #0d2a26 |
| answer | Source Serif 4 700, Title case | 76 px | #0d2a26 |
| sub / IPA | Source Serif 4 400 | 44 px | #81908b |
| digit | Source Serif 4 700, lining | 82 px | #0f2925 |
| handle | Source Serif 4 700, lowercase | 44 px | #698178 |
| CTA (last card) | Source Serif 4 700, 2 lines, line-height 72 | 52 px | #0d2a26 |
Source Serif 4 has latin-ext + cyrillic + cyrillic-ext on Google Fonts (Kazakh ә ғ қ ң ө ұ ү һ і OK).

## Item loop (S = item start; period 6.35 s = 190.5 f)
| t from S | event | ease |
|---|---|---|
| +0.10 | picture: opacity 0→1 in 0.13 s; scale .85→1.01→1 and blur 10→0 px over 0.35 s | back.out(1.4) |
| +0.13 | question types on, 1 char per step, line stays centred while it grows, 0.40 s total (≈55 ch/s) | hard steps |
| +1.03 | ring (track, disc, arc, digit) fades in 0.07 s | linear |
| +1.10 / 2.10 / 3.10 | digit 3 / 2 / 1 hard swap; arc resets to 0 and sweeps 0→360° clockwise from 12 o'clock in 1.00 s | none (linear) |
| +4.03 | ring fades out 0.10 s | linear |
| +4.23 | answer types on, 0.30 s for the whole word, centred while growing | hard steps |
| +4.60 | sub (IPA) fades in 0.17 s | linear |
| +6.02 | card flies left: x 0→−1100, rotation 0→−5°, 0.33 s, around its centre; next card already under it at full size | power3.in |
Last card: ring as usual, then instead of the answer a 2-line CTA types on (≈0.6 s) and holds ≈2.9 s.

## Sound (ref)
No music; digital silence between events. Voice (TTS) reads the question at S+0.15 and says the answer at S+4.1.
Tick (~50 ms clock click, 2.1 + 3.4 kHz) at S+1.05, +2.05, +3.05. No whoosh on the swipe, no ding on reveal.

## Camera
None. bg, flag, handle, stack are pixel-still.
