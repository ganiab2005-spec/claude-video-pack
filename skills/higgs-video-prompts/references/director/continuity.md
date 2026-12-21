# Continuity across AI generations (round 4, 2026-12-18)

Contents: 0 How to read · 1 The model has no memory · 2 The lock sheet · 3 Space block (GEO) · 4 State
table · 5 Light and palette · 6 Coverage from a master · 7 Joins · 8 Checks on a contact sheet

## 0. How to read

Digest of `../research/round4-ai-directors.md` section A3 (`[D§A3]`, 77 sources there) plus film grammar
from `grammar.md`. **S** stated by a source, **J** our judgment. Most source pages were read as summaries;
ITOKIRI's DIRECTOR.md and thread were read as raw text. Untested on the user's account. Keyframe craft
stays in `../keyframes.md`.

## 1. The model has no memory

Anything that is not on the start frame or in the text is invented again in every take (S ITOKIRI).
So continuity is a set of sentences pasted word for word, plus a state line rewritten per shot. "Keep the
exact art style and character design of the start image" is not a continuity plan: it was the only
continuity line in 47 of the user's 100 jobs [D§B1 fault 9].

## 2. The lock sheet (written once per project, before any prompt)

| Lock | What is fixed | Where it goes |
|---|---|---|
| Style | one sentence: line, shading, palette colour by colour | pasted unchanged into every prompt (already a skill rule) |
| Identity | 30–50 words of visible traits per character, incl. the face rule as staging | pasted unchanged; shortening it is a named mistake (S Hellgrind) |
| Signature mark | one mark per character visible in every shot | in the identity string |
| Opponent | a design, a mark, an aim; with no enemy, whatever resists the want (`genres.md` section 1) | its own identity string; give both sides loud features or the plainer one drifts (S vendor) |
| Prop | count and shape ("exactly one sword, one straight blade"), which hand, which hip | per shot; a sword-only sheet for the image model (S Kurono Sora) |
| Space | section 3 | pasted into every shot of the scene |
| Light | where the sun is, where shadows fall, hard or soft; if the light changes by plan, one line per state | pasted; changing light or lens mid-scene without a plan is a named mistake (S Higgsfield blog) |
| Lens feel | one per scene unless the shot list says otherwise | in the camera line |
| Story rules | 5–9 lines that are always true and can be checked on a contact sheet | pasted; checked on every take (S ITOKIRI) |
| Sound world | bed, what is never there (music, speech) | the sound line |

## 3. Space block (GEO)

A floor plan in a few lines, sides given only as frame-left and frame-right, the camera's side, and the
line it never crosses; restate who stands where after each cut (S Hellgrind). Template:

```
SPACE: A flat dry plateau at dusk: pale cut stubble and red-brown dusty earth with scattered limestone,
low bare hills far off. The warrior is frame-left with his back to the camera and faces up-right
into depth. The shield line is frame-right, <N> steps from him. The sun is low at the upper right behind
the shield line; all shadows fall toward the lower left. The camera stays behind his right side and never
moves in front of him.
```

Vendor fight start frame for two fighters: both in one frame, level side view, one at each edge about two
body lengths apart, a landmark that stays visible (S, vendor). In 9:16 stack them near and far instead
(`../vertical.md`).

## 4. State table

One row per beat, written by the director; the prompt writer copies the row's state into each prompt
(S: rewrite wounds, torn cloth, what is in which hand, in every prompt).

| Beat | In his hand | Counter (whole / broken) | Enemy distance | Dust | Sun / sky | Cloak, armour |
|---|---|---|---|---|---|---|

Those are the sword columns. The general form, used by all eight round 5 plans (J): state · shots · the
key object (where, whole or changed) · the counter · the opponent's state (distance, trace, level) ·
light (source and where shadows fall) · the place (weather, dust, what has been added or removed) · the
hero's body and clothes. Keep only the columns that change, and name them for the piece (B3: snow on it,
frost; B6: which dome is lit; B7: suit, light).

One asset per story state (clean, dusty, torn) instead of a "but now he is…" note (S PJ Ace). For the
image model: one keyframe per state of the place.

## 5. Light and palette

- One light direction per state, stated as where shadows fall. Check it on every keyframe before video.
  Most scenes have one state. A planned change (a day passing, lights dying, sunrise at the climax) is a
  column in the state table with one keyframe per state; it happens on a cut or as a dissolve in the edit,
  and a change inside one generated shot needs a named test and a fallback. (J, round 5 plans B3, B6;
  `genres.md` 10.2)
- Separate hero and background by value in every frame (S Jackie Chan; M Samurai Jack).
- The colour strip from the treatment gives each block its swatch; the keyframe prompt of each shot names
  its swatch's dominant colour and accent (J).
- About 90% of the look is baked into the stills; the final grade only unifies; grain on top
  (S Gossip Goblin). Match each clip to one hero shot (already in the skill).

## 6. Coverage from a master

- Wide first: make the wide keyframe of a scene, then derive the medium and close keyframes from it by
  editing or re-rendering a crop ("preserve composition, framing, angle, grade and placement; do not redraw
  or stylise", optionally "only alter: …") (S PJ Ace, Jack).
- Two-pass: animate the wide, screenshot its best frames, use them as start frames for close coverage
  (S Nexus, Hellgrind).
- Grids: three working directors moved from 3x3 to 2x2 because crops upscale more reliably (S). The skill's
  step 5 still says 3x3; open, see lessons.md round 4.
- To land a new shot on an approved one, give the approved shot's first frame as the end frame (S ITOKIRI).
  This is an end frame inside one shot, not across a cut, so it does not break the skill's "never an end
  frame across a cut" rule (J).
- A repeated layout (the same camera position used again) is cheap continuity: one keyframe, several
  moments (S Hosoda's same-position habit; M Champloo's pier wide).
- A sheet as Kling's start frame with "not part of the film, hold about 6 frames, hard cut, panels are
  design only" worked for ITOKIRI (S) and leaked for the user (own lesson). Conflict, open: one pilot.

## 7. Joins

- Trim the first and last half second of every clip; look at the last frame before and the first frame
  after every join (S ITOKIRI, Hellgrind).
- Drop each shot into the timeline before generating the next; light shifts only show there (S Hellgrind).
- Carry the line of action across the cut: debris goes up, the next shot starts looking up (S sakuga
  analysis; `grammar.md` section 6 eye-trace).
- Paint-out fix: keep a good frame, paint the wrong element flat white, use it as the start frame and say
  the white is a mask (S Capel). Untested here.
- Do not regenerate what is approved; only shots marked in review are redone (S ITOKIRI).

## 8. Checks on a contact sheet (per take, before it enters the cut)

1. Face rule and every story rule.
2. Screen side and direction of travel.
3. Prop count, hand and hip.
4. The state row: counter, enemy distance, dust (or the piece's own columns).
5. Shadow direction for the shot's light state.
6. The signature mark is visible.
7. Point of interest at the planned height at the first and last used frame.

A take that fails 1 is blocked. Fails on 2–7 are weighed with Murch's order (`grammar.md` section 7): a
flipped screen side costs more than a strap on the wrong shoulder.
