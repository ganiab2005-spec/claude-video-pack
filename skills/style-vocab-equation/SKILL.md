---
name: style-vocab-equation
description: Vocab Equation reel style (cloned 1:1 from a 316k-view vocabulary reel, DcPk6-XOLLi). A square picture card above a white extra-bold outlined line "simple phrase =", the last word underlined; ~1.6 s later a mint-green pill with the fancy/target word cuts in exactly as the voice says it; every ~2.4 s the next item hard-cuts in. No animation, only cuts. Use when the user wants a "phrase = Word" list reel, "simple words = smart word", "қазақша сөз = English word" with a picture, «жеуге болады = Edible», a word list with a green answer pill, fast vocabulary lists for @your_vocab_account (Kazakh phrase = English word) or @your_quran_account (Russian meaning = Arabic/Quran word), on a faceless plate or over a talking head, or names the slug vocab-equation.
---

# style-vocab-equation

A new video = a copy of `template/` with a new `content.json` (+ one picture per item). No code changes.

```bash
cp -r ~/.claude/skills/style-vocab-equation/template ~/reels/<job>/ve && cd ~/reels/<job>/ve
# edit content.json, put pictures (svg/png/jpg) in icons/
bash render.sh final.mp4            # sets data-duration, renders (HyperFrames), adds TTS + pop + bed, -14 LUFS
```

- `content.json` fields, layout presets, timing rules, fonts and the measured anatomy: `README.md`.
- Reference-exact geometry: `"layout": {"scale": 1, "align": "left"}` (card 336 px at y 440, text 52 px, baseline 691,
  line starts at x 219). Faceless preset (demo): `{"scale": 1.6, "originY": 573, "shiftY": 291, "align": "center"}`.
- Over the user's talking head: set `"video": "talk.mp4"` (copy, own file) and the reference layout.
- Keep each line short: at scale 1.6 the whole "phrase = Word" must stay under ~560 px of 52 px Montserrat
  (about 22 characters incl. the pill word); use `\n` in `phrase` for a second line (it grows downward, like the ref).
- Proof of the 1:1 clone: `~/reels/studio/style-vocab-equation/clone/compare.jpg`; demo:
  `~/reels/studio/style-vocab-equation/demo/final.mp4`.
