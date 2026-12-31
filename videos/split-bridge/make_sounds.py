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
    'grumble': seq(*[(i * .2, np.tanh(3 * glide(.17, [(0, 150 + 25 * (i % 3)), (.4, 215), (1, 130)], harm=(1, 2, 3, 4, 5))) * swell(.17, .3)) for i in range(7)]),
    'stampf': pad(tone(82, .4, 10, -.4) * 1.2, noise(.12, 80, 1500, 21) * D(.12, 35)),
    'crickets': seq(*[(i * .42 + j * .045, tone(4300, .035, 4) * swell(.035)) for i in range(4) for j in range(4)]),
    'sneak': seq(*[(i * .18, pluck(f, .3)) for i, f in enumerate((165, 208, 247, 208))]),
    'squeal': seq(*[(i * .3, glide(.2, [(0, 1500), (.5, 1950), (1, 1600)], harm=(1, 3)) * swell(.2)) for i in range(4)]),
    'pour': noise(1.4, 150, 1800, 22) * swell(1.4, .3) * (.6 + .4 * np.abs(np.sin(2 * np.pi * 9 * _t(1.4)))),
    'glop': seq((0, glide(.2, [(0, 300), (.6, 120), (1, 520)]) * swell(.2, .3)), (.12, noise(.14, 200, 1500, 23) * D(.14, 26) * .5)),
    'scrape': seq(*[(i * .42, noise(.36, 1200, 5200, 24 + i) * swell(.36, .5)) for i in range(2)]),
    'mwah': seq((0, noise(.06, 900, 5000, 26) * D(.06, 50)), (.05, glide(.3, [(0, 330), (.3, 520), (1, 390)], harm=(1, 2, 3)) * swell(.3, .2) * .6)),
    'sparkle': seq(*[(i * .06, tone(f, .5, 9)) for i, f in enumerate((1976, 2489, 2960, 3729))]),
    'dreamy': seq(*[(i * .11, tone(f, 1.0, 3) * .7) for i, f in enumerate((392, 494, 587, 740, 988))]),
    'scratch': seq(*[(i * .12, noise(.1, 1500, 6500, 30 + i) * swell(.1, .4) * (.6 + .4 * r.random())) for i in range(6)]),
    'dot': pad(tone(420, .12, 30), noise(.03, 1000, 6000, 40) * .5),
    'sizzle': noise(1.5, 4500, 13000, 41) * swell(1.5, .4) * (.5 + .5 * r.random(int(1.5 * SR)) ** 3),
    'riser': glide(1.1, [(0, 400), (1, 1700)]) * swell(1.1, .9),
    'groan': np.tanh(3 * glide(1.5, [(0, 62), (.3, 88), (.5, 70), (.8, 104), (1, 84)], harm=(1, 2, 3, 5, 7))) * swell(1.5, .5) * (1 + .3 * np.sin(2 * np.pi * 7 * _t(1.5))),
    'strain': glide(1.6, [(0, 240), (1, 760)], harm=(1, 2, 3, 4)) * swell(1.6, .93) * (1 + .6 * np.sin(2 * np.pi * 34 * _t(1.6))),
    'tick': pad(noise(.06, 1500, 9000, 42) * D(.06, 70), (tone(900, .09, 40))),
    'boom': pad(tone(48, 1.3, 4, -.4) * 1.5, tone(96, .5, 9, -.5), noise(1.2, 60, 3200, 43) * D(1.2, 6), noise(.4, 3000, 12000, 44) * D(.4, 12) * .5),
    'rubble': seq(*[(r.random() * .7, pad(noise(.08, 200, 3000, 50 + i) * D(.08, 45), tone(130 + 200 * r.random(), .09, 35)) * (.4 + .6 * r.random())) for i in range(16)]),
    'skid': (glide(.55, [(0, 1250), (.5, 1100), (1, 760)], harm=(1, 2, 3)) + noise(.55, 1500, 6000, 70) * 1.2) * swell(.55, .3),
    'horn': seq(*[(a, sum(np.sign(tone(f, .18, .5)) for f in (415, 523)) * swell(.18, .3)) for a in (0, .24)]),
    'fire': seq(*[(r.random() * 1.2, noise(.03, 700, 8000, 80 + i) * D(.03, 90) * r.random()) for i in range(34)], (0, noise(1.3, 100, 700, 79) * swell(1.3, .5) * .12)),
    'banjo': seq(*[(i * .12, pluck(f, .5)) for i, f in enumerate((392, 494, 587, 784, 587, 784))]),
    'swipe': noise(.24, 1200, 8000, 90) * swell(.24, .6),
    'ping': tone(1568, .7, 7) + .5 * tone(3136, .7, 11),
    'sigh': noise(.6, 500, 2600, 91) * swell(.6, .25) + .25 * glide(.6, [(0, 520), (1, 300)]) * swell(.6, .2),
    'engine': np.tanh(2 * glide(1.2, [(0, 78), (.5, 96), (1, 88)], harm=(1, 2, 3, 4))) * swell(1.2, .5),
    'bump': pad(tone(105, .22, 18, -.35) * 1.2, noise(.07, 200, 2600, 92) * D(.07, 50), seq((.05, tone(640, .12, 28) * .3))),
    'dundun': seq(*[(a, np.tanh(2 * glide(d, [(0, f), (1, f * .97)], harm=(1, 2, 3, 4, 5))) * swell(d, .15)) for a, f, d in ((0, 147, .22), (.26, 147, .22), (.52, 104, .7))]),
    'whistle': seq(*[(a, glide(d, [(0, f * .96), (.2, f), (1, f)]) * swell(d, .3)) for a, f, d in ((0, 1319, .2), (.24, 1568, .2), (.48, 1976, .3), (.84, 1760, .2), (1.08, 1568, .35))]),
    'clang': seq(*[(a, sum(tone(f, .4, k) for f, k in ((1250, 11), (2130, 14), (3370, 18))) * v) for a, v in ((0, 1), (.2, .5), (.36, .25))]),
    'sting': sum(np.tanh(2 * glide(.8, [(0, f * .94), (.08, f), (1, f)], harm=(1, 2, 3, 4))) for f in (196, 233, 277, 330)) * D(.8, 3.5),
}
(HERE / 'sfx').mkdir(exist_ok=True)
for k, x in S.items():
    x = (x / np.abs(x).max() * .9 * 32767).astype('<i2')
    with wave.open(str(HERE / 'sfx' / (k + '.wav')), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
