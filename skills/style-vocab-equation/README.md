# Vocab Equation (vocab-equation)

Source: fluentlytips reel DcPk6-XOLLi (316k views, 15 items in 42.5 s, talking head). Cloned segment 0-9.933 s
(safe to eat = Edible / safe to drink = Potable / easy to see = Visible / easy to hear = Audible).
Job folder: `~/reels/studio/style-vocab-equation/` (spec.md, ref/, clone/, template/, demo/).
Compare (ref left, ours right + zoom): `~/reels/studio/style-vocab-equation/clone/compare.jpg`.

## Measured anatomy (1080x1920, from full-res stills and 30 fps frames)
| element | measurement |
|---|---|
| picture card | square photo, no border/radius/shadow; centred x 540, centre y ~440; 300-340 px (default 336), bottom ~608 |
| phrase line | Montserrat ExtraBold 800 class, 52 px, lowercase, white #fff, tracking 0; white glyphs start x 219, baseline y 691 |
| outline | black ~3.8 px ring (24 text-shadows) + soft dark halo 14 px rgba(0,0,0,.55) |
| underline | under the LAST word of the phrase: white 4 px bar at y 705-709 (14 px under baseline), same black outline |
| "=" | after the phrase, same style |
| pill | starts 26 px after "=" (21 px margin), 92 px tall, radius 46, flat #79cb8e, no border/shadow; text 41 px 800 white, tracking .04em, black 3.2 px outline, padding ~21 px each side of the glyphs |
| long phrase | 2 lines left-aligned, growing downward; pill sits on the last line |
| timing | item ~2.4-2.63 s (mean 2.48); pill cuts in ~0.8 s before the item ends (1.53-1.87 s after the item cut), exactly on the spoken word; card + phrase + pill all HARD CUTS (no scale pop, no fade) |
| sound | ref: speaker only, no music, no SFX, -14.5 LUFS. Template: TTS (macOS `say`, en_GB Daniel) of the pill word on the pill cut, optional soft pop (-12 dB), optional soft pad bed, mastered to -14 LUFS |

Template pixel check (layout scale 1): phrase, pill and card land on the same pixels as the clone/ref
(eat item: white 219-736, pill 576-757 x 628-719; hear item: pill 618-833).

## content.json
```jsonc
{
  "background": "CSS background (colour / gradient)",          // or "video": "plate.mp4" (talking head)
  "layout": {"scale": 1.6, "originY": 573, "shiftY": 291, "align": "center"},   // scale 1 + "left" = ref geometry
  "colors": {"text": "#ffffff", "outline": "#000000", "pill": "#79cb8e", "pillText": "#ffffff"},
  "font": {"family": "Montserrat", "weight": 800, "size": 52, "pillSize": 41, "noteSize": 34},   // optional
  "item": {"len": 2.4, "pillAt": 1.6},                        // defaults per item (seconds)
  "audio": {"voice": "Daniel", "bed": true, "pop": true},
  "items": [
    {"pic": "icons/head.svg", "phrase": "бас", "word": "head"},
    {"pic": "icons/teeth.svg", "phrase": "Бонус: тістер", "key": "тістер", "word": "teeth", "len": 3.0,
     "note": "tooth → teeth (көпше: тістер)"},
    {"pic": "icons/comment.svg", "phrase": "Нешеуін таптың?\nКомментке жаз", "eq": false, "key": "", "note": "..."}
  ]
}
```
Item keys: `pic` (image path, shown cover-fit in the square card; `cardBg` sets the card colour), `phrase` (`\n` =
2nd line), `key` (word to underline, default = last word; `""` = none), `word` (pill; omit = no pill), `eq`
(false = no "="), `note` (small centred line under the row), `len`, `pillAt`, `say` (TTS text; `""` = silent),
`size` / `cardY` / `gap` (pixel nudges used for the 1:1 clone). Items play back to back; the reel length is the
sum of `len` (render.sh writes it into `data-duration`, HyperFrames reads only the static attribute).

## Fonts
- Montserrat 800 (Google Fonts) is the measured match (width/x-height ratio 11.82 ref vs 11.65 Montserrat; per-word
  widths within 1-3 px). It covers Kazakh (ә ғ қ ң ө ұ ү һ і) and Russian; checked in the demo render.
- Arabic/Quran in a pill or phrase: add Amiri or Noto Naskh Arabic to the font link and set `font.family` to
  `"Montserrat, 'Noto Naskh Arabic'"`; keep the Tanzil text exactly as given and check harakat in a still.

## Which account
- @your_vocab_account: «қазақша сөз = English word» (demo: Д3 R3 «10 сөз, 10 секунд», body parts), dark green #10240f plate.
- @your_quran_account: «Russian meaning = Arabic word» (e.g. «тот, кто много прощает = الغفور»), its own palette.
- Over the owner's talking head (@your_ai_account): `video` + reference layout (scale 1, left).

## Files
`template/index.html` (composition, reads content.json synchronously), `template/content.json` (demo content),
`template/icons/*.svg` (flat code-drawn icons: head, hand, eye, face, heart, hair, ear, nose, mouth, tooth, teeth,
timer, comment), `template/mix.py` (sound), `template/render.sh` (one command).
