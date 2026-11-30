#!/usr/bin/env bash
# Harbor holidays (personal account, 2026-11-29). Usage: assemble.sh <workdir>
# workdir holds: work.mp4 (his clip tone-mapped to SDR 1080x1920/30), snow.mp4 (Runway edit of work.mp4 13.7-20.8 s).
# Timeline: 0-3.6 s = clip 0-12.9 s at 3.58x; 3.6-4.4 = the real run-up to his whip pan; at 4.45 the Runway snow shot
# dissolves in inside the whip blur and plays to the end. Sound is the clip's own ambience (9.3 s on) plus a soft air hit.
set -euo pipefail
W="$1"; HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$HERE/../.."
[ -f "$W/overlay.mov" ] || node "$ROOT/src/graphics/render.mjs" "$HERE/overlay.html" "$W/overlay.mov" --alpha --duration 11.4 --workers 3
ffmpeg -v error -y -i "$W/work.mp4" -i "$W/snow.mp4" -i "$W/overlay.mov" -f lavfi -t 0.7 -i "anoisesrc=color=pink:amplitude=0.5" -filter_complex "
[0:v]trim=0:12.9,setpts=(PTS-STARTPTS)/3.5833,fps=30[a];
[0:v]trim=12.9:14.2,setpts=PTS-STARTPTS,fps=30[b];
[a][b]concat=n=2:v=1,tpad=stop_mode=clone:stop_duration=7[real];
[1:v]fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,format=yuva420p,fade=in:st=0.05:d=0.25:alpha=1,setpts=PTS+4.4/TB[snow];
[real][snow]overlay=eof_action=pass[bg];
[bg][2:v]overlay=eof_action=pass,trim=0:11.4,fade=out:st=11.15:d=0.25,format=yuv420p[v];
[0:a]atrim=9.3:20.7,asetpts=PTS-STARTPTS,afade=in:d=0.4,afade=out:st=10.9:d=0.5[amb];
[3:a]bandpass=f=1400:w=1800,afade=in:d=0.3,afade=out:st=0.3:d=0.4,volume=0.35,adelay=4150|4150[air];
[amb][air]amix=inputs=2:normalize=0:duration=first[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$W/final.mp4"
