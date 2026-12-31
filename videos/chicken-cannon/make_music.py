"""Cheeky little swing band: walking bass, finger snaps, swung cymbal, a clarinet and muted brass answers -> tune.wav"""
import pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, noise, _t, swell
L, beat = 48, 60 / 152
out = np.zeros(int((L + 6) * SR)); hz = lambda n: 146.83 * 2 ** (n / 12)      # D minor
def put(x, at, v):
    a = int(at * SR); x = x[:max(0, len(out) - a)]; out[a:a + len(x)] += x * v
def bass(f, d=.42): q = _t(d); return sum(np.sin(2 * np.pi * f * n * q) * np.exp(-q * (5 + 4 * n)) / n for n in (1, 2, 3)) * np.minimum(1, q * 200)
def env(d): q = _t(d); return np.minimum(1, q * 60) * np.minimum(1, (d - q) * 25)
def clar(f, d): q = _t(d); ph = 2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * 5.5 * q) * np.minimum(1, q * 4))) / SR; return sum(np.sin(ph * n) / n ** 1.4 for n in (1, 3, 5, 7)) * env(d)
def brass(f, d): q = _t(d); return sum(np.sin(2 * np.pi * f * n * q) / n * np.minimum(1, q * 30 / n) for n in range(1, 8)) * env(d) * np.exp(-q * 3)
snap = lambda s: noise(.06, 1700, 5200, s) * np.exp(-_t(.06) * 85)
cym = lambda s, k: noise(.12, 7000, 14000, s) * np.exp(-_t(.12) * k)
walk = [(0, 3, 7, 10), (12, 10, 7, 3), (5, 8, 12, 8), (7, 11, 14, 11), (0, 7, 3, 7), (8, 7, 5, 3), (10, 7, 4, 7), (9, 8, 7, 1)]
chord = [(12, 15, 19), (12, 15, 21), (17, 20, 24), (19, 23, 26), (12, 15, 19), (20, 24, 27), (22, 26, 29), (19, 23, 29)]
sw = 2 / 3                                   # swung off-beat
mel = [[(0, 24, .6), (sw, 27, .3), (1, 31, .9), (2 + sw, 30, .3), (3, 31, .8)], [(sw, 27, .3), (1, 24, .8), (2 + sw, 22, .9)], [(0, 29, .6), (sw, 32, .3), (1, 36, .9), (2 + sw, 35, .3), (3, 36, .8)], [(0, 35, .6), (1, 31, .5), (2, 26, .5), (3, 23, .6)],
       [(sw, 24, .3), (1, 27, .5), (1 + sw, 24, .3), (2, 31, 1.1)], [(0, 32, .5), (sw, 31, .3), (1, 27, .8), (2 + sw, 24, .8)], [(0, 34, .5), (1, 31, .5), (2, 28, .5), (3, 22, .5)], [(0, 25, .4), (1, 26, .4), (2, 23, 1.4)]]
for b in range(int(L / (4 * beat))):
    t, i = b * 4 * beat, b % 8
    for j in range(4):
        put(bass(hz(walk[i][j] - 12)), t + j * beat, .75); put(cym(b * 8 + j, 28 if j % 2 else 45), t + j * beat, .10)
        if j % 2: put(snap(b * 4 + j), t + j * beat, .34); put(cym(b * 8 + j + 500, 55), t + (j + sw) * beat, .07)
    if b >= 2:
        if b // 8 % 2 == 0 or i > 3:
            for a, n, d in mel[i]: put(clar(hz(n), d * beat * .95), t + a * beat, .17)
        for a in ((1 + sw,), (sw, 3 + sw))[b % 2]:
            for n in chord[i]: put(brass(hz(n), .16), t + a * beat, .055)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(HERE / 'tune.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
