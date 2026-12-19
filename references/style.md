# The flatink look

Measured on reference frames at 1080×1920, 24 fps, and confirmed by user corrections during the first project.

## Characters

- **Skin is ONE flat colour** (peach, salmon, pink). No gradients, no shading, no highlights, no soft rim light.
- **Texture marks on the skin are part of the style**: sparse, thin, dark hand-drawn marks on top of the flat colour:
  - tiny dots and short tick strokes, small curved flicks, scattered lightly over forehead, cheeks, nose and chin;
  - short parallel diagonal hatch strokes (////) over each cheek blush;
  - a few fine crease lines under the eyes and beside the nose (more on older faces).
  Without these marks the faces look like clean vector art and lose the hand-made feel. The skin colour itself never changes.
- **Line work**: thin near-black outlines, about half the weight of a typical cartoon outline, slightly wobbly and uneven
  like ink traced by hand with a pen: subtle thickness changes, small wiggles on long curves, ends that thin out, the odd tiny
  gap where lines meet. Interior lines (nose, creases, folds) are thinner still. Smooth perfect vector curves look wrong.
- **Faces**: caricatured and graphic. Structure comes only from ink lines: the nose as one long line, cheekbone and crease
  lines. Eyebrows are flat shapes. Almond eyes with pale lavender-tinted whites and small black dot pupils. The mouth is one
  ink line or a simple flat shape. Flat pink-red blush on the cheeks (and sometimes the nose tip of older men).
- **Hair**: one solid flat shape with one or two flat highlight shapes in a lighter cool tone; never strand by strand.
- **Clothes**: flat colour, thin fold lines, flat printed or knit patterns; sometimes a few specks on large dark areas.
- **Proportions**: exaggerated caricature, simple bold silhouettes, minimal detail, limited saturated palette.
- **Lighting never paints the face**: dusk or lamp light only tints the whole figure slightly.

## Backgrounds

Painted more softly and atmospherically than the characters: god rays through haze, glowing lamps, bokeh, depth of field,
but simple shapes and low detail. The contrast — flat outlined figures over glowing painted rooms and landscapes — is the
signature of the look.

## Motion: 3D movement, drawn flat

**Correction (user, 2026-12-10): the motion is NOT stiff.** It moves fairly smoothly, like a 3D-animated figure rendered in a
flat 2D style: bodies turn through real 3D space (a head turns from front to profile with the volume of the face rotating),
walk, sit, reach and lean with smooth arcs, while every frame is drawn as flat colour with thin ink lines.

- Body and head motion: smooth, eased, volumetric — it is 3D motion (from the clay) with a 2D finish.
- Expressions can change quickly (a few frames) but the face is not pinned like a puppet; it turns with the head.
- **Faces keep their shape**: the head outline and jaw do not wobble or melt; when talking, the mouth shape changes and the
  jaw stays modest (no wide toothy grins on every syllable).
- Idle life: breathing, blinking, small weight shifts.
- Hands and props move freely (lids, rifles, pens, ropes).

## Camera: long travelling shots inside a scene

The camera almost never holds still, but it does **not** cut every two seconds. Measured on reference shorts:

- **Scenes** (one place and moment) last about **10-25 s** and are covered by 2-5 shots.
- **Average shot about 4-6 s** (median 3.6-4.9 s on two videos), against 1.8 s in our first 15 s test.
- **Signature travelling one-shots of 9-17 s**: the camera links subjects without cutting — push in to an extreme close-up,
  pull back to reveal the room, dolly low across a foreground object (a pile of coins, a table edge, a doorway) and rise on
  the next character's face. Use foreground objects as natural "wipes".
- **Quick cuts (1-2 s) only on action beats**: a punch, a door bursting open, a fall, a gunshot.
- Shot sizes vary inside one shot as the camera moves: wide → medium → close-up → extreme close-up → back out.
- Partial orbits at steady speed (about 45° in 2.6 s, 60° in 3.2 s); never a full 360°.
- Hard cuts between scenes; no dissolves.

## Captions

- Montserrat ExtraBold **size 90** (on 1080×1920), mustard yellow RGB(225,168,4) = ASS `&H0004A8E1`, black outline 4.5,
  drop shadow 3, centred at (540, 1535) ≈ 80 % of the frame height.
- Sentence-case words, **2-3 words per card**, grouped into natural phrases, each card starts on its first word's time, no fade.
- **Pop in**: `\fscx60\fscy60\t(0,90,\fscx112\fscy112)\t(90,160,\fscx100\fscy100)` (60 % → 112 % → 100 % in 160 ms).

## Narration

English VO, calm dry storyteller plus short acted dialogue lines in character voices (ElevenLabs via Higgsfield; the user
picks the voices). Write and approve the script and VO before generating any image; shot timing comes from the Whisper word
times. Script structure: `script.md`.
