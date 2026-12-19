# clay-starter (worked example v3)

A complete colour-coded clay previs from the first flatink project ("Grace Darling", 15 s, 9:16, 24 fps), rebuilt after the
v1.1 corrections: **3 travelling shots instead of 8 quick cuts, smooth eased character motion at full frame rate**.
v3 (v1.2) swaps the human-like mannequins for **blocky low-poly stand-ins** (cube heads, box limbs, no hand shapes):
camera, timing and positions are unchanged, clip check clean.

| shot | time | what |
|---|---|---|
| A | 0-5.7 s | one-shot: the camera orbits down the spiral stairs with GRACE (coral), drops low across the table edge (foreground) and rises into a two-shot with WILLIAM (blue) seated at the table, who looks up and smiles |
| B | 5.7-10.9 s | one-shot: close on William's hands at the big lamp (gold), pulls back to reveal Grace, swings around the lamp, slips out through a gap in the glass; William turns away from Grace, then points at the sky and Grace looks up |
| C | 10.9-15 s | close-up of Grace through the glass, slow push-in while her eyes narrow |

- `index.html` – the whole previs. Edit the `SHOTS` array (one entry per shot: `a`/`b` seconds, `set`, `chars(t)`, `cam(t)`;
  both receive the time LOCAL to the shot), the set builders (`room`, `lamp`) and the `Mannequin` class. Helpers: `tr()` eased
  transition, `trAng()` eased angle, `mix()` eased arrays, `camPath()` Catmull-Rom camera path through timed keys,
  `gracePosA()` shows how to drive the camera from a character's position.
- `serve.py` – static server + `POST /frame?i=N` writes `frames/f_NNNN.png` for export.
- `LEGEND.md` – colour legend and prompt mapping of the example (write one per project).
- `lib/` – three.js r187 (MIT), loaded locally so the page works offline.

Console API: `clay.setTime(t)`, `clay.sheet([0.5, 2, 4])`, `clay.clipReport()`, `clay.canvas`, `clay.FPS`, `clay.DUR`,
`clay._cam` / `clay._grace` / `clay._will` for debugging positions.

Lessons from building it: add every set piece the figures pass (the stair rail was missing from the first check and Grace
walked through its bottom post — the rail now starts at the second step and her exit path curves away from the stairs); `cam()` gets local shot time (a camera "stuck" on its first key means absolute times were used);
turn a character away from the person beside them or their arms sweep through that person (`clipReport` catches it); in 9:16
keep two-shots far enough back (the horizontal field is only ~23° at fov 40) or one character falls off the edge.
