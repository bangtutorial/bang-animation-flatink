# Camera vocabulary

In this style the characters move little; the **camera does the work**. Every shot is one named move with numbers, and a
15 s segment should use **at least four different moves** (never the same move twice in a row). The moves below are built
in the clay (three.js) and then described with the same words in the video prompt's shot list.

The numbers are starting values from our own tests (Grace Darling, Petrov, Trojan Horse, Black Bart) and from common
2.5D camera presets; `r` = camera distance to the subject (m), `el` = camera elevation (m), durations at 1x speed.

## Basic moves

| Move | What it does | Clay recipe / starting numbers | Prompt words |
|---|---|---|---|
| Push-in | Camera moves toward the subject | `r` 6 → 3 over 2-3 s, `sine.inOut` | "slow push-in" |
| Pull-out reveal | Camera backs away and rises to reveal the place | `r` 5 → 16, `el` 0 → 6 over 2.5 s, `power2.inOut` | "the camera pulls back and rises, revealing …" |
| Truck (left / right) | Camera slides sideways, foreground passes fast | constant lateral speed, look perpendicular | "tracks sideways along …" |
| Truck parallax | Truck with near objects (posts, signs, plants) between camera and subject | keep 1-3 objects within 1-2 m of the lens path | "foreground … whips past" |
| Tilt up / tilt down | Camera stays, aim rotates up from the feet / down from the sky | pitch −0.6 → +0.2 (up) over 1.5 s | "tilts up from his boots to his face" |
| Pedestal up / down | Camera rises / sinks straight, aim level | `el` change 1.5-3 m | "the camera rises …" |
| Crane up / down | Rise/sink combined with a push or pull | `el` 2 → 8 while `r` grows | "crane shot rising over …" |
| Drop from above | Starts high (top-down) and falls to eye level | `el` 30 → 1, `r` 20 → 3 over 2.4 s, ease-out | "the camera drops out of the sky toward …" |
| Orbit | Circles the subject at constant height | 90-180° over 4-6 s; 360° only for a held moment | "orbits around him" |
| Spiral push-in / spiral up | Orbit + push (or + rise) | angle +200°, `r` 6.5 → 4.5, `el` 0.5 → 6 over 3 s | "spirals up around him" |
| Low angle hero | Camera at knee height looking up | `el` 0.3-0.5, pitch +0.4 | "low hero angle from the ground" |
| Dutch tilt | Camera rolled | roll 0.25-0.35 rad (15-20°) | "a tilted, off-balance angle" |
| Whip orbit / whip pan | Very fast turn of the aim (motion blur) to the next subject | 0.3 s, cubic in-out; reads almost as a cut | "a fast whip pan to …" |
| Snap zoom / crash zoom | Sudden lens zoom onto a face or object | fov 40 → 7-13 in 0.35-0.4 s | "a sudden crash zoom onto …" |
| Dolly zoom | Camera moves in while the lens widens (or out while it narrows): subject keeps its size, background stretches | `fov = 2·atan(tan(fov0/2)·d0/d)`, d 5.2 → 2.2 over 1.8 s | "dolly zoom: the street seems to stretch behind him" |
| Impact shake | Short shake on a hit, shot, landing | 0.2-0.4 s, amplitude 3-6 cm, decaying | "the camera jolts with the impact" |
| Wide lens close | Close-up with a wide lens (big nose, stretched room) | fov 60-70 at `r` 0.8-1.0 m | "a wide-lens close-up" |
| Telephoto | Long lens from far: flat background, tight framing without the camera near the subject | fov 9-16 at 2-3 m | "a tight telephoto shot of …" |
| Handheld | Small random sway | 1-2 cm at 5-8 Hz; on for chases, off otherwise | "shaky handheld chase" |

## Signature moves of this style

| Move | Recipe | Use for |
|---|---|---|
| Hook push-in | `r` 10.5 → 5.8 over 1.7 s, `sine.inOut` | the first second of a segment: a hook that starts wide and is already moving |
| Crane-up pull-out reveal | `r` 4 → 14 and `el` 1 → 8 over 2.5-3 s | ends of scenes, revealing where we are |
| Snap push-in | `r` 6 → 3 in 0.35 s, `power3.out` | a punchline, a realisation |
| Extreme push-in to the eye | `r` 9 → 1.6 over 1.2 s, `power2.in` (accelerating), aim at the eye | shock, decision, "he knows" |
| Zoom-blur transition | snap zoom at the end of one shot, cut, snap zoom out at the start of the next | moving between places / times |
| Tilt up from the floor | camera on the ground, tilt from boots to face | a character's entrance |
| Tilt down reveal | starts on the sky/ceiling, tilts down onto the scene | establishing |
| Truck parallax | see above | travel, searching, montages |
| Roll while falling | Dutch roll that grows while the camera drops with the subject | falls, faints, collapses |
| Wide-lens close-up | see above | comic close-ups, threats |

## Rules

- **At least four different moves per 15 s**, mixed shot sizes (wide, medium, close, extreme close), and no move twice in a row.
- **Name the move in the shot list** with the same words as the table ("a fast whip pan to the boulder", "a sudden crash zoom
  onto his face"); the clay carries the exact timing, the words make the model commit to the move.
- **Easing carries the feel**: `sine.inOut` for calm pushes, `power2.in` when the move should hit (accelerate into the eye),
  `power3.out` / cubic for snaps and whips, linear only for constant trucks.
- **Moving subjects:** compute the camera from the subject each frame (ride beside a wheel, chase behind a runner) instead of
  fixed keys; add handheld only there.
- **Narrow frame:** 9:16 at fov 40 shows only ±11.5° horizontally; check that the subject is actually in frame after every
  whip or orbit (render a contact sheet), and lift / slide the camera out when props (horses, wheels) cover the face.
- **Never park the lens near a limb** (see `clay-previs.md`): close framings come from telephoto or crash zoom, not from
  putting the camera next to an arm.

## Clay helper

The worked example (`assets/clay-starter`) keeps `camRig` for spline paths. For the moves above, use per-shot functions that
return `{pos, tgt, fov, roll}` and apply `camera.rotateZ(roll)` after `lookAt`. The 45 s western test (Black Bart)
used all of these in one clay: crane, wheel ride, whip pan, crash zoom, Dutch, orbit, spiral, telephoto, truck and dolly zoom.
