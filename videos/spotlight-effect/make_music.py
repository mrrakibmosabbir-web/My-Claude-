"""Playful pizzicato waltz, made with numpy -> waltz.wav"""
import pathlib, sys, wave
import numpy as np
sys.path.insert(0, str(pathlib.Path.home() / '.claude/skills/stick-story-short/scripts'))
from sound import SR, pluck, noise, _t
L, beat = 45, .33
out = np.zeros(int((L + 3) * SR))
hz = lambda n: 130.81 * 2 ** (n / 12)
bars = [(0, (12, 16, 19)), (9, (12, 16, 21)), (5, (12, 17, 21)), (7, (11, 14, 19))] * 2 + [(0, (12, 16, 19)), (4, (11, 16, 19)), (5, (12, 17, 21)), (7, (11, 14, 17))]
mel = [28, None, 24, 28, 31, None, 29, None, 26, 23, None, None, 28, 29, 31, 33, None, 28, 29, 26, None, 24, None, None]
def put(x, at, v):
    a = int(at * SR); out[a:a + len(x)] += x[:max(0, len(out) - a)] * v
for i in range(int(L / beat)):
    root, ch = bars[i // 3 % len(bars)]; t = i * beat
    if i % 3 == 0: put(pluck(hz(root - 12), 1.), t, 1.)
    else:
        for n in ch: put(pluck(hz(n), .3), t, .24)
        put(noise(.05, 6000, 12000, i) * np.exp(-_t(.05) * 80), t, .05)
    m = mel[i % len(mel)]
    if m is not None and i >= 6: put(pluck(hz(m), 1.), t, .32)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(pathlib.Path(__file__).with_name('waltz.wav')), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
