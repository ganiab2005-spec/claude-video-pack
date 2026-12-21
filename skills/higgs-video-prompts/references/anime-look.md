# The anime look in post: boil, twos and threes, holds, impact frames (round 3, 2026-12-18)

Contents: 1 line boil · 2 twos, threes, mixed · 3 holds · 4 flash, shake, silhouette, accent, a whole hit ·
5 impact stills from the image model (drafts) · 6 Higgsfield finishing models · 7 decision table · 8 sheets · Lesson log

Read this when a clip shimmers, when cutting action shots (frame rate look), and when building the frames
around a hit. Digest of `research/round3-anime-look.md`. Every ffmpeg line below was run with ffmpeg 9.0.2
on the user's Kling 4.5 drafts (`07_break1_v1`, `10_swing_v1`, `11_nine_v1`; 464x832, 24 fps) and checked
frame by frame. Add `-c:v libx264 -crf 14 -pix_fmt yuv420p` and `-an` or `-c:a copy`. `n` counts from 0.

## 1. Line boil

No filter removes it. Measured as change against the previous frame inside still blocks, plus edge
strength, against the original (clips 10 / 11 / 07):

| filter | still-area change | edge strength | by eye |
|---|---|---|---|
| `hqdn3d=0:0:6:6` | -29% / -26% / -24% | -8% / -7% / -4% | clean, slightly softer |
| `atadenoise` (defaults) | -21% / -18% / -15% | under -1.5% | looks like the original |
| `atadenoise` strong | -30% / -34% / -40% | 0 to -6% | brown ink, stipple on blades |
| `deflicker=size=5:mode=am` | +76% / +10% / +132% | 0 | no gain; it only evens whole-frame brightness |
| `tmix=frames=3:weights='1 2 1'` | +157% / +15% / +13% | -5 to -15% | ghosting on every moving shape |
| `tmedian=radius=1` | -27% / -31% / -49% | -4 to -10% | thin lines break into dots |
| `nlmeans=s=8:p=5:r=15` | -36% / -39% / -41% | -24 to -33% | blur |
| `fps=12,minterpolate=fps=24:mi_mode=mci` | +155% / +41% / +46% | -5 to -12% | warped arm, see-through blade |

- Do: `hqdn3d=0:0:6:6` first; `atadenoise` if the softening shows. Nothing else from the table.
- The boil in still areas of these clips is small (0.7–2.6 of 255). What the eye catches is hatch marks
  appearing and vanishing, and no filter repairs that. What helps: twos (the redraw shows half as often), a
  shorter cut, or a new keyframe.
- Cause, per every source read (claimed): screentone, hatching, grain and fine repeating patterns are what
  the video model animates. The user's 45 s Kling prompt asked for "screentone, speed lines". Keyframe:
  flat cel fills, closed lines of one weight, plain grey where screentone would be, locked camera. One
  short negative in the prompt: "flicker, warping, morphing, jitter".
  https://www.screenweaver.ai/blog/manga-to-anime-ai ,
  https://www.cliprise.app/learn/guides/best-practices/ai-image-to-video-failure-fixes ,
  https://scriptlyai.app/blog/fix-flickering-in-ai-video
- An outside ffmpeg recipe for Kling clips (`tmix`, `nlmeans`, `deflicker`;
  https://dev.to/renderio/kling-ai-video-post-processing-with-ffmpeg-naf) hurt on these anime clips.

## 2. Twos, threes, mixed (timeline stays 24 fps)

```
-vf "select='not(mod(n,2))',fps=24"                      # twos: 73 frames in, 73 out, each image held 2
-vf "select='not(mod(n-C,2))',fps=24"                    # twos with the phase anchored on frame C (contact or cut)
-vf "select='not(mod(n,3))',fps=24"                      # threes
-vf "select='between(n,39,48)+not(mod(n,2))',fps=24"     # twos everywhere, ones on frames 39–48
-vf "select='if(between(n,39,48),1,if(lt(n,27),not(mod(n,3)),not(mod(n,2))))',fps=24"   # threes, then twos, ones in the smear
```

- `fps=12,fps=24` also gives twos but adds a frame; `fps=8,fps=24` keeps frames 1, 4, 7 (phase starts at 1).
  Use `select` when a given frame must survive.
- Anchor the phase: Kling put its own cuts inside a 3 s clip (clip 07 at frames 27, 39, 49). A twos pattern
  that straddles a cut holds the wrong frame, so set C per piece after trimming.
- When to hold (claimed): Richard Williams, "use twos for normal actions and ones for very fast actions";
  Disney shot pans on ones; TV anime sits on threes with bursts of twos; one AI-anime guide says 12 fps for
  fights and 8 fps for dialogue. https://animationobsessive.substack.com/p/a-subtle-art-with-visceral-power ,
  https://animetudes.com/2020/05/17/animation-and-subjectivity-towards-a-theory-of-framerate-modulation/ ,
  https://www.screenweaver.ai/blog/ai-anime-production-pipeline
- In editors (claimed): After Effects "Posterize Time" at 12 or 8; DaVinci and CapCut have no confirmed
  official equivalent found (Adobe help pages returned 403). Details: raw report section 2.1.

## 3. Holds

```
-vf "select='not(between(n,44,51))',fps=24"        # freezes frame 43 for 9 frames, clip length unchanged (hit-stop)
-vf "loop=loop=8:size=1:start=44"                  # holds frame 43 for 8 more frames, clip gets longer
-vf "tpad=stop_mode=clone:stop_duration=0.25"      # last frame +6
```

`loop` is off by one in this build: `start=43` held frame 42 (checked by frame hashes). Use F+1 and check,
or the `select` form.

## 4. Flash, shake, silhouette, accent, a whole heavy hit

```
# white flash, 2 frames, length unchanged
-vf "drawbox=x=0:y=0:w=iw:h=ih:color=white:t=fill:enable='between(n,44,45)'"

# 5-frame decaying shake from frame 43, about ±3% of width with a 6% punch-in (amplitude not judged in motion)
-filter_complex "[0:v]split[a][b];[b]crop=w=iw*0.94:h=ih*0.94:x='(iw-ow)/2*(1+sin(n*2.3)*max(0,1-(n-43)/5))':y='(ih-oh)/2*(1+cos(n*3.1)*max(0,1-(n-43)/5))',scale=464:832:flags=lanczos[s];[a][s]overlay=enable='between(n,43,47)'"

# stills from contact frame 43
-vf "select='eq(n,43)',format=gray,lutyuv=y='if(lt(val,90),255,0)'" -frames:v 1 -update 1 sil_white_on_black.png
-vf "select='eq(n,43)',format=gray,gblur=sigma=1.5,lutyuv=y='if(lt(val,80),255,0)'" -frames:v 1 -update 1 sil_smooth.png
-vf "select='eq(n,43)',format=gray,lutyuv=y='if(gt(val,200),val,0)',format=gbrp,colorchannelmixer=rr=1:gg=0.55:bb=0.1" -frames:v 1 -update 1 accent.png
```

- Threshold values are 255/0: 235/16 came out grey because `format=gray` is full range. Blur before the
  threshold, or painted Kling frames leave engraving speckle. A plain `negate` turns the warm palette cyan
  and reads as a filter; do not use it for the silhouette.
- Scale in the shake line must match the clip size.

One heavy hit, 27 frames, all from contact frame 43 of clip 07 (pre 4, shake 5, hold 7, white 2, silhouette
2, orange accent 2, result 5):

```
ffmpeg -i 07_break1_v1.mp4 -filter_complex "
[0:v]split=6[p0][c0][c1][c2][c3][r0];
[p0]trim=start_frame=39:end_frame=43,setpts=PTS-STARTPTS[pre];
[c0]trim=start_frame=43:end_frame=44,setpts=PTS-STARTPTS,loop=loop=4:size=1:start=0,crop=w=iw*0.94:h=ih*0.94:x='(iw-ow)/2*(1+sin(n*2.3)*(1-n/5))':y='(ih-oh)/2*(1+cos(n*3.1)*(1-n/5))',scale=464:832:flags=lanczos,setsar=1[shake];
[c1]trim=start_frame=43:end_frame=44,setpts=PTS-STARTPTS,loop=loop=6:size=1:start=0,setsar=1[hold];
color=white:s=464x832:r=24:d=1,trim=end_frame=2,format=yuv420p,setsar=1[white];
[c2]trim=start_frame=43:end_frame=44,setpts=PTS-STARTPTS,format=gray,lutyuv=y='if(lt(val,90),255,0)',loop=loop=1:size=1:start=0,format=yuv420p,setsar=1[sil];
[c3]trim=start_frame=43:end_frame=44,setpts=PTS-STARTPTS,format=gray,lutyuv=y='if(gt(val,200),val,0)',format=gbrp,colorchannelmixer=rr=1:gg=0.55:bb=0.1,loop=loop=1:size=1:start=0,format=yuv420p,setsar=1[acc];
[r0]trim=start_frame=44:end_frame=49,setpts=PTS-STARTPTS[res];
[pre][shake][hold][white][sil][acc][res]concat=n=7:v=1:a=0,fps=24" -an -c:v libx264 -crf 14 -pix_fmt yuv420p hit.mp4
```

So flash, silhouette and accent frames cost nothing: build them in ffmpeg (later: inside Aspan FX) first,
and pay for image-model stills only where the threshold look is too rough.

## 5. Impact stills from the image model (drafts, untested)

No published prompt exists for a silhouette or inverted impact still made from an input frame; the nearest
published lines are library entries 132, 133, 135. Known weak spots (claimed): Google says the model
"struggles with maintaining aspect ratios" (https://blog.google/products/gemini/image-generation-prompting-tips/);
"pure white" came out #F0EEF1–#FCFBFB until hex values were named
(https://omniakey.com/blog/nano-banana-product-photography). So: `nano_banana_3 --aspect_ratio 9:16`, the
contact frame as PNG input, hex colours named, a keep clause at the end, then the ffmpeg threshold on the
result, then check the pixel size.

A. Silhouette, white on black
```
Using the provided image, redraw it as a two-tone anime impact silhouette. Keep the exact same composition, pose, framing, scale and aspect ratio; every shape stays where it is. The warrior, his cloak, the sword and the breaking shield become flat solid pure white (#FFFFFF) shapes with sharp hand-inked edges. Everything else becomes flat solid pure black (#000000), edge to edge. Only two tones: no grey, no gradient, no texture, no shading, no outlines inside the shapes, no glow. No text, no letters, no speed lines, no new objects. Do not change the input aspect ratio.
```
B. Impact frame, inverted ink with one accent
```
Using the provided image, redraw the same moment as a hand-drawn anime impact frame. Keep the exact same composition, pose, framing and aspect ratio. Black background. The figures and the shield are drawn in rough white brush ink with heavy uneven strokes, as if the colours were inverted. Thick straight ink lines burst outward from the point where the blade meets the shield. One colour only besides black and white: the crack in the shield and the sparks at the contact point are flat hot orange (#FF7A00). No grey tones, no gradients, no soft glow, no 3D shading. No text, no letters, no sound-effect glyphs, no blood, no faces added. Do not change the input aspect ratio.
```
C. Black frame with a single glint
```
Using the provided image, keep only the edge of the sword blade and turn everything else into flat solid pure black (#000000), edge to edge. The blade edge stays exactly where it is, same angle, same length, drawn as one thin clean streak of flat hot orange (#FF7A00) with a small four-point glint at the contact point. Nothing else is visible: no figure, no shield, no ground, no sky, no sparks, no gradient, no glow haze, no text. Same framing and aspect ratio as the input. Do not change the input aspect ratio.
```

## 6. Higgsfield finishing models (read-only CLI, 2026-12-18)

- `video_deflicker`: no settings, a flat 2 credits (3 s, 10 s and a 45 s clip alike). What it does to line
  art is unknown; not run.
- `fps_boost`: 6.08–12.17 credits for a 3 s clip, refuses fps under 16, interpolation only. No use in this
  style. (`generate cost` for its topaz option returned HTTP 500.)

## 7. Decision table

| situation | do |
|---|---|
| Normal action shot | twos, phase anchored on the contact or cut frame |
| Fastest 4–10 frames (smear, whip, fast camera move) | keep ones inside that range |
| Calm shot | threes, or a held still with a slow push-in made in the edit |
| Heavy hit | contact held 12 (first 5 shaken), white 2, silhouette 2, accent 2, result nearly still 6 |
| Shimmer in still areas | `hqdn3d=0:0:6:6`, then `atadenoise` |
| Hatching that redraws | twos, a shorter cut, or regenerate from a keyframe with no hatching or screentone |
| Never | minterpolate, RIFE, `fps_boost`, Topaz interpolation; `tmix`, `tmedian`, strong `atadenoise`, `nlmeans`, ffmpeg `deflicker` |
| Order | denoise → retime and holds → inserts → upscale last |

## 8. Sheets (`round3-sheets/`)

`animelook__deflicker_mild_zoom_11nine.jpg`, `animelook__deflicker_motion_10swing.jpg`,
`animelook__deflicker_hatching_11nine.jpg`, `animelook__minterpolate_ghosts_07break.jpg`,
`animelook__ones_twos_threes_mixed_10swing.jpg`, `animelook__heavy_hit_built_in_ffmpeg_07break.jpg`,
`animelook__silhouette_negate_accent_stills_07break.jpg`, `animelook__contact_strip_07break_f26-49.jpg`.
Test outputs and the metric scripts are in the session scratchpad
(`/private/tmp/claude-501/s/111939899491/scratchpad/round3/animelook/`), which a reboot can clear.

## Lesson log (round 3 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 3, line boil. No filter removes it. `hqdn3d=0:0:6:6` cut still-area frame-to-frame
  change 24–29% (edges 4–8% softer); default `atadenoise` 15–21% (edges under 1.5%). Do: hqdn3d first,
  atadenoise if softening shows; redrawn hatching stays. Source: research/round3-anime-look.md section 1.1,
  round3-sheets/animelook__deflicker_mild_zoom_11nine.jpg. Status: verified.
- 2026-12-18, round 3, filters that hurt. ffmpeg `deflicker` raised still-area change 8–132%; `tmix`
  doubles moving shapes; `tmedian` breaks thin lines; strong `atadenoise` turns ink brown; `nlmeans` blurs
  edges 24–33%; `minterpolate` drew a dissolving arm and a see-through blade. Do: none of these on 2D
  action; never interpolate. Source: round3-sheets/animelook__deflicker_motion_10swing.jpg,
  animelook__minterpolate_ghosts_07break.jpg. Status: verified.
- 2026-12-18, round 3, twos and threes. `select='not(mod(n,2))',fps=24` holds every image 2 frames with the
  length unchanged; `not(mod(n-C,2))` anchors the phase on frame C; `not(mod(n,3))` gives threes;
  `between(n,a,b)+not(mod(n,2))` keeps ones in a range. Do: twos by default, phase anchored on the contact
  or cut frame, ones only for the 4–10 frames of a smear, threes for calm shots. Source:
  research/round3-anime-look.md section 2. Status: verified.
- 2026-12-18, round 3, holds. `select='not(between(n,44,51))',fps=24` froze frame 43 for 9 frames without
  changing the length; `loop=...:start=43` held frame 42 in ffmpeg 9.0.2 (off by one). Do: use the select
  form for hit-stop; with `loop` use F+1 and check. Source: same, section 2. Status: verified.
- 2026-12-18, round 3, a heavy hit from one frame. Pre 4, shake 5, hold 7, white 2, silhouette 2, orange
  accent 2, result 5 = 27 frames built in one ffmpeg command from the contact frame. Threshold 255/0 after
  `gblur=sigma=1.5`; plain `negate` turns the palette cyan. Do: build flash, silhouette and accent frames
  in ffmpeg first; pay for image-model stills only if the look is too rough. Source:
  round3-sheets/animelook__heavy_hit_built_in_ffmpeg_07break.jpg. Status: verified.
- 2026-12-18, round 3, Kling's own cuts. Clip 07 (3 s, one prompt) has cuts at frames 27, 39 and 49. Do:
  set the twos phase per piece after trimming. Source: round3-sheets/animelook__contact_strip_07break_f26-49.jpg.
  Status: verified.
- 2026-12-18, round 3, what the model animates. Sources name screentone, hatching, grain and fine repeating
  patterns as what boils; the user's 45 s Kling prompt asked for "screentone, speed lines". Do: flat cel
  fills, closed lines of one weight, plain grey for screentone, and one short negative ("flicker, warping,
  morphing, jitter"). Source: https://www.screenweaver.ai/blog/manga-to-anime-ai ,
  https://scriptlyai.app/blog/fix-flickering-in-ai-video . Status: claimed.
- 2026-12-18, round 3, finishing models. `video_deflicker` is a flat 2 credits with no settings (effect on
  line art unknown); `fps_boost` is 6–12 credits per 3 s, interpolation only. Do: skip fps_boost; test
  video_deflicker once before relying on it. Source: `higgsfield model get`, `generate cost`. Status: verified (cost).
- 2026-12-18, round 3, impact stills from the image model. No published prompt makes a silhouette or
  inverted impact still from an input frame; Google says the model "struggles with maintaining aspect
  ratios", and "pure white" came out off-white until hex values were named. Do: name #FFFFFF and #000000,
  end with a keep clause and "Do not change the input aspect ratio.", set `--aspect_ratio 9:16`, threshold
  the result in ffmpeg. Source: https://blog.google/products/gemini/image-generation-prompting-tips/ ,
  https://omniakey.com/blog/nano-banana-product-photography . Status: claimed.
