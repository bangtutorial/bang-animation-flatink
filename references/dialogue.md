# Dialogue, acting and speech timing

For a new narrated film, look for short reactions that add information, emotion or a turn. Usually one or two lines in a dialogue scene are enough. Respect requests for narration only. Keep natural ambience and selected effects in both cases. Never treat the silent clay file as a request for a silent movie.

## 1. Before the clay

Write narrator text separately. For new projects use [duration.md](duration.md). Write `dialogue_master` on the full timeline. Run `plan_clips.py` with the original word times, narration and sync directory. It reserves the pauses on the master and writes the locked `dialogue` array. The following local fields belong to that output. Use clip-local cues for generation and master times for the starter's `applySpeech`. Only the camera and pose callbacks use shot-local time.

Keep the count of narrator words global. Clip numbers start at 1. For padded jobs discard the extra tail before measuring speech. Use the retained lengths in dialogue tools. The [salon example](../assets/clay-starter/LEGEND.md) distinguishes planned, raw and corrected timing.

- `speaker`, `text`, `delivery`: actor, exact words, tone, register and language. Give recurring voices the same direction. Avoid adding a line just to fill a pause.
- `start`, `end`: planned local seconds. Start after the camera settles, leave a short closed-mouth tail. Plan against measured VO pauses. Reserve at least 0.10 s on either side by default, preferably more.
- `after_words`: optional number of words of the original narrator recording preceding the gap, counted across the whole film. Use it to disambiguate nearby pauses. In the standalone example there are 12 narrator words before the first line and 33 before the last. Recount when inserting the clip into a longer film.
- Before generation omit `source` and `actual`. Never present planned times as measured. After generation listen, check a waveform and inspect mouth frames. Transcribe each line and verify speaker, words, visibility and timing. Check for unplanned voices even on clips with no dialogue.

The adaptive planner runs the alignment internally. Only for an already segmented or standalone test, use `dialogue_sync.py` directly. The following example treats Part 2 as a single 15 s file, so its local clip number is 1. Use its own narration and word timestamps. Scripts are in `assets/scripts`.

```
python dialogue_sync.py --narration audio/narration.mp3 --words audio/words.json --seconds 15 --dialogue assets/dialogue.example.json --out planned
```

The tool detects pauses of 160 ms or longer in 10 ms steps, matches each cue to a break, and moves intact speech within available silence. It reserves the windows, preserves natural speaking speed, and writes `narration_sync.wav`, `words_sync.json` and `sync_report.json`. Use the planned files to time the clay and preview. Keep the originals for final alignment. Check the cut on each shifted phrase and listen for breaths, quiet syllables or noise misread as speech. Top-level overrides: `guard` in seconds (0.10), `max_shift` (0.85 s), `threshold_db` (-46 dBFS). Recheck whispered lines by ear. If a phrase will not fit, find a genuine pause or revise the timing and rebuild the affected preview. Never truncate narration, overlap voices or suppress a syllable with volume automation.

## 2. Film the reaction

Build a distinct entrance, readable hold and exit for each speaker. Aim for about four named moves over 15 s and scale to the scene. Choose one extreme insert on a story beat. Eyes precede a modest head turn. Hold listeners in separate poses and keep hands in contact. Do not run periodic idle sways on seated actors. Show one mouth moving at a time. For rapid action keep natural arcs, weight and momentum.

Example, Part 2 at 24 fps, local seconds. Adapt to the actual story and measured voice.

| Time | Picture and sound |
|---|---|
| 0–4.25 | Crane away from a chandelier to five listeners, then accelerate towards the stout dealer in camel. |
| 4.25–5.34 | Hold the framing. At 4.40–5.25 only this dealer asks “An official?” in a doubtful bass. |
| 5.34–9.875 | Pull out, skim invitations, truck to the man in spectacles. A chair creaks at 6.7. Rush to his eyes and hold the squint. |
| 9.875–13.78 | Cut to the wax seal with soft paper rustle. Rise and arc towards the buyer in green. He glances aside and back. |
| 13.78–15 | Settle on the buyer. At 13.90–14.85 only he whispers “For scrap?” in a distinct mid register. End with lips closed. |

Keep `clay.clipReport()` clean. Inspect each hold, a frame on each side of cuts, and the mouth near syllable peaks. Keep the usual preview approval step. After approval put the cues inside the video prompt as well as on the sheet. Give the model just the silent clay and ordered image references. Request native audio in the prompt and enable it wherever the model exposes a switch. Keep the narrator recording out of dialogue generation.

## 3. Correct actual timing

The next two commands illustrate a different, two-clip project with retained lengths 15 + 15. Replace these values with the approved lengths. Keep the same clip order and indices in the measured plan.

Use a separate copy of the plan for final timings. If native speech fits, put its measured clip-local interval in `actual: [start, end]` for each line. Keep picture and dialogue locked. For an early/late delivery that needs a picture correction, give every line on that clip a measured `source` range instead. Review all intervals outside speech for safe timing changes first. Example raw ranges were [3.765,4.63] and [13.524,14.38]. Do not reuse these values for a new render.

```
python retime_dialogue.py --videos video/video_1.mp4 video/video_2.mp4 --seconds 15,15 --dialogue measured_input.json --out repaired
```

This optional pass shifts the speaking frames and matching audio together to the nearest frame of the planned onset. It protects the original speech speed, changes pacing in the intervening non-speaking intervals and trims excess non-speaking tail to preserve duration. Use only on clips with safe transitions and tails. Avoid moving an important cut or timed effect. It prints the ordered list of video inputs and writes `measured.json` with predicted post-edit intervals. Check actual words and lip sync again and correct those intervals before assembly. If the generated voice already misses its own lips, extra lines appear, or a line is missing, repair that source or regenerate only the affected clip with cost approval. Moving both streams cannot fix an existing lip error.

## 4. Mix and verify

For example, if only clip 2 was repaired:

```
python assemble.py --videos video/video_1.mp4 repaired/aligned_02.mkv --plan planned.json --narration audio/narration.mp3 --words audio/words.json --dialogue repaired/measured.json --clip-volume 0.4 --out final.mp4
```

Use a matching plan and duration list for each command. Pass the original narrator and word times. Each line gets full native volume with 45 ms ramps around the measured interval. Optional per-line `gain` is a linear multiplier (1 by default). Listen and balance soft voices against the VO. Keep chosen effects with `--keep` in global seconds. Remove unintended dialogue before mixing. Narration captions stay yellow and character captions white, separated at each speaker change. Long character lines use approximate word spacing within the measured line. The script cannot verify speech content or identify a speaker automatically.

Check the work folder report, then listen to the actual mix. Verify no simultaneous speech, no clipped transients and no repeated narration. Inspect mouth timing, framing, caption boundaries, duration, peak level and cut offsets. If the guard fails, adjust the edit and rerun. Use the approved originals, never stack successive timing passes. A clip without character speech can still have ambience and effects.

