---
name: uish-bolik-style
description: Edits ONE vertical 1080x1920 Kazakh podcast reel from 3 short parts in the "3 бөлік" style (after the «культурный» reel DPtOdVDDMqJ): black canvas, curved cinema-screen band, speaker cut out (BiRefNet matte) over a darkened navy plate with grain, Arimo 700 captions (white + yellow #ecd81c small words in a left column with red/cyan fringe, bloom words with light rays, big caps behind the head with rays), 4-5 frame blur-fade entrances, hard cuts between parts, punch word + rays + music opening, cut to black (no logo card); one low-passed music bed ~9 LU under the voice, no SFX. HyperFrames. Use when the user says «3 бөлік стилі» or asks for a 3-part podcast reel like this one.
---

# 3 бөлік style

Kit: `~/reel-styles/3 бөлік стилі/` (zip next to it). Read `README.md` (Kazakh). Talk to the user in Kazakh.

- `reel4/build.py` → `index.html` (caption groups, roles, rays, punch). `reel4/build/band.sh` (p1-p3 footage), `matte.sh` (venv ~/.venvs/ghost-matte, ghost-editor matte.py), `audio.sh` (voice + one bed, opens at D), `tr3.py` (Whisper turbo; large-v3 swaps on an 8 GB Mac).
- `run.sh`: build → `npx hyperframes@0.8.159 render` → crf 18 + loudnorm -14.

## New video
1. Pick 3 short parts that make one arc and end on a punch line; download only those sections.
2. Transcribe (turbo), correct Kazakh by meaning, leave unclear words uncaptioned.
3. Edit band.sh / audio.sh times, run band.sh, matte.sh, audio.sh; rewrite captions in build.py.
4. `./run.sh`; compare frames with `example/`, check loudness. No end logo card (user dislikes it).
