# The flatink look

Use the delivery ratio in the brief. The caption values below assume a 1080 × 1920 export at 24 fps.

## Characters · Seedream 5.5 V4

Use natural adult silhouettes around seven heads tall, adjusted for age and build. Distinguish characters by posture, costume and hairstyle. Keep ears, jaw and nose proportionate. Fine near-black tapered lines vary gently in weight. Hair has a solid shape with a few dry-brush streaks. Clothes use flat colours and sparse folds.

Facial surface: flat warm salmon-peach skin. Across the upper cheeks and bridge of the nose, a faint broken veil of tiny rusty coral speckles, densest below the eyes, fading unevenly into clean skin. Over each patch draw just two or three longer hairline diagonal ink slashes with varied spacing. Keep the jaw clean. Almond eyes with pale grey whites, round dark brown irises and black pupils. Three tiny downward ticks below each lower lid. Brows built from short individual oblique strokes. Matte flat colour across forehead and jaw. Keep the rest of the page clean and grain-free.

Adapt complexion and eye colour to the character. Preserve the same base colour under frontal light throughout. Keep the grain local to the nose and cheeks.

## Backgrounds

Painted more softly and atmospherically than the characters: god rays through haze, glowing lamps, bokeh, depth of field,
but simple shapes and low detail. The contrast — flat outlined figures over glowing painted rooms and landscapes — is the
signature of the look.

## Motion · Muse Video 2.0 V4

Restrained limited animation. Travel smoothly at full frame rate between speaker holds. Keep skull, jaw, nose and hair silhouettes stable. Let pupils and brows lead each reaction. Keep the chin level, shoulders quiet and hands at their established contacts until the scripted action. Give one person at a time a clear gesture, then settle into the next pose. For action, turn and reach with natural weight and smooth arcs. Keep cheek speckles and fine ink strokes attached to the face through turns.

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
