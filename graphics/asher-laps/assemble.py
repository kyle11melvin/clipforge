#!/usr/bin/env python3
"""Asher's laps (2026-12-23): a no-text family cut from three phone clips.

  python3 graphics/asher-laps/assemble.py <dir with IMG_9939/9940/9942 .mp4> <out.mp4>

v2, after "awful ... boring, slow-mo and sound off, no good piece together": no slow motion. Each lap is one
unbroken take that speed-ramps (fast through the running, real speed for the laugh and the hug), with a snap
punch-in on the hug and a slow push on the last one. The sound of every piece is the same span of the take at
the same speed (atempo, pitch kept), so picture and sound never drift. Footage stays out of the repo.
"""
import glob, subprocess, sys, os

SRC, OUT = sys.argv[1], sys.argv[2]
def clip(n): return glob.glob(os.path.join(SRC, f"*IMG_{n}.mp4"))[0]

# (clip, start, end, speed, zoom from, zoom to, anchor x, anchor y)
P = [
    # lap one: the grin, the chase round the tree, the leap, the escape (one take)
    ("9939", 0.20, 2.00, 1.0, 1.25, 1.25, 0.15, 0.55),
    ("9939", 2.00, 3.00, 2.0, 1.15, 1.15, 0.50, 0.00),
    ("9939", 5.40, 7.50, 2.0, 1.00, 1.00, 0.50, 0.50),   # 3.0-5.4 is behind the counter
    ("9939", 7.50, 7.90, 1.0, 1.00, 1.00, 0.50, 0.50),
    ("9939", 7.90, 10.40, 1.0, 1.25, 1.35, 0.80, 0.55),
    ("9939", 10.40, 13.60, 2.0, 1.15, 1.15, 0.40, 0.20),
    # lap two: flat out past Maverick and the crawl-dive (one take)
    ("9940", 2.60, 4.60, 1.0, 1.15, 1.15, 0.50, 0.15),
    ("9940", 4.60, 5.60, 2.0, 1.15, 1.15, 0.50, 0.15),
    ("9940", 5.60, 8.60, 1.0, 1.15, 1.25, 0.20, 0.40),
    # lap three: back with her arms open, then the hug
    ("9939", 24.20, 26.90, 1.5, 1.05, 1.05, 0.50, 0.40),
    ("9942", 0.00, 4.40, 1.0, 1.20, 1.32, 0.25, 0.25),
]

files = sorted({p[0] for p in P}); inputs = []
for n in files: inputs += ["-i", clip(n)]
fc, vl, al = [], [], []
for k, (n, a, b, sp, z0, z1, ax, ay) in enumerate(P):
    i = files.index(n); d = (b - a) / sp
    z = f"({z0}+({z1}-{z0})*t/{d})" if z1 != z0 else f"{z0}"
    fc.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps=30,"
              f"scale=w='trunc(1080*{z}/2)*2':h='trunc(1920*{z}/2)*2':flags=lanczos:eval=frame,"
              f"crop=1080:1920:(iw-1080)*{ax}:(ih-1920)*{ay},setsar=1,unsharp=5:5:0.5[v{k}]")
    tempo = ",".join(f"atempo={x}" for x in ([2.0, sp / 2.0] if sp > 2 else [sp]))
    fc.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{tempo},"
              f"afade=t=in:d=0.008,afade=t=out:st={d - 0.008}:d=0.008[a{k}]")
    vl.append(f"[v{k}]"); al.append(f"[a{k}]")
fc.append(f"{''.join(vl)}concat=n={len(P)}:v=1:a=0,format=yuv420p[v]")
fc.append(f"{''.join(al)}concat=n={len(P)}:v=0:a=1,loudnorm=I=-16:TP=-1.5,aresample=48000[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-r", "30", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", OUT], check=True)
print(OUT)
