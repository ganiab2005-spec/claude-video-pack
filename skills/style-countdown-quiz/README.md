# Countdown Picture Quiz Card (countdown-quiz)

Reference: `~/reels/insta/styles/dl/Ddte4Z8xGtz.mp4` (@whatsitcalled.english, 60k likes, 70.7 s). Same family:
DVE3fHrEsXU (@neoneks.english). Clone job: `~/reels/studio/style-countdown-quiz/` (ref/, clone/, template/, demo/).
1:1 proof: `compare.jpg` here (= `~/reels/studio/style-countdown-quiz/clone/compare.jpg`): top row ref, bottom row
ours, same times 0.3 / 0.8 / 2.0 / 4.0 / 5.3 / 6.65 s of the 5.8-12.8 s segment.

## Anatomy (1080x1920, measured; full numbers in spec.md)
- Background: vertical gradient #bde4d7 (top) → #d4efe6 (y 960) → #ecf7f2 (bottom). No camera, nothing moves but the card.
- Flag 192x128 at (444,210), radius 10, glossy, soft green shadow. Built in SVG: `us`, `uk`, `kz`, `none` or an image path.
- Card 932x1176 at (74,432), radius 50, #fafcfb, hairline #d4e7e0, shadow 0 12px 40px rgba(30,80,65,.07).
  Two ghost cards under it (bottoms at y 1628 / 1648). The stack never changes.
- Question: Source Serif 4 700, 63 px, opsz 12, #0d2a26, centred, baseline y 612. Optional gloss line (`qsub`) 44 px #81908b under it.
- Picture box 650x540 centred at (540,940) (480 tall and 50 px lower when there is a `qsub`).
- Ring at (540,1423.5): track annulus r 83-116 #d9eee5, white disc r 83, arc 10 px stroke r 106 #38a37d, round caps,
  starts at 12 o'clock, clockwise. Digit 82 px 700 #0f2925.
- Answer in the ring's slot: 75 px 700, baseline y 1388. Sub (IPA or gloss) 44 px 400 #81908b under it.
- Handle under the card: 40 px 700 #698178, ink y 1701-1739.

## Motion per card (S = card start; period 6.35 s)
| S + | event |
|---|---|
| 0.07 | picture: opacity 0→1 (0.13 s), scale .85→1 + blur 10→0 (0.35 s, back.out(1.4)) |
| 0.10 | question types on letter by letter, line re-centres as it grows, 0.43 s |
| 0.95 | ring fades in 0.10 s |
| 1.07 / 2.07 / 3.07 | digit 3 / 2 / 1 (hard swap), arc resets and sweeps 360° linear in 1.00 s; tick 0.05 s before |
| 4.07 | ring fades out 0.10 s |
| 4.23 | answer types on in 0.30 s (voice says it ~0.1 s before) |
| 4.50 | sub fades in 0.22 s |
| 5.965 | card flies left: x −1100, rotation −5°, 0.37 s, power3.in; next card is already underneath |
Last card with `cta`: no answer/exit; the CTA types on at the reveal time (0.6 s) and holds 2.9 s.
Sound: no music, silence between events; ~50 ms click (2.1 + 3.4 kHz) per digit; TTS says the answer.

## content.json
```json
{
  "handle": "@your_vocab_account",            // text under the card
  "flag": "uk",                     // us | uk | kz | none | path to an image
  "voice": "Daniel",                // macOS say voice for "say" texts
  "start": 0, "offset": 0,          // optional: start time of card 1; offset = where the render starts
  "duration": 40.45,                // optional: default = end of the last card
  "timing": {"period": 6.35},       // optional overrides of any timing key in make.py TIMING
  "colors": {"arc": "#38a37d"},     // optional overrides of make.py COLORS (bg is a list of CSS stops)
  "items": [
    {"question": "___ tea", "qsub": "шай демдеу", "image": "assets/tea.svg",
     "answer": "make tea", "sub": "/meɪk tiː/", "say": "make tea"},
    {"instant": true, "ring": false, "hold": 2.6, "question": "...", "panel": [...], "answer": "...", "sub": "..."},
    {"ring": false, "revealAt": 2.6, "question": "Нешеуін таптың?", "panel": [...], "cta": "Комментке жаз!"}
  ]
}
```
Item fields: `question` (typed), `qsub` (gloss line, fades in), `image` (path; `"feather": true` for soft-edged photos;
`"placeholder"` = neutral disc), or `panel` (list of strings, `{"text": "...", "size": 150}` for a big word such as
Arabic, `{"pill": {"text","bg","fg","border"}, "text": "..."}` or `{"pills": [...]}`), `answer`, `sub`, `say`
(English text the voice reads at the answer), `sayQuestion`, `ring` (false = no countdown), `hold` (card length when
`ring` is false, default 3.0), `revealAt` (answer/CTA time when `ring` is false), `instant` (card fully shown at its
first frame: use it for card 1 so frame 0 has text), `cta` (final comment-bait text, `\n` for a line break).

Render: `python3 make.py content.json --render final.mp4 [--draft] [--reuse-video]` (uses
`~/.claude/skills/ghost-editor/scripts/hf.sh` and ffmpeg from `~/.local/ghost-mamba/envs/ghost/bin`; writes
`index.html`, `cues.json`, `_video.mp4`, `_snd/`). The mix is iterated to -14 LUFS integrated, true peak ≤ -1 dBTP.

## Fonts
- Source Serif 4 (Google Fonts, opsz axis fixed at 12 = the reference's wider text cut): latin-ext + cyrillic +
  cyrillic-ext, so Kazakh ә ғ қ ң ө ұ ү һ і and Russian render (checked by render). IPA ɪ ʊ ə ː ʌ ɜ ɔ render.
- Arabic: Noto Naskh Arabic (harakat checked by render). Arabic lines are revealed by a right-to-left wipe instead
  of letter typing, so letters stay joined.
- Font swap vs the ref: the ref's serif is a Source Serif-class text face; we use Source Serif 4 opsz 12, which
  matches its measured widths within 1-2 px.

## Accounts
- @your_vocab_account: «Бұл ағылшынша қалай?» / make-do quizzes: English answer + IPA, Kazakh gloss in `qsub`, UK flag.
  Demo: `~/reels/studio/style-countdown-quiz/demo/final.mp4` (Д2 R2 «MAKE ме, DO ма? 5 сұрақ»).
- @your_quran_account: «Что означает это слово?» with the Arabic word as a `panel` `{text, size: 150}` and the Russian
  meaning as the answer; `flag: "none"`; no voice unless a real recitation clip is supplied.
