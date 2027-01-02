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
r = np.random.default_rng(77)
def honk2(d): return sum(np.sign(glide(d, [(0, f), (.06, f * 1.02), (.9, f), (1, f * .94)])) * .5 + glide(d, [(0, f), (1, f)], 1, (1, 2, 3, 4)) for f in (233, 277, 349)) * np.minimum(1, _t(d) * 30) * np.minimum(1, (d - _t(d)) * 9)
S = {
    'zoomin': (noise(1.2, 150, 1900, 1) * .6 + glide(1.2, [(0, 190), (.5, 170), (1, 120)], .6, (1, 2, 3))) * swell(1.2, .35), 'beeps': seq(*[(i * .3, tone(1250, .1, 6)) for i in range(4)]),
    'fallw': glide(.75, [(0, 1500), (1, 380)]) * swell(.75, .25), 'pebble': seq(*[(a, pad(tone(f, .07, 60), noise(.04, 1500, 6000, i) * D(.04, 80))) for i, (a, f) in enumerate(((0, 1900), (.13, 1500), (.22, 1700), (.34, 1200), (.5, 900)))]),
    'gravel': seq((0, noise(1.9, 900, 7500, 3) * swell(1.9, .3) * (.7 + .3 * np.abs(np.sin(2 * np.pi * 11 * _t(1.9))))), *[(r.random() * 1.7, noise(.03, 1200, 8000, 10 + i) * D(.03, 90) * 1.3) for i in range(90)]),
    'crunch': seq(*[(i * .02 + .01 * r.random(), noise(.05, 700, 6000, 120 + i) * D(.05, 60)) for i in range(12)]), 'kettle2': glide(.8, [(0, 500), (.5, 1800), (1, 2100)], harm=(1, 2)) * swell(.8, .8) + noise(.8, 3000, 9000, 4) * swell(.8, .8) * .5,
    'grr': glide(.9, [(0, 95), (.5, 125), (1, 85)], harm=(1, 2, 3, 4, 5, 6)) * swell(.9, .3) * (1 + .7 * np.sin(2 * np.pi * 27 * _t(.9))), 'hmm2': glide(.55, [(0, 130), (.5, 120), (1, 165)], harm=(1, 2, 3)) * swell(.55, .3), 'dingding': pad(tone(1568, .9, 5), seq((.09, tone(2093, .9, 5)))),
    'dive': pad(noise(.5, 600, 7000, 6) * D(.5, 9), tone(70, .3, 12, -.4) * 1.1), 'click2': pad(noise(.04, 2500, 9000, 7) * D(.04, 90), seq((.07, noise(.05, 1500, 8000, 8) * D(.05, 80)))), 'eagle': seq(*[(a, glide(.3, [(0, 2100), (.2, 2700), (1, 1700)], harm=(1, 2)) * swell(.3, .2)) for a in (0, .3)]),
    'wind2': noise(1.4, 200, 900, 9) * swell(1.4, .5) * (1 + .5 * np.sin(2 * np.pi * 1.2 * _t(1.4))), 'roll': seq(*[(i * .15, noise(.09, 800, 3500, 30 + i) * swell(.09, .3)) for i in range(6)]), 'popA': glide(.11, [(0, 260), (1, 760)]) * D(.11, 18), 'popB': glide(.11, [(0, 340), (1, 980)]) * D(.11, 18),
    'gull': seq(*[(a, glide(.24, [(0, 900), (.25, 1500), (1, 1000)], harm=(1, 2, 3)) * swell(.24, .25)) for a in (0, .27, .54)]), 'whump': pad(noise(.22, 150, 2600, 11) * D(.22, 16), tone(140, .2, 18, .5)), 'creak2': seq(*[(a, glide(.13, [(0, f), (1, f * 1.3)], harm=(1, 2, 3, 5)) * swell(.13, .4)) for a, f in ((0, 300), (.16, 260), (.3, 340))]),
    'ahh': glide(.6, [(0, 190), (.2, 210), (1, 130)], harm=(1, 2, 3, 4)) * swell(.6, .2), 'clinkg': pad(tone(2637, .5, 11), tone(3520, .5, 14) * .6, seq((.13, tone(2960, .4, 12)))), 'sip': noise(.4, 1200, 4500, 12) * swell(.4, .6) * (1 + .8 * np.sin(2 * np.pi * 31 * _t(.4))),
    'surf': noise(2.4, 300, 3500, 13) * swell(2.4, .45), 'bighorn': honk2(1.1),
}
(HERE / 'sfx').mkdir(exist_ok=True)
for k, x in S.items():
    x = (x / np.abs(x).max() * .9 * 32767).astype('<i2')
    with wave.open(str(HERE / 'sfx' / (k + '.wav')), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
