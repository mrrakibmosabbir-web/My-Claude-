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
r = np.random.default_rng(12)
A = lambda d, a=30, b=20: np.minimum(1, _t(d) * a) * np.minimum(1, (d - _t(d)) * b)
def engine(d, ks, s): return (np.tanh(2.4 * glide(d, ks, harm=(1, 1.5, 2, 3, 4, 6))) * .7 + noise(d, 200, 2600, s) * .3) * A(d, 20, 8)
def crowd(d, s): return (noise(d, 500, 3200, s) * .7 + sum(glide(d, [(0, f), (.4, f * 1.25), (1, f * 1.1)], .12, (1, 2, 3)) for f in (310, 370, 420, 505, 560))) * swell(d, .3)
bell = lambda f, d=.7, k=6: tone(f, d, k) + .4 * tone(f * 2.76, d, k * 1.8)
S = {
    'racer': engine(1.4, [(0, 105), (.3, 170), (.34, 128), (.75, 215), (1, 230)], 1),
    'racer2': engine(1.5, [(0, 190), (.25, 260), (.3, 175), (.8, 285), (1, 200)], 2),
    'zoom': glide(.5, [(0, 330), (.45, 300), (.6, 200), (1, 160)], harm=(1, 2, 3, 4)) * swell(.5, .5) + noise(.5, 400, 4000, 3) * swell(.5, .5),
    'slosh': seq(*[(i * .16, glide(.2, [(0, 420), (.5, 230), (1, 520)]) * swell(.2) + noise(.2, 300, 1800, 4 + i) * swell(.2) * .5) for i in range(3)]),
    'cheer': crowd(1.5, 9), 'tada': seq((0, sum(glide(.13, [(0, f), (1, f)], .5, (1, 2, 3, 4)) for f in (392, 494, 587)) * A(.13, 90, 40)), (.16, sum(glide(.6, [(0, f), (1, f)], .5, (1, 2, 3, 4)) for f in (523, 659, 784)) * A(.6, 90, 5))),
    'huh': glide(.35, [(0, 210), (.5, 240), (1, 380)], harm=(1, 2, 3, 4)) * swell(.35, .4), 'click': seq((0, tone(2300, .05, 90)), (.05, tone(1500, .05, 80))),
    'musicbox': seq(*[(i * .16, bell(f, .9, 5)) for i, f in enumerate((1047, 1319, 1568, 1319, 1760, 1568, 1319, 1047))]),
    'coo': seq((0, glide(.22, [(0, 520), (.5, 760), (1, 640)], harm=(1, 2)) * swell(.22)), (.26, glide(.3, [(0, 620), (.4, 900), (1, 700)], harm=(1, 2)) * swell(.3))),
    'rustle': noise(.35, 2500, 9000, 14) * swell(.35) * (.5 + .5 * r.random(int(.35 * SR))), 'sneeze': seq((0, glide(.16, [(0, 700), (1, 1000)], harm=(1, 2)) * swell(.16, .8) * .5), (.18, noise(.28, 1200, 8000, 15) * D(.28, 14) + glide(.28, [(0, 1100), (1, 500)], .5, (1, 2)) * D(.28, 10))),
    'door': pad(tone(95, .4, 10, -.4) * 1.2, noise(.18, 150, 2500, 16) * D(.18, 24), seq((.12, noise(.1, 300, 2000, 17) * D(.1, 40) * .5))), 'honkw': seq((0, honk(440)), (.2, honk(440))), 'grab': pad(noise(.06, 400, 3000, 18) * D(.06, 60), tone(260, .12, 30)),
    'castor': seq(*[(i * .11, glide(.09, [(0, 1500 + 300 * (i % 3)), (1, 1900)]) * swell(.09) * .4 + noise(.09, 500, 2500, 20 + i) * swell(.09) * .6) for i in range(9)]),
    'screech': (glide(.6, [(0, 1500), (.4, 1320), (1, 980)], harm=(1, 2, 3)) + noise(.6, 1800, 6500, 30)) * swell(.6, .3), 'ticks': seq(*[(i * .2, tone(3200 if i % 2 else 2700, .03, 120)) for i in range(7)]), 'ding1': bell(1568, 1.0, 4),
    'pat': seq((0, noise(.06, 200, 1600, 31) * D(.06, 50)), (.15, noise(.06, 200, 1600, 32) * D(.06, 50))), 'squeakb': glide(.4, [(0, 900), (.4, 1200), (1, 850)], harm=(1, 3)) * swell(.4) * (1 + .4 * np.sin(2 * np.pi * 30 * _t(.4))),
    'whistleg': seq(*[(a, glide(d, [(0, f * .97), (.2, f), (1, f)]) * A(d, 40, 20)) for a, d, f in ((0, .16, 1568), (.18, .16, 1760), (.36, .16, 1976), (.54, .3, 1568))]),
    'boink': glide(.28, [(0, 180), (.3, 460), (1, 300)], harm=(1, 2, 3)) * D(.28, 9), 'cluck': seq(*[(a, glide(d, [(0, 520), (.3, f), (1, 480)], harm=(1, 2, 3, 4, 5)) * swell(d, .25)) for a, d, f in ((0, .08, 760), (.13, .08, 780), (.26, .08, 760), (.4, .26, 1250))]),
    'boots': seq(*[(i * .19, pad(noise(.07, 100, 1100, 40 + i) * D(.07, 50), tone(110, .08, 40))) for i in range(3)]), 'rattle': seq(*[(i * .085, pad(noise(.05, 700, 4500, 50 + i) * D(.05, 70), tone(300 + 90 * (i % 3), .06, 50) * .6)) for i in range(8)]),
    'bowlset': pad(bell(1180, .4, 14), tone(150, .15, 26)), 'pourdrip': noise(.9, 300, 2600, 60) * swell(.9, .3) * (.6 + .4 * np.abs(np.sin(2 * np.pi * 11 * _t(.9)))) + glide(.9, [(0, 320), (1, 700)], .25) * swell(.9, .5), 'drip': glide(.16, [(0, 700), (.3, 500), (1, 1500)]) * D(.16, 14),
    'dun': seq((0, sum(tone(f, .5, 6) for f in (98, 147, 196))), (.42, sum(tone(f, .9, 4) for f in (92.5, 139, 185)))), 'thump': pad(tone(70, .5, 9, -.45) * 1.4, noise(.16, 200, 4000, 61) * D(.16, 22)), 'splat': pad(noise(.32, 250, 3200, 62) * D(.32, 13), glide(.25, [(0, 420), (1, 110)]) * D(.25, 12)),
    'slurp': seq(*[(i * .24, (noise(.2, 700, 4200, 70 + i) + glide(.2, [(0, 380), (1, 980)], .5)) * swell(.2, .7)) for i in range(4)]),
}
(HERE / 'sfx').mkdir(exist_ok=True)
for k, x in S.items():
    x = (x / np.abs(x).max() * .9 * 32767).astype('<i2')
    with wave.open(str(HERE / 'sfx' / (k + '.wav')), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
