---
name: style-chalkboard
description: Chalkboard Annotator reel style (cloned 1:1 from @arabic_101_official DXzsl6yumSq, 74k likes; same family as DWzd0a_Dq4j and DYXLu_juNEv). A static dark chalkboard; a white rounded card with Arabic (ayah or words) blur-fades in, grows 1.23x, gets a yellow highlighter band swept right-to-left over a line and a blue band over a phrase; translations wipe in under it (Montserrat, yellow regular + blue bold); yellow chalk-marker handwriting writes on letter by letter with a down arrow and an underline, then un-writes; cards change with a blur-to-white pulse. Use when the user wants a "chalkboard", «тақта», «доска», a teacher-marking-up-the-ayah look, highlighter sweeps on Arabic, a handwritten word explainer, an Arabic word/root reel for @your_vocab_account (Kazakh notes) or a Quran word/ayah explainer for @your_quran_account (Russian notes), or names the slug chalkboard.
---

# style-chalkboard

A new video = a folder with a new `content.json`; `make.py` copies the template, renders and mixes. No code changes.

## Make a reel
1. `mkdir ~/reels/<job> && cp ~/.claude/skills/style-chalkboard/template/content.json ~/reels/<job>/` and edit it
   (fields below; a full 8-scene example is `examples/demo_content.json`).
2. `~/.local/ghost-mamba/envs/ghost/bin/python ~/.claude/skills/style-chalkboard/template/make.py ~/reels/<job> [--draft]`
   -> `out.mp4` (silent render), `sfx.wav` (-14 LUFS), `final.mp4`, `sheet.jpg` (1 fps). LOOK at sheet.jpg:
   Arabic marks inside the card, nothing cut, Kazakh letters right.
3. Arabic/Quran text: copy it exactly from the source file (Tanzil); never type or "fix" it. Ask islamic-scholar if unsure.

## content.json
- `duration` (s), `logo` {top, main, hide}, `colors` / `timing` overrides (defaults = measured, see README), `sfx`: "auto"
  (marker scribble on writes/sweeps, soft whoosh on card changes) or a list `[{file, at, dur, vol}]`.
- `scenes[]`, each `{start, end, enter: "pulse"?, exit: "pulse"|"fade"?, cardAt?, textY?}` with:
  - `card` {lines[], size (78 = ref), lineH (114 = ref), minWidth, raise, padBottom (room for low harakat; default
    0.45 x size on multi-line cards, 0 = the ref's tight card), grow (time A->B, scale 0.8136->1),
    highlights[{line, phrase?, color yellow|blue|green, at, dur, dir?}]}. Mark a phrase in a line with `[ ... ]`;
    no `phrase` = full-line band. Arabic sweeps run right->left.
  - `notes[]` {text, at (negative = already written at frame 0), out?, x, y, size, color yellow|white|green|red|blue,
    kind marker|chalk, perLetter (0.165 ref), underline (word #), ulAt?}.
  - `arrows[]` {x, y, len, at, out?}: shaft top-down, then head (0.35 s).
  - `texts[]` {text ("\n" = line break, no auto wrap), style yellow|blue|white, at, dur, out?, y?}; stacked under the card.
  - `emoji[]` {file (.webm with alpha), at, dur, x, y}: hard cut in/out (make.py writes one <video> per use).
- Pulse handover: scene N `exit: "pulse"` ends at `end`; scene N+1 has `enter: "pulse"` and `start` = that `end`.

## Fonts
Shantell Sans 600 (marker), Pangolin (chalk), Montserrat 400/700 (translations) all cover Kazakh ә ғ қ ң ө ұ ү һ і
and Russian; Amiri Quran for Arabic (Uthmani-like harakat). Caveat was rejected: its Cyrillic lowercase is cursive
(т looks like m). Font files are local in `template/assets/fonts/` (from Google Fonts).

Measured anatomy, timings, colours and the compare sheet: `README.md`, `compare.jpg`.
