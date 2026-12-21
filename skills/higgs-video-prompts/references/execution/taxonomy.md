# Execution atlas: label taxonomy and CSV schema (round 7, fixed)

Used for the user's own finished jobs and for public prompt→result pairs. One row per clip. A label says
what the frames show against what the prompt and setup asked. Labels come from frames (2 fps contact
sheet, 4 fps around contact when needed) plus two measured numbers; nobody here can watch video, so
speed and audio labels are the weakest columns.

## Failure labels (each 1 = seen, 0 = not seen, NA = cannot apply or cannot be judged from frames)

| code | column | 1 when | NA when |
|---|---|---|---|
| F1 | face_drift | a face or identity changes inside the clip, or differs from the start frame / reference | no face or character in frame |
| F2 | sheet_leak | a reference sheet, turnaround, grid, panel border or split layout shows in the clip | no reference image used |
| F3 | limbs_weapons | extra or missing limbs, fingers, weapons, heads; a duplicated or vanished character or prop | no body or prop |
| F4 | contact_morph | at a touch (blade on blade, hand on object, foot on ground, liquid, collision) the object melts, passes through, fuses or changes shape | prompt has no contact |
| F5 | events_dropped | at least one asked event is missing, merged or out of order (also fill events_asked / events_seen) | prompt asks no event |
| F6 | camera_ignored | the asked camera (locked, push-in, orbit, pan, angle, shot size) is not what the frames show | no camera asked |
| F7 | style_drift | the look moves off the asked style or the start frame (2D to 3D, palette, line, realism) | never |
| F8 | text_artifact | garbled lettering, subtitles, watermark-like marks, logos nobody asked for; or asked text drawn wrong | never |
| F9 | speed_wrong | slow motion or near-still where action was asked, a dead tail, or frantic motion where calm was asked | never |
| F10 | audio_issue | audio asked and stream missing or silent (mean volume under -50 dB); speech where none was asked cannot be judged | no audio stream expected |
| F11 | moderation_fail | the job ended as nsfw / blocked / failed | never |

`verdict`: keep (usable as asked), partial (one usable moment, or usable after trim / reframe), reject.
`fail_any` = 1 when verdict is not keep. `note`: one line, what went wrong and at which second.

## Setup and prompt traits

Filled by the labeller: `events_asked` (count of separate actions the prompt asks in order),
`events_seen`, `chars_asked` (moving characters), `contact_asked` (0/1), `camera_asked` (0/1),
`fast_asked` (0/1: fight, sprint, impact, burst), `face_visible_asked` (0/1), `genre` (anime-action,
anime-quiet, realistic-action, realistic-quiet, product, cartoon3d, other).

Filled by `tools/traits.py` from the prompt and setup: `model`, `mode` (t2v, i2v, flf = start+end,
ref = reference images, v2v, mc = motion control), `duration`, `resolution`, `draft`, `n_refs`, `words`,
`camera_words`, `fx_words` (impact frame, smear, speed lines, shake, slow motion, flash), `neg_words`
(no, never, without, don't, avoid), `timecodes` (0/1), `style_tail` (0/1: "keep the exact style" kind of
sentence), `sound_line` (0/1), `ref_tokens` (image_1, @image, "from image").

Measured by `tools/sheet.py`: `motion` (mean luma difference between frames sampled at 4 fps, 0-255;
under about 2 is near-still), `audio_db` (mean volume, or none), `w`, `h`, `secs`.

## CSV header (labels file, one per labeller)

id,source,events_asked,events_seen,chars_asked,contact_asked,camera_asked,fast_asked,face_visible_asked,genre,face_drift,sheet_leak,limbs_weapons,contact_morph,events_dropped,camera_ignored,style_drift,text_artifact,speed_wrong,audio_issue,moderation_fail,verdict,note

`note` is quoted when it has a comma. No other text in the file.
