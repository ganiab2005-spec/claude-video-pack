# Lime Studio: a white-studio interview with a lime 3D ribbon and words behind the head

Call it with: **"Lime Studio"**, **"lime ribbon"**, **"white studio style"** (also «лайм стилінде монтажда»).

From @eightsenses.media reel `Dft6AK0N68F` (Nov 2026): one of three 10 s "after" edits shown side by side (variant A,
the left card). The sibling variants are `recipes/violet-checklist/` (B) and `recipes/violet-funnel/` (C).
Measured on 4 fps sheets and 2x upscaled crops (`reference/`); the source card was ~350 px wide, so sizes below are
scaled to 1080x1920 and are +-10 %. **Status (Nov 2026):** studied; `blocks.html` mocks every block. Not yet built on
the user's footage. **Read SYSTEM.md before planning a reel.**

**When to use:** a person introducing themselves or their company, hiring, an agency/brand pitch: "I'm X, CEO of Y, we
do Z, we're looking for W". Bright, clean, friendly. 8-20 s.

**Prerequisite footage:** a full-body or knees-up shot in a light/white studio (white or light-grey wall + floor),
locked camera, the person seated (armchair) or standing in the lower 60 %. The original "before" was a wide shot with
the person small in the frame: the edit crops in to ~55 % of the frame height.

## Anatomy (1080x1920)

| block | look | timing in the reference |
|---|---|---|
| plate | the speaker as shot in a white studio (#E8EDE0 wall, #F2FAEE highlights), cropped so the person fills y 700-1650; the speaker is matted (cut out) so graphics can pass BEHIND them | whole reel |
| `ribbon` (signature) | a glossy 3D ribbon, lime #B8D432 fading to white, ~70 px wide; an S-curve hanging from the top centre that ends in a flat ellipse ring around the chair/legs (y ~1450). The ring's back half is behind the person, the front half in front | draws down 0.0-0.5, stays the whole reel |
| `arc-text` | the first words («My name is») set on a curved path above the head, lime bold Inter ~44 px | 0.0-0.6 |
| `tiles` | 3 dark B-roll photo tiles (each ~300x260, radius 22, gap 18) in a row at y ~560-820, behind the head, fading to white at the bottom | slide up + blur-in 0.4-0.8, stay to 4.9 |
| `name-card` | a frosted white card tilted -6 deg on the ribbon at chest height: name Montserrat/Inter Bold ~44 px dark + title ~22 px grey («CEO of Personal Brand Launch»); a thin white curved arrow from the tiles to the card | 0.6-3.1 |
| `behind-word` (signature) | small lime Inter Bold line (~40 px) + ONE huge lime Playfair Display Bold Italic word (~190 px) set BEHIND the head (the person's cut-out covers its middle), over the bottom of the tiles. One per phrase: «I'm the CEO of / Personal», «Launch, the / social», «marketing / agency» | each word blur-in 0.2 s on its onset, cut out on the next |
| `social-icons` | glossy 3D app icons (~120 px, rounded, tilted, soft shadow) popping around the person when a platform is named | 4.0-4.9 |
| `circle-scene` | a full-screen designed page: soft lime radial gradient, the person (cut out) in a white circle (~520 px) at the top, curved lime text on an arc around it («Currently we are looking»), two lime arc rings rotating, a white search pill with a lime search icon typing the key word («hard-working»), three profile cards with lime progress bars | 5.0-6.6 |
| `film-strip` | a dark film strip (sprocket holes, a B-roll inside) behind the head at y ~600-850 with a huge lime italic word («editors») and small words around it («who» / «can» / «and committed») | 6.75-9.4 |
| `timeline` | a dark rounded editor timeline (lime clips, a waveform, a playhead) at waist height | 7.5-8.4 |
| `app-row` | 3 glossy app icons in a row at waist height (Reels, TikTok, Shorts) | 8.6-9.4 |
| transitions | a short horizontal smear/whip into and out of the circle scene; camera shakes on the big words | |
| sound | a whoosh on each smear, a pop per icon, keyboard ticks on the typing, a soft riser under the ribbon draw | |

**The grammar in one line:** a bright studio plate, one lime ribbon tying the person to the space, one giant italic word
per phrase hidden behind the head, real objects of the line (B-roll tiles, icons, a timeline) popping around them, one
designed page in the middle.

## Rules

- ONE accent: lime #B8D432 (ribbon, words, icons' highlights). Everything else white/cream and the dark of the tiles.
- Big words always BEHIND the head (cut-out over them); the face is never covered.
- One giant word on screen at a time; the small line above it gives the context.
- Every graphic is a real thing from the line (a tile of the work, the platform's icon, a timeline), never decoration.
- Kazakh / Russian: Playfair Display Italic and Inter are bundled with Cyrillic.

## Pipeline

```bash
S=~/.claude/skills/ghost-editor; P=~/reels/<name>; HF="$S/scripts/hf.sh"
bash $S/scripts/prep.sh <IMG_xxxx.MOV> $P
python3 $S/scripts/transcribe.py $P/assets/talk.mp4 --out $P/build/words.whisper.json --lang kk
python3 $S/scripts/face_track.py $P/assets/talk.mp4 --out $P/build/face.json
bash $S/scripts/setup_matte.sh            # once: the cut-out (words and tiles BEHIND the person need it)
~/.venvs/ghost-matte/bin/python $S/scripts/matte.py $P/assets/talk.mp4 -o $P/assets/talk-matte.webm   # the person's cut-out (VP9 + alpha); ~1.4 s per frame, cached
# reel.json: takes, "captions": {"style": "none"}, a zoom that crops the wide shot to the person
node $S/scripts/build.mjs $P
# paste the blocks of recipes/lime-studio/blocks.html into $P/index.html: layers in this order
#   plate -> back half of the ribbon, tiles, behind-words -> the person's cut-out -> front ribbon, name card, icons
# re-time the labels to the word onsets; B-roll tiles from the user's own work (broll skill) or the B-roll library
python3 $S/scripts/approval_sheet.py $P --open      # WAIT for the user's yes
$HF render -o build/reel.mp4 --quiet
python3 $S/scripts/render_report.py $P build/reel.mp4 && python3 $S/scripts/qa.py $P build/reel.mp4
```

## Script template (~10 s)

«Менің атым **Аты**. Мен **Компания** негізін қалаушымын — **әлеуметтік** **маркетинг** агенттігі. Қазір біз
**еңбекқор** **монтажшыларды** іздеп жүрміз.» Big words: the name, the brand word, the field, the key adjective, the role.

## Files

- `blocks.html`: the whole 10 s look on one GSAP timeline with a placeholder plate; open it in a browser.
- `reference/`: the 4 fps sheet of this variant, 5 upscaled key frames, and the source overview frame.
