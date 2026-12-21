---
name: sultan-style
description: Edits a 1440x1080 (4:3) Kazakh podcast reel in the "Сұлтан" style (after the «культурный» Ricky Bobby reel DY5f2f0sK_D): slit opening, small white Inter words drifting left, white blackletter key word with glow (drawn in code, textura.py, Kazakh letters), hard cuts to a grey near-B&W frame under huge static red condensed caps #E50008 (caps.py), small line with a bold italic last word before each red card, low-key teal grade with bloom, fringe and grain, slow push-ins; voice + one music bed ~10 dB under, no SFX; ends on the last red card + 0.5 s black, no logo. HyperFrames. Use when the user says «сұлтан стилі», «Рики Бобби стилі», or asks for a reel like this one.
---

# Сұлтан style

Kit: `~/reel-styles/Сұлтан стилі/` (zip next to it). Read `README.md` (Kazakh). Talk to the user in Kazakh.

- `reel5/build.py plate` → assets/plate.mp4 (SEG list: audio ranges, crops, bw cards, push-ins), `build.py audio` → assets/mix.wav, `build.py` → index.html (sm / bl / line / red caption calls).
- `textura.py` (blackletter) and `caps.py` (red caps) hold only the letters this reel uses: add glyphs for new words.
- `run.sh`: build → `npx hyperframes@0.8.159 render --fps 30` → crf 18 + loudnorm -14.

## New video
1. Pick 15-25 s with a cold open and a proverb/punch for the red caps; download only that chapter.
2. Whisper turbo (large-v3 swaps on an 8 GB Mac); correct Kazakh by meaning, leave unclear words uncaptioned.
3. Rewrite SEG and captions, add missing glyphs, run plate + audio, then `./run.sh`; compare with `example/`.
