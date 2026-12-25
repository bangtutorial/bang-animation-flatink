# Flatink V5 · clay legend and video prompt examples

Use this file as a guide for each project's `clay/LEGEND.md`. The bundled [starter](index.html) runs Grace Darling. The Eiffel Tower example documents a separate production test. The clay rig is v3 and the drawing guidance is V5.

## How to adapt the legend

1. Read [duration](../../references/duration.md) and [dialogue](../../references/dialogue.md). Start with the master shot list and cast. Record colours, real subject names, contacts, entrances, exits, camera landings and voice windows. Each actor needs a distinct marker. Eyes, mouths and costume accents belong to that actor.
2. Use the locked plan for shot timing. The example clips happen to last 15 s at 24 fps. For a new job use its actual `generate_seconds`. Keep action and speech inside retained `seconds`. Repeat the last quiet frame for any approved padding. Never add a cut inside an unbroken move to fill the cap.
3. Keep three clocks straight. In the master clay use global seconds. In `chars(t)` and `cam(t)` use seconds since that shot began. In the video prompt use seconds since that clip began, continuing across internal cuts. Subtract the clip offset exactly once. Record master ranges and trim notes outside the copied prompt.
4. Render one silent, blurred clay MP4 per job and a separate sharp preview with VO and gaps. Inspect the contact sheet and collision report, then get preview approval. Only then write the final prompts. Attach the matching clay first and number only the images in the current job. Use GPT Image 2.6 sheets, Seedream 5.5 backgrounds and Muse Video 2.0 unless another model was selected.
5. Copy only the relevant prompt body. Match the actual ratio, duration, reference order, shot timings, spoken language and delivery. Keep narrator audio and ElevenLabs tags out of the video prompt. A silent camera guide can drive a film with native speech, ambience and effects.

## A · Grace Darling · action and reaction without speech

This is the format for a single clip without a line. The film around it still has character lines by default, as in example B.

From the starter directory run `python serve.py 8770` and open `http://127.0.0.1:8770/?t=3.5`. The 720 × 1280 starter has two rooms and three shots. Its `DIALOGUE` array is empty. The open mouth in the pointing gesture is a facial reaction.

| Clay colour | Hex in `index.html` (`M.` key) | Stands for | Reference image |
|---|---|---|---|
| Coral red (dark coral `#a94c40` for hair, bun, shawl, shoes) | `#e07a6a` (`grace`, `graceDk`) | GRACE | `sheet_grace.png` (image 1) |
| Blue (dark blue `#35609f` for cap, beard, trousers, shoes) | `#5b8fd6` (`will`, `willDk`) | WILLIAM | `sheet_william.png` (image 2) |
| Gold (dark gold `#b08f2c` for the base and rings) | `#e3c04f` (`lampBig`, `lampBase`) | the big brass lighthouse lamp in the lamp room | `bg_lamproom.png` (image 4) |
| Purple | `#9a7bd0` (`stairs`) | the iron spiral staircase (steps, centre pole, handrail) | `bg_room.png` (image 3) |
| Orange-brown | `#c88a4e` (`wood`) | the wooden table and its two chairs | `bg_room.png` (image 3) |
| Green | `#6fbf73` (`book`) | the open book on the table | `bg_room.png` (image 3) |
| Teal (dark teal `#2c6f72` for the glass) | `#4fb6b6` (`arch`, `archGlass`) | the arched window of the living room | `bg_room.png` (image 3) |
| Grey (several shades) | `set`, `setDark`, walls, `sky`, `sea` | the rooms themselves: walls, floor, ceiling beams, shelves and small props, the lamp-room window frames and railing, sky and sea outside | `bg_room.png` / `bg_lamproom.png` |
| Near-black | `#2a2a2e` (`ink`) | eyes and mouth on the figures (not a subject) | – |

| Clip time | Camera and action |
|---|---|
| 0–5.70 s | A. Follow Grace down the stairs in a partial orbit. Skim the table edge, rise into a two-shot. William looks up from the book. |
| 5.70–10.90 s | B. Pull back from William's hands. Swing past the lamp and travel through the gap in the window frames. He points and Grace follows his gaze. |
| 10.90–13.25 s | C. From outside, push towards Grace. Her eyes narrow, then glance sideways at 12.50 s. |
| 13.25–13.88 s | Accelerate into the reaction framing and settle. The field of view changes from 39° to 36°. |
| 13.88–15.00 s | Hold the camera and the facial silhouette until the cut. |

Shot C uses `beatCamera`. Its local arrival times are 0, 2.35 and 2.98 s, with `holdUntil: 4.1`. The last three rows describe one shot. The frame rate stays constant across the rush and hold.

### Copy-ready example A

```text
Vertical 9:16, 15 seconds. England, 1838. Flat 2D cartoon animation. Every character is a flat drawing: one opaque colour per area, thin hand-drawn ink lines, solid dark hair with a flat highlight shape. Copy the drawings from images 1 and 2 exactly, with the nose as one ink line from every angle and the same cheek hatch strokes. Shadow on a character is a single solid shape in one darker tone with a crisp edge, and it stays fixed to the drawing while the camera moves. Each painted room is one continuous place that slides behind the characters with parallax. Lamplight, haze and depth of field belong to the scenery only and tint the whole figure evenly.

Use the silent video only as a camera and staging plan. Match framing, path, lens changes, pace, holds and exact cuts. Its surfaces and lighting are unfinished, so take no light, shadow or volume from it. One marker is one subject. Draw only the marked subjects in their places, each redrawn as the flat drawing on its sheet. Move, then hold the pose. Let gaze lead reactions. Keep the jaw and nose line stable and resting hands in contact.

Coral marks Grace from image 1 with pinned hair, a wool shawl and long skirt. Blue marks William from image 2 with a beard, sailor's cap and heavy coat. In image 3, purple locates the iron stairs and handrail, orange-brown the wooden table and two chairs, green the open book and teal the arched window. Grey scenery follows the stone room, ceiling beams, shelves and furnishings. In image 4, gold marks one brass lighthouse lamp. The surrounding grey scenery is the window frames, railing, sea and storm sky.

0–5.70 s: orbit down the spiral stairs beside Grace. Drop low past the edge of the table. Rise into a two-shot as she stops by William's chair. He looks up from his book and they exchange small smiles.
5.70–10.90 s: cut to William's hands tending the lamp. Pull back to reveal Grace, swing around the lamp and slip between the window frames. William turns and points skyward. Grace looks up.
10.90–15.00 s: cut outside the glass to Grace alone. Push in as her eyes narrow. At 12.50 s she glances aside. At 13.25 s rush closer, settling by 13.88 s. Hold the composition and her expression to the end.

Native sound: footsteps on iron during the descent, soft room tone, wind against glass in the lamp room. No speech, narration, music, captions or overlays.
```

## B · The Man Who Sold the Eiffel Tower · Part 2 · two native voices

The salon test used a 15 s reference with a single internal cut. In the original 60 s edit this excerpt spans 15–30 s. The following times are local to the excerpt. For example, the first planned line starts at 19.40 s on that master. A different segmentation requires fresh local offsets.

**Attachment order** · silent salon clay, then image 1 Poisson, image 2 four dealers, image 3 invitation and payment props, image 4 hotel salon. The test was rendered with the earlier V4 drawing style; the prompt below keeps its tested staging, lines and times and uses the V5 drawing style. Only the invitation appears from the prop sheet. The host stays off camera and silent.

| Left to right in the wide shot | Colour in this test | Image and identity |
|---|---|---|
| 1 | Teal `#46b19d` | Image 2, fourth figure, dark sideburns and oxblood suit |
| 2 | Purple `#9360ce` | Image 2, first figure, silver hair, spectacles and plum suit |
| 3 | Coral `#e76c59` | Image 1, André Poisson, green suit and gold bow tie, second speaker |
| 4 | Ochre `#dac153` | Image 2, second figure, stout dealer in camel with black moustache and goatee, first speaker |
| 5 | Blue `#5599e7` | Image 2, third figure, ginger hair and slate blue suit |

The five pale yellow papers (`#ffe183`) with red seals (`#c53b32`) sit on the table. Brown (`#bd7843`) locates the furniture and the chandelier frame, with light tips (`#ffe3a6`). Grey and light trim locate the room and closed doors. The seal belongs to the invitation. Do not count it as a sixth invitation.

| Clip time | Direction |
|---|---|
| 0–4.25 s | Crane back from the chandelier to reveal five seated men. Push faster towards the dealer in camel. |
| 4.25–5.34 s | Hold position and lens. Only the dealer in camel speaks at 4.40–5.25 s. |
| 5.34–8.93 s | Pull out and truck left low over the table past Poisson. Chair creak at 6.70 s. Rush towards the older man's spectacles. |
| 8.93–9.875 s | Hold his squint. Keep his mouth closed. |
| 9.875–13.78 s | Hard cut at frame 237 (zero-based) to the bee seal. Paper rustle. Rise and arc into Poisson's face. His eyes glance sideways and return. |
| 13.78–15.00 s | Hold. Only Poisson speaks at 13.90–14.85 s, then closes his mouth. |

The second shot starts at 9.875 s. Its camera lands at shot-local 3.905 s while Poisson's line remains at clip-local 13.90 s. See [clay mouth beats](../../references/clay-previs.md#dialogue-blocking) for the syllable envelopes. In new projects use the planned cue list and the new cast's exact names.

### Copy-ready example B

```text
Vertical 9:16, 15 seconds. Paris, 1925. Generate synchronized native audio with exactly two English lines, each spoken once on camera at the indicated time. The silent reference video is a camera and staging plan for framing, timing and lip cues. Match the camera speed, path, lens changes, holds and single cut. One marker is one subject. Draw only the marked subjects in the same places from the supplied images.

Flat 2D cartoon animation. Every character is a flat drawing: one opaque colour per area, thin hand-drawn ink lines, solid dark hair with a flat highlight shape. Copy the drawings from images 1 and 2 exactly, with the nose as one ink line from every angle and the same cheek hatch strokes. Shadow on a character is a single solid shape in one darker tone with a crisp edge, and it stays fixed to the drawing while the camera moves. The salon is one continuous painted room that slides behind them with parallax, and its warm light tints every figure evenly. The eyes lead each reaction. Quiet shoulders, hands resting on the table. When a character speaks, only the mouth changes: it switches between a few simple flat drawn shapes, a closed line, a small oval and a wide open shape with a flat dark inside, large enough to read. The nose line, jaw and head outline stay still. Only the current speaker's mouth moves. Hold each pose while the camera travels.

Exactly five seated adult buyers. The host remains off camera and silent. Left to right: teal marks the man with sideburns in oxblood from image 2, purple the older man with silver hair and spectacles in plum, coral André Poisson from image 1 with chestnut curl, moustache, green suit and gold bow tie, ochre the stout man in camel with a black moustache and goatee, blue the ginger man in slate. The four supporting dealers follow image 2. Five pale yellow markers locate the ivory invitations with red bee seals from image 3. Brown marks the walnut table, chairs and chandelier frame in the painted salon of image 4. Grey locates the walls and closed doors.

0–4.25 s: crane back from the chandelier, reveal all five and accelerate towards the stout dealer in camel.
4.25–5.34 s: hold the close-up. At 4.40–5.25 s only the dealer in camel asks quietly in a doubtful bass with a subtle French accent, “An official?”
5.34–9.875 s: pull out, skim the invitations and truck left past Poisson. A chair creaks at 6.70 s. Rush close to the older man's eyes. At 8.93 s settle on his silent squint.
9.875–13.78 s: hard cut to the bee seal with a paper rustle. Rise and arc towards Poisson. He glances aside and back.
13.78–15.00 s: hold steady on Poisson in green. At 13.90–14.85 s only Poisson lifts his inner brows and whispers in a softer mid-register voice, startled, with a subtle French accent, “For scrap?” End with his mouth closed.

Quiet hotel ambience throughout. No other voices, external narrator, music, captions or lettering.
```

### Timing check from the salon test

Example B restates the tested direction with explicit hold boundaries. These timings describe the earlier render and its sync report. A new render needs its own measurements.

| Speaker | Planned | Measured raw speech | After linked picture/audio correction |
|---|---|---|---|
| Dealer in camel | 4.40–5.25 | 3.765–4.630 | 4.390–5.255 |
| Poisson | 13.90–14.85 | 13.524–14.380 | 13.899–14.755 |

Keep measured `source` and verified `actual` on a separate copy of the locked plan. Use [dialogue and mixing](../../references/dialogue.md) when a take misses a pause. Listen to the final mix. The VO must leave each character's words clear. The editor adds yellow VO captions and white dialogue captions.

## Before export

- Run `clay.clipReport()` on the whole master and fix all intersections beyond the 12 mm tolerance. Include each new prop, wall and actor in the checks. The bundled collision list only covers the lighthouse set.
- Inspect every shot, the frames around cuts, speaker holds and mouth peaks. For the starter, inspect `clay.sheet([0, 2.4, 5.65, 5.71, 8.3, 10.91, 12.6, 13.88, 14.95])`. Adapt sample times to the current film.
- Check the actual attachments against the marker list. Avoid geometry terms such as “block”, “box”, “blocky”, “low-poly” and “3D-like” in generation prompts. See [video prompts](../../references/prompts-video.md) for alternatives and [duration planning](../../references/duration.md) for per-job limits.
