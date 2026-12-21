# Keyframes in Nano Banana for anime action (round 2, 2026-12-18)

Read this before writing any image prompt for a start frame, an end frame, a sheet or a storyboard grid.
Digest of `research/round2-keyframes.md` (all sources, status per item, 35 verbatim prompts K1–K35, which
are entries 55–89, now in `prompts/keyframe.md`) plus the frame advice from `research/round2-tutorials.md`.
Nothing here was generated on the user's account. Lines marked UNTESTED are assembled from sources.

## 1. Size and ratio first (this caused the 24:43 clips)

- The "9:16" preset of Nano Banana Pro, 2 and 2.1 is 768x1376 / 1536x2752 / 3072x5504, which is 24:43.
  Only **Nano Banana 3** returns real 9:16 (756x1344, 1530x2720, 3060x5440). Pixel sizes are Google's
  table; the ratio arithmetic is ours. https://ai.google.dev/gemini-api/docs/image-generation
- The video model copies the start frame's ratio, so a 24:43 frame gives a 24:43 clip (own lesson).
- Higgsfield defaults (`higgsfield model get`): `nano_banana_3` and `nano_banana_2_1` default to
  `aspect_ratio auto`; `nano_banana_pro` and `nano_banana_flash` default to `1:1`. With an image attached
  the model copies the input image's size unless told otherwise, so an end frame edited from a 24:43 start
  frame stays 24:43 without any warning. Older models sometimes ignore the ratio on edits:
  https://discuss.ai.google.dev/t/gemini-3-1-flash-image-preview-ignores-imageconfig-aspect-ratio-and-reshuffles-layout-on-background-edit/128031
- Rule: use `nano_banana_3`, pass `--aspect_ratio 9:16` on EVERY call (edits too), and check the pixel
  size of every keyframe before spending video credits:
  `ffprobe -v error -show_entries stream=width,height -of csv=p=0 frame.png` (width*16 must equal height*9).
- Fixing an existing 24:43 frame, safest first: crop (1536x2752 scaled to 1080 wide is 1080x1935, cut
  15 px); `outpaint` to 9:16; regenerate in `nano_banana_3`.
- Resolution: 2k (1530x2720) already exceeds 1080x1920. NB3 generates natively at 1k and 2k; 4k and 8k are
  upscales. No source shows that a 4k start frame improves the video. Cost on this account at 9:16
  (`generate cost`, 2026-12-18): `nano_banana_3` 0.5 / 0.75 / 2 credits for 1k / 2k / 4k;
  `nano_banana_pro` 2 at 2k. Re-check; Higgsfield's blog lists higher prices.

## 2. Same character in every frame

- One reference covers one viewpoint. With only a front reference the model invented the back; a back
  reference fixed it (SHOWN, NB2). For a hero who is only ever seen from behind, the reference that
  matters is a **back view** (helmet, veil, cloak, shoulder baldric), and the identity list is costume details.
  The last step is our inference. https://runware.ai/docs/models/google-nano-banana-2/guides/character-consistency
- "Describe what changes, not who", then name the details: "Keep her face, [detail], and [detail]
  identical." (same source; K4–K6).
- Give each reference a role and say what not to copy ("Label reference images by role, and what not to
  copy"). https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
- The sword gets its own reference image. Props in a character's hand drift on a turnaround (CLAIMED):
  https://invideo.io/faq/how-do-you-use-front-side-and-back-reference-renders-to/
- Iterate a few edits in one chat, then branch every new shot from the approved master in a fresh call:
  "branch variants in 1–2 hops from your sharpest master instead of long chains" (same Cloud guide).
- The first approved hero frame is attached to every later keyframe as the style reference (SHOWN):
  https://higgsfield.ai/blog/how-to-turn-manga-into-anime-with-ai
- A sheet per state: a damaged-costume sheet puts the damage on the hero before the fight starts (SHOWN,
  `manga-to-anime` skill, library D2).
- Limits per Google: NB3 / 2.1 / 2 take up to 14 images (10 objects + 4 characters); Pro up to 14
  (6 objects + 5 characters + 3 style).

## 3. Start frames that animate

Two tested schools exist. They disagree, and nobody compared them on one shot.

| School | What the frame shows | Source | Use it for |
|---|---|---|---|
| Calm frame | "think of frame one as the calmest moment. Faces, outfits and weapons should be clear", "full-body, sharp, with room between them to move" | Zeoside, Kling 4.5 anime, SHOWN: https://www.youtube.com/watch?v=JjJt8c5g8nE | Wides, set-ups, shots with a start+end pair |
| Mid-action frame | The instant just before the event, with a visible gap the first movement closes; prompt says "From the very first frame EVERYTHING is already moving at full speed: no hold, no hover, no slow start" | CyberJungle, Kling 4.5, SHOWN (library entries 38–40 = T2–T4); The Sketch Lab PDF (entry 47 = T11) | Single hits, 3–6 s action clips where a slow start kills the shot |

Open question (untested by the user): the user's weak, slow clips came from calm frames plus a short
prompt, so the first test for a clash shot is a mid-action frame with a gap. One 480p draft each way settles it.

Common to both:
- Whatever must appear in the clip is visible in the start frame. A mask hidden in the start frame was
  drawn wrong later (Zeoside). A Happy Wan start frame "only protects what is visible in it":
  https://www.youtube.com/watch?v=fDeu6fJuZLI (11:16).
- The whole blade, both hands and the feet are inside the frame, with empty frame where the motion goes.
  "full-body action from a cropped character" fails (CLAIMED): https://crepal.ai/image-to-video/anime
- The frame is sharp and still: no motion blur, no speed lines, no dust cloud baked in. Vidu lists "images
  with strong motion blur already baked in" among inputs that fail (CLAIMED):
  https://www.vidu.com/blog/image-to-animation-ai . Not tested on Kling 4.5. A mid-action frame is a sharp
  drawing of a moving pose, not a blurred one.
- No hatching or line noise in the keyframe; it comes back as flicker. Night + rain + neon gave a muddy
  look, and one bright even light line fixed it (SHOWN, D2).
- Reel safe zones on 1080x1920: keep the top 14% and the bottom 35% free of key detail (CLAIMED):
  https://www.hopperhq.com/blog/instagram-reel-size/

## 4. End frames

- Make the end frame by editing the start frame, never by a new generation. Google's template (K10):
  "Using the provided image, change only the [specific element] to [new element/description]. Keep
  everything else in the image exactly the same, preserving the original style, lighting, and composition."
- One change per turn, and end with a keep clause ("Keep the architecture, lighting, rug, and camera angle
  unchanged. Change nothing else.") (Cloud guide).
- The end frame is the result state of one physical change (a cracked mask in the Kling 4.5 tutorial; a
  snapped blade for this user). The flying shard and the snap belong in the video prompt.
- When to use an end frame at all (SHOWN in two real Kling 4.5 runs, D2): **start-only for big physical
  action; start+end for camera moves and small character moves; never an end frame across a cut**; no very
  different end pose on a 3–4 s clip. Start+end timing is unpredictable: one 6 s clip stood still for 4.7 s
  and did the whole charge in the last second; others finished early and froze for 2 s. Contact-sheet the
  clip at 3–4 fps and pick in and out points from the frames.
- If the model cannot bridge a pair, add an in-between frame or pick two closer frames (Higgsfield manga
  tutorial). Both frames must have the same size and ratio.

## 5. Storyboard grids and manga pages

- The word "manga" asks Nano Banana for a page with panels (CLAIMED):
  https://anifusion.ai/blog/en/mastering-nano-banana-pro-comic-manga-generation
- Grid size: 3x3 is the tested ceiling for holding style (SHOWN: https://www.youtube.com/watch?v=zRtEovFgFjs);
  a grid shares one image's pixel budget and works up to 4x4 (SHOWN: https://minimaxir.com/2025/12/nano-banana-pro/).
  Generate grids at 2k or 4k with `thinking_level high`.
- Continuity line (K18): "Strict continuity across ALL shots: same subjects, same wardrobe/appearance, same
  environment, same time-of-day and lighting style. Only action, expression, blocking, framing, angle, and
  camera movement may change."
- Resting-point rule (K17): "Each frame must represent a resting point [...] only describe the final camera
  position and what the subject is doing, never the motion itself." https://www.willienotwilly.com/contact-sheet-prompting
- Getting a panel out, two real routes:
  - Repaint (K20): attach the grid and ask "The keyframe 1 of the scene，16:9 aspect ratio, full frame, no
    letter boxing, no black bars" (swap the ratio). Sharper, but it "might go a little rogue".
  - Crop, upscale, expand to 9:16, then one fix per edit. Keeps the exact drawing; this is what
    Higgsfield's own manga tutorial does.
  Round 1 said "regenerate each chosen panel"; both routes are valid, pick by whether the exact drawing matters.
- A real manga panel before animation: remove speech bubbles and SFX lettering ("Text left in a frame can
  warp once it moves"), "keep every line and the composition unchanged", "replace screentones with flat
  shadow", colour as flat cel-shaded anime with each character's colours listed (Higgsfield manga tutorial).

## 6. Camera and lens wording that was tested

| Wording | Result | Source |
|---|---|---|
| "Over-the-shoulder shot from directly behind the protagonist. Camera sits just behind the character's right shoulder, looking forward at [...]" | Most reliable of six shot types (Pro) | https://blog.segmind.com/camera-angle-generation-test-seedream-5-lite-vs-nano-banana-pro-across-6-shot-types/ |
| "Low-angle hero shot. Camera positioned at knee height, looking steeply upward" | Angle followed, identity looser | same |
| "Dutch angle (camera tilted 35 degrees)" | Tilt weaker than asked: ask for more than needed | same |
| "Overhead bird's-eye view, directly above looking straight down" | True top-down failed | same |
| "shot wide at 24mm" vs "shot on an 85mm lens" | Visible change of depth and compression (NB2) | https://runware.ai/docs/models/google-nano-banana-2/guides/prompting |
| "Extreme foreshortening makes the [object] in the immediate foreground appear massive [...]" | Shipped workflow text (Pro) | https://comfy.org/workflows/template_contact_sheet-step_2.app-dc4b3f6dab6e/ |

Over-the-shoulder from behind is both the most reliable angle and the one that keeps Khalid's face out of
frame, so make it the default hero framing.

## 7. Keeping panels, text and halftone out

- The words that bring them in: "manga panel", "screentone", "speed lines", "impact frame", "G-pen texture".
  Describe the drawing: "2D hand-drawn cel animation [...] ink contour lines, flat cel colour fills with one
  hard-edged shadow tone, painted backgrounds" (ITOKIRI look block, K28):
  https://higgsfield.ai/@adilinthewildtempo/blogs/itokiri-every-final-prompt-behind-our-kling-4-5-anime
- Google: describe positively, keep negatives for short exclusions ("no logos, no watermarks").
- Closing lines people ship: "full frame, no letter boxing, no black bars" (K20); "Borders: NONE. Tiles sit
  edge-to-edge with no visible gaps, lines, or dividers." (K21, for grids); "no text, no watermark".
- No controlled test of "single full-bleed illustration" against "manga" exists. Nano Banana has no
  negative-prompt parameter on Higgsfield.

## 8. Templates for this user (UNTESTED; every line traced in research/round2-keyframes.md)

CLI shape (read `higgsfield generate create --help` for how several references are passed):
`higgsfield generate create nano_banana_3 --aspect_ratio 9:16 --resolution 2k --image-references <back view> --image-references <sword> --image-references <approved hero frame> --prompt "..." --json`

**T1. Hero from behind**
```
Image 1 is the character's back view (design only). Image 2 is his sword (design only). Image 3 is the approved style frame (line and colour only, do not copy its pose or background).
The same warrior from image 1, viewed from directly behind, [standing / half-kneeling] on [place].
Camera sits just behind his right shoulder, looking forward at [what he faces]; his silhouette frames the left side.
Low angle, shot wide at 24mm, deep focus.
He is in the lower-left third with clean empty space on the right and above for the sword to travel.
Helmet with a chainmail veil; the head is turned away and what little of the helmet opening is visible is in deep shadow.
He holds exactly one sword, one blade, from image 2; the whole blade is inside the frame, straight, with a clear outline.
Keep his helmet, chainmail veil, cloak and shoulder baldric identical to image 1.
2D hand-drawn cel animation look: ink contour lines, flat cel colour fills with one hard-edged shadow tone, painted background.
A single full-frame 9:16 vertical image. Everything is sharp and still: crisp edges on the blade and cloak.
No text, no watermark.
```

**T2. Clash start frame.** Same roles and closing lines as T1, with:
```
Two warriors facing each other, the hero on the left seen from behind, the opponent on the right in the midground, facing him.
[calm version] The moment before contact: the hero lowers his centre of gravity with the sword raised and held still; the blades do not touch yet. Both bodies, both weapons and both pairs of feet are fully inside the frame with open space between them.
[mid-action version] Frozen in the middle of the swing: the hero's blade is one arm's length from the opponent's raised blade, a clear gap between the two edges; every edge is drawn sharp, no blur, no speed lines.
Camera positioned at knee height, looking steeply upward; slight Dutch tilt.
Exactly one sword, one blade, in each fighter's hand.
```

**T3. Blade-break end frame**, made from the approved start frame as the only image reference, with
`--aspect_ratio 9:16` passed again:
```
Using the provided image, change only the hero's sword: the blade is now snapped a hand's width above the guard, the broken edge jagged, and the broken-off piece lies on the ground at his feet.
Keep everything else in the image exactly the same, preserving the original style, lighting, and composition.
Keep the exact camera angle, both fighters' positions and all costume details identical. Change nothing else.
```
Per section 4, the break itself is big physical action: try start-only first and keep this frame for the
reaction shot that follows.

**T4. Grid to panel.** Board:
```
Image 1 is the character's back view, image 2 the sword.
Create ONE 3x3 storyboard grid image containing 9 keyframes of this scene: [nine one-line beats].
Strict continuity across ALL shots: same subjects, same wardrobe/appearance, same environment, same time-of-day and lighting style. Only action, expression, blocking, framing, angle, and camera movement may change.
Each frame must represent a resting point; describe the final camera position and what the subject is doing, never the motion itself.
All keyframes must be the exact same aspect ratio.
Borders: NONE. Tiles sit edge-to-edge with no visible gaps, lines, or dividers.
Do not include any words or text on the images.
```
Then extract by repaint ("The keyframe [N] of the scene, 9:16 aspect ratio, full frame, no letter boxing, no
black bars") or by crop + upscale + outpaint.

**T5. Wide night battlefield**
```
Image 3 is the approved style frame (line and colour only).
Wide environmental shot of [the battlefield] at night, the armies small in the frame.
Shot on a 24mm wide-angle lens, the full plain visible with deep focus and exaggerated depth.
Foreground: [broken spear, banner] large and dark at the bottom edge; midground: the two lines of fighters; background: hills and sky.
Lit only by cold blue moonlight and a few warm amber torches; no other light sources.
The upper third is open night sky; the lower 35% carries no key detail.
2D hand-drawn cel animation look: ink contour lines, flat cel colour fills with one hard-edged shadow tone, painted background.
A single full-frame 9:16 vertical image. No text, no watermark.
```

## 9. Repairing a broken video frame

Fast frames with a melted face or blade can be fixed one at a time: attach the bad frame plus a clean
close-up or the last clean frame, ask to edit only that part "and keep everything else exactly as it is",
and drop the fixed still over the bad frame in the edit (SHOWN on Kling 4.5, library entry 51 = T15;
https://www.youtube.com/watch?v=0pHRkRB-1lE 11:10). Works for a handful of frames only.

## 10. Not found by anyone (do not pretend otherwise)

Anime sword keyframes in Nano Banana; bent or doubled blades; faces hidden by helmet, veil or shadow (the
user's own round 1 wordings remain the tested ones); 4k vs 2k start frames; calm vs mid-action start frame
on one Kling 4.5 shot; vertical 9:16 examples (every source is 16:9 or 21:9).

## Lesson log (round 2 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 2, cause of the 24:43 clips. The "9:16" preset of Nano Banana Pro, 2 and 2.1 is
  768x1376 / 1536x2752, which is 24:43; only Nano Banana 3 returns real 9:16 (1530x2720 at 2k). On
  Higgsfield `nano_banana_3` defaults to `aspect_ratio auto` and Pro to `1:1`, and an edit copies the input
  image's size. Do: `nano_banana_3`, `--aspect_ratio 9:16` on every call including edits, check pixel size
  before video. This corrects the own lesson "make keyframes exactly 9:16", which did not say how.
  https://ai.google.dev/gemini-api/docs/image-generation
- 2026-12-18, round 2, references for the image model. One reference covers one viewpoint: a hero seen only
  from behind needs a back-view reference. Name the details to keep; give each reference a role and what
  not to copy; the sword gets its own reference image.
  https://runware.ai/docs/models/google-nano-banana-2/guides/character-consistency
- 2026-12-18, round 2, end frames. Made by editing the start frame with one named change and a keep clause.
  On Kling 4.5 (two real runs, `manga-to-anime` skill): start-only for big physical action, start+end for
  camera moves and small moves, never an end frame across a cut. Start+end timing is unpredictable (one 6 s
  clip stood still 4.7 s and did everything in the last second). Do: for the blade break try start-only
  first; contact-sheet every clip at 3–4 fps and pick in/out from frames.
- 2026-12-18, round 2, start frame content. Two tested schools: "the calmest moment, full-body, sharp, with
  room to move" (https://www.youtube.com/watch?v=JjJt8c5g8nE) and "frozen in the middle of action with a
  visible gap that the first movement closes" plus "From the very first frame EVERYTHING is already moving
  at full speed" (CyberJungle, library entries 38–40). Both shown on Kling 4.5; not compared. The user's
  slow clips came from calm frames. Do: test a mid-action frame on one clash shot.
- 2026-12-18, round 2, grids. 3x3 is the ceiling for style; a panel is taken out either by repaint (sharper,
  may change) or by crop + upscale + outpaint (exact). The word "manga" asks for a page with panels:
  describe the drawing instead ("ink contour lines, flat cel colour fills with one hard-edged shadow tone").
