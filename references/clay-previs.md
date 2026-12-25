# Clay previs (three.js)

The clay is a deterministic three.js page that renders the whole film (all shots, cut to the VO) as untextured coloured clay.
Export one blurred silent reference per locked job and a sharp master preview with narration. Start from `assets/clay-starter/` (worked example v3: 15 s, 3 travelling shots, two characters, two sets, blocky stand-ins).

## Set-up

1. Copy `assets/clay-starter/` into the project as `clay/`.
2. Serve it with the bundled server (static files + frame upload):
   `python clay/serve.py 8770` → open `http://localhost:8770/` (`?t=3.5` freezes at 3.5 s, `?clean=1` hides the HUD).
   In the Claude desktop app add a `.claude/launch.json` entry (`runtimeExecutable: python`, `runtimeArgs: ["<path>/serve.py",
   "8770"]`, `port: 8770`) and use the browser pane.
3. Keys: Space play/pause, ←/→ one frame. API: `clay.setTime(t)`, `clay.clipReport()`, `clay.canvas`, `clay.FPS`, `clay.DUR`.

Output is 720×1280 (9:16), 24 fps. Change `W`, `H`, `FPS`, `DUR` at the top for other formats.

## Colour legend (write it before building)

Use [LEGEND.md](../assets/clay-starter/LEGEND.md) for examples. Record the working map before clay. After approval include only the visible subjects and renumber the attached images per clip.

| clay colour | stands for |
|---|---|
| coral red `#e07a6a` (dark `#a94c40` for hair/shawl) | character A |
| blue `#5b8fd6` (dark `#35609f` for cap/beard) | character B |
| gold `#e3c04f` | the hero prop with its own reference (e.g. the lighthouse lamp) |
| purple `#9a7bd0` | a distinctive set piece (e.g. spiral staircase) |
| orange-brown `#c88a4e` | furniture |
| green `#6fbf73` | small hand prop (e.g. book) |
| teal `#4fb6b6` | windows / openings that must stay in place |
| grey | the room itself (walls, floor, ceiling, shelves) |

Rules: every character and every object that has its own reference image gets its own colour; colours far apart in hue;
the darker shade of the same hue for a character's hair, hat or beard. Save the legend as `clay/LEGEND.md` and paste the
mapping into the video prompt.

## Mannequins

**Blocky low-poly stand-ins, never human-like figures (v1.2).** The video model can imitate the clay geometry. v2's
human-like mannequins (capsule limbs, ball hands) came back with giant round fists. Build every figure from boxes like a
Roblox / Minecraft avatar: cube head, box torso, box upper and lower arms (the hand is just the end of the forearm box, no
hand shape), box legs, a frustum skirt. Use the prompt to assign appearance to the approved sheets and acting to the shot list.

`class Mannequin` in the starter: hips → spine → neck → head, shoulders → elbows → (hand pivot), hips → knees → feet.
Silhouettes must say who is who even in grey: skirt vs trousers, bun block vs cap, beard block, broad vs slim shoulders.

- Face = **two small dark squares + one mouth bar** on the front of the head cube, nothing else. No brows. `placeOnHead`
  puts them on the face plane (in front of a beard block), so they never sink in; narrowing scales them vertically.
- Mouth shapes: closed line, smile arc, frown arc, O. Talking = O opening/closing on syllables, head and jaw locked.
- The neck mesh runs from the shoulders up into the head centre, so the head never floats.
- **Boxes alone do not stop shape copying (v3 test).** With box arms and a "camera guide only" prompt, Seedance turned the
  forearm box ends near the camera into square box fists, and timing loosened (one cut 0.85 s late). The model reads the
  clay as structure: whatever is big in the foreground is drawn with that shape. So keep limbs out of the foreground of
  the clay camera (or drop the arms from figures that are close to the lens and describe their gestures in the shot list).
- **No hand shapes, except on an open hand.** The forearm box ends where the hand is. An arm that waves, stops someone, throws or lies open gets a flat palm slab with four finger bars and a thumb in a pale tint of the body colour, for that shot only. In the market film (2026-12-24) a waving arm and two fallen arms ended in bare boxes and came back without hands in three shots; with palms in the clay every hand was complete. Keep the camera more than ~0.8 m from the box ends unless
  the shot is a deliberate hand insert (then describe the hands' action in the shot list).
- `pose(p)` sets everything from one object per frame: position, yaw, lean, head yaw/pitch, arm and leg angles, `sit`,
  `gaze`, `lid`, `mouth`.

## Timing

- Shots: an array of `{id, a, b, set, chars(t), cam(t)}` with `a`/`b` = start/end seconds on the VO.
- **Smooth 3D motion**: animate characters at the full frame rate with eased transitions (0.3-0.8 s for head turns, reaches,
  sits) — the reference motion is smooth 3D movement drawn flat, not puppet snaps. The bundled starter does this:
  `chars(t)` gets the exact shot-local time, changes use `tr()` / `trAng()` / `mix()` (eased). Quick changes (a few frames) are fine
  for expressions and sudden action.

## Dialogue blocking

Use `references/dialogue.md` for measured gaps. Match each speaker to a unique marker and plan distinct seated eyelines. Replace repetitive idle motion with a neutral pose, eye lead, one purposeful gesture, then a held pose. Keep non-speakers still or stagger their reactions. Preserve the full frame rate and weight of actual action.

In the starter, fill `DIALOGUE` with the planned cues before frame export and adapt the cast passed to `applySpeech`. The helper uses master seconds in `setTime`. Add the clip offset to all three times in every beat as well as start/end when building a multi-clip master, or pass local time and only that clip's cues. Never reset at a shot cut. The camera function uses shot-local time. `glance(t,start,end,amount)` returns a horizontal gaze offset. Keep the mouth and gaze on the head surface. Each syllable uses [open,peak,closed]. Example for an isolated 15 s scene:

```js
const DIALOGUE = [
 {speaker:'Dealer in camel',start:4.40,end:5.25,beats:[[4.40,4.55,4.64],[4.66,4.74,4.82],[4.84,4.98,5.09],[5.09,5.16,5.25]]},
 {speaker:'Poisson',start:13.90,end:14.85,beats:[[13.90,14.06,14.23],[14.32,14.60,14.84]]}
];
// After posing, before rendering, replace the sample cast with the actual actor objects.
applySpeech({'Dealer in camel':dealer, Poisson:buyer, Elder:elder, Ginger:ginger, Sideburns:sideburns}, t, DIALOGUE);
```

Check the face and hand positions at both ends of every hold and on syllable peaks. Run the full collision report. Show a preview with reserved gaps and list the planned lines. Native voices arrive at the video stage.

## Camera (long travelling shots, bold moves)

- Use the locked shot boundaries. Scale the camera work to the available time. A long travelling shot may cover several phrases and include a stable speaking hold. Quick inserts serve actions or reactions.
- Use `camPath` for curved travel, `beatCamera` for precisely timed arrivals and holds. A foreground pass can reveal a new speaker. Keep eyes and lips visible throughout a line.
- Shot sizes change inside the shot as the camera moves (wide → medium → close-up → extreme close-up → back out).
- `orbit(center, radius, angle, height)` for partial orbits (30-90°).
- Keep the camera inside rooms (check radius against walls and window frames); a camera that ends behind a window post or
  inside a prop shows a grey frame.
- In 9:16 the horizontal field is narrow (~23° at fov 40): put the hero prop at the frame edge and characters in the middle.

## Interpenetration check (mandatory)

The video model copies clay mistakes (a head inside the lamp in the clay became a head inside the lamp in the video).
`clay.clipReport()` samples the surface points of every visible figure in every frame and measures how deep they are inside:
the hero prop (rotational profile function), furniture meshes, the other figure's body meshes (sphere / capsule / cylinder /
box tests in local space), and the walls. Thin set pieces are tested the other way round: sample points along them (the stair
handrail helix, its posts, the centre pole) are tested for being inside the figures' meshes. **Every set piece a figure walks
past must be in the check** — the first v2 had a stair rail post right in Grace's exit path (245 mm) that the check missed
until the rail was added. It returns lines like
`B one-shot: lamp -> window | William -> lamp: 36 frames, deepest 114 mm (from 5.71 s)`. Fix poses or positions until it returns `[]`.

Typical fixes: move the figure back and bend the elbows so hands touch the surface; raise seated hips onto the seat; separate
figures who lean toward each other.

## Export

In the page console:

```js
window.exportRange = async (a, b) => { for (let i = a; i < b; i++) { clay.setTime(i / clay.FPS);
  const blob = await new Promise(r => clay.canvas.toBlob(r, 'image/png'));
  const res = await fetch('/frame?i=' + i, { method: 'POST', body: blob }); if (!res.ok) throw Error('Frame '+i); } return 'ok'; };
const frames = Math.round(clay.DUR * clay.FPS);
for (let a = 0; a < frames; a += 180) await exportRange(a, Math.min(a + 180, frames));
```

Set the master DUR to the approved total and export to a fresh frame directory. Use `clay_package.py --plan planned.json` with the same frame rate and the aligned narration, as in [duration.md](duration.md). The HTML HUD stays out of frames. Review the sharp master with VO and send only the individual silent, blurred references to the video model.

## Contact sheet for review

Render the key frames with `clay.sheet([t1, t2, ...])` and screenshot it, or
grab frames from the MP4 with ffmpeg. Check every shot before export: framing, who is visible, faces readable, nothing clipping.

## Stopping block shapes from leaking into the render (Black Bart test, 2026-12-10)

Even in fast mode the boxes leaked in v1 where the camera looked at the block-out from an unusual angle (top-down onto a
figure on a boulder, a very low angle under rearing horses) and the blocks filled the frame. The v2 fix worked for people
and horses:
- **Blur the clay video before upload** (`ffmpeg -vf gblur=sigma=7` at 720 x 1280). Silhouettes, positions and the camera
  move stay readable; the crisp box edges the model would copy are gone.
- **Prompt wording decides the rest** (template V5 in `prompts-video.md`): call the clay a "camera and staging plan"
  whose dummies are "position markers", describe each character's real look in organic words, add the count rule, and never
  write block / box / blocky / low-poly, not even as a ban. The earlier fix sentence ("... never boxes or blocky shapes")
  worked once and failed once on the same clay (Bart came back as a box man in close shots). Do not round the mannequins
  to fix a leak: the model copies whatever shape the dummy has; fix the wording.
- **Model natural forms with smooth geometry.** A low-poly icosahedron boulder was still drawn as a faceted polyhedron
  after the blur; use smooth spheres / high-segment shapes for rocks, trees and hills, and keep boxes for people only.
- Say what a vague block is (a "bush" block came back as a cactus): name the plant or object in the colour key.
