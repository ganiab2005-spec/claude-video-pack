---
name: style-apple-kinetic
description: Apple-style Kinetic Word reel style (cloned 1:1 from alhtipu DcMCNwjEScT, "Apple blur word reveal" text-preset reel; same family as DUvl_vdDJaS). White plate, one sentence at a time in a tight SF-like grotesk (Inter Display); words appear one by one with a 4-frame random colour flicker while the whole line zooms out about its first word; then a huge line where every word blurs in lilac, rises and darkens while the camera follows the newest word with horizontal motion blur, a 7-frame colour glitch (red, magenta, white, cyan) zooms it out to a small black line with purple accent words and a 4-point sparkle star; the star grows exponentially and flashes the frame lilac into a dark purple gradient CTA (purple gradient type, a pink highlight sweep, a thin italic sub-line). Use when the user wants an "Apple keynote text", "blur word reveal", "kinetic word by word", «сөзбе-сөз шығатын мәтін», «текст как у Apple», a sentence building word by word with the key words in accent, English example sentences with Kazakh meanings for @your_vocab_account (phrasal verbs, collocations), Russian ayah meanings word by word for @your_quran_account (Arabic only in a separate font line), or names the slug apple-kinetic.
---

# style-apple-kinetic

A new video = a copy of `template/` with a new `content.json`. No code changes.

## Make a reel
1. `cp -R ~/.claude/skills/style-apple-kinetic/template ~/reels/<job>/`
2. Write the content. Easiest: edit the lists at the top of `make_content.py` (HOOK, ITEMS = (English sentence with
   `*accent words*`, "meaning · example"), DARK_LINE, CTA_BIG, CTA_SUB) and run `python3 make_content.py`: it computes
   every time and writes `content.json` + `sfx.json`. Or edit `content.json` by hand (schema in README.md).
3. `bash render.sh ~/reels/<job> --quality draft` while iterating, then without `--quality` for the final ->
   `build/silent.mp4` and `build/final.mp4` (music bed + SFX on the events + British TTS per sentence, -14 LUFS).
4. LOOK: `ffmpeg -i build/final.mp4 -vf "fps=1,scale=270:-1,tile=6x4" -frames:v 1 sheet.jpg` - every line fits, the
   star is not cut at the right edge, Kazakh letters are right.

## Rules
- Words: `"I'm *looking for* my key."` - words between `*` are accent (purple). Keep big follow lines to <= 7 words.
- Readable small state (default in make_content.py, `SMALL` dict): the zoomed-out sentence lands at 92 px (cap ~67 px)
  and wraps inside `maxWidth` 960, the Kazakh meaning line is 60 px, the example 56 px italic; the whole block is
  centred on band y `centerY` 700. The 1:1 reference look is size 42, no wrap, no sub (see content.ref.json) - use it
  only when the small line is decoration, not content. `HOLD` (2.3 s) = reading time per item.
- The star item should be the LAST light scene; the star sits after the last word (gap 92) even when the line wraps.
- Voice: `sfx.json` "voice" = [[English sentence, time, gain]] read by macOS `say -v Daniel` (British) in mix.py.
- Mix: two-pass (measure, gain to -14 LUFS, limiter) -> about -14.3 LUFS, peak about -1.8 dBFS after AAC.
- Fonts: Inter only (Latin, Cyrillic incl. Kazakh ә ғ қ ң ө ұ ү һ і, checked in a render). Arabic is NOT in Inter:
  for @your_quran_account add an Amiri line yourself (not part of this template) and never put Quran text in the glitch.
- No music under Quran recitation; for @your_vocab_account the bed is `digital-clouds` at -17 dB under the SFX.
- Compare with the reference: `compare.jpg` (9 moments) and `compare_motion.jpg` (motion blur, glitch, flash) here.

Files: `README.md` (measured anatomy, content.json schema, notes), `template/` (index.html, engine.js, content.json =
the @your_vocab_account demo D7 R1, content.ref.json = the 1:1 clone of the reference, make_content.py, mix.py, render.sh).
Job folder with the reference measurements: `~/reels/studio/style-apple-kinetic/` (spec.md, ref/, clone/, demo/).
