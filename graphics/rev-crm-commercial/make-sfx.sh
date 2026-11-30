#!/usr/bin/env bash
# The two sounds assemble.mjs expects in ./sfx. *.mp3 is gitignored, so they are rebuilt here.
#   ring.mp3   one burst of a phone ring (440 + 480 Hz with a 22 Hz flutter)
#   typing.mp3 the bundled typing sound cut to 1.4 s for the intake fields
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p sfx
ffmpeg -v error -y -f lavfi -i "sine=frequency=440:duration=0.5" -f lavfi -i "sine=frequency=480:duration=0.5" \
  -filter_complex "[0][1]amix=inputs=2,tremolo=f=22:d=0.7,afade=in:d=0.02,afade=out:st=0.42:d=0.08,volume=2.2" sfx/ring.mp3
ffmpeg -v error -y -i ../../.agents/skills/media-use/audio/assets/sfx/typing.mp3 -t 1.4 -af "afade=out:st=1.2:d=0.2" sfx/typing.mp3
# milestone stings (pre-approved, in contract, clear to close)
python3 -I stings.py sfx && for n in ding yes ctc fanfare; do ffmpeg -v error -y -i sfx/$n.wav sfx/$n.mp3 && rm sfx/$n.wav; done
# sfx/cheer.mp3 is a 5 s crowd cheer generated with Runway (2026-11-30, 5 credits); it is not rebuilt here.
# sfx/ringtone.mp3 is the first 1.25 s of a soft marimba ringtone generated with Runway (2 credits); not rebuilt here.
