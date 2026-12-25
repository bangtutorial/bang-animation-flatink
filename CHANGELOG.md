# Changelog

## 1.8.1 — 2026-12-25

**Open hands.** The lead sheet template now asks for relaxed arms and open hands; the first V5 sheet put them on the hips, so
the video model had no palm to copy. The clay guide allows one hand shape: a flat palm with fingers on an arm that waves,
throws or lies open. The video prompt asks for complete hands.

## 1.8.0 — 2026-12-25

**Flat characters with solid shadows (V5).** The V4 prompts asked for natural anatomy and said nothing about shadow, so sheets
came back with modelled cheeks, jaws and noses, and the films looked 3D. V5 asks for one opaque colour per area, at most one
solid hard-edged shadow on the head and one on the body, a nose drawn as one ink line, a flat blush patch with parallel hatch
strokes and solid dark hair. The video prompt keeps the drawing flat while the camera moves, takes no light or volume from the
clay and leaves light, haze and blur to the painted scenery. Tested on one sheet and one 5 s clip with an arcing camera.

**GPT Image 2.6 is the default for character and prop sheets.** With the same prompt Seedream 5.5 still shaded the face. It
stays the default for backgrounds and thumbnails.

**Characters still speak by default.** The prompts now say how a flat face talks: the mouth switches between a few drawn
shapes while nose, jaw and head outline stay still.

**Sheet review** starts with flatness, and both worked examples, the example sheet and the prop template use V5.

## 1.7.0 — 2026-12-24

**Characters speak by default.** The guides called character lines optional ("when useful", "any `dialogue_master`"), so a
request that did not mention dialogue came back as a film with a narrator only. Every film now gets about one short line per
15-20 s (3-4 in 60 s), voiced by the video model from the prompt and shown in the first script. Only a request for narration
only removes them (`references/dialogue.md`, hard rule 12).

**Scripts stop on a silent cast.** `plan_clips.py`, `clay_package.py`, `build_sheet.py` and `assemble.py` refuse a timed film
without character lines unless the spec says `"narration_only": true`, and refuse a video prompt that does not contain its
line. `plan_clips.py` and `build_sheet.py` also print a note when a film has fewer lines than the default for its length.
A narration-only project from an earlier version needs that flag once. The first production sheet already shows the
lines under their scene, before clips are planned, and the Videos tab reminds the user to keep native audio on.

**New `spread_vo.py`.** It opens a gap in the recording for every character line and fits the narration to the target length
without touching the speech. None of three real recordings had room for the lines as recorded.

**Examples** now carry lines in more than one scene.

## 1.6.1 — 2026-12-24

**No connector without a request.** Manual hand-off is now the default mode, also when a media connector or MCP is present in
the session. The skill used to pick the mode from the available tools, so a first request could open the connector and come
back with a list of voices. It now writes the script and the production sheet, and generates through a connector only when the
user asks for it. Until then it does not call read-only connector tools either: balance, models, voices or prices.

## 1.6.0 — 2026-12-24

**New default models and look (V4).** Sheets, props and backgrounds use Seedream 5.5 with shorter text-only templates:
natural proportions around seven heads tall, flat skin, faint coral cheek speckles, fine tapered ink strokes. Clips use
Muse Video 2.0 with a matching V4 camera and acting prompt; Seedance 2.0 Fast stays as the alternative. Acting is more
restrained: held poses, eyes and brows lead a reaction, the camera travels between them.

**Duration choices and adaptive clips.** The skill asks for the total length and the longest single generation, and the new
`plan_clips.py` splits the film at safe cuts on the measured narration (`references/duration.md`). `clay_package.py`,
`build_sheet.py` and `assemble.py` read that plan.

**Character dialogue.** `dialogue_sync.py` reserves gaps in the narration for spoken lines, `retime_dialogue.py` corrects a
line that arrives early or late together with its picture, and `assemble.py --dialogue` mixes the voices without overlap,
with white captions for characters (`references/dialogue.md`). The clay starter gained `beatCamera`, `glance` and timed
mouth movement.

**Production sheet.** The Script tab can show and copy the narration as plain text or with ElevenLabs v4 delivery tags; the
page also shows the chosen durations and each character line with its time.

**Clay legend rewritten.** `LEGEND.md` now explains how to adapt it to a new film and carries two copy-ready V4 prompts: one
scene without speech and one with two spoken lines, with the timing measured in that test.

## 1.5.1 — 2026-12-20

**Video tiles copy, never download.** In the production sheet a click on a clay clip now only copies the video file to
the clipboard: through the served page as before, and also when `sheet.html` is double-clicked (the page then calls the
sheet server on `--port`, default 8791; `serve_sheet.py` accepts that one request from a file page and still copies only
media files inside `--dir`). With no server running the tile reads "Not copied" instead of downloading or opening the
clip. Each tile carries the clip's path, so `--inline-media` sheets copy too. The Videos tab text no longer mentions
the server.

## 1.5.0 — 2026-12-20

**First public release.** README with pictures from the test films, MIT `LICENSE`, a Claude Code plugin manifest
(`.claude-plugin/`), an icon and this changelog. Every file is now in English: the clay starter's comments, HUD notes and
clip-check output were translated, and its `LEGEND.md` was rewritten for the current v3 example with the v1.3 prompt
wording (camera and staging plan, position markers, one marker = one subject). The three.js licence ships next to the
bundled library. The version notes moved from `SKILL.md` to this file; the v1.3 lesson is now hard rule 10. No local
paths remain in the references.

## 1.4.0 — 2026-12-10

**Manual hand-off mode and the production sheet.** The skill no longer needs a media connector. The AI writes the script,
the image prompts, the clay previs and the video prompts; the user generates voice, images and clips in their own tools;
everything to copy, attach or check is on one tabbed HTML page (`assets/scripts/build_sheet.py`), with a clay preview the
user approves before any video is made. A click on a reference picture copies it; through `serve_sheet.py` a click on a
clay clip copies the video file itself. See `references/manual-workflow.md`.
Also new: thumbnails (`references/thumbnail.md`). Assets stay on GPT Image 2.6 (Seedream 5.5 drew chibi casts);
thumbnails use Seedream 5.5 with the title written in the prompt.

## 1.3.0 — 2026-12-10

**The prompt, not the clay, keeps dummy shapes out.** Same clay, same sheets, only the wording changed: calling the clay a
"block-out of boxes" whose red figure "is" the hero gave a box-shaped hero in close shots; calling it a "camera and staging
plan" with "position markers", describing each character in organic words, adding the count rule ("one marker is one
subject, nothing without a marker") and writing no block / box / blocky anywhere gave the sheet characters with the clay's
camera and cast. Template v1.3 in `references/prompts-video.md`. Blur the clay; do not reshape it.

## 1.2.0 — 2026-12-10

**The clay is a camera and staging guide only.** With human-like mannequins and a prompt saying "follow it exactly ...
pose", Seedance copied clay shapes (ball hands became giant fists). Now: blocky low-poly stand-ins (Roblox / Minecraft-like
boxes), and the prompt says the boxes only mark positions; anatomy and acting come from the sheets and from the shot list
written in words. One proportion system per cast (all chibi or all proportional), pasted into every sheet prompt.

## 1.1.0 — 2026-12-10

Corrections after studying more reference shorts:
- **Motion is smooth, not stiff**: 3D-like movement (bodies and heads turning with real volume) rendered as flat 2D. The
  1.0 "snaps on 2s" rule is withdrawn.
- **Long travelling shots inside a scene**: scenes of 10-25 s, average shot 4-6 s, signature one-shots of 9-17 s where the
  camera travels from one character to the next; quick cuts only on action beats.
- **Script structure** (`references/script.md`) and **long videos** split into segments (`references/long-form.md`).
- Camera vocabulary with named moves and numbers (`references/camera.md`).

## 1.0.0 — 2026-12-10

First version: the flat hand-inked look written as text-only character sheet and background prompts, a colour-coded
three.js clay previs used as the video reference, Seedance 2.0 prompt templates (Happy Wan and MAGI-2 variants), the
interpenetration check, captions and the cut-timing check.
