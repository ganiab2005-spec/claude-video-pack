# f0QIKt9djqs: "How I Got 11M Views and 30K Subscribers in 3 Days With This AI Workflow" (kaye.creatives, 8:16, EN)

Source: YouTube auto-captions (en-orig) + frames every 5 s, plus full-res frames on the prompt screens and the hook. The auto-captions mishear tool names: "HeyGen" / "Hex Field" = **Higgsfield**, "Cedo / Cidden 2.0" = **Seedance 2.0**, "180" = 1080p, "go back to God" = back to Claude. The description confirms Higgsfield and Seedance 2.0 and links a Notion page with her prompts (not opened).

## Summary

Karima (kaye.creatives) explains how she made an Instagram reel ("Creating a portal to Fantasy World") that got about 11.9M views, 7.7M accounts reached and about 27.9K follows in 3 days. The format is simple: she films herself on a phone opening her real front door. An AI video-to-video model then puts a fantasy world behind the door when it swings open, and she steps through and runs into it. Everything before the door opens stays as the real footage. The workflow has 4 steps:
1. Film the real base clip on a phone.
2. Pick the world from Pinterest.
3. Describe the idea to Claude in plain speech and let Claude write the detailed scene-by-scene prompt and a negative prompt.
4. Generate in Higgsfield with Seedance 2.0 (video-to-video, 9:16, 15 s, 4K, sound effects on).

The craft is in the iteration. She generates one clip, watches it, tells Claude exactly what felt wrong (hair not moving, an unwanted zoom), regenerates, and only batches several variants once one version works. Her framing is that the idea is the creator's and AI is only the paintbrush. The real-to-impossible reveal, with zero VFX look ("strictly photorealistic, no glowing portal"), is what makes people believe it and share it.

## The workflow step by step

### 0. Proof first: the cold open (0:00-0:12)
- **What:** Before saying anything about method, she shows the result's Instagram Insights card on the left. The views counter animates up live: 954K, 3.0M, 5.1M, 7.2M, 9.3M, 11.36M, 11.88M. Follows climb 2,237, 7,119, 12,001, 16,883, 21,765, 26,647, 27,867. Average watch time 11 s. Interactions shown: comments 23.5K, reposts 54.0K, sends 116.5K, saves 121.7K, and the heart counter reads "112M" as drawn. On the right, a rounded card plays the raw door footage.
- **Why:** Numbers first means instant credibility. The raw clip next to the numbers creates the "how is THAT the source?" gap.
- **Note on the viral reel's stats:** saves (121.7K) and sends (116.5K) are far above comments (23.5K). This content gets shared and bookmarked to copy, which is exactly why a breakdown video works.

### 1. Film the real base footage (0:35-1:06)
- **What:** Pick up your phone. Record yourself opening a door and stepping out through it. The on-screen doodle shows 3 beats: "1) pick up your phone, 2) record yourself opening a door, 3) you stepping out of it."
- **How (seen in the frames):** A vertical phone shot on a tripod or propped phone, locked off, from inside the hallway behind her. She walks to her real apartment front door, turns and waves at the camera (a playful human beat), opens the door outward-facing away from the camera, and steps through. Normal indoor hallway light, but bright.
- **Why:** "We need a real video because we'll be generating video to video." The real person, real door, real hallway and real movement are what sell it as not-AI. Lighting must be enough that face and body are fully visible, because the model has to keep your identity and body exactly.

### 2. Find the world on Pinterest (1:06-1:38)
- **What:** Search Pinterest for "fantasy world" or "dreamcore world" and pick the single most magical image.
- **Her pick:** A surreal "folded world" image. A green valley with a village and a white manor, a tree-lined path, a river, and the same landscape mirrored upside down in the sky like Inception, with blue sky and clouds in between.
- **Why:** One strong reference image pins down the look. The model gets an exact target instead of an invented one. Choose the image with the most wonder: the reveal is the payoff of the whole reel.

### 3. Write the prompt with an AI chatbot (1:38-3:38)
- **What:** She never writes prompts herself. She uploads the MP4 and the Pinterest image to Claude (the UI shows Sonnet 5, Medium; ChatGPT or Gemini work too) and describes the idea in plain, spoken language.
- **Her exact message (seen on screen at 2:56):**
  > I've got a video of me opening a door in my house, plus a separate photo of a location — that photo should show up on the other side of the door. Don't change anything about the original video. Right when the door opens, show the location from the photo on the other side, like the door is a portal, and that's the moment I step through and start running around. Add a light breeze right as the door opens too, just enough to move my hair and clothes a bit, plus some soft sunlight coming through.
- **Claude's output, "Full text prompt (paste into the video generator)"**, as visible in the frames and lightly abridged where it scrolls:
  - Para 1, the lock: "A woman opens a door in a static, completely unchanged real-world interior scene. Her face, hair, outfit, and body movements remain exactly identical to the original footage up until the moment the door opens. The camera is completely static and locked throughout the entire shot — no panning, no zooming, no camera shake, no movement of any kind."
  - Para 2, the reveal: "As the door swings open, instead of revealing the original background, the doorway opens directly onto a photorealistic outdoor location: a wide green valley with a fairytale stone castle with tall Gothic spires perched on a distant hill, a winding river reflecting daylight, and misty mountains in the background. There are no fantasy visual effects of any kind — no glowing edges, no light flashes, no sparkles, no particle effects, no warping or distortion around the doorway. The transition must look like a completely ordinary door opening onto a real physical place, strictly photorealistic, as if the door were simply the entrance to that location."
  - Para 3, the atmosphere (partly blurred): "As the door opens, soft natural sunlight spills through the doorway, and a ... [gentle breeze moves her hair/clothes] ... like a mild real outdoor breeze, nothing exaggerated, no gust, no swirling, no stylized wind effect."
  - Para 4, the action: "The woman steps forward through the doorway onto the grass and begins to run freely and naturally across the field, relaxed and joyful, natural human running motion, consistent body proportions and identity."
  - Para 5, life in the world: "In the distance behind her, a horse grazes quietly on the grass, occasionally lifting its head and swishing its tail, moving slowly and naturally. A few birds fly slowly across the sky far in the background. The lighting on the woman matches the lighting of the outdoor environment exactly — natural daylight, soft realistic shadow beneath her feet, shadow direction consistent with the sun's position in the new scene."
  - Para 6, the style lock: "Overall style: strictly photorealistic documentary footage, no cinematic color-grading exaggeration, no stylized filters, no CGI look, no VFX artifacts, no morphing, no warping at the door frame edges. Everything outside the area beyond the open door, and everything before the door opens, remains pixel-identical to the original video. Camera remains completely static and locked — no zoom, no pan, no movement — throughout the entire shot."
  - **Negative prompt** (3:20): "glowing portal, magic effect, sparkles, particle effects, lens flare bloom, warped edges, morphing face, different face, altered identity, camera movement, camera shake, zoom, pan, altered clothing before door opens, altered hairstyle before door opens, cartoon style, illustration, CGI look, unnatural lighting mismatch, flickering, compositing artifacts, blurry edges, extra limbs, distorted horse anatomy, unnatural bird flight, oversaturated colors, low quality, watermark, text, logo".
- **The habit that matters (3:00-3:20):** Don't write "she walks through a door into a fantasy world." Go scene by scene in time order: door opens, location appears, she steps through. Say how the camera should behave. Talk to the chatbot in plain sentences, the way you normally talk, and let it expand that into the structured prompt.
- **Why this prompt works, as I read it:** It sets a timeline with a hard "before or after the door opens" split. It locks the camera, the identity and the pre-reveal pixels. It asks for *anti*-VFX realism, so there are no glowing portal clichés. It matches lighting and shadows between the subject and the new world. It adds small life details (a grazing horse, distant birds) so the world feels real rather than a backdrop.

### 4. Generate in Higgsfield with Seedance 2.0 (3:38-5:32)
- **Steps on screen:**
  1. Higgsfield, then Video in the top bar.
  2. Upload media: the original footage and the location image. Wait for the "eligibility check" ("Protected content is not allowed").
  3. Click each asset to attach it.
  4. Paste Claude's prompt into the Prompt box.
- **Settings shown:**
  - Sound effects toggle **On** ("these are the actual sound effects"): the model generates matching SFX.
  - Aspect **9:16** (options Auto/16:9/9:16/4:3/3:4/1:1/21:9).
  - Duration **15 s** (default was 8 s).
  - Quality **4K** (options 480p/720p/1080p/4K; "1080 works fine, but I always work with 4K").
  - Bitrate **High**.
  - Model **Seedance 2.0**.
- **Why Seedance 2.0:** She calls it the best current video model. It is strong on character emotion and camera movement, and it accepts full raw footage as input, which is what video-to-video needs ("add AI generations on top of raw footage").

### 5. Test one, fix, then batch (5:32-7:25)
- **Rule:** Don't batch (run several generations at once) right away. Generate **one**, watch it, and check the camera move and whether the character's actions feel right. Only then batch.
- **Her first result's problems (5:50-6:00):** Her hair didn't move naturally (no felt breeze from the other side), and the model added a slight zoom-in.
- **The fix:** Go back to Claude and correct it in plain words. Typed on screen: "No, what I need is: when she opens the door, there should be a breeze so that her hair sways, and the camera must be static, no zooms. I need it so that when she opens the door, a light breeze blows and there are sun rays, it needs to be really realistic." Claude returns a NEW PROMPT. Paste it into Higgsfield and generate again.
- **Batch:** Once she had "no more comments", she set the generation count to **4/4** (Seedance 2.0, 9:16, 4K, 15 s, High, sound on). Then she picked the best take from the grid.
- **Variations (7:35-7:42):** The same door shot with other worlds: a sunset field with lavender, a pink-cloud sky with floating islands, and on her IG grid a Disney-style castle with fireworks. One base clip can be reused across many worlds, so one shoot gives a series.

### 6. Posting / packaging (inferred from the IG grid at 7:50-8:05)
- The reel's cover shows her from behind walking into the world, with a small two-line title on top: "Creating a portal / to Fantasy World".
- Follow-ups reuse the same "portal / Seedance 2.0" series format on other subjects.
- The YouTube video itself puts the prompts in a Notion link in the description ("I'll attach the Notion guide") and asks for comments on which reel to break down next. That gives a lead magnet plus a topic-sourcing loop.

## How the video itself is edited (observed)

- **Format:** Horizontal 16:9, 24 fps, about 8 minutes. A seated talking head in a warm, dim, cosy room (practical lamps, bookshelves, a Spider-Man figure, a mic on a boom), a white shirt, and a soft shallow-depth cinematic look.
- **Hook, first 12 s:** A floating rounded Instagram Insights card with counters animating up, and a rounded vertical card of the raw door footage. Both are composited over the talking head while she says "This video got 11 million views, 30k followers, in 3 days." The payoff ("how I made it") lands at about 12 s.
- **Expectation-setting at 0:20-0:35:** "I'm not handing you a script to copy... I want to bring you into my creative space." Over this she cuts to a stylised anime-sky B-roll card.
- **Structure cards:** Each step opens with a full-screen B-roll card of dreamy Ghibli/anime-style landscapes (water, sky, forest), titled "STEP 2 (FINDING THE WORLD)" or "STEP 3 (WRITING THE PROMPT)" in a white serif with an italic subtitle. That is a 4-part spine announced at 0:35 ("Here's the whole shape of it. Four steps").
- **"Dictionary definition" cards** explain jargon in a playful way: "NEGATIVE PROMPT, noun [C]", "VIDEO-TO-VIDEO, noun", "BATCHING, verb", "AI, noun /ˈaːi/". Each has a typewriter-revealed quote and a handwritten "– Kaye :)" signature over an anime landscape. They fix definitions in memory and add personality.
- **Captions:** Bold white sans phrase-captions, 2-5 words, centred in the lower third, on every line.
- **Handwritten overlays:** When she "types" her prompt, the words appear in a white handwritten font beside her, line by line, synced to her voice, so the viewer can read the prompt. Small doodles: a phone and door drawings with handwritten step labels, and an arrow with "my first prompt".
- **Meme-style serif subtitles** for asides: "This is going to take a long time....", "Just a second more...", "Well, that's definitely it now", "Here we go again...", "Give her a second...". A cue like "???" or "ammm..." marks her pauses. These are self-aware jokes that cover dead time while she types.
- **Screen recordings:** The Claude chat and Higgsfield UI are shown full frame. Her face sits in a circular picture-in-picture bubble at the bottom right. Key words are highlighted (prompt text turns red as she reads it). The cursor is zoomed onto settings menus (aspect 9:16, 4K). There are quick zoom/whip transitions between UI and face, and fast motion-blurred transitions into the Higgsfield UI.
- **Brand logo pops:** A large Pinterest logo over her and a Claude logo tile pop in when each tool is named.
- **Result reveals:** The talking head is blurred in the background, with a centred rounded vertical card of the generated clip and handwritten "my" ... "result" flanking it. Comparisons are side-by-side cards (first vs fixed prompt, other styles).
- **Pacing:** About 54 hard scene changes were detected (median about 6 s), plus frequent punch-in jump cuts between a wide and a tighter talking-head framing. The fastest stretch is the Higgsfield UI walkthrough (3:40-5:30, a cut about every 3-6 s). There is a light music bed throughout (marked [music] in the captions). Breathing room: she lets the result play in full ("Let's watch this one more time").
- **Outro (7:43-8:16):** A one-line recap ("a real door, a real phone footage, a Pinterest image, and one conversation with Claude... 11 million people... had no idea it was that simple"), then the prompts link, then "tag me", then a "tell me which video to break down", then save/like/subscribe.

## How the viral reel itself is built (observed)

- Vertical 9:16, about 15 s, one continuous locked-off shot, no cuts.
- Beat 1: A real hallway, she walks to the door, turns back and gives a little wave or smile to the camera. This is a human, relatable, "real person" moment.
- Beat 2: She opens the door. Bright daylight and the surreal folded-world landscape appear in the doorway.
- Beat 3: She steps through onto the grass and runs or walks into the valley. The world fills the frame. The model's SFX add ambience.
- The realism lock ("no glowing portal, no sparkles") is the creative choice that drives the "wait, is this real?" rewatch. There is a small cover title: "Creating a portal to Fantasy World".
- Average watch time 11 s on a ~15 s clip, so most viewers stay to the reveal.

## Key ideas (paraphrased)

1. **Anchor AI in reality.** Start from real phone footage of yourself in a real place and transform only one part (what is behind the door). The real "before" is what makes the AI "after" believable and shareable.
2. **Let the chatbot write the prompt, but you direct it.** Speak the idea plainly, in time order, beat by beat, including camera behaviour and tiny physical details (breeze in the hair, sunlight). Ask for a negative prompt. Correct it in plain language after each test.
3. **Lock everything you don't want changed.** Use a static camera, identical face, clothes and hair before the reveal, pixel-identical outside the doorway, explicitly "no VFX look", and lighting and shadows matched to the new world. Over-specify what must stay the same.
4. **Test one, then batch.** One generation, critique the camera move and the motion, fix the prompt, and only then run 4 and pick the best. This saves credits and finds problems early.
5. **One concept becomes a series and a tutorial.** The same base shot gets new worlds for repeat posts. Then do a breakdown video that opens on the proof numbers, structures the method into 4 numbered steps, gives the prompts away as a link, and asks the audience what to break down next.
