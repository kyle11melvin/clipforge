#!/usr/bin/env python3
"""VA county loan limit 2027, the reshoot (2026-11-28 afternoon): the cut, from three of his four clips.

  python3 -I graphics/va-limit/tight-cut.py <dir with a/ b/ c/ d/ each holding a Parakeet transcript.json>

videos/va-limit2/{a,c,d}.mp4 are his clips at 1080x1920: a = first try (clean opening, then it stops), c = the full
run, d = a pickup of the ending with "Message me for more details". b is an earlier full run with more stumbles and
is not used. KEEP is (clip, from, to, zoom), times are Parakeet word edges in that clip.
He is on screen in four unbroken takes (FACE); every edit, and every change of clip, sits under a cutaway in
overlay.html. Writes videos/va-limit2/cut.mp4 and transcript.json and prints the new word times."""
import json, subprocess, sys
FPS = 30
KEEP = [("a", 5.00, 12.05, 1),      # FACE A   (the Thanksgiving greeting, 1.2-5.0, is cut: his call, it ran long) The VA loan limit just went up in 2027.
                                    #          If you're a veteran in Orange County or San Diego, here's your new number.
        ("c", 15.60, 18.98, 1),     # cutaway  Orange County 1.283 million
        ("c", 22.80, 26.10, 1),     # cutaway  San Diego County, $1.14 million
        ("c", 31.44, 41.38, 1.06),  # FACE C1  But here's what most veterans don't know. | cutaway from 34.0: If you have your full
                                    #          entitlement, the county loan limit doesn't apply to you. It's zero down on whatever
                                    #          your income and credit qualify for.
        ("c", 49.60, 51.27, 1),     # FACE C2  So when does the limit matter?
        ("c", 52.30, 53.80, 1.06),  #          (his note 2026-11-30: "a stall or a gap" here; 1.03 s of the 1.3 s pause is out, and the
                                    #          join is a punch-in on the turn) I sat down with a veteran this week
        ("c", 55.52, 62.68, 1),     # cutaway  He owns his current home with a VA loan. He's planning on keeping it and turning it into
                                    #          rental, and he's gonna buy a new multi-unit
        ("c", 64.77, 69.62, 1),     # cutaway  With the 2026 county loan limits, he was gonna have to do $95,000 down.
        ("c", 69.90, 74.58, 1),     # cutaway  With the 2027 county loan limits, he's only gonna have to do $65,000 down.
        ("c", 74.78, 81.08, 1),     # cutaway  Same veteran, same property, $30,000 less out of pocket. That's why these numbers matter.
        ("d", 1.04, 6.30, 1.06)]    # FACE D   Veterans, did you know you could use your VA loan twice? Message me for more details.
# SHORT=1 (2026-11-29, his question: "what if we cut out the 95, 65, $30,000 difference?"): the three money lines go,
# the multi-unit line runs on through "using his VA benefit", and the ending follows it. 41.6 s. Writes cut-short.mp4.
import os
SHORT = bool(os.environ.get("SHORT"))
if SHORT: KEEP = KEEP[:6] + [("c", 55.52, 64.00, 1), KEEP[-1]]
OUT = "videos/va-limit2/cut-short.mp4" if SHORT else "videos/va-limit2/cut.mp4"
DROP = {"um", "uh", "uf"}
clips = sorted({k[0] for k in KEEP})
KEEP = [(c, round(a * FPS) / FPS, round(b * FPS) / FPS, z) for c, a, b, z in KEEP]     # every edge on a source frame
fc, labels, starts, t = [], [], [], 0.0
for i, (c, a, b, z) in enumerate(KEEP):
    n = clips.index(c); d = b - a
    v = f"[{n}:v]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS"
    if z != 1: v += f",scale={round(1080*z/2)*2}:{round(1920*z/2)*2}:flags=bicubic,crop=1080:1920:(iw-1080)/2:0"
    fc.append(v + f",fps={FPS},setsar=1[v{i}]")
    fo = 0.06 if i == len(KEEP) - 1 else 0.022
    fc.append(f"[{n}:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-fo:.3f}:d={fo}[a{i}]")
    labels.append(f"[v{i}][a{i}]"); starts.append(t); t += d
fc.append("".join(labels) + f"concat=n={len(KEEP)}:v=1:a=1[v][a]")
ins = [x for c in clips for x in ("-i", f"videos/va-limit2/{c}.mp4")]
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-g", "30", "-r", str(FPS), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                OUT], check=True)
words = []
for (c, a, b, z), s in zip(KEEP, starts):
    for w in json.load(open(f"{sys.argv[1]}/{c}/transcript.json")):
        mid = (w["start"] + w["end"]) / 2
        if a - .03 <= mid <= b + .03 and w["text"].lower().strip(".,?") not in DROP:
            words.append({"text": w["text"], "start": round(s + max(w["start"], a) - a, 2), "end": round(s + min(w["end"], b) - a, 2), "id": f"w{len(words)}"})
json.dump(words, open(OUT.replace("cut", "transcript").replace(".mp4", ".json"), "w"), indent=2)
print("length", round(t, 2), "cuts at", [round(s, 2) for s in starts])
print(" | ".join(f"{w['start']:.2f} {w['text']}" for w in words))
