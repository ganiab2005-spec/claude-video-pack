# Sound without musical instruments (round 3, 2026-12-18)

Contents: 1 the range of views and three tiers · 2 craft · 3 tools and model params · 4 measured examples ·
5 draft prompts · 6 tiered layer tables · 7 what changes in sound.md · 8 not found · Lesson log

Read this with `sound.md` whenever the reel is Islamic content or the user asks for sound with no music.
Digest of `research/round3-sound-halal.md`. Nothing was generated and nothing was listened to: every
statement about a track comes from loudness numbers and spectrograms. This file maps positions and gives
options. It does not rule; the user chooses the tier.

## 1. The range of views, and three tiers

Paraphrased, each `claimed` from the page named:

| Position | Source |
|---|---|
| Instruments are forbidden; vocal rhythm that sounds like an instrument takes the same ruling; the daff is the one exception, in set situations | https://islamqa.info/en/answers/107570 |
| In da'wah video, mouth rhythm that imitates instruments is not allowed; natural sounds are (water, wind, animals, human weeping or laughing, breaking glass), though not under Qur'an recitation | https://islamqa.info/en/answers/229732 |
| The daff: Eid, weddings, a traveller's return; this answer limits it to women | https://islamqa.info/en/answers/20406 |
| Munshids' voice effects without instruments are allowed; recordings processed by computer until they sound like instruments count as music; echo and nature sounds are fine | https://islamweb.net/en/printfatwa.php?id=212779 |
| Beatboxing: two views, the author allows it as a mouth sound but not software shaping toward instruments; rhythmic banging "like a drum" becomes percussion; maqamat are allowed | https://islamqa.org/hanafi/daruliftaa-birmingham/170768/beatboxing-musical-instruments-and-maqaamat/ |
| The daff is accepted by most scholars; keeping to it is the safer course | https://seekersguidance.org/answers/hanafi-fiqh/is-it-permissible-to-play-musical-instruments/ |
| Instruments are allowed with conditions; a matter of legitimate difference; notes that the majority forbid | https://dar-alifta.org/en/fatwa/details/6870/musical-instruments-in-islam |
| Ibn Qudama, al-Mughni: the daff is the permitted kind of striking, disliked for men in every case; clapping listed among disliked things; camel-drivers' chant permitted; three views in his school on singing without instruments | https://shamela.ws/book/6910/7506 , https://shamela.ws/book/6910/7507 |
| Four-schools compendium: daff at weddings and similar joy allowed by Hanafis, Shafi'is (stronger view) and Hanbalis; singing without instruments disliked, not forbidden, for the majority | https://shamela.ws/book/30065/14032 |

Two disputed zones follow from these: anything that makes a **metered beat** (mouth percussion, a steady
clap or stomp loop, the daff), and **processing** that makes a voice sound like an instrument (pitched-down
vocal sub, formant "choir pads", vocal chops on a grid, any AI music-model output).

| Tier | Material | Who in the sources would still object |
|---|---|---|
| **T1** | Voice (drone, chant, shout), breath, foley, SFX, ambience. No percussion, no loop on a grid. Low end from foley thuds only | Almost no one, as long as processing does not make voices sound like instruments |
| **T2** | T1 + body percussion: stomps, chest hits, claps, a hoof or march loop on a grid | Views that treat rhythmic beating as percussion; clapping disliked for men (al-Mughni) |
| **T3** | T2 + frame drum without jingles | Views limiting the daff to women, or to weddings and Eid |

Default for planning until the user chooses: T1. An unmetered sound that belongs to the picture (an army's
feet, a gallop) is foley and sits in T1; the same recording looped on a grid is T2.

## 2. Craft: tension and hits without instruments

- **Silence is the main tool.** No Country for Old Men has about 6 music cues and runs on small isolated
  sounds (https://designingsound.org/2007/11/no-country-for-old-men-exclusive-interview-with-sound-designerre-r);
  A Quiet Place uses total digital silence 3 times (https://www.asoundeffect.com/a-quiet-place-sound/).
  Measured on a 2.9 M-view SFX-only fight redesign: four gaps of 0.2–0.57 s under -30 dB, and one boom down
  to 20 Hz after a 2 s rising sweep (https://www.youtube.com/watch?v=3UcyR34P6m0, verified). The biggest
  hit gets a 0.2–0.6 s near-silence and a 2 s wind or breath rise before it. (Round 2's 1–2 frame gap stays
  for the ordinary hits.)
- **Bed drop-out.** In a popular vocal bed the low band drops about 1.8 s before each 16 s boundary and
  returns on a full-band hit; in a 71 s Battle of Khaybar short the 5 big hits sit at such drop-outs
  (https://www.youtube.com/watch?v=YFiAnTsAnmw, https://www.youtube.com/watch?v=5yf7K8bmGh4, verified). Cut
  the bed's low end 0.6–1.8 s before the ninth break and bring it back on the crack.
- **Crowd in three distances** (claimed): LOTR recorded 25,000–30,000 people from 8 positions; Gladiator
  layered about 2,000 base, about 200 for chants, and close reactions; a battle-crowd library used about 60
  people at up to about 50 yards. Build the war cry from a far roar, a mid group and 2–4 close voices, made
  separately, with small time and pitch offsets.
  http://www.theonering.net/torwp/2002/02/16/22715-spy-report-from-tt-sound-test-at-nz-cricket-match-2 ,
  https://www.redsharknews.com/gladiator-is-20-years-old.-this-is-a-look-back-at-its-exceptional-sound-design ,
  https://www.asoundeffect.com/coll-anderson-battle-crowds-sound-effects-library/
- **Low end from foley** (claimed): thud = a dropped taped phone book; whoosh = a swung bamboo stick; a
  trailer impact was built from a fridge door, and bright recordings survive a 2–3 octave pitch-down better
  than bassy ones. The T1 boom is a pitched-down door or rock impact, not a kick sample or synth sub.
  https://www.storyblocks.com/resources/blog/foley-sfx-everyday-household-objects/ ,
  https://www.ableton.com/en/blog/learn-how-to-make-high-impact-sounds-for-movies-and-trailers/
- **Breath and wind as the riser**: Dune's sandworm began as a mic inside the designer's mouth on a hard
  inhale (https://musicradar.com/news/dune-sound-designer-reveal-how-created-sound-of-sandworms, claimed).
- **Voice stack** (claimed, a Pentatonix session, a cappella pop, for scale only): 73 tracks, backing parts
  doubled, bass voice with EQ and saturation and no octaver
  (https://www.soundonsound.com/techniques/inside-track-pentatonix). No nasheed producer's own numbers were found.
- **Heartbeat**: a body sound as an idea, but files are often built from kick and snare samples. Check how
  a file was made (https://freesound.org/people/Niedec/sounds/250846/, UNVERIFIED).
- **A pulse to cut to** (derived arithmetic, UNVERIFIED): 72 BPM is one pulse every 20 frames at 24 fps
  (40.8 in 34 s); 144 BPM is every 10 frames and sits inside the gallop stride range (trot 1.43 strides/s,
  https://pmc.ncbi.nlm.nih.gov/articles/PMC10181099; gallop about 2.2–2.5/s from a search snippet). In T2 a
  stomp pulse at 72, doubled in the fast middle; in T1 gallop foley without a grid. The hit frames of
  `plans/nine-swords-34s.md` were placed from the picture rhythm and are not on a 20-frame grid; snapping
  them is an open choice. Mad Max: Fury Road was cut with no music for a long time, picture rhythm first
  (https://www.provideocoalition.com/art-cut-margaret-sixel-editor-mad-max-fury-road/, claimed).

## 3. Tools (Higgsfield CLI read-only, 2026-12-18, verified; ElevenLabs from docs, claimed)

| id | Params | Control over instruments |
|---|---|---|
| `mirelo_text_to_audio` | `prompt`, `duration` | none; exclusions go in the prompt. The route for breath, wind, crowd, stomp, thud |
| `seed_audio` | `prompt`, refs, `sample_rate` (max 48000), voice and rate params | none; no duration |
| `seed_audio_1_5` | adds `mode` generate / video_translation / stem_separation, `target_language` (includes ar) | stem separation of one audio |
| `sonilo_music` | `prompt`, `duration` | none |
| `elevenlabs_music_v2`, `_v2_5` | `prompt`, `duration`, `lyrics`, `force_instrumental` (default false), `batch_size` | only the opposite flag; no vocals-only switch, no negative prompt |
| `elevenlabs_v4`, `inworld_text_to_speech` (voices Nour, Omar: ar), `qwen_audio_tts`, `text2speech_v2` | speech | speech only |

- No audio model on Higgsfield has a vocals-only flag. For a drone: a music model with "a cappella" first in
  the prompt, `force_instrumental` false, lyrics empty; then check the spectrogram. ElevenLabs' guide: write
  "a cappella" before the vocal description, add key, BPM and tone; state exclusions as "no X, just Y"
  (https://elevenlabs.io/docs/overview/capabilities/music/best-practices). Published lines: library entry 134.
- Keep "epic", "cinematic", "trailer", "score" out of prompts; Suno guides say they pull instruments in (claimed).
- A vocal stem separated from an instrumental track still began with instruments. Demucs was archived on
  2025-01-01. Nothing was installed.
- **No Arabic words from a model.** No "Allahu akbar", takbir, Qur'an or dhikr in any audio prompt: models
  garble words, and a garbled sacred phrase is worse than none. Wordless vowels or "indistinct shouting",
  or a checked human recording. Listen to every crowd output for word-like sounds. (Our caution; no source.)
- **Check every bed**: `ffmpeg -i x.wav -lavfi showspectrumpic=s=1600x800:legend=1:fscale=log x.png`. Plain
  voices show wavy stacked lines and almost nothing under 100 Hz. A solid band under 100 Hz is a processed
  sub; vertical lines on a regular grid are percussion of some kind.

## 4. Measured examples (numbers verified; what the labels claim is claimed)

| Track | LUFS I | LRA | Pulse | Low (<120 Hz) vs mid |
|---|---|---|---|---|
| Halal Beats "Vocals only" bed, 8.1 M views, https://www.youtube.com/watch?v=YFiAnTsAnmw | -13.9 | 2.7 | 16 s blocks, no beat | 4.8 dB under |
| Battle of Badr nasheed "Without Music", https://www.youtube.com/watch?v=CzBWpSgYWRk | -14.3 | 3.2 | grid from 31 s: 0.4 s spacing, 74.9 / 152 BPM | 1.6 dB under |
| Battle of Khaybar short, 71 s, https://www.youtube.com/watch?v=5yf7K8bmGh4 | -15.6 | 2.3 | none | 6.1 dB under |
| Tengen vs Gyutaro sound redesign, https://www.youtube.com/watch?v=0Kim77YDaCY | -3.2 (clipped) | 5.8 | none | 1.5 dB over |
| One Piece realistic SFX, https://www.youtube.com/watch?v=3UcyR34P6m0 | -13.7 | 8.8 | none | equal |
| Plain group-voice nasheed (baseline), https://www.youtube.com/watch?v=PE_LwDx5s-M | -9.1 | 4.4 | weak | 13 dB under |

- A "vocals only" or "without music" title proves nothing: two of these carry constant 30–100 Hz energy
  close to the mids, and one shows a percussion-like grid. What makes those sounds is unknown.
- -14 LUFS holds (beds measure -13.9 to -15.6). An SFX-led reel can keep a wider range (LRA 5.8–8.8) than
  nasheed edits (2.3–3.2).

## 5. Draft prompts for the nine-swords reel (drafts, untested, nothing generated)

(a) Vocal drone bed, 20–34 s, `elevenlabs_music_v2`, `force_instrumental` false, `lyrics` empty:
```
a cappella male chorus, wordless, only sustained "ooh" and "mm" hums, one low held note in D with a slow rising and falling melody above it in a Hijaz-like mode, 4 deep male voices, slow, no pulse, no percussion, no instruments, no beat, large stone hall reverb, solemn and tense
```
Fallback, `mirelo_text_to_audio`, 20 s:
```
Group of men humming one low sustained note together, deep male voices, wordless hum, slow breaths between, large stone hall, no music, no instruments, no drums
```
(b) Breath and wind riser, 2 s, mirelo:
```
One long sharp human inhale through the teeth mixed with a rising gust of dry wind, building for two seconds, then stops dead, no music, no instruments, no voices speaking
```
(c) Far army roar, 4 s, mirelo; and the close layer, 2 s:
```
Thousands of men roaring far away on an open dry plain, wordless war cry swelling from quiet to loud over four seconds, indistinct shouting, no words, no music, no drums, no horns
```
```
Five men shouting a short wordless battle yell together, close, raw throats, dry outdoor air, no words, no music
```
(d) Stomp pulse, 8 s, mirelo (T2); and the T1 variant with no grid:
```
A large group of soldiers stomping their feet on hard packed earth in unison, one heavy stomp every 0.83 seconds, steady, low dull thuds with a little dust and cloth rustle, no drums, no music, no voices
```
```
Cavalry horses galloping past on hard dry earth, close hoofbeats, leather and tack rattling, no music, no voices
```
(e) Ground thud for the low layer of a hit, 1 s, mirelo:
```
One heavy dull thud of a body hitting packed earth, deep low impact with a short dry tail, a puff of dust, no drum, no music, no voices
```
(f) Wordless chant swell for the ninth break, 5 s, `elevenlabs_music_v2`:
```
a cappella male chorus, wordless, a single open "aah" rising in pitch and growing from soft to full over five seconds then cutting off sharply, Arabic-style ornament on the top note, 8 male voices in unison and octaves, no percussion, no instruments, no beat, dry with a short hall tail
```

## 6. Tiered layer tables (proposals; times relative to the contact frame, as in sound.md section 3)

Heavy hit (swords 1, 5, 9):

| Layer | Start | Length | Level vs metal | T1 | T2 | T3 |
|---|---|---|---|---|---|---|
| Vocal drone dip | -80 ms, back by +250 to +600 ms | | -6 to -12 dB | yes | yes | yes |
| Bed low-end drop-out (ninth) | -1800 to -600 ms | to the gap | off | yes | yes | yes |
| Inhale + wind riser | -1500 to -500 ms | 0.5–2 s | -10 to -4 dB | yes | yes | yes |
| Far roar swell (ninth) | -2000 ms | 2–4 s | -12 to -6 dB | yes | yes | yes |
| Empty gap | -83 ms | 2 frames | silence | yes | yes | yes |
| Crack, bright metal | 0 | 30–80 ms | 0 dB | yes | yes | yes |
| Metal low | +5 to +15 ms | 150–400 ms | 0 dB | yes | yes | yes |
| Ground or body thud with 250–700 Hz content | 0 | under 300 ms | -3 dB | yes | yes | yes |
| Chest hit or group stomp under the thud | 0 | under 300 ms | -6 dB | no | yes | yes |
| Frame-drum hit under the thud | 0 | under 400 ms | -6 dB | no | no | yes |
| Foley boom, pitched down 2–3 octaves | 0 | 300–600 ms | -3 dB | yes | yes | yes |
| Shatter and shards | +10 to +400 ms | 0.8–2 s | -4 to -14 dB | yes | yes | yes |
| Close wordless shout, 2–4 men | +80 to +150 ms | 0.5–1 s | -8 dB | yes | yes | yes |
| Wordless chant swell (ninth) | +200 ms | 3–5 s | -10 dB | yes | yes | yes |
| Blade ring tail | 0 | 1–3 s | -12 dB | yes | yes | yes |

Light hit (swords 2, 3, 4, 6, 7, 8):

| Layer | Start | Length | Level | T1 | T2 | T3 |
|---|---|---|---|---|---|---|
| Whoosh (air or cloth) | -300 to -150 ms | 0.3–0.8 s | -8 dB, ducked at 0 | yes | yes | yes |
| Crack + metal low | 0 / +5 to +15 ms | 50–300 ms | 0 dB | yes | yes | yes |
| Short ground thud | 0 | under 200 ms | -6 dB | yes | yes | yes |
| Two shard tinks | +150 to +400 ms | under 0.8 s | -12 dB | yes | yes | yes |
| Grunt or sharp exhale, on alternate hits | -60 to 0 ms | 150–300 ms | -10 dB | yes | yes | yes |
| Stomp pulse on the 72 BPM grid | | | -12 dB | no | yes | yes |
| Frame-drum pulse | | | -12 dB | no | no | yes |

Continuous tracks: A1 wind, far crowd, horses (all tiers); M1 wordless male drone (all tiers); P1 stomp
pulse at 72 / 144 BPM (T2, T3; T1 uses gallop foley with no grid); P2 frame drum (T3 only).

## 7. What this changes in sound.md

1. sound.md's Islamic note lists "frame-drum hits" as a plain substitute. The daff is disputed: T3 only.
2. "Kick / thump" and track A6 "kick" mean a ground thud or body-fall in T1, a chest hit or stomp in T2.
3. Track M1 "percussion or nasheed track" splits into M1 drone, P1 body pulse, P2 frame drum.
4. The library's `riser-*`, `whoosh-*` and `impact-sub-drop-1..3` files have not been checked for what
   they are made of. T1 needs a per-file spectrogram check before use.
5. Already instrument-free in round 2's recipes: metal high and low, scrape, ring, shatter, shards, the
   gap, the suck-out, the wind bed.

## 8. Not found

A nasheed producer's own layer counts; an Islamic battle animation labelled "no music" that could be
opened; an anime-style Islamic edit with vocals-only sound; anyone describing cutting picture to hooves or
stomps; a tension BPM for a heartbeat; a tested a cappella prompt for a wordless drone. TikTok and Instagram
were not searched.

## Lesson log (round 3 entries moved from lessons.md, 2026-12-18)

Dated entries with source and status, word for word as they stood in `lessons.md` (moved in the round 5
housekeeping; `lessons.md` keeps a pointer). The sections above are the digest; these lines keep the evidence.

- 2026-12-18, round 3, the range of views. Sources differ on voice effects, metered body percussion and
  the frame drum (IslamQA.info, IslamWeb, Darul Ifta Birmingham, SeekersGuidance, Dar al-Ifta al-Misriyya,
  al-Mughni). Do: offer three tiers (T1 voice, breath, foley and SFX with no metered beat; T2 adds body
  percussion; T3 adds the frame drum), plan in T1 until the user chooses, never rule. Source:
  https://islamqa.info/en/answers/107570 , https://islamweb.net/en/printfatwa.php?id=212779 ,
  https://dar-alifta.org/en/fatwa/details/6870/musical-instruments-in-islam , https://shamela.ws/book/6910/7506 .
  Status: claimed.
- 2026-12-18, round 3, "vocals only" labels. Two popular "vocals only / without music" beds carry constant
  30–100 Hz energy 1.6–4.8 dB under the mids (a plain group-voice nasheed: 13 dB under), and one shows a
  regular hit grid from 31 s (0.4 s spacing). Do: check any bed with a spectrogram before use; do not trust
  the title. Source: https://www.youtube.com/watch?v=YFiAnTsAnmw , https://www.youtube.com/watch?v=CzBWpSgYWRk ,
  https://www.youtube.com/watch?v=PE_LwDx5s-M . Status: verified (measurement).
- 2026-12-18, round 3, silence and drop-out. An SFX-only fight redesign uses four gaps of 0.2–0.57 s and a
  2 s rising sweep before its one deep boom; a vocal bed drops its low band about 1.8 s before each big
  hit. Do: for the ninth break cut the bed's low end 0.6–1.8 s early, a 2 s wind or breath rise, a
  0.2–0.6 s near-silence, then the crack. Source: https://www.youtube.com/watch?v=3UcyR34P6m0 ,
  https://www.youtube.com/watch?v=YFiAnTsAnmw . Status: verified.
- 2026-12-18, round 3, audio models. No Higgsfield audio model has a vocals-only flag or a negative prompt;
  `elevenlabs_music_v2/_v2_5` have `force_instrumental` (the opposite) and `lyrics`; `seed_audio_1_5` has
  stem separation. Do: `mirelo_text_to_audio` for breath, wind, crowd, stomp, thud; for a drone a music
  model with "a cappella" first, `force_instrumental` false, lyrics empty, then the spectrogram check.
  Source: `higgsfield model get`; https://elevenlabs.io/docs/overview/capabilities/music/best-practices .
  Status: verified (params), claimed (prompting).
- 2026-12-18, round 3, no Arabic words from a model. Models garble words. Do: never prompt takbir, dhikr or
  Qur'an; ask for wordless vowels or "indistinct shouting", or use a checked human recording; listen to
  every crowd output for word-like sounds. Source: none (our caution). Status: UNVERIFIED.
- 2026-12-18, round 3, crowd and low end. Film crowds are built from three distances (LOTR, Gladiator, a
  60-person battle library); foley thuds and a pitched-down door make the boom. Do: far roar + mid group +
  2–4 close voices; the T1 low layer is a ground thud, not a kick sample. Source:
  https://www.redsharknews.com/gladiator-is-20-years-old.-this-is-a-look-back-at-its-exceptional-sound-design ,
  https://www.ableton.com/en/blog/learn-how-to-make-high-impact-sounds-for-movies-and-trailers/ . Status: claimed.
