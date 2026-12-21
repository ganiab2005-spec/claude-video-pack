---
name: aspan-pro
description: Aspan FX pro mode for illustrated poem / song / lyric reels made of stills - per-pixel depth (2.5D) parallax from a depth map, depth fog, rack focus by depth, snow / dust / embers / bokeh particles in front of and behind the subject, words that ride the camera inside the picture, multi-point camera paths with handheld shake, light leaks. Use with `aspan compose` whenever a reel is built from pictures and should feel like a filmed scene, or when the user asks for «про режим», «тереңдік», «параллакс», «қар жаусын», «камера дірілі», «фокус ауыссын», «жарық жылыстауы», After Effects / DaVinci level 2.5D.
---

# Aspan pro mode (added 2026-12-10)

Keys for the `aspan compose` spec (see the `aspan-fx` skill for the base spec). All are off by default: a spec
without them renders exactly as before (checked: old v10 test spec, before vs after, PSNR 67 dB average).

```bash
A=~/aspan-fx/aspan
$A compose SPEC.json --out ~/Downloads/reel.mp4
```

Test spec with every key: `~/aspan-fx/tests/pro_test/pro.json` (Zheltoqsan v10 plates).
Parallax proof: `tests/pro_test/par_on.json` / `par_off.json` + `check.py` (near patches move out, far stay).
`tests/pro_test/render.sh SPEC OUT` renders a spec with its own headless Chrome (same as `aspan compose`); use it
when other renders share the server: `aspan compose` waited for ever twice while another job ran (2026-12-10).
Run-to-run noise of the same spec is about 55 dB PSNR (hardware encoder), so compare renders by eye or > 45 dB.

## Why it differs from AE / Resolve

There each effect is set by hand per layer (depth map node, displacement, lens blur, fog, particle emitter).
Here one depth map per picture drives parallax, fog and focus at once, and particles sit in depth bands around
the cut-out subject. One key per clip.

## `depth3d` on a still clip: per-pixel 2.5D

```json
{"src": "img/04-zhury.jpg", "start": 2.6, "dur": 2.6,
 "cam": {"zoom": [1.0, 1.3]},
 "depth3d": {"amount": 1.2, "fog": 0.2, "fog_color": "#B8C8E0", "focus": [0.1, 0.85], "blur": 10}}
```

- `tools/depth.py` (Depth Anything V2 Small, cached weights, ~12 s per picture the first time, then cached in
  `uploads/depth_<hash>.png`): white = near. With `split` the depth is taken from the filled background (bg.png),
  and the cut-out subject keeps its own rigid `depth` factor, so words can still go behind the subject.
- `amount` (0.8): how much more near pixels move than the camera. 1.0-1.4 for a strong dolly feel.
- `pivot` (0): the depth that moves rigidly with the camera. 0 = the far plane stays, near things grow more on a
  push-in (no edge problems). Raising it makes far things shrink and pulls pixels from past the frame edge.
- `overscan` (1.08): the picture and its subject are drawn 8 % bigger so displaced pixels never come from outside.
- The source of each pixel is found by marching along the parallax direction (parallax occlusion): near
  surfaces grow over far ones. The clip's whole move is scaled once so its biggest displacement is 6 % of the
  frame: parallax grows evenly to the end of the clip and never tears the edges. Measured on 04-zhury
  (zoom 1.0 -> 1.3 linear, amount 1.4): far patches 0 px off the flat render, near patches +12, +19, +23, +27 px
  at 0.5, 1.0, 1.5, 1.9 s.
- `shift`: `{"x": [-45, 45], "y": [..]}` px: pure parallax with no camera move (near slides past far, far fixed).
  Good for a slow orbit look on a picture that should not zoom.
- `fog` (0..1) + `fog_color`: depth haze, strongest on the far parts. Light colours (#B8C8E0 snow air, #C8A878
  warm dust). Dark fog colours turn the picture muddy.
- `focus` + `blur` px: lens blur by depth. `focus` is a depth 0..1 (0 far, 1 near) or `[from, to]` = rack focus
  over the clip (`focus_ease`). E.g. `[0.1, 0.85]` = starts on the street lamp, ends on the singer.
- Works on stills (image layers) and image sequences, not on video clips.

## `particles` on a clip: snow, dust, embers, bokeh

```json
"particles": {"kind": "snow"}                          // both bands
"particles": [{"kind": "dust"}, {"kind": "bokeh", "band": "front", "blend": "screen"}]
```

- `kind`: snow | dust | embers | bokeh. `band`: both (default) | back | front. Back band (order 29) is behind the
  words (30) and the subject (31); front band (order 33) is in front of them. A text with `"order": 35` stays above.
- They ride the clip's camera: back at depth 1.1, front at 1.6 (`back_depth`, `front_depth`), so a push-in makes
  near flakes rush out. Shake follows the camera.
- Overrides: `count`, `size` [min, max] px, `speed` [min, max] px/s (negative = upward), `wind` px/s, `sway` px,
  `color`, `opacity`, `soft` (0..1 edge softness), `twinkle` (0..1), `seed`, `fade_in`, `fade_out`, `order`, `blend`.
- Pure function of time and seed: preview, scrub and export match. No stored state.

## Text `ride`: words painted into the picture

```json
{"text": "алаңда", "x": 540, "y": 820, "start": 0.1, "dur": 2.4, "ride": 1.0}
{"text": "әлі сол үн", "ride": {"clip": 1, "depth": 0.6}}
```

The word moves and scales with the clip's camera as if it were at depth k (1 = on the picture, >1 nearer, <1
farther). `x`, `y` = where it is at its start. Default clip: the one playing at the text's start. One linear
keyframe per frame (the v10 builder's ride.py gave each 0.35 s segment its own ease-out, a small stutter).
Own `layer.keyframes` win per prop.

## Camera: `cam.keys` and `cam.shake`

```json
"cam": {"keys": [{"at": 0, "zoom": 1.4, "x": -30}, {"at": 1.3, "zoom": 1.15, "x": 10}, {"at": 2.6, "zoom": 1.05, "x": 30}],
        "shake": {"amp": 6, "freq": 0.7, "rot": 0.25, "seed": 1}}
```

- `keys`: a path through any number of points, `at` = s from the clip start, each segment eased inout (or the
  point's own `ease`: "linear" | bezier). Fields x, y px, zoom, rot deg; a missing field keeps the last value.
  The old `{"zoom": [a, b], "x": .., "ease": ..}` form still works.
- `shake`: handheld noise (three sines per axis), `amp` px (8), `freq` Hz (0.8), `rot` deg (0.3). Background,
  subject, riding words and particles shake together, each times its own depth.

## `leaks`: light leaks

```json
"leaks": [{"at": 5.2, "dur": 0.9, "color": "#FF7A30", "from": "left", "strength": 0.85, "size": 0.9}]
```

A soft coloured glow sweeps across the frame (screen blend, order 42), peaking at `at`. Put it on a cut or a
strong word. `from`: left | right | top | bottom; `y` (0..1) for left / right.

## Beat sync from the music: `pulse.auto` (CapCut auto beat, in Aspan)

```json
"music": {"file": "song.mp3", "in": 12.0},
"pulse": {"auto": true, "zoom": 0.025, "glow": 0.3, "strength": 0.5, "min": 0.3, "every": 1, "from": 0, "to": 30}
```

`tools/beats.py` (numpy + ffmpeg, no extra libs) finds the tempo and every beat of the music from its `in` point
(tested on a 120 bpm click track: 120.2 bpm, beats within 2 ms). Strong beats (accents) get full strength, the
rest `strength` x their loudness; beats below `min` are dropped; `every: 2` keeps every second one. The beats
then drive the normal `pulse` (clip punch-zoom, glow, chroma, vibrance, aura). Standalone:
`python3 tools/beats.py song.mp3 --in 12` prints `{"bpm", "beats": [[t, strength], ...]}`, handy for timing cuts.

## Light wrap, halation, glitch and burn

- Clip `"light_wrap": 0.8` (with `split`): the blurred picture behind the subject bleeds onto the subject's edge
  (screen), so the cut-out takes the scene's light (lamps, sky glow) instead of looking pasted.
- `fx.halation` (0.2-0.4): film halation, a red-orange halo around bright parts (lamps, moon, snow highlights).
- Transition `{"type": "glitch", "at", "dur": 0.35, "strength": 0.8}`: slices jump sideways and the colour
  channels tear apart on the cut, with hard flickers.
- Transition `{"type": "burn", "at", "dur": 0.7, "x": 0.3, "y": 0.6, "color": "#FF5A14", "core": "#FFE6B8"}`:
  film burn, a hot orange bloom swells from (x, y) over the cut and burns out (screen).

## Recipes for poem reels

- Opening wide plate (square, city): `split: {"sky": true}` + `depth3d {amount 1, fog 0.3}` + `cam.keys` slow
  push with a little x drift + `shake amp 5-6` + snow both bands + hero word `ride: 1`.
- Deep street / road: no split, `depth3d {amount 1.2-1.4}`, zoom 1.0 -> 1.3: the road rushes at the viewer.
- Portrait of the singer: `split: true` + `depth3d {focus: [0.1, 0.85], blur 10}` (focus pulls onto the face) +
  words behind the head (`ride: 1`, order 30) + front snow only + a warm leak on the cut.
- Still object (scarf, tulip in snow): `depth3d {shift: {x: [-40, 40]}}` with almost no zoom, bokeh front band.
- Interior with a light beam: `depth3d {fog 0.12, fog_color warm}` + dust (back) + bokeh front `blend: screen`.
- Keep words readable: front snow `count` 10-18; never more than one leak per 3 s.

## Still missing (not built yet)

Plate-to-plate colour match, roto / masks that
move on video clips, particles hidden per pixel by the depth map (now only by bands), depth3d on video clips,
anamorphic flares, snapping cuts to beats automatically (beats are found, cut times are still set by hand).
