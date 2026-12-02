#!/bin/sh
# Records the walkthrough from ../index.html and encodes it.
#   sh make.sh                 no music
#   sh make.sh path/to/bed.mp3 quiet music bed, looped and faded
# Needs Playwright with Chromium, and ffmpeg. Frames go to fr/ (not committed).
set -e
cd "$(dirname "$0")"
rm -rf fr && mkdir fr
node rec.js
N=$(ls fr | wc -l); D=$(awk "BEGIN{print $N/25}")
if [ -n "$1" ]; then
  ffmpeg -y -loglevel error -framerate 25 -i fr/%05d.jpg -stream_loop -1 -i "$1" -t "$D" \
    -filter:a "volume=0.32,afade=t=in:d=1.5,afade=t=out:st=$(awk "BEGIN{print $D-2.5}"):d=2.5" \
    -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart rev-pipeline-walkthrough.mp4
else
  ffmpeg -y -loglevel error -framerate 25 -i fr/%05d.jpg -f lavfi -i anullsrc=r=44100:cl=stereo -t "$D" \
    -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -movflags +faststart rev-pipeline-walkthrough.mp4
fi
echo "rev-pipeline-walkthrough.mp4: $N frames, $D s"
