# Video prompts

## Models (first project, same prompt and clay, 15 s)

| model | settings | credits | cut timing vs clay | notes |
|---|---|---|---|---|
| **Seedance 2.0** (`seedance_2_0`) | mode `std`, 720p, 9:16, `generate_audio` false | 67.5 | **±0.04 s** | flattest, most caricatured; default. Video refs: max 3, **total ≤ 15 s** → clay only |
| Happy Wan (`happy_wan`) | mode `generate`, 720p, 9:16, `generate_audio` false | 30 | ±0.09 s | cheapest; slightly warmer shading, wide toothy grins; video refs up to 45 s total |
| MAGI-2 (`magi_2`) | 1080p only, 25 fps, `generate_audio` false | 37.5 | up to +0.78 s | good flat style, but cuts drift late and it re-composes shots |

Clay v2 test (3 travelling shots, smooth motion, text-only v7 sheets, same template): Seedance 2.0 kept both scene cuts
within ±0.03 s and reproduced the travelling one-shots (orbit down the stairs, low pass over the table, circling the lamp
and exiting through the glass with a window post as a natural wipe). Defect copied from the clay: ball-shaped clay hands
became giant fists (see `clay-previs.md`, Mannequins).

Petrov test (v1.2 template, blocky clay, Seedance 2.0 **fast** 720p, 37.5 credits for 15 s, native audio on): cuts within
±0.04 s, a continuous swivel move reproduced, real hands (no box fists: no limb was big in the clay foreground), both
characters kept one proportion system, and the single quoted line was spoken on time (13.0 s as written in the prompt) with
no narrator or music added. Fast mode is good enough for format tests.

**Dialogue by the video model.** Only the narrator is TTS. Leave a gap in the VO, write the line in the shot list with its
time and delivery (`at 13 seconds says calmly in a low voice: "It's a false alarm."`), set `generate_audio` true, add an
audio line (`Audio: siren, room hum and his one spoken line. No narrator, no music.`) and do not pass the VO as an audio
reference. In finishing, duck the video's audio under the narration and lay the VO on top.

Prompt-only (no clay) tests with Seedance 2.5, WAN 3.0 Prime, Gemini Omni Flash and Kling 4.0 never got the orbits right.

## References

- **Video**: the clay previs (`clay_ref.mp4`, silent, same length as the output).
- **Images**: one sheet per character first (image 1, 2 ...), then one background painting per location.
- **Audio**: the VO (so pacing follows the narration). Set `generate_audio` false; the VO is muxed afterwards.
- With Happy Wan / MAGI-2 you may add a short, *licensed* style clip as video 2 (never a frame or clip from another studio in
  published work).

## Template v1.3 — clay as a camera and staging plan (Seedance 2.0 fast)

```
Vertical 9:16, {SECONDS} seconds. Hand-drawn 2D cartoon animation in flat vector style: flat unshaded colours and thin
hand-drawn ink outlines, exactly the drawing style of the character sheets (images {n}) and the painted background (image {m}).

How to use the references:
The reference video is only a camera and staging plan. Take two things from it. First, the camera work: the camera path and
speed, the framing and shot size of each moment, the lens changes and the timing of every cut. Second, the cast of each shot:
one marker is one subject. Draw exactly the subjects that have a marker, in the same number, at the same places in the frame
and moving along the same paths, and nothing that has no marker: no additional {people, horses, vehicles, roads ...}.
The plan carries no information about how anything looks: its grey scenery and coloured stand-in dummies are position
markers, and none of their shape, colour or surface appears in the film. Everything visible is drawn new from the images:
the people from the character sheets (images {n}), {the props from image k}, the landscape from image {m}. Each person has
the anatomy, proportions, face, hands and clothing of their sheet, with rounded organic forms, soft cloth folds and
expressive acting.

Who the markers stand for:
- The {colour} marker is the position of {CHARACTER A}. {He/She} is drawn exactly as image {n}: {full appearance in positive,
  organic words: build, coat and how the cloth hangs, hat, mask, what the hands hold}.
- The {colour} marker is {CHARACTER B}, drawn as {which figure of which image}.
- Each {colour} marker {on wheels} is one {object} ... There are {N} in this shot, no more.
- {Every grey shape that matters, named as the real thing: "the big grey ball is a rounded, weathered granite boulder",
  "the grey mounds are leafy green manzanita bushes with twisting red branches", "the pale band is the one dirt road"}.

Motion: fluid, full hand-drawn animation; coats, cloth and hair move softly. The camera is bold and always moving.

Shots (camera and cast exactly as in the plan):
{t0-t1}s: {named camera move}. {Who is in the shot, how many, where}; {what they do, in acting terms}. {What stays empty}.
...
{If chained: "The video ends exactly on the given last frame." / "The video starts exactly on the given first frame: ..."}

Audio: {sounds}. {The one spoken line with its time, if any.} No narrator, no music. No text or subtitles.
```

Why each part is there (Black Bart, same clay and sheets, only the prompt changed; one generation per wording, so treat it
as strong evidence, not proof):
- **"camera and staging plan" + "position markers", never "the red figure IS Bart".** With the v1.2 wording ("block-out
  made of simple boxes", "the coral-red figure is BLACK BART", "the pale block on his head is a flour sack", "never boxes
  or blocky shapes") Seedance drew Bart as a box man in every close shot (cube head, slab arms). With v1.3 on the same
  blurred clay every shot came back as the sheet character with real hands and a wrinkled cloth sack.
- **No trigger words.** Do not write block, block-out, box, blocky, low-poly, facet or "3D-like" anywhere, not even in a
  ban ("never boxes" still plants the box). Say what things are, in organic words (rounded, sagging, soft folds, hangs).
- **Appearance is written out per character**, taken from the sheet: the model needs something to draw instead of the dummy.
- **The count rule ("one marker is one subject ... nothing that has no marker") is not optional.** The first v1.3 draft
  said only "take the camera work" and the model filled the scene from the text: "stagecoach after stagecoach" became two
  roads and four coaches where the clay had one road and two. With the count rule and explicit numbers ("two stagecoaches in
  this shot, no more", "the one dirt road behind the boulder", "the grass in front stays empty") the same 4 s shot matched
  the clay almost frame for frame (cut -0.03 s).
- Phrases that invite crowds ("X after X", "many", "a stream of") lose against a number. Write the number.
- Still blur the clay (`gblur=sigma=7`) and keep natural forms smooth in the clay (`clay-previs.md`).
- Known remainder: an unnamed clay object can still come through as itself (a brown stump cylinder entering a close-up
  became a floating brown box). Name every object that enters frame in a shot, or keep it out of that shot.
- **Name a marker as a real object that has the same silhouette; never by its geometry.** "The dark stick triangles are the
  charred frames of burnt tents" came back as clean geometric triangle frames, and an unnamed pale marker (smoke) came back
  as a translucent grey box. Rewritten as "a pair of rough, crooked, charred wooden poles lashed together at the top with
  burnt rope, tatters of scorched canvas hanging, in a patch of black ash and embers" and "soft wisps of grey smoke that
  curl up and fade", the same clay gave a believable burnt tent. Every marker that is visible in a shot needs a name.
- **Poses are words too.** A dummy sliding down a line with raised arms came back as a man hanging in front of a ladder with
  his arms up. Add "pose" to the list of things the plan does not carry and write the action the way a person really does
  it ("faces the ladder, both hands on its side ropes at shoulder height, stepping down rung by rung"); one person at a time.
- **One extras sheet per faction, and pass only the faction that is in the shot** (crop a combined sheet): the Greek
  soldiers disappeared from the Trojan crowd once only the Trojan crop was passed.
- A shot can come back shorter than planned even when the cut times are written (6.0 s planned, 3.9 s delivered). Regenerate
  that shot alone at its exact length (a clip with no cut in it cannot move its cut) and retime the rest in the edit
  (`setpts` per part, 1.05-1.6x; change speed at a cut or on a static camera).
- Timing inside a long segment can drift when the shot list is long (a gunshot planned at 11.8 s fired at 8.5 s in two
  different generations). Put the time in the shot line and, if it must hit a narration word, give that beat its own shot.

## Variant — clay + style clip (Happy Wan, MAGI-2)

Replace "The reference video is ..." with "VIDEO 1 is ..." and add after the colour paragraph:

```
VIDEO 2 is only a reference for the rendering: flat unshaded characters with thin ink outlines; take no story, shots or
characters from it.
```

and change "as in the block-out" to "as in video 1".

## After generation

- Run `assets/scripts/cut_check.py` against the clay cut times; > 0.3 s drift means re-generate or re-time.
- Check one frame per shot side by side with the clay (identity, prop contact, faces). Anything wrong that is also wrong in
  the clay must be fixed in the clay first.
- Talking shots: zoom on the jaw/beard over a few frames; the outline must stay still.

## Prompt-only lines that still help (when no clay is used)

```
ANIMATION STYLE: 3D-style character animation rendered as flat 2D cartoon: smooth, volumetric movement (heads and bodies turn
through space), flat colours and thin hand-drawn ink outlines, faces that keep their shape. CAMERA: long travelling shots inside
each scene: push in to close-ups, pull back, dolly across foreground objects to reveal the next character; cut only between
scenes and on sudden action.
```

Note: an earlier version of this skill asked for stiff, snapping cut-out motion; the user corrected it (the reference motion is
smooth 3D-like motion drawn flat). Do not ask for snapping puppet motion.
