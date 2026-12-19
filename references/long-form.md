# Long videos (e.g. 2 minutes)

Real episodes run 80-120 s. Video models generate far less per job, so a long video is built from segments that share one
clay timeline, one set of references and one VO.

## Per-job limits

| model | max output per job | video-ref limit | 15 s cost | 2 min estimate |
|---|---|---|---|---|
| Seedance 2.0 std 720p | 15 s | total 15 s (clay segment only) | 67.5 | 8 jobs ≈ 540 credits |
| Happy Wan 720p | 45 s | 10 clips, total 45 s | 30 | 3 jobs × 40 s ≈ 240 credits (scales with seconds) |
| MAGI-2 1080p | 30 s | 5 clips, total 30 s | 37.5 | 4 jobs ≈ 300 credits |

Always quote the real cost with the cost estimator before starting; ask the user first.

## Segment lengths follow the scenes

A segment does not have to be exactly the job maximum. Split where the story cuts, keeping every segment within the limit.
Example for a 60 s video on Seedance 2.0: 15 + 10 + 10 + 15 + 10 s (five jobs) is as valid as 4 × 15 s, and usually better,
because every boundary sits on a scene change.

- Seedance 2.0 takes whole seconds from **4 to 15**: round each segment to a whole second, keeping the boundary on a cut
  (move the cut a few frames if needed, or pad the end of the clay segment with the next frames and trim after generation).
- The clay segment used as the video reference has the **same length** as the segment being generated.
- Cost scales with the seconds generated (Seedance 2.0 std 720p: 4.5 credits per second — 10 s = 45, 15 s = 67.5, checked
  2026-12-10), so splitting by scene costs the same as fixed 15 s blocks: 60 s ≈ 270 credits, 2 min ≈ 540.

## How to split

1. **One master clay** for the whole video: every scene and shot in one `SHOTS` array on the full VO timeline. Run the clip
   check once for the whole film.
2. **Segment boundaries on cuts only.** Never split inside a shot or a travelling one-shot. Prefer scene changes. Each
   segment ≤ the model's limit (Seedance: ≤ 15 s, e.g. 10-15 s).
3. **Export the clay per segment**: frames `a..b` of the master → `clay_seg01.mp4`, `clay_seg02.mp4`, ... (each starts on a cut).
4. **Split the VO at the same boundaries** (cut in a word gap, using the Whisper times) → `vo_seg01.mp3` ... as the audio
   reference of each job. The final film is muxed with the full, uncut VO.
5. **Same references, same order, same prompt header** for every segment: sheets first, then backgrounds, then the colour
   map and the rendering paragraph. Only the shot list part changes per segment (with times relative to the segment start).
6. **Generate segments in parallel**, check each against its clay (`cut_check.py`, contact sheet), regenerate only the bad ones.
7. **Assemble**: concat the segments (`ffmpeg -f concat`), check the joins, then run `captions.py` on the whole film with the
   full VO.

## Continuity checklist at each join

- Same costume details, hair and skin colour on both sides (style drift shows first in faces).
- Lighting / time of day stated in every segment prompt ("night, storm, lamp light").
- A segment that starts mid-scene repeats the location description in its shot list.
- If one segment drifts, regenerate it with the same prompt rather than editing the others to match.

## When a one-shot is longer than the job limit

- Seedance: shorten the move or add a motivated cut (whip pan, pass through a foreground object) at ≤ 15 s.
- Or generate that scene with Happy Wan (up to 45 s per job) and the rest with Seedance; keep the same sheets and prompt
  header so the styles match.

## Worked test: 45 s = 3 segments (Trojan Horse, 2026-12-10)

One master clay (three sets: inside the horse, beach and gate, city at night), exported once (1080 frames) and cut into
three 15 s clay references at the scene cuts; one narrator VO clip per scene; Seedance 2.0 fast with native audio, all three
segments submitted in parallel (3 x 37.5 credits). Cuts inside segments landed within ±0.03 s; joins between segments are
scene cuts, so no continuity seam shows.

Lessons:
- **One extras sheet per side.** A single lineup of Greek soldiers + Trojan townspeople made the model add Greek soldiers to
  the Trojan crowd. Make one extras sheet per faction and send only the one each segment needs.
- **Give the ending room.** "Flames break out on the rooftops" in the last 3 s barely appeared. Big closing events need their
  own seconds in the clay (a held wide shot) and a firm line in the shot list.
- **Native audio can invent lines.** A segment with "no dialogue" still produced a spoken line. Duck or replace the native
  audio of dialogue-free segments under the narrator in finishing (0.15 worked); transcribe each segment's audio to check.
- **A dialogue line may land late** (here +1.3 s). Leave at least 2 s of silence after the narration in a segment with a line.

- **Fast beats standard for block-out clay.** The same three segments on Seedance 2.0 standard (67.5 credits each) were
  worse: in one segment the raw clay boxes leaked into the render (a yellow box horse, teal box people) for 8 s, and in
  another the push-in to the close-up never happened. Standard follows the reference video more literally; fast
  re-draws it. Use fast (37.5 per 15 s) for this pipeline.

## Chaining segments with frames, and re-doing one shot (Black Bart, 2026-12-10)

- **Seamless join across two generations.** Seedance 2.0 takes `start_image` and `end_image` together with the clay video
  and the sheets. Make the clay camera at the end of segment N identical to the clay camera at the start of segment N+1,
  generate N, take its last used frame (`ffmpeg -vf "select=eq(n\,359)"` for 15 s at 24 fps) and pass it as `start_image`
  of N+1 with "The video starts exactly on the given first frame: {what it shows}". The prop and background then match
  across the join (handkerchief on the same bush; before, the next segment drew a cactus). A start image also anchors the
  drawing style: that segment had no dummy shapes at all.
- **Re-generating segment N later:** pass the old last frame as `end_image` ("The video ends exactly on the given last
  frame") so N+1 does not have to be redone.
- **Fix one shot, not the segment.** Cut the clay to that shot (minimum 4 s; keep the next cut inside it), generate 4-5 s
  (fast: 2.5 credits per second), cut the result at its own cut frame and splice it over the old shot at the old cut frame.
  If the lengths differ by a few frames, stretch the new shot with `setpts` (under 10 % is invisible) so the segment stays
  exactly 15 s and the VO stays in sync. Keep the segment's original audio.
- Soft things must move softly in the clay too: a stiff thin box for a falling handkerchief came back as a stiff board;
  a segmented plane with a ripple came back as cloth.
