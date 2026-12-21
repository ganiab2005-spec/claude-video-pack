# Craft notes, round 2 (research 2026-12-09)

Adds to `research.md`. [S n] = source n at the end. [D] = working default, tune by eye.

What could not be confirmed:
- No named lyric-edit creators could be verified (search gave trend roundups, not accounts).
- No Kazakh or Turkic song-edit tutorials were found; only news about Kazakh songs trending on TikTok [13].
- No published numbers for Deep Glow, S_Shake, Twixtor, CC Lens or graph-editor influence %; they live in videos only.

## 1. Which word becomes the hero

A study of 20 tutorials and 50 lyric videos sorted word stylings into ten types across two sources: the words themselves and the voice [S 1]. Use it as the pick list, in this order:

| the word is... | what editors do | Aspan |
|---|---|---|
| sung loudest (high energy) | biggest size; quiet words go small | hero size, 55–95% width |
| held long (energy above threshold for >30% of the word) | stretch or repeat it | wider `tracking` (not keyframable yet: two items) |
| pitch going up / down | vertical move or trail | `letters` mode `rise` / `fall` |
| vibrato (4–8 Hz wobble in the voice) | pulse or slight distortion | slow scale pulse (not in Aspan as a preset; use keyframes) |
| a concrete thing (moon, horse, bread) | show the picture of it | make it the object wipe or a plate element |
| a metaphor (steel for strength) | show the object it maps to | same |
| a colour (blue, gold) | that font colour | `color` |
| a size word (big, tiny) | font size | size |
| an emotion (sad, sweet) | font family or colour | the script family |
| a motion word (fly, fall, shake) | animate it as it says | matching entrance |

Rules that follow from it:
- Both the voice and the meaning can pick the hero [S 1]. When they disagree, take the word the singer leans on (loud or held) [D].
- Keep the rest of the line still while the hero moves; moving every word differently kills the hierarchy. [S 2]
- One or two families, weight does the hierarchy. [S 3]
- Mark the hero words on the lyric sheet before building anything. [S 4]

## 2. Text design patterns

- **1–2 lines on screen at a time**, not a page of lyrics; each word may be up only 1–2 s. [S 5]
- **Vary size, position and angle per line**; the first real lyric video (Prince, 1987) moved words up, down and across at different sizes. [S 5]
- **Mask reveal in the singing direction**: a polygon mask over the word moves the way the phrase is sung and uncovers it as it goes. [S 5] In Aspan: `"layer": {"keyframes": ...}` with a mask; the `key_box` box-reveal also works.
- **Texture inside letters**: a plate or footage (water, flowers, sky) shown only inside the letters. [S 5] Aspan: box-reveal with `color: "rgba(0,0,0,0)"` is the nearest; a true text matte is not in Aspan yet.
- **Echo trail** (a fading trail of copies behind a fast word): AE Echo, Echo Time = −1/fps, then halve it and double the echo count; at 24 fps that is about −0.021 s; Decay 0.5 halves each copy's opacity; use Blend, not Add (Add blows out to white). Put it on a precomp, and keep the layer alive past the move or the trail cuts off. [S 6, 7] Use on one fast word per reel at most [D]. Not in Aspan yet.
- **Outline + fill duplicate** (hollow copy offset behind the solid word): no sourced numbers [D]: outline 2–4 px at 1080 w, offset 8–20 px, 40–70% opacity. Not in Aspan yet.
- **Readability check**: watch muted at phone size. [S 4] Size on the phone = source px × (display width / 1080): a 72 px word shown 360 px wide reads like 24 px. [S 9]

### Safe zone for 9:16 (1080 × 1920)
The sources disagree, so take the strict ones [S 10]:
- top ~250 px and bottom ~340 px: no text;
- bottom up to ~670 px holds the caption, name and audio line, so keep hero words above it;
- right ~120 px: the like/comment buttons;
- side margins ~48 px.

## 3. Story and pacing

- **Fast, fast, hold**: a few quick changes for energy, then one shot held over 2–3 beats for an intimate or tense moment, then quicken again. [S 11]
- **Before the chorus**: longer holds (about 4 beats), then a bold change exactly on the drop / first chorus line. After the drop, changes tighten (about every 2 beats); slow again at the end. [S 12]
- **Calm intro/outro**: change on bar starts; save every-beat changes for the chorus. [S 12]
- The beat counts above come from montage edits; for this style read them as plates per line (see SKILL.md §1).
- **Words and story lead, not the beat grid**: lyrics, plot turns and emotional shifts decide the cut; auto beat-cut tools can't pick the right moment for a line. [S 12] (Same as the measured reference: changes follow line starts.)
- **Tension and release**: tighten cuts and framing to build, then let go with a longer shot, quieter frame or empty space. One energy level the whole way loses attention. [S 14]
- **Save the big transition** for the chorus or drop; basic fades and wipes elsewhere. [S 15]
- **Sequence the pictures as a story** [D]: establish place (wide), then the character, then the detail (hands, eyes, object), then the wide again for the last line. Keep one character and one palette so a viewer reads it as one story.
- **The last line** [D]: drop the picture (fade to black or to the plate's darkest colour), let the last word hold alone 1.2–2 s, and leave 0.5–1 s of silence or ring-out before the loop point.

## 4. Animating the still plates

### Layers and parallax
- At least 3 clearly separated layers, each with texture; flat colour hides movement. [S 16]
- Extend each back layer under the one in front (sky under the mountains) and test by nudging each layer: no gaps should show. Patch as little as possible. [S 16]
- Avoid hair flyaways and glass in cut lines; they cut badly. [S 16]
- AE camera rig starting point: layers ~500 px apart in Z (500 / 1000 / 1500 / 2000), scaled back up to fill; camera X-rotation −5° → +4° over the move; DOF blur 300% with focus distance keyframed. [S 16]
- Without a camera: subject +10% vs background +5% over the shot [S 17]. That is the floor; the reference goes to 2x.
- Start from a wide, deep-focus picture; you crop in as you move. [S 16]

### Overlays
- **Snow / particles**: two passes in Screen mode, far pass = many small flakes, near pass = few large ones, and both must move with the camera. [S 18] Aspan: `overlays` item with `"blend": "screen"` (the engine has screen and multiply).
- **Dust, light rays, fog, bokeh**: stock overlays on top in Screen; the quickest way to make a still breathe. [S 17]
- **Light flicker** [D]: opacity wiggle on a warm light/glow layer, 3–6 Hz, ±8–15%. Keep it to light sources (lamp, fire, window).
- **Hair and cloth**: cut the hair or cloth to its own layer, keep a base copy under it so no gaps show, apply Turbulent Displace with Evolution keyframed (rising) and tune Amount/Size by eye, or a feathered mask on an adjustment layer. Mesh / Bezier Warp gives more control. [S 19, 20] Starting values [D]: Amount 10–25, Size 40–80, Evolution +90°/s. Puppet pins: sparingly. [S 17] Not in Aspan yet.
- **Depth map** (AE Displacement Map / Depth Scanner, which runs Depth Anything v2) [S 21]: blur the map first (research.md). Edge stretching comes from the fill behind the layers, so fix it by separating and inpainting, not by lowering the move. [S 22]

### Motion blur
AE defaults 180° shutter / −90° phase are right for most moves; set phase to 0 when text must land sharp on its last keyframe. [S 23]

## 5. Asking the image model for plates that animate

From Google's Nano Banana guides [S 24, 25]:
- Make one approved **anchor image** of the character first; reuse its exact description and the image in every later prompt.
- End every prompt with a **keep clause**: "Keep the character's face, outfit and palette identical. Change nothing else."
- Make one change per turn and branch from the master in 1–2 steps; quality softens across long chains.
- Give each reference image a **numbered role** (1 = character, 2 = palette, 3 = place) so details don't leak.
- Describe the empty area **positively**: "clean evening sky across the upper third, empty for text", not "no clutter". Keep negatives for things like "no text, no watermark".
- State the ratio (9:16) in the prompt and keep it when editing.
- For layers: ask for a clean background plate and the subject on a separate layer, or decompose afterwards.
- Lock the light by naming its source ("lit only by the low sun from the left").
- Add [D]: "deep focus, everything sharp" for clean cut-outs.

## 6. Mistakes and taste

- Heavy plain glow everywhere and too much shake: shake should hit, not annoy; it can cause motion sickness. [S 26] (The measured style uses no shake at all.)
- Too many transitions and effects make an edit cluttered. [S 15, 27]
- Presets used as they come; adjust each one. [S 28]
- Black edges in moving clips: mirror or overfill the edges. [S 28]
- Other styles' numbers, for when the user asks for a shakier edit (do not use in the clean style): Alight Motion Oscillate defaults 2 Hz / 25 px, sine; ramp Magnitude from 0 for a shake transition; Triangle wave for zig-zag. [S 31]

## Sources
† = read through a search summary, page not opened.
1. Visual Lyrics (anonymous, 2026): https://augmented-design-capability-studio.github.io/assets//publications/2026-03-visual-lyrics/visual-lyrics.pdf
2. https://www.capcut.com/features/how-to-make-kinetic-typography-capcut-workflow
3. https://wyzowl.com/kinetic-typography/ †
4. https://hera.video/blog/kinetic-typography-video-generator-guide †
5. https://www.adobe.com/creativecloud/video/discover/how-to-make-a-lyric-video
6. https://helpx.adobe.com/after-effects/using/time-effects.html
7. https://community.adobe.com/t5/after-effects/can-echo-effect-stay-visible-for-longer/m-p/12088279
9. https://open-design.ai/blog/kinetic-typography-readability/
10. https://www.lilachbullock.com/ideal-size-instagram-reels-avoid-cropping/ ; https://www.revid.ai/instagram-reels-safe-zone ; https://brand-qa2.canadiantire.ca/en/ctr/design-system/omni-channel/motion/margins-and-safe-space.html
11. https://www.capcut.com/create/music-video-pacing-emotional-montage-rhythm †
12. https://chatcut.io/blog/how-to-make-a-video-montage ; https://cursa.app/en/page/beat-based-editing-in-capcut-syncing-cuts-transitions-and-motion-to-music †
13. https://tengrinews.kz/curious/kazahskaya-narodnaya-pesnya-razdaet-stilya-sredi-molodeji-584220/amp/
14. https://dreamengine.com.au/tips-and-resources/learning-the-art-of-video-editing †
15. https://tensorpix.ai/blog/visual-tricks-lyric-videos
16. https://www.provideocoalition.com/animating-parallax-images-in-after-effects-and-apple-motion/
17. https://www.premiumbeat.com/blog/animate-2d-photo-in-after-effects
18. https://www.diyphotography.net/make-snow-photos-videos-using-adobe-effects/ †
19. https://creativecow.net/?p=243843 †
20. https://aejuice.com/blog/how-to-animate-a-cape-in-the-wind-in-after-effects/ †
21. https://aescripts.com/depth-scanner-lite †
22. https://pixverse.ai/en/blog/parallax-photo-animation
23. https://www.provideocoalition.com/tip_create_cinematic_motion_blur_in_after_effects_and_in_life/amp/ ; Adobe AE manual †
24. https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
25. https://blog.google/products/gemini/prompting-tips-nano-banana-pro/
26. https://www.capeditcut.com/fix-7-common-capcut-editing-mistakes-to-instantly-improve-your-videos/ †, page did not load
27. https://videvo.net/blog/?p=39248 †
28. https://www.makeuseof.com/video-edits-tips-for-beginners/
31. https://guide.alightmotion.com/effects/oscillate
