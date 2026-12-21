---
name: polaroid-style
description: Edits a vertical 1080x1920 talking-head reel in the user's "Polaroid" style (after reference reel DgaYFp0tHBt, used for the Claude-skills reel 2.mp4, IMG_5105 and IMG_5107 in Dec 2026). Jump-cut pauses, every other cut punched in 1.13, warm grade, vignette, grain; small white Arimo phrase captions word by word; big neon Oswald caps key words with gradient and glow, typed on the ticks of a typing sound, some standing BEHIND the speaker's head through a person matte; gold Kazakh script words; card sections on a navy plate where golden polaroid cards (photos or dark SKILL.md panels) drop in with a whoomp. Text never touches the face. Use when the user says «полароид стилі», «скилл туралы видео сияқты», «2.mp4 сияқты», «IMG_5105 стилінде», or wants the same edit as their latest reels.
---

# Polaroid style

The style of the user's latest reels: the Claude-skills reel (2.mp4 → 2_montage.mp4, 31 s, Kazakh), IMG_5105 (Abu Hanifa book, 78 s, Kazakh) and IMG_5107 (Turkish, 115 s). Same look in all three. Only the words, the key words and the cards change.

## The look

- **Footage**: pauses cut at silences (-35 dB, 0.3 s, 0.09 s margin), 12 ms audio fades at every cut. Every other segment is punched in 1.13 (y shifted down 50 px). Warm grade (temp +0.45, contrast +0.12, saturation +0.08, shadows -0.05), vignette 0.25, grain 0.04. 30 fps.
- **Small captions**: Arimo 700 (Inter Tight 700 in the HyperFrames pass), white, at most 3 words per line, centred, each word fades in on its own spoken onset (blur 14 → 0, rise 16 px, 0.26 s). One `polaroid-word-tick.wav` per word at -11.4 dB.
- **Key words** (`"key": true` in words_fixed.json): Oswald 700 caps, 150 px (118 px over 9 letters, 92 px over 13), neon gradient + double glow, colours cycle yellow #FFD45C, mint #7CFFC0, pink #F7A1FF, red #FF6B7A, violet #C9B5FF. Letters appear on the ticks of `polaroid-bigword-type.wav` (-9.4 dB, starts 0.080 s before the word). In: blur 12, scale 1.15, 0.3 s. Out: blur 14, 0.2 s.
- **Behind the speaker**: on face shots the key word stands big above the head and goes UNDER a cutout of the speaker, so the head hides the foot of some letters. Cap height 90-220 px, x 85-995. Letters that lose their meaning without a foot (Л, Е, У…) keep it. On IMG_5107 these were cream/pale-yellow with a warm glow; neon stays for front key words.
- **Script words** (`SCRIPT` set in gen.py): gold Great Vibes (Kazakh build) / Lobster, 150 px, rotated -4°, gold gradient.
- **Card sections** (`SECTIONS` in gen.py): navy plate `assets/navy.png` fades in (0.12 s), polaroids drop from y -900 with spin, scale 1.25 → 0.9, 0.55 s ease-out, drift 3 %, one `polaroid-card-whoomp.wav` each at -6 dB. Cards stay until the section ends. Captions in a section sit under the polaroids.
- **Face rule**: no text or glow pixel inside the face box padded by 40 px. Front text sits in one band on the chest (y ≤ 1248, x 200-880, inside the Reels/Shorts safe areas).
- **Sound**: voice raised ×1.55 (+3.8 dB) in the mix, muffled music bed under it, SFX above, final -14 LUFS, true peak ≤ -1 dBTP.

## Tools it needs (Mac)

ffmpeg, Python 3 with numpy, Pillow, fontTools, opencv-python; HyperFrames (`hyperframes` skill, node); ghost-editor `scripts/matte.py` (BiRefNet person matte, MPS); a transcriber that gives word times (MLX whisper turbo was used). Aspan FX `aspan compose` can build the base; plain ffmpeg works too. The user's rule from these reels: **text is not drawn in Aspan**, it is drawn in HyperFrames (that pass was done by Fable, `fable-coder`).

On the iPad Claude app none of these run. There this skill is a written recipe: Claude can plan the edit, pick key words, write the captions and settings, and the render is done on the Mac.

## Job layout

```
JOB/user/a.wav               voice (from the source video)
JOB/user/words_fixed.json    [{"w": word, "s": start, "e": end, "key": true?}, ...] checked by hand
JOB/build/                   scripts/*.py + fonts + sfx + navy.png copied here, run from here
JOB/hf/                      HyperFrames project (assets/base.mp4, assets/matte.webm, assets/fonts, assets/cards)
```

Copy `assets/fonts/*`, `assets/sfx/*`, `assets/navy.png` into JOB/build, and the fonts into JOB/hf/assets/fonts.

## Steps

1. **Transcribe** the source to word times, fix the words by hand, mark key words (`"key": true`): 1 key word every 2-4 s, nouns and numbers that carry the line. Unclear words: ask, or leave them without a caption.
2. **Cut**: `python3 cut.py END` (END = last source second to keep; check the last sentence is not cut off). Writes timeline.json (kept segments + words moved to output time) and fg.txt (ffmpeg filtergraph). Render `cut.mov` with that filtergraph.
3. **Cards** (optional): `python3 mkcards.py` for dark SKILL.md cards (edit CARDS inside), or polaroids made from images (Gemini/Codex images framed the same way: cream frame, tape, label under the photo). Set the section times and card positions in `SECTIONS` in gen.py; script words in `SCRIPT`.
4. **Spec**: `python3 gen.py --notext` → spec_notext.json (footage, grade, punch-ins, plate, polaroids, every SFX) and texts.json (every caption). `python3 gen.py A B out.json` builds a short test window.
5. **Base**: `aspan compose spec_notext.json --out ../hf/assets/base.mp4`, or ffmpeg with the same grade/punch-in/vignette/grain plus a numpy/ffmpeg audio mix. Music bed muffled (low-pass) and well under the voice.
6. **Matte**: ranges = every behind word from 0.3 s before to 1.2 s after; `python3 ~/.claude/skills/ghost-editor/scripts/matte.py ../hf/assets/base.mp4 -o ../hf/assets/matte.webm --ranges 0.14-1.64,2.68-4.18,...` (slow: ~2 h for 10 ranges on MPS).
7. **Faces and fit**: `python3 faces.py` (YuNet, biggest face = the speaker) → faces.json; `python3 matte_alpha.py` → matte_alpha.npz.
8. **Captions**: `python3 build_hf.py` → ../hf/index.html (GSAP timeline, all text). Per-video knobs at the top: `BOOK` (stretches where something covers the chest band), `KEY_LINES`, `SOFT` (function words drawn lighter), `BACK`.
9. **Check**: `python3 build_hf.py text && python3 build_hf.py behind && python3 verify_faces.py` must report no text pixel on any padded face and no behind word showing on the face. `python3 snaps.py` makes review stills (put two reference frames in ../ref_behind/ for the side-by-side).
10. **Render** the HyperFrames project at 1080x1920, 30 fps, put the mixed audio on it (voice ×1.55, -14 LUFS), look at the result before calling it done.

## Lessons from the three reels

- Cyrillic Oswald is wider than Latin: for behind words the cap minimum went down to 90 px and the dip up to -60 px (word fully above the head).
- A word whose sound was cut out starts together with the next word and is dropped (build_hf.py prints it).
- Keep the closing sentence: on 2.mp4 «Мынау әдемі шықты» was cut first time, END had to move to 36.04.
- Word SFX are quiet: bigword -9.4 dB, word tick -11.4 dB. Louder sounded busy.
- For Islamic content: no scary hits, no bells.
- Fonts must cover әғқңөұүһі: Inter Tight, Oswald, Arimo, great-vibes-kz, lobster-kz do.
