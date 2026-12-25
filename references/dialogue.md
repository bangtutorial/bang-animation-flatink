# Dialogue, acting and speech timing

## Characters speak by default

Write character lines into every new film, whether or not the user mentions dialogue. A request such as "a 60-second story about X" includes them. Show them in the first script with the speaker's name, so the user can change or drop one. Do not ask beforehand.

| Film | Lines | |
|---|---|---|
| 15 s | 1 | one reaction or order |
| 30 s | 2 | |
| 60 s | 3–4 | spread over at least three scenes |
| 90 s | 5–6 | |
| 120 s | 6–8 | |

- **Short:** 1–5 words, 0.5–2 s. A call, an order, a question, a refusal, a whisper, one shocked word. Two lines may answer each other in one gap ("No charge, ma'am." / "Too little?!").
- **Where:** the moment two people meet, a decision, the turn, the reaction just before the reveal. Leave the closing sentence to the narrator. Not every clip needs a line.
- **They add something:** the narrator says what happens, the character shows how it feels or moves it forward. Never repeat the narration.
- **Language:** the narration's language, in the exact words to be spoken. Describe accent and tone in `delivery`.
- **Voices:** the video model speaks them from the prompt. Give each speaker one fixed description (age, pitch, texture) and repeat it in every clip. No separate recording, no voice list, no text-to-speech for characters.
- **A story with one person** still has a voice: muttering, reading aloud, calling out, a bystander, a voice behind a door.
- **True stories:** use a documented quote if there is one and it is short. Otherwise write a plausible reaction, never a claim of fact or an opinion put into a real person's mouth, and tell the user in the hand-over which lines are invented.

Narration only is the exception. It needs the user's own words ("narration only", "tanpa dialog", "narasi saja") or a film with no one who can speak, which you say in the hand-over. Then set `"narration_only": true` in spec.json. A request that does not mention dialogue is not that. `plan_clips.py` and `build_sheet.py` stop when a film has neither lines nor this flag, and print a note when it has fewer lines than the table. Add a line then, or tell the user why this film has fewer.

Keep natural ambience and selected effects in both cases. Never treat the silent clay file as a request for a silent movie.

## 1. Before the clay

Write narrator text separately. For new projects use [duration.md](duration.md). Write `dialogue_master` on the full timeline with `after_words` for every line, counted in the narrator text.

A recording rarely has room for the characters. Of three real recordings none could take its lines as recorded, so make the room first:

```
python spread_vo.py spec.json --narration audio/narration.mp3 --words audio/words.json --out planned --write
```

It keeps every phrase intact and at its own speed, opens a gap for each line (line length plus 0.35 s on both sides), shares the remaining silence over the other pauses and stores the new line times in `dialogue_master`. It stops with the number of seconds when the text is too long or too short, and names the nearest pauses when the narrator does not pause at `after_words`. Check the counts against `words.json` first: speech recognition may split or join a word. Use `planned/narration_timed.wav` and `planned/words_timed.json` as the recording in every later command, and author the shots on those times.

Run `plan_clips.py` with those word times, that narration and the sync directory. It reserves the pauses on the master and writes the locked `dialogue` array. The following local fields belong to that output. Use clip-local cues for generation and master times for the starter's `applySpeech`. Only the camera and pose callbacks use shot-local time.

Keep the count of narrator words global. Clip numbers start at 1. For padded jobs discard the extra tail before measuring speech. Use the retained lengths in dialogue tools. The [salon example](../assets/clay-starter/LEGEND.md) distinguishes planned, raw and corrected timing.

- `speaker`, `text`, `delivery`: actor, exact words, tone, register and language. Give recurring voices the same direction. Every line needs a reason in the story.
- `start`, `end`: planned local seconds. Start after the camera settles, leave a short closed-mouth tail. Plan against measured VO pauses. Reserve at least 0.10 s on either side by default, preferably more.
- `after_words`: number of words of the original narrator recording preceding the gap, counted across the whole film. `spread_vo.py` needs it on every line; elsewhere it tells nearby pauses apart. In the standalone example there are 12 narrator words before the first line and 33 before the last. Recount when inserting the clip into a longer film.
- Before generation omit `source` and `actual`. Never present planned times as measured. After generation listen, check a waveform and inspect mouth frames. Transcribe each line and verify speaker, words, visibility and timing. Check for unplanned voices even on clips with no dialogue.

The adaptive planner runs the alignment internally. Only for an already segmented or standalone test, use `dialogue_sync.py` directly. The following example treats Part 2 as a single 15 s file, so its local clip number is 1. Use its own narration and word timestamps. Scripts are in `assets/scripts`.

```
python dialogue_sync.py --narration audio/narration.mp3 --words audio/words.json --seconds 15 --dialogue assets/dialogue.example.json --out planned
```

The tool detects pauses of 160 ms or longer in 10 ms steps, matches each cue to a break, and moves intact speech within available silence. It reserves the windows, preserves natural speaking speed, and writes `narration_sync.wav`, `words_sync.json` and `sync_report.json`. Use the planned files to time the clay and preview. Keep the originals for final alignment. Check the cut on each shifted phrase and listen for breaths, quiet syllables or noise misread as speech. Top-level overrides: `guard` in seconds (0.10), `max_shift` (0.85 s), `threshold_db` (-46 dBFS). Recheck whispered lines by ear. If a phrase will not fit, find a genuine pause or revise the timing and rebuild the affected preview. Never truncate narration, overlap voices or suppress a syllable with volume automation.

## 2. Film the reaction

Build a distinct entrance, readable hold and exit for each speaker. Aim for about four named moves over 15 s and scale to the scene. Choose one extreme insert on a story beat. Eyes precede a modest head turn. Hold listeners in separate poses and keep hands in contact. Do not run periodic idle sways on seated actors. Show one mouth moving at a time. The mouth switches between a few flat drawn shapes while nose, jaw and head outline stay still, so film the speaker in a medium close-up or closer. For rapid action keep natural arcs, weight and momentum.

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

Use a matching plan and duration list for each command. Pass the same narrator and word times you gave the planner (the `spread_vo.py` pair when you used it). Each line gets full native volume with 45 ms ramps around the measured interval. Optional per-line `gain` is a linear multiplier (1 by default). Listen and balance soft voices against the VO. Keep chosen effects with `--keep` in global seconds. Remove unintended dialogue before mixing. Narration captions stay yellow and character captions white, separated at each speaker change. Long character lines use approximate word spacing within the measured line. The script cannot verify speech content or identify a speaker automatically.

Check the work folder report, then listen to the actual mix. Verify no simultaneous speech, no clipped transients and no repeated narration. Inspect mouth timing, framing, caption boundaries, duration, peak level and cut offsets. If the guard fails, adjust the edit and rerun. Use the approved originals, never stack successive timing passes. A clip without character speech can still have ambience and effects.

