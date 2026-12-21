# Vertical 9:16 framing for anime action (round 3, 2026-12-18)

Contents: 1 limits · 2 canvas · 3 safe box · 4 placement · 5 motion · 6 two fighters · 7 the faceless hero ·
8 the blade break · 9 when to leave 9:16 · 10 rhythm, measured · 11 prompt lines · 12 open tests · Lesson log

Read this before writing any keyframe or shot for a vertical reel. Digest of `research/round3-vertical.md`
(15 vertical or square pieces measured, 36 Reddit posts, 8 transcripts). Contact sheets: `round3-sheets/`.

## 1. Limits

No fast-cut vertical AI sword-fight edit was found. The vertical evidence comes from slower pieces: a
Kling 4.0 fan film, 10 s Kling 4.5 action tests, popular square or letterboxed fight edits on Shorts.
TikTok and Instagram were not searched (login). Safe-zone numbers are ad specs or vendor figures; no
platform publishes an organic one. Nothing here was tested on the user's phone.

## 2. Canvas

True 9:16 keyframes come only from `nano_banana_3 --aspect_ratio 9:16` (round 2). Check pixel size before
video. The user's 47 existing drafts are 464x832 (24:43); cropping 4 px top and bottom gives 464x824, 9:16
to within a pixel, good enough for a draft cut (ffprobe, verified).
Setting 9:16 changes the canvas, not how the model composes: each prompt has to say where the subject sits
and what fills the top and bottom (https://llamagen.ai/comic-to-video/vertical-video, claimed).

## 3. Safe box on 1080x1920

| source | applies to | top | bottom | left | right | status |
|---|---|---|---|---|---|---|
| https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf | YouTube vertical ads | 288 | 672 | 48 | 192 | verified (read on the diagram) |
| Meta Reels ads, quoted by https://www.inro.social/tools/instagram-reels-safe-zone-checker | Reels ads | 269 (14%) | 672 (35%) | 65 | 65 | claimed |
| https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide | TikTok organic | 108 | 320 | 60 | 120 | claimed, vendor |
| same | Reels organic | 210 | 310 | 0 | 84 | claimed, vendor |
| same | Shorts organic | 120 | 300 | 0 | 96 | claimed, vendor |

Working rule (derived, UNVERIFIED on a phone): the blade, the break point, hands and any text stay inside
**x 60–960, y 290–1250**. Floor, dust, sky and cloak may fill everything outside it. Captions sit at
y 1200–1250 (a vertical fan film burns 1–3 word captions at 63–65% of the height, measured on 59 frames:
https://www.youtube.com/shorts/MxK0G_XTNj8). The nine-swords plan uses a simpler hard rule, bottom 20%
clear; the box above is stricter and wins when a caption is planned.

## 4. Subject placement and shot size

- One subject per shot. In the vertical fan film about 80% of shots hold a single subject, close-up or
  waist-up, with the eye or shoulder line at 25–40% of the height (verified on the sheets).
- Wides are for place only: a small figure on the centre line, the floor as a vertical leading line.
- Close and medium are the default sizes. Top-down and low-angle inserts give variety a vertical frame
  cannot get from width.

## 5. Motion that reads

In the vertical AI anime clips every big move goes up, down, on a diagonal or toward the lens: a jump into
the top third, a strike from top-left to bottom-right, a body launched upward, a vertical splash. Nothing
travels edge to edge sideways (https://www.youtube.com/shorts/gLJgqc1dcSA and
`round3-sheets/tensecdoodle_and_kling_test__time_strips_safezone.jpg`, verified). Write the swing as an
overhead or diagonal cut; fragments fly up and toward the lens.

## 6. Two fighters

Kling 4.5 vertical tests stack the pair top and bottom (one leaps, one stays low) or near and far in depth,
joined by a diagonal prop. Side-by-side pairs do not appear (https://www.youtube.com/shorts/KhWC3pPfsOU,
https://www.youtube.com/shorts/Ns7BvJdXpo4; framing verified, the maker's note that the start drawing held
both characters, the room and the prop is claimed). For a clash keyframe: Khalid low in the foreground from
behind, the opponent higher and deeper, blades crossing on the diagonal.

## 7. The faceless hero

A Kling 4.5 vertical text-to-video clip shows its hero from behind in 5 of 10 detected pieces: waist-up,
centred, the threat rising in front of her to the top edge, plus an eye and a hand close-up
(https://www.youtube.com/shorts/qUgTOZX3PEs, verified). Base Khalid shot: back view waist-up, the enemy
line or the blade above his shoulders. Inserts: hand on the hilt, the blade, feet, his shadow on the ground.
"You have to be visible in the first frame or the model has nothing to hold on to"
(https://www.youtube.com/watch?v=NgpMpVG6Jms 6:53, claimed): the sword and his back must be clear in the
start frame.

## 8. The blade break in vertical

Wind-up, cut, result. A published six-shot duel prompt forbids the exchange on screen: hard cut at the
instant they meet, the clash sound "at exactly 5.8s, on the cut", then a result shot with the broken blade
on the ground (library entry 130, claimed, 21:9). It skips the contact frame the model deforms. Start
frame only for break shots: removing the last frame gave better shots than first plus last
(https://www.youtube.com/watch?v=ED74P6mlM6A 13:08, claimed; agrees with round 2).

## 9. When to leave 9:16

- Popular fight edits on Shorts are 1:1 (4.78 M and 1.24 M views), 4:5 inside a 9:16 canvas (5.58 M) and
  16:9 letterboxed (2.50 M) (sizes and views verified: https://www.youtube.com/shorts/LOumt-VIq7A,
  https://www.youtube.com/shorts/jPcbvUBpfYc). The maker of 14 vertical Kling parts opened his long fight
  to 16:9 (https://www.reddit.com/r/HiggsfieldAI/comments/1yk1zx7/, claimed). A 4:5 or 1:1 picture on a
  black 9:16 canvas is an accepted form for a shot that needs width. Decide per shot.
- Never centre-crop a 16:9 two-fighter clip: the same edit as 1:1 and cropped to 9:16 turns mediums into
  close-ups and loses the second person (https://www.youtube.com/shorts/Tn8tLTqbY9Y against /LOumt-VIq7A,
  verified).
- Never put a 16:9 clip inside a 9:16 text card (https://www.youtube.com/shorts/1ifSzTYgISo).

## 10. Rhythm in vertical, measured

Threshold 0.3 on 720p copies; one-prompt clips with whip moves are under-counted.

| piece | picture | shots / length | median shot | under 1 s | cuts/s average → near clash |
|---|---|---|---|---|---|
| Zaraki pt 13, Kling 4.0, shorts/MxK0G_XTNj8 | 9:16 | 63 / 178.5 s | 2.60 s | 6% | 0.35 → 0.62 |
| Zaraki pt 14, shorts/AH8VaQGbhL4 | 9:16 | 38 / 179.6 s | 3.28 s | 0% | 0.21 → 0.50 |
| SYS:ONE gyoza, Kling 4.5, shorts/KhWC3pPfsOU | 9:16 | 5 / 10.5 s | 1.75 s | 40% | 0.38 |
| IA-go whale, Kling 4.5 t2v, shorts/qUgTOZX3PEs | 9:16 | 6 / 10 s | 1.60 s | 33% | 0.50 |
| TenSecDoodle bank, shorts/lcz8_OkXTBM | 9:16 | 4 / 10 s | 2.27 s | 25% | 0.30 |
| Slap fight (5.58 M), shorts/jPcbvUBpfYc | 4:5 in 9:16 | 4 / 21.5 s | 3.88 s | 0% | 0.14 |
| Baki (4.78 M), shorts/LOumt-VIq7A | 1:1 | 12 / 23.2 s | 1.79 s | 17% | 0.47 → 0.62 |
| Baki cropped, shorts/Tn8tLTqbY9Y | 9:16 crop | 14 / 23 s | 1.49 s | 28% | 0.57 → 0.62 |
| Sukuna & Mahito (1.24 M), shorts/3fGJ-ZcZ1Fs | 1:1 | 5 / 26.3 s | 2.42 s | 20% | 0.15 → 0.50 |
| 16:9 reference (round 2) | 16:9 | 36 / 34.3 s | 0.60 s | 69% | 1.02 → 1.38 |

None of the vertical pieces cuts like the reference. So "30–36 shots for 34 s" is a 16:9 number with no
vertical proof. It stays the plan for this reel because it is the user's chosen style, on one condition:
each shot is one subject and one move, readable in half a second. If the first vertical cut reads as noise
on a phone, the fallback is the 1.5–1.8 s median of the fastest vertical pieces (about 20 shots in 34 s).

## 11. Prompt lines for 9:16 (drafts, untested)

- Keyframe: "Vertical 9:16 frame. The warrior stands in the lower half, seen from behind, waist-up, centred.
  The raised blade crosses the upper third on a diagonal from top-left. Dust and sky fill the top; bare
  earth fills the bottom fifth with nothing important in it."
- Video: "The blade comes down on a steep diagonal from the top-left to the centre. Fragments fly upward
  and toward the camera. Nothing important leaves the central area of the frame."
- Multi-shot: name the hero in every shot block; write limits as positives ("the warrior is the only
  figure in the foreground") (library entry 129).

## 12. Open tests

1. One clash shot as stacked depth composition against a side-on composition, 480p draft, on a phone.
2. The safe box with the real Reels and TikTok UI over a draft cut.
3. Does 0.6 s median read in 9:16? Cut 5 s of the plan around H1 from existing drafts and watch it on a phone.
4. A 4:5 picture on a black canvas for the widest clash, against the same shot composed for 9:16.

## Lesson log (round 3 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 3, vertical rhythm. None of 15 vertical or square pieces cuts like the 16:9 reference
  (0.60 s median): the fastest sit at 1.5–1.8 s with 17–40% under 1 s. Do: keep the reference shot count as
  the plan, make every shot one subject and one move, and test 5 s of it on a phone before ordering clips.
  Source: research/round3-vertical.md#A1. Status: verified.
- 2026-12-18, round 3, motion direction. In vertical AI anime clips every big move goes up, down, diagonal
  or toward the lens; nothing travels edge to edge sideways. Do: write the swing as an overhead or diagonal
  cut and the break as fragments flying up and toward the lens. Source: https://www.youtube.com/shorts/gLJgqc1dcSA ,
  round3-sheets/tensecdoodle_and_kling_test__time_strips_safezone.jpg. Status: verified.
- 2026-12-18, round 3, two fighters. Kling 4.5 vertical tests stack the pair top and bottom or near and
  far, joined by a diagonal prop; no side-by-side pairs. Do: Khalid low in the foreground from behind, the
  opponent higher and deeper, blades crossing on the diagonal. Source: https://www.youtube.com/shorts/KhWC3pPfsOU ,
  https://www.youtube.com/shorts/Ns7BvJdXpo4 . Status: verified (framing).
- 2026-12-18, round 3, faceless hero. A Kling 4.5 vertical clip shows its hero from behind in 5 of 10
  pieces: waist-up, centred, the threat rising to the top edge, plus eye and hand inserts. Do: that is the
  base Khalid shot; inserts of hand, hilt, blade, feet, shadow. Source: https://www.youtube.com/shorts/qUgTOZX3PEs .
  Status: verified.
- 2026-12-18, round 3, safe box. Google's vertical ad spec on 1080x1920 keeps 288 top, 672 bottom, 48 left,
  192 right; Meta's Reels ad margins are 14% / 35% / 6% (second-hand); organic numbers are vendor-only. Do:
  blade, break point and text inside x 60–960, y 290–1250; captions at y 1200–1250; check on a phone.
  Source: https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf ,
  https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide . Status: verified (Google), claimed (rest).
- 2026-12-18, round 3, leaving 9:16. Popular fight edits on Shorts are 1:1 (4.78 M views), 4:5 in a 9:16
  canvas (5.58 M) and letterboxed 16:9 (2.50 M); the same edit centre-cropped to 9:16 loses the second
  fighter. Do: never crop a 16:9 pair; a 4:5 or 1:1 picture on black is allowed for one shot that needs
  width. Source: https://www.youtube.com/shorts/LOumt-VIq7A , https://www.youtube.com/shorts/Tn8tLTqbY9Y ,
  https://www.youtube.com/shorts/jPcbvUBpfYc . Status: verified.
- 2026-12-18, round 3, existing drafts. The 47 clips in `kliptar/` are 464x832; cropping 4 px top and
  bottom gives 464x824, 9:16 to within a pixel. Do: crop before using them in a draft cut. Source: ffprobe
  on kliptar/07_break1_v1.mp4. Status: verified (size).
