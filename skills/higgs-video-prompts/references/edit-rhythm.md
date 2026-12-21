# Edit rhythm of anime action, measured (round 2, 2026-12-18)

Read this when planning cuts, the shot table, or the frames around a hit. Digest of
`research/round2-edit-rhythm.md` (method, per-edit tables, video URLs, limits). 14 pieces were measured on
local 720p copies with ffmpeg + numpy: the user's reference reel, 5 hand-made anime fights, 4 AI clips and
4 fast AMV edits. Frame patterns come from about 1 s strips per piece read by eye, so the sample is small.

Limits to keep in mind: every piece is 16:9, the user's reference included (1016x576), so nothing here is
specific to 9:16. Shot counts move with the detection threshold (read counts as ±15%, medians as ±0.15 s).
A beat lock was measurable in one piece only.
Lines marked E n were added in round 5 from `research/round5-essays-primary.md` (essays read from transcript).

## 1. The numbers

| piece | fps | shots / length | median shot | under 1 s | cuts/s average → 2 s around a clash | white flashes (frames each) |
|---|---|---|---|---|---|---|
| **user's reference** | 30 | 36 / 34.3 s | 0.60 s | 69% | 1.02 → 1.38 | 3: 2, 3, 2 |
| Demon Slayer, Tanjiro vs Rui | 24 | 56 / 44.5 s | 0.60 s | 71% | 1.24 → 1.62 | 6: 1–4 |
| JJK 0 black flash | 24 | 16 / 18.9 s | 1.00 s | 50% | 0.79 → 1.20 | 5: 1–4 |
| One Piece, Zoro vs King | 24 | 64 / 87.9 s | 0.88 s | 55% | 0.72 → 1.21 | 6: mostly 1 |
| Samurai Champloo ep 1 | 24 | 43 / 102.9 s | 1.88 s | 33% | 0.41 → 1.30 | none on hits |
| Sword of the Stranger duel | 24 | 58 / 172 s | 1.65 s | 31% | 0.33 → 1.08 | 2: 1, 4 |
| Kling 4.5, 45 s one-prompt fight | 24 | 34 / 45 s | 1.02 s | 29% | 0.73 → 1.67 | 0 (2-frame b/w impact frames) |
| Sora 2 fight | 30 | 19 / 15.1 s | 0.73 s | 74% | 1.19 → 1.25 | 2: 4, 2 |
| Kling 4.5 Naruto (weak) | 24 | 12 / 42.7 s | 2.42 s | 33% | 0.26 → 0.25 | 1 |
| Seedance katana (weak) | 24 | 4 / 15 s | 2.65 s | 25% | 0.20 → 1.00 | 0 |
| "DEMONS" Demon Slayer edit | 60 | 47 / 45 s | 0.60 s | 74% | 1.02 → 1.69 | 3: 50–67 ms |
| Zoro "king of hell" edit | 30 | 22 / 57.2 s | 2.03 s | 23% | 0.37 → 0.88 | 2: 1 |
| Rengoku "Nightmare" edit | 30 | 25 / 29.4 s | 0.67 s | 64% | 0.82 → 0.86 | 1 (4 black) |
| Chainsaw Man phonk short | 30 | 70 / 48.2 s | 0.62 s | 86% | 1.43 → 1.62 | 1 (7 black) |

## 2. Rules for the user's style (from the reference reel)

1. **Shot length.** Median 0.60 s (14 frames at 24 fps, 18 at 30). A third of the shots are under 0.5 s,
   69% under 1 s, only 4 are over 2 s. Working range 0.33–1.2 s, plus 3–5 longer shots of 1.5–4 s for the
   opening, a breathing space and the ending. Plan **30–36 shots for 34 s**.
2. **Pace is flat, speed is local.** Shots by thirds: 13 / 11 / 12. The cut rate rises about 1.35x in the
   2 s around a clash (1.02 → 1.38 cuts/s). Hand-made anime sits at 1.1–1.6 cuts/s around every clash,
   whatever its average.
3. **Three heavy hits**, at 16%, 48% and 81% of the length (5.6, 16.3, 27.9 s), about 11 s apart. They
   carry the only white flashes in the reel.
4. **White flash:** 2–3 frames at 30 fps (67–100 ms; 2 frames at 24), pure white. In hand-made anime it is
   1 frame in half the cases, otherwise 1 frame plus 2–3 frames of decay.
5. **Impact frames:** right after the white, monochrome silhouette drawings, each held 2–3 frames at 30
   (2 at 24), 6–9 frames in all (5–7 at 24), with one colour accent kept (the orange eye). Hand-made anime
   uses 1 frame per drawing and strings 5–30 of them on a big hit (S E16: 18 in one Nakamura sequence).
6. **Holds.** 15 holds of 4–16 frames in 34 s (4.4 per 10 s), median 8 frames at 30 (0.27 s). After a
   heavy hit the reaction close-up is nearly frozen for 7–9 frames. An edit with no holds reads soft.
7. **On twos.** In the reference 38% of frames sit in 2-frame holds and 26% change every frame. Kling 4.5
   output changes 78% of frames every frame, Seedance 97%, which reads smoother and slower.
8. **Shot sizes around a hit:** wide pose → white and silhouette insert → close smear → wide aftermath;
   or close contact → insert → close result → extreme close. A close-up never follows a close-up of the
   same subject without an insert or a size jump.
9. **Opening and ending:** one wide for 1.13 s with two lightning strobes; a calm stretch of about 4 s near
   the end (the longest in the reel), then two 0.5 s shots as a button. In the AMVs the opening shot is
   0.9–3.6 s and is the longest or second longest of the first third.
10. **Sound against picture:** in the reference the strongest transient is 2 frames (30 fps) before the
    contact frame and 4–5 before the white flash. In hand-made anime and the Kling clip it lands on the
    flash frame or up to 1 frame after. See `sound.md` for the sync rule.
11. **Beat:** where it could be measured (Rengoku edit), cuts lead the beat by 1–2 frames at 30 fps.

Other styles, for contrast: choreography duels (Champloo, Sword of the Stranger) run at a 1.65–1.9 s
median with a third of shots under 1 s and 16–22% over 4 s, and still triple their cut rate at a clash.
Music-driven AMVs ramp across the piece (median by thirds 1.87 → 0.67 → 0.45 s); the reference and
hand-made anime do not.

## 3. One heavy hit, frame by frame (reference clash 3; sheet `round2-sheets/user_ref__clash_strip_3.jpg`)

| step | at 24 fps | at 30 fps |
|---|---|---|
| Wind-up shot, ends 1 frame before contact | 8–14 fr | 10–18 fr |
| Smear frame (the cut lands here; the new shot starts on the smear) | 1 | 1 |
| Contact hold: freeze or a slow 3% push-in, debris still moving | 12 | 15 |
| White frame | 2 | 2 |
| Silhouette drawing, white on black | 2 | 2 |
| Black frame with one colour accent (the blade's glint) | 2 | 2 |
| Result close-up (the crack), nearly still | 6 | 7 |
| Cut to an extreme close or a wide aftermath | 12–20 | 15–25 |

About 1.7 s in all. Sound: whoosh through the wind-up, main transient on the first contact frame or 1
frame before it, a thinner accent on the white frame, tail under the result.

**Light hit** (Demon Slayer / Sword of the Stranger pattern), 12–16 frames at 24 fps: wind-up tail 3 frames
(last 2 held), cut on contact, 1 white frame, 1–2 decay frames, 8–11 frames of clash close-up with sparks,
cut. No silhouettes, no hold. The flash sits on the cut. The cut lands on contact only when a white frame
replaces the contact; with no flash, overlap 3 frames: the wide ends on contact and the close starts about
3 frames before it, because a bare cut on the contact frame does not read as a hit (S Jackie Chan essay, E1).

**Strobe opener** (reference clash 1), 13 frames at 24 / 16 at 30: still pose 4, strobe bright 2, dark 1,
bright 2, dark 1, white 2, silhouettes 2 + 2 + 3, then cut to the smear.

## 4. A 34 s reel at 24 fps (proposal built from the reference; the mapping to nine swords is ours)

Worked out shot by shot in round 3 (36 shots, hit frames, sound per hit, budget, draft prompts):
`plans/nine-swords-34s.md`. It runs 34.0 s and gives the full heavy-hit template to all three heavy hits.
For 9:16 see `vertical.md`: every number in this file was measured on 16:9 pieces.

| time | block | shots | lengths (s) |
|---|---|---|---|
| 0.0–1.1 | Opening wide, strobe light | 1 | 1.1 |
| 1.1–5.4 | Setup: threat, hero from behind, details | 7 | 1.2, 0.5, 0.8, 0.7, 0.5, 0.4, 0.2 |
| 5.4–6.0 | Heavy hit 1 (sword 1 breaks) | insert | 0.6 |
| 6.0–10.1 | Aftermath wide, light breaks 2–3 | 3 | 1.8, 1.4, 0.9 |
| 10.1–16.3 | Light breaks 4, ends on a 2.5 s wind-up | 5 | 0.6, 1.5, 0.9, 0.6, 2.5 |
| 16.3–16.5 | Heavy hit 2 (sword 5) | insert | 0.2 |
| 16.5–20.3 | Reaction held 9 frames, whip tilt, breathing space | 4 | 0.5, 0.3, 1.2, 1.7 |
| 20.3–27.4 | Run-up, light breaks 6–8 | 10 | 0.5, 0.4, 0.6, 1.1, 0.6, 1.5, 1.2, 0.6, 0.4, 0.4 |
| 27.4–28.4 | Heavy hit 3 (sword 9), full template | 2 + insert | 0.5 hold, 0.2 insert, 0.25 result |
| 28.4–29.2 | Result details | 2 | 0.6, 0.2 |
| 29.2–33.3 | Calm resolution | 2 | 2.0, 2.1 |
| 33.3–34.3 | Button | 2 | 0.5, 0.5 |

38 pieces with inserts, median about 0.6 s, three white flashes, about 20 frames of silhouette inserts.

## 5. What this means for the clips

- A 3–5 s generation gives **8–30 frames** to the edit. Fixed trims (8 head, 12 tail) are not enough: pull
  frames at 3–4 fps, find the peak, cut around it. One clip can feed two pieces (wind-up, then its result
  after an insert).
- So a 34 s reel needs about 25–30 usable moments, not 30 separate generations. Order fewer, better clips
  and plan which two moments each gives.
- White frames, silhouette frames and the black frame with one accent are made in the edit: a white solid;
  the contact frame thresholded to two tones and inverted; a black solid with a masked glint. Or three
  silhouette stills per heavy hit from the image model. Do not ask the video model for flashes: on Kling
  4.5 a requested flash landed on every hit and had to be cut out (D2, `manga-to-anime` skill).
- For the on-twos look, hold every second frame inside action shots (12 new images per second on a 24 fps
  timeline). Never interpolate.
- Put a nearly frozen 6–9 frame reaction after each heavy hit.
- Shake: 3–5 frames from the contact frame, about 4–5% of frame width (detector figure, not checked by eye).
- 8 frames by default for a readable shot; 6 for an insert of one simple object on a plain ground (S Kon
  essay, E4: drawn inserts of 6 and 10 frames read, 1-frame shots are subliminal); 4-frame pieces exist only
  as flash or impact inserts.
- A flash-cut run stays under about 1 s and is followed by a 1–3 s result shot (M round 5 films; the weak
  reel ran 12 s at 0.33 s per shot and 26–34% of its shots did not read at real speed:
  `director/critique-rubric.md` section 7).
- When cutting fastest, keep the point of interest centred (S Fury Road essay, E19).
- End a block on a still image and cut straight into motion to reset the rhythm (S Kurosawa essay, E2).
- For a run of quick inserts pull the music down and let one hard sound mark each cut; an entrance into
  frame or an exit from it is an event and gets its own sound (S Edgar Wright essay, E7).
- Cut to music: the grid, the fraction and which frame carries the cut and the accent are in
  `director/genres.md` section 9.

## 6. The other tested shape (do not ignore it)

A real Kling 4.5 pipeline run (16:9 story fight, `manga-to-anime` skill, D2 in the library) found that "an
edit chopped into 1 s pieces everywhere was rejected as choppy": fight pieces of 2.3–8 s carried most of the
time, with inserts of 0.2–1.5 s, 10–16 cuts in 30–45 s, cut on the impact or 0–5 frames before it, and no
speed ramps or flashes. That is the choreography-duel shape. The user's reference is the other shape.
What both share: long and very short pieces are mixed, and a hit is never a uniform 1 s chop.

## 7. Sheets (in `round2-sheets/`, 2000 px wide copies)

Contact sheets, one per piece: `<slug>__contact_sheet.jpg` for user_ref, ds_tanjiro_rui, jjk0_blackflash,
zoro_king, champloo_ep1, sots_final_duel, ai_kling45_45s, ai_sora2_fight, ai_kling45_naruto,
ai_seedance_katana, amv_demons_ds, amv_zoro_koh, amv_rengoku_nightmare, amv_csm_phonk.

Clash strips (every frame of about 1 s, labelled with frame number, time, cut / white / black marks):
- `user_ref__clash_strip_1.jpg` strobe, white, silhouettes, smear; `_2` landing, silhouette, speed-line
  frame, held mask; `_3` the heavy-hit template above.
- `ds_tanjiro_rui__clash_strip_1.jpg` flash on the cut; `_2` three flashes in 1.4 s.
- `jjk0_blackflash__clash_strip_1.jpg` 30 single-frame impact drawings.
- `zoro_king__clash_strip_2.jpg` 18-frame impact sequence.
- `sots_final_duel__clash_strip_1.jpg` insert, close, cut on contact into a white bloom, wide.
- `ai_kling45_45s__clash_strip_1.jpg` Kling drew a 2-frame impact insert inside one generation.
- `amv_csm_phonk__clash_strip_1.jpg` six cuts in 1.3 s; `amv_demons_ds__clash_strip_1.jpg` inverted-colour frames.
- Also: `champloo_ep1__clash_strip_1/2`, `zoro_king__clash_strip_1`, `sots_final_duel__clash_strip_2`,
  `ai_kling45_45s__clash_strip_2`, `ai_sora2_fight__clash_strip_1`, and four not opened by anyone
  (ai_kling45_naruto, ai_seedance_katana, amv_zoro_koh, amv_rengoku_nightmare).

Full-size originals, `events.json`, `beat.json` and the scripts are in the session scratchpad
(`/private/tmp/claude-501/s/111939899491/scratchpad/round2/edits/` and `round2/tools/`), which a reboot can clear.

## Lesson log (round 2 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 2, the reference reel. 36 shots in 34.3 s, median 0.60 s, 69% under 1 s; flat pace by
  thirds with about 1.35x the cut rate around each clash; three heavy hits about 11 s apart, each with
  2–3 white frames then 6–9 frames of silhouette drawings; 15 holds of 4–16 frames; motion on twos.
  The reference file is 16:9 (1016x576), not vertical.
- 2026-12-18, round 2, clips. A 3–5 s generation gives 8–30 frames to this kind of edit. Kling moves on
  ones (78% of frames change), the reference on twos. Flash, silhouette and accent frames are built in the
  edit, not asked from the video model.
