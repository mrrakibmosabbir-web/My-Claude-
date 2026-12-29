"""Bouncy country tune: plucked bass, off-beat chords, brushes and a light banjo line -> country.wav"""
import pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, pluck, noise, tone, _t
L, beat = 50, 60 / 124
out = np.zeros(int((L + 6) * SR))
hz = lambda n: 196. * 2 ** (n / 12)                                # G
def put(x, at, v):
    a = int(at * SR); x = x[:max(0, len(out) - a)]; out[a:a + len(x)] += x * v
brush = lambda s: noise(.07, 2500, 9000, s) * np.exp(-_t(.07) * 60)
prog = [(0, 4, 7), (0, 4, 7), (5, 9, 12), (0, 4, 7), (7, 11, 14), (5, 9, 12), (0, 4, 7), (7, 11, 14)]
roll = (0, 1, 2, 1, 0, 2, 1, 2)                                    # which chord tone the banjo plays
for b in range(int(L / (4 * beat))):
    ch, t = prog[b % 8], b * 4 * beat
    for i in range(4):
        n = ch[0] - 12 if i % 4 == 0 else ch[2] - 24 if i == 2 else None
        if n is not None: put(tone(hz(n) / 2, .4, 8, -.05), t + i * beat, .55); put(pluck(hz(n), .4), t + i * beat, .2)
        if i % 2:
            for c in ch: put(pluck(hz(c), .22), t + i * beat, .13)
            put(brush(b * 4 + i), t + i * beat, .2)
        put(brush(b * 4 + i + 99), t + (i + .5) * beat, .09)
    if b % 4 != 3 or b < 4:
        for i in range(8): put(pluck(hz(ch[roll[i]] + 12), .35), t + (i / 2 + (.06 if i % 2 else 0)) * beat, .16 if i % 4 else .22)
    else:
        for i, n in enumerate((14, 12, 11, 7)): put(pluck(hz(n + 12), .5), t + i * beat, .24)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(HERE / 'country.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
