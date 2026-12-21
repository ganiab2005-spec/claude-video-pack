---
name: style-serif-diagram
description: Dark Serif Diagram explainer reel style (cloned 1:1 from @eigenquest Dfnr84ERjTo, 29k likes, 3Blue1Brown-like). Pure black, one serif family (Source Serif 4), a lowercase title that writes on Manim-style (outline then fill) with a yellow tag or yellow italic subtitle, a white line diagram in the middle that draws on / fades / moves / morphs (no bounce, no camera), quiet karaoke captions whose words light from grey to white (or to a yellow/teal/red accent) as spoken, and a small grey italic source line. Includes a "word anatomy" split (a word breaks into coloured parts with brackets and labels, then rejoins) that works for Arabic (RTL, joining kept) and Latin/Cyrillic. Use when the user wants a calm math-like / book-like explainer, "3blue1brown style", "eigenquest style", «қара фонда сызба», «тёмная схема с засечным шрифтом», a word broken into parts (Quran word grammar for @your_quran_account in Russian, English word etymology for @your_vocab_account in Kazakh), or names the slug serif-diagram.
---

# style-serif-diagram

Calm, editorial, black: everything enters by a stroke draw-on or a fade, the caption lights word by word like
reading along in a book. Measured from the reference to the pixel (see README.md and reference/spec.md).

## Make a reel
1. Copy the template: `cp -r ~/.claude/skills/style-serif-diagram/template <job>/` .
2. Write `<job>/content.json` (fields in README.md; a full 20 s Russian/Arabic example is
   `reference/demo_content_quran_14-7.json`, a Kazakh/English example is `template/content.json`).
   Arabic/Quran text: copy from Tanzil (never type or invent), translations from the account's sources.
3. Put sound files in `<job>/assets/` (each file used once; copy if a sound repeats) and list them in `audio`.
4. `bash <job>/render.sh` (or `render.sh draft` while iterating) -> `final.mp4` (1080x1920, 30 fps, -14 LUFS)
   and `sheet.jpg` (1 fps). Open sheet.jpg and check: text fits, nothing cut, Arabic letters and harakat right.

## Rules of the look (keep them)
- Black #000 only, no grain, no vignette, no camera moves, no bounce or blur. Fades 0.13-0.3 s, draws 0.35-1.4 s.
- Title lowercase. Captions sentence case, 1-2 lines, balanced, words light 0.12 s sine.inOut on the spoken word.
- Max 3 accent colours: yellow (key thing), teal (one side), red (the other side / warning).
- Sound: calm. The ref has a voice, a soft pad and one low boom on the key reveal. For @your_quran_account: no music; air bed +
  paper click on the split + one boom; no sounds under any Quran recitation.
