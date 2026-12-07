#!/bin/bash
# Friday night (2026-12-04), round three: clip 1 only (Maverick shot at half speed), one alpha layer (type, the glass message card, the security camera
# over Maverick), effects, and a Runway music bed (music.mp3, 4 credits) under a little of the room sound.
#   1. videos/friday-night/cut.mp4 = footage/friday-night/sdr/IMG_9600.mp4 with the warmer grade (see the log)
#   2. this script -> final-graphics.mp4 (and final-nomusic.mp4)
set -e
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; G="$ROOT/graphics/friday-night"
cd "$ROOT/videos/friday-night"
DUR=13.76; SFX=${SFX:-0.5}; MUS=${MUS:-0.35}; ROOM=${ROOM:-0}   # round four: the room sound is out (her fussing was audible); GROWL=${GROWL:-0.9}; SNORE=${SNORE:-4}; BARK=${BARK:-1.0}
[ -f overlay.mov ] && [ -z "$FORCE" ] || node "$ROOT/src/graphics/render.mjs" "$G/overlay.html" overlay.mov --alpha --workers 3 --duration $DUR
python3 "$ROOT/src/music/chalk.py" sfx.wav "$G/sfx.json" --dur $DUR
# growl.mp3 and snore.mp3 are Runway sound effects (2 credits each), placed at the growl and the ASLEEP readout
DOG="[4:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay=9480|9480,volume=$GROWL[gr];[5:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay=10400|10400,volume=$SNORE[sn];[6:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay=9880|9880,volume=$BARK[bk];"
ffmpeg -v error -y -i cut.mp4 -i overlay.mov -i sfx.wav -i music.mp3 -i growl.mp3 -i snore.mp3 -i bark.mp3 -filter_complex "\
[0:v][1:v]overlay=eof_action=pass,format=yuv420p[v];\
[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=$ROOM[vo];[2:a]volume=$SFX[fx];$DOG\
[3:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:$DUR,afade=t=in:d=0.3,afade=t=out:st=$(echo "$DUR-1.2" | bc):d=1.2,volume=$MUS[mu];\
[vo][fx][gr][sn][bk][mu]amix=inputs=6:normalize=0:duration=first,alimiter=limit=0.95[au]" \
 -map "[v]" -map "[au]" -t $DUR -c:v libx264 -crf 17 -preset medium -r 30 -movflags +faststart -c:a aac -b:a 192k final-graphics.mp4
ffmpeg -v error -y -i cut.mp4 -i overlay.mov -i sfx.wav -i music.mp3 -i growl.mp3 -i snore.mp3 -i bark.mp3 -filter_complex "\
[0:v][1:v]overlay=eof_action=pass,format=yuv420p[v];\
[2:a]volume=$SFX[fx];$DOG\
[fx][gr][sn][bk]amix=inputs=4:normalize=0:duration=first,alimiter=limit=0.95[au]" \
 -map "[v]" -map "[au]" -t $DUR -c:v libx264 -crf 17 -preset medium -r 30 -movflags +faststart -c:a aac -b:a 192k final-nomusic.mp4
echo done
