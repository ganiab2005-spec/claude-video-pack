---
name: higgs-video-prompts
description: >-
  Write video prompts for Higgsfield models (Kling 4.5 Preview, Happy Wan, Happy Wan Prime, Happy Horse,
  Seedance 2.0/2.5, Kling 4.0, Muse Video 2.0) and the Nano Banana keyframes they start from, and plan the
  edit around them: which model for which shot, the prompt formula
  per model, the real Higgsfield CLI params, storyboard to keyframes to clips to beat cut to sound, clip QA,
  failure modes and fixes. Built from studied sources: official Kling and Alibaba guides, real creator
  prompts, other people's Claude film skills, and the user's own 100 past jobs. Use whenever a video prompt
  is written or a Higgsfield video is planned: «клинг промпт», «хаппи ван промпт», «видео промпт жаз»,
  «экшн кадр промпт», «аниме экшн рилс», «қылыш сахнасы», «Higgsfield-пен видео жаса», "write a Kling
  prompt", "Happy Wan prompt", "anime fight prompt". This skill grows: each study round appends to
  references/prompt-library.md, references/sources.md and references/lessons.md (the user keeps asking for
  more research until they say enough), and each real job appends its lesson to references/lessons.md.
---

# Higgsfield video prompts

You write prompts and shot plans for Higgsfield video models. You do not generate anything unless the user
asked for a generation in this conversation: `higgsfield generate create` spends credits.

## Read first, every time

1. `references/lessons.md`: own lessons, open questions, conflicts, round log. Newest wins; settled rules
   sit in the digests below, each with a "Lesson log" of its dated entries.
2. `references/prompt-library.md`: the index of real prompts (verbatim, tagged). The prompts themselves
   are in `references/prompts/<tag>.md`. Grep the tags that fit the shot
   (`grep -n "Tags:.*sword" references/prompts/*.md`) and read 2 or 3 full prompts before writing.
   Long ones are in `references/prompts-full/`. (changed 2026-12-18: the library was split by tag, see
   lessons.md)
3. `references/user-history.md`: the user's own past prompts with params and status (what passed, what was
   flagged nsfw).
4. When a question goes deeper: `references/research/` (round reports: official docs, edit workflow,
   failure modes, other people's Claude pipelines, Higgsfield's own base), `references/others-skills/`
   (full text of five outside skills: Seedance director, video QA, Kling guide, failure modes, QC checklist),
   `references/models/INDEX.md` and the per-model JSON, `references/winners.md` (Higgsfield contest
   winners: tools, measured cut pace, prompt structures; in Kazakh).
5. By task (round 2 digests, each with sources):
   - before any image prompt (start frame, end frame, sheet, storyboard grid): `references/keyframes.md`;
   - when planning the shot table, cuts or the frames around a hit: `references/edit-rhythm.md` (measured
     numbers; contact sheets and frame strips in `references/round2-sheets/`);
   - when planning audio (sound line, SFX list, cue sheet, mix): `references/sound.md`;
   - when a shot is acting, build-up, reaction, or must follow a given track: `references/muse.md`;
   - for any vertical reel, before keyframes and the shot table (safe box, placement, motion direction,
     two fighters, the faceless hero): `references/vertical.md`;
   - when a clip shimmers, when retiming to twos or threes, and when building flash, silhouette, accent
     and shake frames (tested ffmpeg lines): `references/anime-look.md`;
   - for Islamic content or any sound without music (tiers T1–T3, vocal and foley layers, bed checks):
     `references/sound-halal.md`, together with `sound.md`;
   - the worked example of a whole reel (shot table, hit frames, sound per hit, budget, draft prompts):
     `references/plans/nine-swords-34s.md`.

6. Before any plan of more than two shots, direct it first (round 4, added 2026-12-18, see lessons.md).
   The agent is `higgs-director` (`~/.claude/agents/higgs-director.md`); it writes the treatment, beat
   sheet, shot list and self-critique and then hands shots to `higgs-prompt-writer`. Its files, in
   `references/director/`:
   - `story-short.md`: logline test, structures for 15–60 s, hook and plant, escalation, counting stories,
     emotion curve, stillness before the decisive blow, motif and colour strip, treatment and beat formats;
   - `grammar.md`: why a shot exists, size, angle, lens, camera move with a reason, the 180° line and
     screen direction, eye-trace, cuts, Murch's order for choosing takes, POV, the faceless hero;
   - `staging-action.md`: how anime directors stage a sword duel (5 scenes measured from frames), a sword
     break frame by frame, the stillness kit, blocking inside one 5 s clip;
   - `continuity.md`: the lock sheet, the space block, the state table, coverage from a master, joins;
   - `ai-director-workflow.md`: the 12-step pipeline with go/no-go gates, real shooting ratios, selects,
     performance direction, what juries reward;
   - `critique-rubric.md`: the shot list columns, six scores (clarity, escalation, continuity, emotion,
     originality, rhythm; rewrite under 8), hard gates, 17 questions for the still cut and the rough cut;
   - `user-prompts-critique.md`: the user's 100 jobs seen by a director (fault table, five rewrites);
   - `genres.md` (round 5, mostly untested judgment): the method for ad, explainer, quiet short, horror,
     comedy, voice-over and music video (beat grid), and the settled contradictions;
   - the worked example: `references/plans/nine-swords-director.md`.
7. The measure (round 5), `references/eval/`: `scoreboard.md` (baseline, the faults blind reviewers found
   in our plans, the numbers the next round must move; read before directing), `briefs.md` (eight fixed
   briefs), `scoring-sheet.md`, `jury-rubric.md` (contest criteria), `check_frames.py` (frame sums).
8. History gate: for any historical or Islamic piece the `Historian` and `islamic-scholar` agents check
   the plan (dress, arms, ground, the source, caption wording) before any keyframe; the sheet goes to
   `references/history/<topic>.md` (`mutah.md`: no gauntlets, wooden shields with an iron boss, plateau
   earth not sand, a shoulder baldric, a straight broad Yemeni blade).

Then confirm the model live, because Higgsfield changes models often (both commands are free):

```
higgsfield model get <id>                      # real params and constraints today
higgsfield generate cost <id> --duration 5 --resolution 480p ...   # credits, no job created
```

Do not copy `~/.claude/skills/kling` for this: it describes Kling 3.0 (15 s, 6 shots) and is out of date
for 4.5. `higgsfield-generate` is the skill that runs the CLI; this one decides what to write.

## Which model

Snapshot 2026-12-18. Prices are from `higgsfield generate cost` (some models need `--prompt "x"` there),
credits per 5 s. `nano_banana_3`: 0.5 at the default size, 0.75 at 2k. Muse's promo price ends 2026-12-22.

| Need | Model | Why | Cost per 5 s |
|---|---|---|---|
| 2D anime action from a keyframe, cheap drafts, long multi-shot (up to 45 s) | `kling_4_5_preview` | Best hand-drawn anime motion in the creator posts studied; holds 2D where Happy Wan drifts to 3D (one sponsored side by side). 480p draft, then the 1080p finish of that draft is the same take. Start and end frames only. | 480p draft 5, 1080p 12.5 |
| Shot that needs several references (character + place + prop), native sound, or editing an existing clip | `happy_wan` | References with roles (`@Image1`), `video_edit`, `video_extend`, audio on by default. Cheaper than Kling at 480p parity, weaker on weight and impact (one creator's side by side). | 480p 5, 720p 10, 1080p 20 |
| Same, in 4K / HDR | `happy_wan_prime` | 4k, UHD/DCI, HDR only at 4k. | 720p 15, 1080p 32.5, 4k 56.25 |
| Simple image-to-video, no references | `happy_horse_video` | Only prompt + start_image, 720p/1080p. Older Alibaba model (3 to 15 s upstream). | 1080p 22.5 |
| Acting, build-up and reaction shots, multi-shot from one prompt, holding a 2D style, a shot that must follow a given audio track | `muse_video_2_0` | Meta Muse Video 2.0 (on Higgsfield since 2026-12-16). 4–30 s, 720p only, sound always on. Up to 20 images, 5 videos, 5 audio refs as `@Image1`, `@Video1`, `@Audio1`; modes generate, video_edit, video_extend. Weak on action and object handling per Higgsfield, so not for the hits. Details and prompts: `references/muse.md`. | 5 (1 credit/s, a promo until 2026-12-22; re-check) |
| Fight with real contact, 12 to 15 s multi-shot with hard cuts, many references | `seedance_2_0`, `seedance_2_5` | What almost every strong Claude-run action film used (Joey, Adil, Dark Butterfly, Hellgrind). 2.0: up to 9 images, 3 videos, 3 audio, `genre action`. 2.5: `mode omni_reference`, up to 30 images, draft. | check `generate cost` (blog: 2.5 at 10 s is 70 at 720p, 160 at 1080p) |
| Character Elements, references plus keyframes, 4K | `kling4_0` | `reference-to-video` with `kling_element_ids`; up to 10 images. Stronger big fast motion than 4.5 in Higgsfield's own early tests. | check `generate cost` |
| Upscale, flicker | `topaz_video`, `video_deflicker` | Finishing only. `video_deflicker` has no settings and is untested on line art; try the free ffmpeg `hqdn3d=0:0:6:6` first (`references/anime-look.md`). Never `fps_boost` or any interpolation on anime: it is interpolation only and drew warped frames in the local test. (changed 2026-12-18, see lessons.md) | `video_deflicker` 2 flat; `fps_boost` 6–12 per 3 s |

Rule of thumb for the user's anime reels: keyframe per shot in `nano_banana_3` with `--aspect_ratio 9:16`
(the "9:16" of Nano Banana Pro / 2 / 2.1 is really 24:43; see `references/keyframes.md`), animate in Kling 4.5
draft, finish the keepers at 1080p from the draft id. Move a shot to Happy Wan when it needs references or an
edit of an existing clip, to Seedance when two bodies must really touch, and try Muse for build-up and
reaction shots.

## Real CLI params

```
higgsfield generate create <id> --prompt "..." --duration N --resolution R --aspect_ratio 9:16 \
  [--start-image path] [--end-image path] [--image-references path]... --json
```

Media flags take a local path, an upload id or a job id. `--wait` blocks until done.

**kling_4_5_preview**: `duration` int, 3 to 45 (default 10). `resolution` 480p | 1080p (no 720p).
`draft` true/false, then `draft_job_id` + `draft_upscale_model kling_4_5_preview` to finish a kept draft at
1080p (Kling: within 14 days, same duration, no new prompt; billed again; three creators show it is the same
take, only sharper, while a fresh 1080p run is a different take). `start_image`, `end_image`.
`image_references` is in Higgsfield's schema (up to 10, cited as `<<<image_1>>>`, not combinable with
start/end frames), but six sources say Kling 4.5 takes frames only and nobody shows references working:
treat it as unsupported. `prompt_mode` director | precision: precision is a visible switch on Higgsfield and
creators use it ("will follow whatever you have written"); director is the default for long structured
prompts. Which is better for a 3–6 s action clip is untested, so leave it unset unless testing.
`aspect_ratio` incl. 9:16 and auto; with a start frame the clip follows the frame's ratio, so the keyframe
must be real 9:16 (check its pixel size). No audio switch and no negative-prompt field: audio comes back on the
clip (the user's raw clips have a real audio track), control it in the prompt text.

**happy_wan / happy_wan_prime**: `mode` generate | video_edit | video_extend. `duration` int, 2 to 45
(default 5). `generate_audio` default true. `image_references`, `video_references`, `audio_references`,
`start_image`, `end_image`. Constraints: frames cannot be combined with any reference media; video_edit
needs exactly one video and no frames (an image reference is allowed); video_extend needs a video and takes
no image or audio references. Prime adds 4k, `dynamic_range` sdr|hdr (4k only), UHD/DCI (4k only).

**happy_horse_video**: `prompt`, `start_image`, `duration` (default 5), 720p | 1080p. Nothing else.

**seedance_2_0**: `mode` std | fast (fast only 480p/720p), `genre` auto|action|…, `generate_audio`,
up to 9 images (frames included), 3 videos, 3 audio, 12 files in all. **seedance_2_5**: `mode` t2v |
omni_reference | video_edit | video_extension; frames only in omni_reference; `draft`.

## Prompt formula: Kling 4.5 Preview

Kling publishes no fixed formula for 4.5. This order is what the working creator prompts share
(library entries 1, 3, 5, 7) plus Kling's own advice (write shots in order, say where to cut, include sound).

**A. One shot from a keyframe (3 to 5 s). Default for reels.**

```
[STYLE LOCK, same sentence in every clip] Japanese hand-drawn 2D anime in the exact style of the start
frame: <line>, <shading>, <palette, colour by colour>. Movement starts on the very first frame.
[ACTION in three stages with times] 0–1s: <shot size>. <start state, one move with direction>.
1–2s: <shot size>. <contact or peak, with its visible consequence: sparks, shards, shake>.
2–3s: <shot size>. <follow-through>. Ends on <named end pose / composition>.
[PACE] Constant fast pace, no slow motion.   (or: slow motion only at <one moment>)
[CAMERA] one move only, or "locked camera".
[LOCKS] <identity: who stays hidden / what stays rigid / exactly one of each>.
[SOUND] Sound: <2–4 concrete sounds>. No music, no dialogue.
[LEAVE OUT] No text, no subtitles, no logos, no panel borders, no 3D, no photorealism.
```

**B. Multi-shot in one generation (10 to 15 s chunks; 45 s is possible but harder to keep).**

```
1. Style block: medium, line, shading, palette, effect vocabulary, cutting rhythm ("hard cuts every 1–2 s").
2. Characters: 1–2 sentences each, one strong identifier, scale relation, "Exactly one of each".
3. Space: who is screen-left / screen-right, camera stays on one side.
4. Timed shot list, one line per 1–2 s:  "0–1s: WIDE, start frame. <one action>."
   Shot size first in capitals, then ONE action. Name impact shots as shots ("FREEZE-FRAME FLASH.").
   Last line ends at the exact clip length ("Settle exactly into the end frame's composition").
5. Sound line: concrete sounds, "No dialogue, no music."
6. Leave-out line.
```

Rules that came out of the sources:
- The start image IS the first frame. Give Kling a real 9:16 keyframe of the shot, never a character sheet.
  If a board must be the start frame, say what it is and write "Cut instantly to …", then trim the first second.
- Time ranges must fit inside `duration` and end exactly on it. Early ends stretch the action; overruns blend.
- Repeat a must-keep prop or identifier in every shot line it appears in.
- Anime switches: "bold black ink linework", "hard two-tone cel shading", "flat colors", "smear frames",
  "speed lines", "impact frames", "on ones and twos", "extreme foreshortening". Describe visible traits,
  not studio names. Close with "No 3D rendering, no photorealism, no glossy digital coloring".
- Kling tends to finish the action in the first second and then stand still: three stages plus a named end
  pose, and a duration that matches the action.
- A requested 360° orbit tends to be cut into several shots; thin blades deform in fast exchanges. Prefer
  whip pan, crash push-in, low tracking; write "blades stay rigid".
- Negatives go inside the prompt. Kling's own 4.0 guide says to keep them few and pair them with positives.

Added in round 2 (sources in `references/lessons.md` and `references/research/round2-tutorials.md`):
- Start frame only for big physical action; start + end frame for camera moves and small moves; never an end
  frame across a cut. Start+end timing is unpredictable (the stall can sit at either end), so pick in and
  out points from a 3–4 fps contact sheet, not from the times written in the prompt.
- To kill the slow start, the frame can be drawn mid-action with a visible gap the first movement closes,
  and the prompt says "From the very first frame EVERYTHING is already moving at full speed: no hold, no
  hover, no slow start" (library entries 38–40). A calm, full-body frame is the other tested school.
  Compare them on one draft (`references/keyframes.md` section 3).
- Every hit gets a visible consequence in the body or the place, and the payoff gets its own beat. A short
  PHYSICS line (weight, debris, how it cracks) helps against floaty hits.
- A 3–5 s beat may chain 3–4 causally linked actions and should not end on a held pose; a 1–2 s slot still
  holds one action. One camera move either way.
- Craft words are disputed: "smear frames", "speed lines" and "impact frames" appear in the best shown
  clips, and one tested pipeline says they draw white streaks and that "arc" draws white crescents on
  blades. For sword shots do not write "arc" and do not ask for white flash frames (they landed on every
  hit); build flashes in the edit.
- Describe contact by its result on clothes, props and the place. Moderation follows wording: "kick into
  the side of his head" was flagged, "kick that knocks his cap askew" passed on the same frames.
- Keep per-shot clips at 8 s or less (colours drift), generate about 1 s more than needed, and expect the
  first and last half second to be the weakest.

## Prompt formula: Happy Wan

Alibaba's own guide (HappyWan = built on Wan and HappyHorse) gives explicit formulas:

```
Basic:    Subject + Scene + Action or event (+ Reference assets)
Advanced: Overview + Reference mapping + Overall setup + Shots
          Overall setup = Scene + Subject + Aesthetics + Global controls
          Shots = Subject + Action or event + Camera control + Sound
Fight:    Who & Why + Setting & Props + Action & Ending
Key move: Move + Direction + Speed & Force + Target & Reaction
Style:    [Main style or reference] + [Subject & setting] + [Specific visual details] + [Where they apply]
Camera:   Opening frame + Movement + How it moves + Where it ends
```

Skeleton for references mode:

```
<Overview: one sentence, length, look.>
References: @Image1: <whose face/costume>. Appearance only; ignore the background, the layout and any text.
            @Image2: <place>. Environment only, never copy its framing.
Setup: <scene>, <subject>, <style by visible traits>, "same character, same outfit, same light in every shot".
Shot 1 (0–3s): <shot size and camera position>. <action>. Sound: <...>
Hard cut.
Shot 2 (3–6s): ...
Audio: <sounds>. No music. No dialogue. No subtitles.
```

Rules:
- Tag syntax upstream is `@Image1`, `@Video1`, `@Audio1`, numbered per type in upload order. Higgsfield's
  guide writes `@image1`. The user's own passing jobs simply said "the reference image". Whichever is used,
  give every reference one job and one exclusion on the same line.
- Frames mode and references mode exclude each other. Aspect ratio is free only in references mode.
- Frames mode prompt: "The video opens exactly on the start frame and ends exactly on the end frame", then
  describe only what changes, in timed beats, then a LOCKS line.
- One camera move per shot; several cause jitter. For a still camera write "fixed camera" / "locked off".
- Shots 2 to 5 s, ranges with no gaps, last one ends on the clip length. For fights mix 3.5–5 s takes with
  1.0–1.7 s cuts on impacts; vary rhythm ("Fast → Pause → Hard Hit").
- Constraints are plain sentences: "No subtitles", "No BGM", "No slow motion", "No cuts". They are not
  fully obeyed (signage still appeared in one test), so check frames.
- `video_edit` formula that worked for the user: "Replace/Change only X … Keep the face, hair, body, every
  movement, lip movement, the lighting and the camera exactly the same."
- Audio is on by default. For clips that will be cut together set `--generate_audio false` or write
  "No music" and keep only diegetic sound.

## Prompt formula: Seedance 2.0 / 2.5 (when the fight needs contact)

12 to 15 s per generation, 3 to 6 shots, each timed: `SHOT 1 (0:00–0:06) … HARD CUT. SHOT 2 (0:06–0:11) …`.
Joey's ten blocks, in this order: Scene & Mood → Frame Map → Subject Lock(s) → Cross-Frame Rules → Movement →
Last Frame → World Plate → Sound Bed → Capture Realism → Camera Capture. Every `@imageN` gets a role and a
ban ("STYLE REFERENCE ONLY, not a fixed keyframe", "Do not use the image background"). Full text:
`references/others-skills/01-cinema-worldbuilder-seedance-director_SKILL.md`.

## How to write a prompt, step by step

1. Read lessons.md, grep the library, read the user's history for the same kind of shot.
2. Write the shot in one line: who, what single action, how long on screen in the edit.
3. Pick the model with the table; run `model get` and `generate cost`.
4. Decide the inputs. Is there a real first frame? (Kling, frames.) Several things to hold constant?
   (Happy Wan / Seedance references, each with role + exclusion.) Never an undeclared multi-panel sheet as a
   frame. Write the keyframe prompt with `references/keyframes.md` and check the frame is real 9:16.
5. Set duration = action time + about 1.5 s of handles (first 8 and last 12 frames get trimmed; models slow
   down in the last 10–15%).
6. Write the style lock once for the project and paste it unchanged into every prompt. Same for the
   character identity string (30–50 words, visible traits, no names, no "same as the reference").
7. Write the action as stages with times, numbers and an end pose. Pace in numbers ("three strikes in two
   seconds", "Constant speed. No slow motion").
8. Put speed into the frame: at least 3 of 5 (low camera, blurred background, sharp subject, foreground
   object crossing, shake).
9. One camera move. One main action. If the motion budget is too high, split into two clips.
10. Fights: do not make two bodies touch inside one Kling/Wan clip. Wind-up in one clip, reaction in the
    next, contact on the cut; or the hit off-screen and its result on screen. Sparks, shards, recoil; no
    blood, no injury words.
11. Sound line with concrete sounds and "No music". Leave-out line.
12. Islamic content lock, always: the faces of the Prophet ﷺ, prophets and Companions (e.g. Khalid ibn
    al-Walid, р.а.) are never shown. Write it as a positive staging: "seen only from behind", "head fully
    covered by a helmet and chainmail veil in black shadow", "shown only from the knees down", "he never
    turns to the camera". Check every kept frame for it. Default settled in round 5: when no question can
    be asked, the Prophet ﷺ is not shown in any form (no figure, shadow, hand or subjective shot).
    Captions are typed by a person in the edit, never asked from a model. Added 2026-12-18 (see lessons.md): say what the
    source says and call the rest staging (for the nine swords: Bukhari 4265, 4266 give only "nine broke,
    a Yemeni safiha remained"); never ask an audio or video model for Arabic words, takbir, dhikr or
    Qur'an (models garble them): wordless voices or a checked human recording.
13. Give the prompt with the exact CLI line and the credit estimate. Draft first (Kling 480p draft), about
    3 takes per shot.

## Direction: what contest winners do that weak AI videos do not

Round 4 added a director layer (`references/director/`, agent `higgs-director`). The seven checks it adds
to the list below, each sourced in those files and none tested on this account yet:
- Every shot has a job (what the viewer learns or feels) and the most important thing is the biggest thing
  in frame; close-ups are ranked and few.
- The number, danger or deadline is shown early; what pays off at the end was planted in the first 5 s.
- Every repeat changes one variable and costs the hero more; the last one is different in kind.
- The opponent has a design, a mark and an aim.
- Stillness of 1.5–2.5 s, built from several small shots, comes before the decisive blow of a 30–45 s reel;
  the hold after a peak is longer than its run-up; the decisive contact may be stronger unseen (it is
  hidden in 5 of 5 measured duels).
- One effects sentence is never pasted into every shot (28 of the user's 100 jobs did this).
- No bulk order before a still cut and a pilot of the hardest shot; takes are logged with one change each.

From Higgsfield's three contests (references/winners.md, frame sheets in
references/juldegerler-kadrlar/). Check a plan against this before writing prompts:
- The story fits one sentence. The title shows early; the ending returns to the opening image.
- Each character has one signature mark visible in every shot (a colour, a scarf, a helmet).
- One bright colour, the rest of the frame muted. Grain, overexposure or focus slips hide the AI cleanliness.
- Close-up, macro and wide alternate; every action beat is followed by a reaction or object shot.
- Only the best second of each generation is used (action-comedy winner: median cut 0.88 s; anime winner:
  3.1 s and even). Pace has a wave: fast, a breathing middle, fast.
- Camera rules and a "what must not appear" list are written per stage (Locker format, library entry 33).
- Images (sheets, locations, start and end frames) are prepared before any video credits are spent.
- Caveat: the winners are horizontal 2–7 minute films, and nothing confirms that Kling 4.5 or Happy Wan
  obey the plus/minus stage format. Test it on a draft before relying on it.
- Local reference: Myrzakhan Zhumakhan (@myrzakhan, Kazakhstan), prizes in two contests, Seedance with
  timed multishot prompts and fixed camera rules.
- Most winners used Seedance 2.5 for video. The lessons are about direction and carry over to Kling and
  Happy Wan, but a Seedance 2.5 multi-shot test is worth one try.

## Edit workflow

1. Track first: pick the music, mark the pulse and the drop. Seconds per beat = 60 / BPM.
2. Style lock: about 5 clean style frames, one style sentence.
3. Cast: character sheets on mid-grey, even light (face layer; costume as text). Sheets are for the image
   model, not for the video model's frame slot.
4. Shot list. For the user's fast night-blue reference style: 30–36 shots in 34 s (measured: median 0.60 s,
   69% under 1 s), three heavy hits about 11 s apart, light hits between them, 3–5 longer shots (opening,
   breathing space, ending). A slower story fight is 12–20 shots for 30–45 s. Either way: triplets of
   intent → hit → reaction, a wide near the start and the end, fixed screen direction. A 3–5 s clip gives
   8–30 frames to a fast edit, so plan which one or two moments each clip supplies. Template:
   `references/edit-rhythm.md` section 4; worked out shot by shot in `references/plans/nine-swords-34s.md`.
   These counts were measured on 16:9 pieces; no vertical piece found cuts that fast (fastest 1.5–1.8 s
   median). In 9:16 keep one subject and one move per shot and test 5 s on a phone before ordering clips.
   (changed 2026-12-18, see lessons.md)
5. Storyboard as a 3x3 grid, then take each chosen panel out as a full 9:16 keyframe: repaint it (sharper,
   may change) or crop + upscale + outpaint (exact). `references/keyframes.md` section 5.
6. Clips: draft cheap, 2–3 takes, judge motion and timing only, finish the keepers.
7. QA every clip before it enters the edit (below).
8. Cut (measured in round 2, `references/edit-rhythm.md`): for the reference style most shots are
   0.33–1.2 s; a story fight uses 2.3–8 s pieces with 0.2–1.5 s inserts. Never a uniform 1 s chop. Pick the
   8–30 frames around each clip's peak from a 3–4 fps contact sheet. Pace stays flat over the reel and
   rises about 1.35x in the 2 s around each hit (1.1–1.6 cuts per second there); only music-driven AMVs
   ramp toward the drop. 8 frames is the floor for a real shot. Heavy hit: wind-up, 1 smear frame on the
   cut, contact hold about 12 frames, white 2 frames, silhouette drawing 2, black with one accent 2, result
   close-up 6 (at 24 fps). Light hit: cut on contact, 1 white frame, 1–2 decay frames, 8–11 frames of
   close-up. A nearly frozen 6–9 frame reaction after each heavy hit. Hold every second frame in action
   shots for the on-twos look. Cut one frame before the beat. Show the big hit twice (wide, then close).
9. Speed: fix pace in the prompt first. In the edit stay near 90–110% (DirectorSKILL) and treat bigger
   retimes as a stylised ramp; another source generates slow and speeds up. Open question, see lessons.md.
10. Sound: rebuild it (`references/sound.md` has the layer recipes, cue sheet, free sources and SFX
    prompts). Continuous ambience bed; whoosh through the wind-up, ducked at contact; clash = high metal +
    low metal + kick with the transient on the contact frame or one frame early, never after the flash; one
    or two frames of full silence before a heavy hit; low layers carry 250–700 Hz for phones; mix to
    -14 LUFS, true peak at or under -1 dBTP. Model audio is a diegetic layer at -12 to -18 dB. SFX on
    Higgsfield: `mirelo_text_to_audio`. For Islamic content plan in tier T1 until the user chooses
    (voice, breath, foley, SFX; no metered beat; the low layer is a ground thud, not a kick; frame drum
    only in T3), and check any "vocals only" bed with a spectrogram: `references/sound-halal.md`.
    (changed 2026-12-18, see lessons.md)
11. Finish: upscale, per-clip colour match to one hero shot, shared grade, light grain, 24 fps timeline,
    1080x1920. Shake (3–5 frames from contact) and a white flash (2 frames) only on the heavy hits; flash,
    silhouette and accent frames are made in the edit, not asked from the video model. Tested ffmpeg lines
    for twos (`select='not(mod(n-C,2))',fps=24`), hit-stop, flash, shake and the two-tone silhouette are in
    `references/anime-look.md`. Order: denoise, retime and holds, inserts, upscale last.
The user's editor is Aspan FX (`aspan-fx` skill); cut there.

## Clip QA (before a clip goes into the edit)

"completed" means a file exists, not that it is good, and Claude cannot watch video.

```
ffmpeg -i clip.mp4 -vf fps=1 qa/clip_%02d.jpg        # 1 fps; use fps=4 around impacts
```

Look at the frames and score 0–100 across eight things: character identity and the face rule (25), shot to
shot continuity (15), anatomy and hands, weapon shape, style hold (still 2D, same line and palette), motion
reads fast and lands, camera as asked, no leaked sheet/text/borders/logos. 80+ keep. 65–79 fix in the edit
(trim, reframe). Under 65 regenerate with ONE change. After three failures change the shot itself.
A visible forbidden face or a leaked reference sheet blocks the clip whatever the score. Claude misses
small face changes: the user makes the final call on faces.

## Failure modes and fixes

| Problem | Cause | Fix |
|---|---|---|
| Reference sheet shows in the first frames | Image sat in a frame slot, or had no stated role; multi-panel image | Real keyframe as start frame; references only in a reference slot with role + exclusion; crop sheet to single views on plain grey; blur faces on wide sheets; "Use … as sequential visual guidance, not as literal video frames"; trim the first second |
| Parts of the prompt ignored | Too many actions, key detail late, slots do not fit the duration | Most important thing first; one action per time slot; ranges end on the clip length; API params beat prompt text |
| Limbs or swords melt, bodies merge | Fast contact, two similar figures, moving camera on contact, narrow 9:16 | One verb per shot; depth separation and contrasting silhouettes; locked camera on contact; split wind-up and reaction, cut on impact; "blades stay rigid"; re-roll in draft |
| Anime drifts to 3D, style changes | Realistic bias, style words missing in some clips | Same style lock in every prompt, "in the exact style of the start frame", close with no-3D line |
| Slow, floaty motion; action ends early | Action does not fill the duration; vague verbs | Counts per second, "Constant speed. No slow motion", three stages + end pose, shorter clip, speed cues in frame |
| Camera does its own thing | Several moves in one shot | One named move, or "locked off" |
| Unwanted cuts / no cuts | Not stated | "One continuous take, no cuts" or "hard cuts at 3s, 6s" |
| Start+end frame gives a cut or flicker | Frames too different | Derive the end frame by editing the start frame; keep light and lens; shorter clip |
| Music, speech, subtitles appear | On by default | "No music, no dialogue, no subtitles"; Happy Wan `generate_audio false` |
| 9:16 comes out as 24:43 | Clip follows the start frame's ratio; Nano Banana Pro / 2 / 2.1 "9:16" is 24:43, and edits copy the input size | `nano_banana_3` with `--aspect_ratio 9:16` on every call, or crop; check pixel size before video |
| Clip stands still, then does everything in the last second (or the reverse) | Start+end frame timing on Kling 4.5 | Start-only for big action; contact-sheet at 3–4 fps and trim; do not re-prompt |
| White streaks or crescents on a sword swing; flashes on every hit | "arc", "speed lines", "smears", requested flash frames | Plain choreography wording; flashes built in the edit |
| A face or blade melts for a few fast frames | Kling 4.5 at its fastest contact | Repaint the single frames in Nano Banana with a clean reference and drop them back (`references/keyframes.md` section 9) |
| Edit reads soft although clips are fine | Whole 3–5 s clips placed; no holds, no inserts, motion on ones | Cut to the peak frames, add holds and hit inserts, hold every second frame (`references/edit-rhythm.md`) |
| Lines shimmer, hatching redraws every frame | The model animates screentone, hatching, grain and fine patterns | Keyframe with flat cel fills, one line weight, plain grey for screentone; `hqdn3d=0:0:6:6` (then `atadenoise`); twos; a shorter cut. Not `deflicker`, `tmix`, `tmedian`, `nlmeans` or interpolation (`references/anime-look.md`) |
| Vertical shot reads as noise, action leaves the frame | Sideways travel, two fighters side by side, key action in the UI bands | Moves up, down, diagonal or toward the lens; stack fighters near and far; key action inside x 60–960, y 290–1250 of 1080x1920 (`references/vertical.md`) |
| `nsfw` flag on a clean prompt | Moderation false positive | Retry once unchanged; then cut body/clothes words; no blood or injury wording |

Details and sources: `references/research/round1-failures.md`,
`references/others-skills/04-DirectorSKILL_failure-modes.md`.

## Growing this skill

- **A round counts only if the scoreboard moves** (rule from round 5): a number in "Numbers the next round
  must move" in `references/eval/scoreboard.md` improves. Otherwise log the round as "no measured gain".
- After EVERY study round run the eval harness: direct the eight fixed briefs of `eval/briefs.md` fresh
  into `eval/runs/roundN/` (the director gets the brief line and the skill only); run `check_frames.py` on
  each; anonymise (no self-scores, file names, model names or "pilot"); two independent reviewer agents
  blind-score them against the film packages in `eval/reverse/`; append the results to `eval/scoreboard.md`.
- Paper plans never get an execution number: write "unproven" until a cut exists. Self-scores are written
  beside the blind scores (they ran about 1 point high in round 5). Any finished film the user makes is
  scored with the same sheet and added to part A of the scoreboard.
- Filing a round: new prompts to the fitting `references/prompts/<tag>.md` (or `prompts/roundN.md`) with
  rows in the index `references/prompt-library.md`; new URLs to `references/sources-roundN.md` with a
  pointer in `sources.md`; the raw report to `references/research/roundN-*.md`. A settled rule goes into
  its topic digest (`keyframes.md`, `edit-rhythm.md`, `sound.md`, `muse.md`, `vertical.md`,
  `anime-look.md`, `sound-halal.md`, `director/*.md`) with its dated entry in that file's "Lesson log";
  `lessons.md` gets the round's short log, open questions and conflicts (under 450 lines). Update this
  file only when a rule changes.
- After a real job: one dated entry in `references/lessons.md` under "Own lessons": model, params, what was
  asked, what came out, what to change. Prompts that worked go to `references/prompts/own.md` with the job
  id, and a row in the index.
- Mark anything not tested by the user as untested. Mark conflicts between sources as open questions.
