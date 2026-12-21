# Lime Studio as a system

## Thesis
**A bright brand intro where the space wraps around the person.** A lime ribbon ties them to the studio, the key word
of each phrase stands huge behind their head, and the things they name (their work, their platforms, their tools)
appear around them as real objects.

## Invariants
1. White/cream studio plate, the person cut out (matte) so graphics can go behind them.
2. One accent: lime #B8D432. Ribbon lime -> white, glossy.
3. One giant Playfair Bold Italic lime word per phrase, BEHIND the head, with a small Inter Bold lime line above it.
4. The ribbon stays the whole reel; its ring is half behind, half in front of the person.
5. One designed full-screen page in the middle (circle portrait + arc text + search + cards).
6. Smear/whip transitions only; small camera shakes on the big words; a sound on every graphic.

## Slots (new every reel, catalog.json)
- S1 `hook`: the opener (reference: arc text around the head + ribbon drawing down).
- S2 `frame`: what sits behind the head (reference: 3 B-roll tiles; alternatives: a film strip, a browser window, a polaroid fan).
- S3 `prop`: objects around the person (reference: name card, 3D social icons, an editor timeline, an app row).
- S4 `scene`: the designed page (reference: circle portrait + search + profile cards; alternatives: a calendar, a chat, a pricing card).
- S5 `transition`: (reference: horizontal smear).

## House look
`house.json`: the lime, the two fonts and their jobs, the ribbon, the behind-the-head rule. The face stays as shot.

## Planning a reel
1. Mark one big word per phrase (the name, the brand, the field, the role) in the transcript.
2. Pick S1-S5 with `python3 $S/scripts/components.py plan --style lime-studio`.
3. Put every block on its word onset in `blocks.html`'s labels; check the face is never covered (face.json).
