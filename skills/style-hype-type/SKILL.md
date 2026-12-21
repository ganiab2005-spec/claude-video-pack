---
name: style-hype-type
description: Hype Type reel style (cloned 1:1 from @ai.akshu Deb_h3dgvDM, 51k views). Loud kinetic typography, one word or one width-justified stack per screen, hard-cut background flips between black (white words with a red bloom), off-white and red (black words), a red-dot full stop, and a new entrance on every beat - slam with blur, x-blur slide with ghost copies, letter stagger with a squash, glitch slices, tall-to-wide stretch, line-by-line drop that zooms out, laser strike or X, zoom-through the first letter, whip; sub booms and whooshes on every hit, -14 LUFS. Use when the user wants "hype type", "kinetic type one word per beat", «бір сөз бір кадр», «кинетик типографика», a loud hook/opener, "stop saying X" / wrong-vs-right pronunciation reels for @your_vocab_account (Kazakh text, English words, British TTS), loud AI-tool intros, or names the slug hype-type. Too loud for full Quran recitation reels.
---

# style-hype-type

Full anatomy, numbers and font notes: `README.md` (same folder). Measured spec of the reference: `~/reels/studio/style-hype-type/spec.md`.

## Make a reel
1. Copy `template/content.json` to a new folder and edit it (format in README: `screens[]` with `t`, `bg`, `fx`, `lines`, optional `accents`, `strike`, `exit`; `voice[]` for TTS words).
   - One idea per screen, 0.3-0.8 s per screen in fast phrases, 0.8-1.5 s on punch words.
   - Alternate backgrounds on every cut; red only for punch words (~7-15 % of the time).
   - Long words: split them into a 2-line stack (width-justified) or let the engine switch them to the condensed face (>7 letters).
2. Render: `~/.local/ghost-mamba/envs/ghost/bin/python -I ~/.claude/skills/style-hype-type/template/make.py content.json OUT_DIR` (add `--draft` while iterating). It writes `OUT_DIR/index.html`, renders `video.mp4` with HyperFrames, synthesizes the SFX + drone bed + `say` voice lines, and muxes `final.mp4` at -14 LUFS.
3. Check: `ffmpeg -i final.mp4 -vf "fps=1,scale=270:-1,tile=5x4" -frames:v 1 sheet.jpg` and look at it (text fits, nothing cut, Kazakh letters right).

## Rules
- Kazakh: Montserrat 900 / Oswald 700 cyrillic-ext only (Anton, Bebas, Archivo Black miss ә ғ қ ң ө ұ ү һ і). Arabic: `"style":"ar"` (Noto Naskh Arabic 700, RTL, no uppercase). Quran text is never invented: copy it exactly from the source file, and no drone bed (`"bed": false`) under recitation.
- First frame must already show a word (`t: 0` screen with `slam`/`glitch`/`cut`).
- Text stays in the 15 %-75 % band of the frame (centre y 864); the engine keeps stacks within 980 x 1080 px.
- Never reuse the reference's footage or UI; the AE timeline card of the reference is content, not style.
