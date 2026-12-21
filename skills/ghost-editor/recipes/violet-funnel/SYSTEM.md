# Violet Funnel as a system

## Thesis
**A process built behind the expert, step by step, ending on a click.** The speaker sits inside a violet planet ring;
the thing they explain is assembled on a glass card behind their head; the steps get their own page of numbered cards
climbing a glowing line; the reel ends with a cursor clicking the action button.

## Invariants
1. Deep violet ground, the speaker cut out, a wide flat glossy violet ring around them (half behind, half in front), glossy spheres.
2. A topic card behind the head (Inter + one Playfair Italic word) whose body FILLS with the explained thing.
3. Captions: cream pill (lead-in, slight tilt) + huge two-tier line + a thin line drawn under it.
4. Numbered «01/02/03» glass cards stacking up one glowing line on a full violet page.
5. The last beat is an action button clicked by a cursor, with concentric rings.
6. Transitions: light-leak blur, focus pull; small shakes on the italic words.

## Slots (new every reel, catalog.json)
- S1 `frame`: the topic card's content (reference: funnel layers; alternatives: a bar chart, a pipeline, a pyramid, a timeline).
- S2 `prop`: the side device (reference: node rail of user icons; alternatives: a progress ring, stacked avatars, a counter).
- S3 `scene`: the steps page (reference: 01/02/03 cards on a glowing line + search pill).
- S4 `emphasis`: under the caption (reference: thin line + timeline nodes with pill labels).
- S5 `outro`: the action (reference: «Convert →» button + cursor + rings; alternatives: a toggle, a «Book a call» card, a cart).
- S6 `transition`: (reference: violet light-leak blur, focus pull).

## House look
`house.json`: violet ground, ring, glass, cream pills, the two fonts. The face stays as shot.

## Planning a reel
1. In the transcript find: the topic (card title), the parts (layers/nodes), the steps (01/02/03), the action verb (button).
2. `python3 $S/scripts/components.py plan --style violet-funnel`, then re-time `blocks.html`'s labels.
3. Check the face is never covered (face.json); the steps page may cover the speaker (it is full screen).
