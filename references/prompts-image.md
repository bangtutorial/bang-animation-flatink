# Image prompts

Model: **GPT Image 2.6** (`gpt_image_2_6`), aspect 16:9, quality `high`, resolution `2k` (about 0.75 credit per image).
**No reference images** for style (text only), so nothing from another studio enters the pipeline. In the first project the
text-only v7 template matched the target better than versions that used reference frames.

## Character sheet — template v7 (current)

Fill `{PROPORTIONS}`, `{CHARACTER}` and `{EXPRESSIONS}`; keep everything else verbatim.

**One proportion system per project (v7.1).** Choose `{PROPORTIONS}` once and paste the *same* line into every character's
sheet; all chibi or all proportional, never mixed. Without this line each sheet picks its own: in the Petrov test the colonel
came out about 7 heads tall and the young lieutenant ("short wiry, round face, big ears") came out chibi.

- Proportional (default, closest to the reference style):
  `Proportions: grown-up adult anatomy, about seven heads tall, the head only slightly oversized, long arms and legs,
  adult-sized hands and feet; the same proportion system for every character in the cast; never chibi, never child-like or
  toddler proportions.`
- Chibi (only if the whole cast is chibi):
  `Proportions: chibi, about three heads tall, a big round head, a small rounded body, short stubby arms and legs, small
  mitten-like hands; the same proportion system for every character in the cast.`

In `{CHARACTER}` avoid words that pull a single character toward child proportions under the proportional preset ("short
wiry", "round face", "tiny body"); write "a grown man of average height, slim and lanky" instead. After all sheets exist,
place their front views side by side at the same scale and check the head-to-body ratios match before any video.

```
Character reference sheet, flat 2D cartoon illustration in a mid-century modern TV animation style, solid flat colour fills only.
Line work: THIN near-black outlines, about half the weight of a typical cartoon outline, drawn by hand: every line is slightly
wobbly and uneven like ink traced with a pen on paper, with subtle variations in thickness, small wiggles along long curves, lines
that taper or thin out at their ends and occasionally leave tiny gaps where they meet. Interior lines (nose, creases, clothing folds)
are even thinner and a little jittery. No smooth perfect vector curves.
Skin is ONE single flat colour with no shading at all: no gradients, no shadows, no highlights.
Faces are caricatured and graphic: facial structure drawn with a few simple ink lines (the nose as one long line, cheekbone lines),
eyebrows as flat shapes, almond-shaped eyes with pale lavender-tinted whites and small black dot pupils, the mouth as one ink line or
a simple flat shape, a soft flat pink-red blush patch on each cheek.
Skin texture strokes: on top of the flat skin colour there are sparse hand-drawn ink texture marks: tiny dots, short tick strokes and
small curved flicks scattered lightly over the forehead, cheeks, nose and chin; short parallel diagonal hatch strokes drawn over each
cheek blush; a few fine thin crease lines under the eyes and beside the nose. The marks are thin, sparse and dark, the skin colour
itself stays flat.
Hair is one solid flat shape with one or two flat graphic highlight shapes in a lighter cool tone, no individual strands. Clothing is
flat colour with simple thin fold lines and flat printed or knit patterns.
{PROPORTIONS}
Exaggerated caricature features, simple bold silhouette, minimal detail, limited saturated palette. Plain flat light background.
NOT realistic, NOT painterly, no soft shading, no 3D rendering.
Character: {CHARACTER}
Layout: full-body front view, side view and back view in a row on the left; on the right four head close-ups with expressions:
{EXPRESSIONS}. Same character, same outfit and proportions in every view. No text, no labels, no lettering.
```

### Writing `{CHARACTER}`

Use shape and colour words, never realistic-skin words. Name, age, era, build, face shape, nose, eyes, hair as a shape,
costume as flat colours. Examples that worked:

- *GRACE, a 22-year-old English lighthouse keeper's daughter in 1838: slim tall figure, long oval face with a small pointed
  chin, flat peach skin with a soft pink blush on each cheek, small determined dark eyes with dot pupils, a simple line for the
  nose, dark-brown hair drawn as one solid shape tied low at the nape with two loose locks as simple shapes, a plain long
  dark-blue wool dress in flat colour, a cream knitted shawl crossed over the chest, sturdy brown boots.*
- *WILLIAM, Grace's father, a 52-year-old English lighthouse keeper in 1838, drawn as a strong caricature: broad square
  shoulders and barrel chest, long angular face with a big long nose drawn with one line, bushy grey eyebrows as flat shapes,
  small sharp eyes with dot pupils, a short thick grey beard and moustache drawn as one flat grey shape with a few ink lines,
  a few wrinkle lines on the forehead and beside the eyes, flat peach skin with a soft reddish blush on the cheeks and nose
  tip, a dark navy pea coat with brass buttons, a cream wool sweater with a flat knit pattern, a dark navy flat cap, dark
  trousers tucked into tall brown boots.*

`{EXPRESSIONS}`: four that the story needs, e.g. *worried, determined, exhausted, gentle smile* or *alarmed, determined,
straining with effort, warm proud smile*.

Avoid: "painterly shading", "rosy/pale skin", "freckles", "wet strands", "comic-book", "graphic novel", "detailed".

### Check before using a sheet

- Zoom into a face: thin wobbly lines, hatched blush, a few dots and ticks, lavender eye whites, flat skin.
- Same costume in all seven views; no text on the sheet.
- One sheet per character; regenerate rather than patching (patching an old sheet with references drifts the style).

### Version history (why the template reads as it does)

| version | change | result |
|---|---|---|
| v1 | "flat cel colours with soft painterly shading", "pale skin with rosy cheeks", "retro European comic-book" | rejected: shaded semi-realistic faces, freckles, strands |
| v2 | flat vector block + "no skin texture" + 3 style frames | right overall look, but no texture marks (the prompt forbade them) |
| v4 | brush-ink, very angular rewrite | rejected: "malah beda" — changed the whole style instead of adding texture |
| v5 | v2 minus "no skin texture" + texture paragraph | texture marks appear |
| v6 | text-only, no reference images | works, but lines too thick and too smooth |
| **v7** | v6 + thin, hand-wobbly line block | **approved** |

## Background painting

```
Background painting for a 2D animated film: {LOCATION}, {TIME AND WEATHER}. Simplified shapes with thin dark outlines, mostly
flat colour areas, soft atmospheric light only in the environment (god rays through haze, glowing lamps, depth of field),
saturated contrasting palette, low detail, empty scene with no people. Vertical 9:16 composition with room for characters in
the lower two thirds.
```

One painting per location that the clay uses (same layout as the clay set: where the window, door, stairs and table are).
Seedream 5.0 Pro or GPT Image 2.6 both work for backgrounds.

## Which image model for the assets (test 2026-12-10)

Sheets, prop sheets and backgrounds stay on **GPT Image 2.6** (`gpt_image_2_6`, quality high, 2k). The same text-only
prompts were run on Seedream 5.5 for one project: the hero sheet matched (about 7 heads) and the background was richer and
more painterly, but the group cast sheet came out short and big-headed (about 4.5 heads, a chibi look) although the prompt
carried the same `{PROPORTIONS}` line. It only matched after a second generation with the hero sheet passed as a reference.
One proportion system per cast is a hard rule, so the default does not change. Seedream 5.5 is the thumbnail model
(`thumbnail.md`). Whatever the model, line the front views up and compare head-to-body ratios before any video.
