#!/usr/bin/env bash
# Harbor holidays (personal account, 2026-11-29). Usage: assemble.sh <workdir>
# workdir holds: work.mp4 (his clip tone-mapped to SDR 1080x1920/30), snow.mp4 (Runway edit of work.mp4 13.7-20.8 s).
# Round 2 (Kyle: "get rid of the first scene... just keep the last scene. Also get rid of the text"): only the Runway
# snow shot, from 0.5 s in (after the whip blur), no type. Sound is the clip's own ambience for the same seconds.
# overlay.html is the round-1 type layer, kept for reference and no longer used.
set -euo pipefail
W="$1"
ffmpeg -v error -y -ss 0.5 -i "$W/snow.mp4" -ss 14.2 -i "$W/work.mp4" -filter_complex "
[0:v]fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,fade=in:d=0.2,fade=out:st=6.25:d=0.25,format=yuv420p[v];
[1:a]atrim=0:6.5,afade=in:d=0.3,afade=out:st=6.0:d=0.5[a]" -map "[v]" -map "[a]" -t 6.5 -c:v libx264 -preset slow -b:v 9000k -maxrate 11000k -bufsize 16000k -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$W/final.mp4"
