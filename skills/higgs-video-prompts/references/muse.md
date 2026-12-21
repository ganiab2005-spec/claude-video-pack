# Muse Video 2.0 (`muse_video_2_0`), Meta's video model on Higgsfield

Studied 2026-12-18. What the user called "Meta Music" is **Meta Muse 2** (Muse Video 2.0 + Muse Image 2.0),
released on Higgsfield 2026-12-16. It is a video model with sound, not a music generator.
Everything below has a source. Lines marked UNVERIFIED were not confirmed on a page or by measurement.
Nothing here was generated on the user's account; no credits were spent.

Contents: 1 Facts and CLI · 2 When to pick it · 3 Prompt rules · 4 Music and audio references ·
5 Cutting to a beat · 6 Measured examples · 7 Verbatim prompts · 8 Sources

## 1. Facts and CLI

| Item | Value | Source |
|---|---|---|
| Maker | Meta. Tested on Higgsfield Arena under the codename "Black Swan" | [H-blog] |
| Modes | text to video, references, edit, extend. CLI: `--mode generate` (default), `video_edit`, `video_extend` | [H-blog], `higgsfield model get muse_video_2_0` |
| Duration | 4 to 30 s, default 5. Two official tests list 31 s and 40 s clips; how they got past 30 s is not stated (UNVERIFIED, maybe extend) | [H-blog], [H-anim] |
| Output | 720p MP4 only, 24 fps | [H-blog], [M-guide] |
| Aspect | 16:9 (default), 9:16, 4:3, 3:4, 1:1, 21:9 | CLI |
| Prompt length | up to 32,000 characters | [H-blog] |
| References | up to 20 images, 5 videos, 5 audio files. Each video at least 4 s, 30 s of video in total | [H-blog] |
| Edit | exactly one video (4 s or more) plus up to 20 images, no audio reference | [H-blog], CLI constraint |
| Extend | exactly one video and nothing else | CLI constraint |
| Sound | always on, voices included; one consistent voice per character. No CLI switch to turn it off | [H-blog], CLI |
| Price | 1 credit per second (`generate cost`: 5 s = 5, 10 s = 10, 15 s = 15). Higgsfield calls this a launch promotion that ends 2026-12-22, so re-run `generate cost` after that date | CLI 2026-12-18, [H-blog] |

```bash
higgsfield model get muse_video_2_0
higgsfield generate cost muse_video_2_0 --prompt "..." --duration 15 --aspect_ratio 9:16
# references (repeat the flag); name them in the prompt as @Image1, @Video1, @Audio1 in attach order
#   --image-references hero_sheet.png --image-references place.png --audio-references track.wav
```

Price next to the other models in this skill (same 5 s): Muse 720p 5 credits; Kling 4.5 Preview 480p draft 5,
1080p 12.5; Happy Wan 480p 5, 720p 10, 1080p 20 (SKILL.md model table). Muse has no 1080p, so a Muse shot
in a 1080p reel needs an upscale pass.

## 2. When to pick it (and when not)

Pick Muse for:
- **Acting shots**: a face that holds a thought, hides a feeling, reacts. Higgsfield names this its strongest side. [H-blog], [H-film]
- **Long multi-shot scenes from one prompt**: 3 to 6 timed shots in 15 s, up to 17 in 30 s. [H-blog]
- **Many references in one shot**: up to 20 images; one character card held a character through six outfits. [H-blog], [H-film]
- **Stylised 2D that must stay 2D**: rough pencil with line boil, woodblock, flat cel fights stayed in style in Higgsfield's eight animation tests. [H-anim]
- **Cheap long drafts**: 30 s for 30 credits.
- **A shot that must move to a given track**: it takes audio references and can copy a soundtrack unchanged (section 4).
- **Re-grading or re-setting a finished clip** in `video_edit` while keeping motion and cuts. [H-review]

Do not pick it (or check hard) for:
- **Fast action and object handling.** Higgsfield's own launch post: it "struggles with action scenes and object handling, where faces and bodies can drift". [H-blog] Meta's guide: props vanish from hands, damage resets after a cut, big motion costs fine detail. [M-guide]
- **Anything that must be 1080p or 4K** without an upscale.
- **Exact silence or exact music**: "no music" is sometimes ignored. [M-guide]

Against the other three for anime action (what the sources actually say):
- Higgsfield's side-by-side review: Seedance 2.5 was "the tidiest and most static"; Happy Wan Prime had the richest backgrounds but stiffer action, its jump read "more as a pose than a dive"; Muse chose the most varied angles and the closest action. Kling 4.5 is not in that review. [H-review]
- One creator comparison ran the same prompts on Muse, Seedance 2.5, Happy Wan and Kling 4.5 and gave no verdict for the anime round (it shows the clips silently). So "Muse beats Kling 4.5 for anime fights" is UNVERIFIED. [YT-dom]
- Practical reading for this skill: keep Kling 4.5 Preview as the default for hits and weight; try Muse for the build-up, the reaction close-ups, the wide effect shots and any shot that needs many references or a fixed soundtrack. Test both on one shot before a whole reel.

## 3. Prompt rules

From Meta's own prompting guide [M-guide] and Higgsfield's launch post [H-blog]:

1. **Tag and role.** Name each input and say what it is for: "the man from @Image1", "the voice of @Audio1", "the camera move of @Video1". Tags count from 1 per media type, in attach order, case-sensitive.
2. **Name subjects.** First mention "Maya from @Image1", then use the name. Do not use the bare tag as a noun.
3. **Character sheet, not a single photo**: front, side, back, plus a face close-up. Sheets and keyframes all count toward the 20 images. Images outweigh text when they disagree.
4. **A place image must be assigned**: "The whole scene takes place in @Image4", or it can show up as a poster on a wall.
5. **Describe only what is seen and heard.** Notes like "add title later" get rendered. Say what you want, not what you don't: naming an unwanted thing can make it appear.
6. **Length.** About 10 s is the sweet spot for quality and prompt-following. Longer takes drop shots, add cuts and reorder events. Up to 12 s: one take. 13 to 29 s without dialogue: one take, do not chunk. Over 30 s: a 20 to 30 s opening, then 8 to 10 s extensions.
7. **Quick cuts.** At about 1.5 s per shot, keep to about 16 shots or fewer per request. Hold each shot about 3 s or more when following a previs; very quick cuts early in a clip are often skipped.
8. **Timecodes.** Higgsfield: they land within about half a second. Structure each shot as look, camera, rules, sound. [H-blog]
9. **Action continuity.** Name every prop a character holds, state what has changed at the start of each shot, split fights into short shots. Give each fighter a side of the frame and say which damage carries forward. [M-guide], [H-review]
10. **Emotion through the body.** Write the cause of the feeling, how the character hides it, and where it shows (breath, hands, jaw). Naming the emotion gives generic acting. [H-blog], [H-film]
11. **No quality buzzwords** ("cinematic", "8K", "studio lighting"): they make it plastic. Name lamps, lens and film stock instead. [H-blog]
12. **Animation**: describe the drawing style and the motion style ("on twos at 12 fps", "hold poses while cloth keeps moving"). [H-blog], [H-anim]
13. **Camera must fit the action.** A static camera on a sprint rarely works. [M-guide]
14. **Dark looks.** The model adds fill light; lock a dark frame with a keyframe image. [M-guide]
15. **Edit mode.** Say the edit plainly. Stacked "preserve 100%, ONLY change X" can return an unchanged copy. With a reference image add "restyle @Video1, do not continue it". Keep edit prompts under about 1,500 characters and name the source camera. [M-guide], [H-blog]
16. **Extend.** Call the clip "the previous video" (not @Video1). Start with "Hard cut to ..." or "Continue seamlessly ...". Pass character sheets every time. Fewer, longer extensions: every handoff dulls the highs and shifts the colour. [M-guide]
17. **Takes.** Results vary run to run. Do not judge a prompt from one take; up to about 4 takes gives most of the gain for motion reference. Dark Butterfly generated every part three times. [M-guide], [H-film]

## 4. Music and audio references

What an audio reference can be: a voice to clone, dialogue, or a song. [M-guide]

- **Copy a track unchanged.** Put ONE of Meta's audio-copy sentences on its own final line, with `@Audio1` or `@Video1` as the source. This is what locks the picture's timing and lip sync to the track. It works for new clips and edits, not for extensions.
- **WAV in, original back on in post.** Prefer 48 kHz WAV (MP3 adds start padding). Even with the copy line, remux the original track onto the result in the edit: the copy line keeps timing, the remux keeps quality.
- **Timestamps help.** For a song, list lyric lines or beats with times ("0.0–2.4 s: ...") before the copy line so shots and sync points land where you want.
- **Start the audio at frame 0**, stereo. Trim or pad the track to the clip length first.
- **Voice cloning**: 10 to 12 s samples; bind speaker, voice and line in one sentence; skip voice adjectives.
- **Music is prompt-driven when there is no reference.** "trailer" brings music in, "frames from a film" does not; naming a piece worked in the flamenco test ("set to Bizet's "Habanera""). [H-review]
- **Music does not carry across clips.** Melody and tempo drift over extensions and joins, and sound restarts at every join. For one score over a reel, generate with "no music" and lay the track in the edit. [M-guide]
- **Sound design is steerable**: list sounds in order, say which ear, end with "no voiced speech, no music". [H-review]

## 5. Cutting to a beat with Muse (workflow for a reel)

This is assembled from the rules above. It has not been run on this account yet, so treat it as a plan to test on one shot. UNVERIFIED as a whole.

1. Make or pick the track first (ElevenLabs Music v2.5: 30 s = 4.36 credits; Sonilo: 30 s = 1.88, by `generate cost` 2026-12-18). Find the beat times with ffmpeg/onset detection.
2. Cut the track into pieces of 10 to 15 s on phrase boundaries. One Muse generation per piece.
3. In each prompt write the shot list with times that sit ON the beats (Higgsfield claims about 0.5 s accuracy; put the hit one frame after the beat in the edit, not in the prompt; one frame is the limit, since two frames at 24 fps puts the sound 83 ms early: `director/genres.md` section 10.4. Changed 2026-12-18 from "one or two frames").
4. Attach the piece as `--audio-references piece.wav` and end the prompt with one copy line, for example `Use @Audio1 as the unaltered soundtrack.`
5. Three takes per piece. Check frames (hands, props, faces after each cut).
6. In the edit, trim each clip so its cuts sit on the measured beats and remux the original full track. Do not rely on the clip's own audio.
7. If the action breaks, move that shot to Kling 4.5 Preview and keep Muse for build-up and reactions.

## 6. Measured examples (ffmpeg scene detection at 0.3 + spectral-flux onsets)

Files: `/private/tmp/claude-501/s/111939899491/scratchpad/metamusic/<slug>/` (contact_sheet.jpg, shots.json, sync.json). Scratchpad, may be cleared.

| Clip | Length | Shots found | Median shot | Cuts within 150 ms of a strong onset (random baseline) | Note |
|---|---|---|---|---|---|
| Dark Butterfly, Higgsfield's trailer made with Muse | 277.5 s | 63 | 3.0 s | 26% (24%) | Not beat-cut. A dialogue trailer: 33 of 63 shots are 2 to 4 s, 6 are over 8 s. Cuts follow lines, not music |
| Purple Aura, anime swordsman, one 31 s generation | 31.0 s | 12 | 2.5 s | not measured alone | Cuts at 2.50, 5.42, 9.34, 13.84, 17.85, 23.56, 28.52 s plus flash cuts during the blast |
| River House Ninja, one 40 s generation | 40.1 s | 7 found (the 18.6 s underwater half is low-contrast, cuts missed) | 3.0 s | not measured alone | Cuts at 3.0, 9.5, 15.7, 18.7, 20.4, 21.5 s |
| Dog scene (edit-mode source) | 32.2 s | 4 | n/a | n/a | Long takes; used for the regrade test |

Reading:
- The anime clips came from YouTube with a presenter's voice over them, so their onset numbers are contaminated and are not reported.
- The cut times of Purple Aura and River House Ninja match the published prompts to 0.02 to 0.1 s. Do not read this as "Muse follows timecodes to the frame": the article says the model received a short request and "worked out the timing", and the frame-exact times (5.42 s = frame 130 at 24 fps) suggest the long prompts were written from the results. Higgsfield's own claim is about 0.5 s. UNVERIFIED until tested here.
- What the frames show (contact sheets viewed): Purple Aura is built as hold, power-up, extreme wide, close face, release, impact from the victim's side, citywide blast, quiet return to the first rooftop. Wide and effect shots hold 4 to 5.5 s; the impact is a burst of 0.75 to 1.5 s shots. The hero is small or seen from behind in most frames, which hides face drift. River House Ninja keeps both fighters readable by colour (indigo jacket against red sash) and lets objects cross the lens.
- None of the Muse showcase pieces found so far is cut to a music beat; the published anime tests use "no music" and sound effects. Beat-cut Muse reels by creators: none found yet (UNVERIFIED that they exist).

## 7. Verbatim prompts

### 7.1 Audio-copy lines (Meta) [M-guide]
```text
Copy the audio from {source} exactly without any changes.
Copy the audio from {source} as is.
Keep the audio from {source} unchanged.
Preserve the audio from {source} unchanged.
Keep {source}'s original audio unchanged.
Preserve {source}'s original audio unchanged.
Use {source} as the unaltered soundtrack.
Use {source} as the unchanged soundtrack.
```
Voice binding: `Maya from @Image1 speaks with the voice of @Audio1 and says, "Welcome back."`

### 7.2 Purple Aura, anime swordsman, 31 s, 16:9, three Soul 2.0 references [H-anim]
The short request the model was given:
```text
Anime horror-action. At dusk, a city is attacked by giant flying orbs, each with one huge eye and long hoses tipped with needles. A hose pierces a person and drains them to a dry husk in a second. The orbs scorch the streets with dark-blue beams that leave blue fire behind; the city is in panic. On a rooftop, a swordsman in a long black cloak raises his katana, its purple aura grows into a giant sword reaching the sky, and with one strike he cuts down and incinerates all the orbs. References: orb, swordsman, people, city.
```
The full timed prompt published for recreating it:
```text
Create a 31-second hand-drawn 2D anime sequence in 16:9 at 24 fps. A lone swordsman faces a sky full of giant, one-eyed creatures over a modern city at dusk. Build the entire sequence around one swing. Let the audience see the energy gather, follow the shape of the wave across the skyline, then experience the impact from the creatures’ side. End in stillness on the same rooftop where the scene began.

REFERENCE IMAGES

@main — Keep the swordsman’s face, long dark hair tied half up, loose fringe across one eye, dark clothes and flowing deep-purple cloak consistent from the back, in profile and in close-up.

@eye — Use the same creature design throughout. Each orb has a smooth grey shell, a single vivid blue iris, expressive fleshy eyelids and thin black tendrils with pale glowing tips. Vary their distance and apparent size to give the swarm depth.

@loc_design — Match the city’s architecture, rooftop details, glass façades and cool dusk palette. Compose new views of the same city for each shot.

VISUAL DIRECTION

Use crisp ink contours, clean cel shadows and painted backgrounds under a heavy blue-grey sky. Hold strong character poses for a few frames while hair, cloth, smoke and energy continue to move. Keep the camera movement fluid. Use electric blue for the creatures’ eyes and the scattered fires below. Reserve saturated violet, deep indigo and white-hot highlights for the swordsman’s energy. Let that light spill across the cloak, the roof, the orbs and the glass buildings as it passes. Draw the effects with sharp silhouettes, broad brush shapes and bright cores. Keep the shadows rich even during the brightest flashes.

SHOT TIMING

0.00–2.50 s  |  The rooftop

Open directly behind the swordsman at the edge of a high roof, his back on the right side of the frame. A huge blue eye floats close on the left. Hundreds of smaller orbs hang over the avenue, fading into the cloudy distance. Patches of blue fire already burn between the buildings. Ease back slightly as the cloak billows toward the right and settles. Let the nearest creature drift in the air. Hold the confrontation before any violet light appears.

2.50–5.42 s  |  The power-up

Cut closer to the cracked concrete roof. Sweep around the swordsman from behind toward his front, rising into a steep overhead angle as he raises the katana. Thin violet ribbons gather along the steel and spiral upward. His cloak lifts and opens behind him, dust curls in a circle around his feet, and the light grows bright enough to cast a hard shadow across the roof.

5.42–9.33 s  |  The column

Cut to a locked extreme wide shot. Keep the city low in the frame and the swarm scattered across the sky, heaviest on the left. The rooftop is a tiny point of violet light to the right of centre. Start with a narrow flicker. Around 6.5 seconds it surges upward and winds into a huge twisting column. Dark purple bands coil around a luminous lavender core like a vortex. The base stays fixed on the roof. The top widens into the cloud ceiling and lights the clouds from below. Hold this view long enough to feel its size.

9.33–11.75 s  |  The pause and the swing

Cut to a tight high-angle view looking down between his raised arms. One eye is visible beneath his fringe. The light flickers over his still face as thin arcs of violet electricity cross his sleeve. He quietly says “消えろ。” Give the expression a brief hold. Pull rapidly back as his body turns and the cloak sweeps across the roof. A single fast swing sends a white-violet streak across the foreground. Match the motion into the next wide shot.

11.75–13.83 s  |  The energy wave

The energy wave is the continuation of that same swing. In a distant side view, keep the swordsman as a tiny bright point on the lower right. A narrow violet trail rises from that point, bends high over the skyline and unfurls toward the left. Its brilliant white leading edge curves downward into a huge crescent. The body of the wave stretches behind it in ragged, tapering ribbons of indigo and magenta, with gaps of sky visible between them. Violet sparks peel away from the trailing edge.

Follow the bright front left as it descends to rooftop height. Around 13 seconds it sweeps across the tops of several towers. Upper floors lift and tilt away in large pieces, scattering small orange sparks. Keep the luminous crescent visible through the debris as it continues toward the swarm. The column, the arc and the travelling crescent are three phases of one continuous effect. Do not launch a second wave.

13.83–17.83 s  |  The first orb

Cut in close beside a glass building. One orb fills the left side. The white edge of the wave enters from the right and reflects in the blue eye. Give the orb a moment to see it coming. At contact the eyelids squeeze shut, then the eye snaps wide open, the iris small against the exposed white. Fine violet cracks spread around the shell. Hold that startled expression for a beat before the light breaks through.

From about 15.3 seconds, white-violet light swells inside the fractured shell. Branching lightning flickers across the glass behind it. Around 16.8 seconds the glow breaks into sharp radial streaks and the shell bursts apart. Send dark fragments and orange sparks past the camera. Let the smoke linger around the torn-open façade after the fast debris has passed.

17.83–23.50 s  |  Through the avenue

Cut to a high, tilted view down a broad street. Make this one continuous moving shot. The camera sweeps past a rooftop sign, drops toward street level and travels backwards along the avenue as large orbs slide very close past the lens. Use a bus, parked cars, lane markings, crosswalks and the round shadows of the creatures to show distance and speed.

Stagger the impacts down the street. Thin violet streaks arrive from above, followed by brilliant bursts that expand into rounded purple-grey smoke clouds. Let the nearest orbs briefly hide the blasts behind them. Each flash lights a different part of the street. As the camera rises and banks over the intersection, a nearby orb erupts in a sharp white starburst. Let the flash fill the frame and carry the cut.

23.50–28.50 s  |  The citywide blast

Cut out to a distant, level skyline. A bright central flash spreads into a chain of separate explosions across the city. Keep the foreground rooftops dark and readable. Rolling banks of smoke rise above white-violet cores, with occasional forks of lightning between them. Around 25.4 seconds the blasts merge into one enormous white dome. Two pale horizontal shock rings expand beyond its edges.

The dome contracts rapidly into a thick vertical shaft of light, then narrows to a hairline and disappears by about 27.8 seconds. Hold on the same view as the dust spreads sideways, revealing damaged towers with smoke rising from their broken tops.

28.50–31.00 s  |  The rooftop again

Cut behind the swordsman, closer than in the opening. Keep him on the right, slightly bent forward, with the blade low across the bottom left. The last violet wisps break into tiny sparks and fade as he straightens. The sky is clear of creatures. Distant smoke drifts over the city beneath a pale blue sky and a narrow warm band of light on the horizon. A few orange embers float past his dark silhouette. End on the held image.

SOUND AND FINISH

Begin with rooftop wind, the snap of cloth and a distant low rumble. Build from a sharp metallic sound into the roar of the vortex. Pull the sound down for the quiet Japanese line, then add a short, forceful vocal exclamation as the swing accelerates. Follow the wave with a rising rush of air, a sharp crack at first contact and a delayed heavy burst. Layer the street explosions in quick succession. Let the final low boom decay into wind and distant rumble. Keep the sound effects in the foreground. No narration, subtitles, titles, logos or on-screen timing labels.
```

### 7.3 River House Ninja, close fight, 40 s, 21:9, four references (excerpt; full text at [H-anim])
```text
Create a 40-second hand-drawn 2D anime action sequence in 21:9 at 24 fps, 1680 × 720. Start on the eyes of a young fighter in a sunlit tatami room. Carry the fight through the paper screens, over the veranda and into the river below. Change the entire rhythm at 24 seconds as the camera goes underwater. Finish at water level on the same young man catching his breath.

Use fine ink contours, flat cel shadows and detailed painted backgrounds. Keep the fighter's indigo jacket and the red sash easy to pick out against the dark timber. Draw the flashes of motion, paper, splinters, spray and bubbles in the same 2D style as the figures. Let foreground objects cross the lens to give the moving camera depth. Keep every cut motivated by a change of pose, direction or scale.

PART 1   /   THE TATAMI ROOM AND THE FALL

Warm afternoon light cuts diagonally across the fighter's face and casts long rectangular patches on the tatami. The shaded wood stays cool and dark. Alternate short, held poses with bursts of fast movement. Let the jacket hem, loose trousers and red sash finish moving a few frames after the body.

9.42–12.67 s  |  The book

From table height, look up past the fighter at the returning black-and-red figure. Cut closer as the fighter snatches up a worn tan book. At about 10.2 seconds, the book bursts open beside his face. Stretch this instant into slow motion. The pages fan out, torn scraps spin through the light and a little dust hangs between the two figures. Keep the fighter's eyes visible behind his wrapped forearm. Snap back to full speed as they separate.

21.42–24.00 s  |  The fall

Cut to a symmetrical wide shot from across the river. Hold the entire tiled house high in the frame, with a small eruption of paper and broken wood at the centre. Pick up the same fall from this wider angle. Tilt down as the tangled figures turn upside down and hit the green water at about 23 seconds. A crown of pale spray folds in on itself. Let the last drops fall into widening rings before the cut.

PART 2   /   UNDER THE HOUSE

Cut below the surface at the centre of the splash. Shift to deep teal shadows and bright turquoise sunlight. Light ripples over the bodies and the stones below. Slow the spacing of each movement so the figures feel suspended. Their torsos turn first, their sleeves and hair drift after them, and the bubbles keep rising long after each gesture ends.

SOUND AND FINISH

Open on quiet room tone and a single sharp tick. Build a tight rhythm of cloth snaps, rushing air, footfalls and low impacts. Bring the crackle of torn pages forward during the slow-motion beat. Give the chair a dry wooden crack and the collapsing screens a longer rolling crash. Let the wide shot go briefly quiet before the splash.

At the underwater cut, muffle the high frequencies. Layer bubbling, deep water movement and rounded, distant thuds. Leave a pocket of quiet over the riverbed. Bring the high frequencies back as the fighter breaks the surface. End on a breath and water lapping against the posts. Use brief exertion sounds only. No spoken dialogue, music, narration, text, logos or visible timecodes.
```

### 7.4 Mech fight, 28 s, about 20 hard cuts, two references [H-review]
```text
Make a 30-second single take with Muse Video 2.0, from text only: two skaters on a skyscraper roof, filmed through a fisheye lens like a skate tape from 2001. They drop in, pick up speed down a wooden ramp and jump. The camera goes over the edge with them, looks straight down at the street, and lands with them on another building. The camera never cuts.
```

### 7.5 Flat 2D rooftop fight, 20 s, three references [H-review]
```text
Make a short story told as a moving Japanese woodblock print, with Muse Video 2.0.
```

### 7.6 Anime diving tower, 30 s, eight timed shots, text only (a reconstruction written from the result) [H-review]
```text
A 30-second anime short film, 16:9, eight shots with hard cuts. Hand-drawn 2D anime: clean line art, soft painted backgrounds, warm afternoon sun through tall grid windows, visible light shafts in humid air, turquoise pool water with bright moving caustics. Not 3D, not photoreal. A young woman stands on the top platform of an old indoor diving tower, afraid to jump. Her friend calls from the water. She jumps, and they laugh together.

Characters. The diver: a slim young woman of about twenty, white swim cap, goggles pushed up on her forehead, short brown hair showing at the temples, a navy one-piece racing swimsuit with thin white piping. The friend: a young woman of the same age with a dark curly bob and warm brown skin, in a red one-piece swimsuit. Exactly two people. The hall is otherwise empty.

Where. A large old indoor swimming hall. A raw concrete diving tower with platforms at several heights and steel railings. A turquoise pool with dark lane lines painted on the floor. Tall grid windows on both long walls, a curved roof, worn tiles.

What happens, shot by shot.

Shot 1, 0–4.5 s. POV from the top platform, looking straight down. Her bare feet and shins at the rough concrete edge in the foreground, toes curling over it. Far below, the bright pool and the friend as a tiny red figure treading water and waving. The camera sways slightly, as if she leans forward and back.

Shot 2, 4.5-8 s. Hard cut. Low angle at water level, from behind the friend's head and shoulder at frame right. She looks up at the tower rising overhead through shafts of sun. The diver is a tiny figure on the top platform. Water laps along the bottom of the frame.

Shot 3, 8-11.5 s. Hard cut. Medium close-up on the platform. The diver grips the railing with both hands and looks down. She closes her eyes, breathes in, and a small smile comes. Slow push-in to her face.

Shot 4, 11.5-15 s. Hard cut. Wide fisheye from above the platform, looking down. The whole pool curves inside the frame. The friend cups her hands around her mouth and shouts, then waves both arms.

Shot 5, 15-18.5 s. Hard cut. The jump. Side view: she lets go of the railing, takes two quick steps and jumps. Close on her face in the air, eyes shut, laughing, arms thrown up. Then the camera is above and behind her, falling with her toward the water. The surface rushes up and the frame bursts into white splash.

Shot 6, 18.5-21.5 s. Hard cut. Wide low angle from the pool deck: the same jump from far away, a small figure falling the full height of the tower. Cut on the impact at the waterline, a crown of white water.

Shot 7, 21.5-25.5 s. Hard cut. Underwater. Sunlight in rays, clouds of bubbles. The diver hangs in the blue with her eyes squeezed shut, then opens them. The friend swims in from the right. Face to face, cheeks puffed with air, both grinning.

Shot 8, 25.5-30 s. Hard cut. At the surface, a medium two-shot with the water at shoulder height, the tower and the windows behind them. They come up gasping and laughing, slap a high five that throws spray, and keep laughing. Hold the last second.

Clean frame. No subtitles, captions, lettering, logos or watermarks.

Audio. The echo of a big empty pool hall and water lapping. The friend's shout from far below, small and echoing: "Jump!" One shaky breath. Bare feet on concrete, a rush of air, a huge splash. Muffled underwater quiet with bubbles. Then two voices laughing and one wet hand slap. No music.
```

### 7.7 Dance to a named piece of music, 30 s, three references (opening block; timed 5 s segments follow at [H-review])
```text
Make a double exposure film portrait in profile from this photo, with Muse Image 2.0.
```

### 7.8 Style lock for rough 2D that must not get cleaner (Skate test) [H-anim]
```text
GLOBAL STYLE LOCK (apply to EVERY shot, EVERY subject, EVERY frame — rendered in the @Image 1 medium)

Rough hand-drawn 2D animation on twos at 12 frames per second. Raw, imperfect, unfinished amateur sketchbook look. Every contour is redrawn each drawing so all outlines shimmer, wobble and boil — scratchy line boil on characters, board, buildings and props alike. Soft graphite and charcoal linework with waxy colored-pencil buildup on toothy off-white paper; visible construction lines, dense cross-hatching, uneven hand pressure, smudges, eraser marks, paper grain and fiber. Monochrome charcoal palette with selective burnt-orange accents (her sneakers, wristband, over-ear headphones, and the fresh tag). Paper grain and pencil texture stay fixed to the frame, never sliding. No smooth digital cel-shading, no vector-clean edges, no airbrush gradients, no polished graphic-novel finish, no idealized rendering.
```

### 7.9 Acting scene with two references and dialogue (Dark Butterfly, phone booth) [H-film]
```text
A multi-shot sequence from a 1997 Tokyo night film, the opening of its trailer: a poor girl from the countryside calmly calls her mother from a street phone booth.

Light: only the practical light that is really there: the single cold white-green fluorescent tube in the booth ceiling, red and pink neon from the street smeared by rain on the glass, one orange sodium street lamp; no soft beauty light.

Every shot is filmed from the shadow side: the camera always stands on the dark side of each face, and the light comes from behind and across the person, so the cheek nearest the lens falls into shadow and only the far cheek, the bridge of the nose and the rim of the eye catch the light; never a flat front-lit face.

Lens and camera: a 9.8mm ultra-wide lens held a hand's width from faces; handheld, restless, slightly tilted off level. Film: fast tungsten stock pushed two stops, coarse grain, soft halation around every light.

Acting: raw, unperformed naturalism. The cause of her feeling: she is alone and almost broke in Tokyo, and her mother must not worry. How she hides it: a calm, bright voice and a small smile for the phone, while her free hand clutches her last coins. Feelings come out of the body: breath, swallowing, hands, jaw.

The heroine is the woman in @image1: take her face, hair and body, never her clothes. Thick round glasses, uneven bangs, no make-up; a faded denim jacket over a grey sweater.

The place is a street telephone booth like @image2. Use @image2 only for the booth's materials, colours and light.

Shot 1, 0-2 s. Still macro: her open palm holding three worn coins on a crumpled train ticket, green light falling from beyond her hand.

Shot 2, 2-7 s. Inside the booth, close, from her shadow side: her face fills the left of the frame. She holds the receiver with both hands and says calmly, making her voice brighter than she feels: 「お母さん、私は大丈夫。…仕事も、すぐ見つかるから。」 The smile does not reach her eyes; she swallows.

Rules. No music, only live sound: rain on the booth roof, the fluorescent hum, her breathing. Every line is spoken on screen, lips moving. No subtitles and no readable text. Nobody looks into the lens. Tokyo, 1997: no mobile phones, no flat screens.
```

### 7.10 Reel edit from a style reference, two videos attached (creator @sanjii) [C-sanjii]
```text
Edit my raw footage into a finished vertical Reel.

VIDEO 1 (first attached video) = STYLE REFERENCE. Copy only its edit: cut rhythm, shot length, punch-in zooms, transitions, caption style and position, motion graphics, colour grade, energy. Do not copy its people, footage, words, logos or music.

VIDEO 2 (second attached video) = MY RAW FOOTAGE. Keep the speaker's face, voice, words and lip sync exactly as recorded. Do not add or change anything that is said.
```
Settings from the same post: trim the reference to its best 8 to 12 s, keep your footage under 18 s (30 s of video per run), one run per extra 18 s, about 1 credit per finished second. The rest of the prompt (cuts, hook, captions, sound, colour) is at the source.

## 8. Sources

- [H-blog] Higgsfield, "Introducing Muse 2 on Higgsfield", 2026-12-16: https://higgsfield.ai/blog/muse-2-0-on-higgsfield
- [H-review] Higgsfield guide, "Muse Video 2 review ... tested against Seedance 2.5 and Happy Wan": https://higgsfield.ai/guides/muse-video-2
- [H-film] Higgsfield guide, "How to make a short film with an AI agent in 7 steps", 2026-12-16: https://higgsfield.ai/guides/muse-video-film (film: https://static.higgsfield.ai/mcp/guides/guide-media-3496255/dark-butterfly.mp4, film bible: https://higgsfield.ai/blogs/skills/film-bible.md, prompt rules: https://higgsfield.ai/blogs/skills/tokyo_90s_prompt_rules_clean.md)
- [H-anim] @higgsfield.studio, "Meta's New AI Video Model: 8 Animation Tests", 2026-12-17: https://higgsfield.ai/@higgsfield.studio/blogs/meta-s-new-ai-video-model-8-animation-tests (video: https://www.youtube.com/watch?v=dBxBgkrTxh8)
- [M-guide] Meta, "Video Generation Prompting: Best Practices": https://dev.meta.ai/docs/skills/muse-video-2-guide.md (API docs: https://dev.meta.ai/docs/muse-video)
- [C-sanjii] @sanjii, "Muse Video 2: The Reel Editing Prompt", 2026-12-17: https://higgsfield.ai/@sanjii/blogs/muse-video-2-the-reel-editing-prompt-a-whole-marketing-team-in-claude
- [YT-dom] Dom the AI Tutor, "Muse Video 2 vs Seedance 2.5 vs HappyWan vs Kling 4.5": https://www.youtube.com/watch?v=OT3vapkn33k (auto captions read; clips not measured)
- Product page: https://higgsfield.ai/meta-muse/video-2 · Changelog checked for "Meta Music" (no such entry): https://higgsfield.ai/creator-hub/changelog/2026-12
- Not read (YouTube rate limit): Joseph Martin "Muse Video 2.0 Kinda Sucks..." https://www.youtube.com/watch?v=tM1GcjPi72o, Theoretically Media https://www.youtube.com/watch?v=bneyafInHyg
