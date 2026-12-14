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

## Verdict on that cut

"Not gonna lie that is absolutely terrible." Asked what and which way: all of it, start over, commercial style with
Runway. Read: a soft screen recording in a box with captions that repeat the announcer and a flat photo is not a
piece, and none of the Runway work he had asked about was in it. `comp-v1-rejected.html` is that cut.

## Second build: "They pull it off. Every time." (19.6 s)

- His Nov 2 premise (the game wrecks him, the kid is fine, they pull it off) in the bye-week-baby shape, with no
  heart monitor. One living room, one camera behind the couch, the two of them from behind, the game on the wall TV.
- Runway had 15 credits. Master room shot with `nano-banana-3` 1K 9:16 from his couch photo as the look reference
  (4 credits), prompted for a chroma-green TV screen. Poses edited from the master by task id: hands on head and
  arms up with `nano-banana-3` (4 each), face in hands and pointing with `muse-image` (1 each). Muse held the room as
  well as nano-banana and came back larger (1097x1920). 14 credits spent, 1 left. No generated video: no budget.
- The green is keyed to alpha in PIL inside the TV's bounding box only (`k-*.png`), and the footage sits behind the
  still, so the raised arms pass in front of the screen. TV frames: `tv/f%04d.jpg`, a 522x299 window of the recording
  (y=375 for the catch, panned 250→380→172 for the kick), recording 19.2–26.4 then 40.0–46.7.
- Poses land on what he sees: nervous at "Rush is coming" (1.2), pointing as the ball arrives (3.55), face in hands
  when the kick is set (7.35), arms up as it clears (11.15). One continuous slow push so stills stay registered.
- Paper strip above the TV: "Down one. 21 seconds left." (the footage's own bug reads 2nd & 10, 0:21), then the
  announcers' words. Compact text-only bug on the couch back (Wikimedia refused the Jets logo): NYJ 22, DEN 21 → 24 FINAL.
- Ends on his real couch photo, slow dissolve and push: "And somehow they pull it off. Every time."
- Sound: the two calls from the recording; `src/music/jets_couch.py` adds an air and an exhale on the dissolve and a
  quiet swell under the photo (`swell`), or nothing (`none`). Both versions are on the page.
- Review: safe zones, nothing over a face, real score and clock, no repeat device. The lower 40% of the frame is the
  couch back, under the Reels chrome.
- Page (same link, republished): https://claude.ai/artifact/4yePem7xJrStXUVfHagUQW

## Crowd (same day)

He sent a second recording (a fan's stadium video of the catch and the kick, 18.7 s) and said the crowd is "very
very, very loud when this happens". No words in it; loudness jumps about 10 dB at 11.0 s (the catch) and again at
17.6 s (the kick, cut off after a second). Mixed in at -4 dB: recording 10.5-14.5 from 3.2 s, 17.3-18.65 from 10.9 s
crossfaded into 11.3-14.7 as the sustain under the win, out under the photo. The picture is not used: it carries a
betting-brand watermark and someone's post as an overlay.

## His verdict on the second build, and two fixes

"There you go much more creative". Two notes:

- **Scoreboard**: "more like the Fox Sports or Fox NFL scoreboard with times also". Rebuilt in the layout of the
  broadcast one visible in his recording: road team block on the left (DEN, orange), a middle column with down and
  distance on the possession colour over quarter | clock on black, home block on the right (NYJ, green). Text
  abbreviations, no logos. The clock runs, on the values read off the recording: 0:21 at the snap to 0:16 when
  Franklin is down, 0:03 to 0:00 on the kick, then FINAL.
- **Pointing**: "I'm pointing at the wrong thing". The old pose pointed at the bottom right of the TV while the catch
  played on the left. New pose from Runway (the last credit, the cheap model, edit of the master still by task id):
  arm up at the left half of the screen. The TV in that pose is punched in 1.3x and offset (`z` on the pose) so
  Franklin sits at the fingertip. Check where a pose points against what the TV shows at that moment before rendering.

His message ended "I don't know if you can have audio volume or" and cut off; asked him to finish it.

Runway balance is now 0.

## Third round

"Pretty good", two more notes:

- **The kick pose**: head in his hands "looks like I have my head down like we just lost". He understood the idea
  (too nervous to look) but from behind it reads as defeat. Swapped to the hands-on-head pose, eyes on the TV, as a
  stand-in. A "can't watch" pose seen from behind has to keep the head up.
- **The ending photo**: "it's a real picture but it doesn't look anything like the video", wants it cleaned up with
  Gemini or Runway. Runway is at 0 credits. A colour match in PIL looked bad and was dropped. The Canva connector can
  generate from a reference, but this container cannot reach canva.com to upload or download a full-size file. The
  delivery page carries a copy-ready Gemini prompt for a matching front shot from his couch photo; waiting on that
  image or on Runway credits.

He made the end shot in Gemini from the page's prompt and sent it back (front view on a cream couch, warm lamp,
both smiling). It is the ending now (`end.jpg`, not in git), with the closing line moved above their heads
(top 285) because the faces sit lower in this frame.

## Open

His verdict on this version; a proper new kick pose once a generator is available, and whether the quoted lines match what he hears.
