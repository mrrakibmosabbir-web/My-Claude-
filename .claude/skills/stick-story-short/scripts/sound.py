"""Sound: every effect and the default music are made here with numpy, so nothing in them belongs to anybody else."""
import re
import subprocess

import numpy as np

SR = 48000


def _t(d):
    return np.arange(int(d * SR)) / SR


def tone(f, d, k=8., up=0.):
    q = _t(d)
    return np.sin(2 * np.pi * np.cumsum(f * (1 + up * q / d)) / SR) * np.exp(-q * k)


def noise(d, lo, hi, seed=1):
    x = np.fft.rfft(np.random.default_rng(seed).standard_normal(int(d * SR)))
    f = np.fft.rfftfreq(int(d * SR), 1 / SR)
    x[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(x, int(d * SR))
    return y / np.abs(y).max()


def swell(d, peak=.4):
    q = _t(d) / d
    return np.interp(q, [0, peak, 1], [0, 1, 0]) ** 1.6


def seq(*parts):
    out = np.zeros(max(int(a * SR) + len(x) for a, x in parts))
    for a, x in parts:
        out[int(a * SR):int(a * SR) + len(x)] += x
    return out


SFX = {
    'whoosh': lambda: noise(.55, 300, 3500) * swell(.55),
    'pop': lambda: tone(420, .12, 30, 1.2),
    'alarm': lambda: seq(*[(i * .12 + j * .75, tone(1560, .08, 6)) for j in range(2) for i in range(4)]),
    'steps': lambda: seq(*[(i * .21, noise(.07, 120, 1200, i) * np.exp(-_t(.07) * 60)) for i in range(12)]),
    'thud': lambda: tone(120, .35, 12, -.4) + .3 * noise(.35, 40, 400) * np.exp(-_t(.35) * 18),
    'bell': lambda: tone(880, 1.6, 3) + .5 * tone(2210, 1.6, 5) + .25 * tone(3520, 1.6, 7),
    'sparkle': lambda: seq(*[(i * .08, tone(f, .7, 6)) for i, f in enumerate((1568, 1976, 2637))]),
    'tick': lambda: tone(2600, .04, 90),
    'ding': lambda: tone(1320, .8, 5),
    'boing': lambda: np.sin(2 * np.pi * np.cumsum(180 + 90 * np.sin(2 * np.pi * 9 * _t(.6)) * np.exp(-_t(.6) * 4)) / SR) * np.exp(-_t(.6) * 5),
    'coins': lambda: seq(*[(i * .07 + .02 * (i % 3), tone(f, .22, 22) + .5 * tone(f * 1.51, .22, 26)) for i, f in enumerate((3100, 3600, 2900, 3900, 3300, 4100, 3000, 3700, 3400, 4000, 3200, 3800))]),
    'flutter': lambda: seq(*[(i * .035, noise(.03, 1500, 9000, i) * np.exp(-_t(.03) * 90)) for i in range(9)]),
    'chips': lambda: seq(*[(i * .055, noise(.03, 1800, 6000, i + 40) * np.exp(-_t(.03) * 130) + .4 * tone(2500 + 170 * (i % 3), .03, 110)) for i in range(7)]),
    'twang': lambda: sum(tone(f, 1.3, 3.5, -.012) for f in (110, 164.8, 220, 277.2)) * (1 + .5 * np.sin(2 * np.pi * 6 * _t(1.3))),
    'fire': lambda: noise(1.8, 150, 1800, 7) * swell(1.8, .3) * (1 + .4 * np.sin(2 * np.pi * 11 * _t(1.8))),
    'riser': lambda: tone(180, 1., 0, 3.) * (_t(1.) ** 2) + .5 * noise(1., 800, 6000, 9) * _t(1.) ** 3,
    'buzz': lambda: np.sign(tone(140, .35, 2)) * .5 * np.exp(-_t(.35) * 3),
    'boom': lambda: tone(75, 1., 5, -.5) + .35 * noise(1., 40, 900, 3) * np.exp(-_t(1.) * 9),
    'squeak': lambda: np.sin(2 * np.pi * np.cumsum(900 + 260 * np.sin(2 * np.pi * 5 * _t(.35))) / SR) * swell(.35),
    'rumble': lambda: noise(2.5, 40, 450) * swell(2.5, .5),
}


def pluck(f, d=.9):
    q = _t(d)
    return sum(np.sin(2 * np.pi * f * n * q) * np.exp(-q * (4 + 3 * n)) / n ** 1.3 for n in (1, 2, 3, 4))


def tune(length, seed=3):
    """a sneaky western walk: plucked bass, off-beat guitar, soft shaker and a short melody that changes with the seed"""
    r = np.random.default_rng(seed)
    beat, out = .30, np.zeros(int((length + 3) * SR))
    hz = lambda n: 110. * 2 ** (n / 12)
    roots = (0, 0, 5, 0, 7, 5, 0, 7)                    # A minor walk
    mel = [int(r.choice((12, 15, 17, 19, 22, 24))) if r.random() < .5 else None for _ in range(16)]

    def put(x, at, v):
        a = int(at * SR)
        out[a:a + len(x)] += x[:max(0, len(out) - a)] * v
    for i in range(int(length / beat)):
        root, t = roots[i // 8 % 8], i * beat
        if i % 2 == 0:
            put(pluck(hz(root + (0, 7, 12, 7)[i // 2 % 4] - 12), .8), t, .95)
        else:
            for n in (12, 15 if root != 7 else 16, 19):
                put(pluck(hz(root + n), .25), t, .22)
        put(noise(.05, 5000, 12000, i) * np.exp(-_t(.05) * 70), t, .10 if i % 2 else .05)
        if mel[i % 16] is not None and i % 32 >= 8:
            put(pluck(hz(mel[i % 16] + 12), 1.1), t, .30)
    return out[:int(length * SR)]

def read(f, length=None):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    if length and len(x) < length * SR:
        x = np.tile(x, int(length * SR / len(x)) + 1)
    return x[:int(length * SR)] if length else x


def rms(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def mix(p, m, T, out):
    import film
    L = T['length']
    n = int(L * SR)
    vo, fx = np.zeros(n), np.zeros(n)

    def put(bus, x, t):
        i = max(0, int(t * SR))
        x = x[:max(0, n - i)]
        bus[i:i + len(x)] += x
    put(vo, read(p / 'voice.wav'), 0)
    for i, (x, s) in enumerate(zip(T['shots'], m.SHOTS)):
        for name, at, vol in s['sfx']:
            if isinstance(at, str):             # 'word', 'word+.2' or 'word-.1'
                q = re.match(r"^(.+?)([+-][\d.]+)?$", at)
                at = film.word_time(x)(q[1]) + float(q[2] or 0)
            f = p / 'sfx' / name                # own sound file, e.g. sfx/door.mp3
            if name not in SFX and not f.exists():
                raise SystemExit(f'Unknown sound "{name}" in shot {i + 1}. Built in: {", ".join(SFX)}; or put the file into {f.parent}')
            y = SFX[name]() if name in SFX else read(f)
            put(fx, y / np.abs(y).max() * vol, x['start'] + at)
    if m.MUSIC:
        mu = tune(L) if m.MUSIC == 'auto' else read(p / m.MUSIC, L)
        k = int(1.2 * SR)
        mu[-k:] *= np.linspace(1, 0, k)
        env = np.convolve(np.abs(vo[::48]), np.ones(150) / 150, 'same')     # 1 kHz envelope, 150 ms
        talk = np.convolve(np.clip(env / .02, 0, 1), np.ones(300) / 300, 'same')
        level = rms(vo[np.abs(vo) > .02]) if vo.any() else -18
        mu *= 10 ** ((level - getattr(m, 'MUSIC_GAP', 14) - rms(mu)) / 20)       # music stays well under the voice
        mu *= 1 - .45 * np.interp(np.arange(n), np.arange(len(talk)) * 48, talk)[:len(mu)]
    else:
        mu = 0
    y = np.repeat((vo + fx + mu)[:, None], 2, 1).astype(np.float32)
    f = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-af', f"loudnorm=I={getattr(m, 'LOUD', -14)}:TP=-1:LRA=9", '-ar', str(SR), str(out)], stdin=subprocess.PIPE)
    f.communicate(y.tobytes())
    if f.returncode:
        raise SystemExit('Mixing the sound failed')
