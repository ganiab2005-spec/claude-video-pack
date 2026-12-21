---
name: soqyr-jigit-style
description: Edits a vertical 1080x1920 Kazakh podcast reel in the "Соқыр жігіт" style (after the Montage AI reel DfRh4w0SfAk): one huge yellow-gradient hero word per phrase (Inter 800, very tight, glow) with small white words at its corners, landing from a blurred ghost in 3 frames; whole-frame blur cuts with zoom-out, hard punch-ins, white flashes; meaning-driven UI pieces (dark glass progress bar, white pills stacking, red-turning dot row, glass card, full-screen dark yellow-bar scene with Oswald caps, yellow light streak); warm natural grade made for the footage with a dark bottom; SFX only, no music, 4-18 dB under the voice. Built with HyperFrames. Use when the user says «соқыр жігіт стилі», «сары кілт сөз стилі», «Montage AI стилі», or asks for a podcast reel like this one.
---

# Соқыр жігіт style

Kit folder: `~/reel-styles/Соқыр жігіт стилі/` (zip next to it). Read `README.md` (Kazakh) first. Talk to the user in Kazakh.

- `base/base.py`: source.mov → 9:16 per-shot crops + v2 grade + bottom matte → `reel/assets/base.mp4`. `base/face.py` finds the speaker per shot (YuNet); shot cuts: `ffmpeg -vf "select='gt(scene,0.3)',showinfo"`.
- `base/transcribe.py`: Whisper large-v3, kk, word timestamps (CPU ~7 min per minute; YouTube kk auto-captions often 429).
- `reel/build.py`: the whole look. `OFF` (trim), `G` (29 caption groups: pre words, hero word, post words, each with its time), UI moments, cuts, punch-ins, SFX plan. Writes `reel/index.html`.
- `spec/`: measured reference: type.md/type.css (fonts, gradient, placement), motion.md (frame timings, GSAP recipe), sound.md (SFX map, levels), grade.md.
- `run.sh`: base (if missing) → build → `npx hyperframes@0.8.159 render` → loudnorm -14 LUFS.

## New video
1. Download only the chapter (`yt-dlp -f "137+251" --download-sections "*A-B"`), pick ≤ 60 s with a cold-open hook and a punch ending.
2. Transcribe, correct Kazakh by meaning, cut to `base/source.mov`, set `shots` and crops in base.py, run it.
3. Rewrite `G` in build.py with the new words/times; move UI moments to where the meaning fits; keep the colour grade suited to the new footage (do not copy the reference grade).
4. `./run.sh`, then look at frames and check loudness. Kazakh letters: use Google-fetched fonts; local *-cyrillic.woff2 lack ә ғ қ ң ө ү һ.
