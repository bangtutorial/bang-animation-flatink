# Image prompts

| picture | model | size |
|---|---|---|
| character sheets, group lineups, props | **GPT Image 2.6** (`gpt_image_2_6`, quality high) | 2K, 16:9 |
| backgrounds | **Seedream 5.5** (`seedream_5_5`) | 2K, delivery ratio (9:16 for Shorts) |
| thumbnail | **Seedream 5.5**, see `thumbnail.md` | 2K, 9:16 |

Honour an explicit model choice. With the same V5 prompt Seedream 5.5 still shaded the side of the face, the eye sockets and the jaw, while GPT Image 2.6 kept every area flat (one sheet each, 2026-12-25). In connected mode check current prices before a paid job.

## V5 · flat characters, solid shadows

The characters must read as 2D drawings. Three things decide that: one even colour per area, shadow as a solid shape, and a nose that is one ink line. Words such as "natural anatomy", "cel colours", "soft light" or "real cloth" bring back modelled faces, so leave them out.

Start from text alone. Use one sheet per lead and one lineup per group. Do not upload frames from another studio. The two templates below use the same ink treatment. Name the skin tone in plain words for every person ("warm medium brown", "pale salmon"), and adjust hair and period clothing to the brief. Keep those choices consistent throughout the cast. Use age-appropriate proportions for children. Draw real people with dignity: simplified, never mocking.

## Lead turnaround · V5

Fill the era, a concise physical description including skin tone, clothing and distinctive features, and four story-specific expressions, one of them with the mouth open if the character speaks. Keep facial hair and accessories consistent where present.

```
Character turnaround for a flat 2D animated historical short, {ERA AND PLACE}. Flat graphic cartoon in a mid-century TV animation style, like shapes cut from coloured paper with ink lines drawn on top. Plain warm white page.

Fill: every area is one opaque, even colour from line to line, one colour for the skin and one for each garment. Ink lines alone describe the form. Shadow is a graphic shape: at most one on the head and one on the body, a single darker tone of the same colour with a crisp straight-cut edge, such as a wedge under the chin. Hair and black cloth are solid dark shapes with one or two flat pale blue-violet highlight shapes. Patterned cloth keeps one dominant colour with a small flat print only slightly lighter.

Line: thin near-black ink drawn by hand, slightly wobbly, with tapered ends and a few small open joins. Interior lines are thinner and few.

{CHARACTER, WITH SKIN TONE}. The body is seven heads tall with a simple bold silhouette.

Face: a graphic design, not a portrait. One clear head shape. The nose is a single long ink line that starts at the brow and ends in a small corner or hook. Eyebrows are flat tapered shapes. Almond eyes with pale lavender whites and small solid black pupils. The mouth is one ink line or one flat shape. Two or three thin lines are enough for cheekbones and creases. Each cheek carries one flat coral blush patch with four short parallel hatch strokes, all leaning the same way. A few tiny ink dots and ticks are scattered on the skin.

Wide 16:9. Left half: standing front, side and back at equal scale, arms hanging relaxed a little away from the body, both open hands empty with four fingers and a thumb each, feet visible. Right half: four large head portraits in a 2 by 2 grid, {FOUR EXPRESSIONS}. Every view is the same flat drawing with the same face shape, costume and hairstyle. No text or props.
```

## Group lineup · V5

Give each person a unique silhouette, outfit colour and hair cue. Repeat the count in the layout. List each person once. Record their sheet order separately from their positions in the scene.

```
Character lineup for a flat 2D animated historical short, {ERA AND PLACE}. Flat graphic cartoon in a mid-century TV animation style, like shapes cut from coloured paper with ink lines drawn on top. Plain warm white page.

Fill: every area is one opaque, even colour from line to line, one colour for the skin and one for each garment. Ink lines alone describe the form. Shadow is a graphic shape: at most one on the head and one on the body, a single darker tone of the same colour with a crisp straight-cut edge, such as a wedge under the chin. Hair and black cloth are solid dark shapes with one or two flat pale blue-violet highlight shapes. Patterned cloth keeps one dominant colour with a small flat print only slightly lighter.

Line: thin near-black ink drawn by hand, slightly wobbly, with tapered ends and a few small open joins. Interior lines are thinner and few.

Exactly {COUNT} people, left to right.
{NUMBERED CAST, WITH SKIN TONES}
Every body is seven heads tall with its own simple bold silhouette.

Faces: graphic designs, not portraits, each with its own clear head shape. The nose is a single long ink line that starts at the brow and ends in a small corner or hook. Eyebrows are flat tapered shapes. Almond eyes with pale lavender whites and small solid black pupils. The mouth is one ink line or one flat shape. Two or three thin lines are enough for cheekbones and creases. Each cheek carries one flat coral blush patch with four short parallel hatch strokes, all leaning the same way. A few tiny ink dots and ticks are scattered on the skin.

Wide 16:9. One row of {COUNT} full-body front views at the same scale, shoes on one baseline. Fill the height, leave gaps between silhouettes. Relaxed arms, hands visible. Attentive faces, chins level. No text or props.
```

## Sheet review

- **Flatness first.** Look at the largest head: the skin is one colour from line to line, with at most one shadow shape, and its edge is sharp. Shading on the side of the face, in the eye sockets, under the cheekbones or along folds means the sheet fails; the video model copies it.
- **Nose:** one ink line in the front and three-quarter heads. Nostrils, a bridge or a shaded tip mean the face has turned into a portrait.
- **Hands:** open hands with countable fingers in the front, side and back view. Hands on the hips, in pockets or behind the cloth leave the video model without a palm to copy.
- Cheek strokes are parallel, not crossed. Hair and dark cloth are solid shapes. Patterns stay quieter than the face.
- Compare front views at the same scale: about seven heads tall, one proportion system for the whole cast. Match line weight, palette and costume in every view, and the skin tone to the brief.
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
Prop reference sheet for a flat hand-inked 2D animated short. {ERA AND OBJECT}. Keep the silhouette, scale, flat colour palette and key identifying details identical across front, side and three-quarter views. One opaque, even colour per part, thin tapered dark ink contours and sparse interior marks; any shadow is one solid shape with a crisp edge. Plain warm white page, no people or lettering.
```

## Earlier prompts (separate from the current V5)

| version | change | result |
|---|---|---|
| v1 | "flat cel colours with soft painterly shading", "pale skin with rosy cheeks", "retro European comic-book" | rejected: shaded semi-realistic faces, freckles, strands |
| v2 | flat vector block + "no skin texture" + 3 style frames | right overall look, but no texture marks (the prompt forbade them) |
| Legacy v4 | brush-ink, very angular rewrite | rejected: "malah beda" — changed the whole style instead of adding texture |
| Legacy v5 | v2 minus "no skin texture" + texture paragraph | texture marks appear |
| v6 | text-only, no reference images | works, but lines too thick and too smooth |
| v7 | v6 + thin, hand-wobbly line block | flat and graphic; V5 goes back to its face |
| V4 | "natural adult anatomy", "solid cel colours", speckles instead of a blush patch, Seedream 5.5 | rejected: modelled cheeks, jaw and nose; the films looked 3D |
| **V5** | flat fill, one solid shadow shape, one-line nose, GPT Image 2.6 | current |
