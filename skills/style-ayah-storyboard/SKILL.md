---
name: style-ayah-storyboard
description: Illustrated Ayah Storyboard reel style (cloned 1:1 from quran_simplified_ Ddra0c-p4Aq, 43k likes). Three bands: dark header with the surah name in Arabic, a meta line and orange progress dashes; a flat vector scene panel (one hand-drawn-looking SVG scene per ayah: night mountain with a light beam, a string of numbered lanterns that light up, sun over the sea, a dot grid on cream paper) with handwritten notes typing on; a dark ayah band where the Arabic appears word by word and the translation fades in word by word; scenes change with a wavy-edge wipe. Use when the user wants a surah/ayah explained as pictures, "every ayah its own drawing", «аят суретпен», «сура по картинкам», a word-by-word ayah reel for @your_quran_account (Russian meaning, Kuliev) or an Arabic-word story for @your_vocab_account (Kazakh), or names the slug ayah-storyboard.
---

# style-ayah-storyboard

A new reel = a new `content.json`. Everything else is fixed and measured (see README.md).

1. Copy `template/` to the job folder (or render from the skill folder).
2. Write `content.json` (schema in README.md): header, scenes (`mountain` | `lanterns` | `horizon` | `dots`) with
   notes, ayahs with word times, optional audio.
   Arabic/Quran text: copy from Tanzil (`a local Tanzil copy (tanzil.net)`, cut the
   basmala off ayah 1), never type or invent it. RU meaning: Kuliev verbatim. KZ meaning: Khalifa Altay.
3. `python3 fill.py content.json OUT_DIR` (fills index.html, copies fonts, writes the audio tags).
4. Sound: a licensed recitation alone, or `bash sound.sh OUT_DIR <dur> "<wipe times>" "<lantern times>"` (ambient +
   wipe swish + lantern chime, -14 LUFS). No music.
5. Render in OUT_DIR: `PATH=~/.local/ghost-mamba/envs/ghost/bin:$PATH bash ~/.claude/skills/ghost-editor/scripts/hf.sh render -o final.mp4`
   (`--quality draft` while iterating). Then a 1 fps contact sheet and LOOK at it: letters, line breaks, nothing cut.

Fonts are bundled locally (`template/assets/fonts`): Amiri 400/700 (Arabic), Inter 400/500/600 and Caveat 700 with
cyrillic + cyrillic-ext (Kazakh ә ғ қ ң ө ұ ү һ і checked with fontTools). The reference's note font is Caveat Brush
(Latin only), replaced by Caveat 700.
