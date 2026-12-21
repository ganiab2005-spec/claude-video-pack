---
name: style-countdown-quiz
description: Countdown Picture Quiz Card reel style (cloned 1:1 from a 60k-like vocabulary reel, Ddte4Z8xGtz). Mint gradient, a flag, a white rounded card on a 2-card stack; each card types a question, pops in a picture, runs a 3-2-1 ring timer (clockwise arc, tick per digit), then types the answer + IPA/gloss, and flies off left to reveal the next card; the last card asks viewers to comment. Use when the user wants a "guess the word" / "what is this called?" quiz reel, a 3-2-1 countdown card quiz, «Бұл ағылшынша қалай?», «MAKE ме, DO ма?» style quizzes for @your_vocab_account (English word + IPA + Kazakh gloss), «Что означает это слово?» Arabic/Quran word quizzes for @your_quran_account, or names the slug countdown-quiz.
---

# style-countdown-quiz

A new video = a new `content.json`. Everything else (layout, type, motion, ticks, voice, mix) is fixed to the measured
reference. Read `README.md` for the anatomy and every field.

## Make a reel
1. Copy the template: `cp -R ~/.claude/skills/style-countdown-quiz/template <job>/` (keep `engine.html` + `make.py`
   together; `make.py` reads `engine.html` from its own folder).
2. Edit `<job>/content.json` (items, texts, pictures in `assets/`, handle, flag, voice).
3. Render with sound: `python3 <job>/make.py <job>/content.json --render <job>/final.mp4`
   (`--draft` for a fast look; `--reuse-video` to redo only the audio). Output: 1080x1920, 30 fps, -14 LUFS.
4. Check: `ffmpeg -i final.mp4 -vf "fps=1,scale=270:480,tile=9x5" -frames:v 1 sheet.jpg` and LOOK at it
   (text fits, letters right, nothing cut).

## Rules
- Never use the reference's photos. Pictures = the user's own images, simple SVG icons drawn in code, or a text
  `panel` (e.g. a big Arabic word). No AI images unless asked.
- Quran/Arabic text: copy it exactly from the source file (Tanzil); never type it from memory. No music (there is none
  in this style anyway).
- Kazakh: Source Serif 4 covers ә ғ қ ң ө ұ ү һ і (cyrillic-ext); Arabic falls back to Noto Naskh Arabic.
- Voice is macOS `say` (British `Daniel` by default) for English answers only; Kazakh text is never voiced.

Files: `template/` (engine.html, make.py, content.json example = the @your_vocab_account demo, assets/ icons), `README.md`,
`spec.md` (measurements), `compare.jpg` (ref vs clone), `compare.sh` (side-by-side tool).
