# Director's shot list and self-critique rubric (round 4, 2026-12-18)

Contents: 0 How to read · 1 Shot list columns · 2 The rubric (six scores) · 3 Hard gates · 4 The pass:
how to run it · 5 Checklist of 17 questions · 6 What a paper score can and cannot say · 7 What the strong
films measure · Lesson log

## 0. How to read

The columns and questions come from `../research/round4-director-craft.md` section 9 (`[C§9]`) and the
gates from `../research/round4-ai-directors.md`. The six-score rubric and its anchors are **our own
judgment (J)**: no source publishes this rubric. Published contest rubrics are in
`ai-director-workflow.md` section 6. The wording was made genre-neutral in round 5; "hit", "blow" and
"pays" are read through the translation table in `genres.md` section 1.

## 1. Shot list columns

Two tables, same row numbers. Table A is what the prompt writer builds from; table B is why the shot exists.

**A. Picture**

| # | in (s / frame; bar.beat with music) | length | beat | size · angle · lens feel | camera (locked, or ONE move + its reason) | blocking: who is where, ONE action, end pose | screen direction · point of interest (% from top) | state (from the state table) | transition in → out | sound cue | source (generation / still / edit) |

**B. Purpose**

| # | job: viewer learns or feels (one clause) | viewer feels (1 word, 1–5) | biggest thing in frame | link from the previous shot (but / therefore) | expects / doubts | POV (objective, aligned, subjective) | plant · payoff · device | cutaway that covers it |

With a voice-over or captions, table A gets two more columns: voice line, on-screen text (typed by a person
in the edit, never asked from a model).

Row rules (a row that breaks one is rewritten before scoring):
- one action and one camera move per row;
- every hit (or proof, clue, sign, try, accent: whatever the genre's hit is) has a row for its result or
  reaction;
- the same size does not appear three times running, unless the repeat is a named device;
- the job clause is not repeated by another row;
- a close-up row names what it is ranked against (the close-up budget, `grammar.md` section 1).
- every row fed by the same generated clip shares that clip's set-up (size, angle, camera); a second
  set-up is a second clip or a named crop of the finish (added 2026-12-20: VITAMAN plan, one locked clip
  was asked for a close over the sleeper and a medium on the thief; the prompt writer caught it);
- for every clip, frames used in the edit + 20 (8 head, 12 tail trims) ≤ duration × 24 (added
  2026-12-20: a 4 s start+end clip was asked for 88 used frames).

## 2. The rubric: six scores, 0–10

| Score | Question | 4 looks like | 8 looks like | 10 looks like |
|---|---|---|---|---|
| Clarity | With sound off, would a stranger say who wants what, what stands in the way, and what happened? (Voice-led pieces and captions: `genres.md` 10.3, 10.8) | nice shots, the count, the claim or the goal is never shown | want, obstacle, number or claim, and outcome are each the biggest thing in some shot; geography set in the first 3 s and restored after bursts | every shot's job can be said in one clause and none repeats |
| Escalation | Does each repeat change a variable and cost more, with a valley before the peak? | the same event again and again, louder | every instance differs in one named variable; a cost ladder is visible, on the hero or, where the hero cannot suffer, on what surrounds it; the climax is the highest point | the last instance is different in kind, and the pattern taught the viewer to feel that |
| Continuity | Could two shots be mistaken for different films? | "same style as the start image" | lock sheet, space block, state table, one light direction per state, one screen direction; every cut has a planned eye position | plus coverage derived from masters and a repeated layout as anchor |
| Emotion | Is there a planned feeling per beat, carried by something on screen? | effects stand in for feeling | a curve with a valley and an after-hold longer than any shot of its run-up; at least three shots where a body, a hand or an object carries the feeling; a reaction or visible result after each peak | the ending image changes the meaning of the opening one |
| Originality | Is there one idea a viewer has not seen in this exact form? | the model's default look and a montage of events | one device that belongs to this story (a counter, a withheld contact, a sound motif) | the device is the story: remove it and the piece falls apart |
| Rhythm | Do lengths follow the content: shorter into peaks, longer after, a breather of real length? | uniform lengths | lengths per `../edit-rhythm.md` (or the beat grid, or the recorded voice), stillness before the decisive moment sized to the reel, one accelerating phrase | plus sound and picture peaks planned on the same frames |

Score each with one sentence of evidence that names shot numbers. A score with no shot number is not a score.

## 3. Hard gates (pass, fail, or n/a with the reason written; no score rescues a fail)

1. Islamic lock: no face of the Prophet ﷺ, prophets or Companions in any row; what the source says is
   separated from staging; no Arabic words asked from a model; sound tier stated. Default when the user
   cannot be asked: the Prophet ﷺ is not shown in any form (`genres.md` section 2). n/a only when the piece
   has no religious content.
2. No blood, no body struck.
3. Every row has one action and one camera move.
4. Nothing in the plan needs a model feature the skill marks as unsupported or untested without a test
   being named.
5. No generation is ordered by the plan itself.
6. Brief compliance: every must-have and every ban in the brief is a story rule, and each is checked row by
   row ("the child is never shown: pass in all 17 rows"). (J, round 5)
7. Accuracy or claims: in an explainer every stated fact is checked against a named source; in an ad every
   claim is listed with the test that supports it, and the logo and product come from the user's files
   (`genres.md` sections 3–4). n/a for fiction with no claim. (J, round 5)

## 4. The pass

1. Score the six lines. Write the evidence.
2. For every line under 8: name the one or two rows that cause it and rewrite those rows (not the whole
   plan).
3. Re-score only the lines that were touched. Two rewrite passes at most. If a line is still under 8, stop
   and tell the user which line, why, and what would fix it (often a decision only they can make).
4. Record the scores before and after in the plan file. Do not round up.

## 5. Checklist (run on the still cut, then on the rough cut)

1. Sound off: can the story be followed? Eyes closed: does the sound alone make sense? (S [C§9.3]; a
   voice-led piece is read twice, `genres.md` 10.3)
2. Per shot: what does the viewer know or feel now that they did not before? (S)
3. Who is doing what, with which, to whom, in every shot? (S Mackendrick)
4. Would the piece miss this shot? Is it kept only because it was hard to make? (S)
5. Is the most important thing the biggest thing in frame? (S Hitchcock)
6. Does "but" or "therefore" join each pair of beats? (S)
7. How many close-ups, and did each earn it? (S Fincher)
8. Where is the eye at each cut, and is the next point of interest there? (S Fury Road, Murch)
9. Does the hero keep his screen side and direction? (S)
10. Is every camera move following something? (S)
11. Is the hit seen, or was it lost on the cut? (S)
12. Is the hero separated from background and opponents by value? (S)
13. Is the hold after each peak longer than any single shot of its run-up? (S; M in three duels. Not after
    a music drop: `genres.md` 10.1)
14. Is the highest point the climax, with a valley before it? (S)
15. Is everything planted paid, and everything paid planted? (S)
16. Seen by someone who knows nothing: what impression does each shot leave, including unintended ones? (S)
17. Among takes: emotion, then story, then rhythm, then the rest; the face rule above all. (S Murch; the
    last clause is the skill's rule)

## 6. What a paper score can and cannot say

A paper score says the plan is coherent. It does not say the model will draw it, that 0.6 s shots read on a
phone, or that the feeling lands. Those are found at the still cut (step 6), the pilot (step 7) and the
rough cut (step 9) of `ai-director-workflow.md`. Write "paper score, untested" beside every score until a
cut exists.

## 7. What the strong films measure (M, round 5)

Eleven finished films were scored by three independent jurors (`../eval/films/*.A.md`, `.B.md`, `.C.md`):
nine strong, two weak (`halid_v4`, `kling45_45s_v2`). Jurors differ by a few points on the same film; one
gave `kling45_45s_v2` 72% on the first line.

| Measure | Strong films | Weak films | Target for a plan and for a cut |
|---|---|---|---|
| Shots with a single nameable job | 71–92% | 38–61% | 80% or more |
| Hits followed by a face or a visible result | 75–100% | 43–71%; no face reaction at all in one | 85% or more |
| Shots that do not read at real speed | a few per film | 26–34% | 5% or less |
| Where the defects fall | on the world (props, setting); the hero's identity holds | on the hero and on the selling frame | hero-identity defects: 0 |
| Sound before a peak | drops 10–40 dB | a flat wall | a drop of 10 dB or more before each peak |
| Flash-cut runs | under about 1 s, then a 1–3 s result shot | 12 s at 0.33 s per shot | under 1 s, then a result shot |
| The hero visibly pays | yes | not seen | at least one row where the cost is on screen |

On paper the first two lines are counted from table B (the job clause, the result row); the rest are checked
at the still cut and the rough cut. Outside action, "hit" and "pays" follow `genres.md` section 1.

## Lesson log (round 4 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 4, a shot's job. Each row of the shot list states what the viewer learns or feels, the
  biggest thing in frame, and what the viewer expects and doubts; two rows with the same job means one
  goes. Do: use the two-table shot list of director/critique-rubric.md section 1. Source: Mackendrick's
  handouts, Hitchcock's rule, Fincher on close-ups (research/round4-director-craft.md S13, S14, S10, S2).
  Status: claimed.
