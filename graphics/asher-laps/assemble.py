#!/usr/bin/env python3
"""Asher's laps (2026-12-23): a no-text family cut from three phone clips.

  python3 graphics/asher-laps/assemble.py <dir with IMG_9939/9940/9942 .mp4> <out.mp4>

Each shot is a list of (start, end, speed) pieces from one clip. The picture slows where speed < 1
(the clips are 60 fps, so 0.5 is clean at 30 fps); the sound of a shot runs unbroken at real speed
from the shot's first frame for as long as the shot lasts, so nothing is pitched down.
The footage itself stays out of the repo.
"""
import glob, subprocess, sys, os

SRC, OUT = sys.argv[1], sys.argv[2]
def clip(n): return glob.glob(os.path.join(SRC, f"*IMG_{n}.mp4"))[0]

# (clip, pieces, zoom, anchor x, anchor y)  anchors 0..1: where the crop window sits
SHOTS = [
    ("9939", [(0.30, 2.20, 1)], 1.25, 0.15, 0.55),                    # grinning, running at the camera
    ("9940", [(2.90, 4.60, 1)], 1.15, 0.50, 0.15),                    # past Maverick, laughing
    ("9939", [(5.90, 7.60, 1)], 1.00, 0.50, 0.50),                    # round the tree
    ("9939", [(7.60, 7.90, 1), (7.90, 8.80, 0.5), (8.80, 9.15, 1)], 1.20, 0.55, 0.00),  # into her arms
    ("9939", [(11.20, 13.30, 1)], 1.10, 0.50, 0.30),                  # and off again
    ("9939", [(24.60, 26.90, 1)], 1.05, 0.50, 0.40),                  # back for more, arms open
    ("9942", [(0.00, 0.40, 1), (0.40, 1.20, 0.5), (1.20, 4.20, 1)], 1.15, 0.20, 0.10),  # the hug
]

inputs, fc, vlabels, alabels, k = [], [], [], [], 0
for si, (n, pieces, z, ax, ay) in enumerate(SHOTS):
    idx = len(inputs) // 2; inputs += ["-i", clip(n)]
    w, h = 1080 * z, 1920 * z
    scale = (f"scale={int(w)//2*2}:{int(h)//2*2}:flags=lanczos,"
             f"crop=1080:1920:(iw-1080)*{ax}:(ih-1920)*{ay},setsar=1")
    dur = 0.0
    for (a, b, sp) in pieces:
        fc.append(f"[{idx}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps=30,{scale},"
                  f"unsharp=5:5:0.5[v{k}]")
        vlabels.append(f"[v{k}]"); k += 1; dur += (b - a) / sp
    a0 = pieces[0][0]
    fc.append(f"[{idx}:a]atrim={a0}:{a0 + dur},asetpts=PTS-STARTPTS,"
              f"afade=t=in:d=0.04,afade=t=out:st={dur - 0.05}:d=0.05[a{si}]")
    alabels.append(f"[a{si}]")

fc.append(f"{''.join(vlabels)}concat=n={len(vlabels)}:v=1:a=0,format=yuv420p[v]")
fc.append(f"{''.join(alabels)}concat=n={len(alabels)}:v=0:a=1,loudnorm=I=-16:TP=-1.5,aresample=48000[a]")
cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
       "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-r", "30", "-c:a", "aac", "-b:a", "192k",
       "-movflags", "+faststart", OUT]
subprocess.run(cmd, check=True)
print(OUT)
