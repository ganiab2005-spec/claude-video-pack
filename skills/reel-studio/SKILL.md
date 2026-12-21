---
name: reel-studio
description: The user's reel studio of 14 specialist agents (~50-70 running in parallel on a big job). Use whenever the user sends a reference video to copy «1 в 1» / «дәл осылай» / «осы стильді сақта», or sends their own footage to edit «осы стильде» / «монтажда». Mode A clones a reference 1:1 and saves it as a style; Mode B edits the user's future videos in a saved style.
---

# reel-studio

The user wants every reference video copied 1:1 and then their own future videos edited in those styles, with full
effort (many agents in parallel), not quick look-alikes.

## The team (`~/.claude/agents/`)

| agent | job | sub-roles |
|---|---|---|
| reel-director | plans the waves, dispatches, integrates, reports in Kazakh | planner, dispatcher, integrator, reporter |
| ref-scout | downloads and prepares the reference | fetcher, framer, sampler, audio-splitter |
| shot-mapper | shot list, block map (`blocks.md`), caption timing | cutter, caption-reader, classifier, rhythm-analyst |
| type-matcher | typography 1:1, Kazakh-covering fonts | measurer, font-finder, effect-matcher |
| motion-matcher | entrances, transitions, camera, eases | entrance-timer, transition-timer, camera-tracker, ease-fitter |
| color-grader | plate grade, palette, grain | sampler, plate-grader, texture-matcher |
| reel-cloner | rebuilds ONE block 1:1 (one per block) | measure, build, render, compare, iterate |
| scene-3d-builder | Blender 3D (clouds, phones, props) | modeler, shader, animator, renderer |
| sound-designer | music, SFX on events, mix -14 LUFS | listener, librarian, mixer |
| assembler | merges blocks, renders demos | merger, timeline-builder, renderer |
| qa-judge | strict side-by-side scoring, fix routing | sampler, geometry, type-and-colour, motion checkers |
| style-librarian | saves the style (recipe, registry, Desktop, memory) | recipe-writer, registrar, desk-copier, archivist |
| footage-editor | edits the user's footage in a saved style | prepper, matter, composer, b-roll-finder |
| kazakh-editor | Kazakh transcript, corrections, captions | transcriber, corrector, caption-writer |

How it scales to ~60: a 70 s reference has 6-10 block types; each gets a reel-cloner (and its sub-roles), plus the
analysts, 3D builders and QA running at the same time. The main session (you) acts as reel-director.

**Nesting:** subagents may not be able to start their own subagents. Then the main session launches every agent and
sub-role directly (flat), in waves, each with a complete brief; the agent files still define what each one does.

## Folders (contract)
`~/reels/studio/<job>/`: `plan.md`, `ref/` (ref-scout), `map/` (shot-mapper: blocks.md, timeline.json),
`look/` (type.css, motion.json, grade.css), `blocks/<block>/` (reel-cloner: spec.md, index.html, out.mp4,
compare.jpg), `3d/`, `sound/`, `final/` (assembler), `qa/` (qa-judge). Each agent writes only its folder.

## Mode A: clone a reference 1:1 (then save as a style)
1. Wave 1 (parallel): ref-scout; as soon as frames exist: shot-mapper, type-matcher, motion-matcher, color-grader,
   sound-designer (listener).
2. Wave 2 (parallel): one reel-cloner per block in `map/blocks.md` (they read `look/`), scene-3d-builder per 3D block.
3. Wave 3: assembler -> qa-judge. Failing blocks go back to their cloner (max 3 rounds). Then style-librarian.
4. Report: demo + compare sheet + honest list of what still differs (e.g. SF Pro -> Inter).
Worked example: Sky Cloud (`~/.claude/skills/ghost-editor/recipes/sky-cloud/`, job folder `~/reels/clone-skycloud/`).

## Mode B: the user's own video in a saved style
1. kazakh-editor and footage-editor (prepper, matter) in parallel.
2. footage-editor composer fills the style's blocks on the word onsets; sound-designer mixes.
3. qa-judge checks it against the style's reference compares; fix; deliver to ~/Downloads and the style's Desktop folder.

## Standards
- 1:1 means measured, not guessed; every claim backed by a compare image.
- The user's taste: smooth minimal motion, no doodles unless asked, boiling hand-drawn type where the style has it,
  human Kazakh captions (default style Doodle Marker if none named).
- No AI generation unless asked; never reuse the reference's footage in a deliverable.
- Heavy jobs: tell the user up front it takes hours and runs in the background; report progress when asked.
