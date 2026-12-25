# Thumbnail (9:16 Shorts, also works at 16:9)

Every short gets its own illustrated thumbnail, never a video frame. The layout is the same on every video, so the channel
page reads as one series. Pattern observed on the channel that inspired this style (see README credit); the recipe below
uses only our own sheets and text prompts.

Poster-only treatment: warm edge light, glow and title lettering belong to the thumbnail. Use the approved project sheet here. Generate original character sheets from text and keep animation faces flat, without this shading. Adapt the sample ratio to the requested delivery format.

## Layout rules

- **Close-up.** Head and shoulders, cropped at the chest; the face sits in the middle of the frame, shoulders run off both
  sides. Waist-up is already too far.
- **Title in the upper third, partly BEHIND the character.** The top of the head or hat overlaps the bottom 15-25 % of
  the big word. A title floating free in the sky looks pasted on.
- **Two lines, 2-4 words, capitals:** a small line, then a very large line almost as wide as the frame. Cream / white plus
  one accent colour taken from the scene (gold, dark red, pink, green). Soft shadow and faint glow, no thick outline
  (unlike in-video captions).
- **The thumbnail text is not the video title.** It is a hook that completes the title: a quoted line or a dry verdict,
  often with a full stop. Title "He Robbed 28 Stagecoaches And Got Caught By His Laundry" → thumbnail "HE SAID / PLEASE."
- **One expression, one story prop.** Eyes to the viewer; one object that carries the story (hat tip + shotgun, a pointed
  gun, gold sacks). Background simplified and blurred, light source behind the head (halo / rim light).
- **More polish than the video:** same outlines and flat colours as the sheets, plus soft gradient shading, rim light and
  glow. Two or three saturated hues, usually a warm / cool pair.

## Prompt (text rendered by the model) — reference image = the character sheet

```
Vertical 9:16 thumbnail poster for a short video. Flat 2D cartoon in the same drawing style as the character sheet
(image 1): thin, slightly wobbly hand-drawn black ink outlines, flat colours, small texture ticks and short hatching. With
poster polish: soft gradient shading on the figure, a strong warm rim light along {hat / hair, shoulders}, a gentle glow.

Composition: an extreme close-up portrait. {CHARACTER} fills the picture: only head and shoulders, cropped at the chest by
the bottom edge, centred; the shoulders run off both side edges. The head is huge and sits in the middle of the picture.
{Appearance exactly as on the sheet}. {Expression, eyes straight at the viewer}. {One gesture + one story prop}.

Title text, drawn as part of the picture in the upper third, two centred lines of heavy, bold, geometric sans-serif
capital letters:
Line 1, smaller, cream white: {SMALL LINE}
Line 2, very large, {accent colour}, almost as wide as the picture: {BIG LINE}
The letters are flat, with a soft dark drop shadow and a faint warm glow, and no outline. The title is BEHIND the
character: the top of {his hat / her hair} rises in front of the big word and hides the bottom edge of its middle letters.
Spell the words exactly as written{, with the full stop after ...}. No other text anywhere.

Background, simple and softly blurred: {sky / place}; the light source sits right behind the head and makes a halo; {one
tiny story element far behind the shoulder}. Saturated colours, {warm} against {cool}. No logo, no watermark, no frame.
```

## Models (same prompt and sheet, Black Bart, 2026-12-10; one image each)

| model | text | style | notes |
|---|---|---|---|
| GPT Image 2.6 (`gpt_image_2_6`, quality high, 2k) | correct, rounded heavy sans, bright yellow | closest to the flat sheet style; kept the sheet's smiling eye holes | most faithful to the sheet |
| Seedream 5.0 Pro (`seedream_v5_pro`, 2k) | correct, condensed poster font with gold gradient | smoother, more painted shading; eyes came out half-lidded, not smiling | good when a condensed title is wanted |
| **Seedream 5.5** (`seedream_5_5`, 2k) | correct, condensed, textured gold | most painterly, real eyes behind the holes, calmer colours | **default: the look the channel owner picked** |

All three spelled the title correctly and put the hat in front of the big word.

## Settings that were used

`seedream_5_5`, aspect ratio `9:16`, resolution `2k` (output 1536 x 2720), `image_references`: the character sheet first
(image 1), then optionally the background painting of the scene (image 2). One image per thumbnail. Check the spelling of
the title in the result before using it; resize to 1080 x 1920 for upload.

## Worked prompts (both gave a correct title on the first try, Seedream 5.5, 2026-12-10)

### Trojan Horse — "NOT A / SOUND." (image 1 = Odysseus sheet, image 2 = inside-the-horse background)

```
Vertical 9:16 thumbnail poster for a short video. Flat 2D cartoon in the same drawing style as the character sheet (image 1):
thin, slightly wobbly hand-drawn black ink outlines, flat colours, small texture ticks and short cheek hatching. With poster
polish: soft gradient shading on the figure, a strong warm rim light along his hair and shoulders, and a gentle glow.

Composition: an extreme close-up portrait. ODYSSEUS fills the picture: only his head and shoulders, cropped at the chest by
the bottom edge, centred; his shoulders run off both side edges. His head is huge and sits in the middle of the picture. He
is exactly as on the sheet (image 1): a compact, broad-shouldered Greek king with short dark curly hair, a short dark curly
beard, a long hooked nose, a bronze cuirass and a dark-red cloak. He stares straight at the viewer with wide, tense, warning
eyes, a bead of sweat on his temple, and presses one finger upright against his lips: shh.

Title text, drawn as part of the picture in the upper third, two centred lines of heavy, bold capital letters:
Line 1, smaller, cream white: NOT A
Line 2, very large, golden yellow, almost as wide as the picture: SOUND.
The letters are flat, with a soft dark drop shadow and a faint warm glow, and no outline. The title is BEHIND the character:
the top of his dark curly hair rises in front of the big word and hides the bottom edge of its middle letters, so his head
overlaps the text. Spell the words exactly as written, with the full stop after SOUND. No other text anywhere.

Background, simple and softly blurred: the dark, cramped inside of the hollow wooden horse from image 2, walls of rough
wooden planks; thin beams of warm golden daylight cut through the gaps between the planks with dust floating in them, and the
brightest beam sits right behind his head and makes a warm halo. Far behind his shoulders, two Greek soldiers in bronze
helmets with red crests sit frozen in the shadows. Saturated colours, warm gold light against deep brown and dark blue
shadow. No logo, no watermark, no frame.
```

Result: finger on the lips, wide eyes, sweat drop, two crested soldiers behind, light beams as a halo. The hair covers
only a thin strip of the big word; for a stronger overlap ask for the head a little higher ("the top of his hair reaches
one quarter from the top edge").

### Black Bart — "HE SAID / PLEASE." (image 1 = Black Bart sheet)

```
Vertical 9:16 thumbnail poster for a short video. Flat 2D cartoon in the same drawing style as the character sheet (image 1):
thin, slightly wobbly hand-drawn black ink outlines, flat colours, small texture ticks and short hatching. With poster polish:
soft gradient shading on the figure, a strong warm rim light along his hat, shoulders and coat, and a gentle glow.

Composition: an extreme close-up portrait. BLACK BART fills the picture: only his head and shoulders, cropped at the chest by
the bottom edge, centred; his shoulders run off both side edges. His head is huge and sits in the middle of the picture. He
is exactly as on the sheet: a gentleman bandit with a soft, wrinkled flour sack pulled over his head, two cut eye holes
showing kind, smiling eyes that look straight at the viewer, a round black derby hat on top, a cream linen duster coat with a
wide collar over a dark vest and tie. One hand comes up at the side and politely pinches the brim of the derby with two
fingers. The twin barrels of a shotgun resting on his other shoulder rise beside his head.

Title text, drawn as part of the picture in the upper third, two centred lines of heavy, bold, geometric sans-serif capital
letters:
Line 1, smaller, cream white: HE SAID
Line 2, very large, golden yellow, almost as wide as the picture: PLEASE.
The letters are flat, with a soft dark drop shadow and a faint warm glow, and no outline. The title is BEHIND the character:
the top of his black derby hat rises in front of the big word and hides the bottom edge of its middle letters, so the hat
overlaps the text. Spell the words exactly as written, with the full stop after PLEASE. No other text anywhere.

Background, simple and softly blurred: evening sky, deep blue at the top fading to warm orange; the low sun sits right behind
his head and makes a warm halo; far behind his shoulder a tiny red-and-yellow stagecoach with horses on a dusty mountain
road, golden hills and dark pines. Saturated colours, warm orange and gold against deep blue. No logo, no watermark, no
frame.
```

### What each block of the prompt is for

- **Style line:** ties the drawing to the sheet, then allows poster polish (shading, rim light, glow).
- **Composition:** "extreme close-up", "head and shoulders only", "cropped at the chest", "shoulders run off both side
  edges", "head is huge". Without all of these the model backs off to a waist-up shot.
- **Character:** appearance copied from the sheet description, one expression aimed at the viewer, one gesture, one prop.
- **Title text:** the two lines written on their own lines with size and colour; "BEHIND the character" plus which part of
  the head covers the big word; "spell exactly as written"; "no other text anywhere".
- **Background:** one place, blurred, the light source behind the head, one small story element far back.

## Alternative: title added by code (editable text)

Generate the same picture with "no text" and a calm sky above the head, cut the character out (`remove_background`), then
`assets/scripts/make_thumb.py art.png cutout.png "SMALL" "BIG." out.png [overlap] [hex colour]` layers
art → shadow → title → cutout, and places the title from the detected top of the head. Use it when the words may change or
a model misspells them.
