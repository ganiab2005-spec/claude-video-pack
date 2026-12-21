# Spotlight Glass: a dark spotlight hook with glass UI and a three-font word lockup

Call it with: **"Spotlight Glass"**, **"aslani style"**, **"spotlight style"**, **"glass phone hook"**
(also «осы стильде монтажда», «spotlight-пен жаса»).

From @aslaniedits (Milad Aslani, video editor / motion designer), reel `Dfp71y-s_R-` (Nov 2026, 7.4 s, 1080x1920,
30 fps). Every number below was measured on frames 0.125 s apart (`reference/sheet-*.jpg`) and on full-res frames
(`reference/frame-*.png`). **Status (Nov 2026):** studied and written up; `blocks.html` is a working GSAP mock of
every block (open it in a browser). Not yet built on the user's own footage. **Read SYSTEM.md before planning a reel.**

**When to use:** a short punchy hook or a 5-15 s ad/promo where one person sits (or stands) still in the frame and says
ONE contrast idea: "you're not X, you're Y", "stop doing A, do B", then a question and a promise. Best for personal
brand, offers, agency/service promos, "before/after" thinking. Not for long talks (the type is too heavy for 60 s).

**Prerequisite footage:** a person on a DARK background with a top spotlight (or footage you can darken: the recipe
crushes the background to near-black with a radial vignette). Locked camera, the person in the lower 55 % of the frame
(head at y ~700-760) so the type has the top half.

## Anatomy (measured, 1080x1920)

| block | look | timing in the reference |
|---|---|---|
| plate | the speaker seated, full body, centred, head at y ~740; background #020202, a cone of light from the top centre, a soft floor pool; no grade on the face | the whole reel |
| `whip-in` | the first 4 frames are the plate with heavy motion blur (camera whip / directional blur) settling to sharp | 0.00-0.15 |
| `glass-phone` | a rounded rectangle 620x960 px (x 230-850, y 215-1175, radius ~70), fill white 4 %, 2 px border white 10 %, inner top highlight; a white pill (136x32, radius 16) at y 258 = the "Dynamic Island"; the speaker sits INSIDE / in front of it | scales 1.12 -> 1 + fade in 0.12-0.30, holds to 2.9 |
| `sparkles` | yellow #FCFC3B rounded "+" crosses (3 sizes: ~130, ~70, ~40 px, stroke ~22/12/8 px) around the frame (right of the big word, top-left, bottom-left); they rotate between "+" and "x" slowly, ~45 deg per 1 s | pop in 0.10-0.30 with a white swoosh streak each |
| `swooshes` | thin white comet streaks (tapered, ~200 px long) flying across the top-left | 0.15-0.75 |
| `loader` | a row of 5 yellow rounded squares (~36 px, gap 6) under the island, filling left to right, then fading | 0.25-0.80 |
| `lockup` (signature) | three tiers centred at x 540: line 1 «You're not» Inter Medium ~76 px white (235 px wide), tracking -3 %; line 2 «*competing*» a calligraphy script (Great Vibes) ~112 px in YELLOW (315 px wide) + «on» Inter Medium ~60 px white on the same baseline; line 3 «price» Inter Tight ExtraBold ~210 px, tracking -6 %, white with a vertical silver gradient (top #fff -> bottom #b9b9b9) and a YELLOW full stop. The head of line 3 overlaps the speaker's hair a little (allowed) | line 1 fades/types in 0.35-0.55; the script word wipes on left->right 0.85-1.10 (handwriting reveal); «price.» resolves from blur 18 px + scale 1.15 -> 1 at 0.85-1.0 |
| `cursor` | a white macOS-style pointer (~50 px) drifting from top-right toward the island | 1.25-2.90, clicks on the island at ~2.9 |
| `morph` (signature) | on the click the glass phone SHRINKS into an app-icon tile (~150x150, radius 38, glass) at the top centre (y ~120) with a white circular check badge; at the same time line 1 drops «not» («You're»), the big word swaps «price.» -> «value.» (blur-out / blur-in), and a hand-drawn YELLOW scribble ellipse (stroke ~6 px, rough, open) draws around the lockup | 2.95-3.35 morph; scribble draws 3.2-3.6, fades by 3.95 |
| `streak-out` | the small words («You're competing on») slide out to the right with yellow glow + motion blur, then «value.» alone | 4.05-4.40 |
| `whip-cut` | a hard cut with a horizontal smear | 4.50-4.60 |
| `black-card` | full black (#000 with a faint warm vignette), «Does your content» Inter Medium ~48 px white, «show» Inter Tight ExtraBold ~240 px with a left->right white -> #FCFC3B gradient and a yellow outer glow, «it?» ~34 px small under the right of «show»; two white arc brackets (90 deg arcs, stroke 10 px, radius ~230) at top-right and bottom-left slowly rotating | 4.60-5.85; ends with a glow bloom + blur-out 5.85-6.0 |
| `focus-in` | back on the plate with a focus pull (blur 25 px -> 0) and a slight push | 6.00-6.25 |
| `cta-lockup` | «Let's make it» Inter Medium ~56 px white over «pay.» Inter Tight ExtraBold ~200 px YELLOW #FCFC3B (gradient to #d9e04a), yellow stop; three white outline bubbles (~40/32/18 px) rising top-left like a thought bubble | 6.00-6.40 in, holds to the end 7.43 |
| sound | music bed + hits: a whoosh on the whip-in, ticks on the loader, a soft "pop" per sparkle, a riser into «price.», a mouse click on the island, a "ding" on the morph check, a whoosh on the whip-cut, a bass hit on «show», a whoosh on focus-in. Loudness peaks at the hits (RMS -7 dB) and drops to -33 dB on the black card's tail | |

**The grammar in one line:** dark plate -> glass UI frames the person -> a three-font lockup states the OLD belief ->
a click morphs the UI and swaps one word to the NEW belief -> a black card asks the question -> back on the person with
the promise in yellow.

## Rules (from the reference)

- ONE accent colour: #FCFC3B (lime-yellow). White for everything else. Never a second colour.
- Three fonts, each with one job: Inter Medium (small connective words), Great Vibes (the ONE emotional verb, always
  yellow), Inter Tight ExtraBold (the ONE big word, ends with a yellow full stop).
- One big word on screen at a time. The swap (price -> value) is the whole point: same position, same size.
- Type sits in the top half; the face is never covered (the big word may touch the hair).
- Every element enters with blur (blur -> sharp, 0.15-0.25 s, `power3.out`); nothing slides in plainly except the
  streak-out.
- The glass phone and the app icon are UI metaphors: one at a time, never both.
- Cuts are fast (whip / smear / focus pull), never a dissolve.
- Kazakh / Russian: Great Vibes has no Cyrillic. For a Cyrillic script word use Caveat (bundled, `caveat-cyrillic.woff2`)
  italic or Playfair Display Italic (bundled); keep it yellow.

## Pipeline (end to end)

```bash
S=~/.claude/skills/ghost-editor; P=~/reels/<name>; HF="$S/scripts/hf.sh"
bash $S/scripts/prep.sh <IMG_xxxx.MOV> $P                                     # talk.mp4, voice at -16 LUFS
python3 $S/scripts/transcribe.py $P/assets/talk.mp4 --out $P/build/words.whisper.json --lang kk   # or ru / en
python3 $S/scripts/face_track.py $P/assets/talk.mp4 --out $P/build/face.json   # where the head is: the lockup sits above it
# reel.json: takes only, captions OFF ("captions": {"style": "none"}), no beats. Build the plate:
node $S/scripts/build.mjs $P
# then paste the blocks from recipes/spotlight-glass/blocks.html into $P/index.html (the <style>, the overlay <div>s
# and the GSAP timeline), re-time every label in the timeline to the word onsets from words.whisper.json
# (the script word on its onset, the big word on its onset, the swap on the contrast word), and set the words.
python3 $S/scripts/approval_sheet.py $P --open                                 # a frame per beat; WAIT for the user's yes
$HF render -o build/reel.mp4 --quiet
python3 $S/scripts/render_report.py $P build/reel.mp4 && python3 $S/scripts/qa.py $P build/reel.mp4
```

Darken a background that is not black enough: `"look": {"vignette": 0.6}` in reel.json, or a reel-wide spotlight
baked into the plate: `"look": {"cutout": {"fx": "spotlight", "dim": 0.15}}` (matte venv, references/reel-json.md).

Sound: `scripts/sfx_fetch.py` for whoosh / click / pop / ding / bass-hit (library/sfx); place them on the timeline
labels in blocks.html (`sfx` comments next to each label).

## Script template (fill in, 4 lines, ~7-12 s)

1. «You're not ___ on **OLD**.» (old belief, 2-3 s)
2. «You're ___ on **NEW**.» (the swap, 1.5 s)
3. «Does your ___ **QUESTION-WORD** it?» (black card, 1.3 s)
4. «Let's make it **PROMISE**.» (CTA, 1.5 s)

Kazakh example: «Сен **бағамен** бәсекелеспейсің.» -> «Сен **құндылықпен** бәсекелесесің.» -> «Контентің оны
**көрсете** ме?» -> «Оны **сатайық**.»

## Files

- `blocks.html`: the whole 7.4 s look as one standalone page (a placeholder dark spotlight plate instead of the
  footage); open it in a browser to see the timing, copy its parts into a reel.
- `reference/`: contact sheets (8 fps) and two full-res frames of the original, for checking a build against it.
- `SYSTEM.md`, `house.json`, `catalog.json`: the fixed look and what varies per reel (same scheme as the other recipes).
