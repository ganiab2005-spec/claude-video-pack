# Sky Cloud: a talking head cut with soft blue sky pages, floating glass cards and designer UI

Call it with: **"Sky Cloud"**, **"Alex Tsoi style"**, **«аспан-бұлт стилі»**, **«Alex Tsoi сияқты монтажда»**.

From Alex Tsoi (video editor / motion designer for talking-head and SaaS explainers), reel `Df6dUECoUxY` (Nov 2026,
74 s, Russian). The reel itself is a Before/After showcase: the raw clip in a small window behind, the edit in a macOS
window in front ("Your best video ever.mp4"), glossy "Before"/"After" labels and a dock of Ae / Pr / IG / YT / TikTok
icons on a blurred night-blue background. This recipe is the EDIT inside the After window (and the showcase frame as an
optional wrapper). Measured on a 30-frame sheet and 12 crops of the After window (`reference/`); sizes scaled to
1080x1920, +-10 %. **Status (Nov 2026):** studied; `blocks.html` mocks every block and renders with HyperFrames.

**When to use:** an expert / creator talking head about music, content, marketing or a product; works for Kazakh and
Russian. Premium, airy, "Apple-blue" feel. 20-90 s.

## Anatomy (1080x1920)

| block | look | when |
|---|---|---|
| `hook` | speaker on a dark plate; 3-4 stacked words of DIFFERENT sizes and weights, centred over the chest: white Inter ExtraBold (~110 px) + small white (~60 px) + ONE word in electric blue #3D7BFF with a blue glow; words build in one by one | first 1-3 s |
| `sky page` (signature) | full-screen designed page: blue sky gradient (#3B66D6 top -> #9DB8F0 bottom) with soft white clouds rolling along the bottom third, slow parallax; a small white lead line at the top (~44 px, «ещё больше») and sometimes a bold second tier (~70 px) | every abstract line |
| `glass card` | a photo card with a thick white border (radius 26, slight tilt, drop shadow) floating over the clouds; a white glass pill on it with an icon + label (♫ «madk1d · трек»); a 3D white music note or app icon beside it | on a name / a work |
| `phone` | a 3D phone mockup (dark frame, rounded 60) tilted 15-35 deg on Y, floating over the clouds, screen = a real app UI / post; it turns slowly | on a platform / an app |
| `designer page` | light page (#EEF1F6) with a faint pixel-dot pattern; a photo inside a Figma-like selection box (thin orange outline + 4 square handles); or a typography spec card where a title types in with a blue caret («Главная причина|») | on "design / reason / how" lines |
| `b-roll full` | real footage full screen, ONE small white word centred (~44 px, «концерте»); sometimes a huge bold word (~150 px) set over the subject («первый взгляд») | on concrete lines |
| `split` | speaker on the top half, B-roll on the bottom half, the spoken word in white bold (~64 px) sitting on the seam | on a list of examples |
| `handle pill` | a glass pill «⌾ @handle» (Inter SemiBold ~34 px, white on rgba white .18, blur) fixed at y ~1700 on every page | the whole reel |
| captions | outside the hook: one or two words at a time, small white Inter SemiBold (~44 px), centred; on sky pages the caption IS the page's lead line | every phrase |
| motion | cards and phones float in from below with a soft overshoot (0.5 s, back.out(1.2)), clouds drift, pages change with a quick zoom-blur (0.25 s); everything smooth, nothing pops | |
| sound | soft whooshes on page changes, UI clicks on typing / selection handles, a light airy music bed | |

**Optional wrapper (the showcase):** to present a finished reel the way the reference does, put the raw clip in a
small window behind on the left and the edit in a macOS window (traffic lights + title "<name>.mp4") in front, glossy
"Before" / "After" labels and a dock of tool icons at the bottom, on a blurred dark-blue backdrop.

## 1:1 blocks (measured, Nov 2026) — USE THESE, not the old mock

The user rejected the first mock as "cheap" and asked for 1:1. Each block below was rebuilt by a reel-cloner
subagent from frame-by-frame measurements of the reference (px, colours, type, timing at 10/30 fps), rendered and
compared side by side (`blocks/<X>/compare.jpg`, overview `reference/compare_1to1_all_blocks.jpg`). Each folder has
`spec.md` (every number), `index.html` (a standalone HyperFrames composition; words/assets as constants at the top)
and its assets. To make a reel: re-word each block, render the blocks you need, concatenate them on the word onsets,
and (optionally) wrap the result in `blocks/F-showcase` (the Before/After macOS frame).

| block | what | key measured facts |
|---|---|---|
| A-speaker-text | hook on the speaker | speaker cut out (matte.py) onto a near-black warm plate, punched in 1.8x; word 1 Inter 700 cap height 111 px; words 2-4 Inter 700 88 px stacked with overlap, zig-zag centres; ONE word #76A8F1 with a ~50 px glow; group scales 1.205 -> 1.0; last word types letter by letter (0.069 s); a white light streak under it; opening blur 22 px -> 0 in 0.32 s |
| B-designer | designer pages | selection box 863x523, four 25 px #EE6A0E corner squares (no outline); photo grows in 5 hard-cut steps; 4-frame glitch; name label + hand-drawn arrow + crown + star stickers; spec card 511x489 r16 with title Inter 500 116.5 px and a solid #5485EE caret 7x98 (no typing, no blink); 12 px dot grid in blobs |
| C-sky | sky pages | sky gradient sampled; clouds rendered in Blender Cycles (blocks/C-sky/blender/clouds.py) in two drifting layers; card 22 px white border, r~30, tilt 2.5 deg, glass track pill, spinning white note; 7-tile cluster; 3D post card (-20 -> -27 deg) with «47 күн» badge and a follow button that flips; white flash between pages |
| D-footage | footage treatments | split seam at y 715 (37.2 %), hard edge; seam word Inter 700 91 px; small word Inter 400 56 px baseline 951; huge word Inter 700 202 px, line-height 0.72, -0.03 em, BEHIND the subject (cut-out), enters 0.27 s after the cut (opacity 0.30 s, blur 24 -> 0 in 0.45 s, rises 36 px) |
| E-phone | 3D phone | a real Blender phone (blocks/E-phone/blender/phone.py), white-titanium rim, rendered with alpha; screens baked from HTML (Telegram-style post, Instagram-style profile); entrance out of a white flash, flip with motion blur; glass reaction pills |
| F-showcase | Before/After frame | After window x 371-1025 y 194-1358 r78, 45 px title bar, traffic lights 23 px; Before window x 62-520 y 676-1491 r55; copper-gradient «Before»/«After» labels; dock pill x 221-857 with 85 px icons; QuickTime controls fade out 0.6-0.73 s; painted night street background |

Known differences (all blocks): the original typeface is SF Pro (not licensable here) -> Inter / Inter Tight; content
(photos, footage, words) is the user's, so lengths and colours of the content differ.
Demo: `~/reels/clone-skycloud/final/SkyCloud_1to1_demo.mp4` (29.6 s, the five content blocks inside the F frame).

## Rules

- Palette: sky blues, white, one electric blue (#3D7BFF) for the one emphasized word; dark plate only for the speaker.
- Clouds and glass are the house; real photos / UI / footage are the content on them (never stock clouds over faces).
- One idea per page; a page lasts 1.5-3 s.
- Smooth motion only (the user's rule): fades, floats, zoom-blurs; no hard pops.
- Kazakh / Russian: Inter covers Cyrillic and Kazakh letters.

## Pipeline

```bash
S=~/.claude/skills/ghost-editor; P=~/reels/<name>; HF="$S/scripts/hf.sh"
bash $S/scripts/prep.sh <clip.MOV> $P
python3 $S/scripts/transcribe.py $P/assets/talk.mp4 --out $P/build/words.whisper.json --lang kk
python3 $S/scripts/face_track.py $P/assets/talk.mp4 --out $P/build/face.json
node $S/scripts/build.mjs $P          # takes only, "captions": {"style": "none"}
# compose with recipes/sky-cloud/blocks.html: HOOK words, PAGES (sky / designer / b-roll / split) on the word onsets,
# real photos and app screenshots from the user (or the B-roll library); the handle pill with the user's @name
python3 $S/scripts/approval_sheet.py $P --open      # WAIT for the user's yes
$HF render -o build/reel.mp4 --quiet
```
HyperFrames notes: every `<video>` needs an `id`; the same file may not be used twice (make a second copy).

## Files
- `blocks.html`: a 13 s mock of every block (HyperFrames-ready: render it straight from a project folder).
- `reference/`: the showcase sheet, 12 crops of the After window, one full showcase frame.
