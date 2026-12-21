# "Shot on iPhone 14 Pro | Cinematic Mode 4K" (Christian Maté Grab) — editing breakdown

Source: https://www.youtube.com/watch?v=oY9qKzEvIaM (downloaded copy: 1280x640, **2:1 frame**, 25 fps, 123.09 s, AV1 + Opus).
No speech, no captions. Music + picture only. A foggy autumn day: a lone walker, roads, forest, macro textures.

How this was measured:
- ffmpeg `scene` score on every frame (3077 frames). Real cuts score 0.23–0.81; the rest are below 0.15.
- Start, middle and end frames of every shot, viewed as contact sheets; the intro and the 0.44 s insert viewed frame by frame.
- Camera motion from phase correlation (5 fps, 640x320). Focus change from 3x3-grid Laplacian variance at the start vs the end of each shot.
- Grade from ffmpeg `signalstats` (1 fps).
- Audio: spectral-flux onsets, band energies and EBU R128 loudness, with numpy only.
- Shot types and moves are judged by eye from the frames. Pan/tilt numbers are in pixels of a 640x320 frame.

## 1. Shot list

| # | In–Out (s) | Len | Size / subject | Camera | Focus | Transition in |
|---|---|---|---|---|---|---|
| 00 | 0.00–3.00 | 3.00 | **Flash-forward trailer**: ~15 shots from later in the film, 2–5 frames each (fence/web, road, tunnel, forest, machine, pole, fir, leaves, ivy, boot, undergrowth, walker's back, forest sign, trees). Then 2.76–3.08: white hand-painted brush numerals over the sawdust and road shots, with film scratches and an orange film-burn leak at 2.88 | mixed | mixed | Cut from 1 black frame. Flashes change every ~0.2 s |
| 01 | 3.00–6.24 | 3.24 | Extreme wide: tree-lined road in fog, small figure walking away, centred | Locked off | Deep | Hard cut out of the brush numerals. **Title** "CHRISTIAN MATÉ GRAB" (small white box, black caps) at frame centre **4.4–6.6 s**. It flickers on over ~3 frames and stays ~0.35 s past the cut into shot 02 |
| 02 | 6.24–9.60 | 3.36 | Close-up: dry stalks holding a dew-covered spider web, grey field behind | Locked off | Shallow DOF, sharp foreground, soft fog background (no change in the shot) | Hard cut |
| 03 | 9.60–13.04 | 3.44 | Extreme close-up: leaf with water beads | Near static | Shallow | Hard cut |
| 04 | 13.04–16.40 | 3.36 | Through-windshield POV: driving up to a parked truck, orange van passes | Moving car, handheld (pan +87 px, tilt −60 px) | Deep | Hard cut |
| 05 | 16.40–20.12 | 3.72 | Wide: tree avenue from the moving car, trees slide past | Tracking from the car (vertical drift −189 px) | Deep | Hard cut |
| 06 | 20.12–23.44 | 3.32 | Wide: road with power lines and hedge | Slow forward drift | Deep | Hard cut |
| 07 | 23.44–29.92 | **6.48** | Wide: sawdust piles, sawmill in fog | Locked off | Deep | Hard cut (first 2-bar hold) |
| 08 | 29.92–33.72 | 3.80 | Low angle: spruce trunks in fog | Slow slide right (+26 px) | Deep | Hard cut |
| 09 | 33.72–40.40 | **6.68** | Extreme wide: forest crossroads, small walker by a sign | Locked off | Deep | Hard cut |
| 10 | 40.40–43.24 | 2.84 | Medium shot from behind: the walker, path and fog behind | Locked off | Cinematic Mode: subject sharp, background blurred | **Cut-in** on the same subject (wide to medium) |
| 11 | 43.24–49.60 | **6.36** | Wide: walker pushes into wet undergrowth | Locked off | Deep | Hard cut, on an onset (−97 ms) |
| 12 | 49.60–52.96 | 3.36 | Ground-level close-up: hiking boot on gravel, bench as bokeh | Locked off | Very shallow | Hard cut, on beat (−49 ms) |
| 13 | 52.96–56.00 | 3.04 | Flat-lay close-up: ivy carpet with fresh shoots | Slight drift | Medium | Hard cut |
| 14 | 56.00–59.12 | 3.12 | Close-up: wet leaves | Slight drift | Shallow | Hard cut, on beat (−63 ms) |
| 15 | 59.12–60.68 | **1.56** | Low angle: fir branches (half bar) | Slide left (−28 px) | Deep | Hard cut, on beat (+21 ms) |
| 16 | 60.68–63.84 | 3.16 | Dark foreground frame of trees, power pole and sawdust in fog behind | Very slow sideways slide (parallax) | Background soft | Hard cut, on beat (−29 ms) |
| 17 | 63.84–68.00 | 4.16 | Close-up: rusty machine part against bokeh leaves | Locked off | Very shallow | Hard cut, on beat (−55 ms) |
| 18 | 68.00–68.44 | **0.44** | **Jitter insert**: forest shot jumping left and right, showing black edges (11 frames) | Shake effect | Deep | Hard cut **on the strongest hit in the track** (onset 67.94, 2–5x stronger than a normal beat) |
| 19 | 68.44–71.80 | 3.36 | Extreme wide: dark bridge or tunnel silhouette, tiny figure, flat grey sky | Locked off | Deep | Hard cut |
| 20 | 71.80–75.00 | 3.20 | Wide: S-curve road through foggy forest | Forward push along the road (−37/−65 px) | Deep | Hard cut |
| 21 | 75.00–77.24 | 2.24 | Close-up shot through a soft chain-link fence: dew-covered webs on scaffolding, red post | Locked off | Foreground soft, web sharp (layered depth) | Hard cut. Rhymes with the web in shot 02 |
| 22 | 77.24–81.36 | 4.12 | Extreme wide: forest path, tiny figure | Locked off (slight slide) | Deep | Hard cut |
| 23 | 81.36–87.68 | **6.32** | Medium shot from behind: walker steps away into the forest (red beanie) | Locked off, subject walks out of frame depth | Cinematic Mode keeps the subject in focus as he walks away | **Cut-in** wide to medium. Repeats the 09 to 10 pattern |
| 24 | 87.68–91.08 | 3.40 | Low angle: tree canopy against white sky | Slow tilt (+59 px) | Deep | Hard cut, on beat (+22 ms) |
| 25 | 91.08–94.20 | 3.12 | Wide: farm and village buildings in fog | Locked off | Deep | Hard cut |
| 26 | 94.20–107.00 | **12.80** | Extreme wide: walker walks away down a path into fog until he is a dot | Locked off | Deep | Hard cut. **4-bar final hold.** Bass drops out from ~96 s |
| 27 | 107.00–123.09 | 16.1 | End cards on black. 107.0–111.2 "SHOT ON IPHONE 14 PRO / Cinematic mode / standard camera app". 111.2–116.4 "INSTAGRAM @handle". 116.4–120.0 logo box "CHRISTIAN MATÉ GRAB". 120–123 black | — | — | **Hard cut to black exactly on the bass re-entry** (scene score 0.81, the highest in the film). Card changes are hard cuts |

Transitions: **every transition is a hard cut.** There are no dissolves, whips or zoom transitions. The only "effects" are the intro flash trailer with the brush numerals and film burn, the title flicker, and the 0.44 s jitter insert.

Rack focus: **no pronounced in-shot rack focus was measured.** Focus change between the start and end of each locked-off shot stays within about ±0.7 log2 of sharpness. The bigger values come from camera or subject motion. Cinematic Mode is used for **static shallow depth of field** (shots 02, 03, 12, 17, 21) and for **subject-tracking focus** (shots 10 and 23).

## 2. Measured cut rhythm

- Body of the film (3.00–107.00): **26 shots, mean 4.0 s, median ~3.36 s.** Shortest 0.44 s (jitter insert). Longest 12.80 s (final shot).
- The intro trailer runs ~15 flashes in ~2.8 s, about **0.18 s (4–5 frames) per flash**. It cuts ~20x faster than the body.
- **Shot lengths follow musical bars, not beats.** The beat period is 0.80 s (≈75 BPM, measured from the regular onsets at 43–68 s). One bar of four beats is 3.2 s. The intro section runs slightly slower, with ~3.36 s spacing.
  - 1 bar (≈3.0–3.4 s): shots 01–06, 12–14, 16, 19, 20, 24, 25. This is the default.
  - Half a bar (1.56 s): shot 15, the only "quick" cut, just before the build to the hit.
  - 2 bars (≈6.3–6.7 s): shots 07, 09, 11, 23, the long breathing holds.
  - 4 bars (12.80 s, an exact multiple): final shot 26.
- How the pacing moves:
  1. 0–3 s: frantic flash trailer.
  2. 3–23 s: steady one-bar cuts (6 shots of 3.2–3.7 s) to set the place.
  3. 23–50 s: slower. Three 2-bar holds, the walker appears.
  4. 50–68 s: quicker again (3.0, 3.1, 1.56, 3.2 s), macro textures, building.
  5. 68 s: hit, with the 0.44 s jitter insert.
  6. 68–94 s: back to bar cuts with one 2-bar hold.
  7. 94–107 s: a 12.8 s final hold.
- **Cuts against the beat:** 33% of cuts land within 80 ms of a detected onset. Random times give 12%. In the rhythmic section (43–68 s), 7 of 8 cuts land 21–97 ms before or after an onset (49.60, 56.00, 59.12, 60.68, 63.84, 68.00, 43.24). In the soft ambient opening (3–23 s), onsets are too weak to align with. The cuts there follow the phrase grid (~3.36 s) instead.
- Cuts often come 20–100 ms **before** the detected onset (picture slightly ahead of the sound). This is common practice: the eye reads the cut as "on" the beat.

## 3. Techniques

**Opening hook (0–3 s).** A sub-bass boom with a dense, bright stutter or riser layer (energy up to ~11 kHz, onsets every ~0.15 s) plays under a **flash-forward of the film's own best shots**, 4–5 frames each. Then hand-painted white brush numerals with scratches and a film-burn leak, like a film-leader countdown. The trailer promises the whole look in 3 s. Then everything stops: a locked-off, near-symmetrical extreme wide of a lone walker on a foggy road (3.00 s). The jump from chaos to stillness is the hook.

**Title treatment.** A small white box with black caps sits dead centre at 4.4–6.6 s. It flickers on over ~3 frames and holds across the first cut, so the cut does not break the title. It is tiny, about 9% of frame width, which keeps the image the hero.

**Shot grammar: wide, cut-in, macro, repeat.**
- The film alternates **lone-figure extreme wides** (01, 09, 11, 19, 22, 26), where the person is under 5% of frame height, with **macro textures**: web, leaf, boot, ivy, leaves, machine, fence and web.
- Two **cut-ins on the same subject** (09 to 10, and 22 to 23) go straight from extreme wide to a medium shot from behind. It is the only way the walker is ever shown closer. His face is never seen: he is a stand-in for the viewer.
- Macros come in **clusters** (12 boot, 13 ivy, 14 leaves, 15 fir), cut on the beat, to build energy before the hit.

**Graphic and motif rhymes.** The dewy spider web appears at 02 and returns at 21, shot through a fence. The leaf macros (03, then 13–14) also come back. The walker walking away on a road opens the body (01) and closes it (26). Warm accents (orange van, sawdust piles, red fence post, rust, the walker's red/maroon beanie) recur against the green-grey world.

**Camera movement.** About 70% of shots are locked off or barely drifting. Movement is saved for:
- the vehicle shots (04–06, 20), with forward or tracking motion;
- slow slides or tilts on trees (08, 15, 16, 24) for parallax depth.

There is no handheld shake in the walker scenes, so the stillness reads as "cinematic".

**Speed ramps.** None detected. All footage plays at normal speed. The intro trailer gets its speed from cut speed, not from a speed ramp.

**Hit moment (68.00 s).** The strongest transient in the track (onset 67.94) gets a 0.44 s (11-frame) shake/jitter insert showing black edges. This is the only "effect" in the body, used exactly once. After it, the music brightens: 600–3000 Hz energy rises about +10 dB from 68 s on.

**Colour grade (measured).**
- Very low saturation: signalstats SATAVG median 3.2, max 11 (8-bit). U and V stay near neutral (127/126.6).
- Low-key: average luma median 69/255 (~27%). "High" luma (90th percentile) median 135. Peaks median 195: **the fog highlights never clip**, so the sky reads as soft grey paper.
- Blacks sit near 5 but the low (10th percentile) is 26: dense but not crushed to nothing.
- Palette:
  - fog: cool teal-grey;
  - foliage: deep desaturated green to teal;
  - shadows: near-black green;
  - small warm accents kept but muted: sawdust tan, orange van, rust, red beanie.

  This is a "moody forest / PNW" teal-green and grey look with a few protected warm accents (no faces or skin on screen). It does not use the strong teal-and-orange split.
- The frame is 2:1, a cinematic crop of 16:9, with no visible grain.

**Sound design.** Music only (integrated −10.8 LUFS, true peak +0.8 dBTP: loud, typical of YouTube uploads of this genre, and hot).
- Bass-led cinematic or ambient-electronic track, ~72–75 BPM.
- Structure the edit follows:
  - 0–3 s: sub boom and bright stutter (trailer).
  - 3–43 s: dark, low (centroid ~130 Hz).
  - 43–68 s: steady 0.8 s pulse (cut on the beat here).
  - 68 s: hit, and the track gets brighter.
  - **96–106 s: breakdown.** The sub-bass (20–150 Hz) drops from ~70 dB to ~22 dB, leaving only a thin mid and high texture under the final 12.8 s walking-away hold.
  - **107.0 s: the full bass slams back on the exact frame of the cut to black** and plays under the end cards.
- No added SFX or ambience could be identified.

**Ending.**
1. A 4-bar locked-off extreme wide: the walker shrinks to a dot in the fog while the music empties out.
2. A hard cut to black on the bass return.
3. Three short hard-cut text cards (camera credit, handle, logo box).
4. 3 s of black.

The emotional ending is "silence and distance", and the energy return is spent on the credits.

## 4. Reusable rules

1. **Cut on bars, hold on multiples.** Pick the track's bar length (here 3.2 s at 75 BPM) and make 1 bar the default shot length. Use 2 bars for "breathing" wides, ½ bar only to push into a climax, and 4 bars for the final shot. Do not cut on every beat.
2. **Put the cut 1–3 frames before the musical onset** (20–100 ms early). It feels exactly on the beat.
3. **Open with a 2–3 s flash-forward of your best shots at 4–5 frames each over a riser or stutter, then slam into a still, symmetrical wide.** The contrast between chaos and stillness is the hook. A small centred title that holds across the next cut finishes the opening.
4. **Alternate scale hard: lone-figure extreme wide, then macro texture, and only rarely a cut-in to a medium shot from behind** (never the face). Cluster 3–4 macros on consecutive beats to build energy before a hit.
5. **Use one effect, once, on the biggest transient.** Here a 0.44 s jitter insert on the drop. Everything else is a hard cut, with no dissolves or whips.
6. **Keep the camera locked off for people and let only vehicles or trees move.** In iPhone Cinematic Mode, use it for static shallow depth of field and subject tracking. You do not need a showy rack focus to get the "cinematic" read.
7. **Grade for fog: low saturation, low-key mids, unclipped highlights, dense blacks, and 1–2 muted warm accents** (a red beanie, an orange van) against the teal-green and grey. Repeat those accents so the eye has a thread.
8. **End by emptying the music under a long hold, then cut to black on the music's return.** Let the energy carry the credits.
