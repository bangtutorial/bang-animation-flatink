# Script, VO, captions, checks

## VO first

1. Write the script with `script.md` (English; 80-120 s = 200-290 words for an episode, ~35 words for a 15 s format test).
2. Let the user pick the voice (Higgsfield voice widget / ElevenLabs). Generate the VO and approve it before any image.
3. Whisper word times → `vo_whisper.json` (`{"words": [{"w": "Grace", "s": 0.0, "e": 0.32}, ...]}`).
4. Cut the shot list on those times: one shot per phrase, cuts on the first word of a phrase.

## Captions + VO

`assets/scripts/captions.py`:

```
python captions.py --video gen.mp4 --vo vo.mp3 --words vo_whisper.json --groups 2,2,3,2,3 --out final.mp4 [--fps 24] [--size 90]
```

- Groups = words per caption card, chosen by hand so each card is a natural phrase (2-3 words). Their sum must equal the word
  count.
- Writes an ASS file with the spec in `references/style.md` (Montserrat ExtraBold 90, mustard `&H0004A8E1`, outline 4.5,
  shadow 3, pos 540,1535, pop 60→112→100 % in 160 ms) and burns it in with ffmpeg, muxing the VO.
- If the generated video is not 1080×1920 it is scaled to 1080×1920 first.

## Cut timing check

`assets/scripts/cut_check.py --video gen.mp4 --cuts 1.8,3.3,5.7,7.2,9.0,10.9,13.0`

Detects hard cuts from frame differences (72×128 grey) and prints each clay cut with the nearest detected cut and the offset.
Seedance 2.0 with a clay reference landed within ±0.04 s; drift above ~0.3 s means the model ignored the clay there.
In travelling one-shots, fast camera moves and foreground wipes (a window post sliding past) also trigger detections:
check those with a fine frame strip (every 0.12-0.25 s) before calling them cuts.

## Side-by-side review

Stack the clay and each model's result with labels (ffmpeg `hstack`, each scaled to 360×640, label via `drawtext`) and mux the
VO. This is the fastest way for the user to judge camera adherence and style together.

## Common failures and fixes

| symptom | cause | fix |
|---|---|---|
| characters swap places/identities | all-grey clay | colour-code the clay, name each colour in the prompt |
| head sinks into a prop | clay clips | `clay.clipReport()` and fix the clay |
| faces shaded, purple, rim-lit | backlit close-up, light words near faces | light from the front; "skin always the same flat colour as on the sheets" |
| faces too clean / vector-like | sheet prompt forbade texture | sheet template v7 (texture marks + thin wobbly lines) |
| timid camera | clay shots all medium and static | vary shot sizes; move the camera in every shot |
| job fails "Total duration of input videos is too long" | Seedance 2.0 total video-ref limit 15 s | clay only, or use Happy Wan / MAGI-2 |
| jaw moves while talking | model default lip-sync | clay mouth-only talking + "faces keep their shape" line; talking close-ups short |
| choppy, ad-like edit | too many 1-2 s shots | scenes of 10-25 s with travelling one-shots (`style.md`, Camera) |
