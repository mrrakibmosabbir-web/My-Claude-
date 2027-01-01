"""Gentle waltz in F major: soft piano, warm strings, a little music-box sparkle -> tune.wav"""
import pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, _t
L, beat = 56, 60 / 112
out = np.zeros(int((L + 8) * SR)); hz = lambda n: 174.61 * 2 ** (n / 12)      # F
def put(x, at, v):
    a = int(at * SR); x = x[:max(0, len(out) - a)]; out[a:a + len(x)] += x * v
def piano(f, d=1.6): q = _t(d); return sum(np.sin(2 * np.pi * f * n * (1 + .0004 * n * n) * q) * np.exp(-q * (2.2 + 1.1 * n)) / n ** 1.4 for n in range(1, 8)) * np.minimum(1, q * 250) * np.minimum(1, (d - q) * 12)
def strings(f, d): q = _t(d); return sum(np.sin(2 * np.pi * np.cumsum(f * c * (1 + .004 * np.sin(2 * np.pi * 5 * q + c * 9))) * n / SR) / n ** 1.5 for c in (.997, 1, 1.003) for n in range(1, 6)) * np.minimum(1, q * 2.2) * np.minimum(1, (d - q) * 2.5)
prog = [(0, 4, 7), (-3, 0, 4), (5, 9, 12), (7, 11, 14), (0, 4, 7), (4, 7, 11), (5, 9, 12), (7, 10, 12)]
mel = [[(0, 12, 2), (2, 16, 1)], [(0, 19, 3)], [(0, 17, 1), (1, 16, 1), (2, 12, 1)], [(0, 14, 3)], [(0, 16, 2), (2, 19, 1)], [(0, 23, 3)], [(0, 21, 1), (1, 19, 1), (2, 17, 1)], [(0, 16, 1.5), (1.5, 14, 1.5)]]
for b in range(int(L / (3 * beat))):
    t, i = b * 3 * beat, b % 8; c = prog[i]
    put(piano(hz(c[0] - 12), 2), t, .6)
    for j in (1, 2):
        for n in c: put(piano(hz(n), .9), t + j * beat, .2)
    for a, n, d in mel[i]: put(piano(hz(n + 12), d * beat + .7), t + a * beat, .42)
    for n in c: put(strings(hz(n), 3 * beat + .4), t, .035 if b < 8 else .06)
    if b % 2: put(piano(hz(c[2] + 24), 1.2), t + 2.5 * beat, .1)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(HERE / 'tune.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
