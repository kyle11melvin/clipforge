"""Original 2:00 soundtrack for "A Little Light Home": lullaby in D, 3/4, 72 bpm
(one bar = 2.5 s, four bars = one 10 s shot), plus stream, breeze, splash, crickets
and firefly chimes. numpy only.  python3 soundtrack.py out.wav
"""
import sys, wave
import numpy as np

SR = 44100
DUR = 120.0
N = int(SR * (DUR + 4))            # tail for reverb, trimmed at the end
BEAT = 60 / 72
BAR = 3 * BEAT
rng = np.random.default_rng(7)
t_all = np.arange(N) / SR

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def add(buf, start, sig, gain=1.0, pan=0.0):
    i = int(start * SR)
    if i >= N: return
    sig = sig[: N - i]
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[0, i:i + len(sig)] += sig * gain * l
    buf[1, i:i + len(sig)] += sig * gain * r

def harp(m, dur=2.2):
    t = np.arange(int(dur * SR)) / SR
    f = hz(m)
    s = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.6 + 0.9 * k))
            for k, a in ((1, 1.0), (2, 0.42), (3, 0.18), (4, 0.08)))
    return s * np.minimum(1, t / 0.004)

def flute(m, dur):
    n = int((dur + 0.25) * SR); t = np.arange(n) / SR
    f = hz(m)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 4.8 * t) * np.minimum(1, t / 0.35)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    s = np.sin(ph) + 0.22 * np.sin(2 * ph) + 0.07 * np.sin(3 * ph)
    s += 0.03 * rng.standard_normal(n)
    env = np.minimum(1, t / 0.09) * np.minimum(1, (dur + 0.25 - t) / 0.3)
    return s * env

def pad(notes, dur):
    n = int((dur + 1.0) * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for m in notes:
        for det in (-0.06, 0.05):
            s += np.sin(2 * np.pi * hz(m + det) * t + rng.uniform(0, 6.28))
    env = np.minimum(1, t / 0.9) * np.minimum(1, (dur + 1.0 - t) / 1.0)
    return s * env / len(notes)

def bell(m, dur=2.5):
    t = np.arange(int(dur * SR)) / SR; f = hz(m)
    s = np.sin(2*np.pi*f*t)*np.exp(-t*2.2) + 0.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*5) \
        + 0.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*9)
    return s * np.minimum(1, t / 0.003)

def shaped_noise(n, lo, hi, tilt=0.0):
    spec = np.fft.rfft(rng.standard_normal(n))
    fr = np.fft.rfftfreq(n, 1 / SR)
    w = 1 / (1 + (lo / np.maximum(fr, 1)) ** 4) / (1 + (fr / hi) ** 4)
    if tilt: w *= np.maximum(fr, 20) ** tilt
    s = np.fft.irfft(spec * w, n)
    return s / (np.abs(s).max() + 1e-9)

def ramp(points):                      # piecewise-linear envelope over the whole film
    xs, ys = zip(*points)
    return np.interp(t_all, xs, ys)

CH = {'D': (50, [62, 66, 69]), 'G': (43, [62, 67, 71]), 'A': (45, [61, 64, 69]),
      'Bm': (47, [62, 66, 71]), 'F#m': (42, [61, 66, 69]), 'Em': (40, [64, 67, 71]),
      'Asus': (45, [62, 64, 69]), 'D/F#': (42, [62, 66, 69])}

# one entry per 10 s shot: chords (4 bars), melody as bars of (midi, beats), layers
A1 = [[(66, 2), (69, 1)], [(74, 2), (71, 1)], [(71, 1), (69, 1), (67, 1)], [(69, 3)]]
A2 = [[(69, 2), (74, 1)], [(73, 2), (69, 1)], [(71, 1), (74, 1), (71, 1)], [(76, 3)]]
B1 = [[(71, 1), (74, 1), (71, 1)], [(69, 2), (66, 1)], [(67, 1), (71, 1), (67, 1)], [(64, 3)]]
B2 = [[(74, 1), (71, 1), (74, 1)], [(69, 2), (66, 1)], [(64, 1), (69, 1), (73, 1)], [(74, 3)]]
C1 = [[(66, 3)], [(71, 2), (69, 1)], [(67, 2), (71, 1)], [(69, 3)]]
E1 = [[(71, 2), (74, 1)], [(76, 2), (73, 1)], [(74, 2), (69, 1)], [(71, 3)]]
F1 = [[(78, 2), (74, 1)], [(74, 2), (71, 1)], [(71, 1), (74, 1), (79, 1)], [(76, 3)]]
G1 = [[(74, 1), (71, 1), (67, 1)], [(69, 2), (64, 1)], [(66, 3)], [(62, 3)]]
SHOTS = [
    (['D', 'D', 'G', 'A'],        None, dict(harp=.8, pad=.0)),
    (['D', 'Bm', 'G', 'A'],       A1,   dict(harp=.8, pad=.5)),
    (['D', 'F#m', 'G', 'A'],      A2,   dict(harp=.9, pad=.5, hi=True)),
    (['G', 'D', 'Em', 'A'],       B1,   dict(harp=1., pad=.6)),
    (['D', 'Bm', 'G', 'A'],       A1,   dict(harp=.8, pad=.6)),
    (['G', 'D', 'A', 'D'],        B2,   dict(harp=1., pad=.5, hi=True)),
    (['Bm', 'G', 'D', 'A'],       C1,   dict(harp=.7, pad=.8)),
    (['D', 'F#m', 'G', 'A'],      A2,   dict(harp=1., pad=.9)),
    (['Bm', 'Bm', 'G', 'Asus'],   None, dict(harp=.25, pad=.8, sparse=True)),
    (['G', 'A', 'D/F#', 'G'],     E1,   dict(harp=.6, pad=.9)),
    (['D', 'Bm', 'G', 'A'],       F1,   dict(harp=1., pad=1.)),
    (['G', 'A', 'D', 'D'],        G1,   dict(harp=.8, pad=1., last=True)),
]

music = np.zeros((2, N))
for si, (chords, mel, o) in enumerate(SHOTS):
    for bi, name in enumerate(chords):
        t0 = si * 10 + bi * BAR
        root, tri = CH[name]
        if o['pad']:
            add(music, t0, pad([root + 12] + tri, BAR), 0.10 * o['pad'])
        add(music, t0, harp(root, 2.6), 0.30 * o['harp'] + 0.08)          # bass
        up = 12 if o.get('hi') else 0
        patt = [tri[0], tri[2], tri[1] + 12, tri[2], tri[0] + 12, tri[2]]
        if o.get('sparse'): patt = [tri[0], None, None, tri[2], None, None]
        if o.get('last') and bi == 3: patt = [tri[0], tri[1], tri[2], tri[0] + 12, None, None]
        for k, m in enumerate(patt):
            if m is None: continue
            add(music, t0 + k * BEAT / 2 + rng.uniform(0, .012), harp(m + up),
                0.20 * o['harp'] * (1.0 if k == 0 else 0.7), pan=(k - 2.5) * 0.18)
        if mel:
            bt = 0
            for m, beats in mel[bi]:
                add(music, t0 + bt * BEAT, flute(m, beats * BEAT * 0.95), 0.17, pan=-0.1)
                bt += beats
add(music, 117.5, pad([50, 62, 66, 69, 74], 2.5), 0.12)                 # held last chord

# firefly chimes: one lone blink while they wait, one answer at 1:30, then a swarm
PENT = [86, 88, 90, 93, 95, 98]
for tt in (82.0, 85.5, 88.2): add(music, tt, bell(90), 0.10, pan=-0.3)
add(music, 90.6, bell(93), 0.14, pan=0.5); add(music, 92.4, bell(95), 0.13, pan=-0.5)
tt = 93.5
while tt < 116:
    add(music, tt, bell(int(rng.choice(PENT))), rng.uniform(.05, .11), pan=rng.uniform(-.9, .9))
    tt += rng.uniform(.25, .9) if tt < 110 else rng.uniform(.7, 1.6)

# reverb: decaying-noise impulse, FFT convolution
ir_n = int(2.4 * SR)
wet = np.zeros_like(music)
for c in range(2):
    ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 3.2)
    ir[: int(.012 * SR)] = 0
    L = N + ir_n
    wet[c] = np.fft.irfft(np.fft.rfft(music[c], L) * np.fft.rfft(ir, L), L)[:N]
wet /= np.abs(wet).max() + 1e-9
music = music / (np.abs(music).max() + 1e-9) * 0.62 + wet * 0.20
music *= ramp([(0, 0), (1.5, 1), (114, 1), (120, 0), (124, 0)])

# ambience
amb = np.zeros((2, N))
stream_lvl = ramp([(0, .9), (48, .9), (52, 1.2), (60, 1.0), (70, .6), (80, .25), (124, .12)])
for c in range(2):
    body = shaped_noise(N, 350, 2600)
    spark = shaped_noise(N, 2500, 7000) * (0.5 + 0.5 * shaped_noise(N, 0.2, 6)) ** 2
    amb[c] += (body * 0.050 + spark * 0.030) * stream_lvl * (1 + 0.25 * shaped_noise(N, 0.05, 0.6))
    wind = shaped_noise(N, 80, 700)
    amb[c] += wind * 0.05 * ramp([(0, .25), (58, .25), (61, 1.6), (64, 1.3), (68, .3), (124, .3)])
# splash at 0:53.5: bright burst that darkens, then droplets
n = int(1.3 * SR); ts = np.arange(n) / SR
burst = shaped_noise(n, 500, 6000) * np.exp(-ts * 5) * np.minimum(1, ts / .01) \
      + shaped_noise(n, 200, 1500) * np.exp(-ts * 2.5) * 0.6
add(amb, 53.5, burst, 0.22, pan=0.2)
for k in range(7):
    f0 = rng.uniform(900, 2200); td = np.arange(int(.09 * SR)) / SR
    add(amb, 54.0 + k * rng.uniform(.08, .2), np.sin(2*np.pi*(f0 + 3000*td)*td) * np.exp(-td * 45),
        0.05, pan=rng.uniform(-.5, .7))
# crickets come up as the sky turns lavender
ck = ramp([(0, 0), (62, 0), (75, .5), (90, 1), (118, 1), (124, .6)])
for f0, rate, pan, ph in ((4300, 2.1, -.7, 0), (4750, 1.7, .6, .3), (3900, 2.6, .1, .7)):
    trill = (np.sin(2 * np.pi * 38 * t_all) > 0.2) * ((t_all * rate + ph) % 1 < 0.45)
    sm = np.convolve(trill.astype(float), np.hanning(200) / 100, 'same')
    add(amb, 0, np.sin(2 * np.pi * f0 * t_all) * sm * ck, 0.012, pan=pan)
amb *= ramp([(0, 0), (1, 1), (117, 1), (120, 0), (124, 0)])

mix = (music + amb)[:, : int(DUR * SR)]
mix = np.tanh(mix / (np.abs(mix).max() + 1e-9) * 1.1) * 0.89
out = sys.argv[1] if len(sys.argv) > 1 else 'soundtrack.wav'
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix.T * 32767).astype('<i2').tobytes())
print('wrote', out, mix.shape[1] / SR, 's')
