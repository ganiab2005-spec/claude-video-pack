# Violet Funnel: an expert explaining a process in steps, in a purple ring world with numbered glass cards

Call it with: **"Violet Funnel"**, **"purple funnel"**, **"steps in purple"** (also «күлгін воронка стилінде монтажда»).

From @eightsenses.media reel `Dft6AK0N68F` (Nov 2026): one of three 10 s "after" edits shown side by side (variant C,
the right card). Siblings: `recipes/lime-studio/` (A) and `recipes/violet-checklist/` (B: the same violet world with
checklists; C tells a PROCESS: a funnel, numbered phases, a decision, a CTA button). Measured on 4 fps sheets and
2x upscaled crops (`reference/`); the source card was ~360 px wide, sizes scaled to 1080x1920, +-10 %.
**Status (Nov 2026):** studied; `blocks.html` mocks every block. Not yet built on the user's footage. **Read SYSTEM.md
before planning a reel.**

**When to use:** an expert / coach / marketer explaining how something works in stages: a funnel, "three phases",
"first... then... finally", ending on an action ("convert", "buy", "book"). 8-30 s.

**Prerequisite footage:** a medium close-up to camera (glasses fine), any warm indoor background (it is darkened and
tinted violet), the face in the upper-middle. The person is matted so cards and the ring pass BEHIND them.

## Anatomy (1080x1920)

| block | look | timing in the reference |
|---|---|---|
| plate | the speaker as shot; the room darkened with a violet tint (#160D2C-#1E113B), violet spheres (glossy balls 60-160 px) floating | whole reel |
| `saturn-ring` (signature) | a wide, flat, glossy violet ring (like a planet ring: rx ~560, ry ~150, ~70 px thick, #C090F0 -> #6E4BD8 with a white rim light) around the speaker at chest/eye level: back half behind, front half in front; a second thin ring line | always on the speaker shots |
| `topic-card` | a frosted lavender-white card top-left behind the head (~440x330, radius 30): title Inter + one Playfair Italic word («Marketing *Funnel*», «The *Decision*»); its body fills with the thing: violet 3D funnel layers (trapezoids «brand», «purchase») sliding in one by one, or checklist rows («Last part», «Super easy») | slides in with blur on the topic word; layers on their words |
| `node-rail` | at the right edge: a thin dotted vertical line with round glass user-node buttons (a big group icon ~90 px, small user icons ~50 px) popping along it | 0.75-1.25 |
| `pill + two-tier caption` | a cream pill (#F4EFE6, Inter ~32 px, slight tilt -3 deg) with the lead-in («A marketing funnel»), under it the huge line: Inter ~80 px white + Playfair Bold Italic ~100 px white («guides *people*»), then a thin white line drawn under it | pill on the phrase, words on their onsets |
| `timeline-nodes` | on the thin line under the caption: round navy nodes with a cursor / step icon and a cream pill label («purchase») appearing left to right | 3.25-4.2 |
| `phases-scene` (signature) | a full violet page: a glowing line snakes up the page; numbered glass cards «01» (lightbulb), «02» (cursor), «03» (cart) stack upward ON the line, each on its word; pill «Here go the» + «*three* phases»; a cream search pill types the rest («you need to master»), then «to convert more *leads.*» | 4.3-7.1 |
| `side-tile` | a small glass square next to the topic card with a hand-drawn squiggle line drawing in; a round check button popping on the left | 8.5-9.2 |
| `cta-button` (signature) | a full violet page with concentric glowing rings, a cream pill button «Convert →» in the centre, a cursor gliding in and clicking it (button presses), caption «for them to *convert.*» under it | 9.25-end |
| transitions | blur-dissolve with a light leak (vertical violet streaks) into scenes; focus-pull back to the speaker; small shakes on the italic words | |
| sound | whoosh per transition, soft pops on cards and nodes, typing ticks, a click + "ding" on the CTA button | |

**The grammar in one line:** the expert sits inside a violet ring; the process they describe is built behind their
head (a funnel filling, nodes on a rail), the steps get their own page of numbered cards on a glowing line, and the
reel ends on a button being clicked.

## Rules

- Palette: violet ground and ring, lavender-white glass, cream pills, white type. Nothing else.
- Numbered steps are always «01 / 02 / 03» cards stacked UP the page on one glowing line, each on its word.
- One Playfair italic word per title and per caption line.
- End on an action button (the verb of the CTA), clicked by a cursor.
- Cards BEHIND the head (matte); the face never covered; captions under the chin.
- Kazakh / Russian: Inter and Playfair Display Italic are bundled with Cyrillic.

## Pipeline

```bash
S=~/.claude/skills/ghost-editor; P=~/reels/<name>; HF="$S/scripts/hf.sh"
bash $S/scripts/prep.sh <IMG_xxxx.MOV> $P
python3 $S/scripts/transcribe.py $P/assets/talk.mp4 --out $P/build/words.whisper.json --lang kk
python3 $S/scripts/face_track.py $P/assets/talk.mp4 --out $P/build/face.json
bash $S/scripts/setup_matte.sh            # once
~/.venvs/ghost-matte/bin/python $S/scripts/matte.py $P/assets/talk.mp4 -o $P/assets/talk-matte.webm
# reel.json: takes, "captions": {"style": "none"}, "look": {"cutout": {"fx": "selective", "look": "noir"}, "vignette": 0.5}
node $S/scripts/build.mjs $P
# paste the blocks of recipes/violet-funnel/blocks.html into $P/index.html in this order:
#   plate -> violet tint, spheres, ring back half, topic card, rail -> the speaker's cut-out -> ring front half, pill, caption
# re-time the labels to the word onsets; the phases page on "first / second / third" (or "01/02/03"); the CTA on the verb
python3 $S/scripts/approval_sheet.py $P --open      # WAIT for the user's yes
$HF render -o build/reel.mp4 --quiet
python3 $S/scripts/render_report.py $P build/reel.mp4 && python3 $S/scripts/qa.py $P build/reel.mp4
```

## Script template (~10 s)

«**Сату воронкасы** адамдарды **жетелейді**. Мұнда **үш кезең** бар. Соңғы кезеңде шешім қабылдауды **өте оңай**
етуің керек, сонда олар **сатып алады**.» Pill = the lead-in, italic = the key word, the CTA button = the last verb.

## Files

- `blocks.html`: the whole 10 s look on one GSAP timeline with a placeholder plate; open it in a browser.
- `reference/`: the 4 fps sheet of this variant and 5 upscaled key frames.
