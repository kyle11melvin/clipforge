#!/bin/bash
# Friday night (2026-12-04): two phone clips with no voice, one alpha layer of type and a glass message card, sounds.
#   1. videos/friday-night/cut.mp4 = clip 1 whole + clip 2 from 3.6 s, graded (see docs/log/2026-12-04-friday-night.md)
#   2. this script -> final-graphics.mp4
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; G="$ROOT/graphics/friday-night"
cd "$ROOT/videos/friday-night"
DUR=16.7; SFX=${SFX:-0.5}
[ -f overlay.mov ] && [ -z "$FORCE" ] || node "$ROOT/src/graphics/render.mjs" "$G/overlay.html" overlay.mov --alpha --workers 3 --duration $DUR
python3 "$ROOT/src/music/chalk.py" sfx.wav "$G/sfx.json" --dur $DUR
ffmpeg -v error -y -i cut.mp4 -i overlay.mov -i sfx.wav -filter_complex "\
[0:v][1:v]overlay=eof_action=pass,format=yuv420p[v];\
[0:a]aformat=sample_rates=48000:channel_layouts=stereo[vo];[2:a]volume=$SFX[fx];\
[vo][fx]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[au]" \
 -map "[v]" -map "[au]" -t $DUR -c:v libx264 -crf 17 -preset medium -r 30 -movflags +faststart -c:a aac -b:a 192k final-graphics.mp4
echo done
