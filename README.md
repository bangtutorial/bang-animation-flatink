<div align="center">

<img src="icon.png" width="128" alt="Bang Animation Flatink icon">

# Bang Animation Flatink

**An agent skill for narrated 2D shorts in a flat, hand-inked cartoon look, made with GPT Image 2.6, Seedream 5.5 and Muse Video 2.0 and steered by a 3D clay previs.**

[![Version](https://img.shields.io/badge/version-1.8.1-c8902e?style=flat-square)](CHANGELOG.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-3fa34d?style=flat-square)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-1c2a4a?style=flat-square)](#install)
[![three.js](https://img.shields.io/badge/three.js-r187-000000?style=flat-square)](https://threejs.org)
[![Video model](https://img.shields.io/badge/video-Muse%20Video%202.0-6b4bd8?style=flat-square)](#requirements)

Vertical 9:16 true-story Shorts, preset or custom duration. You send a story idea, approve the script, record the narration,
and get a film whose camera moves were planned in 3D instead of guessed from a prompt.

<img src="docs/hero.jpg" alt="Frames from two 45-second test films made with the skill" width="100%">

</div>

---

## Style inspiration (credit)

This video style is **inspired by Zelva Studio**: <https://www.youtube.com/@ZelvaStudio>

- The skill studies the *direction* of that look (flat skin, thin hand-drawn ink lines, hatched blush and ink texture marks,
  smooth 3D-like motion drawn flat, travelling camera, pop captions) and describes it in its own words.
- **No frames, clips, characters, artwork or other assets from Zelva Studio are included in this skill**, and its prompt
  templates work from text only. Do not use their frames or clips as reference images or reference videos in work you publish.
- All rights to Zelva Studio's videos, characters and artwork belong to their owners. This skill is not affiliated with or
  endorsed by Zelva Studio.
- If you publish work made with this skill, crediting the inspiration (for example "Style inspired by Zelva Studio") is a kind
  gesture, not a licence: create your own characters, stories and designs.

## Why

Video models do not follow camera directions written in a prompt: how far an orbit turns, when a push-in starts, how fast a
crane rises. Ask for "a slow 90° orbit" and you get whatever the model likes. They **do** follow a reference video almost
frame for frame.

So this skill splits the work:

1. **3D decides the camera and the staging.** A colour-coded clay block-out in three.js holds every move, framing, cut,
   position and timing, locked to the narration. Each character and each important prop has its own colour.
2. **The AI decides the look.** Text-only character sheets and painted backgrounds give the flat hand-inked style.
3. **The prompt maps colours to references** and directs acting, local camera beats, dialogue and sound. See [two worked V5 examples](assets/clay-starter/LEGEND.md).

In the original lighthouse test Seedance 2.0 matched every cut of the clay within ±0.04 s and kept the characters' identities. With prompts
alone, orbits and camera moves never came out right.

## What you get

- **Script structure** for true-story shorts at the selected duration: cold-open hook, stakes, escalation with short acted lines, a late
  name reveal and an ironic closing line. Narration first: the voice-over is settled before any picture is made.
- **Characters that speak, by default.** Three or four short lines in a 60 s film, voiced by the video model in the
  language of the film, with white captions. You do not have to ask for them; say "narration only" if you want none.
- **The look written down**: one flat skin colour, thin slightly wobbly ink lines, hatched blush and tiny ink texture
  marks, natural proportions and held reactions, one proportion system per cast, painted atmospheric backgrounds.
- **Character sheet and background templates** that work from text only, with a history of earlier templates.
- **Clay previs starter** (three.js, runs offline): colour legend, blocky stand-ins, smooth eased motion, travelling
  one-shots, an automatic interpenetration check over every frame, contact sheets and frame export.
- **Camera vocabulary** with numbers: push-in, crane, whip pan, crash zoom, dolly zoom, Dutch angle, orbit, spiral,
  truck parallax, extreme push-in to the eye, and rules for 9:16.
- **Video prompt templates** for Muse Video 2.0 (clay as a camera and staging plan), with Happy Wan and MAGI-2 variants and a
  measured model comparison.
- **Adaptive clips** follow scene cuts and the measured VO. Choose the total (30/60/90/120 s or custom) and the generation cap (5/10/15/30/45 s or custom) in chat. See [duration planning](references/duration.md).
- **Thumbnails**: close-up poster layout with the title partly behind the head, rendered by the image model.
- **Finishing scripts**: word timings (Whisper), gaps in the narration for the character lines, clay packaging, clip assembly with narration and ducking, 2-3 word pop
  captions, loudness to -14 LUFS, and a cut-timing check against the clay.
- **Production sheet** for the manual mode: one tabbed HTML page with every prompt to copy and every reference to attach.

## How a film is made

The skill runs in two modes. **Manual hand-off** is the default: you generate in your own tools and the agent does everything that is writing or code. **Connected** starts only when you ask for it ("generate it for me", "use the MCP"): the agent then generates through your media connector and checks the quote and your approval before submission. Without that request it never opens a connector, not even to list voices or prices.

| # | You | The agent |
|---|---|---|
| 1 | choose the total and per-job ceiling | writes the script with the character lines, proposes provisional cuts, writes every image prompt, builds the production sheet |
| 2 | record the narration (the narrator only; the video model voices the characters), generate the images, send them back | checks images, opens a gap in the narration for each character line, locks safe cuts on the measured narration, builds the clay, runs the clip check |
| 3 | watch the clay preview and approve it (or ask for changes) | writes one video prompt per clip with the references to attach |
| 4 | generate the clips and send them back | checks native speech and effects, joins clips, fits VO into pauses, burns captions, delivers the final MP4 |

## Gallery

### Clay previs → video

<img src="docs/clay-to-video.jpg" alt="Clay previs frames above the matching frames of the generated video" width="100%">

Top: the colour-coded clay at a moment in the film. Bottom: the same moment in the generated video. Camera angle, framing,
the number of figures and where they stand all come from the clay; the look comes from the sheets.

### Character sheets, props and backgrounds

<img src="docs/sheets.jpg" alt="Character sheets, a prop sheet and background paintings" width="100%">

Generated from text-only prompts with the sheet template. The video model copies them, so the flat look has to be right here.

### Thumbnails

<p align="center"><img src="docs/thumbnails.jpg" alt="Two poster thumbnails" width="560"></p>

Close-up, one expression, one story prop, a two-line hook partly behind the head.

### The production sheet (manual mode)

<p align="center"><img src="docs/production-sheet.jpg" alt="The tabbed HTML production sheet, Videos tab" width="720"></p>

Script · Images · Preview · Videos · Assemble. Click a reference picture to copy it; click a clay clip and the video file
itself is copied (through the small local `serve_sheet.py`), ready to paste into a video tool. Nothing is downloaded.

## Quick start

> *"Use bang-animation-flatink: a 60-second true story about the inventor who was afraid of his own invention."*

> *"Make a 45-second flatink short about the con man who sold the Eiffel Tower. I'll generate the images and clips myself."*

The agent asks for missing duration choices, then provides the script and image prompts. Record the narration, generate the images, send them back, approve
the clay preview, generate the clips from the prompts on the sheet, and send them back for the final cut.

## Install

Bang Animation Flatink follows the open **Agent Skills** layout (a folder with `SKILL.md`, `references/`, `assets/`) and
ships as a Claude Code **plugin**.

### As a plugin (Claude Code)

```
/plugin marketplace add bangtutorial/bang-animation-flatink
```
```
/plugin install bang-animation-flatink@bang-animation-flatink
```

### Manual

```bash
git clone https://github.com/bangtutorial/bang-animation-flatink
```

| Agent | Where it goes |
|---|---|
| Claude Code | `~/.claude/skills/bang-animation-flatink` (Windows: `C:\Users\<you>\.claude\skills\bang-animation-flatink`) |
| Codex CLI · Gemini CLI · Cursor · others | copy into the project and point the agent at `SKILL.md` |

## Requirements

| To... | You need |
|---|---|
| Generate the pictures | GPT Image 2.6 · 2K for lead and group sheets and props; Seedream 5.5 · 2K for painted settings and posters |
| Generate the clips | Muse Video 2.0 with the clay reference and numbered images. Seedance 2.0 Fast is an alternative. |
| Record the narration | any TTS (ElevenLabs or other) or your own voice |
| Build and export the clay | Python 3 and Chrome, Edge or Chromium |
| Time, assemble and caption | Python 3 with numpy and Pillow, ffmpeg, `pip install openai-whisper` |

## Layout

```
SKILL.md                       workflow, two modes, hard rules (read by the agent)
references/
  script.md                    true-story script structure, line rules, an original example
  dialogue.md                  character lines: how many, how to write, time, mix and check them
  style.md                     the look: characters, lines, texture marks, backgrounds, motion, camera, captions
  camera.md                    named camera moves with numbers, rules for 9:16
  prompts-image.md             character sheet template (text-only), backgrounds, version history
  prompts-video.md             video prompt templates, settings, limits, model comparison
  clay-previs.md               building the clay: legend, stand-ins, motion, clip check, export
  long-form.md                 videos longer than one generation
  finishing.md                 narration first, captions, cut-timing check
  thumbnail.md                 thumbnail layout and prompts
  manual-workflow.md           the hand-off mode and the production sheet
assets/
  clay-starter/                worked clay previs (three.js r187 included), legend, frame-receiving server
  scripts/                     word times, narration gaps, clip planning, clay packaging, assembly, captions, cut check, sheet builder and server, thumbnail
  sheet-spec.example.json      a complete production sheet spec
docs/                          README images
```

## Contributing

Issues and pull requests are welcome. Most rules here come from real revisions on real test films; if you add one, say which
failure it prevents. Bump `version` in `SKILL.md` and `.claude-plugin/`, and add a line to `CHANGELOG.md`.

## License

[MIT](LICENSE) © 2026 [Bang Tutorial](https://youtube.com/bangtutorial), for the code and text of this skill only.
three.js is included under its own MIT licence in `assets/clay-starter/lib/LICENSE`. Style inspiration:
[Zelva Studio](https://www.youtube.com/@ZelvaStudio) (see the credit above).
