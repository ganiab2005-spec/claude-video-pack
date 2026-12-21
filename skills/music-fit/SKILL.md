---
name: music-fit
description: Background music playbook. Use when a video (HyperFrames project or mp4) needs a music bed that truly suits the picture, or when the user says the music does not fit ("музыка сай келмейді", "музыка жараспайды", "/music"). Reads the film's events and emotional curve, writes a music brief, searches the ghost-editor music library by fields, measures the shortlist (BPM, downbeats, sections, loudness), scores fit, then edits the chosen track like a music editor (offset, whole-bar cuts and loops, small stretch) so the biggest picture moments land on downbeats and the music ends on the last picture moment. Hands a clean -18 LUFS bed to sound-power.
---

# Music fit

Wrong music is usually not a bad track. It is a track with the wrong energy for the subject, or a good track whose bars and sections ignore the picture. This file is the order of work and the numbers. Tools: `~/.local/ghost-mamba/envs/ghost/bin/{ffmpeg,ffprobe,python3}` (numpy only: no scipy, librosa or rubberband). Helpers: `musicfit.py` next to this file (if the path is unclear: `find ~/.claude -path "*montage-mind*/skills/music-fit/musicfit.py"`).

Outputs go in `<project>/sound/`: `music_brief.md`, `fit_music.py`, `music_fit.wav`, `music_fit.md`.

## 1. Read the film

- **Length and fps:** `ffprobe -v error -show_entries format=duration:stream=r_frame_rate`.
- **Events:** HyperFrames: `data-start` / `data-duration` and GSAP tween positions in `index.html` and compositions. If the project has `PSYCHOLOGY.md` (montage-mind's beat sheet), use its beat table first. Plain mp4: `ffmpeg -i v.mp4 -vf "select='gt(scene,0.25)',showinfo" -an -f null - 2>&1 | grep -o "pts_time:[0-9.]*"`, then look at 10 fps frames around each cut. If `sound/events.md` from sound-power exists, reuse it.
- **Weights:** 3 = flip, reveal, logo, the climax; 2 = scene change, card in, number lands; 1 = small moves. Mark the **climax** (one moment) and the **final picture moment** (logo, lockup, last line).
- **Emotional curve:** split the film into sections and label each: calm, build, flip, peak, resolve. Give each an energy 1–5.
- **Subject and audience:** what it is about and who watches it. This sets the genre gate (section 3).

## 2. Music brief (`sound/music_brief.md`)

1. **BPM range that fits the cut grid.** Take the gaps between weight-2/3 events. For each candidate BPM from 70 to 150 in 0.5 steps, bar = 240 / BPM; score the share of gaps within ±2 frames of a whole number of beats (prefer whole bars). Keep the top 2–3 BPM bands (±3 %). Also accept half or double tempo.
2. **Energy per section,** from the curve: e.g. `0–4 s calm 1, 4–9 s build 2→4, 9.0 flip, 9–14 peak 5, 14–16 resolve 2`.
3. **Instrumentation:** what carries it (pads, piano, strings, pulse, synth arps, percussion) and what is allowed in the low end.
4. **Avoid list:** from the genre guide and the subject.
5. **Must-land moments:** the climax and the final moment, plus at most one more weight-3 event.

## 3. Genre to content

| content | fits | avoid |
|---|---|---|
| Islamic study, Quran words, sira, hadith | slow pads, soft strings, low drone, sparse piano, 60–90 BPM or no pulse | party, comedic, lo-fi hip hop, EDM drops, heavy vocals, sexy or club beats |
| tech / product keynote, launch | clean pulse 100–128 BPM, synth arps, cinematic hits, one clear build and drop | comedic, lo-fi, ukulele, childish |
| AI tools, tutorials | light electronic 95–120 BPM, minimal, steady | big trailer drama under a calm explainer |
| English words, education for young viewers | bright, light percussion 100–120 BPM | dark tension, horror pads |
| emotional story, advice | piano and strings, 70–95 BPM, slow build | constant four-on-the-floor |
| trailer, hype | percussion and braams, 120–140 BPM or half-time, risers | flat loops with no sections |

For the religious accounts, some of the audience avoids musical instruments. Offer a pad or drone without melody, or an SFX-only / voice-only bed, and ask the user before choosing instruments for those posts.

## 4. Search the library

`~/.claude/skills/ghost-editor/library/music/manifest.json` is a dict `name → {file, mood, styles, licence, lufs_i, duration, ...}`. Another agent keeps adding tracks and fields (`bpm`, `sections`, `energy_curve`, `best_for`, `has_vocals`, `dignified`). Search by fields every time, never hard-code names, and treat a missing field as "measure it", not "exclude it". Read the manifest only; never write to it.

```python
import json, os
LIB = os.path.expanduser("~/.claude/skills/ghost-editor/library/music")
M = json.load(open(f"{LIB}/manifest.json"))
BAD = {"comical", "comedy", "party", "lo-fi", "lofi", "funny", "silly", "childish", "vocal", "vocals"}

def search(moods=(), styles=(), best_for=(), bpm=None, min_dur=0, dignified=False, no_vocals=False):
    out = []
    for name, v in M.items():
        tags = set(v.get("mood", [])) | set(v.get("styles", [])) | set(v.get("best_for", []))
        if dignified and (tags & BAD or v.get("dignified") is False):
            continue
        if no_vocals and v.get("has_vocals") is True:
            continue
        if v.get("duration", 1e9) < min_dur:
            continue
        s = 2 * len(set(moods) & tags) + len(set(styles) & tags) + 2 * len(set(best_for) & tags)
        if dignified and v.get("dignified") is True:
            s += 3
        if bpm and v.get("bpm"):
            lo, hi = bpm
            b = v["bpm"]
            s += 2 if any(lo <= b * k <= hi for k in (0.5, 1, 2)) else -2
        out.append((s, name, f"{LIB}/{v['file']}"))
    return sorted(out, reverse=True)
```

Shortlist 5. If fewer than 3 score above 0, widen (drop styles, then moods), and print the moods in the library so the gap is visible.

## 5. Measure the shortlist

```
~/.local/ghost-mamba/envs/ghost/bin/python3 <skill folder>/musicfit.py a.mp3 b.mp3 ...
```

`musicfit.py` does, per track (22.05 kHz mono, 10 ms hop):

- **BPM:** RMS in dB → half-wave rectified diff = onset envelope → FFT autocorrelation over 60–180 BPM, each lag scored with half its double lag, parabolic refinement, then folded into 70–160. Check it against the manifest `bpm` if present; if they differ by a factor of 2, both are right, pick the one that matches the brief.
- **First beat:** the phase (0.5-hop steps) that puts the most onset energy on the beat grid.
- **First downbeat:** of the 4 beat phases, the one with the most onset energy below 150 Hz (kick).
- **Sections:** per bar, loudness and spectral centroid, robust z-scored (median / MAD); a boundary where the bar-to-bar change is above mean + 1σ. The script prints raw boundaries; you snap them to 4- or 8-bar phrases from the first downbeat (round `(t - downbeat) / bar` to a multiple of 4) after listening.
- **Bar loudness:** dB of each bar against the median bar, to see the track's own energy curve (use it for the rubric's energy correlation).

Also run `ffmpeg -i f -af ebur128=peak=true -f null -` (integrated LUFS, true peak) and listen to the first 10 s, the biggest section change and the ending with your eyes on the bar energy. Check vocals by ear or by the manifest; any lead vocal is a red flag under speech or for dignified content.

## 6. Score fit (0–100)

| part | points | how |
|---|---|---|
| genre and mood vs brief | 25 | 0 if it hits the avoid list; this part is a gate |
| tempo vs cut grid | 20 | share of event gaps within ±2 frames of whole beats at the track's BPM (or half/double) |
| energy curve vs picture curve | 20 | correlation of bar energy (after the planned offset) with the section energies |
| a section change or drop available for the climax | 15 | a boundary or the loudest bar onset within reach of the climax with ≤ 1 edit |
| a natural ending for the final moment | 10 | a final hit, a phrase end or a ring-out that can sit on the last picture moment |
| cleanliness | 10 | no lead vocal, no long silent intro, no clipping, licensed |

Pick the top score. If the best is under 60, or it scores 0 on genre, say so plainly in `music_fit.md`, keep the best fallback, and propose what to fetch: a brief with BPM, length, sections and instrumentation, and where to get it (Mixkit / Pixabay free libraries, or a paid generator: `video-to-music` (Sonilo), `elevenlabs-music`, `suno-music`, `minimax-music`, if installed). Paid APIs only with the user's yes.

## 7. Fit the track to the picture

Anchors first: A1 = climax, A2 = final picture moment, A3 = one more weight-3 event if reachable.

1. **Offset.** Choose `ss` (start point inside the track) so a strong downbeat, preferably a section start or drop, lands on A1. Hits read as on time when the musical onset is 1–2 frames **before** the picture event, so aim the downbeat at `A1 - 1 frame`.
2. **Gap A1 → A2.** Compare the picture gap with the music gap from the chosen downbeat to the music's natural ending (last hit or phrase end). Close the difference in this order:
   - **Whole-bar cuts or loops** at bar lines: remove or repeat 1, 2 or 4 bars (keep 4-bar phrases intact when you can).
   - **Time-stretch** ≤ 4 % with `atempo` (0.96–1.04). If `ffmpeg -filters | grep rubberband` ever finds it, prefer `rubberband=tempo=...` for pitch-safe quality. Never stretch more than 4 %.
   - **Sub-bar remainder:** shift the ending point inside the last bar (end on a beat, not mid-note), or let the ring-out run past the last frame and fade only the tail.
   - Worked example: 120 BPM, bar = 2.0 s. Bar edits move the gap in 2 s steps, so a remainder up to ±1 s is left; 4 % of a 10 s gap is only 0.4 s. So cut bars to within ±0.4 s, then stretch.
3. **Before A1.** If the music has to start earlier than its intro allows, splice its intro onto a later bar (intro bars + the bars leading into the drop), or start inside a calm section. The video's first frame should have music within 0.2 s unless silence is the design.
4. **A3.** Only if it falls within ±2 frames of a downbeat after steps 1–3, or one more bar edit gets it there without breaking a phrase. Otherwise leave it and note it for sound-power (an SFX hit carries it).
5. **Ending.** The music's natural ending or final hit lands on A2. No fade-out mid-phrase. If the track has no ending, end on the downbeat of a phrase at A2 with a 1–2 s tail (fade over the tail only), or splice the track's real ending bar onto the last kept bar.

If an anchor cannot be reached within these limits, report it. Never force it with a bigger stretch.

### Edit rules

- Cut at bar lines from the downbeat grid, then move each cut to the nearest rising zero crossing within ±5 ms (`zc_near`).
- Crossfade every join with an equal-power curve (`splice`): **20–40 ms** for sustained music (default 30 ms), **10–15 ms** right before a transient so the drum stays sharp, **60–120 ms** for pads with no drums.
- Join only bars with similar loudness (within 3 dB) and the same chord if you can hear it; a join between different harmony is audible no matter the crossfade.
- Work at 48 kHz stereo float. Load with ffmpeg `-f f32le -ac 2 -ar 48000`.

## 8. Render and check

`sound/fit_music.py` (one script, data-driven: track, `ss`, list of edits, stretch) writes `sound/music_fit.wav` at the video's exact length (pad silence or trim the ring-out past the end).

- **Loudness:** normalize the bed to **-18 LUFS integrated** (two-pass `loudnorm` with `linear=true`, TP -2). Library tracks sit at -7 to -11 LUFS, so this step is always needed.
- **Joins:** `clicks(y, joins, sr)` flags a join whose 2nd-order prediction error is above 2× the 99th percentile of the 200 ms around it. Zero flags required; fix with a zero-crossing move or a longer crossfade.
- **Alignment:** for each anchor, the nearest strong onset in `music_fit.wav` must be within ±1 frame of `anchor - 1 frame`.
- **Look:** a `showwavespic` image of the bed with event lines; check the energy rises and falls with the sections.
- **Mux a preview** if the user wants to hear it alone: `-c:v copy -c:a aac -b:a 256k` → `*_music.mp4`.

## 9. Hand-off file (`sound/music_fit.md`)

Start with this block, exactly, so sound-power can parse it:

```
music_fit:
  file: sound/music_fit.wav
  track: <manifest name>
  bpm: 120.0
  first_downbeat_video_s: 0.42
  bar_s: 2.0
  lufs_i: -18.0
  ends_at_s: 16.0
  ss: 31.80
  edits: ["cut bars 9-10 at 18.4 s (30 ms)", "atempo 1.025"]
  anchors: {"9.03 flip": "downbeat bar 5", "16.00 logo": "final hit"}
```

Then plain text: why this track (score table for the shortlist), the brief it was matched to, each edit and its crossfade, which downbeat lands on which event, unmet anchors, licence.

**Hand-off to sound-power:** it loads `sound/music_fit.wav` at video time 0 on the music bus, reads the grid from the block, does not slide or stretch the music, adds the SFX, ducks the bed under hits (4–6 dB under weight 3, 2–3 dB under weight 2) and under voice (8–10 dB), makes the drop one beat before the climax, and masters to -14 LUFS. If a weight-3 event is still off the grid, sound-power covers it with an SFX hit and notes it; it does not re-pick the music.

## Never

- Never pick by name or habit; search the manifest by fields each time.
- Never use comedic, party, lo-fi or vocal tracks under Islamic study content.
- Never stretch more than 4 %, never cut mid-bar, never fade out mid-phrase.
- Never write into the music library or overwrite the project's original audio.
- Never call it done before loudness, join and alignment checks pass and you have listened to the joins.

Licence: Mixkit's free music licence lists "remixing" among the things it does not allow. Bar edits that fit a track to one video are normal sync editing, but say in `music_fit.md` which track was edited and how, and check the licence page of any other source before editing it.

See also: `~/.claude/skills/montage-lessons/SKILL.md` section 4 (cut on bars, ending); `~/.claude/skills/sound-effects/SKILL.md` (beat-grid check against kicks, licence table, its `MUSIC.md` list of free tracks to fetch); `~/.claude/skills/audio-mastering-mixer/SKILL.md` (hero hit isolation, voice stem -16 LUFS, its stricter ≥12 dB duck under voice); `~/.claude/skills/elevenlabs/SKILL.md` (music generation with `force_instrumental=True` when the library has nothing); and `music-supervision-scoring` (if installed) for a fuller brief and cue-sheet format when a project needs licensing paperwork.
