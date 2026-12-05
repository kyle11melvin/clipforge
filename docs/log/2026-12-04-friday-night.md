# 2026-12-04 — Friday night, still working (lender account, no voice)

Kyle, Friday evening by voice: "Just dropped a new video on a Friday afternoon where clients ask me to get something
done, and I'm trying to showcase like how I'm still working on a Friday night when I have a toddler next to me. So if
you can hop in that Gmail Drive folder and then create a cool video." Drive `Clipforge/Friday`: two clips, no talking.

## Footage

- `IMG_9600.MOV` (12.4 s, shot 5:43 PM): his desk, the loan file on the left monitor and a chat app on the right, pan
  down to the newborn asleep in the bassinet with his hand rocking it, the dog on the floor, pan back to the monitors.
- `IMG_9601.MOV` (7.9 s): desk again, pan to the bassinet, the baby crying, close.
- Both 4K HLG 60 fps; tone-mapped to 1080x1920 SDR 30 fps in `footage/friday-night/sdr/` (gitignored). Parakeet found
  no words in either, so no transcript, no captions, no `clipforge.mjs build`. He said "toddler"; the footage is a
  swaddled newborn, so nothing on screen says either.

## Build

- `videos/friday-night/cut.mp4`: clip 1 whole, then clip 2 from 3.6 s (a straight cut desk to desk at 12.445 s), mild
  grade (contrast 1.05, saturation 1.12). 16.7 s.
- `graphics/friday-night/overlay.html` + `sfx.json` + `assemble.sh`, the va-limit/stroller-math type devices with no
  cutaways: a scrim darkens the beige wall under the type (sand Playfair small lines, extruded Sora in perspective).
  One new prop: a frosted-glass message card from "Client · Friday afternoon", "Any chance you can get this done
  tonight?", dropping in with a ding and lifting out. Lines, all Claude's and flagged for him: "Friday, 5:43 PM" (the
  clip's own creation time), "Still here.", "and my newest coworker.", "and security." (over the dog), "the file's
  getting done tonight.", "Right after this." on the crying baby, held to the end.
- Sounds: pops, thuds, whooshes, two dings from `chalk.py` (needed `pip install numpy scipy`). Natural room sound kept,
  no music. Levels: ambient mean -34 dB (the cry peaks -6), effects at 0.5 gain mean -31 dB; Claude cannot hear it.
- Cover: `cover.html` on the 4.5 s frame (bassinet in hand, desk behind); `#h2` is the client's line. `cover-frame.png`
  is gitignored (family photos on the desk).
- Page: https://claude.ai/artifact/VoZ8vMasXrhD71vpYRzanu (Save MP4 via the `downloads` capability, caption with Copy,
  two covers, stills, open items). Master `final-graphics.mp4` (37 MB) sent in chat.

## Open

His verdict; the wording of every line; whether the dog line stays; the audio mix; which cover.

## Round two (same night)

Kyle: "Cut the last part, change the lighting a little bit. Also, when you say 'and security' and show Maverick, maybe
pull up some kind of graphic, and then definitely get rid of the last part where she starts crying and you hear the
dishes. I don't want the silence." (The dog is Maverick; the baby is "she".)

- Clip 2 is out; `cut.mp4` is clip 1 alone, 12.45 s, ends on "the file's getting done tonight."
- Grade: warmer and a touch brighter (`eq` contrast 1.07, brightness 0.04, saturation 1.14, plus a red/yellow
  `colorbalance` lift in shadows and midtones); the type scrim went from .82 to .66.
- Maverick's beat (8.5 to 9.55 s): a security-camera frame over the footage (corner brackets, a blinking REC, the clock
  running from 05:43:51 PM, "CAM 02 · HOME OFFICE", scan lines and a vignette), with a glass name tag "Maverick / Head of
  Security" and a mint shield swinging in from the left; all whip off as the pan starts. Pops, a whoosh, a thud, a ding.
- "No silence" read as music: a lo-fi instrumental bed from Runway (`lyria-3-clip`, 4 credits, 91 left; `music.mp3`,
  28.6 s, trimmed to 12.45 with a 1.2 s fade). Mix: music 0.35 (about -23 dB mean), effects 0.6, room sound 0.5; the
  file's mean is -21.7 dB, peak -3.3. `assemble.sh` also writes `final-nomusic.mp4`; the page toggles between the two
  and Save MP4 saves whichever is playing.
- Covers re-rendered on the new grade. Page republished at the same link.

## Round three (same night)

Kyle: "No make it more entertaining when I show Mav do a security dog growling etc." then, mid-build: "Realtors call me on
a Friday night. Is your lender doing this" (the new framing and the closing line).

- The Maverick shot (8.35 to 9.45 on the old clock) now runs at half speed, cut from the 60 fps source so every frame is
  real (`slow.mp4`, 2.2 s); the cut is 13.6 s and everything after it moved +1.1 s.
- Maverick's beat: the camera flickers on, a scanner box sweeps the frame and locks on him with a "K9 UNIT" label, the
  name tag swings in, then a growl with a red MOTION DETECTED flash and a camera shake, then "STATUS: ASLEEP" in mint,
  handwritten zzz (Caveat) drifting up from him and a snore. Growl and snore are Runway sound effects (`growl.mp3`,
  `snore.mp3`, 1.5 s each, 2 credits each; 87 left). The snore came back 20 dB quieter than the growl, so it is mixed
  at 4x (`SNORE=4` in `assemble.sh`).
- The opening card is an incoming call from "Realtor" ("Friday night · incoming call", red and green buttons, the card
  buzzes twice, the green button is pressed at 2.7 s and a 00:00 timer starts), with "Realtors call me" in Playfair
  above it. The time line stays before it.
- Ends on his question: "is your lender / doing this?" extruded over the monitors, held to the end.
- Caption rewritten around his framing; covers re-rendered with his two lines. Page republished at the same link.
- Also on his mind mid-build: a message to Siv about how much he got done today, and whether this was "the thread to
  her dad". This session has no such thread; told him so.

## Round four

Kyle: "Get rid of her crying." The crying clip was already out, so this was her fussing in the room sound of clip 1
(it peaks at -21 dB around 0.9 s). `ROOM=0` in `assemble.sh`: both versions now carry only the music (music version),
the effects, the growl and the snore. Page republished.

## Round five

Kyle, on round four: "That's good, let's just add some more context to it in the empty space above the computer. Say
'I need a preapproval right now.'" and "with the Maverick thing, the security guard, make it a little more aggressive.
I like the sound effect, but do a little bit more."

- The call: rings at 1.2 and 1.7, picked up at 2.1, then the buttons give way to the Realtor's line "I need a
  pre-approval right now." popping in word by word inside the card (Sora, "right now." in terracotta); card out at
  3.75, "Still here." moved to 3.95.
- Maverick: the slowed shot is now 8.35 to 9.6 old (2.5 s), cut 13.76 s, the ending +0.3 s. Growl at 9.5 (MOTION
  DETECTED, red box, a THREAT LEVEL meter rising, a 22 px shake), a Runway snarl-and-bark at 9.9 (`bark.mp3`, 2
  credits, 85 left; INTRUDER ALERT in bigger type, meter pegged CRITICAL, red edge vignette strobing, double shake),
  ASLEEP at 10.4 (meter drains to NONE in mint, zzz, snore), camera off at 10.75. A full-frame red wash was tried in
  the probe and read as a solid tint; the vignette replaced it.
- Mix peaks at 0 dBFS under the limiter; mean -20 dB.

## Round six

Kyle: "No, get rid of the empty wall above, and say 'Hey, can you send me an updated preapproval?'"

- The desk shot (0 to 8.35 s of cut.mp4) is punched in 1.3x on the monitors with ffmpeg `zoompan` (anchor x 125, y 410
  of the full frame), held until the pan starts at 3.3 s and eased back to 1.0 by 4.1 s so the pan to the bassinet is
  untouched. No bare wall above the screens; the call card sits over the monitors.
- The Realtor's line is now "Hey, can you send me an updated pre-approval?" (two lines in the card, Sora 56 px, the
  last two words terracotta), eight pops and a thud.
