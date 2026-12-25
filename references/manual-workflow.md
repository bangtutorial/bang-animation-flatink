# Manual hand-off workflow (the user generates, the AI writes and assembles)

This is the default way to run, also when the session has a media connector or MCP. Switch to connected generation only when
the user asks for it (`SKILL.md`, "Two ways to run"). The AI still does
everything that is code or writing: script, prompts, shot plan, clay previs, checks, final assembly. The user does the three
generation jobs (voice, images, video clips) and passes the files back through the chat or the project folder.

Everything the user has to copy, attach or check lives in ONE page, the **production sheet** (`sheet.html`), built by
`assets/scripts/build_sheet.py` from `spec.json`. It replaces a long .md hand-off. It is read-only: tabs, copy buttons and
nothing to tick. Rebuild it at every stage and tell the user which tab is new.

## Timing and sound

Characters speak by default in both modes (`dialogue.md`). Start with `dialogue_master` as in `duration.md`. The planner writes top-level `dialogue` for the timed sheet. See `assets/dialogue.example.json`. The sheet displays each local time, speaker, line and delivery on Script, Preview and Videos. Only narrator text is copied by Copy narration. Use the generated scene-to-clip mapping. One scene and one clip need not coincide. Before the clips are planned the Script tab shows the lines from `dialogue_master` under their scene, without times. Use the old scene `line` field only for specs without `dialogue_master`. Set native audio ON for all voiced clips. Include each cue inside its generation prompt after preview approval.

For adaptive dialogue work, first open the gaps with `spread_vo.py`, then `plan_clips.py --words … --narration … --sync-dir …` runs the master alignment. Use its synced VO and words for clay timing. Use the `spread_vo.py` pair for assembly and preserve the original recording. Verify actual speech and mouth frames in a separate measured plan. Correct timing before requesting a new clip.

## Stages

| # | the user sends | the AI does | the AI hands back |
|---|---|---|---|
| 1 | story idea, total duration and generation ceiling | script (`script.md`), draft scenes and provisional cuts; image prompts for every sheet, prop, background and the thumbnail (`prompts-image.md`, `thumbnail.md`); `spec.json` with `timing`, `scenes`, `images` and `dialogue_master` (3–4 character lines in 60 s) | `sheet.html`: tabs **Script** and **Images** |
| 2 | `narration.mp3` + the images | check the images; `word_times.py`; shot list on the word times; clay previs + clip check; `clay_package.py`; add `preview` + `videos` (no prompts yet) | `sheet.html`: tab **Preview** (opens on it) |
| 3 | "Preview approved", or changes ("V3, start the chase one second later") | on changes: edit the clay, re-export, re-package, rebuild, ask again | new preview, until approved |
| 4 | (approved) | video prompt per clip (`prompts-video.md`, template V5); fill `prompt`, `attach`, `note`, `out` | `sheet.html`: tabs **Videos** and **Assemble** |
| 5 | `video_1.mp4` ... | check picture and native sound, correct timing first, revise a failed clip only when necessary | "regenerate V3 only", or go on |
| 6 | | `assemble.py`: join, narration, captions, loudness | `final.mp4` (+ the thumbnail prompt is already in the Images tab) |

Stage 1 details
- Write the narration as ONE continuous text the user can record in one take, and the character lines with it, without waiting
  to be asked. They are kept out of the recording (the video model voices them) and shown in a yellow box under the scene their `after_words` falls in. Check that every line is on the first sheet.
- Collect both duration choices in chat before writing the script. Store `timing` and `dialogue_master`. Keep scenes independent of job counts. A draft is provisional. See `duration.md`.
- Image list: one sheet per character (or one cast sheet for extras **per faction**), one prop sheet for anything that must
  look the same twice, one background per location, one thumbnail. Every entry: `id` (G1...), `title`, `model`, `size`,
  `file` (the name the user saves it under), `attach` (usually empty; the thumbnail attaches the hero sheet), `prompt`.
- In the chat, show the script with the character lines in place, for example **Driver: "No charge, ma'am."**, say that the video
  model speaks them, and name the lines you invented for a true story.
- Do not ask which voice the user will use, and do not list or suggest voices from a connector. That goes for characters too.
- Tell the user in the chat: record or TTS only the narrator text, approve the VO, then generate images and send the assets back
  under the file names on the sheet.

Stage 2 details

The commands below show aligned narration. Only in a film marked `narration_only`, use the actual approved VO and matching measured timestamp file directly.
- Put the files where the spec expects them: `audio/narration.mp3`, `refs/<file>` (`images_dir`).
- Look at the images before building on them: same proportion system across the cast (line the front views up), flat look,
  the right costume. Reject a sheet with shaded cheeks, jaw or nose (`prompts-image.md`, Sheet review): the clips would look 3D. If one is off, give a corrected prompt for that image and wait: a wrong sheet costs every video.
- Run `python word_times.py audio/narration.mp3 --out audio/words.json`. Check words and adapt pauses to the target. Open the gaps for the character lines with `spread_vo.py`, then lock the adaptive plan with `plan_clips.py` as in `duration.md`. Use the matching aligned pair for staging and the `spread_vo.py` pair for final assembly.
- Build the clay on those times (`clay-previs.md`, `camera.md`), run the clip check, export the frames, then
  `python clay_package.py --frames clay/frames --plan planned.json --narration planned/narration_sync.wav --out clay`
  → `clay/preview.mp4` (sharp, with narration: for the user) and `clay/clay_vN_ref.mp4` (blurred, silent: the video reference).
- Use the planner output in `videos[]`. Check each clip’s `id`, `title`, `seconds`, `range`, `moves` (the named camera moves, one line) and `clay`.
  Add `preview.file` and `preview.legend` to planned.json. Build the Preview and Videos tabs from that file. Refer to [LEGEND.md](../assets/clay-starter/LEGEND.md) for both examples.

Stage 3 is a real gate. Clay edits can be previewed before any paid render. Later staging changes may require a new generation. Do
not write video prompts before the user has approved the preview.

Stage 4 details
- `attach` is the list of image FILE NAMES in the order the prompt numbers them: the first is "image 1". The sheet shows
  them in that order with the picture, so the user attaches them in the same order after the clay clip.
- Pass only what the clip needs (the faction in the shot, the background of that location): fewer references, fewer mix-ups.
- Every character line stands in its clip's prompt with time, speaker and voice; the sheet builder stops when one is missing.
- `note`: one line the user must not miss (a character line and its second, "keep audio on", a beat that must land on a word).
- `video_settings`: one line for all clips (model, mode, resolution, ratio, audio). `out`: `video_N.mp4`.

Stage 5 checks, per clip
- length close to the planned seconds; cut times against the clay (`cut_check.py`);
- no dummy shapes, no extra people / vehicles / roads (count against the clay);
- every line is spoken once by the right person (transcribe and inspect lip timing), with no extra speech; a clip without its
  line or without an audio track failed: ask for it again with native audio on;
- characters match their sheets and each other's proportions.
If a clip fails, first check whether a timing edit will fix it. If generation is needed, revise only that clip after the required approval.

Stage 6

Use the locked plan for retained durations. For example, with two clips and native dialogue:

```
python assemble.py --videos video/video_1.mp4 video/video_2.mp4 --plan planned.json --narration planned/narration_timed.wav --words planned/words_timed.json --dialogue measured.json --out final.mp4
```

Replace paths with the verified files in plan order. Omit `--dialogue` only on `narration_only` projects. Use `--keep` for selected effects on the master timeline. See [dialogue.md](dialogue.md) for timing repairs.

## Project layout

```
project/
  spec.json   planned.json   measured.json   sheet.html   final.mp4
  audio/  narration.mp3  words.json
  planned/  narration_timed.wav  words_timed.json  narration_sync.wav  words_sync.json  sync_report.json
  refs/   sheet_*.png  prop_*.png  bg_*.png  thumbnail.png      (the user's images, names from the sheet)
  clay/   index.html  frames/  preview.mp4  clay_v1_ref.mp4 ...
  video/  video_1.mp4 ...                                       (the user's clips)
```
`assets/sheet-spec.example.json` is a complete spec (Black Bart, three clips). The field list is in the docstring of
`build_sheet.py`.

### Narration format in the Script tab

Keep each `scenes[].text` as plain narrator speech. Author `vo_cues` for each scene in narration order. Use sparse, short English delivery tags matched to story beats. The first tag may omit `before` to start the scene. Subsequent cues name an exact substring where delivery changes. Example:

```json
{"text":"He lowers his voice. Repairs cost too much.","vo_cues":[{"tag":"calmly"},{"before":"Repairs cost","tag":"whispers"}]}
```

Standard is selected on every new page load. ElevenLabs v4 inserts the cues as square-bracketed directions in the preview and copied narrator text. Neither format includes the character dialogue, scene labels or timestamps. Omit brackets in the tag field. An empty array leaves a scene untagged. Older specs without this field use a simple fallback direction. Follow the actual recording for word timing. Keep tags out of spoken captions and dialogue prompts. See [ElevenLabs audio tags](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4).

## The production sheet

Use `python build_sheet.py spec.json --out sheet.html` for the draft. After locking, run `python build_sheet.py planned.json --out sheet.html`. Both support `--inline-media` and `--max-side 1600`.

- **Tabs:** Script · Images · Preview · Videos · Assemble. A tab whose data is not in the spec yet shows "opens after ...".
  The page opens on the newest ready tab (`#script`, `#preview`, `#videos` also work as links).
- **Script:** video title, narration per scene, character lines in yellow, "Copy narration".
- **Images:** one card per image: model, size, file name, what to attach, prompt, "Copy prompt". No pictures here: the user
  has not made them yet.
- **Preview:** the preview player, the colour legend, one row per clip with its time range and camera moves, and how to
  approve ("Preview approved") or ask for a change.
- **Videos:** one settings line, a duration bar, one card per clip: the references as pictures in attach order (clay clip
  first), the note, the prompt, the file name to save as.
- **Assemble:** the files to send back.
- **Click a picture = copy it** to the clipboard, ready to paste into the video tool. Images are embedded in the page
  (JPEG, longest side 1600 px, about 0.4 MB each) so this also works from a local file.
- **Click a video clip = copy the file, never a download.** A web page may only put text and PNG images on the clipboard,
  never a video file, so the page asks the local sheet server (`python serve_sheet.py --dir <project> --port 8791`) to
  place the clip on the operating system's clipboard (as if it had been copied in the file manager); the user pastes it
  with Ctrl+V and the tile reads "Copied, now paste". It works both at `http://localhost:8791/sheet.html` and when
  `sheet.html` is double-clicked (opened as a file, the page calls the server on `--port`, default 8791). With no server
  running the tile reads "Not copied"; it never downloads or opens the clip. Every tile carries the clip's path
  (`data-path`), so an `--inline-media` sheet copies the file too. The clip can also be dragged out of the page. The server listens on 127.0.0.1 only and copies only media files inside
  the project folder. Whether a pasted file is accepted is up to the video tool: if it is not, drag the clip or upload it.
- `--inline-media` embeds the clay clips and the preview too: one file that works anywhere (sent through chat, opened on a
  phone) at the cost of size. Without it the page links to `clay/*.mp4` next to it.
- English, like the prompts. Light theme, fluid layout, works at phone width.

Start `serve_sheet.py` (in Claude Code: a launch entry, so it keeps running) and give the user the `http://localhost:8791/sheet.html`
link to open in their normal browser (Chrome or Edge). The page text never mentions the server: starting it is the
agent's job. If port 8791 is taken (or an old server there does not answer), run the server on another port and build the
sheet with the same `--port`. Inside the Claude desktop preview pane the
clipboard is blocked: buttons then answer "Select the text and copy" / "Right-click, Copy image".

## If the user's tools differ

- Default model labels are GPT Image 2.6 (2K) for character and prop sheets, Seedream 5.5 (2K) for backgrounds and the thumbnail, and Muse Video 2.0 (720p) for clips. Use V5 prompts. For other tools change `model`, `size`, `video_settings`, and keep each clip within that
  video model's maximum length and reference limits.
- This format needs a video model that accepts a **video reference** plus image references. If the user's tool takes
  images only, say so before stage 2: without the clay the camera goes back to being guessed from the prompt.
- If the user's video tool cannot speak at all, say so and offer a separate synchronized character recording instead of dropping the lines. Mix it into the appropriate clip, measure its interval and keep it out of the narrator track. Confirm any script change before dropping a line.

## Tested (2026-12-10, Black Bart, three 15 s clips)

- Sheet built at all three stages; opened at 824 px and at 375 x 812: no horizontal overflow on any tab; five embedded
  images = 2.0 MB page.
- Image click: confirmed by the user in Chrome (copied and pasted). Inside the Claude desktop preview pane the clipboard is
  denied and the fallbacks appear.
- Video click through `serve_sheet.py` on Windows: the tile answered "Copied, now paste" and the OS clipboard held the
  clip as a file (`Get-Clipboard -Format FileDropList`). Requests without the sheet's header, outside the folder or for
  non-media files were refused (403 / 404 / 403). The user then pasted the clip into their video tool in Chrome and it was accepted.
- Copy-only video tiles (v1.5.1, Windows, Chrome): served page and double-clicked `sheet.html` both put the clip on the
  clipboard as a file; an `--inline-media` sheet too; nothing downloads or opens.
  The macOS and Linux paths are untested.
- `word_times.py` (83 words), `clay_package.py` (preview + 3 references) and `assemble.py` (45.0 s, 1080 x 1920,
  36 caption cards, -14.8 LUFS) ran on real project files.
