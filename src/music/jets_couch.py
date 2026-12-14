"""Sound bed for graphics/broncos-jets (2026-12-14): almost nothing under the game (the announcers are the sound),
a soft air on the dissolve into the photo, then a quiet warm swell under the ending. numpy + scipy, no samples.
Usage: python3 jets_couch.py out.wav [swell|none]
"""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 44100; DUR = 19.6; N = int(SR * DUR)
mix = np.zeros(N); rng = np.random.default_rng(7)
def lp(x, f, o=2): return sosfilt(butter(o, min(f, 20000), "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, max(f, 20), "high", fs=SR, output="sos"), x)
def add(at, sig, g=1.0):
    i = int(at * SR); j = min(N, i + len(sig))
    if j > i: mix[i:j] += sig[: j - i] * g
def T(dur): return np.arange(int(SR * dur)) / SR
def noise(dur): return rng.normal(0, 1, int(SR * dur))
def swoosh(dur=0.9, g=0.035):
    t = T(dur); return lp(hp(noise(dur), 500), 2600) * np.sin(np.pi * t / dur) ** 2 * g
def exhale(dur=1.1, g=0.04):
    t = T(dur); return lp(hp(noise(dur), 350), 1500) * np.minimum(1, t / 0.15) * np.exp(-t * 2.6) * g
def box(f, dur=1.8, g=0.2):
    t = T(dur); s = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.6) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 8)
    return s * np.minimum(1, t / 0.003) * g
def pad(freqs, dur, g=0.1, a=1.0, r=1.2):
    t = T(dur); s = sum(np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) + 0.12 * np.sin(2 * np.pi * 3 * f * t) for f in freqs)
    return lp(s, 1800) * np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (dur - t) / r)) * g / len(freqs)
NOTE = {"F3": 174.61, "A3": 220.0, "C4": 261.63, "F4": 349.23, "C3": 130.81, "G3": 196.0, "E4": 329.63, "D3": 146.83, "D4": 293.66,
        "Bb2": 116.54, "Bb3": 233.08, "A4": 440.0, "A5": 880.0, "C6": 1046.5, "F5": 698.46}
add(13.0, swoosh())                       # the dissolve to the photo
add(13.9, exhale())                       # he sits back and breathes
if (sys.argv[2] if len(sys.argv) > 2 else "swell") == "swell":
    t0 = 13.6
    for i, ch in enumerate([("F3", "A3", "C4", "F4"), ("C3", "G3", "C4", "E4"), ("D3", "A3", "D4", "F4"), ("Bb2", "F3", "Bb3", "D4")]):
        add(t0 + i * 1.2, pad([NOTE[n] for n in ch], 2.2, 0.20 * (0.5 + 0.5 * min(1, i / 2)), a=0.7, r=1.0))
    add(t0 + 4.8, pad([NOTE[n] for n in ("F3", "A3", "C4", "F4", "A4")], DUR - t0 - 4.8, 0.22, a=0.5, r=1.0))
    for at, n in ((t0 + 1.3, "A5"), (t0 + 2.5, "C6"), (t0 + 3.7, "F5"), (t0 + 4.9, "A5")): add(at, box(NOTE[n], 2.2, 0.08))
mix = np.tanh(mix * 1.4) * 0.85
wavfile.write(sys.argv[1], SR, (mix * 32767).astype(np.int16)); print("wrote", sys.argv[1])
