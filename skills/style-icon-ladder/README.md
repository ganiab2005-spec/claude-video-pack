# Icon Ladder (style-icon-ladder)

Cloned 1:1 from DB_a07osvIX (main, faceless, 10.5 s, 329k views); same format as DSa4ArWCVqH (talking head with a
yellow symbol bar, 412k). Work folder with spec, clone, compares and demo: `~/reels/studio/style-icon-ladder/`
(`spec.md` = every measurement; `clone/compare.jpg` = ref vs ours at 6 moments, copied here as `compare.jpg`).

## Measured anatomy (1080x1920, 30 fps)
| element | value |
|---|---|
| plate | flat #181A1E, no gradient/grain; nothing moves except labels |
| icons | flat vector, all visible from frame 0, centre x 218, rows y 360 + 200·i, box ≈200x185 |
| labels | white #FBFDFF, geometric sans bold, cap height 54 px, glyph left edge x 424, baseline = row centre + 20 |
| font | Montserrat 700 77 px + `scaleX(.925)` (original is a narrower Gilroy-class face; widths now within ±3 px, Lungs +9) |
| "?" | Montserrat 700 140 px, scaleX(.85), ink 63x100 px, centred (451.5, row centre + 3.5) |
| logo | top-right mark, bbox x 875-1034, y 51-197 (here: account wordmark "5000 сөз" in Pangolin, rotated -12°) |
| label entrance | at 1.5·i s: slides x -93 % (= its visible width) -> 0 inside a mask at its own left edge (end of the word shows first), **expo.out 0.5 s**, no blur/fade |
| "?" entrance | at 1.5·(n-1) s: scale 0 -> 1 from centre, **elastic.out(1, 0.4) 0.5 s** (peaks 1.25, dips 0.93) |
| end | hold 1.0 s after the "?" settles, then the reel loops |
| sound | voice says each word on its reveal, no music, short tick at 0, pop on the "?"; ref -14.7 LUFS |

Verified: per-frame label right edges vs the reference over all 315 frames: mean error 3.5 px, no frame where a
label is visible in one and not the other; "?" scale curve within ±3 px of height per frame.

## content.json
- `rows[]`: `icon` (path to SVG), `word`, optional `gloss` (small grey line under the word, e.g. Kazakh meaning),
  `say` (TTS text if different from word), `size` (px override, e.g. 96 for an Arabic word). Last row:
  `question:true`, `answer` (spoken only if `audio.sayQuestion`), `gloss` (shown right of the "?", e.g. «Комментке жаз»;
  `<br>` allowed).
- `logo`: `text` (`\n` = new line), `font`, `size`, `lineHeight`, `color`, `rotate`; `text:""` hides it.
- `style`: `bg`, `font`, `weight`, `size`, `scaleX`, `color`, `qSize`, `qScaleX`, `glossFont/Weight/Size/Color/Gap`,
  `qGlossSize`, `qGlossColor`. Phone-readable defaults (coordinator review): gloss 42 px #A9AFB8 weight 600, gap 6;
  "?" prompt 44 px white. Keep both >= 40 px; at 42 px the gloss ends ~15 px above the next icon, so the 200 px pitch stays.
- `layout`: `top` (first row centre), `pitch`, `iconCx/W/H`, `labelX` (mask edge), `qCx`, `qGlossDx`, `rightMargin`
  (long words shrink to fit, never wrap), `logo{x,y,w,h}`.
- `timing`: `first`, `step` (1.5), `revealDur`, `revealEase`, `fromXPercent` (-93 pairs with scaleX .925),
  `qDur`, `qEase`, `hold`. Duration = first + step·(rows-1) + qDur + hold (set automatically).
- `audio`: `voice` (macOS `say`, default Daniel en_GB; Kazakh/Russian need another TTS), `voiceRate`, `voiceOffset`,
  `voiceGainDb`, `sayQuestion`, `sfx[]` (`file`, `at`: "start" | "question" | seconds, `gainDb`), `lufs` (-14).

## Render
`bash render.sh <folder> [--quality draft]` -> `<folder>/build/video.mp4` (HyperFrames, via
`~/.claude/skills/ghost-editor/scripts/hf.sh`), `build/mix.wav` (`audio.py`: say + SFX, 4-pass gain to -14 LUFS with a
true-peak limiter), `build/final.mp4`. ~25 s per render.

## Fonts (Kazakh / Russian / Arabic)
- Fonts come from Google Fonts at render time. Once a render came out in Arial + a serif (network flake): always look
  at the sheet; if the labels look like Arial or the logo like Times, just render again.
- Montserrat 600/700 from Google Fonts with `cyrillic,cyrillic-ext`: render-checked Ә Ғ Қ Ң Ө Ұ Ү Һ І and lowercase,
  all drawn by Montserrat (no fallback). Russian fine.
- Arabic falls through to Amiri 700 (loaded in the same link); render-checked قَلْبٌ / الْقَلْبُ with harakat intact; set
  `size` ≈ 96-110 on Arabic rows because Amiri looks small at 77 px. Keep Quran words exactly as in the source (Tanzil).
- The original label face is not on Google Fonts (Gilroy class); Montserrat + scaleX(.925) is the stand-in.

## Which account
- @your_vocab_account (default): English word + Kazakh gloss, last row = "?" + «... ағылшынша қалай? Комментке жаз».
  Demo: `~/reels/studio/style-icon-ladder/demo/final.mp4` (Д3·R3 «10 сөз, 10 секунд» body words: Hair, Eye, Ear,
  Nose, Mouth, ? = tooth).
- @your_quran_account: Arabic Quran word (Amiri, size ~100) + Russian gloss; no music (none in this style anyway).

## Account rules to remember
Top ~15 % / bottom ~25 % should stay free of content text: 5-6 rows at the ref pitch keep the last row centre at
1360 (6 rows). The logo slot (top right) sits in the top 15 % like in the reference; set `logo.text` to "" if it
must go.
