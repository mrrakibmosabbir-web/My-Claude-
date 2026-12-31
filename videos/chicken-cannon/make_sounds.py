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
S = {
    'blast': pad(tone(58, 1.1, 5, -.4) * 1.2, noise(1.1, 60, 2600, 1) * D(1.1, 7), noise(.9, 2500, 9000, 2) * D(.9, 5) * .35),
    'zip': glide(.4, [(0, 500), (.5, 1900), (1, 700)], harm=(1, 2)) * swell(.4, .3) * .4 + noise(.4, 1500, 8000, 3) * swell(.4, .3),
    'swish': noise(.32, 900, 6500, 5) * swell(.32, .55),
    'cluck': seq((0, honk(620) * .6), (.17, honk(560) * .6), (.34, np.sign(glide(.3, [(0, 600), (.3, 1050), (1, 700)])) * swell(.3, .3))),
    'bonk': pad(tone(210, .3, 16, -.45), tone(95, .4, 11, -.3), noise(.05, 300, 3000, 6) * D(.05, 60) * .6),
    'boingy': glide(.55, [(0, 220), (.15, 420), (.3, 240), (.45, 380), (.6, 250), (.8, 320), (1, 270)], harm=(1, 3)) * D(.55, 5),
    'wheels': noise(1.1, 200, 1500, 7) * swell(1.1, .4) * (1 + .7 * np.sign(np.sin(2 * np.pi * 13 * _t(1.1)))),
    'beep': tone(1850, .11, 1) * swell(.11, .2),
    'squish': pad(noise(.28, 200, 1400, 8) * swell(.28, .3) * np.abs(np.sin(2 * np.pi * 17 * _t(.28))), glide(.28, [(0, 160), (1, 420)]) * swell(.28, .6) * .7),
    'clank': sum(tone(f, .5, k) for f, k in ((430, 9), (1130, 12), (1720, 15), (2890, 20))),
    'jet': noise(1.5, 180, 2600, 9) * swell(1.5, .35) + .25 * glide(1.5, [(0, 1100), (.35, 1500), (1, 600)]) * swell(1.5, .35),
    'glass': seq((0, noise(.12, 2500, 12000, 10) * D(.12, 30)), *[(.03 + .05 * i + .02 * r.random(), tone(2300 + 2600 * r.random(), .3, 22) * .45) for i in range(9)]),
    'kettle': glide(.8, [(0, 700), (.4, 1500), (1, 1750)], harm=(1, 2)) * swell(.8, .6) * (1 + .3 * np.sin(2 * np.pi * 19 * _t(.8))),
    'paper': seq(*[(i * .045, noise(.05, 1800, 9000, i + 60) * swell(.05) * (.5 + .5 * r.random())) for i in range(16)]),
    'till': seq((0, noise(.06, 700, 4000, 11) * D(.06, 60)), (.1, tone(2090, .9, 5) + tone(2790, .9, 6))),
    'drill': np.sign(glide(.6, [(0, 90), (.2, 190), (.8, 200), (1, 80)])) * swell(.6) * .6 + noise(.6, 1500, 5000, 12) * swell(.6) * .3,
    'wahwah': seq((0, glide(.24, [(0, 330), (1, 310)], harm=(1, 2, 3, 4)) * swell(.24)), (.25, glide(.6, [(0, 262), (1, 220)], harm=(1, 2, 3, 4)) * swell(.6, .2) * (1 + .3 * np.sin(2 * np.pi * 6 * _t(.6))))),
    'stomp': pad(tone(70, .5, 9, -.35), noise(.2, 60, 900, 13) * D(.2, 25)),
    'slide': glide(.95, [(0, 1250), (.45, 760), (.55, 820), (1, 300)]) * swell(.95, .3),
    'plop': glide(.16, [(0, 240), (.5, 170), (1, 760)]) * swell(.16, .4),
    'cheer': seq(*[(r.random() * .25, voice(210 + 330 * r.random(), .9, i) * .12) for i in range(16)], *[(.1 + r.random() * 1.2, clap(i) * .3) for i in range(44)]),
    'party': np.sign(glide(.55, [(0, 300), (.2, 480), (.8, 500), (1, 380)])) * swell(.55, .3),
    'bark': seq(*[(a, glide(.13, [(0, 330), (.3, 620), (1, 260)], harm=(1, 2, 3, 4, 5)) * swell(.13, .25) + noise(.13, 500, 3000, 14) * swell(.13, .25) * .5) for a in (0, .2)]),
    'bubble': seq(*[(i * .09 + .03 * r.random(), glide(.07, [(0, 260 + 120 * r.random()), (1, 700)]) * swell(.07)) for i in range(8)]),
    'honk': seq((0, honk(380)), (.2, honk(350))),
    'stamp': pad(tone(130, .3, 18, -.3), noise(.09, 100, 2500, 15) * D(.09, 45)),
    'uke': seq(*[(i * .07, sum(np.sin(2 * np.pi * f * n * _t(.8)) * np.exp(-_t(.8) * (6 + 3 * n)) / n for n in (1, 2, 3))) for i, f in enumerate((392, 523.3, 659.3, 880))]),
    'chime': seq((0, tone(784, .9, 4)), (.3, tone(587, 1.1, 4))),
    'gasp': noise(.45, 900, 4200, 16) * swell(.45, .75),
    'squeaky': seq((0, glide(.17, [(0, 900), (1, 1500)]) * swell(.17)), (.2, glide(.17, [(0, 1500), (1, 950)]) * swell(.17))),
    'tink': tone(2637, .9, 6) + .6 * tone(3951, .9, 8),
    'claps': seq(*[(1.55 * i / 90 + .03 * r.random(), clap(i + 200) * (.4 + .6 * r.random())) for i in range(90)]),
    'harp': seq(*[(i * .075, tone(f, 1.1, 4)) for i, f in enumerate((523.3, 659.3, 784, 987.8, 1174.7, 1568))]),
}
(HERE / 'sfx').mkdir(exist_ok=True)
for k, x in S.items():
    x = (x / np.abs(x).max() * .9 * 32767).astype('<i2')
    with wave.open(str(HERE / 'sfx' / (k + '.wav')), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
