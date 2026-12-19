# Clay colour legend: worked example v3 ("Grace Darling")

The legend of `index.html` (15 s, 9:16, 24 fps, 3 travelling shots). Write one like it for every project as
`clay/LEGEND.md` before building the clay, then turn it into the marker list of the video prompt.

Preview: `python serve.py` (port 8770 by default) and open `http://127.0.0.1:8770/` (`?t=3.5` holds on that second,
`?clean=1` hides the HUD). Export: `serve.py` receives frames via `POST /frame?i=N` (written to `frames/f_NNNN.png`),
then ffmpeg joins them into the silent clay MP4.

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

The figures are blocky low-poly stand-ins (cube heads, box limbs, no hand shapes). Their faces are only two eyes and a
mouth (no brows): they mark gaze direction and expression timing, and the head never changes shape. Characters and camera
move smoothly, eased, at the full 24 fps.

## Shots

| Time | Shot | Action | Camera |
|---|---|---|---|
| 0-5.7 s | A, living room | Grace (coral) walks down the spiral stairs (purple) and stops beside the chair of William (blue), who sits reading at the table (orange-brown, green book), then looks up and smiles at her | one-shot: ~45° orbit down the stairs with Grace, drops low across the table edge (table in the foreground), rises and pulls back into a two-shot |
| 5.7-10.9 s | B, lamp room | William tends the big lamp (gold) with Grace beside him, turns away from her, then points at the sky; Grace looks up with him | one-shot: starts close on William's hands at the lamp, pulls back to reveal Grace, swings around the lamp and slips out through a gap in the glass |
| 10.9-15 s | C, lamp room | Grace at the glass, slowly narrowing her eyes | close-up from outside the glass, slow push-in with a slight drift |

## Prompt mapping (template v1.3)

This follows `references/prompts-video.md` (template v1.3): the clay is only a **camera and staging plan**, its figures
and coloured objects are **position markers**, one marker is one subject, and every subject is described from its own
reference in organic words. References for this example: video = the blurred clay MP4 (see `references/clay-previs.md`);
images 1 `sheet_grace.png`, 2 `sheet_william.png`, 3 `bg_room.png`, 4 `bg_lamproom.png`; audio = the VO.

```
Vertical 9:16, 15 seconds. Hand-drawn 2D cartoon animation in flat vector style: flat unshaded colours and thin
hand-drawn ink outlines, exactly the drawing style of the character sheets (images 1 and 2) and the painted backgrounds
(images 3 and 4).

How to use the references:
The reference video is only a camera and staging plan. Take two things from it. First, the camera work: the camera path and
speed, the framing and shot size of each moment, the lens changes and the timing of every cut. Second, the cast of each shot:
one marker is one subject. Draw exactly the subjects that have a marker, in the same number, at the same places in the frame
and moving along the same paths, and nothing that has no marker: no additional people, furniture, lamps or windows.
The plan carries no information about how anything looks: its grey scenery and coloured stand-in dummies are position
markers, and none of their shape, colour, surface or pose appears in the film. Everything visible is drawn new from the
images: the people from the character sheets (images 1 and 2), the living room from image 3, the lamp room and its big
lamp from image 4. Each person has the anatomy, proportions, face, hands and clothing of their sheet, with rounded organic
forms, soft cloth folds and expressive acting.

Who the markers stand for:
- The coral marker is the position of GRACE. She is drawn exactly as image 1: a slim young woman, her hair pinned up in a
  soft bun, a woollen shawl around her shoulders and a long full skirt that sways as she walks.
- The blue marker is WILLIAM, drawn exactly as image 2: a broad-shouldered older lighthouse keeper with a full beard, a
  peaked sailor's cap and a heavy wool coat that hangs below his hips.
- The gold marker is the one big brass lighthouse lamp of image 4: a tall, rounded lantern of polished brass and glass on a
  heavy brass base in the middle of the lamp room.
- The purple marker is the one iron spiral staircase of image 3, winding up around a thin central pole, with a curving
  handrail.
- The orange-brown markers are one wooden table and two wooden chairs, no more. William sits on one of the chairs.
- The green marker is the one open book lying on the table.
- The teal marker is the one arched window set in the round stone wall of the living room.
- The grey shapes are the rooms themselves. In the living room: the curved whitewashed stone wall, the ceiling beams, the
  wall shelves with a telescope, a small wooden case, a coil of rope and a lantern, a small oil lamp and a cup on the
  table, a sea chest by the wall. In the lamp room: the iron frames of the tall windows around the lamp, the low wall and
  the railing, and the stormy grey sky and sea outside.

Motion: fluid, full hand-drawn animation; skirts, coats, shawls and hair move softly. The camera is bold and always moving.

Shots (camera and cast exactly as in the plan):
0-5.7s: one continuous move in the living room. The camera circles down the spiral staircase alongside Grace as she walks
down at a steady pace, steps off and crosses to stand beside William's chair; it drops low past the edge of the table (in
the foreground), then rises and pulls back into a two-shot. William sits reading the open book, looks up at Grace and
smiles; she smiles back. Two people in the shot, no one else.
5.7-10.9s: one continuous move in the lamp room. Close on William's hands tending the big lamp; the camera pulls back to
reveal Grace leaning in beside him, swings around the lamp and slips out through a gap in the window frames. William lowers
his hands, turns away from Grace, then raises his arm and points at the sky; Grace turns and looks up with him. Two people
in the shot, no one else.
10.9-15s: close-up of Grace through the glass from outside, slow push-in with a slight drift. She watches the sky and
slowly narrows her eyes. Only Grace in the shot.

Audio: wind against the glass, footsteps on the iron steps. No narrator, no music. No text or subtitles.
```

Rules this wording follows (details and test results in `references/prompts-video.md`):
- Call the clay a "camera and staging plan" and its figures "position markers". Never write "the coral figure is GRACE"
  or "follow every pose exactly": the model then copies the stand-in's shape and pose.
- Never write block, block-out, box, blocky, low-poly or "3D-like" anywhere in the prompt, not even in a ban.
- Describe each character in organic words taken from their own sheet (rounded forms, soft folds, how the cloth hangs).
- One marker is one subject: give numbers ("one table and two chairs, no more") instead of "many" or "X after X".
- Name every grey shape that is visible in a shot as the real thing it stands for.

## Clip check (required before export)

Video models copy clay mistakes: in an early test William's head sank into the big lamp, because in the clay it really
was 11 cm inside the lamp. Before every export, run `clay.clipReport()` in the browser console on the clay page. It tests
surface points of each character against the big lamp, the lamp-room glass wall, the table and chairs, the living-room
wall, the stair rail and centre pole, and the other character, on all 360 frames. It must return an empty list (no
interpenetration deeper than the 12 mm tolerance) before export. Typical fixes: move the figure back from the prop and bend
the elbows so the hands only touch it, put the two characters on different sides of a prop, raise a seated figure's hips
onto the seat.
