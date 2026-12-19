# Manual hand-off workflow (the user generates, the AI writes and assembles)

Use this when the session has no media-generation connector, or the user prefers their own tools. The AI still does
everything that is code or writing: script, prompts, shot plan, clay previs, checks, final assembly. The user does the three
generation jobs (voice, images, video clips) and passes the files back through the chat or the project folder.

Everything the user has to copy, attach or check lives in ONE page, the **production sheet** (`sheet.html`), built by
`assets/scripts/build_sheet.py` from `spec.json`. It replaces a long .md hand-off. It is read-only: tabs, copy buttons and
nothing to tick. Rebuild it at every stage and tell the user which tab is new.

## Stages

| # | the user sends | the AI does | the AI hands back |
|---|---|---|---|
| 1 | story idea + length (e.g. 60 s) | script (`script.md`), split into clips; image prompts for every sheet, prop, background and the thumbnail (`prompts-image.md`, `thumbnail.md`); `spec.json` with `scenes` + `images` | `sheet.html`: tabs **Script** and **Images** |
| 2 | `narration.mp3` + the images | check the images; `word_times.py`; shot list on the word times; clay previs + clip check; `clay_package.py`; add `preview` + `videos` (no prompts yet) | `sheet.html`: tab **Preview** (opens on it) |
| 3 | "Preview approved", or changes ("V3, start the chase one second later") | on changes: edit the clay, re-export, re-package, rebuild, ask again | new preview, until approved |
| 4 | (approved) | video prompt per clip (`prompts-video.md`, template v1.3); fill `prompt`, `attach`, `note`, `out` | `sheet.html`: tabs **Videos** and **Assemble** |
| 5 | `video_1.mp4` ... | check every clip; for a failed clip give a revised prompt for that clip only (rebuild the sheet) | "regenerate V3 only", or go on |
| 6 | | `assemble.py`: join, narration, captions, loudness | `final.mp4` (+ the thumbnail prompt is already in the Images tab) |

Stage 1 details
- Write the narration as ONE continuous text the user can record in one take; character lines are kept out of it (the video
  model voices them) and shown in a yellow box under the clip they belong to.
- Clip lengths: whole seconds, 4-15 each, a new clip only at a scene cut (`long-form.md`). They are provisional until the
  narration file exists.
- Image list: one sheet per character (or one cast sheet for extras **per faction**), one prop sheet for anything that must
  look the same twice, one background per location, one thumbnail. Every entry: `id` (G1...), `title`, `model`, `size`,
  `file` (the name the user saves it under), `attach` (usually empty; the thumbnail attaches the hero sheet), `prompt`.
- Tell the user in the chat: record or TTS the narration without the yellow lines, generate the images, send everything back
  under the file names on the sheet.

Stage 2 details
- Put the files where the spec expects them: `audio/narration.mp3`, `refs/<file>` (`images_dir`).
- Look at the images before building on them: same proportion system across the cast (line the front views up), flat look,
  the right costume. If one is off, give a corrected prompt for that image and wait: a wrong sheet costs every video.
- `python word_times.py audio/narration.mp3 --out audio/words.json`. Read the words against the script. The narration's real
  length decides the clip lengths now: re-split if it came out longer or shorter than planned, and update `scenes[].tag`.
- Build the clay on those times (`clay-previs.md`, `camera.md`), run the clip check, export the frames, then
  `python clay_package.py --frames clay/frames --segments 15,10,15,10,10 --narration audio/narration.mp3 --out clay`
  → `clay/preview.mp4` (sharp, with narration: for the user) and `clay/clay_vN_ref.mp4` (blurred, silent: the video reference).
- In `videos[]` give each clip `id`, `title`, `seconds`, `range`, `moves` (the named camera moves, one line) and `clay`.
  Add `preview.file` and the colour `legend` (one entry per coloured marker).

Stage 3 is a real gate. A change in the clay is free; a change after the clips exist costs the user a new generation. Do
not write video prompts before the user has approved the preview.

Stage 4 details
- `attach` is the list of image FILE NAMES in the order the prompt numbers them: the first is "image 1". The sheet shows
  them in that order with the picture, so the user attaches them in the same order after the clay clip.
- Pass only what the clip needs (the faction in the shot, the background of that location): fewer references, fewer mix-ups.
- `note`: one line the user must not miss (a character line and its second, "keep audio on", a beat that must land on a word).
- `video_settings`: one line for all clips (model, mode, resolution, ratio, audio). `out`: `video_N.mp4`.

Stage 5 checks, per clip
- length close to the planned seconds; cut times against the clay (`cut_check.py`);
- no dummy shapes, no extra people / vehicles / roads (count against the clay);
- the character line is spoken (transcribe the clip) and nothing else is;
- characters match their sheets and each other's proportions.
When a clip fails, say what is wrong in one line, change that clip's prompt, rebuild the sheet and ask for that clip only.

Stage 6
```
python assemble.py --videos video/video_1.mp4 video/video_2.mp4 ... --seconds 15,10,15,10,10 \
       --narration audio/narration.mp3 --words audio/words.json --keep 10.6-15 --lines audio/lines.json --out final.mp4
```
`--keep`: windows where the clips' own audio stays at full level (a character line, a gunshot). `--lines`: caption words for
character lines (take their times from a transcription of the clip, offset by the clip's start).

## Project layout

```
project/
  spec.json   sheet.html   final.mp4
  audio/  narration.mp3  words.json  lines.json
  refs/   sheet_*.png  prop_*.png  bg_*.png  thumbnail.png      (the user's images, names from the sheet)
  clay/   index.html  frames/  preview.mp4  clay_v1_ref.mp4 ...
  video/  video_1.mp4 ...                                       (the user's clips)
```
`assets/sheet-spec.example.json` is a complete spec (Black Bart, three clips). The field list is in the docstring of
`build_sheet.py`.

## The production sheet

`python build_sheet.py spec.json --out sheet.html [--inline-media] [--max-side 1600]`

- **Tabs:** Script · Images · Preview · Videos · Assemble. A tab whose data is not in the spec yet shows "opens after ...".
  The page opens on the newest ready tab (`#script`, `#preview`, `#videos` also work as links).
- **Script:** video title, narration per clip, character lines in yellow, "Copy narration".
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

- Model names in the sheet are suggestions (GPT Image 2.6 for sheets and backgrounds, Seedream 5.5 for the thumbnail,
  Seedance 2.0 fast for clips). For other tools change `model`, `size`, `video_settings`, and keep each clip within that
  video model's maximum length and reference limits.
- This format needs a video model that accepts a **video reference** plus image references. If the user's tool takes
  images only, say so before stage 2: without the clay the camera goes back to being guessed from the prompt.
- If the tool cannot voice character lines, drop the lines or have the user record them, and add them in `assemble.py` as
  part of the narration file.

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
