# Image prompts

**Seedream 5.5** (`seedream_5_5`), 2K. Use 16:9 for turnarounds, group lineups and props. Use the delivery ratio for backgrounds (9:16 for Shorts). Follow `thumbnail.md` for posters. Honour an explicit model choice. Check current prices before a paid job.

## V4 · character design

Start from text alone. Use one sheet per lead and one lineup per group. Do not upload frames from another studio. The two templates below use the same ink treatment. Adjust the base complexion, hair and period clothing to the brief. Keep those choices consistent throughout the cast. Use age-appropriate proportions for children.

## Lead turnaround · V4

Fill the era, a concise physical description including clothing and distinctive features, and four story-specific expressions. Keep facial hair and accessories consistent where present.

```
Original character turnaround for a hand-inked 2D animated historical short, {ERA AND PLACE}. Contemporary graphic animation drawing, clear silhouettes and vivid, solid cel colours on plain warm white. Fine black ink contours with slight pressure changes, uneven tapered ends and occasional open joins. Confident sparse interior lines.

{CHARACTER} Natural adult anatomy, seven heads tall. Modest chin, one economical nose line. Hair in flat shapes with a few dry-brush streaks. Sparse fold lines.

Facial surface: flat warm salmon-peach skin. Across the upper cheeks and bridge of the nose, a faint broken veil of tiny rusty coral speckles, densest below the eyes, fading unevenly into clean skin. Over each patch draw just two or three longer hairline diagonal ink slashes with varied spacing. Keep the jaw clean. Almond eyes with pale grey whites, round dark brown irises and black pupils. Three tiny downward ticks below each lower lid. Brows built from short individual oblique strokes. Matte flat colour across forehead and jaw. Keep the rest of the page clean and grain-free.

Wide 16:9. Left half: standing front, side and back at equal scale, feet visible. Right half: four large head portraits in a 2 by 2 grid, {FOUR EXPRESSIONS}. Keep the same face shape, costume and hairstyle. No text or props.
```

## Group lineup · V4

Give each person a unique silhouette, outfit colour and hair cue. Repeat the count in the layout. List each person once. Record their sheet order separately from their positions in the scene.

```
Original character lineup for a hand-inked 2D animated historical short, {ERA AND PLACE}. Contemporary graphic animation drawing, clear silhouettes and vivid, solid cel colours on plain warm white. Fine black ink contours with slight pressure changes, uneven tapered ends and occasional open joins. Confident sparse interior lines.

Exactly {COUNT} people, left to right.
{NUMBERED CAST}
Natural adult anatomy, seven heads tall. Modest chins, one economical nose line. Hair in flat shapes with sparse dry-brush streaks. Minimal fold lines.

Facial surface: flat warm salmon-peach skin. Across the upper cheeks and bridge of the nose, a faint broken veil of tiny rusty coral speckles, densest below the eyes, fading unevenly into clean skin. Over each patch draw just two or three longer hairline diagonal ink slashes with varied spacing. Keep the jaw clean. Almond eyes with pale grey whites, round dark brown irises and black pupils. Three tiny downward ticks below each lower lid. Brows built from short individual oblique strokes. Matte flat colour across forehead and jaw. Keep the rest of the page clean and grain-free.

Wide 16:9. One row of {COUNT} full-body front views at the same scale, shoes on one baseline. Fill the height, leave gaps between silhouettes. Relaxed arms, hands visible. Restrained attentive faces, chins level. No text or props.
```

## Sheet review

- Compare front views at the same scale. Aim for believable adult bodies around seven heads tall. Avoid oversized ears, chins and noses.
- Inspect at portrait and phone size. Look for a few irregular cheek strokes over faint speckles, clear eyelids, small under-eye ticks and a clean jaw. Reduce dense marks, bright red cheeks or heavy contour lines.
- Match the lead and extras for light, line weight, skin palette and proportions. Check costume, face shape and expression consistency in every view.
- If a sheet fails, correct its text prompt and follow the generation approval rules before regenerating. Preserve the approved sheets for the video stage.

## Background painting

```
Background painting for a 2D animated film: {LOCATION}, {TIME AND WEATHER}. Keep the planned camera sight lines, furniture placement and foreground clearance. Simplified shapes with thin dark outlines, mostly
flat colour areas, soft atmospheric light only in the environment (god rays through haze, glowing lamps, depth of field),
saturated contrasting palette, low detail, empty scene with no people. Vertical 9:16 composition with room for characters in
the lower two thirds.
```

Plan openings, furniture and hero objects from the location brief. Match the clay to the approved painting. Keep poster lighting out of the character sheets and animation.

## Prop sheet

```
Prop reference sheet for a flat hand-inked 2D animated short. {ERA AND OBJECT}. Keep the silhouette, scale, flat colour palette and key identifying details identical across front, side and three-quarter views. Fine tapered dark ink contours and sparse interior marks. Plain warm white page, no people or lettering.
```

## Legacy experiments (separate from the current V4 prompt)

| version | change | result |
|---|---|---|
| v1 | "flat cel colours with soft painterly shading", "pale skin with rosy cheeks", "retro European comic-book" | rejected: shaded semi-realistic faces, freckles, strands |
| v2 | flat vector block + "no skin texture" + 3 style frames | right overall look, but no texture marks (the prompt forbade them) |
| Legacy v4 | brush-ink, very angular rewrite | rejected: "malah beda" — changed the whole style instead of adding texture |
| v5 | v2 minus "no skin texture" + texture paragraph | texture marks appear |
| v6 | text-only, no reference images | works, but lines too thick and too smooth |
| **v7** | v6 + thin, hand-wobbly line block | previous |
