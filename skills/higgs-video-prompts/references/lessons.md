# Lessons log (higgs-video-prompts)

Newest entries at the bottom of each section. Every entry: date, source (own job / study round), what
happened, what to do. "Own" lessons come from the user's real generations and outrank outside advice.
This file keeps the user's own lessons, open questions, unsettled conflicts and a short log per round. A
settled rule lives in its digest (`keyframes.md`, `edit-rhythm.md`, `sound.md`, `vertical.md`,
`anime-look.md`, `sound-halal.md`, `director/*.md`) with its dated entries in that file's "Lesson log";
here it leaves a one-line pointer. Keep this file under 450 lines (round 5 housekeeping, 2026-12-18:
49 entries moved word for word, nothing dropped).

## Own lessons (the user's jobs)

- 2026-12-18, own, Kling 4.5. A 45 s single prompt with two `image_references` (a character sheet and a face,
  cited as `<<<image_1>>>`, `<<<image_2>>>`) leaked the reference sheet into the first ~2.4 s of the video.
  Do: never pass a sheet without a role; give Kling a real 9:16 keyframe as `start_image`; if references are
  used, one role and one exclusion per image, single-view crops; trim the first second.
- 2026-12-18, own, CLI. `higgsfield generate create` printed a bare job id; the script's regex expected
  another shape, found nothing, and the retry created duplicate jobs (credits spent twice). Do: always pass
  `--json` and parse JSON; before any retry, list recent jobs and check whether the job already exists.
- 2026-12-18, own, price. Kling 4.5 draft 480p = 1 credit per second; 1080p = 2.5 per second. Happy Wan:
  480p 1/s, 720p 2/s, 1080p 4/s. Happy Wan Prime: 720p 3/s, 1080p 6.5/s, 4k 11.25/s. Happy Horse 1080p 4.5/s.
  (`higgsfield generate cost`, 2026-12-18.) Re-check before budgeting; Higgsfield's blog lists other numbers.
- 2026-12-18, own, Islamic rule. The face of Khalid ibn al-Walid (р.а.) is never shown. Wording that held in
  generations: "seen only from behind", "The warrior never turns around: his face stays hidden the whole
  time", "shown only from the knees down … His face and upper body are never in frame", "head fully covered
  by a helmet with a chainmail veil in deep black shadow". Check every kept frame anyway.
- 2026-12-18, own, Kling 4.5 per-shot drafts. 3–5 s clips from a start frame with a short action sentence
  plus a pasted action/style tail completed fine, but the result read weak and slow in the edit: no pace in
  numbers, no end pose, slow motion requested inside the shared tail of every clip, clips placed whole
  (3–5 s) instead of trimmed to 0.8–2.5 s. Do: the three-stage action with times and an end pose, "Constant
  fast pace, no slow motion" unless that one shot is the slow one, handles and trimming.
- 2026-12-18, own, Kling 4.5 audio. Raw Kling 4.5 clips come back with a real audio track (mean about
  -24 dB on `07_break1_v1.mp4`). There is no CLI switch to turn it off: write the sound line and "No music".
- 2026-12-18, own, start-frame ratio. Kling 4.5 jobs with a start image came back at 24:43 (464x832), the
  keyframe's own ratio. Make keyframes exactly 9:16.
- 2026-12-18, own, Happy Wan video_edit. Formula that worked for swapping the room or the clothes:
  "Replace/Change only X … Keep the man's face, hair, body shape, every movement, hand gesture and lip
  movement, the lighting on him and the camera exactly the same." With one image reference it was enough to
  say "from the reference image", no tag.
- 2026-12-18, own, moderation. The same Happy Wan prompt was flagged `nsfw` three times and passed on
  another run. Treat one flag as a false positive: retry once unchanged, then reduce clothes/body wording.
- 2026-12-18, own, Happy Wan audio. With `generate_audio true` it made the sound described in the prompt
  ("metallic scraping sound and a few small sparks … no music, no speech").
- 2026-12-18, own, usage. Last 100 video jobs: Kling 4.5 48, Magi 2 35, Happy Wan 14, Seedance 2.0 2.

- 2026-12-19, own (read-only), nano_banana_pro price with references. `higgsfield generate cost nano_banana_pro
  --resolution 2k --aspect_ratio 16:9` is 2 credits with no image and 2 with one `--image-references`
  (nano_banana_pro with one reference only; nano_banana_3 with references still unchecked). `generate cost` uploads the reference files: with four
  of them (one 5504x3072) it failed with HTTP 520 on the upload. Do: price with one small reference; do not
  loop retries on the cost call. Happy Wan 1080p 16:9 with a start image: 12/16/20 for 3/4/5 s, Prime
  19.5/26/32.5 (unchanged). In shots.json "mode": "frames" means CLI `--mode generate` plus `--start-image`.

## Study round 1 (2026-12-18)

- Kling 4.5 Preview (Kuaishou, 14 Dec 2026): 3–45 s, 480p draft or 1080p, native audio, frames only on
  Kling's own API (first frame, optional last frame). Multi-shot is driven by text only.
- `prompt_mode precision` is for allowlisted enterprise accounts per Kling; leave `prompt_mode` unset.
- Happy Wan = Alibaba HappyWan (8 Dec 2026), "built on Wan and HappyHorse"; up to 45 s, 24 fps. Happy Horse
  is a separate older Alibaba model.
- The viral Kling 4.5 anime fights are "one start frame + one long timed shot list": style block → short
  character lock → one line per 1–2 s with the shot size first → sound line with no music → leave-out line.
- Anime is held by visible traits (ink line, two-tone cel shading, flat colour, named palette) and craft
  words (smear frames, impact frames, on ones and twos), not by studio names.
- Every reference needs a written role and an exclusion; a reference without a role can become the opening
  shot. A start image is the first frame by design.
- Fights: one action and one camera move per shot; wind-up and reaction in separate clips with the contact
  on the cut; sparks and recoil instead of injury.
- Slow motion is the default failure. Pace has to be written in numbers and the clip length has to match
  the action; Kling finishes the action in the first second otherwise.
- Strong Claude-run action films used Seedance 2.0 in 12–15 s multi-shot generations, not Kling.
- Expect about a third of generated footage to survive; budget 3 takes per shot.
- Edit: action shots 0.8–2.5 s, trim 8 frames head and 12 tail, generate 1.5 s longer than needed.
- QA: 1 fps frame grabs, eight-category score, 80+ keep, under 65 regenerate with one change.
- Sound is rebuilt in the edit; prompts say NO MUSIC; a continuous ambience bed goes under the cuts.

## Open questions (not settled; test before relying on them)

- Retiming: smixs's Kling file says to generate fast action in slow motion and speed it up in post;
  DirectorSKILL says to keep speed changes within 90–110% and fix pace in the prompt. Conflict. Untested
  by the user. A cheap test: the same sword-break shot both ways at 480p draft, compare frames.
- What `image_references` really does on `kling_4_5_preview` through Higgsfield. Kling's API has only
  frames; Higgsfield's blog says no References mode; the CLI schema accepts references with
  `<<<image_N>>>`, and the user's run with them leaked the sheet.
- Which reference tag the Higgsfield CLI expects for Happy Wan (`@Image1`, `@image1`, or plain words).
  Plain words worked with one reference; untested with several.
- Whether the 1080p finish of a Kling draft reproduces the draft exactly (implied by the API, not stated).
- Whether `prompt_mode precision` works on this account (not tested; would cost credits).
- Kling 4.5 vs Seedance 2.5 vs Happy Wan on the same anime fight keyframe: no controlled comparison found.
- Line-art flicker in anime clips: no source found for a fix. (Refined 2026-12-18 by round 3: still no fix for redrawn hatching, but `hqdn3d=0:0:6:6` lowers still-area shimmer 24–29% and twos halve how often it shows; see anime-look.md.)
- Moderation of historical religious figures on these models: no source found.
- Kazakh dialogue: not in Kling's or Alibaba's language lists. Keep voice outside the model.

## Study round 1, addendum: Higgsfield contest winners (2026-12-18)

6 entries moved to `winners.md` ("Lesson log"): all 19 winners used Seedance 2.5 and budget did not decide; measured cut
pace per film; what the weak videos lack; the horizontal-film caveat; Myrzakhan Zhumakhan; Locker's stage format (entry 33).

## Study round 2 (2026-12-18)

Four strands: tutorials (19 YouTube transcripts and 5 linked prompt documents), keyframes in Nano Banana,
frame-level measurement of 14 edits, sound. Raw reports: `research/round2-tutorials.md`,
`round2-keyframes.md`, `round2-edit-rhythm.md`, `round2-sound.md`. Digests: `keyframes.md`,
`edit-rhythm.md`, `sound.md`. Reddit could not be read (login wall), so there is no Reddit evidence.
Every example found is 16:9 or 21:9; nothing was shown in 9:16. Nearly all Kling 4.5 videos from the
launch week are Higgsfield-sponsored. Nothing below was tested on the user's account.

Keyframes: 5 entries moved to `keyframes.md` ("Lesson log"): cause of the 24:43 clips and the `nano_banana_3` fix, one
  reference per viewpoint, end frames and start-only for big action, calm against mid-action start frame, 3x3 grids and the word "manga".

Kling 4.5, Happy Wan, Seedance
- 2026-12-18, round 2, draft finish. Three creators on Higgsfield show the 1080p finish of a draft is the
  same take, sharper (https://www.youtube.com/watch?v=0pHRkRB-1lE 9:51, https://www.youtube.com/watch?v=8yPAB21x54M
  2:06, https://www.youtube.com/watch?v=MNvcF_AUpfI 3:05); a fresh 1080p run is a different take. By eye
  only. Do: pick among 2–3 drafts, finish the keeper from its draft id, never re-run at 1080p.
- 2026-12-18, round 2, references on Kling 4.5. Six sources say Kling 4.5 on Higgsfield takes start and end
  frames only. Nobody shows `image_references` or `<<<image_N>>>` working on it. Do: treat them as
  unsupported; carry identity in the keyframes. The other shown route is a reference board as the start
  frame with a declared role, a hard cut off it and the first 6–9 frames trimmed (Youri; ITOKIRI). That is
  for multi-shot clips; per-shot clips use a real keyframe in every source.
- 2026-12-18, round 2, `prompt_mode`. Precision is a visible switch in the Higgsfield UI and one creator ran
  a whole video in it; another keeps director for long prompts. Round 1's "enterprise only, leave unset"
  does not hold on Higgsfield. Which is better for a 3–6 s action clip is untested by anyone.
- 2026-12-18, round 2, moderation follows wording. Same frames: "kick into the side of his head" flagged,
  "kick that knocks his cap askew" passed. Do: describe contact by its result on clothes, props and the
  place. Flagged jobs cost nothing. (`manga-to-anime` skill, troubleshooting.md.)
- 2026-12-18, round 2, model choice for anime. On one anime start frame Happy Wan drifted toward 3D and
  Kling 4.5 held 2D and won the action (https://www.youtube.com/watch?v=MNvcF_AUpfI 8:40–13:15, sponsored).
  Happy Wan also changes input designs, adds camera moves nobody asked for, and drew blood in anime
  close-ups unless told not to (https://www.youtube.com/watch?v=FCz9mYuKmYM). Keep Kling 4.5 for 2D hits.
- 2026-12-18, round 2, Happy Wan references. `@Image1` and `Image 1` gave the same result in one A/B on
  Segmind's API (https://www.segmind.com/@himanshu/happywan-prompt-guide). At 20 references detail got
  sloppy. A start frame protects only what is visible in it.
- 2026-12-18, round 2, where Kling 4.5 breaks. The fastest contact tangles limbs, smear and flash frames
  morph when paused, faces lose detail at speed (https://www.youtube.com/watch?v=CfXDb4IO4FY). No prompt
  fix exists; broken single frames are repainted in Nano Banana and dropped back. Clips over 8 s drift in
  colour. The first and last half second are the weakest. Kling may insert its own cut in a one-shot clip.
- 2026-12-18, round 2, weight. Give every hit a visible consequence in the body or the place; add a short
  PHYSICS block (weight, debris, how things crack); give the payoff its own beat, since a payoff inside a
  wide passes too fast.
- 2026-12-18, round 2, Seedance 2.5. A separate RULES block matters; whole-second ranges only; "14-18 cuts
  in 15s creates slow mechanical output", use 5–7; exclude magic by name ("No magical effects, no glowing
  trails, no energy rings"); never prompt background music (AI Madame guide, library D4;
  https://www.youtube.com/watch?v=2b3Z4rW5VJc).

Edit rhythm (measured): 2 entries moved to `edit-rhythm.md` ("Lesson log"): the reference reel (36 shots in 34.3 s, median 0.60 s)
  and what a 3-5 s clip gives the edit (8-30 frames, Kling on ones, flash and silhouette frames built in the edit).

Sound: 1 entry moved to `sound.md` ("Lesson log"): clash layers, silence before a big hit, transient timing, 250-700 Hz, `mirelo_text_to_audio`,
  Aspan FX gaps.

## Merged from the uiren test round: Seedance 2.0 animation page (2026-12-18)

Source: https://higgsfield.ai/blog/guide-animation-seedance2.0 (prompts are library entries 114–125). The
clips were not watched, so results are "claimed". Only what round 1 did not already have:
- Recurring things first: list what appears in every scene (hero, one prop) and make those reference
  images before any scene prompt. A recurring prop gets its own multi-view sheet and one role sentence
  naming where it sits ("match this exact watch design on the hero's left wrist throughout all frames").
- Style keyframe prompts are one short sentence, style first (7–31 words); the detail goes into the video
  prompt, which describes the chosen frame's style in words.
- Keyframe fix by edit, not by regeneration: name the one thing, list the changes, then list what stays,
  ending "Do not change anything else in the scene". Same finding as round 2's keyframe strand.
- 15 s Seedance scene shape: a paragraph giving each reference its role, 4–6 beats named by what happens
  with uneven time ranges that cover 0–15 s, a closing "Style:" line. The last 1–3 s is the exit beat.
- Chaining: end every scene on a pure white or black frame; the next starts "Extend @video1. Continue
  exactly from the white flash of the last frame." The blank frame hides the join.
- Style-only reference: after the ban ("DO NOT use the character from ...") always describe the replacement
  ("Create a NEW original character in the same ... style: ..."). A ban alone leaves nothing to draw.
- Style as material: say what each element is made of in the medium (fire, smoke, hands, impact), and which
  subject a style applies to when two share the frame ("on hero only").
- Black-and-white manga look on Seedance: a manga character sheet first, a spec paragraph ("Black and white
  only - zero color. Flat 2D hand-drawn ink - zero 3D, zero CGI"), sound-effect glyphs written where they
  should appear. For this user's reels that last part is a warning: such prompts make the model draw text.
- Slow motion on purpose: state its scope and its exception in the first beat and in the style line.
- Reference tag spelling varies on one official page (`<<<image_1>>>`, `@image1`, `@Image1`, `@image_1`);
  the role sentence right after the tag is the constant.
- A one-scene character can be left to the model with a few written traits; a recurring one needs a
  reference. Damage carries over only if later prompts list it by name.
- Correction: an earlier note (research/round1-others-claude-kk.md) quoted «fast cuts, speed lines, impact
  frames, and Dutch angles» as one phrase from this page. That string is not on the page; the four terms
  appear in separate sentences of the Scene 1 prompt. The note is fixed.

## Conflicts settled or logged in round 2

Changed rules (SKILL.md updated):
- Cut length. Round 1: action shots 0.8–2.5 s, 12–20 shots for 30–45 s. Measured reference: median 0.60 s,
  34–38 shots in 34 s. New rule for this style: 0.33–1.2 s with 3–5 longer shots; 30–36 shots for 34 s.
- Pace ramp. Round 1: shots shorten toward the drop (2 s → 1 s → 0.5 s → 8 → 4 frames). Measured: only
  music-driven AMVs ramp; the reference and hand-made anime are flat with a local rise around each hit.
  8 frames is the floor for a real shot; 4 frames only for inserts.
- Impact sound. Round 1: 1–2 frames before the visual peak. Now: on the contact frame or one frame early at
  24 fps; the white flash may come later; never after the flash.
- `prompt_mode`: no longer "enterprise only"; untested which mode is better.
- Keyframe ratio: needs `nano_banana_3` or a crop.
- One action per time slot (round 1) against several actions per beat (the Seedance page packs 4–8 into a
  beat; the `manga-to-anime` skill says "chain 3–4 actions per beat and never end a beat on a held pose" on
  Kling 4.5; Higgsfield's reviewer shows an overloaded prompt melting). Settled as: a 1–2 s slot holds one
  action; a 3–5 s beat holds a chain of 3–4 causally linked actions with one camera move and one payoff.
  Untested by the user.
- Multi-view sheet. Round 1: crop sheets to single views; never a sheet in a frame slot. Round 2 sources
  pass a multi-view prop sheet to Seedance in a reference slot with a role sentence, and use a declared
  board as a Kling 4.5 start frame with the first frames trimmed. Settled as: the user's own result still
  rules for an undeclared sheet; a sheet is allowed in a reference slot with a role sentence, or as a
  declared start frame for multi-shot clips with the "no panels, no borders, no numbers, no collage, no
  split screen, no lettering" line and a trim. Single views stay the safer default. Test before relying on
  it: one 480p draft, check the first 2 s of frames.

Still open (both sides have shown results):
- Anime craft words. Round 1 recommends "smear frames", "speed lines", "impact frames". The
  `manga-to-anime` skill says they draw white streaks, "arc" draws white crescents on blades, and requested
  flash frames landed on every hit. CyberJungle and others use the same words in their best clips. For
  sword shots avoid "arc" and do not ask for flash frames; test the rest with one draft each way.
- Calm start frame against mid-action start frame (see keyframes.md section 3).
- Prompt length per shot: about 1,500 characters (manga-to-anime) against about 3,000 (CyberJungle).
- Cuts inside one generation: 1–2 s lines (round 1 viral prompts) against 5–7 cuts per 15 s (Seedance guide).
- Choppy 1 s edits rejected in a 16:9 story fight (pieces of 2.3–8 s plus inserts) against the 0.6 s median
  of the reference. Different kinds of film; for the user's reference style the measured numbers rule.
- Whoosh: ends at contact (designers) against centred on the beat (AMV editors).
- Happy Wan price: one early-access video shows 62.5 credits for 10 s at 1080p; `generate cost` said 4/s.

Open questions from round 1, status after round 2:
- Retiming: no source generates slow and speeds up; all fix pace in the prompt and the frame. Leans to
  prompt pace. Untested by the user.
- `image_references` on Kling 4.5: unsupported per six sources. Untested through the CLI.
- Happy Wan tag in the CLI: `@Image1` and `Image 1` equal on another API. CLI untested.
- 1080p finish equals the draft: yes by eye.
- Precision mode on ordinary accounts: selectable in the UI. CLI untested.
- Three-way comparison on one anime keyframe: still none by a neutral source.
- Line-art flicker: no fix; keep hatching out of the keyframe, repair single frames. (Refined 2026-12-18, round 3, measured; see anime-look.md.)
- Moderation of religious figures, Kazakh dialogue: nothing found.

## Study round 3 (2026-12-18)

Four strands: vertical 9:16 and Reddit practice, the anime look in post (boil, twos, impact frames), sound
without instruments, and a timing plan for the nine-swords reel. Raw reports: `research/round3-vertical.md`,
`round3-anime-look.md`, `round3-sound-halal.md`, `round3-plan-notes.md`. Digests: `vertical.md`,
`anime-look.md`, `sound-halal.md`. Plan: `plans/nine-swords-34s.md`. Nothing was generated; no credits
spent. The ffmpeg lessons were run on the user's own Kling drafts; everything else is untested on the
user's account. No fast-cut vertical AI sword-fight edit was found anywhere.

Source and content
- 2026-12-18, round 3, hadith source. Sahih al-Bukhari 4265 and 4266 (Kitab al-Maghazi, chapter of the
  expedition of Mu'tah) say only that nine swords broke in Khalid's hand and a Yemeni safiha remained. The
  order, the manner of each break, the opponents and when the last sword was taken up are not in the text.
  Do: cite "Bukhari 4265, 4266"; call everything beyond that staging, in plans and captions.
  Source: https://sunnah.com/bukhari:4265 , https://sunnah.com/bukhari:4266 , https://shamela.ws/book/1681/6283 ,
  https://shamela.ws/book/1681/6284 . Status: verified (two sources read).
- 2026-12-18, round 3, the last sword's look. Commentaries and a lexicon gloss «صفيحة» as «السيف العريض», a
  wide sword (al-Kirmani, al-Kurani quoting al-Jawhari, Shams al-'Ulum). Nothing read says straight or
  curved. Do: draw it wide and flat; the curve of the existing `12_yemeni` blade is the artist's choice and
  needs the user's decision before a sword reference is made. Source: https://shamela.ws/book/13605/3457 ,
  https://shamela.ws/book/16584/3278 , https://shamela.ws/book/23358/3613 . Status: verified (width),
  UNVERIFIED (curve). Superseded 2026-12-18: straight and double-edged, `history/mutah.md` section 4.
- 2026-12-18, round 3, sunnah.com access. A plain fetch returns 403; the browser pane reads it. Do: open
  hadith pages in the browser and cross-check on Shamela. Source: https://sunnah.com/bukhari:4265 . Status: verified.

Vertical 9:16: 7 entries moved to `vertical.md` ("Lesson log"): vertical rhythm (fastest 1.5-1.8 s median), motion direction, two fighters
  stacked, the faceless hero from behind, the safe box, leaving 9:16, the 464x832 drafts.

Kling 4.5 practice (Reddit and the eight leftover transcripts)
- 2026-12-18, round 3, the strike in the cut. A six-shot duel prompt forbids the exchange on screen: hard
  cut at the instant they meet, the clash sound on the cut, then a result shot with the broken blade. Do:
  for each break try wind-up, cut, result, and skip the contact frame the model deforms. Source:
  https://www.reddit.com/r/HiggsfieldAI/comments/1y5l97e/ (library entry 130). Status: claimed (MAGI-2, 21:9).
- 2026-12-18, round 3, identity in a multi-shot prompt. In a 9:16, 45 s, nine-shot Kling 4.5 take, "same
  face in every shot" gave three people; naming the person in every shot and "X is the only person in the
  shots" fixed four shots. Do: name the hero in every shot block; write limits as positives. Source:
  https://www.reddit.com/r/KlingAI_Videos/comments/1yk36t5/ (entry 129). Status: claimed.
- 2026-12-18, round 3, frame repair numbers. Usually 1–3 broken frames, 6 in a row is the limit; bad frame
  as image 1, the start frame as image 2, about 4 tries per frame; a longer break is fixed by taking the
  frame where it goes wrong as a new start frame. Do: check finals at 2 fps; patch up to 6 frames, else
  regenerate from the break frame. Source: https://www.youtube.com/watch?v=2szv8N1V6N4 2:25–6:43 ,
  https://www.youtube.com/watch?v=PmFjERF-kis 10:08 (entry 127). Status: claimed.
- 2026-12-18, round 3, draft finish limits. The 1080p finish keeps motion and audio, but backgrounds stay
  soft and a native 1080p close-up is clearly better; drafts expire (14 or 7 days by platform). Do: finish
  action and wides from the draft; consider a native run for a long held close-up. Source:
  https://www.youtube.com/watch?v=if_tXhd9dyo 12:17–13:46 , https://www.reddit.com/r/KlingAI_Videos/comments/1yl6one/ .
  Status: claimed.
- 2026-12-18, round 3, model choice. A blind four-way test and CyberJungle both give the anime chase and
  the fight to Kling 4.5; Happy Wan Prime won the 45 s long take; Seedance 2.5 won none. Do: keep Kling 4.5
  for hits. Source: https://www.youtube.com/watch?v=Wps21AoflMA 12:26–13:49 ,
  https://www.youtube.com/watch?v=NgpMpVG6Jms 5:03–5:54 . Status: claimed (one take each).
- 2026-12-18, round 3, filter and first frame. Two creators passed a flag by resubmitting the same prompt
  two or three times; "You have to be visible in the first frame or the model has nothing to hold on to";
  removing the last frame gave better shots than first plus last. Do: resubmit once or twice before
  rewording; sword and back clearly in the start frame; start-only for break shots. Source:
  https://www.youtube.com/watch?v=7cdlOs0K-iE 7:16 , https://www.youtube.com/watch?v=NgpMpVG6Jms 6:53 ,
  https://www.youtube.com/watch?v=ED74P6mlM6A 13:08 . Status: claimed.
- 2026-12-18, round 3, price. Kling 4.5 Preview at 9:16: 480p 3 / 4 / 5 credits for 3 / 4 / 5 s, 1080p
  7.5 / 10 / 12.5; nano_banana_3 2k 0.75; Muse 4 s 4; mirelo 2 s 0.5. The finish price with `draft_job_id`
  was not queried. Source: `higgsfield generate cost`. Status: verified.

Anime look in post: 9 entries moved to `anime-look.md` ("Lesson log"): line boil and `hqdn3d`, filters that hurt, twos and threes, holds,
  a heavy hit built from one frame, Kling's own cuts, what the model animates, finishing models, impact stills from the image model.

Sound without instruments: 6 entries moved to `sound-halal.md` ("Lesson log"): the range of views and tiers T1-T3, "vocals only" labels,
  silence and drop-out, audio model params, no Arabic words from a model, crowd and low end.

The plan (plans/nine-swords-34s.md)
- 2026-12-18, round 3, shot-count arithmetic. 36 shots in 816 frames with about 70% under 1 s leaves about
  10 shots carrying about 440 frames, and a full intent, hit, reaction triplet for nine breaks would need
  48 shots. Do: let one shot be the reaction of one break and the intent of the next; make result
  close-ups stills; expect five shots of 1.8–3.0 s and five near 1.3 s. Source: plans/nine-swords-34s.md
  section 2. Status: verified (arithmetic), untested on screen.
- 2026-12-18, round 3, heavy hit on the timeline. With C the first contact-hold frame: cut and smear at
  C-1, hold C to C+11, white C+12/13, silhouette C+14/15, black with glint C+16/17, result still C+18 to
  C+23, aftermath from C+24 with its first 8–9 frames frozen; the main transient at C. Hits: H1 C=132,
  H2 C=392, H3 C=660; light hits at 216, 261, 289, 523, 551, 580. Do: place hits by C and derive the rest.
  Source: edit-rhythm.md section 3 applied in the plan, section 4. Status: claimed (untested).

Conflicts with earlier rounds
- Shot count. Round 2's "30–36 shots in 34 s" is a 16:9 number; no vertical piece cuts that fast. Kept as
  the plan, with a phone test first and a fallback of about 20 shots. Test: 5 s around H1 cut from existing
  drafts, watched on a phone.
- Flicker. "No fix found" is refined, not overturned (measured; now in the `anime-look.md` Lesson log).
- Shake. Round 2: about 4–5% of width (detector figure). Round 3 tested ±3% with a 6% punch-in. Neither was
  judged in motion.
- Frame drum. sound.md listed frame-drum hits as a plain substitute for instrumental stingers; it is
  disputed and now sits in tier T3 only. "Kick" in the recipes means a ground thud in T1.
- "Same take, sharper" (round 2) holds for motion and audio; backgrounds stay soft and a native 1080p
  close-up looks better.
- Moderation. Round 2: reword after one retry. Round 3: two creators passed by resubmitting two or three
  times. The filter is not deterministic; resubmit once or twice, then reword.
- Text-to-video against keyframes. CyberJungle calls Kling 4.5 text-to-video "much stronger" than
  image-to-video; three other sources this round favour a first frame. Keyframes stay the default for a
  fixed look. Open.
- Sheet as start frame adds colour drift (a green glow instead of orange) and must be trimmed off
  (https://www.youtube.com/watch?v=if_tXhd9dyo). Supports single-view keyframes.
- Kling 4.5 480p price seen as 1 credit/s in one video and 2.5 in another; this account's `generate cost`
  says 1. Check the shown price before each run.
- Heavy-hit template. edit-rhythm.md section 4 gave the full template to the ninth break only; the plan
  uses it on all three heavy hits, so the cut rate around H1 and H3 is about 1.8x the average against the
  reference's 1.35x.
- Decisions the plan leaves to the user: the room frame story of his own outline against a battle-only
  34 s; the palette (SKILL.md said "night-blue", his clips are crimson and sepia dusk; the plan follows the
  clips); the sound tier; the shape of the Yemeni sword.

Still open after round 3
- Everything about 9:16 on a phone: the 0.6 s median, the safe box, stacked against side-on clash framing.
- `video_deflicker` on line art (2 credits to find out).
- Whether one generation can supply two or three moments (if not, 24 generations become about 30).
- A cappella prompts on a music model: do they come back without a pad or a beat?
- Calm against mid-action start frame, precision against director, craft words: still untested.
- Reddit coverage: r/StableDiffusion and r/KlingAI unread; nothing found on flicker or sword deformation.
- TikTok and Instagram were not searched (login).

## Study round 4 (2026-12-18): the director layer

Three research strands (reports in `research/round4-director-craft.md`, `round4-anime-action.md`,
`round4-ai-directors.md`; 183 sources; 5 sword scenes measured from frames), digested into
`director/*.md`, a new agent `higgs-director`, and a paper test `plans/nine-swords-director.md`. Nothing
was generated. Every lesson below is untested on this account and in 9:16.

The 13 round 4 lessons moved to the "Lesson log" at the end of each director file:
- `director/user-prompts-critique.md`: why the user's videos were weak (counts over the 100 jobs).
- `director/critique-rubric.md`: a shot's job. `director/story-short.md`: counting stories.
- `director/staging-action.md`: the decisive contact unseen (5 of 5), stillness before the blow, a sword break frame by frame, shot mix.
- `director/grammar.md`: the faceless hero, Murch's order for takes.
- `director/ai-director-workflow.md`: the ITOKIRI pipeline and gates, performance, what juries score, the nine-swords paper test (scores 8, 8, 9, 8, 8, 8, unverified).

Conflicts with earlier rounds (kept open; each names its test)
- Cut on the contact frame (round 2, edit-rhythm.md) against "show the hit twice": the close starts about
  3 frames before contact, and a cut exactly on contact makes the blow vanish (Hong Kong practice, via
  Every Frame a Painting). Test: sword 1 cut both ways from the same two drafts.
- Contact hold of about 12 frames in close-up on every heavy hit (round 2) against the measured duels,
  which hide the decisive contact. Kept: the hold for swords 1 and 5, an unseen contact for sword 9.
- "Pace stays flat, about 1.35x around hits" (round 2) against an accelerating middle phrase (14, 10, 8
  frames). The phrase is local and the reel's average stays flat; not a global ramp.
- Round 3 plan: heavy hits at 5.50, 16.33, 27.50 s and a calm draw with no tenth blow. Director's plan:
  5.25, 14.17, 23.08 s and a tenth blow at 29.25 s. The round 3 sound cue times must be re-derived. Which
  ending is used is the user's decision (the blow is staging).
- "About 3 takes per shot, a third kept" (round 1) against real ratios of 3:1 to 14:1 and worse. Kept as
  the draft floor; a reserve equal to the drafts is now budgeted.
- "Sheets are never a start frame" (own lesson, the leak) against ITOKIRI, which used a sheet as Kling's
  start frame with "not part of the film, hold about 6 frames, hard cut". Own lesson stands. Test: one
  5-credit pilot with that wording.
- 3x3 storyboard grid (SKILL.md edit step 5) against three directors who moved to 2x2 because crops
  upscale more reliably. Test: one grid each way, same four shots.
- Kling 4.5 references: SKILL.md treats `image_references` as unsupported, but history entry 1 ran with
  two `reference_image` inputs (and leaked the sheet). Check `higgsfield model get kling_4_5_preview`
  before planning on either.
- Long 40–45 s blocks (ITOKIRI after its rough cut) against short per-shot clips (the skill, Capel).
  Different goals; the skill keeps short clips for a reel cut at 0.3–3 s.
- "Left to right reads as good" is a theory with no audience test. Only "one direction for the goal, never
  reversed" is used.
- Corrections to the round 4 brief: Mackendrick's phrase is "expectation mingled with uncertainty"; the
  sword that breaks in Berserk is Griffith's; "paraphernalia light" is not a documented Dezaki term;
  Hosoda's side-on profile staging and Jujutsu Kaisen's "handheld camera" were not confirmed by any page.

Still open after round 4
- Whether the still cut reads "nine, they break, one holds" on a phone; whether nine can be counted in
  1.25 s.
- Whether a video model will draw a complete contact with no shards and hold it 2.5 s (shot 36).
- No video-essay transcript could be read (YouTube subtitles failed); Every Frame a Painting's Kurosawa and
  chairs essays rest on write-ups. Books (Murch, Mamet, Mackendrick, Bresson) were not read.
- No retention data for AI anime shorts was found; short-form structure rests on thin sources.
- The six-score rubric is our own; it has not been checked against a finished cut.
- Historical look of the opposing army's shields and the Yemeni blade's shape: unchecked.

## Study round 5 (2026-12-18): the baseline and the eval harness

Five strands: an eval harness (11 finished films scored by three jurors; the eight fixed briefs directed
fresh and blind-scored by two reviewers beside eight packages written from films), a local still cut of the
nine-swords plan with a review, the history of Mu'tah (Shamela and the literature), 19 video essays read
from transcripts, housekeeping. Files: `eval/` (scoreboard, briefs, scoring sheet, jury rubric, `films/`,
`reverse/`, `runs/round5/`, `check_frames.py`), `director/genres.md`, `history/mutah.md`,
`research/round5-essays-primary.md`. Nothing was generated. M measured this round, S source, J judgment.

- M, the gap. Five contest films average 74.5 of 100, the user's two reels 49.4. The 25 points are spread
  evenly over all six criteria: there is no single weak spot. Under 10 points is juror noise (`eval/scoreboard.md` A).
- M, strong against weak films. Shots with one job 71–92% against 38–61%; hits followed by a face or a result
  75–100% against 43–71%; defects on the world against defects on the hero; sound drops 10–40 dB before a
  peak against a flat wall; flash runs under 1 s followed by a 1–3 s result against 12 s at 0.33 s per shot.
  Targets: `director/critique-rubric.md` section 7.
- M, self-scores run about 1 point above blind scores (7–9 on paper, about 7.4 blind). Do: score as a
  stranger would; write the self-score beside the blind score.
- M, faults both blind reviewers named in our eight plans (`eval/runs/round5/blind-review-1.md`, `-2.md`,
  section 5): the proof is too small for a phone in 7 of 8 (breath thread, one snowflake, a dent, notches,
  violet dots); one template eight times (locked camera, one reserved colour, return to the opening frame);
  captions, notes and the purpose column doing the picture's job; 14-frame fragments.
- M, the read rule for 8–14 frame shots in 9:16: the point of interest moves under about 10% of the frame
  from the previous shot and the subject is over a third of the width. A phrase whose height jumped
  48-68-75-48-80% did not read; 14-10-8 frames inside a 10% box did (animatic `review.md` 2b; scoreboard C).
- M, the still cut must be built from frames made for THIS plan: drafts from an older plan told the older
  story and could not test the gate (4/10, untestable). The stranger test needs a slate-free cut.
- M, sound of the still cut (measured, never heard). A room or wind bed at −48 dBFS is inaudible on a phone,
  so its silences are not heard; the loudest burst came 4.7 frames after contact because a trimmed piece held
  more than one event; a 1.3-frame gap is too short to be a gap.
- S, history check before keyframes. The nine-swords plan had gauntlets, iron-rimmed shields, sand and a
  belt-hung scabbard, all wrong for 629. Do: the Historian and islamic-scholar agents check any historical
  or Islamic plan first; the sheet goes to `history/<topic>.md` (`history/mutah.md` sections 6–7).
- J, Islamic default: when no question can be asked, the Prophet ﷺ is not shown in any form. Captions are
  typed by a person, never asked from a model (`director/genres.md` 10.8).
- M, prices (`higgsfield generate cost`): `nano_banana_3` 0.5 credit at the default size, 0.75 at 2k; for
  some models `generate cost` needs `--prompt "x"`; the Muse promo price (1 credit/s) ends 2026-12-22.
- M, weakest genres on paper: explainer 37.25, product ad 39.25, Islamic history 42.75 of 62.5 (J rules in
  `director/genres.md`). Growth rule (J): a round counts only if a scoreboard number to move improves.

Closed from round 4's open list: video essays (19 read); the look of the shields and the blade
(`history/mutah.md`); the rubric against finished cuts (11 films). Still open: execution of every plan is
unproven and no reel exists made with the method; the review was not fully blind (model names, "pilot");
the J rules in `genres.md` are untested; sound was measured, never heard; "dread shots need no words like
horror, ghost or monster" is a guess; gold or silver for the scabbard fitting (`history/mutah.md` 8).

## Round 6 (2026-12-18): honest baseline, director faults, three weak genres

Marks as before: M measured, S stated by a source, J judgment. Numbers: `eval/scoreboard.md`, round 6 block.

- M, review protocol v2 (`eval/review-brief-v2.md`, `eval/tools/`): stripped packages, full-film packages in
  `eval/reverse-full/`, three reviewers, a film anchor scored by every panel. Under it the round 5 plans
  score 44.1 of 62.5, not 44.9, and lead the contest five by 0.8, not 2.9.
- M, noise: the same package scored by two panels differs by sd 2.6. One plan moving under 5 points says
  nothing; the mean of eight is good to about 1.
- M, round 6 plans: 47.0 (+2.9; +2.2 after the anchor, 1.7 standard errors). Seven of eight rose; B3 ad
  +7.7, B4 history +4.1; B8 explainer flat at 39.5; B6 horror −1.5.
- M, the review is still not blind on origin: six of six reviewers split plans from film descriptions
  16 of 16. Stripping words is not enough; the tells are frame grids, fallbacks and recorded look breaks.
- J, the fixed briefs are now partly learned: the genre rules were measured with the old plans in view.
  Do: next round add eight new briefs in the same genres and report both sets.
- M, phone rule with numbers (`director/genres.md` 11.1): a third of the frame on the sign's longer side;
  12% only alone or haloed for 1.5 s; else an insert at 40%. Phone flags fell from 3 of 8 to 1 of 8.
- M, house signatures (`genres.md` 11.2): giving each genre its own camera grammar, colour logic and
  ending shape removed "the same ending eight times" from the reviews. The eight endings of round 6 were
  eight different shapes; four plans used none of the four signatures.
- J, the "three stock versions" exercise lifted Originality from 6.4 to 7.4 (J5) and cut the stock-device
  flag from 0.38 to 0.12. It did not help the explainer, where the director chose a classroom demo.
- M, explainers (four pieces): question done by 2.6 s, first answer word by 20%, turn at 47–53%, 9–10
  set-ups in 35 s, 3–5 ideas, typed words on screen in 4 of 4, key object 40–50% of the width
  (`genres.md` 12; `research/round6-genres.md`).
- M, product ads (three): product whole at 0.0 s, a person in 68–89% of shots, proof shows the product
  itself at 37–41% of frame height, no time-lapse or counter, pack shot 1.5–3.5 s of 20 (`genres.md` 13).
- M, history without faces (three pieces): the presence shot is the longest and quietest, soft joins on
  every jump in time, parties told apart by one value on the whole figure, long work as a chain of
  different stages (`genres.md` 14). Borrowed devices only; the Islamic default did not change.
- M, new faults panel B named in the round 6 plans: the turn is an absence or an inference (B1, B2, B4);
  a typed number on for 22 frames (B3); a quiet first three seconds (B1, B2, B8); counts in the checks
  that do not match the shot list (B3, B5, B4, B6). Added to `genres.md` 11.4, not re-tested.
- M, self-scores are now 7.43 against 7.82 blind on the D lines: 0.4 under, inside the 0.5 target.
- M, nine swords: Mu'tah wording corrected in 33 places (edit log in the round 6 scratch); slates rebuilt,
  816 frames before and after; 14 keyframes listed in `plans/nine-swords-keyframes.md`, 0.75 credit each
  at 2k (`higgsfield generate cost nano_banana_3 --prompt x --aspect_ratio 9:16 --resolution 2k`), 10.5
  for one try each, 63 with three tries and an equal reserve. Not ordered. The price with reference
  images attached was not checked.
- M, one run rule slipped: the B4 director's grep showed fragments of the round 5 B4 plan. Do: move old
  runs out of the skill folder before a run, or run directors in a copy without `eval/runs/`.

Still open: execution of every plan; a finished reel; the nine-swords gate; blindness on origin; new briefs;
the explainer; sound never heard; the Khandaq history file does not exist (B4's sources are unverified).
- 2026-12-19, own, Happy Wan 45 s one-shot film (VITAMAN 30+ x red-steam master). The user rejected 21 per-shot
  start-frame clips (1080p, ~440 cr) as static and "small". One `happy_wan` 45 s 720p generation (90 cr) in
  References mode with 5 refs (hero sheet, master sheet, world plate, cliff plate, product) via repeated `--image`
  and plain `@image1..@image5` tags, prompt = REFERENCES block + second-by-second SHOT PLAN (1-2 s shots, camera
  never static, slow motion only where written) + AUDIO (no music, no speech) + LOCKS, followed the whole story
  in both takes, with moving camera and continuity. Render took ~40 min each (CLI --wait 40m timed out once;
  use `generate wait <id>`). Faces drift a little between shots. Do: for cinematic story ads, start with one 45 s
  References-mode generation at 720p, two takes, before any per-shot pipeline.
- 2026-12-20, own (read-only, free calls), Kling 4.5 finish params. `generate cost kling_4_5_preview` with
  `--draft_job_id <id> --draft_upscale_model kling_4_5_preview` refuses `--duration` ("finalization uses the
  original draft parameters") and `--resolution 480p` ("requires 1080p and cannot be a draft"); `--resolution
  1080p`, `--aspect_ratio` and `--prompt` pass validation. Do: finish with only `--draft_job_id --draft_upscale_model
  kling_4_5_preview --resolution 1080p --json`. The finish price cannot be checked without a real draft (assume
  2.5 cr/s). Also: `kling_4_5_preview` now defaults to 1080p and 10 s, so always pass `--draft true --resolution 480p
  --duration N` for drafts; draft 480p 9:16 with a start image = 1 cr/s (3–6 s checked). `nano_banana_3` 2k 9:16
  with two references = 0.75 (closes the 2026-12-19 "with references unchecked" note). The CLI has no output-path
  flag: `generate wait <id>`, then `generate get <id> --json` → `result_url`, download, ffprobe.
- 2026-12-20, own (plan only), VITAMAN «БУДУЩИЙ Я» prompt pass (`plan/shots.json`, 22 entries, nothing ordered).
  Found while writing from a director's package: (1) a clip that feeds two rows with different sizes and angles
  under a locked camera (C05: close over the sleeper + medium on the thief) cannot be one take; send it back as a
  split. (2) Check each clip's length against frames used + 20 trimmed (C16 4 s = 96 < 108; C14 exactly 120, no
  slack). (3) Four references per keyframe overflow the director's per-role lists; the M sheets replace the raw
  photos. (4) A lock string can contradict the product photo (BOX lock says green vial caps, the photo shows white
  caps): check locks against the photos before M3. (5) Reference stills from a promo can carry on-screen text
  (style_097, style_105): look at each before using it as a style ref. Generating both files from one script with
  asserts (stage times end on the duration, banned words, locks byte-identical, frame sum) caught nothing this
  time but removes the round 6 "counts don't match" fault.
