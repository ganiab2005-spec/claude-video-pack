# Spotlight Glass as a system

Same method as recipes/clean-os/SYSTEM.md section 5: invariants and the house look make it Spotlight Glass, slots follow
the content, catalog.json records what each reel used.

## Thesis
**One belief flips in front of you.** A person sits still in a pool of light; a glass phone frames them like an app;
three fonts state the old belief; a click turns the phone into an app icon and ONE word swaps to the new belief; a
black card asks the viewer a question; the person comes back with the promise in yellow. It reads with the sound off
in under 8 seconds.

## Invariants (never change: this is the style)
1. Dark plate (#020202 surroundings, a top spotlight, a floor pool), the person still and centred in the lower half.
2. One accent, #FCFC3B; everything else white. The script word, every full stop and the CTA word are yellow.
3. The three-tier lockup: small Inter line, yellow script verb + small word, one huge Inter Tight ExtraBold word with a
   yellow full stop. Never two big words at once.
4. The swap: the big word changes in place (same size, same position) on the contrast word, together with a UI morph.
5. A full black question card in the middle (1-1.5 s) with one gradient + glow word.
6. The promise lockup at the end over the person.
7. Everything enters from blur (0.15-0.25 s). Cuts are whip / smear / focus pull. No dissolves, no plain slides.
8. Sound: a hit on every element (whoosh, pop, tick, click, ding, bass hit) over a music bed.

## Slots (new every reel, recorded in catalog.json)
- S1 `frame`: the UI that frames the person (reference: glass phone with an island). Alternatives: a glass browser
  window, a glass notification card, a glass search bar, a glass chat bubble.
- S2 `transition`: the morph on the swap (reference: phone -> app icon with a check). Alternatives: window -> toggle
  switching on, search bar -> result chip, card -> stamped badge.
- S3 `prop`: the decoration (reference: yellow + / x sparkles, white swooshes, a loader row, a cursor). Pick 2-3.
- S4 `emphasis`: the mark on the new belief (reference: hand-drawn yellow scribble ellipse). Alternatives: an underline
  swoosh, a yellow highlighter sweep, a circle stamp.
- S5 `scene`: the black card's device (reference: two rotating arc brackets). Alternatives: a ring that draws, a
  crosshair, four corner ticks.
- S6 `outro`: the CTA's prop (reference: three thought bubbles). Alternatives: a cursor clicking the word, a sparkle
  burst, a progress ring that completes.

## House look (fixed)
`house.json` holds it: the accent colour, the three fonts with their jobs, the dark plate, blur-in entrances, whip cuts.
The speaker's face stays as shot (no grade); only the surroundings may be darkened (vignette or a reel-wide spotlight
cutout). A new look element enters the house only when the user asks for it.

## Planning a reel
1. Find the contrast in the transcript: the OLD word, the NEW word, the question word, the promise word.
2. Put the labels of `blocks.html` on their onsets (old = first word of line 1; verb = the script word; swap = the NEW
   word; cut = the start of the question; cta = the start of the promise).
3. Choose S1-S6 with `python3 $S/scripts/components.py plan --style spotlight-glass` (avoid the last 7 reels' choices).
4. Check the face is never covered: the big word may touch the hair, never the eyes (face.json).
