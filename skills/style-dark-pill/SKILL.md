---
name: style-dark-pill
description: Dark Pill reel style (cloned 1:1 from Mikhail Timochko's «95 000 рилс» data video). Dark smoky misty background with slow orange dust, acid-yellow pills with black condensed caps, white condensed caps headings, red strike-through myths (tilted bar draws left to right), pop-in numbers, split comparison bar (yellow vs white with counting percentages), numbered/ranked list revealed item by item with a yellow (or red "worst") outline, 3-4 step tab progress bar with the active tab popping yellow, and a bar chart that grows bar by bar; hard cuts between cards, music bed plus whooshes/pops/clicks on every event, -14 LUFS. Optional talking-head video slot with the same lower thirds. Use when the user wants a "data doc", "research/statistics reel", "myth vs fact", "what works / what doesn't", ranking, comparison or chart reel, «дерек», «зерттеу», «миф», «рейтинг», «салыстыру» reels, names the slug dark-pill, or wants the look of the Timochko 95k-Reels video. Fits @your_ai_account (AI tools, research, numbers); works in Kazakh and Russian.
---

# style-dark-pill

Anatomy, every measured number and the font notes: `README.md` (same folder). Full measured spec of the reference:
`~/reels/studio/style-dark-pill/spec.md`. 1:1 clone + compare: `~/reels/studio/style-dark-pill/clone/`.

## Make a reel
1. Copy `template/content.json` (or `~/reels/studio/style-dark-pill/demo/content.json`) to a new folder and edit it
   (format in README): `scenes[]` of type `myth`, `stack`, `split`, `chart`, `tabs`, `list`, each with a start `t`.
   - Something must change every 1-2 s inside a card and the card must change every 3-6 s.
   - Hook = a number (`myth` with `big: "95 000"`), first line 10-14 words in first person (`sub`).
   - Myths: `myth` + `strike` + pill «МИФ», or `stack` lines with `strike: true`.
   - End on recognition («досыңа жібер», «бұл мен ғой») or a takeaway.
2. Render: `~/.local/ghost-mamba/envs/ghost/bin/python -I ~/.claude/skills/style-dark-pill/template/make.py content.json OUT_DIR`
   (`--draft` while iterating). It writes `OUT_DIR/index.html`, copies `assets/`, renders with HyperFrames, mixes the
   music bed (`music.file` from the ghost-editor library, default `cyberpunk-city.mp3`, Mixkit licence) and the SFX for
   every event, and writes `final.mp4` at -14 LUFS.
3. Check: `ffmpeg -i final.mp4 -vf "fps=1,scale=216:-1,tile=8x6" -frames:v 1 sheet.jpg`, look at it, and look at 2-3
   full-size frames (text fits, nothing cut, Kazakh letters right).

## Rules
- Fonts are vendored in `template/assets/fonts` as `DP Oswald` (600, squeezed `scaleX .86` to Bebas width) and
  `DP Inter` (Inter Tight 300/600/800), latin + cyrillic + cyrillic-ext: ә ғ қ ң ө ұ ү һ і checked in renders.
  Never swap in Bebas Neue / Anton (no Cyrillic-ext). Arabic is not part of this style.
- Talking head: put the file in `OUT_DIR/assets/` and set `"video": "assets/x.mp4"` (+ `"videoAudio": true` to keep
  its sound); scenes with `"over": true` become lower thirds over the face (mist hidden), the others stay mist cards.
- Never reuse the reference's footage, face or b-roll. Credit the data source on screen (`credit`).
- Do not publish anything without the user's go-ahead.
