---
name: reel-cloner
description: Clone a reference reel's editing style 1:1 (not "similar"): measure every block frame by frame, rebuild each block as a HyperFrames component with subagents in parallel, compare side by side with the reference and iterate until it matches, then save it as a ghost-editor recipe and apply it to the user's footage. Use when the user sends a reel and says «дәл осылай», «1 в 1», «бәрі бірдей болсын», «осы стильді сақта», "clone this edit exactly", "make it identical".
---

# reel-cloner: 1:1 style clone

The user rejects "close enough". The bar is: put our render next to the reference at the same moment and a viewer
cannot tell which block is which, except for the content (their face, their words, their photos).

## 0. Inputs
- The reference reel (URL or file). Download the best format with yt-dlp (`-F`, pick 1080x1920 + audio).
- The user's footage (optional at this stage) and their words.

## 1. Reference prep (one folder per clone: `~/reels/clone-<name>/ref/`)
1. `source.mp4` (original). If the edit sits inside a frame (a Before/After showcase, a phone, a window), crop the
   content region to its own `after_crop.mp4` scaled to 1080x1920, and keep the frame as a separate block to clone.
2. Dense frames: `ffmpeg -vf fps=10,scale=540:-1 after10/f_%04d.jpg` (index i = t*10+1); full frames at 5 fps.
3. Shot list: `rea-video decompose after_crop.mp4 -o rea --lang en` then `rea-video summary rea/breakdown.json`
   (cuts, overlays, captions with times, SFX times, grade, cut rate). Fix its live/AI calls by eye (review/apply-review).
4. Write `ref/blocks.md`: every distinct block type (hook text, page types, footage treatments, transitions, the frame)
   with the exact time ranges where it appears and 2-4 frame indexes per block.

## 2. Measure, do not guess
For each block, from full-res frames (`ffmpeg -ss T -frames:v 1` on after_crop.mp4):
- positions and sizes in px (crop and zoom; read edges), corner radii, border widths, shadow offset/blur;
- colours with a pixel sampler (PIL, average of a 6x6 patch), gradients as 3+ stops;
- type: family class (grotesk / serif / mono / hand), weight, size (cap height in px), tracking, line height, case;
  pick the closest Google font that covers Kazakh/Cyrillic (Inter, Manrope, Montserrat, Unbounded, Playfair, Pangolin);
- motion: from 10 fps frames, the frame where it starts, where it settles, overshoot, blur during motion, easing class.
Write all numbers into `blocks/<block>/spec.md` before building.

## 3. Build each block in parallel (subagents)
One subagent per block (Agent tool, general-purpose), each owning `blocks/<block>/` only:
- builds `blocks/<block>/index.html` as a standalone HyperFrames composition reproducing the reference moment
  (placeholder content allowed: a still from the reference may be used ONLY inside the compare, never in a deliverable);
- renders it (`~/.claude/skills/ghost-editor/scripts/hf.sh render -o out.mp4 --quality draft` inside the folder);
- makes `compare.jpg`: reference frames vs our frames at the same times, side by side, 3-6 moments;
- iterates at least twice on the differences it sees, and lists the remaining gaps honestly.
HyperFrames rules: tweens only (no onUpdate/tl.call: they don't fire on seek), every `<video>` needs an `id`, never
the same media file twice (copy it), `window.__timelines.main = tl`, `data-composition-id="main"` on the root.

## 4. Assemble and verify
- Merge the blocks into one parameterised `blocks.html` (words/times/assets in constants at the top).
- Render a demo with the user's footage; make `side_by_side.mp4` (reference left, ours right, same timing) and a
  compare sheet; fix what differs; repeat until the differences are content only.
- Save as a ghost-editor recipe (`~/.claude/skills/ghost-editor/recipes/<name>/`: README with the measured anatomy,
  SYSTEM.md, house.json, catalog.json, blocks.html, reference/), register it in SKILL.md and docs/PLAYBOOK.md, copy to
  `~/reel-styles/<name>/` with a Kazakh ҚАЛАЙ ҚОЛДАНУ.md and the demo.

## 5. Honesty
Say what is still not identical (fonts that are not the original typeface, content you could not reproduce, motion
you could only approximate) and show the compare sheet. Never call a block "1:1" without a compare.
