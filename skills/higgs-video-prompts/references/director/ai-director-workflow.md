# How AI-film directors work: pipeline and gates (round 4, 2026-12-18)

Contents: 0 How to read · 1 The closest model: ITOKIRI · 2 Pipeline with gates · 3 Shooting ratio and
budget · 4 Selects · 5 Directing performance · 6 What juries reward · 7 Beginner mistakes · 8 Conflicts
with the skill · Lesson log

## 0. How to read

Digest of `../research/round4-ai-directors.md` (`[D§n]`, 77 sources, status per source there).
**S** stated by a source, **J** our judgment. Vendor pages are rules of thumb. Nothing was tested on the
user's account, and no generation was run.

## 1. The closest model: ITOKIRI

A 4.5-minute hand-drawn action anime made in Kling on Higgsfield in 2 days: 244 takes for 17 used pieces,
24 reference sheets, 15 prompts, with a published DIRECTOR.md (S, read as raw text). Its order of work:
script, story rules, designs (about 8 options each), sheets, a pilot, three takes of every scene, a rough
cut of the whole film, notes, pickups. Picture was approved on cut 3 after 133 takes. The director reviews
a film, not a clip.

## 2. Pipeline with gates

Nothing after gate 5 is ordered until gates 1–5 pass. Steps 1–4 cost nothing; 5–6 cost image credits only.

| # | Step | Document | No-go if |
|---|---|---|---|
| 1 | Idea | logline + the one feeling at the end | it needs "and then" twice; the ending image is not named |
| 2 | Rules | story rules, 5–9 lines | a rule cannot be checked on a contact sheet |
| 3 | Beats | beat sheet (`story-short.md` section 10) | a beat has no job; two beats do the same job; no valley before the climax |
| 4 | Shots | director's shot list (`critique-rubric.md` section 1) + lock sheet and state table (`continuity.md`) | the rubric scores any line under 8 after two rewrites: then say so and stop for the user |
| 5 | Look and cast | style sentence, designs, sheets (face close-up + headless body + back view; a sword sheet), opponent design, location master with states | a test still is not recognisable; stress test of about 10 stills (S Hellgrind) |
| 6 | Still cut | keyframes laid on a timeline at the planned lengths, with the sound sketch | the story does not read as stills on a phone, sound off |
| 7 | Pilot | 2–3 drafts of the hardest shot and of one quiet shot | identity, the face rule or the look fails: fix sheets and rules first |
| 8 | Takes | 3 drafts per shot, logged: version, what changed, verdict; price the batch first | more than one thing changed between tries; over 10 tries on one shot: simplify the shot (split it, drop an action, change the angle) |
| 9 | Rough cut | edit list: take, first frame, last frame, what the piece is for | finish credits go only to shots that survive this cut |
| 10 | Pickups | reaction close-ups, inserts, coverage the rough cut asks for | a shot not marked in review is being redone |
| 11 | Sound | cue sheet from the shot list's sound column; no music inside generations | not checked on a phone speaker |
| 12 | Finish | join check, per-clip match to the hero shot, grain | mute test and first-second test not done |

Sources: steps 2, 7–10 ITOKIRI; 5 Hellgrind, PJ Ace, Tao; 6 Curious Refuge, Gen:48 log (10 of 48 hours
before any final animation); 8 Hellgrind's cap of 10–15; the gate wording is J.

## 3. Shooting ratio and budget

| Project | Generated : used |
|---|---|
| Theoretically Media short | about 160 : 53 (3 : 1) |
| Curious Refuge tutorial | about 12 : 1 |
| ITOKIRI (Kling on Higgsfield) | 244 : 17 (14 : 1) |
| Kalshi ad | 300–400 : 15 (20–27 : 1) |
| Kavan, complex action shots | 20–50 : 1 |

(S.) The skill's "about 3 takes, a third kept" is the cheap end. Budget rule (J): 3 drafts per shot, the
same amount again held for pickups, and expect 10 : 1 or worse on the two hardest hits. Draft low, finish
only survivors. "One more try" is the named credit drain (S Kurono Sora): every retry states its one change.

## 4. Selects

- Reject when a story rule breaks, a design changes or the face drifts (S ITOKIRI).
- First pass judges angles and order only; acting and polish in the second pass (S Capel).
- Keep a clip that holds the one key moment you can cut away from, even if its ending goes wrong (S Jack).
- Among survivors: Murch's order (`grammar.md` section 7).
- Log every take: prompt version, the one change, verdict. 25 of the user's 100 jobs were exact repeats
  with nothing logged [D§B1 fault 13].

## 5. Directing performance

- Write behaviour with timing, not emotion words: "stops mid-stride, the grip tightens, the blade lowers"
  instead of "feels doubt" (S PJ Ace). Words like "calm" flattened acting (S ITOKIRI).
- Goal plus obstacle; a change of tactic is a visible event: a pause, a posture, a tempo (S Hellgrind).
- Shot size decides who acts: in a wide the whole body, in a close the eyes (or the hands, for a faceless
  hero) (S, J).
- In a still shot, one micro-event every 1–2 s; write stillness as held tension, because "nobody moves"
  freezes the frame (S Hellgrind).
- One held reaction close-up of 0.5–1 s after every hit (S ITOKIRI). The user's anime batch has 2 reaction
  shots in 47 clips.
- A 5 s clip fits one or two actions (S). One emotional change per clip, "starts X, becomes Y" (J; no
  source states it).
- Camera: one path, with a physical cause; positive phrasing; give beats end times (S).

## 6. What juries reward

Where weights are published, story and craft are about half and "AI technique" is one criterion of four or
five: Higgsfield Action Scene is Cinematic 25, Storytelling 25, Technical 20, Platform engagement 15, Social
engagement 15; Runway AIFF scores four criteria 1–10 (S). Jurors name story, a simple premise, sound.
Weak entries are described as loose vignettes with artifacts and thin audio (S TechCrunch on AIFF 2024).
A montage of hits is a vignette; a scene has a stake, a turn and an end (J).

## 7. Beginner mistakes (named by working directors; S)

Video before assets are locked · no logline · no storyboard · accepting the first generation · too many
actions in a short clip · the hard action in the middle of the clip instead of at its start · shortening
the descriptor · rewriting the whole prompt between tries · using the full length of a generation ·
uniform shot lengths · a slow opening · music inside generations · sound left to the end · fixing blocking
or identity after video exists · animating every board panel at once · redoing unmarked shots.

How the user's 100 jobs line up against these: the fault table in `user-prompts-critique.md`.

## 8. Conflicts with the skill (settle by one test each; see lessons.md round 4)

1. Sheet in Kling's start-frame slot: ITOKIRI yes (with a hold-and-cut rule), the user's own job leaked.
2. 3x3 grid (SKILL.md step 5) against 2x2.
3. "About 3 takes" against 12–14 : 1 on real projects.
4. Long 40–45 s blocks (ITOKIRI after its rough cut) against short single-shot clips (Capel; the skill).
5. Kling 4.5 references: history entry 1 used `reference_image`; the skill treats references as
   unsupported. Check `higgsfield model get kling_4_5_preview` before planning on either.

## Lesson log (round 4 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 4, the pipeline of working AI directors. ITOKIRI (4.5 min anime, Kling on Higgsfield,
  2 days): 244 takes for 17 used pieces, 24 sheets, a pilot, three takes of everything, a rough cut,
  picture approved on cut 3 after 133 takes. Hellgrind caps a shot at 10–15 tries and then simplifies it.
  Do: the 12 gates of director/ai-director-workflow.md; one change per retry, logged. Source: ITOKIRI
  thread and DIRECTOR.md (raw text), PJ Ace's Hellgrind summary. Status: claimed.
- 2026-12-18, round 4, performance. Behaviour with timing instead of emotion words; one held reaction
  close-up of 0.5–1 s after every hit; in a still shot one micro-event every 1–2 s. Do: write "the grip
  tightens once, then opens", not "he feels the loss". Source: PJ Ace, Hellgrind, ITOKIRI. Status: claimed.
- 2026-12-18, round 4, what juries score. Higgsfield Action Scene: Cinematic 25, Storytelling 25, Technical
  20, Platform engagement 15, Social engagement 15. Runway AIFF: four criteria 1–10, "AI techniques" is
  one. Do: plan a scene with a stake, a turn and an end, not a montage of hits. Source:
  research/round4-ai-directors.md A5. Status: claimed (the Action Scene rubric was read directly).
- 2026-12-18, round 4, paper test. The director method re-planned the nine-swords reel: 37 shots, the
  number planted in shot 1, the scabbard planted at 2.4 s, a wall that advances, sword 9 unseen after
  2.17 s of stillness, the tenth blow the only contact shown complete. Paper scores: round 3 plan 6, 6, 8,
  5, 6, 8; director's plan 8, 8, 9, 8, 8, 8 (clarity, escalation, continuity, emotion, originality,
  rhythm). Do: still cut and a pilot of shots 36 and 28 before anything else. Source:
  plans/nine-swords-director.md. Status: UNVERIFIED (paper only).
