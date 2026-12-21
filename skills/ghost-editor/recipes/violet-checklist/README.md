# Violet Checklist: a podcast talking head in a purple glass ribbon, with checklist cards ticking on every word

Call it with: **"Violet Checklist"**, **"purple ribbon checklist"** (also «күлгін чек-лист стилінде монтажда»).

From @eightsenses.media reel `Dft6AK0N68F` (Nov 2026): one of three 10 s "after" edits shown side by side (variant B,
the middle card). Siblings: `recipes/lime-studio/` (A) and `recipes/violet-funnel/` (C, same purple world, a
funnel/steps grammar instead of checklists). Measured on 4 fps sheets and 2x upscaled crops (`reference/`); the
source card was ~345 px wide, so sizes are scaled to 1080x1920, +-10 %. **Status (Nov 2026):** studied;
`blocks.html` mocks every block. Not yet built on the user's footage. **Read SYSTEM.md before planning a reel.**

**When to use:** a podcast or talking-head clip (mic in frame is fine) about experience, strategy, a new tool, a
feeling: "every new week...", "there is this new strategy...", "I've been creating content for 10 years...". Premium,
techy, calm. 8-30 s.

**Prerequisite footage:** a medium close-up (chest up), the face in the upper-middle (eyes at y ~620-700 after the
crop), any indoor background (it is darkened and tinted purple). The person is matted so cards sit BEHIND the head.

## Anatomy (1080x1920)

| block | look | timing in the reference |
|---|---|---|
| plate | the speaker as shot, background darkened and pushed to deep violet (#170D2F-#1E1037), a dot-grid texture top right, a few soft violet spheres (bokeh balls, 40-120 px) floating | whole reel |
| `ribbon` (signature) | a glossy translucent violet 3D ribbon (#C090F0 highlights -> #6E4BD8 body, white specular edge, ~90 px wide) spiralling around the speaker: passes BEHIND the head at eye level and IN FRONT at the shoulders | always on the speaker shots; slowly turns |
| `checklist-card` (signature) | a frosted lavender-white glass card (~470x330, radius 30, #EEE9F6 at 85 %, soft shadow) top-left BEHIND the head: a title in Inter Regular ~44 px with ONE word in Playfair Display Italic («Every new *week*», «New *strategy*», «Never *like this*»), a «...» menu dot top right, then rows (pill, ~44 px high) that appear and TICK (check circle fills dark) as each word is spoken | the card slides in with blur on the first word; one row per spoken word |
| `stepper` | variant of the card: rows joined by a vertical line with a lightbulb / check icon per row | on «there is this new strategy» |
| `icon-buttons` | small glass squares (~80 px, radius 20) with a line icon (lightbulb, cursor, user) at the right edge, and a round check button at the left edge | pop in around the card |
| `pill + two-tier caption` (signature) | the first phrase in a cream pill (#F4EFE6, dark text Inter ~32 px, radius 30) at y ~1290; under it the rest of the line huge: Inter Regular ~78 px white + the key word Playfair Display Bold Italic ~96 px white («every *new* week», «anything *like this*») | the pill on the phrase start; the big line word by word |
| `node-scene` | a full-screen violet page (no speaker): a glowing violet line meanders down the page; glass node cards (~330x150, radius 22) with a title («AI tool», «integrating», «content», «10 years») and an icon chip appear ON the line one after another; the big caption at the bottom; a white search pill types the next words | 2.0-3.7, 5.75-6.9 |
| `thumbnail-grid` | a grid of real YouTube-style thumbnails (B-roll of the topic), the ribbon passing over it, the checklist card on top | 7.25-7.7 |
| transitions | a vertical smear (motion-blurred light streaks) between speaker and scenes; one horizontal whip-smear on the same shot; one RGB-split glitch; small camera shakes on key words | |
| sound | whoosh per smear, soft UI clicks on each tick, typing ticks, a low hit on the big italic words | |

**The grammar in one line:** the speaker sits inside a violet glass world; whatever they say is ticked off on a
checklist card behind their head and written huge under their chin; abstract ideas leave the speaker for a page of
glass nodes on a glowing line.

## Rules

- Palette: deep violet ground, violet ribbon, lavender-white glass, white type. No other colour.
- One italic Playfair word per title and per caption line: the word that carries the meaning.
- Cards always BEHIND the head (matte); the face is never covered; captions sit under the chin.
- Every row of a checklist = a word actually spoken, ticked on its onset.
- Kazakh / Russian: Inter and Playfair Display Italic are bundled with Cyrillic.

## Pipeline

```bash
S=~/.claude/skills/ghost-editor; P=~/reels/<name>; HF="$S/scripts/hf.sh"
bash $S/scripts/prep.sh <IMG_xxxx.MOV> $P
python3 $S/scripts/transcribe.py $P/assets/talk.mp4 --out $P/build/words.whisper.json --lang kk
python3 $S/scripts/face_track.py $P/assets/talk.mp4 --out $P/build/face.json
bash $S/scripts/setup_matte.sh            # once
~/.venvs/ghost-matte/bin/python $S/scripts/matte.py $P/assets/talk.mp4 -o $P/assets/talk-matte.webm
# reel.json: takes, "captions": {"style": "none"}; darken + tint the background:
#   "look": {"cutout": {"fx": "selective", "look": "noir"}, "vignette": 0.5}  (then the violet layer in blocks.html tints it)
node $S/scripts/build.mjs $P
# paste the blocks of recipes/violet-checklist/blocks.html into $P/index.html in this order:
#   plate -> violet tint, spheres, ribbon back half, cards -> the speaker's cut-out -> ribbon front half, pill, caption
# re-time the labels to the word onsets (one tick per word); node scenes cover the speaker on abstract lines
python3 $S/scripts/approval_sheet.py $P --open      # WAIT for the user's yes
$HF render -o build/reel.mp4 --quiet
python3 $S/scripts/render_report.py $P build/reel.mp4 && python3 $S/scripts/qa.py $P build/reel.mp4
```

## Files

- `blocks.html`: the whole 10 s look on one GSAP timeline with a placeholder plate; open it in a browser.
- `reference/`: the 4 fps sheet of this variant and 5 upscaled key frames.
