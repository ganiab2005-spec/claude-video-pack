# How editors build lyric / text edits (research, 2026-12-09)

[S] = from a source, [D] = working default to test.

## Workflow
1. Cut the song to 10–25 s (one calm line + the hook). [D]
2. Find BPM yourself; auto-detect is often wrong (CapCut's own test read 133 and 80 for a 100 BPM song). Beat = 60/BPM s. [S] https://www.capcut.com/create/lyric-photo-video-beat-sync
3. Beat markers: AE "Convert Audio to Keyframes" + markers; CapCut Auto Beat. [S] https://www.makeuseof.com/video-edits-tips-for-beginners/
4. A marker per sung syllable: that is where text keys go.
5. One precomp per lyric phrase, not one comp for the whole song. [S] https://community.adobe.com/t5/after-effects-discussions/how-to-do-lyrics-animation-in-a-after-effect/m-p/10448876
6. Per picture: cutout, depth or layers, inpaint the gap.
7. Order: camera, text, transitions, accents, finish.
8. CapCut splits land ~2 frames late in export: cut 2 f early. [S] (CapCut lyric beat-sync page)

## Text behind subject
- Plate at the bottom, text in the middle, cutout on top. [S] https://www.capcut.com/resource/how-to-put-text-behind-a-person-in-capcut
- AE: duplicate plate, Roto Brush on the top copy. CapCut: Remove BG / Cutout on the top copy. Alight Motion: masked duplicate. [S] https://www.adobe.com/learn/after-effects/web/rotoscope-subject
- Hide only part of the word; a fully hidden word fails. Short words work best. Text colour contrasts with the background, not the subject. [S] https://dreamina.capcut.com/resource/text-behind-image-ai

## 2.5D
- Two or more layers moving differently; background slightly larger than frame; reduce separation if the outline doubles. [S] https://www.capcut.com/resource/choose-a-photo-parallax-workflow-quick-effect-or-depth-control
- AE camera rig: 35 mm camera, 4 s easy-ease move, animated focus. [S] https://photography.tutsplus.com/tutorials/create-a-realistic-camera-move-with-parallax--ae-453
- Depth map → Displacement Map (blur the map first). [S] https://www.premiumbeat.com/blog/2d-to-3d-in-after-effects
- Ingredients: layers or depth, camera motion, inpainting. [S] https://pixverse.ai/en/blog/parallax-photo-animation

## Kinetic text
- Entrances: per-letter random opacity, scale-down from huge, blur-in, slide with motion blur, typewriter. Bezier eases, fast start, long ease-out; never linear. [S] MakeUseOf, Adobe speed graph
- Hold ~1 s for a short word, 2–3 s for 4–8 words. [S] https://open-design.ai/blog/kinetic-typography-readability/
- One emphasised word; 2–3 families at most; contrast 4.5:1 (3:1 for large type). [S]
- Glow: duplicate, threshold, blur, add; bold weights take more glow. [S] https://schoolofmotion.com/blog/glows-after-effects

## Rhythm and transitions
- Picture every 1–2 bars when calm; words follow syllables, not drums. [S] CapCut
- Half a beat off (300 ms at 100 BPM) is visibly wrong. [S]
- Flash: white solid 2–4 f on a beat. Shake only on the first frames of the incoming clip. [S] MakeUseOf
- Motion blur on every moving layer. [S]

## Amateur tells
Too many effects, a static picture, linear keys, black edges in moves, too many fonts, low-contrast text, a fully hidden word, a doubled cutout outline, cuts off the beat or line, spelling errors, the word centred every time.
