---
name: aspan-fx
description: The user's own video editor Aspan FX (local web app, port 8799). Use it for every video editing task the user gives (talking-head reel, captions, cut pauses and retakes, music, voice cleanup, export), and grow it when a task needs a feature it lacks. Triggers - "монтажда", "рилс жаса", "видеоны өңде", "субтитр қой", "Aspan", "аспан фикс", "маймыл стиль", "маймыл про".
---

# Aspan FX

Project: `~/aspan-fx` (backups in `~/_backups/`, latest `aspan-fx-20261205-pretrack.tgz` = before `track`).
The user opens it with `the Aspan FX app` (http://127.0.0.1:8799).

## Do the task through Aspan

```bash
A=~/aspan-fx/aspan
$A reel ~/Downloads/IMG_5114.MOV --music calm --out ~/Downloads/reel.mp4
#   --music calm|uplifting|piano|tech|epic|none   --lang kk|ru|en|ar|tr
#   --no-voice (no denoise)  --no-zoom (no punch-in)  --no-pop (no pop SFX)  --show (visible Chrome)
#   --no-face (no face framing)  --no-color (no auto colour)  --separate (Demucs: voice only, removes background music)
#   --broll "laptop, books"  (English Mixkit queries, one cutaway per query on key words after 3 s)
#   --angle2 CAM2.mov  (second camera: synced by sound, angles alternate ~4 s)   --srt  (also save subtitles .srt in ~/Downloads)
```

It starts the server if needed, makes an H.264 proxy, opens the app in headless Chrome at `/?task=<id>`,
runs the "⚡ Бір батырмамен рилс" pipeline and exports. Prints a summary and the MP4 path.
Whisper words are cached per file (`uploads/<file>.words-<lang>-<model>.json`), so a second run is seconds.

Pipeline (static/app.js `autoReel`): MLX Whisper words → retakes (a phrase whose first 2-3 words return in
one of the next 3 phrases, the earlier take goes), fillers, doubled words, pauses (silencedetect −35 dB, 0.35 s)
cut → 9:16 cover → light voice cleanup → every other cut 12 % punch-in → Doodle Marker captions (Inter 600 46 px
lowercase phrase at y 1250, Pangolin key word at y 860 at most every 3 s, boiling letters, smooth in/out)
→ pop-1.wav on key words → music from ghost-editor library by mood, ducked → loudnorm −14 LUFS.

After the run, ALWAYS check before telling the user it is done:
`ffprobe` (duration, streams), loudness (`loudnorm=print_format=summary`), a contact sheet of frames
(`fps=1/3,scale=216:-1,tile=6x3`), and look at it. Whisper misspells Kazakh words: tell the user to fix them in
the app with «✏️ Субтитрлерді түзету» (or fix them yourself if they gave the right text).

## Motion-graphics reel from a spec: `aspan compose`

```bash
$A compose SPEC.json --out ~/Downloads/reel.mp4      # --show for a visible Chrome
```

No talking head needed: video clips and 3D renders, alpha overlays, glass UI cards, kinetic text, transitions, music bed + SFX. The server
prepares the media (`compose_prep` in server.py), the app builds a project from the spec (`buildCompose` in
app.js), saves it as `projects/<name>.json` (opens in the app from the 📁 menu) and exports. Paths in the spec
are relative to the spec file. Times in seconds, positions in px of the frame (x, y = centre of the item).
`fps` may be 24, 30, 60, 90 or 120 (the app's FPS menu has the same values; tested 2026-12-05: true 60/90/120 fps H.264, every frame new).

```json
{ "name": "my_reel", "size": [1080, 1920], "fps": 30, "duration": 15.5, "background": "#060D07",
  "fonts": [{"family": "Montserrat", "file": "fonts/Montserrat-ExtraBold.ttf", "weight": 800}],
  "clips": [{"src": "blender/phone/%04d.png", "start": 0, "dur": 4.5, "fit": "cover", "shutter": 0.6,
             "remap": [{"out_t": 0, "src_t": 0}, {"out_t": 1.2, "src_t": 2.6}, {"out_t": 3.4, "src_t": 3.4}, {"out_t": 4.5, "src_t": 6.0}]}],
  "overlays": [{"src": "blender/disc/%04d.png", "start": 4.5, "dur": 2, "x": 540, "y": 900, "scale": 1.2,
                "opacity": 1, "fade_in": 0.2, "fade_out": 0.2, "remap": [[0, 0], [2, 1.1]]}],
  "panels": [{"start": 6.5, "dur": 3, "color": "#F4F4F2", "color2": "#A9A9A6"}],
  "texts": [{"text": "ТАБИҒИ\nҚҰРАМ", "key": "ҚҰРАМ", "key_box": "#111111", "key_color": "#FFFFFF",
             "start": 6.5, "dur": 1.6, "x": 540, "y": 760, "font": "InterK", "weight": 800, "size": 190,
             "color": "#1A1A1A", "panel": "light", "tilt_x": 6, "tilt_y": 16, "rot": -4,
             "preset_in": "left+big", "in_dur": 0.5, "preset_out": "flip-up", "drift": 0.06, "glow": 0}],
  "cards": [{"title": "Қуат", "chip": "табиғи", "start": 9.6, "dur": 2.6, "x": 330, "y": 560, "w": 460, "h": 320,
             "toggle": {"on_at": 0.5}, "bar": {"from": 0.15, "to": 0.85, "start": 0.6, "dur": 1.4}, "accent": "#7CC043",
             "tilt_x": 4, "tilt_y": 14, "rot": -2, "preset_in": "bottom+fade", "in_dur": 0.7, "preset_out": "fade", "drift_y": -24}],
  "transitions": [{"type": "dissolve", "at": 4.5, "dur": 0.4}, {"type": "whip", "at": 6.5, "dur": 0.4, "angle": 0},
                  {"type": "flash", "at": 9.5, "dur": 0.35, "color": "#FFFFFF"}],
  "music": {"file": "sound/music_bed.wav", "gain_db": 0, "fade_in": 0, "fade_out": 0.5},
  "sfx": [{"file": "sound/sfx/whoosh.wav", "at": 4.4, "gain_db": -6}, {"file": "pop-1.wav", "at": 6.6, "gain_db": -10}],
  "lufs": -14 }
```

- `clips` / `overlays` `src`: video file (ProRes 4444 and VP9 alpha keep their alpha), image folder, `%04d`
  pattern, or one still. Retimed by `tools/slowmo.py` into `uploads/seq_<hash>/` (cached, a second run is
  seconds). `remap` = time-remap keyframes, smooth speed between them (`"ease": "linear"` for constant speed);
  or `"in": 2.0, "speed": 0.5`. Slower than real time is frame-interpolated (minterpolate mci, 8x grid;
  `"interpolate": false` to switch off); `shutter` (0..1) blurs stretches faster than ~2x. `src_fps` for
  sequences (default 30). `"dedupe": true` drops a video's repeated frames and frozen tail before retiming;
  `in`, `remap` and `src_fps` then count the frames that are left. `fit`: cover | contain | none (overlays default to natural size x `scale`).
- Every visual item also takes `x y scale rot tilt_x tilt_y opacity fade_in fade_out preset_in preset_out
  in_dur out_dur ease_in ease_out drift drift_x drift_y blend blend_lo blend_hi blend_group order motion_blur` (`drift` = scale growth,
  `drift_x/_y` = px of slow slide over the item's life), `"grade": {exposure, temp, tint, saturation, contrast,
  highlights, shadows}` (per-item colour, 0 = no change; exposure in stops, temp + = warmer) and `"layer": {...}`
  (raw engine layer props, e.g. keyframes or a mask). Draw order: clips (0), panels (10), overlays (20),
  cards (25), texts (30), flashes (40); `order` overrides.
- `"track"` on a visual item (cards, texts, overlays, clips): the item follows a point from a track file, e.g. a 3D
  point Blender exported for a camera move, so a card floats in the scene while the camera glides past.
  `"track": {"file": "blender/card_tracks.json", "name": "CARD_1", "fps": 30, "frame0": 1, "time_offset": 0, "dx": 0,
  "dy": 0, "scale_mul": 1, "smooth": 0, "use_yaw": false}` (file and name are enough, the rest are the defaults).
  File: `{"CARD_1": [{"f": 1, "x": 512.3, "y": 880.1, "scale": 0.84, "yaw": -12}, ...], "CARD_2": [...]}`, one point
  per plate frame, x / y in px of the frame from its top left. Track frame f sits at `time_offset + (f - frame0) / fps`
  s on the timeline (`time_offset` = start of the clip under it). Position = track x / y + dx / dy (the item's own
  x, y are not used), scale = item scale x track scale x scale_mul, linear between frames, the ends held. `smooth` =
  moving average over that many frames (odd: 5, 7). `use_yaw` puts the `yaw` column (deg) into tilt_y instead of the
  item's own. Presets, fades, drift, rot and tilt play on top of the tracked position, and a card's blur moves with it.
  `visible` in the file is not read: time the item with start / dur. `"motion_blur": 0` if the plate has none of its
  own. buildCompose (`trackKeys` in app.js) turns the track into x / y / scale keyframes; an item's own
  `"layer": {"keyframes": {...}}` wins per prop. Test: `tests/track_test/` (make_plate.py, spec.json, check.py).
- Presets (engine.js `KINETIC`): left right top bottom small big swing-left swing-right flip-up flip-down spin
  fade blur; join with `+`; or an object `{x, y, scale, rot, tiltX, tiltY, blur, fade, dur, ease, preset}`.
  Eases: out, in, inout, back (overshoot), linear, or a bezier `[x1, y1, x2, y2]`.
- `texts`: `\n` = lines; `key` + `key_box` = highlight box behind that word (wipes in), `key_color`;
  `key_pad` [sides, top, bottom] and `key_radius` in em shape the box; a line that is all key word with
  `color: "rgba(0,0,0,0)"` shows only inside its box (box-reveal). `type_on`: seconds per letter (letters and
  the box arrive one by one). `glow`: px or passes `[[28, 0.55], [8, 0.35]]`. One size per item: lines of
  different sizes are separate items (`align: "left"`, own x/y, starts a few frames apart). Chrome kerns
  Inter's display cut tightly: tracking about -0.01em, not -0.03em, or bold caps touch.
  `glow_color`, `tracking`, `line_height`, `align`, `max_width`, `skew` (slant in degrees); `panel`: light | dark | "#hex" |
  `{color, color2}` puts a full-frame plate behind the text (neighbours with the same panel share one).
  Fonts in the app with full Kazakh: InterK, DgSansKazakh, DgDisplayKazakh, PangolinK. The app's own
  Montserrat and Nunito files lack Ә Ғ Қ Ң Ө Ү Һ, so bring a full Montserrat (or any other font) through `fonts`.
- `cards`: frosted-glass UI cards over the footage (engine.js `_drawCard`, `_blurBackdrop`). The card blurs
  everything drawn before it (clips, panels, overlays, earlier cards), lifts the darks and calms the lights so
  white text reads, then adds a tint, a bright rim and a soft shadow. `w`, `h` px (default 420 x 300); all sizes
  inside follow `h`. `title` sits top left, wraps and shrinks until it fits (`\n` forces a line, `title_size` px
  sets the starting size, default 0.22 h). Optional parts: `toggle: {on_at}` top right, off until `on_at` s, then
  the knob slides and the track turns `accent`; `chip: "word"` pill with an accent dot under the title;
  `bar: {from, to, start, dur}` thin level bar at the bottom filling from -> to (0..1). Times inside a card are
  seconds from the card's start. No numbers are drawn. Look: `accent` (#7CC043), `color` (text, #FFFFFF), `tint`
  + `tint_opacity` (#FFFFFF, 0.1; a dark tint at 0.3 gives smoked glass), `radius` (part of h, 0.2), `font`
  (InterK), `weight` (700). Cards take the shared motion props; a small `tilt_y` 10-14, `rot` 2 and `drift_y` -20
  give the floating look. With no chip and no bar the title (and toggle) sit in the middle of the card, so a
  plain label or a title + toggle row can be short and wide: give it `unit` px (the size the parts follow instead
  of h, e.g. `"w": 580, "h": 140, "unit": 250, "title_size": 64`). Title + chip + bar wants h about 0.6-0.7 w. Test spec and frames: the Vitaman job folder `drop/aspan_job/cards_test/`.
- `pulse` (added 2026-12-08): beat punches over the whole reel. `{"beats": [t | [t, strength]]}` or
  `{"bpm": 161.5, "offset": 0, "from": 0, "to": 15, "every": 1, "strength": 0.45, "accents": [0, 2, 4]}`;
  `decay` (s, 0.18-0.25), `attack` (0.03), `zoom` (clip punch, 0.03-0.05), `glow` / `chroma` (added to fx on the
  beat), `vibrance` (x(1+k)), `aura` "#hex" = coloured edge halo (screen) that flares on the beat, `aura_opacity`,
  `aura_in` (0.5 = where the clear middle ends). Strength >1 makes an accent hit. Engine: `pulseAt` in engine.js,
  layers with `pulse: true` (all clips) zoom, `pulseOpacity` layers flare. Vitavia collagen v2 used
  zoom 0.035, glow 0.45, chroma 0.15, vibrance 0.18, aura #FF4FA0 at 0.55; zoom 0.06 + glow 0.8 was too soft and blurry.
- `transitions`: dissolve (outgoing items ending at `at` keep playing `dur` s under the incoming ones),
  flash, whip (blur + travel, `angle` deg, `strength`, `travel`), invert (negative flash, see Podcast-flash kit).
- Audio: `music` is the bed (no ducking), `sfx` files are paths or names from the ghost-editor sfx library.
  The mix is measured and set to `lufs` with one fixed gain; a limiter joins only if peaks would pass −1 dBTP.
  `music` as an object: `{"file", "in": s, "env": [{"t","gain_db","lowpass"}...], "mono_below": Hz, "mono_from": "L"|"R"|"mix",
  "width": 0..1}`. mono_below folds the lows to mono (fixes anti-phase bass), width narrows the rest (stereotools).
  Each `sfx` item can be processed before mixing (cached wav in uploads/): `"trim": [a, b]` s, `"reverse": true`,
  `"rate": 1.12` (pitch+speed), `"highpass"`/`"lowpass"`: Hz, `"fade_in"`/`"fade_out"`: s, and `"align": "peak"`
  which shifts the sound so its loudest 20 ms lands exactly on `at` (hits, whoosh peaks). Used on vitavia logo v5 (2026-12-09).
  Any item can carry its own sound: `"sfx": "name.wav"` plays when it appears (`sfx_at` s later, `sfx_gain_db`);
  a `type_on` text with `"letter_sfx"` gets that sound on every letter (`letter_sfx_gain_db`). Server-side
  (`compose_prep`), restart the server after editing server.py. Polaroid-reel sounds taken from a reference:
  `polaroid-word-tick.wav` (word in), `polaroid-letter-tick.wav` (letter in), `polaroid-card-whoomp.wav` (card / accent word).
  Example job: IMG_5105 (2026-12-05), generator `gen.py` kept in ~/Downloads/IMG_5105_polaroid_job/.
- Sales-reel kit (added 2026-12-14, Vitaman sales reel; test `tests/sales_test/spec_27_36.json`, generator `~/Downloads/vitaman_sales_reel/gen.py`):
  - Clip `"audio": true` (or `{"gain_db": dB}`): the clip keeps its own sound in the export (and in the app preview). Without it
    a compose clip is silent, because its picture is an image sequence. Normal speed only (no `remap` / `speed`); `in` is
    respected. server.py `clip_audio` cuts the WAV, the seq layer carries it as `audioSrc`.
  - Word-by-word reveal: `"words": [t, ...]` on a text (or on a list card, for its title) = when each word appears, seconds
    on the timeline, one per word, reading order (the server refuses a wrong count). Every word pops in (rise + grow with a
    small overshoot, `word_dur` 0.16 s) and is already readable on the frame of its own time. `"word_sfx"`: one file or a
    list that rotates (names, full paths, or sfx objects `{"file", "gain_db", "trim", ...}`), `word_sfx_gain_db`: the
    server puts a sound on every word from the same list of times, so picture and sound cannot drift (measured: click
    3 ms after the word's first frame). engine.js `_wordPop` / `_popIn`.
  - An item with `preset_in` is fully transparent on its first frame. To make it visible on frame T, start it one frame
    earlier (T - 1/fps) with `"fade": 0.12` in the preset, and put its own sound at T (`"sfx_at": 1/fps`).
  - Text `"box": "#hex"` = a plate behind every whole line (`box_pad` [sides, top, bottom] in em, `box_radius` em; a big
    radius makes a pill): white sticker with black caps (`rot` 2-3), dark bubble, red plate under a hero word, CTA button.
  - Numbered list card: a card with `"badge": "1"` is a solid white rounded card with a square `accent` badge, a bold
    title and an optional small grey `"sub"` line (`sub_size`, `sub_color`); `words` reveals the title. No glass, no blur.
    engine.js `_drawListCard`. Good size on 1080: `"w": 780, "h": 136, "title_size": 66`, 152 px between cards.
  - Fonts: a variable font takes its range, `"weight": "200 700"`; texts then pick any weight in it (Oswald-VF.ttf, full Kazakh).
  - Export: `atempo` is skipped at speed 1 (atempo=1.0 shifted the voice by -5..+16 ms); the loudness loop now runs 4
    passes after the limiter (2 left the mix 0.3 LU under the target). The limiter delays the whole mix by 3 ms.
- Sales-reel kit 2: full-screen graphic scenes (added 2026-12-14, Vitaman sales reel v2; test `tests/sales_test/spec_kit2.json`,
  generator `~/Downloads/vitaman_sales_reel/gen_v2.py`, stills drawn by `make_assets.py` in the same folder):
  - A scene = a still background as its own clip over the footage clip (`"src": "assets/bg_red.png", "start", "dur", "fit": "cover",
    "cam": {"zoom": [1, 1.1], "ease": "linear"}`), its things as overlays / cards / texts with `"ride": {"clip": i, "depth": 1.7}`:
    they grow and spread with that clip's camera, a little faster than the background (constant push-in with parallax). `ride`
    now works on overlays and cards too (it was texts only); always name the clip, because the default is the first clip
    playing at that time, which is the footage. Put a `zoom` transition (dur 0.26, strength 0.12) and a whoosh on every scene cut.
  - Text `"count": {"from": 0, "to": 60, "start": s, "dur": s}`: a counting number where the text has `{n}` (`"{n}"`, `"{n}%"`).
    start is seconds from the text's start; the last value shows first on the frame of start + dur, so a hit can sit on it.
  - Card `"battery": {"from": 1, "to": 0.2, "start": s, "dur": s, "low": 0.25, "color", "low_color"}`: solid white card with an
    upright battery, its % and the `title` as a grey caps label; the level runs from -> to, at or under `low` it turns red and
    blinks. Good size: `"w": 440, "h": 650, "title_size": 62`. engine.js `_drawBatteryCard`.
  - List card `"check": s` (instead of `badge`): a checklist row. Empty box, then at s (from the card's start) the box fills with
    `accent` (default green #34C759) and a tick pops in. `"w": 900, "h": 176, "title_size": 90`, 205 px between rows.
  - Text `"box_block": true` with `box`: one plate behind all the lines together (a two- or three-line button, a stamp).
  - Word pop is settable: `word_scale` (0.86), `word_rise` (em, 0.22; 0 = the word pops in place), `word_blur` (px, 0), `word_dur`.
    Sales captions v2: Oswald 700, size 100, `"word_dur": 0.12, "word_scale": 0.85, "word_rise": 0, "word_blur": 5`, shadow
    `{"color": "rgba(0,0,0,0.9)", "blur": 12, "y": 5}`, phrases of 1-2 words split into two lines when wider than 940 px.
  - `key` + `key_box` on a text with `words`: the plate now pops together with its word (it used to wipe in at the text's start).
  - A full-frame glass card (`"w": 1240, "h": 2080, "radius": 0, "tint": "#000000", "tint_opacity": 0.5, "title": ""`) = the footage
    blurred and darkened as a scene background; list cards and texts after it stay sharp.
  - Word ticks: `polaroid-letter-tick.wav` at `rate` 1 / 0.94 / 1.06, gain -16 (one soft family; -10.5 was 5 dB louder than v1's).
    To measure word / sound sync when the ticks hide under the voice: render the same spec without `word_sfx`, fit and subtract it
    from the final audio, read the onsets in what is left (`check_sync_v2.py` in the job folder; v2: +6 to +8 ms after the picture).
- Sales-reel kit 3 (added 2026-12-14, Vitaman sales reel v3; generator `~/Downloads/vitaman_sales_reel/gen_v3.py`, checks `check_v3.py`):
  - `"hug": true` on a text or a list card with `"words"`: the plate (text `box`, the card itself) and the line's centring follow
    the words shown so far, and grow with each word over 0.1 s. The word and its plate are both visible on the word's own frame.
    A list card with hug keeps its left edge (`x - w/2`) and ends right after its title: rows of one list line up on the left.
  - Cards take `"tint"` (the card's colour) and `"color"` (the title's colour); a badge card's `"accent"` is the badge's colour.
  - Battery card: `"battery": {..., "percent": false}` hides the figure under the battery.
  - `"word_gain_db": [dB, ...]` next to `"word_sfx"`: one extra gain per word tick. v3 sets it from the voice level at each word and from
    what covers the tick (`tick_need_v3.py`: render the spec without ticks, measure the 2.5-6 kHz band at every word, put the tick 6 dB above it).
  - `"duck"`: true, or `{"threshold": 0.03, "ratio": 2, "attack": 20, "release": 350}` for a mild duck (v3: music 12-15 dB under the
    voice, 3-5 dB back up in the pauses). The music now runs to the end of the timeline even when the voice clip ends earlier.
  - Zoom / whip / glitch transitions blur the whole frame. A text with `"top": true` is drawn on the finished frame, above the
    transitions, the flash, the glow and the grade: use it for a logo that must stay sharp on every frame (v4; before that the
    logo was faded out around each transition, which made it blink).
  - A voice with peaks over -4.4 dBFS at -16 LUFS makes the master limiter pump on loud words: limit the voice first (`build_base_v3.py`).
  - A rider (`"ride"`) takes its x / y / scale as its pose at its OWN start. Items of one group that start at different times
    (checklist rows) drift apart unless the later ones are pre-scaled: with `ze(t) = 1 + (zoom(t) - 1) * depth` and
    `k = ze(start) / ze(first item's start)`, give the later item `scale = k`, `y = 960 + (y - 960) * k` (`gen_v4.py`, checklist).
  - Layer `keyframes.scale` multiplies with `preset_in`: a plate can slam in with the preset and kick later on a spoken word.
- Podcast-flash kit (added 2026-12-14, Vitaman «30 жастан кейін» reel in the Solomin-podcast style; test `tests/invert_test/spec.json`,
  backup before it `_backups/aspan-fx-20261214-invert.tgz`):
  - Transition `{"type": "invert", "at": t, "dur": 0.2}`: negative flash. The whole finished frame (clips, overlays, texts,
    glow, grade) is shown as 1 - rgb for `dur` s centred on `at`, hard on and off, no fade. At 30 fps and dur 0.2 that is
    6 frames: 3 of the outgoing shot, 3 of the incoming one. Items with `"top": true` are drawn after it and stay normal.
    engine.js `u_invert` in the final shader.
  - `"blend": "difference"` on any visual item (texts, overlays, clips, panels; not glass cards): the item shows as
    |frame under it - its own colour|. A white logo goes black over white, white over black, blue over yellow, and
    disappears over mid grey (#808080). It inverts with an `invert` flash when it is a normal item; with `"top": true` it
    is drawn over the inverted frame instead (looks the same for a white logo). Other values of `blend`: screen, lighter, multiply,
    difference-light (below).
  - Text `"fill": {"stops": [[0, "#F4F6FA"], [0.5, "#9AA3AE"], [1, "#E9EEF4"]], "angle": 90}`: linear gradient across
    each line's glyph box (that example is the silver condensed look). `angle` in degrees: 90 = top to bottom (default),
    0 = left to right, -90 = bottom to top; the first and last stops sit on the box's corners. Works with `glow`
    (glow colour = `glow_color`, else the first stop), `shadow`, `preset_in` / `preset_out`, `type_on` and `words`. A `key` word keeps
    its `key_color`. The older `"gradient": [top, bottom]` (two colours over the capital height) still works.
  - Running one-word caption: one text with `"hard": true` and `"words": [t, ...]`. Only the word being spoken is on
    screen, centred on the item's x / y; it is replaced on the frame of the next word's time with no pop, fade or move,
    and the first word is fully opaque on its own frame. Nothing shows before the first time; the last word stays to the
    end of `dur`. To keep two short words on screen together, join them with a no-break space (`"а\u00a0не"`): that
    counts as one word and takes one time. A long word shrinks to `max_width` on its own. Use one such item per run of
    captions and end it (`dur`) where a punch-word stack or a B-roll headline takes over.
    Do not build running captions from one text item per word: an item ends 1 ms before start + dur, so when the next
    item's start falls just after a frame time (start 0.767 at 30 fps, frame at 0.7667) that frame has no caption at all
    (measured in the test: frame 23 empty). A text without `preset_in` is opaque on its first frame, so single
    no-preset items are fine for words that stand alone.
- Punch-word stack kit (added 2026-12-15, same Vitaman podcast reel, the reference's «Суть / ИИ / СЕГОДНЯ» look; test
  `tests/difflight_test/spec.json` with `sheet_abc.jpg`, `sheet_stack.jpg`, `sheet_compat.jpg`; backup before it
  `_backups/aspan-fx-20261215-difflight.tgz`):
  - `"blend": "difference-light"` on any visual item (texts, overlays, clips, panels; not glass cards): gated difference.
    Where the frame under the item is dark the item keeps its own colour; where it is bright (skin, a white shirt, a
    light mic strap) it shows as |frame - colour|, like `difference`; a smooth ramp between. Per pixel
    `k = clamp((luma - blend_lo) / (blend_hi - blend_lo), 0, 1)`, `out = normal * (1 - k) + difference * k`, luma =
    Rec.601 (0..1) of the frame drawn so far (clips with their own `grade`, before the project `fx` / grade).
    `"blend_lo": 0.30, "blend_hi": 0.55` are the defaults (0.30 leaves a dark burgundy vest alone; raise both, e.g.
    0.5 / 0.8, to flip only on white). The item's alpha, `opacity`, fades and `preset_in` are respected, and a text's
    `glow` flips with it (white word over a white shirt goes black, yellow #F1D90C goes blue, its glow too). A black
    `shadow` on such a text is unchanged over dark and vanishes over bright things (|frame - black| = frame).
  - `"blend_group": "name"` (with `difference` or `difference-light`): items with the same name all see the frame
    under the FIRST of them, so the words of one stack do not flip each other where they overlap (without it a yellow
    key word turns blue where it crosses the white line above it). One name can be reused for every stack of a reel.
    Limit: there is one frame copy, so no other difference / difference-light item (other group or no group) may be
    drawn between the members of a group (keep them next to each other in `texts`, or set `order`).
  - Text `"skew": deg` = slant (positive leans right like italic, 12 suits Montserrat 900, which has no italic). Every
    line is sheared about the middle of its own capitals, so x / y / `align` stay where they were (the top of a line
    moves right by tan(skew) x half the capital height). Letters, `glow`, `shadow`, `fill` / `gradient`, the line's
    `box` plate and the `key_box` slant together; works with `words`, `type_on`, `letters`, `hard`, `preset_in` /
    `preset_out`. Not slanted: a `box_block` plate. `max_width` ignores the slant (a slanted line is wider by
    tan(skew) x capital height). Compose texts only (not the app's subtitles), not a keyframe. engine.js `_drawKinetic`.
  - Stack recipe that matched the reference on the podcast frame (1080x1920, chin at y ~910), all three with
    `"blend": "difference-light", "blend_group": "stack"`, `align: "left"`: line 1 white Montserrat 900 size 150 at
    x 70, y 965; key word `"color": "#F1D90C", "skew": 12, "glow": [[36, 0.5], [10, 0.35]]`, size 190 at x 430, y 1062
    (its top covers the bottom right of line 1 by about a fifth of its height); line 3 silver condensed (`fill` above)
    size 120 at x 95, y 1176. Kazakh Ә Ғ Қ Ң Ө Ұ Ү Һ І checked in Montserrat-VF and fsec-800.
- `fx`: project effects, all 0 by default except `motionBlur: 1` (glow, grain, vignette, vibrance...).
- `POST /api/slowmo {src, dur, fps, remap, interpolate, shutter}` runs the retime alone as a job.
- Limits: RGBA sources must reach alpha 0 before their frame edge, or the edge shows as a faint box.
  A glow cut off by the render frame needs a bigger render. A very sparse bed (single clicks) cannot reach
  −14 LUFS under the peak limit. A glass card on a near-white shot turns light grey (still readable, less
  glassy); its blur is fixed (about 1/8-size mip, not settable). Slow-mo interpolation of a 1920x1080 video is
  slow the first time (about 9 min for 3.7 s on this Mac; later runs use the cache): for AI clips that only need
  a speed-up, or a mild slow-down, set `"interpolate": false`. AI clips (MAGI-2 and the like) come as 24 pictures a second padded to 25 fps: one frame is shown twice
  about every second and the last 5 frames are frozen, which reads as a stutter. For a 30 fps reel use
  `"src_fps": 24, "dedupe": true, "in": k/24, "speed": 1.25, "interpolate": false`: one unique source frame per
  output frame (motion 25 % faster, about 120 usable frames from a 5.2 s clip). Check a render for repeats by
  comparing each frame with the one before it (grain makes exact hashes useless). Exports are tagged bt709
  (primaries, transfer, matrix). Start times on the frame grid, rounded DOWN to 4 decimals (15.3666, not
  15.3667), or the cut frame is black. Interpolation guesses in-between frames: check a spinning object or thin
  text in the slow part by eye, and render more frames in Blender if it wobbles. `uploads/seq_*` and
  `uploads/cmp_*` are compose caches, safe to delete.

## 2.5D illustration reels (added 2026-12-09)

For poem / song reels made of stills (AI illustrations, paintings), the reference look is DgSNfVBxEO8: words live
inside the picture, behind the character, the camera drifts, letters fly in. In a compose spec:

- `"split": true` (or `{"box": [x0, y0, x1, y1], "model": "birefnet-general-lite"}`) on a still clip: `tools/layers.py`
  (BiRefNet in ~/.venvs/ghost-matte, cached in uploads/layers_<hash>/) cuts the subject out and fills the hole in the
  background. The clip becomes two layers: the background, and the subject on order `subject_order` (31). Texts
  (order 30) then sit BEHIND the subject; give a text `"order": 35` to put it in front. The model takes the most
  salient thing: pass `box` around the character (px of the source picture) when the picture has several.
  Standalone: `~/.venvs/ghost-matte/bin/python tools/layers.py PIC --out DIR [--box ...]` -> subject.png, bg.png, layers.json.
- `"cam": {"x": [from, to], "y": [..], "zoom": [from, to], "rot": [deg, deg], "ease": "linear" | [bezier]}` on a clip:
  a camera move over its life (px offsets; zoom multiplies scale). With split, the subject moves `"depth"` (0.4) more
  than the background: parallax.
- Text `"letters": {"mode": "pop" | "scatter" | "fall" | "rise", "step": 0.035, "dur": 0.32, "spread": 1, "random": false}`:
  every letter enters on its own (engine.js `_drawLetters`), on top of preset_in/out, glow and key boxes.
  Text `"shadow": {"color", "blur", "x", "y"}`: soft drop shadow.
  Modes added for lyric edits: `"gather"` (letters rise from low, spread wide with jitter and blur, settle with
  power3.out: the reference's main entrance) and `"dissolve"` (each letter fades in from blur; use `"random": true`).
- Transition `{"type": "zoom", "at", "dur": 0.4, "strength": 0.35}`: radial zoom blur peaking on the cut.
- Transition `{"type": "object", "src": "scarf.png", "at", "dur": 0.45, "from": "bottom"|"top"|"left"|"right",
  "cover": 4.2}`: object wipe. A cut-out PNG (alpha) flies in blurred, grows over the frame at "at" (put the plate
  cut there), flies out. The CLI turns it into an overlay with keyframes (order 50). A subject.png from
  uploads/layers_<hash>/ makes a ready object from one of the reel's own pictures.
- Style rules for song / poem reels (timing by sung lines, 2x camera, words between layers, no grain): the
  `lyric-edit` skill; the `lyric-editor` agent runs the whole job. Test: tests/lyric_test/spec.json.
- Fixed 2026-12-09: export hung for ever on «Барлық суреттер мен шрифттер жүктелуде...» when two layers used the
  same still (a cut-in of the same picture): the wait used `im.onload =`, which dropped the first waiter.
- `"paper": 0.45` (or `{"src", "opacity"}`): paper/print texture (static/textures/paper.jpg) multiplied over the frame.
  Layers take `"blend": "multiply"` too.
- Fonts for this look (all with Kazakh letters, in the app): DgDisplayKazakh (900, heavy grotesque),
  DgScriptKazakh (Cyrillic italic, т as m), DgExactScript (brush script, neon with glow), GreatVibesKazakh.
- Test: tests/upgrade_test/spec.json (5 s: scatter letters, zoom cut, split picture with text behind the man, paper).
- Restart the server after editing server.py: `lsof -ti tcp:8799 | xargs kill` (the CLI starts it again).

- Measure against the reference before calling a reel done: `python3 tools/refmeter.py OURS.mp4 REF.mp4 [--out DIR]`
  (python3 = the ghost-mamba env with cv2; /usr/bin/python3 has none). Compares by relative time in 1 s segments:
  shot changes, flashes, motion, camera zoom, colourfulness, contrast, detail, blur; writes report.md with the
  weakest places in Kazakh («12–14 с: қозғалыс рефтен 3 есе аз»), report.json and compare.jpg (ref row over ours).
  Text cover is rough (misses fat letters) and is left out of the ranking. Fix the weakest places, re-render, re-measure.
  First reading (2026-12-09), Zheltoqsan v7 vs DgSNfVBxEO8: colourfulness half the ref's, camera push-in ~3x weaker,
  28–32 s nearly static and dark.

## Pro mode for picture reels (added 2026-12-10): skill `aspan-pro`, agent `aspan-pro`

Compose keys, all off by default: clip `depth3d` (tools/depth.py, Depth Anything V2 Small: per-pixel parallax from the
camera move, `fog`, rack `focus` + `blur`, `shift` orbit, `overscan`), clip `particles` (snow | dust | embers | bokeh,
back band order 29 behind words and subject, front band 33), `cam.keys` (multi-point path) and `cam.shake`
(handheld), text `ride` (word rides a clip's camera at depth k, replaces the v10 builder's ride.py), top-level
`leaks` (light leak sweeps). Engine: engine.js `sampD3` / `_drawParticles` / `shake` in `_evalLayerState`;
app.js `buildCompose` (`camAt`, `rideKeys`); server.py `depth_of`. Full key list and recipes:
`~/.claude/skills/aspan-pro/SKILL.md`. Test: tests/pro_test/ (pro.json, par_on/par_off.json + check.py).
Also new: `pulse.auto` (beats from the music, tools/beats.py), clip `light_wrap`, `fx.halation`, transitions
`glitch` and `burn`. Fixed 2026-12-10: `cam.ease: "linear"` gave the keyframes no ease, so the engine's default
ease-out ran instead (the whole move done in the first quarter); it is now truly linear.

## Maimyl / Maimyl PRO style: `aspan maimyl` (added 2026-12-08)

When the user says «маймыл стиль(де)» / «маймыл про», make the reel through Aspan:

```bash
$A maimyl ~/Downloads/30.mp4 --draft          # writes ~/Downloads/30.maimyl.json: speech parts + Whisper words (turbo, per region)
# edit the spec: fix Kazakh words, drop retakes from "parts", add big words, sites, wall, types, pages
$A maimyl ~/Downloads/30.maimyl.json --out ~/Downloads/30_maimyl_pro.mp4
```

Server job `POST /api/maimyl` runs `tools/maimyl/maimyl.py` (render | draft | grab). The spec format is in that
file's docstring. The renderer is the Desktop kit's Python text layer (`reel3.py` maimyl kit by Fable + `pro.py`),
composed with ffmpeg, not the WebGL engine. Maimyl kept: flicker big word with corner words, blue-box words,
white photo page with lens settle, typed word on a black page, blurred zoom-in start, kit SFX, music −25 LUFS
sidechained, −14 LUFS. PRO adds `sites` (browser window over the darkened footage: address typed, cursor click,
page scrolls ≤2.2 screens, black maker tag CLAUDE / GEMINI / CODEX + CLAUDE; whoosh, keys, click) and `wall`
(≤8 site cards on a 2x4 grid with maker tags and a 01→N counter; pop per card). Sites: `"open": URL` is
captured by Playwright and cached in `uploads/maimyl/`, or `"shot": png`. No colour grade unless `"grade": true`.
Work files: `exports/maimyl_<hash>/` (1080x1920 source cached; first run of a 4K file ~3 min).
Example: `tests/maimyl_29/spec.json` (29.mp4, 24 s). Desktop kit copy: `~/reel-styles/Маймыл PRO стилі/`.
Check after render as for `reel`. Put on-screen maker tags only where the record supports them.

## Lip-sync on this Mac: `aspan lipsync`

```bash
$A lipsync FACE.mp4 --audio VOICE.mp3 --out talking.mp4
```

Wav2Lip GAN (`tools/wav2lip/`, weights from huggingface camenduru/Wav2Lip) run by `tools/lipsync.py` with
`~/.venvs/wav2lip/bin/python` (ghost env + librosa) on MPS. The face video is cut or looped to the voice length,
faces are found with OpenCV YuNet (S3FD on CPU took ~12 s a frame), and only the lower half of the face box is
blended back with a soft edge, so eyes and forehead keep the source's detail. About 1 s of work per second of
voice. The output keeps the original voice file; the last frame is held so the voice is never cut. Best on a
face looking at the camera (an AI clip of the person speaking, e.g. Seedance) — mouth area is softer than the
rest of the frame (Wav2Lip works at 96 px), fine in a 9:16 mid shot. First used: Abai reel, 2026-12-07.

## When Aspan can't do what the task needs: add it to Aspan

- `server.py`: stdlib HTTP server, background jobs (`run_job`, `HEAVY_LOCK` for Whisper/BiRefNet), ffmpeg export
  (`/api/export/*`, audio graph: clips, music, ducking, sfx, loudnorm), `/api/task` for the CLI,
  `/music/` and `/sfx/` = ghost-editor library.
- `static/engine.js`: WebGL2 compositor; text anims (`caption`, `sub`, `doodle` = boiling hand lettering), grade, LUT, keys, masks.
- `static/app.js`: UI, timeline, undo (`commit()`), `applyKeepRanges`, `ensureTranscript`, `autoReel`, `runTask`, export (WebCodecs, JPEG fallback).
- Expose new features to the CLI through the task cfg (`/api/task` → `runTask` reads `t.cfg`) and an `aspan` flag.
- Restart: `pkill -f "aspan-fx/server.py"; nohup ~/.local/ghost-mamba/envs/ghost/bin/python3 ~/aspan-fx/server.py >/tmp/aspan-fx.log 2>&1 &`
- Test on the user's real footage (e.g. ~/Downloads/IMG_5113.MOV, IMG_5114.MOV), then trash test uploads (`uploads/`).
- Fonts must cover Kazakh: PangolinK (static/fonts/Pangolin.ttf, full), InterK (Inter-Variable.ttf), DgSansKazakh.

Also in the app: autosave (projects/<name>.json, last project reopens; saved projects in the top menu with 📁),
inspector buttons ✨ auto colour, 🎵 Demucs, 🎥 multicam; left panel 🎞 B-roll search; 💾 SRT.

Tools (tools/*.py, each tested): face.py (YuNet, ~10x real time), separate.py (Demucs htdemucs on MPS, venv
~/.venvs/demucs, ~9 s per 36 s), autocolor.py (gray-world + exposure/contrast fit; app uses 60 % of the white balance),
sync.py (GCC-PHAT, exact to 10 ms, confidence > 0.25 = real match), broll.py (Mixkit, only 2160p-licensed clips;
get reads only --dur s over HTTP, reuses fetched clips; uploads/mixkit_*.mp4 is the B-roll cache).

## Known limits (Dec 2026)

Mixkit licensed B-roll is almost all horizontal (cropped to 9:16); B-roll download speed depends on the network
(slow network: minutes per clip). Background removal (BiRefNet) is slow (~69 s per 3 s). MLX Whisper speed varies.
