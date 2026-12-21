---
name: ana-asy-style
description: Edits a vertical 1080x1920 Kazakh podcast reel in the "Ана асы" style (after the «культурный» reel DI5wlmuOw20): black canvas with a curved cinema-screen footage band, captions in Arimo 700 with 9 roles (small white staircase words, orange accent, [bracket] words, tracked orange whisper, bloom word, cream caps behind the speaker via a person matte, giant punch word, gold Lobster script sitting on the band's bottom edge), words appear on their spoken onset with blur-fade and short rise; one music track only (muffled bed 10-12 LU under the voice, no SFX, filter opens on the punch word after a silent white flash); channel block under the band. Built with HyperFrames. Use when the user says «ана асы стилі», «культурный стилі», or asks for a podcast reel like this one.
---

# Ана асы style

Kit folder: `~/reel-styles/Ана асы стилі/` (zip next to it). Read `README.md` (Kazakh) first. Talk to the user in Kazakh.

- `reel3/build.py` writes `reel3/index.html` (caption groups, roles, band warp, motion, punch). `spec/type.md|type.css|measure.json` = measured text roles; `spec/sound.md` = sound rules.
- `reel3/build/band.sh` (band footage), `cu2.sh` (final close-up with head above the plate), `audio.sh` (voice + one muffled music bed, drop at D), `matte.sh` (BiRefNet person mattes via ghost-editor matte.py, venv ~/.venvs/ghost-matte).
- `run.sh`: build → `npx hyperframes@0.8.159 render` → crf 18 + loudnorm -14 LUFS.

## New video
1. Download only the chapter, keep ≤ 45 s with a cold open and one punch word at the end (the drop lands on it).
2. Whisper large-v3 kk with word times; check the audio/video start offset of the .mov; correct Kazakh by meaning, leave unclear phrases uncaptioned.
3. Edit band.sh / cu2.sh / audio.sh times, run them and matte.sh; rewrite the groups in build.py.
4. `./run.sh`, then look at frames against `example/` and check loudness. Fonts ship in reel3/assets/fonts (Kazakh covered).
