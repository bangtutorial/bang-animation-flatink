---
name: bang-animation-flatink
description: "Create narrated, flat hand-inked 2D shorts with GPT Image 2.6 character sheets, Seedream 5.5 backgrounds and Muse Video 2.0, using a colour-coded three.js clay camera plan. Characters are flat drawings: one colour per area, solid hard-edged shadows, a one-line nose, thin wobbly ink. Characters speak short lines in native voices by default, also when the user does not ask, with VO gap checks, held reactions and travelling shots. Covers true stories, script, approved narration, clay preview, video prompts, captions, thumbnails and a tabbed HTML production sheet. Manual hand-off by default; generates through a connector or MCP only when the user asks for it. Use for bang-animation-flatink, flatink, flat ink, gaya Zelva, kayak Zelva, cartoon history shorts, clay previs, gray clay sebagai referensi video, production sheet, lembar produksi and tanpa MCP. Seedance 2.0 Fast remains an alternative."
license: MIT
metadata:
  author: Bang Tutorial
  author_url: https://youtube.com/bangtutorial
  version: "1.8.1"
  updated: "2026-12-25"
---

# Bang Animation Flatink — flat hand-inked 2D shorts driven by a 3D clay previs

**v1.8.1 · by [Bang Tutorial](https://youtube.com/bangtutorial) · MIT.** What changed in each version: `CHANGELOG.md`.

The look is a flat 2D drawing over a painted world: one opaque colour per area, shadow only as a solid shape with a crisp edge, a nose that is one ink line, thin wobbly outlines and restrained reactions. Use **GPT Image 2.6** for character and prop sheets, **Seedream 5.5** for backgrounds and thumbnails and **Muse Video 2.0** for animation unless the user selects another model. Keep body poses steady while the camera travels. The V5 label identifies the prompt style only.

**Style inspired by Zelva Studio
(<https://www.youtube.com/@ZelvaStudio>)** — see `README.md` for the credit. This skill reproduces the *direction* of the look
from text prompts only and contains none of their assets. **Never use their frames or clips as reference images or videos in
anything you publish.**

Proven on the Grace Darling test (2026-12-10): with the clay previs as video reference, Seedance 2.0 matched every cut to
within ±0.04 s and kept both characters' identities; with prompts alone, orbits and camera moves never came out right.

## Why the clay previs

Video models do not follow camera directions written in a prompt reliably (how far an orbit turns, when it starts, how fast).
A reference video guides camera and staging. Verify the result against its shot list.

1. **3D decides the camera and staging**: a colour-coded block-out of boxes (three.js) holds every camera move, framing,
   cut, position, facing and movement timing, locked to the narration. Acting and anatomy are written in the shot list.
2. **AI decides the look**: character sheets + background paintings (image refs) and one style paragraph.
3. The prompt maps markers to numbered references and specifies acting, local shot timing, native voices, ambience and effects. Use the two V5 examples in [LEGEND.md](assets/clay-starter/LEGEND.md) after preview approval.

The model can reproduce the staging, **including its mistakes** (a head sinking into a prop in the clay sinks in the video
too). The clay must be clean and readable.

## First step for a new film · duration choices in chat

Before scripting, read `references/duration.md`. Ask only for values the user has not already supplied, in one interactive chat prompt if available. Offer **total finished duration** (30 / 60 / 90 / 120 s or custom) and **maximum per generation** (5 / 10 / 15 / 30 / 45 s or custom). Accept typed answers. Wait for missing values. Do not ask on unrelated tasks, continuation or edits with settings already established. When explicitly delegated, use 90 s and the selected model's limit from `references/duration.md` (Muse Video 2.0: 30 s). Preserve the video model choice separately. Ask nothing about voices, dialogue, accounts, credits or connectors here: characters speak by default.

Save `timing` in spec.json. Adapt shots to the cap. Plan scenes provisionally, then run `assets/scripts/plan_clips.py` on the measured, aligned VO and shot boundaries. Protect dialogue and travelling shots. Multiple scenes may share a clip. Accept shorter clips as needed. The retained durations must sum to the requested total, and every generation must fit both the chosen cap and model limits. Keep the HTML settings read-only and each video prompt self-contained with clip-local times only.

## Two ways to run

**Manual hand-off is the default.** What the user says decides the mode, never the tools that happen to be in the session.

- **Manual hand-off (default):** voice, images and clips are made by the user in their own tools from a **production sheet**
  the AI builds, and the user approves the clay preview before any clip is generated. Stages, file names, the sheet and its
  scripts: `references/manual-workflow.md`.
- **Connected (only on request):** the user asks the AI to generate, or tells it to use a connector, MCP or platform ("generate
  it for me", "generate langsung", "pakai MCP"). Follow the workflow table below; check the quote and obtain approval
  unless the user already requested that generation directly. A request for one job, such as the narration, covers that job only.

"Make a video about ..." is not such a request, and neither is naming a model: that only decides which model the prompts are
written for. **Until the user asks, do not search for, load or call any media connector tool, including read-only ones:
balance, saved preferences, model lists, voice lists, price quotes.** Do not suggest voices, prices or an account from one. Model limits
are in `references/duration.md`.

Choose durations, write the script, approve narration, align the shot plan, check images, build clay and review the preview before video generation. Manual sheets may include image prompts alongside the draft script.

## Direction and sound · use throughout both workflows

**Characters speak by default.** Every film has short lines acted by its characters, voiced by the video model from the prompt, also when the request never mentions dialogue. Write about one line per 15-20 s: 3-4 in a 60 s film, never fewer than two from 30 s up. Put them in the first script the user sees, marked with who speaks. Do not ask whether the user wants them. Leave them out only when the user asks for narration only ("tanpa dialog", "narasi saja"), and then set `"narration_only": true` in spec.json; `plan_clips.py` and `build_sheet.py` stop on a film without lines otherwise.

Read `references/dialogue.md` before scripting. Use the user's duration and language, with distinct voices and native sound effects. Character voices come from the video prompt: never ask the user to record them, choose voices for them or run them through a text-to-speech tool. Keep acted lines out of the narrator recording. Write planned master intervals, exact lines, speakers and delivery under `dialogue_master`. Once the recording exists, `assets/scripts/spread_vo.py` opens a gap for every line. The planner then supplies clip-local `dialogue` and checks the gaps with `dialogue_sync.py`. Keep the original VO and word times.

Use timed camera beats, an extreme reaction insert where motivated, glances and a steady lip-readable hold for each line. A flat face speaks with its mouth shape alone, so keep the speaker close and facing the camera. See `references/camera.md` and `references/clay-previs.md`. The clay MP4 is silent. Explicitly request native audio in dialogue clips. Preserve ambience and effects. After generation measure speech instead of assuming requested times. For drift, use `assets/scripts/retime_dialogue.py` on safe intervals if needed. For voiced scenes use `assets/scripts/assemble.py --plan planned.json --dialogue measured.json` with measured cues, verify speech separation, and listen to the exported mix. Never solve competing voices just by lowering one.

For the Script tab, keep plain narrator text and write scene-specific `vo_cues` as in `references/manual-workflow.md`. Standard is the default. ElevenLabs v4 displays and copies bracketed delivery directions only for the narrator.

## Workflow

| step | output | gate |
|---|---|---|
| 1. script + VO first | script (selected total, narrator text plus the character lines) → `audio/narration.mp3` + Whisper word times | structure from `references/script.md`; manual: hand over the narrator text and wait for the user's audio file, without asking which voice; connected: the user picks the voice; VO approved before any clay or clip |
| 2. scene + shot list on the VO | scenes → timed shots (time, size, action, camera move) | scale camera beats to clip length, about four named moves per 15 s (`references/camera.md`); one travelling shot per scene when feasible; quick cuts on actions or motivated reaction inserts |
| 3. character sheets | GPT Image 2.6 · 2K · 16:9, one turnaround per lead and one lineup per group | text-only V5 templates in `references/prompts-image.md`; one colour per area, at most one solid shadow on the head, one-line nose, about seven heads tall |
| 4. backgrounds | Seedream 5.5 · 2K, one empty painting per location | `references/prompts-image.md` background block |
| 5. clay previs | `clay/index.html` → `clay/preview.mp4` with VO and silent `clay/clay_vN_ref.mp4` files | colour legend written; `clay.clipReport()` clean; each shot checked as a contact sheet |
| 6. video | selected video model, default Muse Video 2.0 · 720p, V5 prompt and approved clay per adaptive clip | `references/prompts-video.md`; total video-ref length within the model limit; `references/long-form.md` for multi-clip work |
| 7. check | cut timing, identity, actual words, speaker, lip sync and VO gaps | `assets/scripts/cut_check.py` |
| 8. finish | mixed VO, dialogue, ambience and pop captions | `assets/scripts/assemble.py` and `references/dialogue.md` |
| 9. thumbnail | one 9:16 poster image with the title in it (Seedream 5.5) | `references/thumbnail.md`: close-up, two-line title partly behind the head, title text ≠ video title; check the spelling |

Connected mode only: quote the model, job length and cost before submission. Obtain approval unless the user already requested that generation directly.

## Hard rules (learned the hard way)

1. **Colour-code the clay, never all grey.** One distinct colour per character and per object that has its own reference
   image (character A coral, character B blue, hero prop gold, stairs purple, furniture orange-brown...). The room stays
   grey. Write the colour → reference mapping in the prompt. All-grey clay lets the model swap identities.
2. **Clay must be physically clean.** No body part inside a prop, wall or another body. Run `clay.clipReport()`; fix until it
   returns nothing (tolerance 12 mm). Seated figures sit ON the seat, hands touch props at the surface.
3. **Blocky stand-ins, clay faces two eyes + mouth only.** Figures are Roblox-like boxes with no hand shapes (the model
   copies clay shapes), except an open palm with fingers on an arm that waves, throws or lies open: without it the hand is missing. **Faces:** No eyebrows (small dark brow blocks read as a second pair of eyes). Eyes sit exactly
   on the head surface (never half inside, or one disappears when the head turns). The neck runs up into the head.
4. **Restrained acting, smooth camera.** Hold clear poses between story beats. Lead reactions with eyes and brows, one character at a time. Keep faces stable through natural turns and hands at their contacts until the next action. Preserve full-frame-rate camera travel.
5. **Bold travelling camera, few cuts** (vocabulary in `references/camera.md`: scale moves to time, typically four per 15 s). When the cap permits, use scenes of 10-25 s, average shot 4-6 s; one-shots of 9-17 s that push in, pull back and
   dolly across foreground objects to reveal the next character; quick cuts on actions or motivated reaction inserts; partial orbits 30-90°.
   A previs of short static medium shots gives a timid, choppy video.
6. **Check generation and input limits separately.** Use the current model and mode, the chosen cap, allowed durations and combined video-reference budget from `references/duration.md`. The 15 s examples do not set a universal limit.
7. **Sheets decide the look.** The video model copies the sheets: flat skin, line weight and face marks must already be right
   in the sheets. A shaded cheek, jaw or nose on the sheet becomes a 3D-looking character in every clip, so reject it there.
   Generate sheets from zero with the template; do not "fix" an old sheet by using it as a reference.
8. **Never light a close-up from behind.** A lamp or window between the camera and a face turns the flat skin into shaded,
   tinted skin. Say that light belongs to the scenery and tints the whole figure evenly.
9. **Prompt style: describe scenes positively and firmly**; say once what each reference is for. Avoid long lists of
   prohibitions.
10. **The prompt, not the clay, keeps dummy shapes out of the video.** Call the clay a "camera and staging plan" with
   "position markers", describe every character in organic words from the sheets, add the count rule ("one marker is one
   subject, nothing without a marker") and never write block, box or blocky in a video prompt. If shapes still leak, blur
   the clay reference; do not reshape it. Template V5 in `references/prompts-video.md`.
11. **No connector without a request.** A media connector or MCP in the session is not permission to open it, not even to
   look up voices, models or prices. Work in manual hand-off until the user asks the AI to generate.
12. **No film without character voices unless the user asked for one.** Earlier versions called the lines optional, and films
   came back with a narrator only. Check four places: the script has the lines, `dialogue_master` holds them, every voiced clip's
   prompt quotes its line with speaker, time and voice, and native audio is on. After generation, transcribe each voiced clip;
   a missing line is a failed clip, not a detail.

## Files

| file | what |
|---|---|
| `references/duration.md` | chat presets, custom values and adaptive clip planning |
| `assets/scripts/plan_clips.py` | scenes and VO to legal whole-second jobs and local cues |
| `references/script.md` | script structure (beats, line rules, titles, script → shots) with an original example |
| `references/style.md` | the look in detail: characters, lines, texture marks, backgrounds, motion, camera, captions |
| `references/camera.md` | camera vocabulary: named moves with numbers (push-in, crane, whip pan, crash/snap zoom, dolly zoom, Dutch, orbit, spiral, truck parallax, extreme push-in to the eye…), rules for 9:16 |
| `references/thumbnail.md` | Thumbnail layout rules (close-up, title partly behind the head), prompt with the title rendered by the model, model comparison, code alternative (`assets/scripts/make_thumb.py`) |
| `references/prompts-image.md` | V5 turnaround and cast prompts (GPT Image 2.6), prop and background templates, sheet review, earlier prompts |
| `references/prompts-video.md` | Muse Video 2.0 V5 drawing, motion and staging prompt, audio directions and model alternatives |
| `references/clay-previs.md` | building the clay: legend, mannequins, faces, smooth motion, travelling camera, clip check, export |
| `references/long-form.md` | adaptive segments, master VO, continuity and repair |
| `references/finishing.md` | VO-first, captions spec, cut-timing check, side-by-side comparisons |
| `assets/clay-starter/` | worked clay previs v3 (three.js, 15 s, 3 shots, timed holds, blocky stand-ins, two characters, two sets) + local three.js + frame-receiving server |
| `references/manual-workflow.md` | the hand-off mode: six stages, what the user sends and gets back, project layout, the production sheet, tested limits |
| `assets/scripts/build_sheet.py` | `spec.json` → `sheet.html`, the tabbed production sheet (Script · Images · Preview · Videos · Assemble); click a reference picture to copy it |
| `assets/scripts/serve_sheet.py` | local server for the sheet: lets a click copy a clay video FILE to the clipboard (a web page alone cannot) |
| `assets/sheet-spec.example.json` | a complete spec for the sheet (three clips) |
| `assets/scripts/word_times.py` | word timings of the user's narration file (Whisper) for shot planning and captions |
| `assets/scripts/clay_package.py` | exported clay frames → `preview.mp4` with narration + one blurred reference clip per video |
| `references/dialogue.md` | timed lines, native sound, VO planning and final checks |
| `assets/dialogue.example.json` | two local speech cues for one 15 s scene |
| `assets/scripts/spread_vo.py` | open a gap in the recording for each character line and fit the narration to the target length |
| `assets/scripts/dialogue_sync.py` | reserve measured VO gaps and remap word times |
| `assets/scripts/retime_dialogue.py` | optional linked picture and sound correction |
| `assets/scripts/assemble.py` | join the user's clips, lay the narration, duck clip audio, loudness, captions → final video |
| `assets/scripts/captions.py` | pop captions (2-3 words) + VO on a finished video |
| `assets/scripts/cut_check.py` | detect cuts in a generated video and compare them with the clay's cut times |
