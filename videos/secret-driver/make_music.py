"""Mischievous pizzicato tango in D minor: plucked strings, clarinet, glockenspiel, finger snaps -> tune.wav"""
import json, pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, noise, _t
L, beat = int(json.loads((HERE / 'timing.json').read_text())['length']) + 3, 60 / 116
out = np.zeros(int((L + 6) * SR)); hz = lambda n: 146.83 * 2 ** (n / 12)      # D
def put(x, at, v):
    a = int(at * SR); x = x[:max(0, len(out) - a)]; out[a:a + len(x)] += x * v
env = lambda d, a=90, r=30: np.minimum(1, _t(d) * a) * np.minimum(1, (d - _t(d)) * r)
def pizz(f, d=.5): q = _t(d); return sum(np.sin(2 * np.pi * f * n * q) * np.exp(-q * (7 + 4 * n)) / n for n in range(1, 7)) * env(d, 400, 30)
def clar(f, d): q = _t(d); ph = 2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * 5.2 * q) * np.minimum(1, q * 4))) / SR; return sum(np.sin(ph * n) / n ** 1.2 for n in (1, 3, 5, 7)) * env(d, 35, 22)
def glock(f, d=1.0): q = _t(d); return np.sin(2 * np.pi * f * q) * np.exp(-q * 5) + .3 * np.sin(2 * np.pi * f * 2.76 * q) * np.exp(-q * 11)
snap = lambda s: noise(.05, 1500, 5000, s) * np.exp(-_t(.05) * 75)
prog = [(0, 3), (0, 3), (5, 3), (0, 3), (8, 4), (3, 4), (7, 4), (7, 4)]
mel = [[(0, 12, .4), (.5, 11, .4), (1, 12, .4), (1.5, 15, .9), (3, 12, .5)], [(0, 19, .9), (1.5, 17, .4), (2, 15, .4), (2.5, 14, .9)], [(0, 17, .4), (.5, 16, .4), (1, 17, .4), (1.5, 20, 1.4)], [(0, 19, .4), (.5, 17, .4), (1, 15, .4), (1.5, 12, 1.4)],
       [(0, 20, .9), (1.5, 24, .9), (3, 20, .5)], [(0, 19, .9), (1.5, 15, .9), (3, 19, .5)], [(0, 13, .4), (.5, 14, .4), (1, 17, .4), (1.5, 20, .9), (3, 23, .5)], [(0, 25, .4), (.5, 23, .4), (1, 19, 1.4)]]
for b in range(int(L / (4 * beat))):
    t, i = b * 4 * beat, b % 8; r, th = prog[i]
    for a, n in ((0, r - 12), (1.5, r - 12), (2, r - 5), (3, r - 12 + th)): put(pizz(hz(n), .7), t + a * beat, .8)      # habanera bass
    for a in (.5, 1, 2.5, 3.5):
        for n in (r + 12, r + 12 + th, r + 19): put(pizz(hz(n), .22), t + a * beat, .15)
    for j in (1, 3): put(snap(b * 4 + j), t + j * beat, .28)
    if b >= 1:
        for a, n, d in mel[i]:
            if b // 8 % 2 == 0: put(clar(hz(n), d * beat), t + a * beat, .17)
            put(glock(hz(n + 24)), t + a * beat, .06 if b // 8 % 2 == 0 else .16)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(HERE / 'tune.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
