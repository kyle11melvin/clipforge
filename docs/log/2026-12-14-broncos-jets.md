# 2026-12-14 — "37 seconds is plenty" (personal, for Threads and Instagram)

Kyle asked how to redo the Nov 2 heart-monitor reel "in a better way" for Threads, then chose a new one for this
week's game instead. Broncos 24, Jets 22 (12/13): the Jets went up 22-21 with 0:37 left, Nix hit Franklin for 37
yards against the blitz, Lutz made the 39-yarder on the final play (ESPN, NBC Sports, Yahoo by web search).

## Premise

The inverse of the heart-monitor reel: a late deficit no longer scares them. He sent a couch photo of the two of
them looking unbothered and a screen recording of the Broncos' "game-winning drive" reel (46 s, 592x1280).

## Build

- `graphics/broncos-jets/comp.html`, from `broncos-pick/comp5.html`, 11.1 s, rendered `--alpha --duration 11.1`
  (without `--duration` the render runs 20 s).
- Footage: recording 21.3–26.4 (the catch) and 41.0–44.4 (the kick), cropped to the clean window
  `crop=522:704:0:172` (this recording is the Reels view: header to y≈135, a notification banner reached y≈170, the
  reel's own banner starts at y≈885, the button column at x>525), scaled to a 1080x1456 card at y=232 on its own
  blur. Audio runs on from 44.4 under the photo.
- Captions are the announcers' words: "Nix lets it rip / up in the air / and caught like a punt / by Franklin." and
  "sweeps the leg / and connects!". Whisper small.en was about 0.3 s early on the catch and about 0.8 s early on
  "connects"; onsets were set from speech energy per 0.1 s.
- Hard cut at 8.5 s, as the ball clears, to the couch photo with one slow push: "37 seconds left?" then
  "That's plenty." in orange. No shake, flash, music or bug.
- Runway not used: both pictures are real. An animated version of the couch photo was offered, not made.
- Review: safe zones, nothing over a face, no repeat device, audio AAC, 8.3 MB. Payoff lands at 8.5 s, past the
  7 s rule, because the announcer's sentence on the catch runs 5 s.
- Page: https://claude.ai/artifact/4yePem7xJrStXUVfHagUQW (Save MP4, cover, frames, footage warning).

## Open

His verdict, and whether the captions match what he hears.
