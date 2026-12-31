"""Sunny little ska band: off-beat organ, round bass, light drums, whistle and trombone answers -> tune.wav"""
import pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, noise, _t
L, beat = 48, 60 / 138
out = np.zeros(int((L + 6) * SR)); hz = lambda n: 196.0 * 2 ** (n / 12)      # G major
def put(x, at, v):
    a = int(at * SR); x = x[:max(0, len(out) - a)]; out[a:a + len(x)] += x * v
env = lambda d, a=90, r=30: np.minimum(1, _t(d) * a) * np.minimum(1, (d - _t(d)) * r)
def bass(f, d): q = _t(d); return sum(np.sin(2 * np.pi * f * n * q) / n ** 2 for n in (1, 2, 3)) * np.exp(-q * 3.5) * env(d)
def organ(f, d): q = _t(d); return sum(a * np.sin(2 * np.pi * f * n * q) for n, a in ((1, 1), (2, .6), (3, .35), (4, .2))) * env(d, 200, 60)
def whistle(f, d): q = _t(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .009 * np.sin(2 * np.pi * 6 * q) * np.minimum(1, q * 5) - .04 * np.exp(-q * 40))) / SR) * env(d, 40, 25)
def bone(f, d): q = _t(d); return sum(np.sin(2 * np.pi * np.cumsum(f * (1 - .06 * np.exp(-q * 18))) * n / SR) / n * np.minimum(1, q * 40 / n) for n in range(1, 7)) * env(d, 60, 25)
kick = lambda: np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-_t(.22) * 40)) / SR) * np.exp(-_t(.22) * 16)
rim = lambda s: noise(.07, 1400, 6000, s) * np.exp(-_t(.07) * 60)
hat = lambda s: noise(.05, 7500, 15000, s) * np.exp(-_t(.05) * 90)
prog = [0, 0, 5, 5, 0, 9, 2, 7]; third = {0: 4, 5: 4, 9: 3, 2: 3, 7: 4}
mel = [[(0, 16, .4), (.5, 19, .4), (1, 24, 1.2)], [(.5, 23, .4), (1, 21, .4), (1.5, 19, 1.2)], [(0, 21, .4), (.5, 24, .4), (1, 29, 1.2)], [(.5, 28, .4), (1, 26, .4), (1.5, 24, 1.2)],
       [(0, 28, .4), (.5, 26, .4), (1, 24, .4), (1.5, 19, 1.2)], [(0, 21, .4), (.5, 24, .4), (1, 28, 1.2)], [(0, 26, .4), (.5, 24, .4), (1, 21, .4), (1.5, 26, 1.0)], [(0, 23, .8), (1, 26, .8), (2, 19, .8)]]
for b in range(int(L / (4 * beat))):
    t, i = b * 4 * beat, b % 8; r = prog[i]; c = (r + 12, r + 12 + third[r], r + 19)
    for j, n in enumerate((r, r + third[r], r + 7, r + 4 + third[r] // 4)): put(bass(hz(n - 12), beat * .85), t + j * beat, .62)
    for j in range(4):
        for n in c: put(organ(hz(n), .11), t + (j + .5) * beat, .085)
        put(hat(b * 8 + j), t + (j + .5) * beat, .16); put(kick() if j % 2 == 0 else rim(b * 4 + j), t + j * beat, .5 if j % 2 == 0 else .3)
    if b >= 1:
        if b // 8 % 2 == 0:
            for a, n, d in mel[i]: put(whistle(hz(n + 12), d * beat * .95), t + a * beat, .11)
        else:
            for a, n, d in mel[i]: put(bone(hz(n - 12), d * beat * .9), t + a * beat, .10)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(HERE / 'tune.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
