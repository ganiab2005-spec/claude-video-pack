---
name: sound-power
description: Sound placement playbook for a "мощьный" keynote or trailer feel. Use when a finished or nearly finished video (HyperFrames project or mp4) needs powerful sound: layered hits on every major event, risers that land on the hit, reverse swells into reveals, whooshes on the motion peak, a drop before the biggest moment, ducking, reverb, count-up ticks, a final hit and tail, mixed to -14 LUFS / -1 dBTP. Triggers: "дыбысын мықты қыл", "Apple сияқты дыбыс", "sound design", "SFX қой", "/sound".
---

# Sound power

A keynote sound is not loud. It is ordered. Every big picture change gets a stack of sounds that hit the same frame, the music steps back for it, and the biggest moment is preceded by silence. This file is the order of work and the numbers.

## 1. Inputs

- **Event list** (time in seconds, kind, weight 1–3). Weight 3 = flip, reveal, logo. Weight 2 = card in, scene cut, number lands. Weight 1 = small UI moves, list items, ticks.
- **Music bed:** `sound/music_fit.wav` from the `music-fit` agent, already chosen, edited to the picture and normalized to -18 LUFS. Its grid is in the `music_fit:` block of `sound/music_fit.md`.
- **Frame rate** of the video (`ffprobe -show_entries stream=r_frame_rate`). One frame at 30 fps = 33 ms, at 60 fps = 17 ms.

### Getting events

HyperFrames project: read `index.html` (and its compositions). Each clip has `data-start` / `data-duration`; GSAP tweens give `tl.to(sel, {...}, t)` / `tl.from(..., t)` positions plus `duration` and `ease`. For each tween write: start, end, and the **motion peak** (for `expo.out` / `power4.out` the fastest moment is the first 10–15 % of the tween; for `inOut` eases it is the middle; for `in` eases it is the end).

Plain mp4: cuts with
```
ffmpeg -i v.mp4 -vf "select='gt(scene,0.25)',showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
```
then a 10 fps contact sheet around each cut to name the event and see where motion peaks. Look at the frames yourself. Weight comes from what you see, not from the scene score.

### Music BPM and bars

Read `bpm`, `bar_s`, `first_downbeat_video_s` and `anchors` from the `music_fit:` block of `sound/music_fit.md`; `beat = 60/bpm`. The bed starts at video time 0. Do not slide, cut or stretch it: music-fit already placed its downbeats on the big moments. If a weight-3 event is more than 2 frames off a downbeat, carry it with the SFX stack and note it in the cue sheet. If `music_fit.wav` is missing, ask the caller to run `/music` first (or, only if the project already has a bed the user chose, measure it with `musicfit.py` from the `music-fit` skill).

## 2. Layering laws

Every weight-3 event gets a full stack, all onsets on the same sample:

| layer | what | role / tags to search | gain (pre-master) |
|---|---|---|---|
| sub | deep boom, 30–80 Hz body | `impact` + `boom`, `deep`, `sub`, `cinematic` | -3 to -6 dB |
| mid | impact, braam, slam | `impact` + `hit`, `slam`, `text-slam`, `reveal` | -6 to -9 dB |
| top | transient, shimmer, flash | `impact`/`ui` + `flash`, `shimmer`, `snap`, `click` | -10 to -14 dB |
| air | reverb tail of the stack | (made in the mixer) | -14 to -18 dB wet |

- Weight 2: mid + top, or a lighter sub at -9 dB. Weight 1: top only (tick, pop, click) at -14 to -18 dB.
- Low-cut the mid and top layers at 120 Hz and low-pass the sub at 150 Hz so they do not fight. Only one layer per stack carries the sub.
- Never stack two sounds of the same role on the same event. Never reuse the exact same file on two neighbouring events; rotate candidates.
- Variety on repeats: ±1 dB gain and ±2 % pitch (resample) between hits of the same kind.

## 3. Timing rules

- **Hits:** the sound's measured onset (not its file start) lands 1–3 frames **before** the visual event (default 2 frames, about 33–67 ms). That reads as exactly on the beat. Place with `t_place = t_event - lead - onset_offset`.
- **Risers:** length in bars: 1 bar for a weight-2 event, 2 bars for a weight-3, 4 bars only for the single biggest moment. The riser's **peak** (find it, it is rarely the file end) lands exactly on the hit sample. Fade its last 20 ms so it does not click. Trim from the front, never from the back.
- **Reverse swells:** into reveals. End the swell 0–1 frame before the reveal, length ½ to 1 bar. Make one with `areverse` on a hit's reverb tail if the library has none.
- **Whooshes:** the loudest point of the whoosh sits on the **motion peak**, not on the motion start. For a 0.6 s `expo.out` slide that starts at t, the peak is about t + 0.06–0.1 s, so the whoosh's peak goes there.
- **Drop:** one beat before the biggest moment, cut the music (and any riser that is not the main one) to silence or -24 dB with a 30 ms fade. Then the full stack hits with the music back on the downbeat.
- **Count-ups:** a tick per visible number change, at -16 to -20 dB, capped at about 12 ticks per second (skip ticks above that), slight pitch rise toward the end, and a weight-2 hit when the final number lands.
- **Ending:** last hit on the logo or lockup plus a natural tail of 1.5–3 s. The music's ending is music-fit's job (`ends_at_s`); do not add a fade over it, only stack the final hit on it.
- **Silence is a layer.** Leave at least one bar with no SFX between stacks so hits stay big.

## 4. Gain staging and processing

- Work in float, 48 kHz stereo. Music bed at -18 to -20 LUFS before the master (`music_fit.wav` arrives at -18); SFX gains as in the table. Voice, if present, stays the loudest thing at speech moments (voice around -16 LUFS short-term, music under it at -26 to -28).
- **Sidechain ducking:** music ducks 4–6 dB under weight-3 stacks, 2–3 dB under weight-2, nothing under weight 1. Attack 5–10 ms, hold the length of the hit body (about 150 ms), release 250–400 ms. Under voice: 8–10 dB.
- **Hall reverb on hits:** a short convolution tail made in numpy (exponentially decaying noise): RT60 about 1.2–1.8 s, pre-delay 20 ms, low-cut the wet at 200 Hz, wet at -14 to -18 dB under the dry. Hits only, never on ticks or music.
- **Stereo width on whooshes:** Haas delay of 8–15 ms on one side, or a pan sweep left to right that follows the on-screen direction. Keep the sub and hits mono (below 150 Hz in mono).
- **Master:** a soft limiter (`alimiter=limit=0.89`) is fine, then two-pass `loudnorm` to I=-14, TP=-1, LRA=11 (first pass `print_format=json`, second pass with `measured_*` and `linear=true`).

## 5. Searching the library

The SFX library lives in `~/.claude/skills/ghost-editor/library/sfx/` with `manifest.json`: a dict `name → {file, role, tags, duration, peak_db, licence, licensed, ...}`. It grows, so never hard-code file names. Search by role and tags every time:

```python
import json, os
LIB = os.path.expanduser("~/.claude/skills/ghost-editor/library/sfx")
M = json.load(open(f"{LIB}/manifest.json"))

def find(role=None, tags=(), max_dur=None, exclude=()):
    out = []
    for name, v in M.items():
        if name in exclude or not v.get("licensed", True):
            continue
        if role and v.get("role") != role:
            continue
        score = len(set(tags) & set(v.get("tags", [])))
        if tags and score == 0:
            continue
        if max_dur and v.get("duration", 0) > max_dur:
            continue
        out.append((score, name, f"{LIB}/{v['file']}"))
    return sorted(out, reverse=True)

subs = find("impact", ["boom", "deep", "sub", "cinematic"])
```

If a search finds nothing, widen it (drop a tag, then the role), print the roles and the most common tags, and only then synthesize the missing sound with ffmpeg lavfi (sine sweep for sub, filtered noise for whoosh, `areverse` for swells). Name synthesized files after their role and say so in the cue sheet.

## 6. Auditioning candidates

Before placing a sound, measure each of the top 3 candidates:

- Loudness: `ffmpeg -i f.wav -af ebur128=peak=true -f null -` → integrated LUFS and true peak.
- Onset: first 5 ms window above -30 dBFS after the start (numpy), so placement uses the real transient.
- Peak time (for risers and whooshes): position of the max of the 20 ms RMS envelope.
- Low/high content: RMS below 120 Hz vs above 4 kHz, to know which layer it can fill.

Pick by fit to the layer, then normalize the chosen sound to the layer's target loudness before applying the table gain. Keep a short line per pick in the cue sheet.

## 7. Mixer template

One script, `sound/mix.py`, in the project folder (or edit the existing mix script if there is one). Shape, as in the user's GOST keynote `mix.py`:

1. Constants: `SR=48000`, `DUR` from ffprobe, `FPS`, ffmpeg path (`~/.local/ghost-mamba/envs/ghost/bin/ffmpeg`), `MUSIC = sound/music_fit.wav` loaded at 0 onto the `music` bus.
2. `load(path, ss, t)` → float32 stereo via ffmpeg pipe; `put(buf, x, t, db)` adds at a sample index.
3. A **cue list** as data: `(t_event, event, [(layer, path, db, onset, peak)])`. Placement math (lead frames, onset, riser peak) is done from this list, not by hand.
4. Separate buses: `music`, `hits` (sub/mid/top), `fx` (whooshes, risers, swells), `ticks`, `voice` if any.
5. Reverb on the `hits` bus by convolution; width on the `fx` bus.
6. Duck envelope from the cue list weights (not from the waveform), applied to `music`.
7. Drop: zero the music one beat before the biggest event.
8. Sum, soft limit, write a raw wav, two-pass loudnorm to -14 LUFS / -1 dBTP, write `sound/mix.wav` and `sound/cues.md`.
9. Optional: mux into the video with `-c:v copy -c:a aac -b:a 256k` as `*_sound.mp4`.

## 8. Checks before reporting

- `ebur128`: integrated -14 ±0.5 LUFS, true peak ≤ -1 dBTP, no sample at 0 dBFS.
- Alignment: for every cue, find the onset in the final mix within ±150 ms of the planned time; it must be within ±1 frame of `t_event - lead`. List the misses and fix them.
- Look at a waveform image (`showwavespic`) with event lines drawn, and at the spectrum around the biggest hit (sub present, no mud at 200–400 Hz).
- Listen order if a human checks: first 5 s, the drop, the biggest hit, the ending.

## 9. Cue sheet format

`sound/cues.md`:

| time | event | layers (file @ dB) | duck | note |
|---|---|---|---|---|
| 06.25 | white→black flip (w3) | deep-boom @-4, cine-hit @-7, film-flash @-12, hall -16 | -5 dB | riser 2 bars ends here, drop at 5.78 |

Then one line each: BPM and grid, final LUFS / true peak, alignment result, any synthesized sounds.

## Never

- Never put a sound on every frame of motion. Weight 1 events can stay silent.
- Never let two weight-3 stacks sit less than one bar apart.
- Never use a sound marked `licensed: false` in a published video.
- Never call it done without the loudness and alignment checks above.
