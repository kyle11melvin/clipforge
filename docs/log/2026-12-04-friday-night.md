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
