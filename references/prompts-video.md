# Video prompts

## Current defaults

Use **Muse Video 2.0** (`muse_video_2_0`, generate) with **GPT Image 2.6** character and prop sheets and **Seedream 5.5** backgrounds. Start with 9:16, 720p, one approved silent clay clip and numbered images. Follow `duration.md`. Write only the generation duration from the approved clip in each prompt. A 15 s example does not set the limit. Keep totals and cap outside the copied text. Match the approved segment length and check current model limits and quote. Keep the narration separate for the final mix. Characters speak by default ([dialogue.md](dialogue.md)): every line of `dialogue` goes into its clip's prompt word for word, and native audio stays on. `build_sheet.py` stops when a line is missing. Seedance 2.0 Fast is an alternative when requested. The following older tests are historical comparisons.

## Historical comparison (15 s, visual tests only)

The audio-off settings and prices below belong to older tests. Check current quotes only in connected mode, and request native sound for the present workflow.

| model | settings | credits | cut timing vs clay | notes |
|---|---|---|---|---|
| **Seedance 2.0** (`seedance_2_0`) | mode `std`, 720p, 9:16, `generate_audio` false | 67.5 | **±0.04 s** | flattest, most stylised in this earlier test. Video refs: max 3, **total ≤ 15 s** → clay only |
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

For current dialogue generation use [dialogue.md](dialogue.md). See [LEGEND.md](../assets/clay-starter/LEGEND.md) for complete prompts with and without speech. The examples demonstrate the format. Use the actual plan for each new clip.

## References

- **Video**: the correct silent `clay/clay_vN_ref.mp4` for this job, matching `generate_seconds` including any approved end hold.
- **Images**: lead sheets first, then relevant group lineups, recurring props and location paintings. Number only the attached images.
- **Audio**: use VO timing to plan the clay. Keep narration separate for assembly. Include only intentionally scripted speech or sounds in the generation prompt.
- With Happy Wan / MAGI-2 you may add a short, *licensed* style clip as video 2 (never a frame or clip from another studio in
  published work).

## V5 · camera and acting prompt

Fill the slots, remove unused image roles and number images in attachment order. Use clip-local seconds. Describe every visible marker by its real-world identity. Include group counts, seat order, hand contacts and the final framing. For another aspect ratio replace 9:16.

```
Vertical 9:16, {GENERATE_SECONDS} seconds. {ERA AND PLACE}. Flat 2D cartoon animation. Every character is a flat drawing: one opaque colour per area, thin hand-drawn ink lines, solid dark hair with a flat highlight shape. Copy the drawings from {CHARACTER IMAGES} exactly, with the nose as one ink line from every angle and the same cheek hatch strokes. Shadow on a character is a single solid shape in one darker tone with a crisp edge, and it stays fixed to the drawing while the camera moves. Use props from {PROP IMAGES} and locations from {BACKGROUND IMAGES}. The scenery is one continuous softly painted place that slides behind the characters with parallax. Light rays, haze and depth of field belong to the scenery only. Night, lamplight or sunset tints the whole figure evenly.

The reference video is a camera and staging plan only. Match its path, speed, framing, lens changes and exact cut times. Its surfaces and lighting are unfinished, so take no light, shadow or volume from it. One marker is one subject. Draw only marked subjects in the indicated numbers, places and paths. Redraw every figure as the flat drawing on its sheet, with simply drawn hands and clothes. Every visible hand is complete: a palm, four fingers and a thumb. Props and furniture take their real colours and materials from the image references. Marker colours identify positions only.

Restrained limited animation. Travel smoothly at full frame rate between poses. Settle on each speaker for the line. Keep skull, jaw, nose and hair silhouettes stable. Let pupils and brows lead each reaction. Keep the chin level, shoulders quiet and hands at their established contacts until the scripted action. Give one person at a time a clear gesture, then settle into the next pose. For action, turn and reach with smooth arcs. Keep the cheek strokes and ink lines attached to the face through turns. When a character speaks, only the mouth changes: it switches between a few simple flat drawn shapes, a closed line, a small oval and a wide open shape with a flat dark inside, large enough to read. The nose line, jaw and head outline stay still.

{COLOUR TO SUBJECT MAP, WITH IMAGE NUMBER AND APPEARANCE}
{START–END s, NAMED CAMERA MOVE, SUBJECT COUNT, ACTION, THEN HOLD}
{NEXT SHOT OR CONTINUATION WITH EXACT CUT TIMES}
Native audio: {ROOM TONE AND TIMED EFFECTS}. Each scripted line is spoken once in {LANGUAGE}.
{LOCAL START–END s}: {SPEAKER, APPEARANCE, POSITION} {DELIVERY AND VOICE}: “{EXACT LINE}”
Only the current speaker's mouth moves. Keep the jaw and head outline still and all other lips closed. No narrator, additional voices or music.
Clean picture without captions or overlays.
```

**Flat characters still speak.** Every film keeps its character lines ([dialogue.md](dialogue.md)). A flat face talks with its mouth shape alone, so give each line a medium close-up or closer, a front or three-quarter view and a mouth that is drawn open during the words. Leave the mouth sentence out only in a clip without a line.

**Flat figure, painted world.** Describe the place as one continuous location, not as separate pieces ("forest on the left, valley behind him"): in the V5 test that wording came back as two paintings joined by a hard vertical edge while the camera arced. Name the colour and material of each piece of furniture, or it keeps the plain marker colour.

Add one line entry per utterance. Identify the speaker and visible lip action in the matching shot. Write the spoken words only once, in either the shot or the audio section. Match the clay mouth beats. Do not say “silent acting” or “mouths closed” globally in a voiced clip. For narration-only intervals request quiet room tone, specific effects and closed mouths. For a clip that has no line of its own replace the dialogue section with ambience and effects only, no speech. Honour explicit silent requests. Keep VO separate. See `dialogue.md` for measurement and mixing.

Example native audio for the 15 s salon scene, with the shot plan from `dialogue.md`:

```
Quiet hotel room tone, chair creak at 6.7 s and soft paper rustle at 9.875 s. Generate only two English lines with subtle French accents.
4.40–5.25 s: the stout man in camel with a black moustache asks quietly in a doubtful bass, “An official?”
13.90–14.85 s: the buyer in green with a gold bow tie whispers in a distinct, startled mid register, “For scrap?”
Only the named speaker moves his lips during his line. Let each mouth settle closed before leaving the shot. No other voices, narration, music or lettering.
```

Example reaction in a 15 s shot: “At 6.0 s his pupils glance towards the phone while both palms rest on the desk. Hold until 6.9 s. Over 0.3 s his eyes drop to the receipt and the inner brows lift. Keep his chin level and hold to 9.5 s as the camera arcs left.”
For a different, non-speaking group shot, stagger reactions: “At 5.7 s the seated man in camel lifts one brow. At 6.6 s the man in blue glances sideways. The others hold their poses.”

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
- If timing drifts, inspect the cut and actual speech. Follow [dialogue.md](dialogue.md) and [long-form.md](long-form.md) for repairs. Protect lip sync and preserve the selected cap.

## Variant — clay + style clip (Happy Wan, MAGI-2)

Replace "The reference video is ..." with "VIDEO 1 is ..." and add after the colour paragraph:

```
VIDEO 2 is only a reference for the rendering: flat unshaded characters with thin ink outlines; take no story, shots or
characters from it.
```

Keep all shot and timing directions tied to video 1.

## After generation

- Run `assets/scripts/cut_check.py` against the clay cut times; review offsets above 0.3 s visually. Check for a fast pan or occlusion before editing.
- Check one frame per shot side by side with the clay (identity, prop contact, faces). Anything wrong that is also wrong in
  the clay must be fixed in the clay first.
- Talking shots: zoom on the jaw/beard over a few frames; the outline must stay still.

## Fallback direction only when the user explicitly requests a prompt without clay

```
Flat 2D cartoon animation. Every character is a flat drawing: one opaque colour per area, thin hand-drawn ink lines, solid dark hair with a flat highlight shape. Copy the drawings from the sheets exactly, with the nose as one ink line from every angle and the same cheek hatch strokes. Shadow on a character is a single solid shape in one darker tone with a crisp edge, and it stays fixed to the drawing while the camera moves. The scenery is one continuous softly painted place that slides behind the characters with parallax. Light rays, haze and depth of field belong to the scenery only. Night, lamplight or sunset tints the whole figure evenly. Restrained limited animation. Travel smoothly at full frame rate between poses. Settle on each speaker for the line. Keep skull, jaw, nose and hair silhouettes stable. Let pupils and brows lead each reaction. Keep the chin level, shoulders quiet and hands at their established contacts until the scripted action. Give one person at a time a clear gesture, then settle into the next pose. For action, turn and reach with smooth arcs. Keep the cheek strokes and ink lines attached to the face through turns. When a character speaks, only the mouth changes: it switches between a few simple flat drawn shapes, a closed line, a small oval and a wide open shape with a flat dark inside, large enough to read. The nose line, jaw and head outline stay still. Keep each camera move continuous through the reaction.
```
