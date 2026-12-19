# Clay previs (three.js)

The clay is a deterministic three.js page that renders the whole film (all shots, cut to the VO) as untextured coloured clay.
Its MP4 becomes the video reference. Start from `assets/clay-starter/` (worked example v3: 15 s, 3 travelling shots, two characters, two sets, blocky stand-ins).

## Set-up

1. Copy `assets/clay-starter/` into the project as `clay/`.
2. Serve it with the bundled server (static files + frame upload):
   `python clay/serve.py 8770` → open `http://localhost:8770/` (`?t=3.5` freezes at 3.5 s, `?clean=1` hides the HUD).
   In the Claude desktop app add a `.claude/launch.json` entry (`runtimeExecutable: python`, `runtimeArgs: ["<path>/serve.py",
   "8770"]`, `port: 8770`) and use the browser pane.
3. Keys: Space play/pause, ←/→ one frame. API: `clay.setTime(t)`, `clay.clipReport()`, `clay.canvas`, `clay.FPS`, `clay.DUR`.

Output is 720×1280 (9:16), 24 fps. Change `W`, `H`, `FPS`, `DUR` at the top for other formats.

## Colour legend (write it before building)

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

**Blocky low-poly stand-ins, never human-like figures (v1.2).** The video model copies whatever the clay looks like: v2's
human-like mannequins (capsule limbs, ball hands) came back with giant round fists. Build every figure from boxes like a
Roblox / Minecraft avatar: cube head, box torso, box upper and lower arms (the hand is just the end of the forearm box, no
hand shape), box legs, a frustum skirt. Then the model has nothing to copy except position, facing and timing, and draws
anatomy and acting from the sheets and the shot list.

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
- **No hand shapes.** The forearm box ends where the hand is. Keep the camera more than ~0.8 m from the box ends unless
  the shot is a deliberate hand insert (then describe the hands' action in the shot list).
- `pose(p)` sets everything from one object per frame: position, yaw, lean, head yaw/pitch, arm and leg angles, `sit`,
  `gaze`, `lid`, `mouth`.

## Timing

- Shots: an array of `{id, a, b, set, chars(t), cam(t)}` with `a`/`b` = start/end seconds on the VO.
- **Smooth 3D motion**: animate characters at the full frame rate with eased transitions (0.3-0.8 s for head turns, reaches,
  sits) — the reference motion is smooth 3D movement drawn flat, not puppet snaps. The starter (v2) does this:
  `chars(t)` gets the exact local time, changes use `tr()` / `trAng()` / `mix()` (eased). Quick changes (a few frames) are fine
  for expressions and sudden action.

## Camera (long travelling shots, bold moves)

- Plan **scenes** of 10-25 s with 2-5 shots each; average shot 4-6 s; quick 1-2 s cuts only on action beats.
- Build at least one **travelling one-shot** per scene (9-17 s): a camera path through several keyframed positions that pushes
  in to a close-up, pulls back, dollies low across a foreground object and rises on the next character. Use a smooth spline
  (e.g. `THREE.CatmullRomCurve3` for position and look-at target) rather than straight lerps.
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
  await fetch('/frame?i=' + i, { method: 'POST', body: blob }); } return 'ok'; };
await exportRange(0, 180); await exportRange(180, 360);
```

Then:

```
ffmpeg -framerate 24 -i clay/frames/f_%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart clay_ref.mp4
```

The HUD is HTML, not part of the canvas, so frames are clean. Make a second copy with the VO muxed to check timing by ear.

## Contact sheet for review

Render 10 thumbnails into an overlay canvas (`sheet([t1, t2, ...])` helper used in the first project) and screenshot it, or
grab frames from the MP4 with ffmpeg. Check every shot before export: framing, who is visible, faces readable, nothing clipping.

## Stopping block shapes from leaking into the render (Black Bart test, 2026-12-10)

Even in fast mode the boxes leaked in v1 where the camera looked at the block-out from an unusual angle (top-down onto a
figure on a boulder, a very low angle under rearing horses) and the blocks filled the frame. The v2 fix worked for people
and horses:
- **Blur the clay video before upload** (`ffmpeg -vf gblur=sigma=7` at 720 x 1280). Silhouettes, positions and the camera
  move stay readable; the crisp box edges the model would copy are gone.
- **Prompt wording decides the rest** (template v1.3 in `prompts-video.md`): call the clay a "camera and staging plan"
  whose dummies are "position markers", describe each character's real look in organic words, add the count rule, and never
  write block / box / blocky / low-poly, not even as a ban. The earlier fix sentence ("... never boxes or blocky shapes")
  worked once and failed once on the same clay (Bart came back as a box man in close shots). Do not round the mannequins
  to fix a leak: the model copies whatever shape the dummy has; fix the wording.
- **Model natural forms with smooth geometry.** A low-poly icosahedron boulder was still drawn as a faceted polyhedron
  after the blur; use smooth spheres / high-segment shapes for rocks, trees and hills, and keep boxes for people only.
- Say what a vague block is (a "bush" block came back as a cactus): name the plant or object in the colour key.
