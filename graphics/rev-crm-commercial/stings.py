# Three short bell stings for the milestones, synthesised with numpy so the audio is Kyle's own.
#   python3 -I stings.py <out folder>   ->  ding.wav (pre-approved), yes.wav (in contract), ctc.wav (clear to close)
import sys, wave, numpy as np
SR = 44100; out = sys.argv[1]
def hz(n):
    k = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}[n[0]] + (1 if "#" in n else 0)
    return 440.0 * 2 ** ((int(n[-1]) - 4) + k / 12)
def bell(f, dur, g=1.0):
    t = np.arange(int(dur * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, a, d in [(1, 1.0, 3.2), (2.0, 0.35, 5.0), (2.76, 0.22, 7.0), (5.4, 0.1, 11.0)])
    return g * x * np.minimum(1, t / 0.004)
def mix(notes, dur):
    y = np.zeros(int(dur * SR))
    for at, n, g in notes:
        i = int(at * SR); b = bell(hz(n), dur - at, g)[: len(y) - i]; y[i:i + len(b)] += b
    y *= np.minimum(1, (dur - np.arange(len(y)) / SR) / 0.15)          # short tail fade
    return y / np.max(np.abs(y)) * 0.85
def save(name, y):
    with wave.open(f"{out}/{name}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype("<i2").tobytes())
save("ding", mix([(0, "E6", 1.0), (0.0, "B6", 0.35)], 1.3))                                   # one clean ding
save("yes", mix([(0, "G5", 0.9), (0.11, "C6", 1.0), (0.22, "E6", 0.8), (0.22, "G6", 0.6)], 1.6))   # ta-da, up
save("ctc", mix([(0, "C5", 0.8), (0.1, "E5", 0.8), (0.2, "G5", 0.85), (0.3, "C6", 1.0), (0.3, "E6", 0.5)], 1.8))  # a climb
# a longer finish for "Funded!": a quick climb into a held major chord
save("fanfare", mix([(0, "C5", 0.8), (0.09, "E5", 0.8), (0.18, "G5", 0.85), (0.27, "C6", 1.0), (0.27, "E6", 0.7), (0.27, "G6", 0.6), (0.62, "C6", 0.9), (0.62, "E6", 0.8), (0.62, "G6", 0.8), (0.62, "C7", 0.6)], 2.8))
