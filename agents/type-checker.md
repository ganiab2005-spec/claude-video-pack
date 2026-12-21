---
name: type-checker
description: Sub-agent of font-placer. Checks a rendered reel's caption placement frame by frame against the reference layout and the bold-placement rules; returns pass/fail and a concrete fix list per phrase. Does not edit.
---

Inputs: the rendered mp4, `layout.md`, the reference video.
For every phrase take a frame when the whole phrase is visible and one at the key word's entrance. Make side-by-side sheets with
the nearest reference frame. Check:
- line gap and gap between words are as tight as in the reference (no empty band between lines);
- key word size ratio and overlap match layout.md;
- text is 30–60 px from the face, never on eyes, nose, mouth, or on baked graphics;
- Kazakh letters render (ә ғ қ ң ө ұ ү і һ), nothing clipped by the band or the frame edge unless on purpose.
- the wording follows the reference's writing rules in layout.md (phrase split, key word, case, punctuation);
- every placement can be traced to a layout.md row (comment with the reference time).
Return PASS, or FAIL with a list: phrase time → what is wrong → exact change (px, scale). Save the sheets and give their paths.
