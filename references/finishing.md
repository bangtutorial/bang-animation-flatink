# Script, VO, captions, checks

Films have native character lines by default. Read `dialogue.md` first. Use the adaptive planner’s master VO alignment, optional paired picture/audio retiming and `assemble.py --plan planned.json --dialogue measured.json`. Use white dialogue cards, yellow narrator cards. Verify the full mix before delivery.

## VO first

1. Write the script with `script.md` at the selected duration and language, reserving dialogue gaps as in `duration.md`.
2. Manual (default): give the user the narrator text and wait for their audio file, from any TTS or their own recording.
   Connected, only when the user asked the AI to generate: let them pick the voice, then generate the VO. Approve the VO before building on it.
3. Whisper word times → `audio/words.json` (`{"words": [{"w": "Grace", "s": 0.0, "e": 0.32}, ...]}`).
4. Open a gap for every character line with `spread_vo.py` ([dialogue.md](dialogue.md)), then lock safe clip boundaries with `plan_clips.py` using [duration.md](duration.md). A continuous shot may cover several phrases. Keep speech and uninterrupted gestures intact.

## Captions + VO

For an adaptive plan use `assemble.py --plan planned.json` and, for dialogue, `--dialogue measured.json` as in [dialogue.md](dialogue.md). Use the standalone command below only when the audio is already the intended final mix. A dry narrator file alone replaces the native soundtrack.

`assets/scripts/captions.py`:

```
python captions.py --video gen.mp4 --vo vo.mp3 --words audio/words.json --groups 2,2,3,2,3 --out final.mp4 [--fps 24] [--size 90]
```

- Groups = words per caption card, chosen by hand so each card is a natural phrase (2-3 words). Their sum must equal the word
  count.
- Writes an ASS file with the spec in `references/style.md` (Montserrat ExtraBold 90, mustard `&H0004A8E1`, outline 4.5,
  shadow 3, pos 540,1535, pop 60→112→100 % in 160 ms) and burns it in with ffmpeg, muxing the VO.
- If the generated video is not 1080×1920 it is scaled to 1080×1920 first.

## Cut timing check

`assets/scripts/cut_check.py --video gen.mp4 --cuts 1.8,3.3,5.7,7.2,9.0,10.9,13.0`

Detects hard cuts from frame differences (72×128 grey) and prints each clay cut with the nearest detected cut and the offset.
Seedance 2.0 with a clay reference landed within ±0.04 s; inspect any apparent offset above 0.3 s visually before deciding on a repair.
In travelling one-shots, fast camera moves and foreground wipes (a window post sliding past) also trigger detections:
check those with a fine frame strip (every 0.12-0.25 s) before calling them cuts.

## Side-by-side review

Stack the clay and each model's result with labels (ffmpeg `hstack`, each scaled to 360×640, label via `drawtext`) and use the checked mix with narration, native dialogue and effects. This is the fastest way for the user to judge camera adherence and style together.

## Common failures and fixes

| symptom | cause | fix |
|---|---|---|
| characters swap places/identities | all-grey clay | colour-code the clay, name each colour in the prompt |
| head sinks into a prop | clay clips | `clay.clipReport()` and fix the clay |
| faces shaded, purple, rim-lit | backlit close-up, light words near faces | light from the front; "skin always the same flat colour as on the sheets" |
| faces too clean / vector-like | sheet prompt forbade texture | V5 sheet: blush patch with parallel hatch strokes, a few ink dots, thin wobbly line |
| characters look 3D, shaded cheeks or nose | the sheet is shaded, or the prompt asks for anatomy or soft light | new V5 sheet with GPT Image 2.6, V5 style paragraph in the video prompt |
| timid camera | clay shots all medium and static | vary shot sizes; vary camera pace and settle for reactions |
| job fails "Total duration of input videos is too long" | Seedance 2.0 total video-ref limit 15 s | check the selected mode and reduce the reference budget or replan the clip |
| jaw moves while talking | model default lip-sync | clay mouth-only talking + "faces keep their shape" line; talking close-ups short |
| choppy, ad-like edit | too many 1-2 s shots | link beats with travelling shots and holds (`style.md`, Camera) |
