"""All sound effects of this film, made with numpy (no sound of the earlier films is used again) -> sfx/*.wav"""
import pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, _t, noise, pluck, seq, swell, tone
D = lambda d, k: np.exp(-_t(d) * k)
def glide(d, ks, amp=1., harm=(1,)):            # tone along key frequencies [(u, Hz), ...]
    q = _t(d); f = np.interp(q / d, *zip(*ks)); ph = 2 * np.pi * np.cumsum(f) / SR
    return sum(np.sin(ph * h) / h for h in harm) * amp
def pad(x, *more):
    n = max(len(x), *[len(m) for m in more]); o = np.zeros(n)
    for m in (x, *more): o[:len(m)] += m
    return o
def clap(s): return noise(.09, 900, 5200, s) * D(.09, 55)
def voice(f, d, s): # one 'yay' voice
    q = _t(d); x = glide(d, [(0, f), (.3, f * 1.35), (1, f * 1.1)], harm=(1, 2, 3, 4, 5)); return x * swell(d, .3) * (1 + .1 * np.sin(2 * np.pi * 6 * q + s))
def honk(f): return np.sign(glide(.16, [(0, f), (.4, f * 1.3), (1, f * .8)])) * swell(.16, .3)
r = np.random.default_rng(31)
S = {
    'dig': pad(noise(.3, 300, 3500, 1) * swell(.3, .25), tone(120, .16, 22) * .6), 'leafpop': seq(*[(i * .05, glide(.09, [(0, 380 + 90 * i), (1, 800 + 120 * i)]) * D(.09, 30)) for i in range(4)]),
    'wave': seq(*[(i * .035 + .01 * r.random(), glide(.08, [(0, 240 + 12 * i), (1, 560 + 16 * i)]) * D(.08, 32) * (.5 + .5 * r.random()) + noise(.08, 1500, 7000, i) * D(.08, 45) * .3) for i in range(32)]),
    'harp': seq(*[(i * .07, pluck(f, 1.2)) for i, f in enumerate((294, 370, 440, 587, 740, 880, 1175, 1480))]), 'wind': noise(1.8, 250, 1100, 40) * swell(1.8, .5) * (1 + .4 * np.sin(2 * np.pi * .9 * _t(1.8))),
    'robin': seq(*[(a, glide(d, [(0, f), (.4, f * 1.3), (1, f * .9)]) * swell(d)) for a, d, f in ((0, .09, 3300), (.1, .07, 3900), (.19, .12, 2900), (.36, .07, 4100), (.45, .14, 3400))]),
    'thud': pad(tone(85, .35, 11, -.4) * 1.3, noise(.12, 100, 1600, 41) * D(.12, 30)), 'poof': noise(.4, 500, 6000, 42) * D(.4, 10) + glide(.4, [(0, 700), (1, 180)], .35) * D(.4, 9),
    'carpass': (noise(1.3, 120, 1600, 43) * .6 + glide(1.3, [(0, 128), (.5, 122), (1, 98)], .6, (1, 2, 3, 4))) * swell(1.3, .5), 'hum': seq(*[(a, glide(d, [(0, f), (1, f)], 1, (1, 2, 3)) * swell(d, .2)) for a, d, f in ((0, .16, 392), (.18, .16, 440), (.36, .16, 494), (.54, .34, 392))]),
    'baa': glide(.5, [(0, 330), (.2, 390), (1, 320)], harm=(1, 2, 3, 4, 5, 6)) * swell(.5, .25) * (1 + .6 * np.sin(2 * np.pi * 13 * _t(.5))),
}
(HERE / 'sfx').mkdir(exist_ok=True)
for k, x in S.items():
    x = (x / np.abs(x).max() * .9 * 32767).astype('<i2')
    with wave.open(str(HERE / 'sfx' / (k + '.wav')), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
