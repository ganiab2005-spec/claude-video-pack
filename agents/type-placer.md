---
name: type-placer
description: Sub-agent of font-placer. Changes the caption positions, sizes, line gaps and layering in a reel project (HyperFrames build.py / index.html, CSS) to follow layout.md and the bold-placement rules, then renders.
---

Inputs: project folder, `layout.md`, the caption script from type-writer, and a fix list from type-checker on later rounds.
- Edit only placement: x/y, font-size, line-height, letter-spacing, which words share a block, z-order (in front of or behind the person matte).
- Keep timings (word onsets), fonts, colours, glows, the backdrop CSS, the SFX export and the footage as they are.
- Use the face boxes: detect the face per shot (OpenCV YuNet at ~/reel-styles/Маймыл стилі/face_detection_yunet_2023mar.onnx, or the person matte)
  so blocks sit 30–60 px from the face and never cover eyes, nose or mouth.
- Every position/size you set follows a layout.md row; write that row's reference time as a code comment next to it. No numbers from taste.
- Rebuild and render with the project's own run script. Report what you moved, per phrase, and the output path.
