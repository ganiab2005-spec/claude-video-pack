# Sound for sword action and cutting to music (round 2, 2026-12-18)

Read this when planning audio: the sound line of a prompt, the SFX list, the cue sheet, the mix.
Digest of `research/round2-sound.md` (every finding with its source and status, the full licence table,
the Aspan FX spec). No sound was auditioned in the study and no credits were spent. Lines marked
"proposal" have no sourced number and are starting values to test by ear.

Islamic content note: braams, cymbal swells, stingers and risers made from instruments are instruments.
The substitutes listed here are air and noise whooshes, reversed non-musical tails and the cut to silence.
(Changed 2026-12-18, round 3: frame-drum hits were listed here as a plain substitute; the frame drum is
itself disputed and now sits in tier T3 of `sound-halal.md`. "Kick" in the recipes below means a ground
thud or body-fall in tier T1.) Whether a given percussion or vocal bed is acceptable is the user's ruling,
not this file's. Tiers, voice and foley layers, measured "vocals only" beds: `sound-halal.md`.

## 1. What the sounds are made of

- **Clash = four parts:** the swing (whoosh), two metal hits (one high, one low), and a separate kick or
  sub. Low end is cut out of the metal layers, the whoosh is ducked at contact, and a ring is added only
  where the shot holds (SHOWN in a session, no ms given): https://www.youtube.com/watch?v=CyM4mj1M59g
- Designers rarely record swords: Chuck Russom's library used hardware-store steel bars, one held loosely
  so it rings: https://designingsound.org/2011/01/17/metal-impacts-new-sfx-library-of-chuck-russom-fx-qa-included/
  The best ring comes from a blade hung and struck: https://www.asoundeffect.com/ghost-of-yotei-game-audio/
- Gladiator: library swords pitched down for weight, a whoosh synced to the arc on almost every impact,
  and **one or two frames of no sound before the impact** (CLAIMED, primary): https://www.mixonline.com/?p=56421
- **Riser:** its peak lands on the hit, or everything is cut so only the transient and a low drop remain:
  https://www.krotosaudio.com/trailer-sound-design-tips-tricks/
- **Blade break:** no sound-designer source exists. The recipe in section 3 is assembled.
- **Phone speakers** lose most energy below 200–800 Hz, so every low layer needs content at 250–700 Hz:
  https://blog.landr.com/make-bass-audible-phone-speakers ,
  https://www.sonarworks.com/blog/learn/make-your-mix-sound-great-on-small-speakers
- Not found: whoosh lead time in ms from a primary source; a credible source for anime "kiiin" conventions.

## 2. Sync rules

- Viewers notice early sound from about 45 ms and late sound from about 125 ms (ITU-R BT.1359-1); film
  practice is within half a frame: https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf
- **Rule: the main transient sits on the contact frame, or at most 1 frame before it at 24 fps (0 to
  -42 ms). Never after the white flash.** Measured (see `edit-rhythm.md`): the user's reference puts it
  2 frames (30 fps) before contact; hand-made anime on the flash frame or up to 1 frame after.
- Align the transient, not the file start: most files have near-silence before the hit (CLAIMED):
  https://morphic.com/resources/how-to/how-to-sync-sound-effects-to-video
- **Cut one frame before the beat** (A/B demo, the author calls the effect subtle):
  https://www.youtube.com/watch?v=7E_mi_xNYOk . Measured in one AMV: cuts lead the beat by 1–2 frames at
  30 fps. No source supports cutting late.
- The body and tail of an effect may run past the cut.
- Loudness: no Meta or TikTok page states a target. -14 LUFS integrated with true peak at or under -1 dBTP
  is a third-party convention: https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026
- Ducking music under a voice has many sourced settings; under SFX hits there is none. Sound On Sound's
  gentle end is 2:1 with 1–2 dB: https://www.soundonsound.com/techniques/duck-tales . The setting tested
  locally is in section 6.

## 3. Recipes (times relative to the contact frame = 0 ms; one frame = 41.7 ms at 24 fps)

**Clash**

| Layer | Start | Length | Level vs metal body | Note |
|---|---|---|---|---|
| Bed / music dip | from -80 ms | back by +250 to +600 ms | -6 to -12 dB | sidechain from the SFX bus |
| Empty gap | -83 or -42 ms | 1–2 frames | silence | Gladiator |
| Whoosh | -300 to -150 ms (proposal) | 0.3–0.8 s, peak at or just before 0 | -8 dB, ducked at 0 | |
| Metal high, 2–4 kHz and up | 0 | 50–150 ms (proposal) | 0 to -3 dB | high-pass about 500 Hz |
| Metal low, 500 Hz–2 kHz | +5 to +15 ms (proposal) | 150–400 ms | 0 dB | pitch down for weight |
| Kick / thump with 250–700 Hz content | 0 | under 300 ms | -3 dB | a different sample each hit |
| Ring tail | 0 | 0.5–2 s, only when the shot holds | -10 dB | |
| Scrape | +40 to +120 ms (proposal) | 200–500 ms | -10 dB | only when the picture shows a bind |

**Blade break (all numbers are proposals)**

| Layer | Start | Length | Level |
|---|---|---|---|
| Wind or noise riser, no instrument | -1500 to -500 ms, peak at the gap | 0.5–1.5 s | -10 rising to -4 dB |
| Low-pass suck-out on bed and music | -400 ms | to the gap | 4 kHz down to 250 Hz |
| Empty gap | -83 ms | 2 frames | silence |
| Crack / snap, bright metal | 0 | 30–80 ms | 0 dB, the loudest thing in the reel |
| Low boom | 0 | 300–600 ms | -3 dB |
| Shatter, glass-like metal debris | +10 to +30 ms | 300–700 ms | -4 dB |
| Shards ringing on stone, 2–4 separate tinks | +150 to +400 ms | 0.8–2 s | -10 to -14 dB |
| Sub drop, on the ninth break only | 0 | 1–2 s | -6 dB, with a 250–700 Hz layer |
| Broken-blade ring into the reaction shot | 0 | 1–3 s | -12 dB |
| The clip's own audio (Kling / Happy Wan scrape, sparks) | clip time | clip length | -12 to -18 dB |

Nine breaks: breaks 1–8 get a short version (crack, boom, shatter, two shards, about 0.8 s) with small
rate changes so they do not sound alike. The gap, the suck-out, the sub drop and the long tail are kept
for the ninth. With three heavy hits (see `edit-rhythm.md`), swords 1 and 5 get the gap too, without the sub.

## 4. Cue sheet

Tracks: A1 bed (wind, far crowd, horses; continuous), A2 clip audio, A3 whooshes, A4 metal high, A5 metal
low and scrapes, A6 kick / boom / sub, A7 tails and debris, A8 riser and suck-out, M1 percussion or
nasheed track if used, VO if used.

Columns per shot: cut-in time and frame, shot length, beat, event, contact frame, whoosh (start, file),
metal (file, offset ms), low (file), tail, riser / gap, bed and music action, hit tier 1–4.
A filled 30-row example for a 34 s reel is in `research/round2-sound.md` ("A cue sheet template").

Fill rules: one audio event on every splice; the transient 0–1 frame before the contact frame; cut on the
beat or one frame before it; whoosh ducked at contact; one tier-4 hit, with the only long gap; no long
sub on rapid hits; every low sound has a 250–700 Hz layer; final mix -14 LUFS, true peak at or under
-1 dBTP. Take contact frames from the cut clips, not from the generations.

## 5. Where the sounds come from

**Already on this Mac:** `~/.claude/skills/ghost-editor/library/sfx/` holds 832 files that Aspan reads by
name (196 whoosh, 155 impact, 64 riser, `impact-metal-*`, `impact-sub-drop-1..3`, `impact-shards-glass-1`,
`cc0-metal-clang`, `impact-drum-hand-1`). Nothing is named sword or blade, and there is no battlefield,
horse or crowd bed.

**Free, fit for monetised reels, no login, no credit** (licences read on the pages, 2026-12-18; downloads
not made, nothing auditioned; downloading needs the user's OK):
- OpenGameArt CC0: https://opengameart.org/content/20-sword-sound-effects-attacks-and-clashes ,
  https://opengameart.org/content/medieval-sound-effects-weapon-impacts ,
  https://opengameart.org/content/fantasy-weapons-and-apparel-sfx-library
- Mixkit SFX Free License (https://mixkit.co/license/#sfxFree): https://mixkit.co/free-sound-effects/sword/
- Kenney CC0: https://kenney.nl/assets/impact-sounds
- Freesound with the CC0 filter `f=license:"Creative Commons 0"` (originals need a login, MP3 previews do
  not): clash https://freesound.org/people/JohnBuhr/sounds/326868/ , unsheathe
  https://freesound.org/people/Qat/sounds/107589/ , sub drop https://freesound.org/people/newagesoup/sounds/428073/ ,
  battlefield loop https://freesound.org/people/banan_/sounds/385895/ , horses
  https://freesound.org/people/gurek/sounds/547967/ , frame drum https://freesound.org/people/cabled_mess/sounds/345636/
- Traps: BBC Sound Effects (no commercial use, no social uploads); Freesound without the filter; ZapSplat
  free tier (credit, account); Meta and TikTok sound libraries (one platform only).

**Higgsfield audio models** (`higgsfield model list --audio`, `model get`, `generate cost`, 2026-12-18;
re-check before use, nothing was generated):

| id | Use | Params | Price |
|---|---|---|---|
| `mirelo_text_to_audio` | text to SFX and ambience | `prompt`, `duration` | 0.25 credit/s |
| `seed_audio`, `seed_audio_1_5` | scene audio; 1.5 adds stem separation | prompt, refs, `sample_rate` (set 48000) | 0.2 / 0.16 per call |
| `sonilo_music`, `elevenlabs_music_v2`, `_v2_5` | music | `prompt`, `duration` | about 0.06–0.15 credit/s |

- The SFX route on Higgsfield is `mirelo_text_to_audio`. There is no video-to-audio (foley from a clip)
  model in the CLI, and ElevenLabs Sound Effects is not on Higgsfield.
- Higgsfield's blog says Seed Audio is not an SFX generator independent of dialogue
  (https://higgsfield.ai/blog/higgsfield-audio); the installed higgsfield-generate skill calls it the SFX
  default. Untested.
- ElevenLabs SFX direct: `duration_seconds` 0.5–30, `prompt_influence` 0–1 (default 0.3), `loop`; the free
  plan needs "elevenlabs.io" attribution: https://elevenlabs.io/docs/api-reference/text-to-sound-effects/convert ,
  https://elevenlabs.io/sound-effects/commercial

**SFX prompts.** Verbatim S1–S24 are library entries 90–113 (`prompts/sfx.md`). Vendor pattern: one event, material, space,
length, "no music, no voices". Untested drafts for this reel:
- clash, 1 s: "Two steel swords clash once, hard bright metallic hit with a short high ring, close and dry, no music, no voices"
- high layer, 0.5 s: "Sharp thin metal tink, knife blade struck once, very short, dry, no reverb, no music, no voices"
- break, 2 s: "A steel sword blade snaps in half with a violent metallic crack, then metal shards scatter and ring on stone, no music, no voices"
- whoosh, 0.7 s: "Fast heavy sword swing through air, single whoosh, no impact, no music, no voices"
- unsheathe, 1 s: "A swift draw of a straight sword from a leather scabbard, crisp metal scrape ending in a clean high ring, no music, no voices"
- riser, 2 s: "Rising rush of wind and dust building tension for two seconds, then stops dead, no music, no voices"
- sub hit, 1 s: "Single deep boom, heavy low thud with a short tail, no music, no voices"
- bed, 20 s: "Dry open plain battlefield ambience, steady wind, distant shouting crowd and horses, far-off metal clashes, no music"

**In the video prompt:** keep the sound line to 2–4 diegetic sounds and "No music". Never prompt background
music in clips that will be cut together; it changes from clip to clip (CLAIMED):
https://www.youtube.com/watch?v=gsWd6KEonjQ . Model audio is a diegetic layer at -12 to -18 dB.

## 6. Aspan FX: what it can do today and what is missing

Read from the code on 2026-12-18; nothing was changed.

Has: `tools/beats.py` (numpy spectral-flux BPM and beat times, used only for the visual `pulse`); `sfx`
entries with `trim`, `reverse`, `rate`, `highpass`, `lowpass`, fades and `align: "peak"` (puts the loudest
20 ms on `at`, so a lead is `at = contact - 0.04`); `music.env` gain and low-pass automation (a gap and a
suck-out can be written by hand as env points); clip audio as a layer; `duck` keyed by clip audio; exact
`lufs` with a limiter; `transitions` of type flash, whip, zoom, invert.

Missing (work for a later Aspan task, spec in `research/round2-sound.md`):
1. Music and bed ducked under SFX hits (the key is clip audio only).
2. Beats exposed for cutting: no `aspan beats` command, no snap of clip starts to beats, no
   "one frame before the beat".
3. Onset list and drop finder beyond the beat grid.
4. Automatic SFX on cut times and on impact frames with a lead in ms.
5. A hit object: a layer kit with offsets, sample rotation, per-hit pitch change, tiers.
6. A one-line pre-hit gap or suck-out; envelopes on a bed and on SFX tails.
7. A second enveloped bed track.
8. Whoosh ducked by the impact.
9. The app preview plays raw SFX; ducking is heard only in a render.
10. Library content: sword clash, unsheathe, scrape, break, battlefield, horses, crowd, frame drum.

ffmpeg lines tested on this Mac (ffmpeg 9.0.2):
```
# music ducked by the SFX bus: 12 dB down during the hit, back within 0.6 s
[1:a]adelay=3000:all=1,apad=whole_dur=6,asplit=2[fx][key];[0:a][key]sidechaincompress=threshold=0.05:ratio=8:attack=5:release=250:detection=peak[duck];[duck][fx]amix=inputs=2:normalize=0:duration=first[mix]
# 80 ms gap (2 frames at 24 fps) before a hit at 3.0 s
volume=enable='between(t,2.92,3.0)':volume=0
# low-pass suck-out into the hit, reopened on the hit
asendcmd=c='2.60 lowpass frequency 4000;2.70 lowpass frequency 1500;2.80 lowpass frequency 600;2.90 lowpass frequency 250;3.00 lowpass frequency 20000',lowpass=f=20000
# reverse a hit into a riser
areverse,afade=t=in:d=0.2
# loudness, pass 1 then pass 2 with the measured values: -14.0 LUFS, -1.0 dBFS peak
loudnorm=I=-14:TP=-1:LRA=11:print_format=json
```
`apad` on the key matters: `sidechaincompress` stops when its key ends. librosa, aubio, essentia and
madmom are not installed; adding one needs the user's OK.

## Lesson log (round 2 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 2. A clash is whoosh + high metal + low metal + kick, the whoosh ducked at contact, a
  ring only on a held shot. One or two frames of silence before a big hit. Transient on the contact frame
  or one frame early, never late. Cut one frame before the beat. Low layers need 250–700 Hz for phones.
  Higgsfield's SFX model is `mirelo_text_to_audio` (0.25 credit/s); there is no foley-from-video model.
  The local library has no sword sounds; CC0 sword packs are on OpenGameArt. Aspan FX cannot yet duck music
  under SFX, snap cuts to beats or place hits from a list.
