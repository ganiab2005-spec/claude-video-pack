---
name: style-blueprint
description: Blueprint Line-Art Story reel style (cloned 1:1 from @quranreview DfMg2YyzgTb, Qarun story). A royal-blue engineering sheet (20/100 px grid, dimension arrows, inner border) that never moves; a karaoke caption with a yellow bar and a hard one-frame yellow word switch; wobbly white line art that draws on (~1200 px/s) and boils every 4 frames, 45° hatch fills, handwritten labels that fade and unblur, yellow glows, a pink "?" and pulse ring; a Figma-style yellow selection box around a huge hook title; a status panel with a step chart and a "PROJECT / SHEET n/N / DETAIL" title block; an Arabic ayah block (Amiri) with translation and source; sheets change by fading through the paper. Use when the user wants a story told as a drawing, a "blueprint", «чертёж», «сызба-қағаз», a step-by-step story or a numbered list of conditions/steps drawn as line art, a prophet/Quran story or ayah breakdown for @your_quran_account (Russian, Kuliev), a word-origin or idea map for @your_vocab_account (Kazakh), or names the slug blueprint.
---

# style-blueprint

One engine (`template/index.html`) + one data file (`template/content.json`). A new reel = a new content.json.
Read `README.md` in this folder before filling it (anatomy, every field, fonts, render). Measured numbers: `spec.md`.

Quick start:
1. `cp -R ~/.claude/skills/style-blueprint/template ~/reels/<job>/` (one folder per reel).
2. Write `content.json` (start from `examples/asr-4-conditions.json`: 6 sheets, 32 s, Russian + Arabic).
3. `bash render.sh draft` -> look at draft.mp4; then `bash render.sh` -> `final.mp4` (sound at -14 LUFS) + `sheet.jpg`.
4. Look at sheet.jpg: text fits, nothing cut, letters correct. Arabic/Quran text only copied from Tanzil, never typed.

No people's faces: prophets are never drawn (use the light/sun motif, as the reference does). No music.
