# style-chalkboard: Chalkboard Annotator

Cloned 1:1 from @arabic_101_official **DXzsl6yumSq** (74k likes, 95 s, 60 fps), segment 0-11 s, which holds the whole
anatomy. Same family: DWzd0a_Dq4j (numbered dot row, annotations circle words), DYXLu_juNEv (arrows, boxes, ticks).
Studio job folder: `~/reels/studio/style-chalkboard/` (ref/, clone/, template/, demo/, spec.md).
Compare sheet: `compare.jpg` here = `~/reels/studio/style-chalkboard/clone/compare.jpg` (ref left, ours right, 12 times).

## Anatomy (1080x1920, measured)
- **Board**: one static plate, no camera, no cuts. Rows #272220 (top) -> #383435 (middle) -> #2e2927 (bottom), left
  edge darker, chalk-dust swipes and scratches. Rebuilt in code: `template/plate.py` -> `assets/plate.png`
  (`python plate.py out.png <seed>` for a different board).
- **Logo ring** (watermark): x380-680, y1415-1715, olive #5b5936. Ours: ring + `logo.top` / `logo.main` text.
- **Ayah card**: white #fdfdfd, radius 30, no shadow, 10 px side padding, 114 px per line, centre (537,849).
  State A (hook) = scale 0.8136 (646x186); grows to B (794x226) in 0.65 s sine.inOut.
- **Card entrance** (0.95 s): opacity 0->1 in 0.45 s (power1.in) while blurred 9 px; it washes to a white slab
  (0.45-0.62 s, text gone), then the text resolves sharp by 0.95 s.
- **Highlighter bands**: flat rectangles behind the text. Yellow #f6ed08 = the whole line (full card width, square
  corners poke past the rounded corners); blue #93bbf9 = one phrase. Grow from the reading start (Arabic right->left),
  ~490 px/s, power2.inOut (794 px in 1.65 s, 456 px in 0.92 s).
- **Translations**: Montserrat 52 px, line pitch 64, centred; yellow #ede833 regular (block 48 px under the card),
  blue #99bcfa bold 14 px under it. Reveal = soft-edged mask wipe left->right, all lines together, linear ~600 px/s;
  same wipe to leave.
- **Hand marks**: marker yellow #eee826 with a dry-chalk texture (rough edge + streaky alpha). Letters write on one by
  one at 0.165 s/letter (+0.12 s word gap), constant speed, no bounce; underline 0.5 s after the last letter (two
  strokes, 0.10 s + 0.17 s); down arrow 0.35 s (shaft top-down, head outline, fill). Un-write in reverse, 3x faster
  (0.30 s). Other ref colours: chalk white #fcfafb, green #84da85, red #d40043, blue #94bbf5, orange #eca644.
- **Card change**: blur-to-white pulse 0.95 s (sine.inOut); at the white peak the next card takes over.
- **Emoji** (optional): hard cut in/out, ~272x260, no tween.
- **Sound** of the ref: voice only (-14.2 LUFS), no music, no SFX. Our faceless reels have no voice, so `sfx: "auto"`
  puts quiet pencil/marker scribbles on writes and sweeps and a soft whoosh on card changes (ghost-editor library),
  mixed to -14 LUFS. No music when an ayah is on screen.

## content.json (one per reel)
See SKILL.md for every field. Example files: `template/content.json` (the 11 s clone) and
`examples/demo_content.json` (24 s, 8 scenes: hook, 5 word cards, ayah card, CTA).
Tips:
- One-word Arabic cards: `size` 150, `lineH` 280, `raise` 55, `minWidth` 500; arrow y 575, note y 395.
- Ayah cards like the ref: `size` 78, `lineH` 114 (two lines); mark the phrase for the blue band with `[ ]`.
  Multi-line cards get `padBottom` = 0.45 x size by default so kasra and descenders stay inside the card
  (checked on the 26:220 card: lowest ink 12 px above the card edge); set 0 for the ref's tight card.
- `texts` never auto-wrap: break lines with `\n` (max ~30 characters at 52 px).
- Notes: `at` negative = already written on the first frame (the account rule: text on frame 1).
- Keep text out of the top 15 % (y < 288) and bottom 25 % (y > 1440).

## Render
`~/.local/ghost-mamba/envs/ghost/bin/python ~/.claude/skills/style-chalkboard/template/make.py <job_dir> [--draft]`
(HyperFrames pinned by ghost-editor `scripts/hf.sh`; `--no-render` remixes the sound only).

## Fonts (Kazakh / Russian / Arabic)
| role | ref | ours | coverage |
|---|---|---|---|
| marker notes | thick chalk-marker hand | Shantell Sans 600, letter-spacing -0.045em, scaleX 0.86 | Latin, Cyrillic + Kazakh |
| chalk notes | thin chalk hand | Pangolin (`kind: "chalk"`) | Cyrillic + Kazakh |
| translations | Montserrat 400/700 | Montserrat 400/700 | Cyrillic + Kazakh |
| Arabic | KFGQPC Uthmani Hafs | Amiri Quran | Arabic with harakat |
Checked with fontTools for ә ғ қ ң ө ұ ү һ і (upper and lower) and rendered. Caveat 700 was tried first and dropped:
its Cyrillic lowercase is cursive (т = m, б = δ). Amiri Quran sits marks higher than the KFGQPC font, so tall words need
a bigger `lineH`.

## Accounts
- @your_vocab_account: Arabic word/root reels with Kazakh notes (demo: faceless_week1.md D5 R3 «Бір араб түбірі → 6 таныс сөз»,
  `~/reels/studio/style-chalkboard/demo/final.mp4`).
- @your_quran_account: one ayah, the key phrase highlighted, Russian translation and a handwritten note (e.g. qalb vs fuad).

## Known differences from the reference
- Handwriting is a font revealed glyph by glyph (left->right clip), not true pen-order strokes; the ref's letters are
  narrower and more textured.
- Amiri Quran instead of the KFGQPC Uthmani font (marks higher, slightly different letter widths).
- Emoji: Fluent "mind-blown" (animated webm) instead of the Apple one.
- The logo ring is a neutral placeholder; the chalk plate is generated, not the ref's photo board.
