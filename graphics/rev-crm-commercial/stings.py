# Three short bell stings for the milestones, synthesised with numpy so the audio is Kyle's own.
#   python3 -I stings.py <out folder>   ->  ding.wav (pre-approved), yes.wav (in contract), ctc.wav (clear to close)
import sys, wave, numpy as np
SR = 44100; out = sys.argv[1]
def hz(n):
    k = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}[n[0]] + (1 if "#" in n else 0)
    return 440.0 * 2 ** ((int(n[-1]) - 4) + k / 12)
def bell(f, dur, g=1.0):
    t = np.arange(int(dur * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, a, d in [(1, 1.0, 3.0), (2.0, 0.22, 5.0), (3.0, 0.07, 8.0)])   # soft, round, few overtones
    return g * x * np.minimum(1, t / 0.012)
def mix(notes, dur):
    y = np.zeros(int(dur * SR))
    for at, n, g in notes:
        i = int(at * SR); b = bell(hz(n), dur - at, g)[: len(y) - i]; y[i:i + len(b)] += b
    y *= np.minimum(1, (dur - np.arange(len(y)) / SR) / 0.15)          # short tail fade
    return y / np.max(np.abs(y)) * 0.85
def save(name, y):
    with wave.open(f"{out}/{name}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype("<i2").tobytes())
save("ding", mix([(0, "E5", 1.0), (0.0, "B5", 0.3)], 1.4))                                   # one clean ding
save("yes", mix([(0, "G4", 0.9), (0.12, "C5", 1.0), (0.24, "E5", 0.8), (0.24, "G5", 0.6)], 1.7))   # ta-da, up
save("ctc", mix([(0, "C4", 0.8), (0.11, "E4", 0.8), (0.22, "G4", 0.85), (0.33, "C5", 1.0), (0.33, "E5", 0.5)], 1.9))  # a climb
# a longer finish for "Funded!": a quick climb into a held major chord
save("fanfare", mix([(0, "C4", 0.8), (0.1, "E4", 0.8), (0.2, "G4", 0.85), (0.3, "C5", 1.0), (0.3, "E5", 0.7), (0.3, "G5", 0.6), (0.66, "C5", 0.9), (0.66, "E5", 0.8), (0.66, "G5", 0.8), (0.66, "C6", 0.5)], 3.0))
