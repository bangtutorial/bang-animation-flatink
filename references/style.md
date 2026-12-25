# The flatink look

Use the delivery ratio in the brief. The caption values below assume a 1080 × 1920 export at 24 fps.

## Characters · V5, flat with solid shadows

A character is a 2D drawing: shapes cut from coloured paper with ink lines on top. It never looks modelled, also when the camera moves around it.

- **Fill:** one opaque, even colour per area. Folds, cheekbones and creases are ink lines, not tones.
- **Shadow:** a solid shape in one darker tone with a crisp edge, at most one on the head and one on the body. No soft edge, no second tone, no rim light. It stays fixed to the drawing.
- **Nose:** one long ink line from every angle. Eyebrows are flat shapes, pupils small and black, the eye whites pale lavender.
- **Cheeks:** one flat blush patch with a few parallel hatch strokes, plus a few tiny ink dots and ticks on the skin.
- **Hair and dark cloth:** solid dark shapes with one or two flat highlight shapes.
- **Line:** thin, near-black, slightly wobbly, with tapered ends.
- **Body:** about seven heads tall, adjusted for age and build, with one proportion system per cast. Distinguish people by head shape, posture, costume and hair.
- **Light:** the time of day tints the whole figure evenly. It never paints a shadow on a face.
- **Speech:** the mouth switches between a few flat drawn shapes. Jaw, nose and head outline stay still.

Adapt complexion and eye colour to the character and keep the same base colour in every shot.

## Backgrounds

Painted more softly and atmospherically than the characters: god rays through haze, glowing lamps, bokeh, depth of field,
but simple shapes and low detail. The contrast — flat outlined figures over glowing painted rooms and landscapes — is the
signature of the look.

## Motion · Muse Video 2.0

Restrained limited animation. Travel smoothly at full frame rate between speaker holds. Keep skull, jaw, nose and hair silhouettes stable. Let pupils and brows lead each reaction. Keep the chin level, shoulders quiet and hands at their established contacts until the scripted action. Give one person at a time a clear gesture, then settle into the next pose. For action, turn and reach with smooth arcs. Keep the cheek strokes and ink lines attached to the face through turns.

Animate the camera at full frame rate. Hold a readable pose, make one purposeful move, then settle. Keep contact with the ground and props. For speech the mouth articulates while the jaw outline stays stable. Time reactions to narration beats.

## Camera: long travelling shots inside a scene

Scale the examples below to the selected cap. A 5 or 10 s job can have one shorter travelling move. Keep the story continuous across jobs.

The camera settles for dialogue and held reactions, but it does **not** cut every two seconds. Measured on reference shorts:

- **Scenes** (one place and moment) last about **10-25 s** and are covered by 2-5 shots.
- **Average shot about 4-6 s** (median 3.6-4.9 s on two videos), against 1.8 s in our first 15 s test.
- **Signature travelling one-shots of 9-17 s**: the camera links subjects without cutting — push in to an extreme close-up,
  pull back to reveal the room, dolly low across a foreground object (a pile of coins, a table edge, a doorway) and rise on
  the next character's face. Use foreground objects as natural "wipes".
- **Brief inserts (1–2 s)** serve a specific action or reaction, such as a door opening, a startled glance or a seal on an invitation.
- Shot sizes vary inside one shot as the camera moves: wide → medium → close-up → extreme close-up → back out.
- Partial orbits with controlled easing (about 45° in 2.6 s, 60° in 3.2 s); never a full 360°.
- Hard cuts between scenes; no dissolves.

## Captions

- Montserrat ExtraBold **size 90** (on 1080×1920), mustard yellow RGB(225,168,4) = ASS `&H0004A8E1`, black outline 4.5,
  drop shadow 3, centred at (540, 1535) ≈ 80 % of the frame height.
- Sentence-case words, **2-3 words per card**, grouped into natural phrases, each card starts on its first word's time, no fade.
- **Pop in**: `\fscx60\fscy60\t(0,90,\fscx112\fscy112)\t(90,160,\fscx100\fscy100)` (60 % → 112 % → 100 % in 160 ms).

Use white text for character speech and yellow for narration. Break cards at each change of speaker.

## Narration

Use the requested language, English by default. Start with a calm, dry storyteller. For narration use the audio file the user sends, from any TTS or their own recording. Generate it with a connector only when the user asks for that. Keep character lines separate. Every film has them unless the user asked for narration only. Request native speech for them and retain ambience and selected effects. Use [script.md](script.md) for writing and [dialogue.md](dialogue.md) for alignment. Standard and ElevenLabs v4 affect narrator copy only.
