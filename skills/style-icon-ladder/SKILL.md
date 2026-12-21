---
name: style-icon-ladder
description: Icon Ladder reel style (cloned 1:1 from a 412k/329k-view vocabulary reel). A flat dark plate with a column of flat icons on the left; every 1.5 s the next word slides out from behind a mask beside its icon while a voice says it; the last row is a big "?" that pops in elastically (the answer goes in the comments), then a 1 s hold so the ~9-11 s reel loops. Use when the user wants an "icon ladder", "icon list with a question mark at the end", "words beside pictures one by one", a «мүшелер / дене / заттар ағылшынша» list reel, comment-bait vocabulary reels for @your_vocab_account (English words with Kazakh glosses) or @your_quran_account (Arabic/Quran words with Russian glosses), or names the slug icon-ladder.
---

# style-icon-ladder

A new video = a copy of `template/` with a new `content.json` (+ SVG icons). No code changes.

## Make a reel
1. `cp -R ~/.claude/skills/style-icon-ladder/template ~/reels/<job>/` (any folder name).
2. Put one SVG per row in `icons/` (viewBox 0 0 200 190, flat illustration, centred; draw it, no AI, never the
   reference's artwork). Existing: brain heart lungs liver kidneys stomach intestine hair eye ear nose mouth tooth.
3. Edit `content.json` -> `rows`: `{icon, word, gloss?, say?, size?}`; the LAST row is
   `{icon, question:true, answer, gloss?}` (the "?" row; its gloss sits to the right of the "?").
   5-7 rows fit the measured 200 px pitch (keep the last row centre <= 1400 if text must stay out of the bottom 25 %).
4. `bash render.sh ~/reels/<job>` (add `--quality draft` while iterating) -> `build/final.mp4`
   (HyperFrames video + macOS `say` voice per word + tick at start + pop on "?", mixed to -14 LUFS).
5. Make a 1 fps sheet and LOOK at it: `ffmpeg -i build/final.mp4 -vf "fps=1,scale=360:-1,tile=5x2" -frames:v 1 sheet.jpg`.

Details, measured anatomy, every content.json key and font notes: `README.md`. 1:1 proof: `compare.jpg`.
