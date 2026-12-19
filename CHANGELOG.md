# Changelog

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
