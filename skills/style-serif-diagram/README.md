# serif-diagram: measured anatomy, content.json, render

Reference: Instagram @eigenquest `Dfnr84ERjTo` ("stir your coffee", 50 s, 60 fps). Clone segment measured: 7.2-17.2 s
(the "1D: a string on a ruler" scene). Work folder: `~/reels/studio/style-serif-diagram/`
(`ref/` stills and strips, `clone/` 1:1 rebuild + `clone/compare.jpg`, `template/`, `demo/`).
Compare sheet (ref left, ours right, same times): `reference/compare.jpg`
(= `~/reels/studio/style-serif-diagram/clone/compare.jpg`). Every measured number: `reference/spec.md`.

## Anatomy (1080x1920, all centred on x 540)
| part | measured |
|---|---|
| background | #000000, static, no grain/vignette |
| title, 1-line | yellow tag (#efdeaf, upright 57 px) + 46 px gap + white italic phrase 57 px; baseline y 229 |
| title, 2-line opener | white upright 68 px (baseline ~204) + yellow italic 52 px (baseline ~289) |
| title motion | Manim "Write": glyph outline (1.6 px) 0.05 s, fill 0.12 s, ~32 glyphs/s (tag 15/s); old title fades 0.2 s |
| diagram box | y 470-1275; line white #f0f0f0 8 px round caps; end dots r 10; labels italic 36-41 px |
| caption | Source Serif 4 50 px (opsz 24), line pitch 66, max width 896, balanced; 1 line baseline 1399, 2 lines 1369/1435 |
| caption karaoke | whole sentence appears grey #6d6d6d (fade 0.10 s + 13 px rise 0.20 s power2.out); each word -> #fdfdfd (or accent) in 0.12 s sine.inOut on its onset; out 0.07 s; ~0.1 s black gap between sentences |
| citation | italic 26 px #8a8a8a, baseline 1529; swaps: out 0.14 s, in 0.13 s |
| accents | yellow #efdeaf (text) / #f4d668 (dot); teal #90c1c5 text, #6cbbc2 lines, #5bbcce dot; red #ec6460 / lines #d8625f / dot #f65a53 |
| ruler (axis) | 831x57 at x 124-955, y 1008-1065, border 3 px #bababa drawn clockwise in 1.4 s power3.inOut, fill #131618, ticks #b5b5b5 fade in behind |
| hatch wall | 45 deg lines #3e2d2f every 22 px on #040000 |
| halo | yellow ring glow, 0.2 s expand + fade |
| end card | content fades 0.3 s with 7 px rise; gold #e2d381 wordmark 88 px writes; 4 px gold box draws 0.3 s; lines write at 38 chars/s |

Motion vocabulary only: stroke draw-on, fade, slide (power2.inOut), path morph, colour tint. Nothing bounces.

## content.json
```jsonc
{
  "duration": 20,                      // seconds (render.sh copies it into index.html)
  "colors": { "y": "#efdeaf" },        // optional overrides: white line unlit y yd t td r rd tl rl cite gold grey shade
  "titles": [                          // each writes on at t, fades at out
    { "t": 0.1, "line1": "одно слово", "line2": "три усиления", "out": 5.85 },   // 2-line opener
    { "t": 6.0, "tag": "14:7", "phrase": "четыре части одного слова" }            // 1-line tag + italic phrase
  ],
  "captions": [                        // karaoke; next caption's t ends this one (or "out")
    { "t": 0.3, "end": 2.0, "text": "В одном слове — «воистину»{y}, *непременно*{t}." }
    // *word* = italic, word{y|t|r} = accent; Arabic tokens switch to Amiri Quran by themselves
    // onsets: "on": [0.3, 0.6, ...] per word, or spread from t to "end" by word length
  ],
  "cites": [ { "t": 0.3, "text": "Сура Ибрахим, 14:7 · пер. смыслов: Э. Кулиев" } ],
  "items": [ /* diagram primitives, drawn in this order */ ],
  "endcard": { "t": 18, "word": "@your_quran_account", "lines": ["слова и смыслы", "Корана"], "small": "источники в подписи" },  // optional
  "audio": [ { "src": "assets/air.wav", "t": 0, "dur": 20, "vol": 0.55 } ]   // each file only once
}
```
Common item fields: `show: {t, dur, how: "fade"|"draw"|"rise"|"write"|"none", ease}`, `hide: {t, dur}`,
`moves: [{t, dur, x, y, scale, opacity, rotation, ease}]` (relative px), `tints: [{t, dur, color}]`,
`morphs: [{t, dur, d}]` (path only; same number/order of commands in both paths).

| type | fields |
|---|---|
| `path` | `d`, `stroke`, `width` (8), `dash`, `fill`; `how: "draw"` strokes it on |
| `line` / `arrow` | `x1 y1 x2 y2`, `stroke`, `width` (5), arrow `head` (16) |
| `dot` / `ring` | `x y r color`; ring is dashed (`dash` "7 5") |
| `rect` / `hatch` | `x y w h`, rect `stroke fill rx dash` |
| `ruler` | `x0 x1 y h units a b labels labelText`; draws itself from `show.t` |
| `halo` | `x y r`, `show.t`, `keep` |
| `text` | `x y` (centre), `text`, `size`, `italic`, `color`; `how: "write"` for Latin/Cyrillic |
| `row` | a phrase word by word (Arabic laid out RTL): `y size words:[{text,color,label}] wordTints:[{i,t,color}] underlines:[{i,t,color,halo,keep}]` |
| `split` | word anatomy: `full x y size color show split splitDur gap slot labelStep labelSize bracketDy join hide fullMoves parts:[{text, display, color, label, label2}]` |

`split` notes: parts must join to `full` exactly (for Arabic, slice the Tanzil string; harakat belong to the letter
before them). `display` is what is drawn for a part: add a tatweel (U+0640) on the joining side (`لَـ`, `نَّـ`, `ـكُمْ`)
so cut letters keep their joined shapes. Without `display`, Arabic parts get a ZWJ automatically.

## Render
`bash render.sh` in the job folder (HyperFrames via `~/.claude/skills/ghost-editor/scripts/hf.sh`, then alimiter +
two-pass loudnorm to -14 LUFS / -1.5 dBTP, then `sheet.jpg`). `render.sh draft` for fast checks.
Quick stills: `PATH=~/.local/ghost-mamba/envs/ghost/bin:$PATH bash ~/.claude/skills/ghost-editor/scripts/hf.sh snapshot --at 1,5,9 --no-end -o snap .`

## Fonts (Kazakh / Russian / Arabic)
- Reference typeface: a transitional text serif. Clone uses **Source Serif 4** (Google, `opsz` axis pinned to 24: at the
  automatic display size it was 7 % too narrow and too thin vs the ref; at 24 the ref's "The right" width is 201 vs 204 px).
  Chosen from 20 serif candidates by width/cap ratio (ref 15.8, Source Serif 4 at opsz 24 ~15.7).
  Covers Kazakh (cyrillic-ext: ә ғ қ ң ө ұ ү һ і, render-checked in template/sheet.jpg) and Russian.
- Arabic / Quran: **Amiri Quran** (fallback Amiri). Arabic in mixed lines is wrapped in isolated RTL spans automatically.

## Which account
- @your_quran_account (Russian): Quran word grammar and meaning diagrams. Demo: Д5·R1 «Одно слово — три усиления» (14:7),
  `~/reels/studio/style-serif-diagram/demo/final.mp4`. No music, no sounds under recitation.
- @your_vocab_account (Kazakh): English word anatomy / etymology timelines (template example: breakfast = break + fast).

## What is not in the template
The clone's string physics (travelling wave, scrunch/tangle, S) is hand-written in `clone/index.html`
(`stringAt(T)` keyframes at 30 fps). The template has `path` + `morphs` for simpler morphs; copy `stringAt`
from the clone if a reel needs a free-form string again.
