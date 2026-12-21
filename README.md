# Claude Video Pack

Claude Code-пен рилс, Shorts және TikTok монтаждауға арналған жинақ: 30 агент және 76 скилл. Ішінде talking-head видеоны кесу, қазақша субтитр, музыка мен дыбыс қою, референс видеоның стилін қайталау, өлең мен ән рилстері, Higgsfield/Kling промпттары бар.

A Claude Code pack for editing vertical videos: 30 agents and 76 skills for cutting talking-head footage, Kazakh captions, music and sound design, cloning a reference reel style, lyric reels and AI video prompts.

Жинап, бейімдеген: [ganiab2005-spec](https://github.com/ganiab2005-spec)

## Орнату / Install

```bash
git clone https://github.com/ganiab2005-spec/claude-video-pack.git
mkdir -p ~/.claude/skills ~/.claude/agents
cp -R claude-video-pack/skills/* ~/.claude/skills/
cp claude-video-pack/agents/*.md ~/.claude/agents/
```

Claude Code-ты қайта ашыңыз. Сосын Claude-қа жай сөзбен жазасыз, мысалы:

- «Осы видеоны рилс қып монтажда, қазақша субтитр қос»
- «Мына референс сияқты стильде монтажда» (montage-mind)
- «Музыканы видеоға сай қыл» (music-fit), «Дыбысын мықты қыл» (sound-power)
- «Осы өлеңге суретпен рилс жаса» (lyric-editor)

## Не керек / Requirements

- [Claude Code](https://claude.com/claude-code)
- `ffmpeg`, Python 3.10+, Node.js 20+ (HyperFrames үшін)
- Кей скиллдерге қосымша: Blender (3D), Higgsfield не басқа AI видео сервисі, ElevenLabs/Sonilo кілттері. Кілттерді өзіңіз қоясыз, репода ешқандай кілт жоқ.
- `aspan-fx` және `aspan-pro` скиллдері Aspan FX редакторымен жұмыс істейді (бөлек репо ретінде шығады, `~/aspan-fx` папкасына орнатылады).

Медиа файлдар (видео, музыка, суреттер, шрифттер) репоға кірмеген. Шрифттер — Google Fonts-тағы тегін шрифттер (Inter, Montserrat, Pangolin т.б.).

## Агенттер / Agents

`reel-director` — референс видеоны 1:1 көшіретін студияның кіру нүктесі. Ол ref-scout, shot-mapper, type-matcher, motion-matcher, color-grader, reel-cloner, sound-designer, assembler, qa-judge, style-librarian агенттерін параллель іске қосады. `font-placer` субтитр орналасуын type-* агенттерімен түзейді.

- **aspan-pro** — Turns a poem / song / lyric reel made of still pictures into a filmed-looking scene through Aspan FX pro mode - per-pixe
- **assembler** — Merges the cloned blocks into one parameterised style (blocks.html + per-block folders), and renders demos on the user's
- **color-grader** — Matches the reference look: plate grade, palette, gradients, vignette, grain; writes CSS/LUT settings and a grade compar
- **final-cut** — Final viewer check of a finished reel (mp4, picture and sound together) before it is called done. Watches it like a scro
- **font-placer** — «Шрифт қоюшы». Places every caption word of a reel in its spot boldly, like the reference: tight line gaps, 
- **footage-editor** — Edits the user's own footage in a saved style: takes, pauses, face track, matte, grade, then composes the style's blocks
- **higgs-director** — Film director for Higgsfield AI video. Takes an idea, a script or a weak plan and decides what the viewer must learn and
- **higgs-prompt-writer** — Writes Higgsfield video prompts (Kling 4.5 Preview, Happy Wan, Happy Wan Prime, Happy Horse, Seedance 2.0/2.5, Muse Vide
- **kazakh-editor** — Owns the Kazakh words: transcription, correction with kazakh-captions, phrase splits for captions, key-word choice, natu
- **lyric-editor** — Makes song and poem reels from illustrations in the lyric-edit style («өлең рилс», «әнге монтаж», 
- **Short-Video Editing Coach** — Hands-on short-video editing coach covering the full post-production pipeline, with mastery of CapCut Pro, Premiere Pro,
- **Video Optimization Specialist** — Video marketing strategist specializing in YouTube algorithm optimization, audience retention, chaptering, thumbnail con
- **master-video** — Master agent for all video work (reels, cloning a reference 1:1, editing the user's footage, subtitles, sound, 3D, AI vi
- **montage-mind** — Psychology-first montage director. Give it a reference video (link or file) and a new subject; it explains why the refer
- **motion-matcher** — Extracts motion from a reference: entrances, exits, easing, overshoot, blur during motion, camera moves, transitions, ti
- **music-fit** — Background music editor for a finished or nearly finished video (HyperFrames project or mp4). Reads the film's events an
- **qa-judge** — Judges 1:1 fidelity: side-by-side and frame-difference compares at many moments, a score per block, and a list of concre
- **reel-cloner** — Rebuilds ONE block of a reference reel 1:1 as a HyperFrames composition (measure from frames, build, render, compare sid
- **reel-director** — Runs the whole reel studio: takes a reference video (to clone 1:1) or the user's footage (to edit in a saved style), pla
- **ref-scout** — Downloads and prepares a reference reel for cloning: best-quality file, the content crop, 10 fps and 30 fps frame folder
- **scene-3d-builder** — Builds 3D elements of a reference in Blender (clouds, phones, devices, props, environments), renders with alpha for Hype
- **shot-mapper** — Builds the block map of a reference: shot list with times, block types, where each appears, captions with timing; produc
- **sound-designer** — Matches and builds the sound: music bed style/BPM, SFX on every visual event, voice level; synthesizes missing SFX with 
- **sound-power** — Powerful sound placement for a finished or nearly finished video (HyperFrames project or mp4). Reads the visual events a
- **style-librarian** — Saves a finished clone as a reusable style: ghost-editor recipe (README with measured anatomy, SYSTEM.md, house.json, ca
- **type-checker** — Sub-agent of font-placer. Checks a rendered reel's caption placement frame by frame against the reference layout and the
- **type-layout-scout** — Sub-agent of font-placer. Measures a reference reel's caption layout from frames (text block position relative to the fa
- **type-matcher** — Matches the reference typography: families, weights, sizes, tracking, line height, case, colours, glows; picks Google fo
- **type-placer** — Sub-agent of font-placer. Changes the caption positions, sizes, line gaps and layering in a reel project (HyperFrames bu
- **type-writer** — Sub-agent of font-placer. Writes the on-screen caption script of a new reel the way the reference writes it: which spoke

## Скиллдер / Skills

### Өз скиллдері / Original skills

- **advice-3d-reel** — Plans and assembles short vertical advice and life-lesson reels with stylised 3D animated characters for Instagram, TikT
- **ana-asy-style** — Edits a vertical 1080x1920 Kazakh podcast reel in the "Ана асы" style (after the «культурный» reel DI5wlmuOw20): black c
- **aspan-fx** — The user's own video editor Aspan FX (local web app, port 8799). Use it for every video editing task the user gives (tal
- **aspan-pro** — Aspan FX pro mode for illustrated poem / song / lyric reels made of stills - per-pixel depth (2.5D) parallax from a dept
- **gemini-images** — Generates images with Gemini (Google's image-generator inside the Antigravity CLI, included in the user's Google plan) -
- **higgs-video-prompts** — Write video prompts for Higgsfield models (Kling 4.5 Preview, Happy Wan, Happy Wan Prime, Happy Horse,
- **lyric-edit** — Style rules for song and poem reels made from illustrations (lyric edit, poem edit, text edit, «өлең рилс», «әнге монтаж
- **montage-lessons** — The user's editing rulebook, learned 2026-11-22 from 6 YouTube lessons (Старый Спорт x2, REDCLOUD, Welkole, kaye.creativ
- **montage-psychology** — Editing psychology playbook. Use before planning any reel, ad, promo, product reveal or keynote-style video, and wheneve
- **music-fit** — Background music playbook. Use when a video (HyperFrames project or mp4) needs a music bed that truly suits the picture,
- **polaroid-style** — Edits a vertical 1080x1920 talking-head reel in the user's "Polaroid" style (after reference reel DgaYFp0tHBt, used for 
- **reel-cloner** — Clone a reference reel's editing style 1:1 (not "similar"): measure every block frame by frame, rebuild each block as a 
- **reel-studio** — The user's reel studio of 14 specialist agents (~50-70 running in parallel on a big job). Use whenever the user sends a 
- **reels-95k-rules** — Data-backed rules for what makes Instagram Reels go viral, from Mikhail Timochko's study of 95,000 Reels by 101 top expe
- **soqyr-jigit-style** — Edits a vertical 1080x1920 Kazakh podcast reel in the "Соқыр жігіт" style (after the Montage AI reel DfRh4w0SfAk): one h
- **sound-power** — Sound placement playbook for a "мощьный" keynote or trailer feel. Use when a finished or nearly finished video (HyperFra
- **style-apple-kinetic** — Apple-style Kinetic Word reel style (cloned 1:1 from alhtipu DcMCNwjEScT, "Apple blur word reveal" text-preset reel; sam
- **style-ayah-storyboard** — Illustrated Ayah Storyboard reel style (cloned 1:1 from quran_simplified_ Ddra0c-p4Aq, 43k likes). Three bands: dark hea
- **style-blueprint** — Blueprint Line-Art Story reel style (cloned 1:1 from @quranreview DfMg2YyzgTb, Qarun story). A royal-blue engineering sh
- **style-chalkboard** — Chalkboard Annotator reel style (cloned 1:1 from @arabic_101_official DXzsl6yumSq, 74k likes; same family as DWzd0a_Dq4j
- **style-countdown-quiz** — Countdown Picture Quiz Card reel style (cloned 1:1 from a 60k-like vocabulary reel, Ddte4Z8xGtz). Mint gradient, a flag,
- **style-dark-pill** — Dark Pill reel style (cloned 1:1 from Mikhail Timochko's «95 000 рилс» data video). Dark smoky misty background with slo
- **style-hype-type** — Hype Type reel style (cloned 1:1 from @ai.akshu Deb_h3dgvDM, 51k views). Loud kinetic typography, one word or one width-
- **style-icon-ladder** — Icon Ladder reel style (cloned 1:1 from a 412k/329k-view vocabulary reel). A flat dark plate with a column of flat icons
- **style-serif-diagram** — Dark Serif Diagram explainer reel style (cloned 1:1 from @eigenquest Dfnr84ERjTo, 29k likes, 3Blue1Brown-like). Pure bla
- **style-vocab-equation** — Vocab Equation reel style (cloned 1:1 from a 316k-view vocabulary reel, DcPk6-XOLLi). A square picture card above a whit
- **sultan-style** — Edits a 1440x1080 (4:3) Kazakh podcast reel in the "Сұлтан" style (after the «культурный» Ricky Bobby reel DY5f2f0sK_D):
- **uish-bolik-style** — Edits ONE vertical 1080x1920 Kazakh podcast reel from 3 short parts in the "3 бөлік" style (after the «культурный» reel 

### Серіктес скиллдер / Included third-party skills

- **ad-hook-analyzer** (MIT) — Score and force-rank the openings of candidate video ads - from a script, transcript, storyboard, shot list, or a descri
- **add-zooms** (see LICENSE) — Add emphasis motion to a flat talking-head video file — dramatic hard-cut punch-zooms on emphasised words + listicles, a
- **asking-with-evidence** (MIT) — The user asks a question about a video that was already watched or indexed — "what did they say about X", "what error co
- **audio-ducking** (MIT) — Duck a music bed under a voice track using Sonilo — automatically lowers the music wherever the voice speaks and lifts i
- **auto-dubbing** (MIT) — Dub a video into one or more other languages using Sonilo, translating and re-voicing the speech into a new video per la
- **caption-writer** (MIT) — Use to write platform-native social media captions (post copy) in the brand's voice — the
- **cinetic** (MIT) — Direct, build and render premium motion films from code - launch films, update films ("vX is out"), product and feature 
- **document-to-narration** (MIT) — Convert written documents to narrated video scripts with TTS audio and word-level timing. Use when preparing essays, blo
- **extracting-structure** (MIT) — The user wants structure pulled out of a watched video — "make chapters for this video", "where does the bug appear in t
- **fal-ai-media** (MIT) — Unified media generation via fal.ai MCP — image, video, and audio. Covers text-to-image (Nano Banana), text/image-to-vid
- **ghost-editor** (see LICENSE) — AI video editor for talking-head reels. Turns a raw phone recording of someone talking to camera (retakes, pauses, false
- **gsap-core** (MIT) — Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia
- **gsap-timeline** (MIT) — Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animatio
- **humanizer** (MIT) — Rewrite AI-sounding text so it reads like the writer without changing what it says.
- **hyperframes** (Apache-2.0) — Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films,
- **hyperframes-cli** (Apache-2.0) — HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and reco
- **hyperframes-registry** (Apache-2.0) — About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kin
- **learning-from-mistakes** (MIT) — The user corrected an answer about a video — "no, it actually says X", "that's the wrong timestamp", "you misread the er
- **media-use** (Apache-2.0) — Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and genera
- **motion-design** (MIT) — Applies motion design principles to create emotionally-driven, technically sound animations and transitions.
- **music** (MIT) — Generate music using ElevenLabs Music API. Use when creating instrumental tracks, songs with lyrics, background music, j
- **recovering-from-errors** (MIT) — A Watch Skill command failed, video download broke, ffmpeg or yt-dlp is missing, a provider returned an error, local vis
- **reels-script** (MIT) — Use to write an Instagram Reels script — a native, sound-off-first short-video script optimized
- **remotion-to-hyperframes** (Apache-2.0) — Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first
- **reverse-any-video** (Apache-2.0) — Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated 
- **sharing-results** (MIT) — The user wants to share or hand off what was found in a video — "send this analysis to my team", "make a page I can shar
- **slideshow** (Apache-2.0) — Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with spe
- **speech-to-text** (MIT) — Directs the agent to use faster-whisper as the high-accuracy speech-to-text / Voice-over transcription engine. Use when 
- **style-sampling** (Apache-2.0) — Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand 
- **svg-character-animation** (MIT) — Animate SVG character rigs with GSAP, CSS transforms, Remotion frame control, and HyperFrames-compatible browser preview
- **synthetic-screen-recording** (MIT) — Synthetic terminal-style screen recording guidance for Remotion `TerminalScene`.
- **text-to-music** (MIT) — Generate music from a text prompt using Sonilo — instrumental tracks, background beds, jingles, loops — when there is no
- **text-to-sfx** (MIT) — Generate a sound effect from a text description using Sonilo — a UI chime, a whoosh, an impact, ambience, a stylized cue
- **tonejs** (MIT) — Use when adding audio, sound design, music sequencing, or audio-reactive animation to a project. Use when syncing Tone.j
- **ugc-ad-scripts** (MIT) — Turn a product brief and target audience into UGC-style short-form video ad scripts a creator can film - hook, body, CTA
- **veo-3** (MIT) — Use to write great prompts for Google Veo (Veo 3.1) to generate or animate video for social media —
- **video-analysis** (MIT) — Analyze a video with Sonilo and get back a creative brief for its sound, derived from the footage itself — by default bo
- **video-editing** (MIT) — AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. Covers the full pipeline from
- **video-memory** (MIT) — The user asks about videos watched in the past or across sessions — "have we watched anything about X", "which video sho
- **video-shotcraft** (see LICENSE) — Create cinematic product videos from frontend projects or webpages with Remotion, real page captures, shot cards, the In
- **video-style-cloner** (MIT) — Style-cloning video director for AI agents. Give it a reference video (local
- **video-to-music** (MIT) — Score a video with original music using Sonilo — the model watches the cut and matches pacing, motion, and emotion, retu
- **video-to-sfx** (MIT) — Generate sound effects matched to a video using Sonilo — footsteps, impacts, ambience, foley — optionally scripted to sp
- **video-to-sound** (MIT) — Generate music AND sound effects for a video in a single balanced, single-charge call using Sonilo. Use instead of calli
- **video-use** (see LICENSE) — Edit any video by conversation. Transcribe, cut, color grade, generate overlay animations, burn subtitles — for talking 
- **watch** (MIT) — Watch a video (URL or local path). Downloads with yt-dlp, extracts auto-scaled frames with ffmpeg, pulls the transcript 
- **watching-videos** (MIT) — The user shared a video URL, a YouTube/TikTok/stream link, a local video file, a screen recording, a meeting recording, 
- **wjs-localizing-video** (see LICENSE) — Thin orchestrator for the end-to-end video localization pipeline. Routes to the four focused sub-skills — /wjs-transcrib

## Бұл пакетке кірмеген, бірақ пайдалы скиллдер / Optional external skills

Кей агенттер мына скиллдерді де атайды. Олардың лицензиясы жоқ болғандықтан мұнда салынбаған, бастапқы жерінен орнатыңыз:

- `ffmpeg` және бейне құралдары — https://github.com/digitalsamba/claude-code-video-toolkit
- `rea-video` — https://github.com/JuneYaooo/rea-video

Бұлар болмаса да агенттер жұмыс істейді: ffmpeg командаларын өздері жазады.

## Лицензия / License

Өз скиллдері мен агенттері: MIT, © 2026 ganiab2005-spec ([LICENSE](LICENSE)).
Басқа авторлардың скиллдері өз лицензиясымен келеді: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
