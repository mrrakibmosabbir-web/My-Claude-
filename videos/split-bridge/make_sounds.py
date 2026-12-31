"""All sound effects of this film, made with numpy (no sound of the earlier films is used again) -> sfx/*.wav"""
import pathlib, sys, wave
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / '.claude/skills/stick-story-short/scripts'))
from sound import SR, _t, noise, seq, swell, tone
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
r = np.random.default_rng(4)
def motor(d, ks, s): # two-stroke engine with a whining blade
    q = _t(d); return np.tanh(2 * glide(d, ks, harm=(1, 2, 3, 4, 5, 7))) * .6 + glide(d, [(u, f * 9.2) for u, f in ks], .22, (1, 2)) + noise(d, 1200, 7000, s) * .25
S = {
    'pop': seq((0, noise(.05, 300, 5000, 1) * D(.05, 60) * 1.4), (.02, tone(190, .2, 18, -.4)), *[(.08 + .05 * i, noise(.08, 3500, 11000, i + 5) * swell(.08) * .35) for i in range(9)]),
    'rev': motor(.75, [(0, 70), (.35, 165), (.6, 120), (1, 150)], 2) * swell(.75, .3),
    'grind': pad(motor(1.05, [(0, 130), (.3, 150), (.6, 138), (1, 175)], 3) * np.minimum(1, _t(1.05) * 30), noise(1.05, 3000, 11000, 4) * (.5 + .3 * np.sin(2 * np.pi * 31 * _t(1.05))) * .7) * np.minimum(1, (1.05 - _t(1.05)) * 14),
    'crack': pad(tone(74, .7, 7, -.45) * 1.2, noise(.14, 500, 7000, 6) * D(.14, 26), seq((.07, noise(.1, 700, 6000, 7) * D(.1, 35) * .7), (.15, noise(.3, 200, 2500, 8) * D(.3, 12) * .6))),
    'stretch': glide(.5, [(0, 190), (.7, 520), (1, 480)], harm=(1, 2, 3, 4)) * swell(.5, .7) * (1 + .5 * np.sin(2 * np.pi * 27 * _t(.5))),
    'water': noise(1.7, 250, 2200, 9) * swell(1.7, .5) * (1 + .4 * np.sin(2 * np.pi * 1.7 * _t(1.7))),
    'birds': seq(*[(i * .16, glide(.12, [(0, 2500 + 200 * (i % 2)), (.5, 3300), (1, 2700)]) * swell(.12)) for i in range(6)]),
    'fall': glide(.75, [(0, 1150), (.3, 1000), (1, 260)]) * swell(.75, .2) * (1 + .25 * np.sin(2 * np.pi * 8 * _t(.75))),
}
(HERE / 'sfx').mkdir(exist_ok=True)
for k, x in S.items():
    x = (x / np.abs(x).max() * .9 * 32767).astype('<i2')
    with wave.open(str(HERE / 'sfx' / (k + '.wav')), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
