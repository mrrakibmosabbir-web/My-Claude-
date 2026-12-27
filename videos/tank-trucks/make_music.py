"""Light military march with a driving snare, made with numpy -> march.wav"""
import pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, pluck, noise, tone, _t
L, beat = 76, 60 / 112
out = np.zeros(int((L + 6) * SR))
hz = lambda n: 130.81 * 2 ** (n / 12)
def put(x, at, v):
    a = int(at * SR); x = x[:max(0, len(out) - a)]; out[a:a + len(x)] += x * v
def brass(n, d):
    q = _t(d); e = np.interp(q, [0, .04, d * .7, d], [0, 1, .7, 0])
    return sum(np.sin(2 * np.pi * hz(n) * k * q) / k ** 1.4 for k in range(1, 7)) * e
snare = lambda s: noise(.09, 900, 7000, s) * np.exp(-_t(.09) * 45)
prog = [(0, 3, 7), (-4, 0, 3), (-2, 2, 5), (-5, -1, 2)]           # C minor march
tune = (12, None, 15, 14, 12, None, 7, None, 12, 14, 15, 17, 19, None, None, None)
for b in range(int(L / (4 * beat))):
    ch, t = prog[b // 2 % 4], b * 4 * beat
    for i in range(4):
        put(tone(hz(ch[0] - 12 if i % 2 == 0 else ch[2] - 24), .35, 9, -.1), t + i * beat, .6)
        if i % 2: [put(brass(n, .18), t + i * beat, .07) for n in ch]
        for j, v in ((0, .16), (.5, .09), (.75, .09)) if i % 2 == 0 else ((0, .22), (.5, .1)):
            put(snare(b * 16 + i * 4 + int(j * 4)), t + (i + j) * beat, v)
    if b % 8 >= 2:
        for i in range(8):
            n = tune[(b % 2) * 8 + i]
            if n is not None: put(pluck(hz(n + 12), .5), t + i * beat / 2, .2); put(brass(n, beat * .55), t + i * beat / 2, .06)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(HERE / 'march.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
