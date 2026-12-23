# 2026-12-23 — Asher's laps (personal account, family cut)

**Asked:** three phone clips of Asher running laps round the house with Maverick and into Sivonna's arms by the
tree. "Can you make this into a cool cut clip?"

**Built:** `graphics/asher-laps/assemble.py` — a 17 s no-text cut, seven shots: running at the camera, past
Maverick, round the tree, into her arms (0.5x), off again, back with her arms open, the long hug (0.5x) ending
on her smile to the camera. Per-shot zoom and anchor crop the kitchen counter out of the foreground. The sound
of each shot runs unbroken at real speed while the picture slows, so nothing is pitched down. No music, no type
(the 2026-11-29 harbor lesson: "a cool shot/cut" means the footage, not a format around it).

**Notes for next time**
- Chat attachments arrive as 720x1280 H.264 SDR at 60 fps, not the 4K HLG originals: fine for 0.5x slow motion,
  soft at 1080x1920. Ask for the Drive originals when sharpness matters.
- The footage stays out of the repo; the script takes the clips folder as its first argument.

**Delivered:** private page with Save MP4, a caption draft, a clean cover frame (no headline: nothing is spoken)
and six stills. https://claude.ai/artifact/2avdxDHJ6EvbVNomW4SEh3

**Round 1 verdict: "That is an awful cut. Really pathetic."** Asked what missed, he picked: boring with no energy,
slow motion and sound off, and "no good piece together". The first cut cross-cut seven trims from different takes
and ran the hugs at 0.5x with the sound left at real speed, so the laughing drifted off the picture.

**Round 2 (v2 in `assemble.py`):** 19.6 s, three laps, each an unbroken take that speed-ramps (2x through the
running, real speed for the grin and the hug), a snap punch-in on the first hug, a slow push on the last. No slow
motion; every piece's sound is the same span at the same speed (`atempo`), so it cannot drift. The stretch of
9939 where the counter hides him (3.0-5.4) is dropped inside the fast section.

**Verdict on round 2:** not in yet.
