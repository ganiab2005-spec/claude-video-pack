# Doodle Marker as a system

## Thesis
**A friend explaining with a marker in hand.** Every phrase is subtitled small, in the speaker's own words; the one
word that matters becomes a big hand-lettered word; and the speaker gets drawn-on props that act the idea out.
It feels human, local and funny, never corporate.

## Invariants
1. Small lowercase white subtitles on every phrase (Inter SemiBold ~36 px, chest height), cut phrase by phrase.
2. One hand-lettered key word per phrase (Pangolin caps, cream / yellow / mint, hard dark drop shadow, letters tilted).
3. (Optional, OFF by default) white line doodles that follow the head.
3b. STOP-MOTION BOIL on everything hand-drawn (words, doodles, marks): redrawn every 2 frames (~12.5 fps) with wobbling edges and per-letter jitter. Without it the style is wrong.
4. Hand marks: asterisk for a definition, quotes for a word to type, a wobbly underline for the action.
5. Warm cinematic plate (amber highlights, teal-green shadows, grain); jump cuts between angles and props.
6. SMOOTH in/out for words and subtitles (fade + rise + blur, 0.3 s in / 0.22 s out); camera jump cuts stay hard; a quiet pop on each key word.
7. Minimal: NO doodles unless the user asks (they found them ugly, 2026-11-19).

## Slots (new every reel, catalog.json)
- S1 `prop`: the doodle set (reference: flat cap, sunglasses, collar, chef hat; alternatives: crown, headphones,
  graduation cap, halo, moustache, tie, money bag, light bulb).
- S2 `emphasis`: the hand mark (asterisk, quotes, underline, circle, arrow).
- S3 `scene`: the punch-line device (reference: arc text around the face; alternatives: a stamp, a drawn frame, a
  speech bubble).
- S4 `outro`: the CTA (reference: «"WORD" ДЕП ЖАЗ» + product prop).

## House look
`house.json`: the two fonts and their jobs, the three key colours, the subtitle position, the doodle stroke. The face
stays as shot (the plate grade is the camera's / a gentle film LUT).

## Planning a reel
1. From the transcript, split into phrases of 1-3 words (SUBS).
2. Mark one key word per phrase that carries the meaning (KEYS); pick its colour by meaning.
3. For words that describe a person/status/feeling, pick a doodle (DOODLES) and its anchor: top (hat), eyes
   (glasses), chin (collar/tie), side (thought bubble).
4. `python3 $S/scripts/components.py plan --style doodle-marker`, then fill `blocks.html` and render.

## Rendering blocks.html with HyperFrames
The preview page scales itself to the window. For a render: set `data-composition-id="main" data-start="0"
data-width="1080" data-height="1920" data-duration="<s>" data-fps="30"` on `#stage`, put `#stage` at left/top 0,
drop the `fit()` call and the autoplay, and add `window.__timelines = {main: tl}`. Callbacks (`onUpdate`, `tl.call`)
do not fire on HyperFrames seeks: everything must be tweens.
