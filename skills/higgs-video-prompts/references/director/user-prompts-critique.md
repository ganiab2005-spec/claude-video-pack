# The user's past prompts from a director's chair (round 4, 2026-12-18)

Contents: 0 How to read · 1 Fault table (100 jobs) · 2 What the history says · 3 Five prompts: critique,
decision, rewrite · 4 The pattern in one paragraph · Lesson log

## 0. How to read

Source: `../user-history.md` (100 jobs; entry 1 = newest block, 100 = oldest) analysed in
`../research/round4-ai-directors.md` Part B. Counts marked auto come from a text search and are rough at
the edges. The rewrites in section 3 are **drafts, untested, nothing generated**. They follow the skill's
Kling formula A and reuse the style lock, identity string and leave-out line of
`../plans/nine-swords-director.md` section 2 (shown here as `<STYLE LOCK>`, `<IDENTITY>`, `<LEAVE OUT>`).

## 1. Fault table

| # | Fault, seen as a director | Jobs of 100 | Counted |
|---|---|---|---|
| 1 | No feeling or purpose for the viewer; the prompt says what moves, never why the shot exists | 77 | auto |
| 2 | One effects sentence pasted in place of a decision ("Powerful anime action: impact frames with a white flash, smear frames, hard camera shake…"), so every shot is the biggest hit | 28 | auto |
| 3 | A 3 s clip asked to hold an action plus several more events | 29 of 31 three-second jobs | manual |
| 4 | Several shots or the whole story in one job | 10 | manual |
| 5 | No human reaction after a hit | 45 of 47 anime clips | manual |
| 6 | No opponent with a design, an aim or a threat | 17 of 17 battle jobs | auto + manual |
| 7 | Two men are both "he"; the witness (the reader) is absent from the battle | 31 open on a bare pronoun; reader in 1 of 40 battle jobs | auto + manual |
| 8 | Two or more camera moves in a clip, or shake as decoration | 20 (+28 with pasted shake) | auto |
| 9 | Continuity left to "keep the exact art style… of the start image" | 47 | auto |
| 10 | No screen direction | 59 | auto |
| 11 | No end image or hold to cut on | 70 | auto |
| 12 | No sound idea anywhere in the job | 89 | auto |
| 13 | Re-rolls with nothing changed and nothing logged | 25 exact repeats | auto |
| 14 | No pilot and no rough-cut gate before the bulk order | 31 jobs ordered between 04:21 and 04:24 | manual |
| 15 | Over 900 characters for a clip of 5 s or less | 24 | auto |
| 16 | Long prohibition lists | 34 | auto |
| 17 | Staging repaired in video after the fact (room, clothes, relight) | 22 edit jobs, 10 on one shot | auto + manual |
| 18 | Text-to-video with no start frame | 4 | auto (not his main fault) |

Fairness: three takes of one prompt is normal practice. The fault is ordering three takes of every shot at
once, before any shot was judged in a cut, with no criterion written down.

## 2. What the history says

- The older work is better directed per clip than the newest. The December 4 ad shots give one subject, one
  camera move, timed beats and a change from first frame to last. Their weakness is weight (faults 15, 16).
- The anime batch dropped those habits: 25 shots written as a one-line action plus a shared effects
  sentence, ordered within 45 minutes.
- No document sits between the idea and the prompts: no beat sheet, no story rules, no opponent, no still
  cut, no edit list.
- The frame of a reader and a commander is a good one, and the clips almost never put the two in relation.
- The ending image (the one whole sword) was written three ways and never chosen.
- Entry 57 is the best-directed prompt in the file: one subject, one camera rule, a sound idea and the face
  rule solved by framing ("shown only from the knees down … the tip of a long straight steel sword dragging
  along the parquet … with a metallic scraping sound").

## 3. Five prompts

### 3.1 Entry 31 (Kling 4.5, 3 s, run four times unchanged): the hit

> "His sword hits the shield and the blade SNAPS in two, shards explode toward the camera, shockwave ring
> in the dust. Powerful anime action: impact frames with a white flash, smear frames, hard camera shake…"

**Problem.** Only the effect is in the shot. No wind-up, nobody behind the shield, no line of attack, no
cost, nothing after it. Seven events in 3 s. Four identical takes in one minute, so nothing was learned.

**Director decides first.** Which of the nine this is (the first: it teaches what a break is). The viewer
must learn "the swords will not survive this wall". The biggest thing is the blade at the iron boss. It needs a
shot before (the raised blade, a gap) and a shot after (the stump held a beat too long). Flash and shake
belong to the edit.

**Rewrite (shot 7 of the director's plan, contact close, 4 s generated for about 13 frames used).**

```
<STYLE LOCK>
SPACE: Close on the domed iron boss of a large oval wooden shield at the right of the frame, seen from
behind and beside a swordsman's right forearm; only his bare hand and forearm are in frame at the top left. Low sun at the
upper right, shadows fall to the lower left.
0-1s: CLOSE SHOT. A straight sword comes down from the top left and meets the iron boss at the centre of
the frame; amber sparks jump from the boss.
1-2s: CLOSE SHOT. The blade snaps in the middle; the upper half spins up and leaves through the top edge,
the lower half stays in his hand. The shield is driven down a hand's width.
2-4s: CLOSE SHOT. The bare hand holds the short jagged stump still above the boss; a few sparks fall; dust
drifts left to right. Ends on the stump held still.
Constant fast pace until the snap, then still. No slow motion.
Locked camera.
Exactly one sword. The blade stays rigid until it snaps. No face, nothing above the forearm in frame.
Sound: a sharp steel crack, a low iron thud from the shield, two small pieces of metal landing on hard earth.
No music, no dialogue.
<LEAVE OUT>
```

Take criteria written before ordering: the snap is readable in one frame; one blade; forearm and bare hand
intact; boss stays at the centre height. One change per retry, logged.

### 3.2 Entry 2 (Kling 4.5, 3 s): the reaction buried under effects

> "He looks up in awe as glowing shards fly past his face, his hair whips in the wind. Powerful anime
> action: impact frames with a white flash, smear frames, hard camera shake…"

**Problem.** The one quiet shot of the batch got the hit stack. A reaction works by contrast. It does not
say what he looks at or where it is, so the eyes have no target. (He is the reader, so his face may be
shown.)

**Director decides first.** Which event he reacts to (the ninth break) and where it happened on screen
(upper right), so his eyes go there. It is a nearly still close-up used for 0.5–1 s, straight after the
break. One change from first frame to last: a flinch that becomes a steady look.

**Rewrite.**

```
<STYLE LOCK>
CLOSE-UP of the young man from the start frame, low in the frame-left, looking up toward the upper right
of the frame. Dusk light on his face from the upper right.
0-1s: He flinches: eyes narrow, shoulders rise, one hand comes halfway up. Three small glowing shards
cross the top right corner, far from his face.
1-3s: He lowers the hand slowly and keeps looking up at the same point; his eyes widen and stay open; his
breath is visible in the chest; hair and hood move in the wind. Ends on the steady upward look.
Slow, held pace. No slow motion effect.
Locked camera.
His face, hair and hoodie stay exactly as in the start frame.
Sound: wind, one long breath out, a far ring of steel fading. No music, no dialogue.
<LEAVE OUT>
```

### 3.3 Entry 13 (Kling 4.5, 5 s): the aftermath that is only a view

> "Slow dolly along the nine broken swords in the sand, dust drifting, torn banners fluttering in the wind."

**Problem.** It is a picture with a move, and no job. Nine pieces in a dolly cannot be counted, so the count
(the point of the story) is lost exactly where it should pay off. No end image. No sound.

**Director decides first.** This is the counter: the viewer must be able to count. So a locked ground-level
frame of a row, the same layout as the opening shot of nine whole swords, now nine broken, with the one
whole blade small beyond them. The opening framing returns with one thing changed.

**Rewrite (shot 37 of the director's plan).**

```
<STYLE LOCK>
SPACE: Ground-level view along a row of nine broken straight swords standing in hard red-brown earth among stubble, the row running
from the lower left into depth at the upper right, the same framing as the opening shot. Far beyond the
row, small, the warrior stands with his back to the camera. <IDENTITY>
0-2s: WIDE GROUND SHOT. Dust thins and pale warm light spreads across the stubble from the upper right; the
shadows of the nine broken blades grow sharp.
2-5s: WIDE GROUND SHOT. The small figure lowers one broad whole sword to his right side and stands still;
his cloak moves. Ends on the row of nine and the one whole blade, all still.
Slow, calm pace.
Locked camera.
Exactly nine broken swords in the row, none whole. The figure stays small and far; no face.
Sound: wind dropping, cloth, one long clean ring of steel fading. No music, no dialogue.
<LEAVE OUT>
```

### 3.4 Entry 77 (magi_2, 10 s, start and end frame; variants 71, 76): one shot, three jobs

> "One continuous shot, no cuts. 0–2 s: the camera dives down into the open book… 2–6 s: a high aerial
> glide forward over the backs of about three thousand… 6–10 s: the camera drops to rider height and
> settles behind the commander…"

**Problem.** A portal effect, an establishing shot of 3,000 against 100,000 and the hero's introduction are
three beats with three different viewer questions, and aerial-to-rider height is two camera moves. Three
variants with shuffled wording suggest the shot was the trouble, not the words.

**Director decides first.** One job per shot: "we are inside the book" (the dive, 2 s), "they are hopelessly
outnumbered" (felt from the ground, behind the small force, with the large one filling the horizon), "this
is the man to watch" (his back, large, the line beyond him). The odds are felt more from behind the few
than from the air. The middle shot is rewritten here; the other two are their own clips.

**Rewrite (the odds; start frame: ground level behind the last rank).**

```
Realistic historical film, 24mm, deep focus, low sun ahead, dust haze.
SPACE: The camera is at shoulder height behind the last rank of a small force of Arab riders and foot
soldiers, all seen from behind as rim-lit silhouettes. They face away from the camera toward the horizon.
0-3s: WIDE SHOT. The camera rises slowly from shoulder height to just above the turbans and spear points.
As it rises, a far larger army comes into view ahead, filling the plain from the left edge to the right
edge up to the horizon.
3-5s: WIDE SHOT. The camera stops. The small force stands still; one horse shifts; spear points sway. Ends
on the held wide: few in front, the horizon full.
One slow rise, then locked. One continuous shot, no cuts.
Every figure near the camera is seen from behind. No banners with writing.
Sound: wind, leather, a horse breathing, a very large crowd far away. No music, no dialogue.
No text, no logos, no blood.
```

### 3.5 Entry 56 (Happy Wan video edit, 5 s, flagged; variants 51, 55, 60): the story beat hidden in a repair

> "Replace the whole room with the bright white premium apartment… Also change the man's clothes… In the
> last second, as he turns to the right and reaches out his hand, a tall 7th-century Arab warrior steps into
> the frame…"

**Problem.** The warrior's arrival is the turn of the scene and it is a clause at the end of a clean-up job,
with one second of screen time. Room and wardrobe are being fixed after the footage exists. Three changes
in one job mean a failure has no traceable cause; two variants came back flagged.

**Director decides first.** Room and clothes are settled before the shoot, or in one separate locked edit
pass with nothing else in it. The arrival is its own shot with one job: "someone from the book is in the
room". The face rule is solved by framing, as entry 57 already did. The man's reaction is a third shot.

**Rewrite (the arrival, built on entry 57; start frame: the empty doorway and floor of the finished room).**

```
Realistic film look matching the start frame: the bright white room, oak parquet, warm light from the left.
SPACE: Low camera a hand above the floor, looking along the parquet toward the open door at the left of
the frame. Nothing above knee height is ever in frame.
0-2s: LOW SHOT. A shadow reaches across the parquet from the doorway. The tip of a long straight steel
sword enters at the left edge and drags slowly along the wood.
2-4s: LOW SHOT. Two feet in worn leather boots and the hem of a long dark cloak step into frame and stop
at the centre; the sword tip stops beside the right boot.
4-5s: LOW SHOT. Dust from the cloak settles on the clean floor. Ends on the boots and the sword tip, still.
Slow, even pace.
Locked camera.
Shown only from the knees down. Exactly one sword.
Sound: a metallic scrape on wood, two slow footsteps, cloth. No music, no dialogue.
No text, no logos.
```

### Entry 1 (Kling 4.5, 45 s, the whole film in one job): no rewrite, a different plan

Eight scenes and about 25 implied shots in one generation, with nine breaks in 17 s "each in under two
seconds", five camera positions and two slow-motion breaks, ordered after 47 short clips had failed: every
variable changed at once. The answer is not a better 45 s prompt. It is the documents that were missing:
`../plans/nine-swords-director.md` (treatment, beat sheet, shot list, critique).

## 4. The pattern

The prompts describe events and effects. A director first decides what the viewer must learn and feel, who
stands where, what came before and what comes after, and only then writes the event. The same sentence of
effects on every shot made every shot the loudest one; nine breaks became one break shown nine times.

## Lesson log (round 4 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 4, why the user's videos were weak. Across the 100 jobs in user-history.md: 77 state no
  purpose or feeling for the viewer, 28 carry one pasted effects sentence, 29 of 31 three-second clips hold
  an action plus several more events, 45 of 47 anime clips have no reaction after a hit, 17 of 17 battle
  jobs have no opponent with a design or aim, 70 have no end image, 89 no sound idea, 25 are exact repeats
  with nothing logged, and 31 clips were ordered within three minutes with no pilot and no cut. Do: no
  prompt before a treatment, beat sheet and shot list exist; no bulk order before a still cut and a pilot.
  Source: research/round4-ai-directors.md Part B; director/user-prompts-critique.md. Status: verified
  (counted here; the regex-based counts are rough at the edges).
