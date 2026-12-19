---
name: bang-animation-flatink
description: "Make short narrated 2D animation in a FLAT HAND-INKED TV-cartoon look (one flat skin colour, thin wobbly hand-drawn ink lines, hatched cheek blush and tiny ink texture marks on the skin, caricatured faces, smooth 3D-like motion drawn flat, long travelling camera shots inside each scene, painted atmospheric backgrounds, 2-3 word pop captions) with AI video models. The camera and blocking are NOT left to the prompt: they are animated first as a colour-coded 3D clay previs in three.js and passed to the video model (Seedance 2.0 by default) as the video reference. Covers script writing (80-120 s true-story structure: cold-open hook, stakes, escalation with short dialogue, late name reveal, ironic closing line), character sheets (text-only prompt template, no third-party reference images), background prompts, the clay previs (colour legend, mannequins, smooth motion, travelling one-shots, automatic interpenetration check, frame export), video prompts per model, long videos split into segments, captions and VO assembly. Runs in two modes: with a media connector (the AI generates), or as a manual hand-off where the AI writes the script, the prompts and the clay previs and builds a tabbed HTML production sheet, the user generates the voice, the images and the clips in their own tools, and the AI assembles the final video. Use when the user asks for 'bang-animation-flatink', 'flatink', 'flat ink', 'gaya Zelva', 'kayak Zelva', flat vector cartoon history shorts, 'clay previs', 'gray clay sebagai referensi video', 'production sheet', 'lembar produksi', 'tanpa MCP', or wants AI video whose camera moves follow a 3D blockout. Not for stickman/cut-out puppets drawn in code (bang-animation-stickman), capsule history (bang-animation-capsule), horror (bang-animation-horror), realistic 3D (bang-3d-shorts) or live-action prompts (bang-film)."
license: MIT
metadata:
  author: Bang Tutorial
  author_url: https://youtube.com/bangtutorial
  version: "1.5.0"
  updated: "2026-12-20"
---

# Bang Animation Flatink — flat hand-inked 2D shorts driven by a 3D clay previs

**v1.5.0 · by [Bang Tutorial](https://youtube.com/bangtutorial) · MIT.** What changed in each version: `CHANGELOG.md`.

The look: flat 2D cartoon characters with thin, slightly wobbly hand-drawn ink lines, one flat skin colour with sparse ink
texture marks, caricatured faces, smooth 3D-like movement drawn flat, over softly lit painted backgrounds, with a camera that keeps
travelling through each scene. **Style inspired by Zelva Studio
(<https://www.youtube.com/@ZelvaStudio>)** — see `README.md` for the credit. This skill reproduces the *direction* of the look
from text prompts only and contains none of their assets. **Never use their frames or clips as reference images or videos in
anything you publish.**

Proven on the Grace Darling test (2026-12-10): with the clay previs as video reference, Seedance 2.0 matched every cut to
within ±0.04 s and kept both characters' identities; with prompts alone, orbits and camera moves never came out right.

## Why the clay previs

Video models do not follow camera directions written in a prompt reliably (how far an orbit turns, when it starts, how fast).
They DO follow a reference video almost frame for frame. So:

1. **3D decides the camera and staging**: a colour-coded block-out of boxes (three.js) holds every camera move, framing,
   cut, position, facing and movement timing, locked to the narration. Acting and anatomy are written in the shot list.
2. **AI decides the look**: character sheets + background paintings (image refs) and one style paragraph.
3. The prompt only maps clay colours to references and states the style.

The model copies the clay faithfully, **including its mistakes** (a head sinking into a prop in the clay sinks in the video
too). The clay must be clean and readable.

## Two ways to run

Decide at the start, from the tools in the session and what the user says:

- **Connected:** a media connector is available and the user wants the AI to generate. Follow the workflow table below;
  ask before every paid generation.
- **Manual hand-off:** no connector, or the user generates in their own tools. Same steps, but voice, images and clips
  are made by the user from a **production sheet** the AI builds, and the user approves the clay preview before any clip
  is generated. Stages, file names, the sheet and its scripts: `references/manual-workflow.md`.

Either way the order is fixed: script and narration first, then images, then the clay on the narration timing, then video.

## Workflow

| step | output | gate |
|---|---|---|
| 1. script + VO first | script (80-120 s) → `audio/vo.mp3` + Whisper word times | structure from `references/script.md`; user picks the voices; VO approved before any asset |
| 2. scene + shot list on the VO | scenes (10-25 s) → shots (time, size, action, camera move) | at least four named camera moves per 15 s (`references/camera.md`); one travelling one-shot per scene; quick cuts only on action beats |
| 3. character sheets | one sheet per character (GPT Image 2.6) | text-only template v7 (`references/prompts-image.md`); flat skin, thin wobbly lines, texture marks |
| 4. backgrounds | one painting per location (empty, no people) | `references/prompts-image.md` background block |
| 5. clay previs | `clay/index.html` → `clay_ref.mp4` (silent) | colour legend written; `clay.clipReport()` clean; each shot checked as a contact sheet |
| 6. video | model output (segments for long videos) | `references/prompts-video.md`; total video-ref length within the model limit; `references/long-form.md` for > 15 s |
| 7. check | cut timing vs clay, identity, face rigidity | `assets/scripts/cut_check.py` |
| 8. finish | captioned MP4 with VO | `assets/scripts/captions.py` (pop captions) |
| 9. thumbnail | one 9:16 poster image with the title in it (Seedream 5.5) | `references/thumbnail.md`: close-up, two-line title partly behind the head, title text ≠ video title; check the spelling |

Ask before every paid generation unless the user asked for it directly; state the model, length and credit cost.

## Hard rules (learned the hard way)

1. **Colour-code the clay, never all grey.** One distinct colour per character and per object that has its own reference
   image (character A coral, character B blue, hero prop gold, stairs purple, furniture orange-brown...). The room stays
   grey. Write the colour → reference mapping in the prompt. All-grey clay lets the model swap identities.
2. **Clay must be physically clean.** No body part inside a prop, wall or another body. Run `clay.clipReport()`; fix until it
   returns nothing (tolerance 12 mm). Seated figures sit ON the seat, hands touch props at the surface.
3. **Blocky stand-ins, clay faces two eyes + mouth only.** Figures are Roblox-like boxes with no hand shapes (the model
   copies clay shapes). **Faces:** No eyebrows (small dark brow blocks read as a second pair of eyes). Eyes sit exactly
   on the head surface (never half inside, or one disappears when the head turns). The neck runs up into the head.
4. **Smooth 3D motion, drawn flat.** Animate the clay at the full frame rate with eased moves; heads and bodies turn through
   space with volume. Faces keep their shape while talking (mouth shape changes, no wide grins). Not puppet snaps.
5. **Bold travelling camera, few cuts** (vocabulary in `references/camera.md`: at least four different named moves per 15 s). Scenes of 10-25 s; average shot 4-6 s; one-shots of 9-17 s that push in, pull back and
   dolly across foreground objects to reveal the next character; quick cuts only on action beats; partial orbits 30-90°.
   A previs of short static medium shots gives a timid, choppy video.
6. **Seedance 2.0 limit is the TOTAL of all video references: 15 s.** A 15 s clay alone fits; clay + any style clip fails
   ("Total duration of input videos is too long"). Happy Wan (45 s total) and MAGI-2 (30 s total) take clay + extra clips.
7. **Sheets decide the look.** The video model copies the sheets: flat skin, line weight and face marks must already be right
   in the sheets. Generate sheets from zero with the template; do not "fix" an old sheet by using it as a reference.
8. **Never light a close-up from behind.** A lamp or window between the camera and a face turns the flat skin into shaded,
   tinted skin. Light faces from the front; say the skin stays the same flat colour in every shot.
9. **Prompt style: describe scenes positively and firmly**; say once what each reference is for. Avoid long lists of
   prohibitions.
10. **The prompt, not the clay, keeps dummy shapes out of the video.** Call the clay a "camera and staging plan" with
   "position markers", describe every character in organic words from the sheets, add the count rule ("one marker is one
   subject, nothing without a marker") and never write block, box or blocky in a video prompt. If shapes still leak, blur
   the clay reference; do not reshape it. Template v1.3 in `references/prompts-video.md`.

## Files

| file | what |
|---|---|
| `references/script.md` | script structure (beats, line rules, titles, script → shots) with an original example |
| `references/style.md` | the look in detail: characters, lines, texture marks, backgrounds, motion, camera, captions |
| `references/camera.md` | camera vocabulary: named moves with numbers (push-in, crane, whip pan, crash/snap zoom, dolly zoom, Dutch, orbit, spiral, truck parallax, extreme push-in to the eye…), rules for 9:16 |
| `references/thumbnail.md` | Thumbnail layout rules (close-up, title partly behind the head), prompt with the title rendered by the model, model comparison, code alternative (`assets/scripts/make_thumb.py`) |
| `references/prompts-image.md` | character sheet template v7 (text-only), background template, writing character descriptions, version history |
| `references/prompts-video.md` | video prompt templates (Seedance 2.0 clay-only, Happy Wan / MAGI-2 with style clip), settings, limits, model comparison |
| `references/clay-previs.md` | building the clay: legend, mannequins, faces, smooth motion, travelling camera, clip check, export |
| `references/long-form.md` | videos longer than one generation (e.g. 2 min): segments, VO split, continuity, cost |
| `references/finishing.md` | VO-first, captions spec, cut-timing check, side-by-side comparisons |
| `assets/clay-starter/` | worked clay previs v3 (three.js, 15 s, 3 travelling shots, smooth motion, blocky stand-ins, two characters, two sets) + local three.js + frame-receiving server |
| `references/manual-workflow.md` | the hand-off mode: six stages, what the user sends and gets back, project layout, the production sheet, tested limits |
| `assets/scripts/build_sheet.py` | `spec.json` → `sheet.html`, the tabbed production sheet (Script · Images · Preview · Videos · Assemble); click a reference picture to copy it |
| `assets/scripts/serve_sheet.py` | local server for the sheet: lets a click copy a clay video FILE to the clipboard (a web page alone cannot) |
| `assets/sheet-spec.example.json` | a complete spec for the sheet (three clips) |
| `assets/scripts/word_times.py` | word timings of the user's narration file (Whisper) for shot planning and captions |
| `assets/scripts/clay_package.py` | exported clay frames → `preview.mp4` with narration + one blurred reference clip per video |
| `assets/scripts/assemble.py` | join the user's clips, lay the narration, duck clip audio, loudness, captions → final video |
| `assets/scripts/captions.py` | pop captions (2-3 words) + VO on a finished video |
| `assets/scripts/cut_check.py` | detect cuts in a generated video and compare them with the clay's cut times |
