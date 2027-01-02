"""Surf rock in E minor, 158 bpm: twangy tremolo guitar, walking bass, bright drums -> tune.wav"""
import pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, _t, noise, pluck
L, B = 56, 60 / 158
out = np.zeros(int((L + 6) * SR)); hz = lambda n: 164.81 * 2 ** (n / 12)      # E
def put(x, at, v):
    a = int(at * SR); x = x[:max(0, len(out) - a)]; out[a:a + len(x)] += x * v
def gtr(f, d): q = _t(d + .3); x = sum(np.sin(2 * np.pi * f * n * q) / n ** 1.1 for n in range(1, 9)) * np.exp(-q * 4.2) * np.minimum(1, q * 400); return np.tanh(x * 1.4) * (1 + .35 * np.sin(2 * np.pi * 7 * q)) * np.minimum(1, (d + .3 - q) * 20)
def bass(f): q = _t(B * .95); return (np.sin(2 * np.pi * f * q) + .5 * np.sin(4 * np.pi * f * q)) * np.exp(-q * 4) * np.minimum(1, (B * .95 - q) * 40)
def kick(): q = _t(.2); return np.sin(2 * np.pi * (50 * q + 9 * (1 - np.exp(-q * 30)))) * np.exp(-q * 16)
def snare(s): return noise(.16, 900, 8000, s) * np.exp(-_t(.16) * 24)
def hat(s): return noise(.05, 6000, 12000, s) * np.exp(-_t(.05) * 80)
chords = [0, 0, 5, 0, 8, 7, 0, 7]      # Em Em Am Em C B Em B
minor = {0: (0, 3, 7), 5: (5, 8, 12), 8: (8, 12, 15), 7: (7, 11, 14)}
mel = [[(0, 12), (1, 15), (1.5, 14), (2, 12), (3, 7)], [(0, 10), (1, 12), (2, 7)], [(0, 17), (1, 20), (1.5, 19), (2, 17), (3, 12)], [(0, 15), (1, 14), (2, 12)], [(0, 20), (1, 19), (2, 15), (3, 12)], [(0, 19), (1, 18), (2, 14), (3, 11)], [(0, 12), (.5, 14), (1, 15), (2, 19)], [(0, 18), (1, 14), (2, 11)]]
bar = 4 * B
for b in range(int(L / bar)):
    t, c = b * bar, chords[b % 8]; m = minor[c]
    for i, n in enumerate((m[0], m[2], m[0] + 12, m[2])): put(bass(hz(n - 12)), t + i * B, .5)
    for i in range(8):
        put(hat(b * 9 + i), t + i * B / 2, .12)
        if i % 2: [put(pluck(hz(n + 12), .18), t + i * B / 2, .07) for n in m]
    for i in (0, 1.5, 2): put(kick(), t + i * B, .6)
    for i in (1, 2.5, 3) if b % 2 else (1, 3): put(snare(b * 7 + int(i * 2)), t + i * B, .3)
    M = mel[b % 8]
    for j, (a, n) in enumerate(M):
        e = (M[j + 1][0] if j + 1 < len(M) else 4) - a
        for s in np.arange(0, e, .25): put(gtr(hz(n + 12), B * .25), t + (a + s) * B, .2 if s else .3)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(HERE / 'tune.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
