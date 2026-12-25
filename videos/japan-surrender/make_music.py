"""Dark, slow documentary pulse, made with numpy -> tension.wav"""
import pathlib, sys, wave
import numpy as np
sys.path.insert(0, str(pathlib.Path.home() / '.claude/skills/stick-story-short/scripts'))
from sound import SR, pluck, noise, tone, _t
L, beat = 60, .5
out = np.zeros(int((L + 5) * SR))
hz = lambda n: 146.83 * 2 ** (n / 12)          # D minor
def put(x, at, v):
    a = int(at * SR); out[a:a + len(x)] += x[:max(0, len(out) - a)] * v
def pad(ch, d):
    q = _t(d); e = np.interp(q, [0, 1, d - 1, d], [0, 1, 1, 0])
    return sum(np.sin(2 * np.pi * hz(n) * k * q + n) / k ** 2 for n in ch for k in (1, 1.004, 2, 3)) * e
prog = [((-12, 0, 3, 7), 0), ((-16, -4, 0, 3), -4), ((-14, -2, 2, 5), -2), ((-17, -5, 2, 7), -5)]
arp = (12, 15, 19, 15, 14, 15, 19, 22)
for b in range(int(L / (beat * 8))):
    ch, r = prog[b % 4]; t = b * beat * 8
    put(pad(ch, beat * 8 + 1), t, .16)
    for i in range(8):
        put(tone(hz(r - 24) * (1.0), .4, 9, -.2), t + i * beat, .55 if i % 4 == 0 else .28)
        put(noise(.04, 5000, 11000, i) * np.exp(-_t(.04) * 90), t + i * beat + beat / 2, .05)
        if b >= 1: put(pluck(hz(arp[i] + (r if r > -5 else 0)) , 1.2), t + i * beat, .17)
out = out[:L * SR]; out = (out / np.abs(out).max() * .8 * 32767).astype('<i2')
with wave.open(str(pathlib.Path(__file__).with_name('tension.wav')), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
