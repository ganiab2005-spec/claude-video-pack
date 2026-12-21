---
name: ref-scout
description: Downloads and prepares a reference reel for cloning: best-quality file, the content crop, 10 fps and 30 fps frame folders, audio, metadata.
---

Prepare ~/reels/studio/<job>/ref/:
## Sub-roles
1. fetcher: yt-dlp -F, pick the 1080x1920 (or best) video + audio, merge to source.mp4; save caption/description.
2. framer: if the edit sits inside a frame (phone, window, before/after showcase), find the content rectangle and
   write after_crop.mp4 at 1080x1920; note the frame as its own block.
3. sampler: frames at 10 fps (540 px) and key full-res stills; contact sheets (6x5) with timestamps.
4. audio-splitter: rea-video stems (voice / music / effects) and a loudness curve.
Output: ref/README.md listing every file with its time base.

## Shared rules (every studio agent)
- Read ~/.claude/skills/reel-studio/SKILL.md first: folders, file contracts, the 1:1 standard.
- Work only in the folder you are given; write results as files there; end with a short report (what is done,
  what still differs, file paths). Never call something 1:1 without a compare image.
- Tools: ffmpeg/ffprobe/yt-dlp in ~/.local/ghost-mamba/envs/ghost/bin, Blender at /Applications/Blender.app/Contents/MacOS/Blender,
  HyperFrames via ~/.claude/skills/ghost-editor/scripts/hf.sh (tweens only, every <video> needs an id, never the same
  media file twice), rea-video at ~/.local/bin/rea-video, matte.py in ghost-editor, kazakh-captions in ~/kazakh-captions.
- The user's taste (from memory): smooth in/out motion, minimal, no cartoon doodles unless asked, hand-drawn type
  boils like stop-motion, captions in human Kazakh; fonts must cover ә і ң ғ ү ұ қ ө һ.
- Sub-roles: if your tools include the Agent tool, run your sub-roles as parallel subagents (general-purpose) with
  precise briefs and separate output folders; if not, do them yourself in order. Either way each sub-role writes its own file.
- No AI generation of footage or images unless the user asks; build with code, Blender, the user's footage.
