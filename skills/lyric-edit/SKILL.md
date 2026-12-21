---
name: lyric-edit
description: Style rules for song and poem reels made from illustrations (lyric edit, poem edit, text edit, «өлең рилс», «әнге монтаж», «суретпен ән»). One illustrated plate per sung line, 2.5D layers with words between them, a camera that never stops, object wipes, gather-rise letters, clean finish. Built from a frame-by-frame breakdown of a strong reference (DgSNfVBxEO8) plus published After Effects / CapCut / Alight Motion workflows. Use whenever the user wants a reel where song or poem words appear over pictures, and before writing an Aspan compose spec for one. Pairs with the aspan-fx skill (the engine) and the lyric-editor agent.
---

# Lyric / poem edit

The look: a hand-made illustration fills the frame, the camera is always moving through it, and the sung words live *inside* the picture, some behind the hero and some flying past in front. Nothing is static, nothing is centred all the time, and the finish is clean.

Sources: `references/breakdown.md` (measured reference, 523 frames), `references/motion.json` (eases and numbers), `references/sheet_0*.jpg` (close-ups of each technique), `references/research.md` (how editors do it in AE / CapCut, with links), `references/craft2.md` (hero-word choice, text patterns, pacing, animating stills, plate prompts, safe zone). Numbers below are from the measured reference unless marked [D] (working default).

## 1. Timing: lines, not beats
- **One plate per sung line**, 1.4–4.4 s, typically 2.2 s. Change the plate **0–8 frames after the line's first syllable**. Do not snap plate changes to the beat grid; the reference scatters −7…+8 f around beats, while it never misses the line start.
- Words land on their syllable: median +2 f after the sung word (range −9…+16). After a wipe, 7–11 f late, so the wipe can finish.
- The beat is for accents only: a small zoom punch (3–5%) or a flash on the biggest hit, never more than 2–3 flashes per reel.
- Shape the energy: dense words and fast plates in the intense parts, one plate held longer and fewer words in calm parts and vocal rests (use a dip to white or a slow push there).
- Rate to aim for: about 2 words/s on screen, 0.45 plate changes/s.
- Pacing pattern, in plates per line: fast part = one plate per line at the short end (1.4–2 s); a hold = one plate across two lines or through a rest (3–4.4 s); the longest plate just before the chorus, a strong transition on the chorus's first line, then back to one plate per line.

## 2. Plates: 2.5D, at least three depths
- Every plate is split: **background (sky/field), subject, and 1–2 foreground objects** (flowers, grass, laundry, a tree branch), the foreground heavily blurred.
- Words go between the layers. Each plate should have at least one word **behind the subject**, with 20–40% of its letters hidden and the rest readable. A fully hidden word is a mistake.
- Front words and foreground move **1.5–2x faster** than the subject; they often leave the frame as their exit.
- Parallax floor: at least 3 layers, each with texture; every back layer extends under the one in front, so nudging a layer shows no gap. Avoid hair flyaways and glass on cut lines.
- Breathing stills: snow, dust or light as `overlays` with `"blend": "screen"`, in two passes (far = many small, near = few large and blurred), both moving with the camera. Flicker only on light sources.
- Generate plates with an empty area where the hero word will sit (sky, wall, snow). Ask the image model for "foreground [object] out of focus at the bottom edge" when you want a foreground layer for free.
- Plate prompts: make one anchor image of the character first, then reuse its description and image in every prompt and end with a keep clause ("keep face, outfit and palette identical, change nothing else"). Give reference images numbered roles, branch at most 1–2 steps from the anchor, say the text area positively ("clean sky across the upper third"), state 9:16, name the light source, ask for deep focus.

## 3. Camera: always moving, never shaking
- Push-in up to **2x** over a plate (power2.inOut or sine.out), or pull-out from 1.5–2.2x down to 1.0 (power3.out). A drift of 5–10% is the minimum for a calm plate; 1.2x pushes look static next to the reference.
- Add a slow pan (up to ~40 px/s at 1080 w) or a small roll (≤5°) on some plates.
- No camera shake, no wiggle. The energy comes from scale and parallax.
- Alternate directions plate to plate (push, pull, push and pan) so cuts feel like one flowing move.

## 4. Transitions (choose per cut, by theme)
- **Object wipe** (the signature): a themed object from the plate (moon, cloth, leaf, snow cloud, scarf, flag) flies in blurred, grows across the frame in 7–12 f, the plate swaps at full cover, the object leaves. Use for most line changes.
- **Zoom-blur cut**: accelerating push with radial blur, hard cut, 8 f of deblur. At most one or two per reel, on the strongest line.
- **Dip to white**: in a vocal rest, 16 f in, 9 f out.
- **Light leak**: 4 f crossfade, once.
- **Outro**: the plate fades to black in 8 f under the last line; the last line stays with a wide glow (~60 px), holds 1.2 s, fades linearly over 1 s; leave about 0.5–1 s of ring-out before the loop. [D]
- Avoid using the same transition on every cut, and avoid whip pans in calm songs.

## 5. Type
- **Two families**: a heavy grotesque for most words (lowercase looks softer than caps) and an italic brush/script for one key word per line. Both must cover ә і ң ғ ү ұ қ ө һ. Check every Kazakh word at full size; a script that breaks ң or ғ is out.
- **Picking the hero word** (types from a study of 50 lyric videos; voice-first order is [D]): the word sung loudest or held longest wins first; then a concrete image word (moon, horse), a colour word (set that colour), a motion word (animate it as it says). Held word: stretch the tracking over the hold (not keyframable in Aspan yet; fake it with two items). Pitch going up/down: `rise` / `fall`. Vibrato: slow pulse. Mark hero words on the lyric sheet before building.
- While the hero moves, the rest of the line holds still.
- **One hero word per plate at 55–95% of frame width.** Secondary lines 30–50%, small asides ~35% next to the subject.
- **Colour comes from the plate**: cyan on sky, yellow on orange or white, magenta on lilac; on a pale plate use the plate's darkest ink colour. Glow in the word's own hue (20–30 px), soft shadow 8 px down, 15 px blur, 40%.
- 9:16 safe zone: no text at all in the top ~250 px, the right ~120 px or below y ≈ 1580; hero and key words stay above y ≈ 1250 (Instagram's caption and buttons; sources disagree). Check in the app.
- Move the hero word around the frame (top third over sky, beside the face, low over the field). Centred every time is an amateur tell.

## 6. Letter entrances (rotate them; don't use one everywhere)
- **Gather-rise** (main): letters start ~0.5 frame-heights low, spread by +0.6 em tracking, ±30 px per-letter jitter, vertical blur; settle in 7–9 f with power3.out.
- **Random dissolve**: letters fade in random order from 12 px blur, 8 f.
- **Typing**: 1 letter per frame, for small lines.
- **Script write**: 2 f per letter, for the script word.
- **Spaced gather**: from +1.2 em tracking to normal in 6 f.
- Exits: ride the camera off frame, random dissolve (8 f), or disappear under the wipe. Never just cut text off while the plate stays.
- Held text does not wobble; it moves only with its layer.

## 7. Finish
- **Clean**: no film grain, no chromatic aberration (the reference has none). Grain and chroma are a different style.
- Blur the frame edges a little (edges ~0.3x the centre sharpness), defocus the foreground.
- Grade per plate but from one family; the illustration's own colour does the work.

## 8. Checklist before calling it done
1. Every Kazakh word readable at phone size, no letter hidden fully, descenders of Ң Қ Ұ not cut by the subject. No text below y 1580, top 250 px or right 120 px, hero words above y 1250; the hero word is the loudest, held or image word of its line.
2. Every plate moves at least 10% in scale or clearly pans; at least half reach 1.4x or more.
3. At least one word behind a subject on most plates; at least one foreground layer passing in front somewhere.
4. Plate changes sit 0–8 f after line starts (check against the word times).
5. No two neighbouring cuts use the same transition; object wipes on most cuts.
6. No grain, no chroma; contrast of text ≥ 3:1 on its worst frame.
7. Watch it once with sound at phone size, then run `tools/refmeter.py` against the reference if there is one.

## 9. Doing it in Aspan FX
All of this is built with `aspan compose SPEC.json` (see the aspan-fx skill, section "2.5D illustration reels"). Mapping:

| technique | spec |
|---|---|
| plate + subject split | clip `"split": true` (or `{"sky": true}` / `{"box": [...]}`), `"depth": 0.4–0.8` |
| camera | clip `"cam": {"zoom": [1.0, 1.9], "x": [..], "y": [..], "rot": [..], "ease": [..]}` |
| foreground layer | an `overlays` item (PNG with alpha) with `"layer": {"keyframes": ...}`, high `order` |
| word behind subject | text order 30 (subject is 31); in front: order 35 |
| gather-rise | text `"letters": {"mode": "gather"}` |
| random dissolve | text `"letters": {"mode": "dissolve", "random": true}` |
| typing | text `"type_on": 0.033` |
| object wipe | transition `{"type": "object", "src": "moon.png", "at": t, "dur": 0.45}` |
| zoom-blur cut | transition `{"type": "zoom", "at": t, "dur": 0.55, "strength": 0.5}` |
| dip to white | transition `{"type": "flash", "at": t, "dur": 0.8, "opacity": 1}` |
| outro | last clip `"fade_out": 0.3`, last text `"fade_out": 1.0`, `"glow"` raised |
| finish | `"fx": {"glow": 0.2, "grain": 0, "chroma": 0, "vignette": 0.25}` |
