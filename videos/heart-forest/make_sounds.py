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
    'hmm': glide(.5, [(0, 200), (.4, 240), (1, 190)], harm=(1, 2, 3)) * swell(.5, .3), 'shh': noise(.55, 2600, 9000, 60) * swell(.55, .35),
    'bloom': seq(*[(i * .045, tone(f * (1 + i // 8), .4, 9)) for i, f in enumerate((587, 659, 740, 880, 988, 1175, 1319, 1480) * 3)]),
    'grasssteps': seq(*[(i * .34, noise(.16, 900, 5000, 62 + i) * swell(.16, .3)) for i in range(4)]), 'creak': glide(.35, [(0, 260), (.5, 330), (1, 240)], harm=(1, 2, 3, 5, 7)) * swell(.35, .4) * (1 + .7 * np.sin(2 * np.pi * 38 * _t(.35))),
    'seasons': seq(*[(i * .1, tone(f, .35, 12)) for i, f in enumerate([784, 880, 988, 1175] * 4)]), 'ding1': tone(1175, 1.1, 4) + .4 * tone(1175 * 2.76, .0 + 1.1, 9),
    'burner': noise(.9, 120, 3800, 70) * np.minimum(1, _t(.9) * 18) * np.minimum(1, (.9 - _t(.9)) * 5), 'gasp': noise(.32, 1400, 6500, 71) * swell(.32, .7), 'grab': pad(noise(.07, 400, 3500, 72) * D(.07, 50), tone(240, .12, 30)),
    'shutter': seq((0, noise(.05, 2000, 9000, 73) * D(.05, 80)), (.07, noise(.06, 1500, 8000, 74) * D(.06, 70)), (.05, tone(1900, .05, 90) * .5)),
    'awe': sum(glide(2.4, [(0, f), (1, f)], 1, (1, 2, 3)) for f in (174.6, 220, 261.6, 349.2, 440)) * np.minimum(1, _t(2.4) * 2.5) * np.minimum(1, (2.4 - _t(2.4)) * 1.2) + seq(*[(i * .08, pluck(f, 1.5) * 1.6) for i, f in enumerate((349, 440, 523, 698, 880, 1047, 1397))], (0, np.zeros(int(2.4 * SR))))[:int(2.4 * SR)],
    'beat': seq((0, tone(62, .3, 12, -.3)), (.2, tone(55, .4, 10, -.3) * .8)), 'bell1': tone(880, 1.4, 3.5) + .35 * tone(2428, 1.4, 7), 'swish': noise(.4, 500, 4200, 80) * swell(.4, .4),
    'shine': seq(*[(i * .05, tone(f, .8, 6)) for i, f in enumerate((1319, 1661, 1976, 2637))]), 'fly': glide(1.1, [(0, 420), (.8, 1250), (1, 1320)]) * swell(1.1, .6) * .5 + seq(*[(i * .07, tone(700 + 60 * i, .16, 22)) for i in range(13)], (0, np.zeros(int(1.1 * SR))))[:int(1.1 * SR)],
    'giggle': seq(*[(i * .13, glide(.1, [(0, 780 + 60 * (i % 2)), (.4, 980), (1, 800)], harm=(1, 2, 3)) * swell(.1, .3)) for i in range(4)]),
}
(HERE / 'sfx').mkdir(exist_ok=True)
for k, x in S.items():
    x = (x / np.abs(x).max() * .9 * 32767).astype('<i2')
    with wave.open(str(HERE / 'sfx' / (k + '.wav')), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
