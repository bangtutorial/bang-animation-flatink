# Multiple generations on one master timeline

Use [duration.md](duration.md) for chat choices, planning limits and commands. Use [dialogue.md](dialogue.md) for voice timing. Confirm the current mode, output range, total reference budget, supported lengths and, in connected mode only, the actual quote. Retain the user's selected model and cap. Follow the approval rules in SKILL.md.

## From story to clips

1. Keep scenes, shots and jobs distinct. Build the master shot list around measured narration and planned character windows. A single job can cover several scenes. A scene can span several jobs only at a safe shot boundary. Keep travelling moves and utterances intact. When a shot exceeds the cap, redesign its action or add a motivated reaction or foreground cut, then replan.
2. Lock the plan with `plan_clips.py`. For example, a 60 s master and 30 s ceiling allow 15 + 10 + 12 + 23 s if the boundaries suit the voice. A 30 s output limit does not require two equal jobs. Never round each cut independently. Use the retained `seconds` for the master and `generate_seconds` for the requested video and reference.
3. Animate one master, export the full frame sequence, and run `clay_package.py --plan planned.json` as in [duration.md](duration.md). Check each `clay/clay_vN_ref.mp4`. The preview includes aligned narration, while the video reference is silent. Keep the original narration and timestamps for assembly.
4. After preview approval write one standalone prompt per job. Each prompt starts its clock at zero. Keep recurring cast descriptions, costumes and voice directions consistent. Include only relevant attachments, renumbering images per job. Repeat the location and final pose when continuing a scene. Use the [V4 examples](../assets/clay-starter/LEGEND.md) for staging and sound.
5. Characters speak by default ([dialogue.md](dialogue.md)): generate native character voices, ambience and effects. Keep VO separate. Inspect actual speech before mixing. For padded jobs keep the intended interval and discard excess tail. Use `assemble.py --plan planned.json` with the narrator and words you gave the planner. Include `--dialogue measured.json` unless the film is marked `narration_only`.

## Continuity and repair

- Match sightlines, clothing, prop state, lighting and camera direction across joins. Use adjacent frames as additional references only if supported, authorized and within the input budget.
- A strong visual change can be a foreground wipe. Review frames and listen before deciding that a cut missed its mark. Check that no extra figures or voices appeared.
- A well-framed line may arrive early or late. Adjust intact VO phrases inside measured gaps or retime picture and native sound together on safe non-speaking intervals. Recheck lip movement, sound cues and cuts. Resolve drift before considering a new paid job.
- If a new generation is necessary, isolate the affected clip, retain its approved neighbours and obtain any required approval. Recheck identity and voice continuity. Replace only material that passed review.

## Earlier tests

The Trojan Horse test used three 15 s jobs in Seedance 2.0 Fast. Restricting each lineup to the visible group reduced missing characters. A line landed 1.3 s late in one take. In the Black Bart test, matching a supported first frame to the preceding edit helped continuity. These observations are project-specific. Use current model capabilities and measured audio for each job.
