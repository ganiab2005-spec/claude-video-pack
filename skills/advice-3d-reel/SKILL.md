---
name: advice-3d-reel
description: Plans and assembles short vertical advice and life-lesson reels with stylised 3D animated characters for Instagram, TikTok and Shorts. Writes the hook and dialogue in the user's language (Kazakh by default), a consistent character sheet, a numbered shot list with copy-ready prompts for an AI video tool such as Higgsfield, then cuts the finished clips together with voice and captions. Use this whenever the user wants a 3D or Pixar-style advice video, a cartoon character teaching a lesson, "ақыл үйрету" or "өсиет" video, a mentor and student dialogue reel, or says "make a video like this 3D reel", even if they do not name a tool.
---

# Advice reel with 3D characters

One lesson, one conflict, one takeaway. The viewer stays for the question in the first seconds and shares the reel for the line at the end, so most of the value is in the script. The tool that draws the 3D only decides how it looks.

## What this skill does and does not do

Claude writes the plan and assembles the video. Real 3D character footage has to come from an AI video generator, and that step normally happens in the user's own account because it needs their sign-in and spends their credits. Say so at the start, then check whether a generation tool is actually available in this session. If it is, confirm the model and the cost before spending anything.

## Step 1: Ask only what is missing

The lesson, who it is for, the language, the length (default 30 to 45 seconds), and what the viewer should do at the end. If the user shows a reference reel, take its format and pacing. Invent new characters, script and branding rather than copying the original, since the reel should be recognisably theirs.

## Step 2: Write the script

Use this shape, because each part keeps the viewer for the next one:

1. **Hook, first 2 seconds:** a question or a claim the viewer already has an opinion on, spoken by the character who is wrong.
2. **Conflict:** the student pushes back with what most people believe.
3. **Turn:** the mentor gives one concrete fact, number or story, not a general truth.
4. **Takeaway:** one short line someone would send to a friend.
5. **Action:** one instruction only.

Keep lines under about 12 words so captions stay readable. Write numbers as words in the spoken text and as digits in the captions. Facts, quotes and verses must come from a source the user gave you; name where each came from, and flag anything you could not check. Religious quotations are for the author to verify before publishing.

## Step 3: Character sheet

Describe each character in one fixed paragraph: age, face, hair, clothes, colours, style. Paste that exact paragraph into every shot prompt, because video models drift when the wording changes between shots. Do not base characters on real people unless the user owns that likeness or has permission. For religious content, do not depict prophets or companions.

## Step 4: Shot list

Write `plan.json` next to the project using this shape, with one shot per line of dialogue and most shots between 2 and 5 seconds:

```json
{
  "shots": [
    {"clip": "clips/01.mp4", "seconds": 3.0, "caption": "Ұстаз, бұл рас па?", "key": ["рас"],
     "prompt": "full copy-ready prompt for this shot"}
  ]
}
```

Each prompt names the character paragraph, the action, the camera, the setting and the light, then ends with: 9:16, no text, no letters, no logos. Models garble lettering, especially Kazakh, so captions are added in the edit. Change the camera every shot and keep the setting and light the same.

Show the user the script and the prompts, then wait. Generation costs them credits, and a line is much cheaper to change now.

## Step 5: Generate

The user makes one clip per shot and saves them under the names in `plan.json`. Suggest generating shot 1 first to check the character before paying for the rest.

## Step 6: Voice

In order of quality: the user or friends reading the lines, a paid voice service, then a local voice. Warn that AI voices often mispronounce Kazakh sounds such as "һ". A sacred text read by a synthetic voice is a choice the author should make knowingly.

Save the voice as one file, `voice.wav`, timed to the shot lengths.

## Step 7: Assemble

```bash
python3 <skill-dir>/scripts/assemble.py plan.json voice.wav out.mp4 --preview
```

`--preview` makes a 720p file. Without it the script writes the 1080x1920 master. Add `--music bed.wav` for a quiet bed. Any shot whose clip is missing stops the script with its name, so nothing renders with a gap.

## Step 8: Check and hand over

Look at frames from the result, at least one per shot, before calling it done: captions must clear the face and the platform's lower buttons. Measure the loudness, then send the preview and wait for the user's OK before the master. Be plain about what you did not verify, in particular that you cannot hear the audio and cannot promise any view count. When real people, purchased footage or an AI voice are used in a sales video, remind the user to check permission and the tool's terms.
