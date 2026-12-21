# Doodle Marker: human hand-lettered keywords, small phrase subtitles and line doodles on a cinematic talking head

Call it with: **"Doodle Marker"**, **"Baipket style"**, **"адами субтитр"**, **"қолжазба субтитр"**, **"doodle style"**
(also «осы стильде субтитр жаса», «маркер стилінде монтажда»).

From BAIPKET Академия reel `DAi3FXFNiGK` (Kazakh, 39 s, 9:16). Only a 360x640 copy could be downloaded, so sizes
below are scaled to 1080x1920 and are +-10 %. Measured on 6 fps sheets and 2x frames (`reference/`).
**This is the user's preferred caption style (Nov 2026): "human" hand-lettered keywords + small phrase subtitles.**
Use it whenever the user asks for «адами стиль», «қолжазба субтитр» or «Baipket сияқты».
**Status (Nov 2026):** studied; `blocks.html` mocks every block and renders with HyperFrames. Not yet built on the
user's footage. **Read SYSTEM.md before planning a reel.**

**When to use:** a talking head (Kazakh or Russian) explaining a business/marketing idea with props and humour:
comparisons ("эконом / комфорт / бизнес / премиум"), a definition («*маркетинг — ...»), a CTA («"маркетинг" деп жаз»).
15-60 s. Works on any footage; best on a warm, dark, cinematic plate.

## Anatomy (1080x1920)

| block | look | timing in the reference |
|---|---|---|
| plate | the speaker as shot on a cinema camera: warm tungsten practicals and bokeh, teal-green shadows, a prop in the hands (taxi sign, iron, Rubik's cube, clapperboard, target, certificate). Grade: amber highlights, green-teal shadows, slightly lifted blacks, light grain | jump cuts every 1-3 s between angles and props; one over-the-shoulder mirror shot |
| `sub` (always on) | the spoken phrase, 1-3 words, **lowercase**, white, Inter SemiBold ~36 px, soft shadow, no box, centred at y ~1180-1320 (chest / on the prop); Kazakh as spoken, slang kept («вообще», «вроде», «точный») | cuts phrase by phrase on the word onsets, no animation |
| `key` (signature) | the KEY word in **hand-lettered caps** (Pangolin ~120 px + a 3 px text-stroke in its own colour for the thick marker look; Shantell Sans 700 with INFM 100 BNCE 60 as alternative), cream #F2EEC8 with a hard dark drop shadow (5 px 7 px #120c04 at 85 %) and a thin dark edge; each letter tilted -3..+3 deg so it looks hand-written; colour carries meaning: cream = neutral, yellow #F6B40E = money/business, mint #3DF5A8 = premium/positive | pops in on the word onset (1 frame: scale 1.15 -> 1, no fade), stays for the phrase, cuts out |
| `boil` (signature, the most important) | **stop-motion**: every hand-lettered word, doodle, mark and underline is REDRAWN on twos (25 fps source -> a new drawing every 2 frames, ~12.5 fps): the edges wobble, each letter shifts 1-3 px and tilts 1-2 deg, the thick letters carry dry-brush streaks. Never a static font. In code: 4 SVG turbulence-displacement filters (`#boil0-3`, baseFrequency 0.026, scale 8-10, + a light streak mask) cycled with a per-letter jitter class (`.b0-.b3`) every 0.08 s on the key, doodle and underline layers (blocks.html) | the whole time a word is on screen |
| thick vs thin | two letterings: THICK (Pangolin + 3 px stroke: «ЭКОНОМ», «БИЗНЕС») for the comparison words, THIN marker (Pangolin, no stroke: «*МАРКЕТИНГ», «ӘРБІР КРЕАТИВ», the CTA) for definitions and calls | |
| key position | either at the chest over the shirt (y ~780-900) or above the head (y ~200-330); never over the eyes/mouth | |
| `subline` | a second, smaller hand-lettered line (~50 px) under the key word («КЛИЕНТТІҢ ҚАЖЕТТІЛІГІН ДҰРЫСТАП ТАБУ») | on the explaining phrase |
| marks | a hand-drawn asterisk before a defined word («*МАРКЕТИНГ»), quote marks around a word to type («"МАРКЕТИНГ"»), a wobbly hand-drawn underline under the action («ДЕП ЖАЗ») | with the key word |
| `doodle` (signature) | white line drawings (stroke ~6 px, light grey fill #c9c9c9 at 70 % or none) of an accessory ON the person that matches the word: a flat cap («эконом»), sunglasses («комфорт»), a white collar + tie («бизнес»), a chef/captain hat + bow tie («премиум»); thought bubbles (an oval cloud + 3 small circles) next to the head on «ойлайды / басы ауырады»; spark lines around a prop | appears on the word (cut), FOLLOWS the head (face.json), "boils" (jitters 1-2 px / 2 deg at ~8 fps) |
| `arc-text` | a phrase set on a circle around the face («ТОЧНЫЙ ӘРЕКЕТ!»), same hand-lettered style, slowly rotating | ~1.5 s on the punch line |
| CTA | the product prop in close-up (certificate), key line «"МАРКЕТИНГ" ДЕП ЖАЗ» above it with the underline | last 5 s |
| sound | a music bed under the voice; a soft pop on every key word and doodle; a whoosh on mirror/angle changes | |

> **User's corrections (2026-11-19), these override the reference:**
> 1. **Smooth in/out, minimal.** Key words and subtitles never hard-cut: in = fade + rise 16 px + blur 8 -> 0 + scale
>    0.96 -> 1 over 0.3 s (power3.out); out = fade + blur over 0.22 s, finishing as the next one lands. Subtitles the same,
>    shorter (0.18 s in, 0.14 s out, 8 px, blur 4). The stop-motion boil stays.
> 2. **No doodles by default** (the user found the drawn caps, glasses, bubbles, stars "ugly"). Words only, plus the
>    arc text and the underline. Use a doodle only if the user asks for one.
> 3. Softer SFX: a quiet pop (~0.3) on each key word, no "ding"s.

**The grammar in one line:** every phrase is subtitled small and human, ONE word per phrase becomes a big hand-lettered
word, and the speaker gets drawn-on accessories that act out what they say.

## Rules

- Small subtitle on EVERY phrase, lowercase, as spoken (keep the Kazakh/Russian mix and slang). Never two lines.
- At most ONE big hand-lettered key word at a time (+ an optional subline). Caps only for key words.
- Doodles follow the head (face.json); they never cover the eyes or mouth (a cap sits on the hair, glasses on the eyes
  only when the word is about glasses/looking).
- Colours only cream / yellow / mint for key words; white for subtitles and doodles.
- No fades: things cut in and out on the beat; only the arc text rotates.
- **Everything hand-drawn BOILS** (stop-motion on twos). A static font = wrong; the user rejected a render without it (2026-11-19).
- Font check for Kazakh: Pangolin, Shantell Sans and Inter cover ә і ң ғ ү ұ қ ө һ (checked Nov 2026). Neucha does NOT.

## Pipeline

```bash
S=~/.claude/skills/ghost-editor; P=~/reels/<name>; HF="$S/scripts/hf.sh"
bash $S/scripts/prep.sh <clip.MOV> $P
python3 $S/scripts/transcribe.py $P/assets/talk.mp4 --out $P/build/words.whisper.json --lang kk
python3 $S/scripts/face_track.py $P/assets/talk.mp4 --out $P/build/face.json     # doodles follow the head
# reel.json: takes; "captions": {"style": "none"} (the subtitles come from blocks.html, phrase by phrase);
#   warm cinematic look: "look": {"grain": 0.06, "vignette": 0.4} (+ a LUT with the film look if the plate is flat)
node $S/scripts/build.mjs $P
# paste the blocks of recipes/doodle-marker/blocks.html into $P/index.html:
#   SUBS = every phrase (1-3 words) with its onset from words.whisper.json,
#   KEYS = one key word per phrase (+ colour, position chest/top, optional subline, mark),
#   DOODLES = accessory per key word, anchored to the face samples from face.json (FACE array)
python3 $S/scripts/approval_sheet.py $P --open      # WAIT for the user's yes
$HF render -o build/reel.mp4 --quiet
python3 $S/scripts/render_report.py $P build/reel.mp4 && python3 $S/scripts/qa.py $P build/reel.mp4
```

## Files

- `blocks.html`: a 12 s mock of every block (placeholder plate and a swaying head) on one GSAP timeline; open it in a
  browser. To render it with HyperFrames, see SYSTEM.md "Rendering blocks.html".
- `reference/`: the whole reel at 30 frames, a 6 fps sheet of the doodles, a sheet of the arc text, 2x key frames.
