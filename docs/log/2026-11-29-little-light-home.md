# 2026-11-29 — A Little Light Home (family animated short, not a social post)

Kyle asked for a two-minute animated short for his kids, twelve ten-second shots, 16:9, about five young dinosaur
friends carrying a lost firefly home. Personal project, nothing to do with the lender account or Coastal Money.

## What was built

- `graphics/little-light-home/` — the whole film as one HTML composition (`comp.html`, 1920x1080, `seek(t)`).
  - `bg/` four painted plates (sunset valley, stream crossing, fern clearing, grove from above). Each shot is a 16:9
    camera rectangle moving over a plate; everything in a shot is placed in plate pixels.
  - `art/` ten character drawings (five original characters, two poses each) and the lineup.
  - `rig.py` + `rigs/*.json` — turns one flat drawing into a puppet: soft weight maps per "bone" (a polygon, a feather
    and a gradient), an eyes-closed copy for blinks, all packed as data URLs into `chars/<name>.js` (gitignored;
    rebuild with `for f in rigs/*.json; do python3 rig.py $f; done`). WebGL cannot read `file://` images, hence data URLs.
  - `puppet.js` — WebGL shader that bends the drawing by the bones (inverse warp, four fixed-point steps), with a
    tint for dusk scenes. It renders each puppet only as large as it appears on screen; at full art size the film
    rendered at about half a frame a second.
  - `poses.js` — walk (four legs, two legs), idle, fly. `gridview.py` draws a labelled grid for placing rig points.
  - `render-par.mjs` — renders a slice of frames, so four browsers share the work (2,880 frames at 24 fps).
  - `soundtrack.py` — original lullaby in D (3/4, 72 bpm, four bars per shot) with stream, breeze, splash, crickets
    and firefly chimes, numpy only.
- Output in `videos/little-light-home/` (gitignored): `a-little-light-home-1080p.mp4` and a 720p copy for the page.

## What Kyle asked for and what happened

- He wanted the actual Land Before Time characters. ChatGPT's image generator blocked them, and I would not reword
  prompts to get around that. He took the alternative: five original characters of the same kinds of dinosaur in the
  same late-1980s cel style. ChatGPT made a lineup first, then the ten poses from it, which kept them consistent.
- ChatGPT's "transparent" PNGs look like a black ground with a coloured glow on a phone; the alpha is real and fine.
- No speech tools here, so the film has no dialogue. Canva's video generator is connected but tops out at 30 s and
  720p and would not keep characters consistent, so it was not used.

## For next time

- One side view per character is enough for a walk; a three-quarter "acting" pose covers the close-ups.
- Big bone angles (over about 0.25 rad) tear the drawing. Swap to the other pose instead of bending further.
- The delivery page takes at most a 20 MiB video asset, so the page carries a 720p copy and the 1080p goes in chat.
