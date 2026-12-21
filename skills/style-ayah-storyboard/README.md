# Ayah Storyboard: measured anatomy and how to fill it

Reference: quran_simplified_ `Ddra0c-p4Aq` (Surat al-Qadr, 1080x1920, 24 fps). Same template in their `DePMKclp5ad`
and `DdtvLHWprGQ`. Clone job: `~/reels/studio/style-ayah-storyboard/` (spec.md = every measured number,
`clone/compare.jpg` = reference vs ours at 0.5 / 2.0 / 3.0 / 6.0 / 7.92 / 10.5 / 11.4 s, `clone/out.mp4`,
demo `demo/final.mp4`, `demo/sheet.jpg`).

## Anatomy (px at 1080x1920)
- **Header** 0-300, #141211. Surah name Amiri 700 59 px #F2EEE0 (ink y 90-188). Meta line Inter 500 22 px #89867E,
  "A · B" (ink y 229-250). Progress: N dashes 24x4 px, pitch 34, y 270, centred; lit #EBAE48, unlit #363430; switches
  instantly when the previous ayah has faded out.
- **Scene panel** 300-1390 (1080x1090), flat vector: line art #D3DBFF 2.5-3 px (slightly wobbly), skies flat navy
  #182045 / #222A51, stars = small "+" and dots, hatching on big shapes. Hand notes (Caveat 700) type on letter by
  letter (~45 chars/s for a top note, ~30 for a small label); first note line #FBE3A5, second line lavender #D2D8FA.
- **Panel edge** a wobbly light hand line at y 1389.
- **Ayah band** 1390-1920, #141211. Arabic Amiri 700 68 px #F2EEE1 (ink y 1448-1564), laid out in full, words appear
  one by one (0.27 s fade, no move). Translation Inter 500 34 px #E2DED3, max 900 px wide, 27 px under the Arabic;
  appears after the second Arabic word as a fast word stagger (0.08 s, 0.3 s fade). The whole ayah fades out in
  0.37 s (linear) before the next.
- **Scene change**: the next scene wipes in from the left, vertical sine edge (1.5 periods, ±20 px) with a thin dark
  shadow, 0.3 s linear; the old scene does not move. The next ayah's first word fades in on the wipe.
- No camera move, no shake, no blur. Sound in the ref: recitation only.

## Scene kit (`type`)
| type | what | main params |
|---|---|---|
| `mountain` | night sky, hatched mountain + ridge, cave; light beam reveals top->down (1.1 s power1.inOut), cave fills, halo blooms | `beam: {t, dur, caveT}`, `caveY`, `cx` |
| `lanterns` | string curve + N lanterns (numbered or labelled); string draws on, lanterns fade in 0.07 s apart; `lights` light chosen lanterns (0.35 s) then they breathe (0.85 s yoyo) | `count, scale, x0, x1, stringY, sag, hang, labels[], labelHi[], labelLit, labelSize, labelDy, lights:[{i,t}], in, moon` |
| `horizon` | sky gradient, sun with halo sinking to the sea, reflection stripes | `sunT, sunDur, sunFrom, sunTo, horizonY, skyStops` |
| `dots` | cream striped paper, dot grid fills row by row, optional drain (rows fade = time spent) | `cols, rows, gap, x, y, dot, fillT, fillDur, drainT, drainDur` |

All scene times are relative to the scene's `start`. Every scene (except the first) has `wipe` (absolute s).

## content.json
```json
{
 "duration": 19.5, "lang": "ru",
 "header": { "arabic": "سُورَةُ العَصۡرِ", "meta": ["Сура аль-‘Аср", "Предвечернее время"], "dashes": 4 },
 "dash0": 2,                          // dashes lit at t=0
 "arSize": 68, "arTop": 66, "trSize": 34, "trGap": 19,
 "scenes": [ { "type": "horizon", "start": 0, ...,
               "notes": [ { "text": ["line 1", "line 2"], "colors": ["#FBE3A5", "#D2D8FA"], "t": 0.15,
                            "x": 540, "y": 150, "size": 54, "cps": 32, "font": "sans"?, "out": 4.0? } ] },
             { "type": "dots", "start": 6.0, "wipe": 6.0, ... } ],
 "ayahs": [ { "words": [ {"ar": "إِنَّ", "t": 6.1}, ... ], "arSize": 62?,
              "tr": "Воистину, каждый человек в убытке,", "trT": 6.75, "trStagger": 0.08,
              "dash": 3, "dashT": 5.93, "out": 10.5 } ],
 "audio": [ { "id": "mix", "src": "sound/mix.wav", "t": 0, "dur": 19.5, "vol": 1 } ]
}
```
- `y` of a note = its baseline in panel coordinates (0 = top of the panel, 1090 = bottom).
- Word times: on the recitation's word onsets if there is a recitation; otherwise ~0.4-0.6 s per word.
- Long ayahs wrap to 2 Arabic lines; set `arSize` 60-62 for them. Keep the translation to 3-4 lines.
- Pace of the ref: ~5-7 s per ayah, ~0.4 s gap (fade-out, then wipe).

## Fonts and scripts
Local Google Fonts subsets in `template/assets/fonts` (inlined by fill.py, no network at render):
Amiri (arabic, latin), Inter 400/500/600 and Caveat 700 (latin, latin-ext, cyrillic, cyrillic-ext). Kazakh letters
ә ғ қ ң ө ұ ү һ і and Russian checked in Inter and Caveat with fontTools; Al-‘Asr / Al-Qadr Arabic checked in Amiri.
Swap: ref note font Caveat Brush (no Cyrillic) -> Caveat 700. Arabic: the ref looks like Amiri; same family used.

## Accounts
- @your_quran_account: any short surah, Russian meaning (Kuliev), source line in the last scene
  ("Сура …, x:y · пер. смыслов: Э. Кулиев · текст: Tanzil"). Demo = faceless_week1 Д1·R1 «Аят дня: сура аль-‘Аср».
- @your_vocab_account: same three bands for an Arabic word story with a Kazakh meaning line (Khalifa Altay).

## Not identical to the ref (honest list)
Hand font (Caveat vs Caveat Brush: slightly thinner, less brushy); lanterns and mountains are our own SVG (cleaner
line, less wobble/hatch than the ref's drawn art); the "?" is a plain glyph (ref's is tilted and brushy); stars are
seeded, not the ref's positions; wipe edge timing ±1 frame.
