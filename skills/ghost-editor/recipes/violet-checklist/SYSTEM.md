# Violet Checklist as a system

## Thesis
**What you say gets ticked off behind you.** The speaker sits inside a violet glass world; a checklist card behind
their head ticks each key word as it is spoken, the line is written huge under the chin with one italic word, and
abstract ideas leave the speaker for a page of glass nodes on a glowing line.

## Invariants
1. Deep violet ground (#170D2F-#1E1037), the speaker cut out, a glossy violet ribbon around them (half behind, half in front).
2. Lavender-white glass cards BEHIND the head; titles Inter + one Playfair Italic word.
3. Checklist rows appear and tick on the spoken words' onsets.
4. Captions: a cream pill for the lead-in phrase + a huge two-tier line (Inter + one Playfair Bold Italic word) under the chin.
5. Node scenes (glowing line + glass node cards + search pill typing) for abstract lines, at most 2 per 10 s.
6. Transitions: vertical light-streak smear, whip-smear, one RGB glitch; small shakes on the italic words.

## Slots (new every reel, catalog.json)
- S1 `frame`: the card behind the head (reference: checklist, stepper; alternatives: a calendar card, a notes card, a progress card).
- S2 `prop`: side icon buttons, spheres, dot-grid.
- S3 `scene`: the full page (reference: node cards on a glowing line; alternatives: a stacked notification list, a chat thread).
- S4 `hook`: the first second (reference: the card sliding in behind the head while the ribbon turns).
- S5 `transition`: (reference: vertical smear, RGB glitch).
- S6 `scene`: the B-roll moment (reference: a thumbnail grid with the ribbon over it).

## House look
`house.json`: violet ground, ribbon, glass cards, the two fonts and the pill. The face stays as shot.

## Planning a reel
1. In the transcript, mark per sentence: the lead-in (pill), the key word (italic), the 2-3 words to tick.
2. Decide which lines are abstract (-> node scene) and which are personal (-> speaker + checklist).
3. `python3 $S/scripts/components.py plan --style violet-checklist`, then re-time `blocks.html`'s labels.
