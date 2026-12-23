"""Christmas Eve, 1944 - 38-second film. Narration: own_voice.mp3 (word times in prepare.py)."""
import functools
import json, pathlib, wave
import numpy as np
import engine as E
from engine import *  # noqa

VOICE, RATE = 'en-US-AndrewNeural', '+0%'      # not used, the film has its own recording
MUSIC = 'music.wav'
CAPTIONS, CAPTION_LETTERS = True, 11
CAPTION_FONT = ('Inter Display Black', 'Inter Black', 'Arial')
TAIL = .8

# ------------------------------------------------------------------ cast
US, DE = '#6f7040', '#66756f'
CAST['us1'] = dict(top=US, trim='#3c3d22', hat='m1', hatc='#59602f', band='#3c3d22', vest='plain', brow='#5a3a1c')
CAST['us2'] = dict(top='#7d7348', trim='#3c3d22', hat='m1', hatc='#626636', band='#3c3d22', vest='plain', brow='#1f1512', stache='#2a1a14')
CAST['us3'] = dict(top=US, trim='#3c3d22', hat='hair', hatc='#b8742c', band='#3c3d22', vest='plain', brow='#8a4f1c')
CAST['de1'] = dict(top=DE, trim='#2c3835', hat='cap', hatc='#52605b', band='#2c3835', vest='plain', brow='#4a4038')
CAST['de2'] = dict(top='#5c6a66', trim='#2c3835', hat='steel', hatc='#414d4a', band='#2c3835', vest='plain', brow='#2a1e1a')
CAST['de3'] = dict(top=DE, trim='#2c3835', hat='steel', hatc='#475350', band='#2c3835', vest='plain', brow='#c79a4a')
CAST['de4'] = dict(top='#5c6a66', trim='#2c3835', hat='steel', hatc='#3d4946', band='#2c3835', vest='plain', brow='#6a4a2a', stache='#6a4a2a')
CAST['elis'] = dict(top='#9c3346', trim='#f6e6cc', hat='scarf', hatc='#d8574a', band='#ffe2b0', vest='plain', brow='#5a3218', lash=1)
CAST['fritz'] = dict(top='#3f7fb0', trim='#5a2c1c', hat='hair', hatc='#e0b04a', band='#000000', vest='braces', brow='#a87a2a')
CAST['fritz96'] = dict(top='#35568c', trim='#c43c3c', hat='hair', hatc='#a9a6ad', band='#000000', vest='coat', brow='#8a878e')
CAST['ralph'] = dict(top='#b5532e', trim='#5a2c1c', hat='old', hatc='#f1eee8', band='#000000', vest='plain', brow='#d8d4cc')
_hat = E.hat


def hat(c, k, r=40.):
    h, kind = k['hatc'], k['hat']
    if kind not in ('m1', 'steel', 'cap', 'hair', 'old', 'scarf'):
        return _hat(c, k, r)
    with at(c, 0, 0, r / 40):
        if kind == 'm1':
            form(c, curve([(-42, -12), (-41, -34), (-24, -55), (0, -61), (24, -55), (41, -34), (42, -12)], True), h, 5.4)
            c.save()
            c.clipPath(curve([(-42, -12), (-41, -34), (-24, -55), (0, -61), (24, -55), (41, -34), (42, -12)], True), True)
            for i in range(-8, 9):
                c.drawPath(poly((i * 11 - 40, -8), (i * 11 + 20, -66), close=False), pen(1.6, k['band'], .7))
                c.drawPath(poly((i * 11 + 40, -8), (i * 11 - 20, -66), close=False), pen(1.6, k['band'], .7))
            c.restore()
            form(c, curve([(-48, -14), (0, -21), (48, -14), (46, -8), (0, -14), (-46, -8)], True), h, 4.6)
        elif kind == 'steel':
            form(c, curve([(-40, -18), (-40, -36), (-24, -56), (0, -61), (24, -56), (40, -36), (40, -18)], True), h, 5.4)
            form(c, curve([(-40, -22), (0, -26), (40, -22), (46, -4), (53, 9), (42, 7), (34, -11), (0, -16), (-34, -11), (-42, 7), (-53, 9), (-46, -4)], True), h, 5)
        elif kind == 'cap':
            form(c, curve([(-37, -18), (-40, -40), (-20, -57), (6, -58), (30, -52), (39, -34), (37, -18)], True), h, 5.2)
            form(c, box(-38, -30, 76, 13, 4), dark(h, .12), 4)
            form(c, curve([(-33, -19), (0, -23), (33, -19), (28, -9), (0, -6), (-28, -9)], True), dark(h, .35), 4.6)
        elif kind == 'hair':
            form(c, curve([(-41, -4), (-44, -26), (-30, -48), (-6, -54), (16, -55), (36, -42), (44, -22), (41, -4), (33, -22), (16, -30), (-4, -26), (-20, -32), (-33, -20)], True), h, 5)
        elif kind == 'old':
            for s in (-1, 1):
                form(c, curve([(s * 38, -26), (s * 50, -20), (s * 52, -4), (s * 46, 10), (s * 38, 4)], True), h, 4.6)
            c.drawPath(curve([(-14, -39), (0, -46), (16, -40)]), pen(4, h))
            for s in (-1, 1):
                c.drawPath(oval(s * 17, -3, 16.5), pen(2.4, '#8a7440'))
            c.drawPath(poly((-2, -3), (2, -3), close=False), pen(3, '#6a5a3a'))
        else:
            form(c, curve([(-39, 6), (-40, -20), (-20, -40), (0, -34), (20, -40), (40, -20), (39, 6), (30, -14), (0, -27), (-30, -14)], True), '#8a5426', 4.4)
            form(c, curve([(-43, 14), (-47, -18), (-32, -46), (0, -57), (32, -46), (47, -18), (43, 14), (37, -16), (18, -36), (0, -40), (-18, -36), (-37, -16)], True), h, 5)
            for x, y in ((-34, -30), (-14, -47), (14, -47), (34, -30), (-42, -10), (42, -10)):
                c.drawPath(oval(x, y, 3), fill(k['band']))


E.hat = hat


def fist(c, x, y, r=8., fingers=0, rot=0.):
    """a hand in the colour of the face; 1 finger points up, 5 = open palm"""
    n = [(-90, 25)] if fingers == 1 else [(rot + (i - (fingers - 1) / 2) * 27, 19 if 0 < i < fingers - 1 else 16) for i in range(fingers)]
    if fingers == 5:
        n = [(-152, 17), (-116, 22), (-93, 24), (-70, 22), (-30, 17)]
    p = [poly((x, y), (x + cos(math.radians(g)) * l, y + sin(math.radians(g)) * l), close=False) for g, l in n]
    for q in p:
        c.drawPath(q, pen(11))
    c.drawPath(oval(x, y, r + (3 if fingers > 1 else 1.5)), fill(INK))
    for q in p:
        c.drawPath(q, pen(5.4, SKIN))
    c.drawPath(oval(x, y, r - (0 if fingers > 1 else 1.8)), fill(SKIN))


E.fist = fist
_actor = E.actor


def actor(c, who, t=0., walk=None, hl=(-30, -43), hr=(30, -43), **k):
    _actor(c, who, t, walk, hl, hr, **k)


@functools.lru_cache(None)
def loud():
    with wave.open(str(pathlib.Path(__file__).with_name('voice.wav'))) as f:
        x = np.frombuffer(f.readframes(f.getnframes()), '<i2').astype(float)
        q = f.getframerate() // 30
    v = np.array([np.sqrt((x[i:i + q] ** 2).mean()) for i in range(0, len(x) - q, q)])
    return np.clip(v / np.percentile(v, 93), 0, 1)


def lips(T):
    """mouth opening from the real loudness of the voice"""
    v = loud()
    i = int(T * 30)
    a = v[max(0, i - 1):i + 2]
    return float(a.mean()) if len(a) and a.mean() > .12 else 0


def mouth(t, a, b):
    return abs(sin(t * 15)) * (.35 + .65 * abs(sin(t * 5.3))) if a < t < b else 0


def blink(t, *when):
    return 1. if any(a < t < a + .11 for a in when) else 0


def elis(c, t, held=None, **k):
    """the mother: a long skirt and an apron over the body"""
    def front(c):
        b = sin(t * 2.6) * 1.2
        form(c, curve([(-24, -78 + b), (24, -78 + b), (36, -44), (43, -10), (0, -5), (-43, -10), (-36, -44)], True), '#5b3556', 5.4)
        form(c, curve([(-15, -78 + b), (15, -78 + b), (22, -44), (24, -18), (0, -15), (-24, -18), (-22, -44)], True), '#f6ead2', 4)
        if held:
            held(c)
    actor(c, 'elis', t, held=front, **k)


def rifle(c, wood='#7d4a28'):
    """rifle lying along x, 110 units long, middle at 0, 0"""
    form(c, curve([(-58, -4), (-56, 10), (-32, 5), (-14, 4), (22, 2), (22, -4), (-14, -5), (-30, -4)], True), wood, 3.6)
    c.drawPath(poly((0, -4), (56, -4), close=False), pen(7))
    c.drawPath(poly((0, -4), (55, -4), close=False), pen(3, '#8a93a0'))
    c.drawPath(curve([(-14, 4), (-10, 11), (-4, 4)]), pen(3))


def back_view(c, who, t, gun=True, bob=0., stool=False, step=None, aim=-62):
    """a soldier seen from behind"""
    k = CAST[who]
    if stool:
        form(c, box(-34, -56, 68, 16, 5), '#8a5532', 5)
        for i in (-1, 1):
            c.drawPath(poly((i * 24, -40), (i * 30, 0), close=False), pen(9))
    for i in () if stool else (-1, 1):
        limb(c, (i * 10, -66), (i * 14, -2 - (max(0, sin(step + (pi if i > 0 else 0))) * 18 if step is not None else 0)), 34, 34, i * .2, 8)
    form(c, curve([(-14, -120 + bob), (14, -120 + bob), (27, -96), (29, -52), (-29, -52), (-27, -96)], True), k['top'], 5.6)
    form(c, box(-29, -78, 58, 9), '#33261f', 3)
    form(c, box(-17, -108 + bob, 34, 28, 6), dark(k['top'], .25), 4.4)
    for s in (-1, 1):
        c.drawPath(curve([(s * 24, -106 + bob), (s * 36, -84), (s * 27, -62)]), pen(8.5))
    if gun:
        with at(c, 6, -96 + bob, 1, aim):
            rifle(c)
    with at(c, 0, -156 + bob + sin(t * 2.6)):
        form(c, oval(0, 0, 40), SKIN, 5.6, .4)
        h = k['hatc']
        if k['hat'] == 'cap':
            form(c, curve([(-38, -14), (-40, -40), (-20, -57), (6, -58), (30, -52), (39, -34), (38, -14)], True), h, 5.2)
            form(c, box(-39, -26, 78, 15, 5), dark(h, .12), 4)
        else:
            form(c, curve([(-42, -4), (-42, -34), (-24, -56), (0, -61), (24, -56), (42, -34), (42, -4), (47, 10), (0, 14), (-47, 10)], True), h, 5.4)


# ------------------------------------------------------------------ sets
@functools.lru_cache(None)
def snow_ground(tint='#dfe8ff'):
    r = random.Random(5)

    def fn(c):
        c.drawPaint(fill(tint))
        for _ in range(200):
            x, y = r.uniform(0, 1700), r.uniform(0, 2600)
            c.drawPath(oval(x, y, r.uniform(60, 260), r.uniform(20, 70)), fill(r.choice(['#ffffff', '#a9b8ea', '#c4cff4']), r.uniform(.12, .4), 22))
        for i in range(26):
            y = i * 100
            for s in (-1, 1):
                x = 850 + s * 26 + 60 * sin(i * .5)
                c.drawPath(oval(x, y + s * 22, 13, 24), fill('#8c9bd6', .75, 3))
    return paint(1700, 2600, fn, .3)


@functools.lru_cache(None)
def pine_img(seed):
    r = random.Random(seed)

    def fn(c):
        form(c, box(186, 690, 28, 110), '#4a2e2c', 6)
        for i in range(6):
            y, w = 700 - i * 112, 185 - i * 27
            q = [(200, y - 190)] + [(200 + w * (j / 6) * (1 if j % 2 else .93), y - 10 * (j % 2) + r.uniform(-6, 10)) for j in range(6, -7, -1)]
            form(c, curve(q, True), mix('#1f5a50', '#2f7a5e', r.random()), 7, .5, .1)
            sn = [(200, y - 186), (200 + w * .55, y - 62), (200 + w * .32, y - 74), (200 + w * .12, y - 48), (200 - w * .16, y - 76), (200 - w * .34, y - 52), (200 - w * .55, y - 62)]
            c.drawPath(curve(sn, True), fill('#f4f8ff'))
    return paint(400, 800, fn, .3)


def pine(s, x, z, h=6., seed=1):
    img = pine_img(seed % 4)
    s.actor(x, -.1, z, lambda c: c.drawImageRect(img, skia.Rect(-h * 25, -h * 100, h * 25, 0), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)), 1.5 - z / 1000)


def logs(c, x, y, w, h, color='#8a5532', step=36, seed=1):
    r = random.Random(seed)
    j = y
    while j < y + h:
        k = mix(lite(color, .08), dark(color, .2), r.random())
        c.drawRect(skia.Rect(x, j, x + w, j + step), grad((0, j), (0, j + step), [lite(k, .2), k, dark(k, .55)]))
        c.drawPath(poly((x, j), (x + w, j), close=False), pen(4, dark(color, .8)))
        for _ in range(int(w / 170)):
            a = r.uniform(x, x + w - 60)
            c.drawPath(curve([(a, j + 14), (a + 30, j + 17), (a + r.uniform(50, 100), j + 14)]), pen(2, dark(color, .6), .6))
        j += step


@functools.lru_cache(None)
def cabin_img(open_=False, morning=False):
    w, h = 7 * PX, 5.6 * PX

    def fn(c):
        wall = poly((70, h), (70, h - 2.5 * PX), (w / 2, h - 5 * PX), (w - 70, h - 2.5 * PX), (w - 70, h))
        c.save()
        c.clipPath(wall, True)
        logs(c, 0, 0, w, h, '#8a5a3a')
        c.drawPaint(grad((0, h - 4 * PX), (0, h), [col('#160a30', .6), col('#160a30', .05)]))
        c.restore()
        c.drawPath(wall, pen(12))
        window(c, 150, h - 1.95 * PX, 130, 130, trim='#c79a62', lit=not morning)
        window(c, w - 280, h - 1.95 * PX, 130, 130, trim='#c79a62', lit=not morning)
        for x in (150, w - 280):
            c.drawPath(curve([(x - 12, h - .9 * PX), (x + 40, h - .99 * PX), (x + 100, h - .97 * PX), (x + 142, h - .9 * PX)], True), fill('#ffffff'))
        x = w / 2 - 68
        form(c, box(x - 12, h - 2.3 * PX, 160, 2.3 * PX), '#c79a62', 7)
        if open_:
            c.drawRect(skia.Rect(x, h - 2.2 * PX, x + 136, h), grad((0, h - 2.2 * PX), (0, h), ['#ffe9a0', '#ffb04a', '#d8742c']))
        else:
            c.drawRect(skia.Rect(x, h - 2.2 * PX, x + 136, h), fill('#6b3a22'))
            for i in range(1, 4):
                c.drawPath(poly((x + i * 34, h - 2.2 * PX), (x + i * 34, h), close=False), pen(4))
            c.drawPath(oval(x + 116, h - 1.05 * PX, 8), fill('#e8b23a'))
        c.drawPath(box(x, h - 2.2 * PX, 136, 2.25 * PX), pen(7))
        form(c, box(w * .73, 40, 70, 210), '#7a5a5a', 7)
        roof = curve([(w / 2, h - 5.25 * PX), (w * .75, h - 3.95 * PX), (w - 6, h - 2.45 * PX), (w - 14, h - 2.1 * PX), (w - 80, h - 2.3 * PX), (w * .74, h - 3.35 * PX), (w / 2, h - 4.6 * PX), (w * .26, h - 3.35 * PX), (80, h - 2.3 * PX), (14, h - 2.1 * PX), (6, h - 2.45 * PX), (w * .25, h - 3.95 * PX)], True)
        form(c, roof, '#f4f8ff', 8, .25, 0)
        form(c, curve([(w * .72, 48), (w * .73 + 35, 18), (w * .73 + 78, 48)], True), '#ffffff', 5, .1, 0)
    return paint(w, h, fn, .3)


def forest(s, T, z=9., open_=False, morning=False, trees=True):
    """clearing in the snow, the cabin stands at depth z"""
    g = snow_ground('#e9eeff' if not morning else '#fff0ea')
    for i in range(-1, 3):
        for j in (-1, 0, 1):
            s.plane(g, (j * 13 - 6.5, 0, 20. * (i + 1) - 2), (1, 0, 0), (0, 0, -1), 13.05, 20.05, 0)
    s.plane(cabin_img(open_, morning), (-3.5, 5.6, z), (1, 0, 0), (0, -1, 0), 7, 5.6, 1.5 - z / 1000)
    if not morning:
        for x in (-1.85, 1.85) + ((0,) if open_ else ()):
            s.actor(x, 1.1, z - .05, lambda c: c.drawPath(oval(0, 0, 190), glow(0, 0, 190, '#ffb84a', .5)), 1.5 - (z - .1) / 1000)

    def smoke(c):
        for i in range(7):
            u = (T * .16 + i / 7) % 1
            c.drawPath(oval(20 * sin(u * 6 + i) + u * 90, -u * 330, 16 + 60 * u), fill('#e8e6f6', .45 * (1 - u), 9))
    s.actor(1.95, 5.3, z, smoke, 1.5 - (z - .2) / 1000)
    if trees:
        r = random.Random(9)
        for i in range(17):
            sd = -1 if i % 2 else 1
            pine(s, sd * r.uniform(4.2, 9), z + r.uniform(-3, 9), r.uniform(5, 8.5), i)
        for i in range(12):
            pine(s, -9 + i * 1.6, z + 7 + (i % 3), 8 + (i * 7 % 4), i)


def snow(c, t, n=90, wind=60., a=.9, seed=3):
    r = random.Random(seed)
    for i in range(n):
        k = r.uniform(.3, 1.) ** 2
        x = (r.uniform(0, W) + t * wind * (.5 + k) + 26 * sin(t * 1.4 + i)) % (W + 60) - 30
        y = (r.uniform(0, H) + t * (130 + 420 * k)) % (H + 60) - 30
        c.drawPath(oval(x, y, 2.5 + 9 * k), fill('#ffffff', a * (.5 + .5 * k), 0 if k < .6 else 3))


@functools.lru_cache(None)
def in_wall(wm, kind='', seed=1):
    w, h = wm * PX, 3.2 * PX

    def fn(c):
        logs(c, 0, 0, w, h, '#94603a', seed=seed)
        if 'w' in kind:
            for x in ((w * .5 - 80,) if kind == 'w' else (w * .16 - 40, w * .84 - 110)):
                window(c, x, h - 2.4 * PX, 160, 160, '#1c2f78', '#c79a62')
                for i in range(12):
                    c.drawPath(oval(x + 14 + i * 37 % 140, h - 2.36 * PX + i * 53 % 150, 3.4), fill('#ffffff'))
                c.drawPath(curve([(x + 2, h - 1.18 * PX), (x + 50, h - 1.32 * PX), (x + 110, h - 1.26 * PX), (x + 158, h - 1.18 * PX)], True), fill('#ffffff'))
                for s in (0, 1):
                    form(c, curve([(x - 20 + s * 120, h - 2.55 * PX), (x + 80 + s * 120, h - 2.55 * PX), (x + (30 if s == 0 else 190), h - 1.8 * PX), (x - 18 + s * 196, h - 1.1 * PX)], True), '#b83a42', 5)
        if 'f' in kind:
            x = w * .5
            form(c, box(x - 150, h - 2.1 * PX, 300, 2.1 * PX, 8), '#8a7d86', 7)
            r = random.Random(4)
            for j in range(6):
                for i in range(5):
                    c.drawPath(box(x - 146 + i * 60 - (j % 2) * 24, h - 2.05 * PX + j * 45, 54, 39, 9), fill(r.choice(['#a0949c', '#786c78', '#91858c'])))
            c.drawPath(curve([(x - 92, h), (x - 92, h - 110), (x - 50, h - 160), (x + 50, h - 160), (x + 92, h - 110), (x + 92, h)], True), fill('#1a0c18'))
            form(c, box(x - 175, h - 2.25 * PX, 350, 30, 4), '#7a4428', 6)
    return paint(w, h, fn)


@functools.lru_cache(None)
def door_img():
    w, h = 1.4 * PX, 2.4 * PX

    def fn(c):
        form(c, box(3, 3, w - 6, h - 6, 4), '#7a4226', 8)
        for i in range(1, 5):
            c.drawPath(poly((i * w / 5, 6), (i * w / 5, h - 6), close=False), pen(4))
        for y in (h * .2, h * .75):
            form(c, box(5, y, w - 10, 24), '#5a2f1c', 5)
        form(c, box(w - 46, h * .48, 26, 42, 5), '#5a5f70', 5)
        c.drawPath(oval(w - 33, h * .48 + 16, 8), fill('#e8b23a'))
    return paint(w, h, fn)


def fire(c, t, k=1.):
    for cc, q in (('#ff5a1e', 1.), ('#ffa02c', .72), ('#ffe27a', .42)):
        pts = [(-55 * q, 0)] + [(-55 * q + 110 * q * i / 8, -(100 * sin(pi * i / 8) ** .7 * q * ((1 if i % 2 else .6) + .2 * sin(t * 13 + i * 2.3)))) for i in range(1, 8)] + [(55 * q, 0)]
        c.drawPath(curve(pts, True), fill(cc, .95, 2))
    c.drawPath(oval(0, -40, 260 * k), glow(0, -40, 260 * k, '#ff9a3c', .5 + .08 * sin(t * 17)))


def xmas(c, t):
    img = pine_img(2)
    c.drawImageRect(img, skia.Rect(-55, -190, 55, 0), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    for i, (x, y) in enumerate(((-24, -50), (20, -62), (-10, -84), (16, -104), (-14, -122), (4, -36), (34, -34), (-38, -30), (3, -140))):
        c.drawPath(oval(x, y, 16), glow(x, y, 16, '#ffd970', .5 + .4 * sin(t * 5 + i * 2)))
        c.drawPath(oval(x, y, 4.4), fill(('#ff5a4a', '#ffd34a', '#6ac8ff')[i % 3]))
    star(c, 0, -188, .8)


def inside(s, T, back_='f', side=False):
    """the room: 7 x 8 m, back wall at z = 7"""
    s.plane(planks(7, 9, '#8a5030', .3), (-3.5, 0, 7), (1, 0, 0), (0, 0, -1), 7, 9, 0)
    s.plane(in_wall(7, back_), (-3.5, 3.2, 7), (1, 0, 0), (0, -1, 0), 7, 3.2, .3)
    s.plane(in_wall(9, 'w', 2), (-3.5, 3.2, -2), (0, 0, 1), (0, -1, 0), 9, 3.2, .3)
    s.plane(in_wall(9, 'w', 3), (3.5, 3.2, 7), (0, 0, -1), (0, -1, 0), 9, 3.2, .3)
    s.plane(planks(9, 7, '#5a3426', .5), (-3.5, 3.2, -2), (0, 0, 1), (1, 0, 0), 9, 7, .2)
    for z in (1, 3, 5):
        s.plane(planks(7, .3, '#6b3f26', .3), (-3.5, 3.2, z), (1, 0, 0), (0, -1, 0), 7, .3, .4)
    if 'f' in back_:
        s.actor(0, .05, 6.9, lambda c: fire(c, T), 1)
    if side:
        s.actor(2.5, 0, 6.2, lambda c: xmas(c, T), 1.5)


def candle(c, t):
    form(c, box(-5, -26, 10, 26, 2), '#fff3d8', 3)
    c.drawPath(oval(0, -34, 60), glow(0, -34, 60, '#ffcf70', .6 + .08 * sin(t * 19)))
    c.drawPath(curve([(0, -48 - 2 * sin(t * 15)), (5, -34), (0, -27), (-5, -34)], True), fill('#ffd34a'))


def sit(c, who, t, hurt=False, **k):
    """sitting on the floor against something, knees up"""
    for i in (-1, 1):
        if hurt and i > 0:
            c.drawPath(poly((8, -28), (44, -12), (78, -5), close=False), pen(9))
            form(c, box(30, -27, 24, 20, 5), '#fff6ea', 3.6)
            c.drawPath(oval(43, -17, 5), fill('#e0303a'))
        else:
            c.drawPath(poly((i * 10, -26), (i * 27, -52), (i * 22, -2), (i * 34, -2), close=False), pen(9))
    with at(c, 0, 40):
        actor(c, who, t, legs=False, **k)


# ------------------------------------------------------------------ shots
def eve(c, t, T, d, w):
    n = w('1944') - .04
    if t < n:                           # hook: a face, a finger on the lips, three men hiding behind her
        cam = path(t, (0, (.1, 1.5, 1.0, 0, -1, -3, 1450)), (n, (.0, 1.55, 1.75, 0, -1, 1, 1500)))
        s = Scene(cam)
        inside(s, T)
        k = back(t, .05, .32)
        for x, z, who in ((-1.2, 5.4, 'us2'), (.05, 5.9, 'us3'), (1.25, 5.4, 'us1')):
            s.actor(x, .25, z, lambda c, who=who, x=x: sit(c, who, T + x, hl=(-27, -90), hr=(27, -90), el=-1, er=1, eyes='wide', pupil=.3, look=(.9, -.1), mouth='flat', brow=1), shadow=.5)
        s.actor(0, 0, 3.9, lambda c: elis(c, T, hl=(-36, -92), hr=lerp((30, -60), (6, -124), k), er=1, open_hand=(0, 1), eyes='wide', pupil=.4, look=(lerp(-.7, .9, ramp(t, .35, .55)), 0), mouth='flat', brow=1.3,
                                          held=lambda c: (c.translate(-36, -96), candle(c, T), c.translate(36, 96))))
        s.draw(c, 2.6, 2.2)
        light(c, 'lamp')
        a = cam.see(-.36, 1.3, 3.9)
        c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=skia.GradientShader.MakeRadial(skia.Point(a[0] + 120, a[1] - 60), 1150, [col('#ffffff'), col('#c08a78'), col('#2a1430')], [0, .5, 1])))
        return
    u = t - n
    e = d - n
    cam = path(u, (0, (-.9, .75, .5, 5, 7, -4, 1250)), (e, (-.35, 1.35, 2.2, 2, 4, 0, 1350)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    forest(s, T)
    for x, z, h in ((-3.0, 4, 5.5), (3.1, 5, 6), (3.6, 3.0, 5.5)):
        pine(s, x, z, h, int(z + 5))
    s.actor(-.95 + .1 * u, 0, 2.9 + .75 * u, lambda c: back_view(c, 'de1', T, bob=-abs(sin(u * 5.5)) * 5, step=u * 5.5), shadow=1)
    s.draw(c, 5, 2.5)
    light(c, 'night')
    for x in (-1.85, 1.85):
        a = cam.see(x, 1.1, 9)
        c.drawPaint(glow(a[0], a[1], 460, '#ff9a3c', .55))
    snow(c, T, 130, 130)


def hiding(c, t, T, d, w):
    g = w('in') - .05
    m = w("mother's")
    cam = path(t, (0, (-1.0, 1.35, .2, -3, -8, -3, 1350)), (g, (-1.05, 1.2, .75, -2, -6, 0, 1380)), (m, (.75, 1.4, .7, 4, -5, 1, 1380)), (d, (.95, 1.45, 1.25, 4, -4, 0, 1450)))
    s = Scene(cam)
    inside(s, T)
    look = lerp(-.7, .9, ramp(t, .5, .9))
    s.actor(-1.95, 0, 4.8, lambda c: sit(c, 'us2', T, hl=(-27, -90), hr=(27, -90), el=-1, er=1, eyes='wide', pupil=.35, look=(look, -.1), mouth='flat', blink=blink(t, 1.5), brow=.8, headrot=5 * look), shadow=.5)
    s.actor(-1.1, 0, 4.2, lambda c: sit(c, 'us3', T + 1, True, hl=(-27, -90), hr=(38, -62), el=-1, er=1, eyes='squint' if .15 < t < .8 else 'wide', pupil=.35, look=(.5, .1), mouth='grit' if t < 1.2 else 'small', brow=1, sweat=1, lean=2 * sin(T * 3)), shadow=.5)
    s.actor(-.22, 0, 4.8, lambda c: sit(c, 'us1', T + 2, hl=(-52, -84), hr=(27, -90), el=1, er=1, eyes='wide', pupil=.35, look=(look, -.1), mouth='small', brow=.6, blink=blink(t, .95), headrot=6 * look), shadow=.5)
    q = ramp(t, m - .2, m + .35)
    s.actor(1.2, 0, 4.4, lambda c: elis(c, T, hl=(-36, -90), hr=lerp((30, -43), (50, -52), q), er=-1, eyes='wide', look=(lerp(-.8, .7, ramp(t, m + .35, m + .7)), 0), mouth='flat', blink=blink(t, 2.3), brow=1, held=lambda c: (c.translate(-36, -94), candle(c, T), c.translate(36, 94))), shadow=1)
    s.actor(lerp(2.2, 1.98, q), 0, 4.5, lambda c: (c.scale(.72, .72), actor(c, 'fritz', T, hl=lerp((-30, -43), (-40, -70), q), eyes='wide', pupil=.35, look=(-.7, -.4), mouth='small', brow=1, blink=blink(t, 1.4))), shadow=.7)
    s.draw(c, 3.6, 3)
    light(c, 'lamp')
    motes(c, T)


def then(c, t, T, d, w):
    cam = path(t, (0, (-.1, 1.1, .5, 0, -3, -2, 1400)), (d, (.05, 1.15, 1.15, 0, -2, 1, 1500)))
    s = Scene(cam)
    inside(s, T)
    for i, (x, z, who, m) in enumerate(((-.95, 4.3, 'us2', 'flat'), (0, 3.9, 'us3', 'small'), (.98, 4.35, 'us1', 'flat'))):
        k = back(t, .22 + i * .09, .42 + i * .09)
        s.actor(x, 0, z, lambda c, who=who, m=m, x=x, k=k: sit(c, who, T * (1 - .6 * k) + x, hl=(-27, -90), hr=(27, -90), el=-1, er=1, eyes='wide', pupil=lerp(.5, .22, k), look=(lerp(-.5, 1, k), lerp(.4, -.2, k)), mouth=m, headrot=lerp(-6, 9, k), brow=1.2 * k, bob=-3 * k))
    s.draw(c, 2.8, 4)
    light(c, 'lamp')
    motes(c, T)


def knock(c, t, T, d, w):
    n = w('knock')
    hit = max([math.exp(-(t - n - q) * 13) if t > n + q else 0 for q in (0, .22, .44)])
    cam = path(t, (0, (-.35, 1.35, .7, 0, -1, 2, 1300)), (d, (-.2, 1.42, 1.5, 0, -1, -1, 1400)))
    s = Scene(cam)
    inside(s, T, 'ww')
    s.plane(planks(1.75, 2.6, '#c79a62', .4), (-.57, 2.58, 6.98), (1, 0, 0), (0, -1, 0), 1.75, 2.6, .5)
    j = .05 * hit * sin(t * 90)
    s.plane(door_img(), (-.4 + j, 2.42 + j * .6, 6.94 - .09 * hit), (1, 0, 0), (0, -1, 0), 1.4, 2.4, .6)
    s.actor(.3, 2.4, 6.7, lambda c: puff(c, clamp((t - n) / .8), 9, 90, '#e6cfa8') if t > n else None, 2)
    k = ramp(t, n, n + .1)
    s.actor(-1.0 - .06 * hit, .05 * hit, 4.7, lambda c: elis(c, T, hl=lerp((-30, -43), (-8, -100), k), hr=lerp((30, -43), (46, -74), k), eyes='wide', pupil=lerp(.5, .2, k), look=(1, -.1), mouth='small', brow=1.6, headrot=7 - 8 * hit), shadow=1)
    s.actor(-.36 - .05 * hit, .07 * hit, 4.5, lambda c: (c.scale(.72, .72), actor(c, 'fritz', T, hl=(-42, -88), eyes='wide', pupil=.2, look=(1, -.3), mouth='open' if hit > .3 else 'small', brow=1.6, headrot=8 - 8 * hit)), shadow=.7)
    s.draw(c, 3.6, 1.4)
    light(c, 'lamp')


def four(c, t, T, d, w):
    cam = path(t, (0, (-.5, .6, .2, 4, 7, 3, 1300)), (d, (.05, 1.0, .9, 0, 4, -1, 1350)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    g = snow_ground('#e9eeff')
    for j in (-1, 0, 1):
        s.plane(g, (j * 13 - 6.5, 0, 38), (1, 0, 0), (0, 0, -1), 13.05, 40, 0)
    for i in range(14):
        pine(s, -9 + i * 1.4 + (i % 2) * .4, 10 + (i * 5 % 7), 7 + i % 3, i)
    z = 1.5 * (1 - clamp(t / d))
    for i, (x, q, who) in enumerate(((-1.5, 6.0, 'de2'), (1.5, 6.0, 'de4'), (.56, 5.0, 'de3'), (-.52, 4.7, 'de1'))):
        a = t * 6 + i * 1.6

        def go(c, who=who, a=a, i=i):
            up = -abs(sin(a)) * 4
            for sd in (-1, 1):
                f = max(0, sin(a + (pi if sd > 0 else 0)))
                e = limb(c, (sd * 10, -66 + up), (sd * 13, -2 - 17 * f), 34, 34, sd * .5, 8)
                c.drawPath(poly((e[0], e[1]), (e[0] + sd * 11, e[1] + 2), close=False), pen(9))
            with at(c, 0, up, 1, 1.6 * sin(a)):
                actor(c, who, T + i, legs=False, hl=(-19, -68), hr=(27, -92), el=1, er=-1, eyes='sly', mouth='flat', brow=1.2, look=(.5 * sin(t * 2.2 + i * 2), 0), blink=blink(t, .7 + i * .2),
                      held=lambda c: (c.save(), c.translate(4, -80), c.rotate(-28), rifle(c), c.restore()))
        s.actor(x, 0, q + z, go, shadow=1.1)
    s.draw(c, 4.2, 3)
    soft_night(c)
    snow(c, T, 130, 160)


def death(c, t, T, d, w):
    q = w('death')
    cam = path(t, (0, (-.15, 1.35, 1.3, 0, -5, -2, 1400)), (.5, (-.1, 1.45, 1.6, 0, -3, 0, 1420)), (d, (.1, 1.5, 2.2, 0, -2, 1, 1500)))
    s = Scene(cam)
    inside(s, T, 'ww')

    def shade(c, o=0.):                  # the soldiers outside, seen through the frosted window
        c.save()
        c.clipPath(box(-62, -122, 124, 122), True)
        for i, x in enumerate((-70, 25)):
            with at(c, x + 34 * sin(t * .9 + i + o), 62, .92):
                c.drawPath(oval(0, -128, 34, 38), fill('#0c0a24', .9, 3))
                c.drawPath(curve([(-44, -128), (-40, -164), (0, -186), (40, -164), (44, -128), (52, -118), (-52, -118)], True), fill('#0c0a24', .9, 3))
                c.drawPath(curve([(-40, -92), (0, -104), (40, -92), (46, 0), (-46, 0)], True), fill('#0c0a24', .9, 3))
        c.restore()
    s.actor(-2.08, 1.18, 6.95, shade, 1)
    s.actor(2.14, 1.18, 6.95, lambda c: shade(c, 2), 1)
    down, win, shut = t < .5, .5 <= t < q + .12, q + .12 <= t < q + .5
    k = ramp(t, q + .45, q + .65)
    s.actor(.12, 0, 4.7, lambda c: elis(c, T, hl=lerp((-10, -96), (-24, -60), k), hr=lerp((10, -92), (24, -60), k), el=1, er=-1, eyes='closed' if shut else 'wide', pupil=.35, mouth='flat', brow=1.6 if not k else -1.2, sweat=1 if win else 0,
                                        look=(-.4, .9) if down else (-1, -.2) if win else (0, 0), headrot=-3 if down else -9 * (1 - ramp(t, q + .1, q + .3)), bob=2 * shut, lean=-2 * win), shadow=1)
    dd = table(s, -.35, 3.75, .8, .8)
    s.actor(-.42, .8, 3.7, lambda c: with_helmet(c), 2)
    s.items[-1] = (2, -dd + 1e-3, s.items[-1][2], s.items[-1][3], False, None)
    s.draw(c, 2.6, 1.6)
    light(c, 'lamp')
    c.drawPaint(fill('#0a0428', .28 * ramp(t, q - .1, q + .1) * (1 - k)))


def with_helmet(c):
    """an American helmet lying on the table"""
    with at(c, 0, 5, .55, -6):
        hat(c, CAST['us1'])


def soft_night(c):
    """night, but faces near the lit door stay warm"""
    c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=skia.GradientShader.MakeRadial(skia.Point(W / 2, H * .45), 1250, [col('#efe0ea'), col('#a9a4e2'), col('#2c2f80')], [0, .5, 1])))


def doorway(s, T, t, z=6.2, **k):
    forest(s, T, z, True)
    s.actor(0, 0, z - .25, lambda c: elis(c, T, **k), shadow=1)


def truth(c, t, T, d, w):
    n = w("doesn't")
    cam = path(t, (0, (.0, 1.9, -.3, 0, -4, 3, 1350)), (n, (.0, 1.55, 1.9, 0, -1, 0, 1450)), (d, (.0, 1.5, 2.8, 0, 0, 0, 1500)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    forest(s, T, 6.2, True)
    k = ramp(t, .35, n)                 # she steps out of the door
    s.actor(0, 0, 6.05 - .45 * k, lambda c: elis(c, T, bob=-3 * abs(sin(t * 6)) * (0 < k < 1), eyes='wide', pupil=.5, mouth='flat', brow=lerp(1, -1.3, ramp(t, n - .15, n + .1)), blink=blink(t, .3, 1.75), headrot=5 * sin((t - n) * 13) * (n < t < n + .5)), shadow=1)
    for x, z, who in ((-.85, 3.0, 'de2'), (.9, 2.9, 'de1'), (-1.45, 4.3, 'de3'), (1.5, 4.2, 'de4')):
        s.actor(x, 0, z, lambda c, who=who, x=x: back_view(c, who, T + x), shadow=1)
    s.draw(c, 4, 2.6)
    soft_night(c)
    a = cam.see(0, 1.2, 6)
    c.drawPaint(glow(a[0], a[1], 700, '#ff9a3c', .28))
    snow(c, T, 90)


def itseve(c, t, T, d, w):
    cam = path(t, (0, (.55, 1.45, 2.0, -7, 1, -2, 1450)), (d, (.2, 1.5, 2.6, -3, 0, 1, 1500)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    k = back(t, w('Christmas') - .1, w('Christmas') + .2)
    doorway(s, T, t, hl=lerp((-30, -43), (-6, -92), k), eyes='wide', pupil=.55, mouth='flat', talk=lips(T), brow=-.6, blink=blink(t, .85), headrot=3 * sin(t * 4), lean=1.5 * k)
    s.draw(c, 3.4, 3)
    soft_night(c)
    a = cam.see(0, 1.2, 6)
    c.drawPaint(glow(a[0], a[1], 900, '#ff9a3c', .26))
    snow(c, T, 80)


def noshoot(c, t, T, d, w):
    n = w('no')
    e = w('here', end=True)
    k = back(t, n - .15, n + .12) - .55 * ramp(t, e + .05, e + .55)
    cam = path(t, (0, (-.25, 1.3, 1.5, 2, 1, 2, 1400)), (n + .1, (0, 1.4, 2.1, 0, 1, 0, 1400)), (d, (.05, 1.45, 2.5, 0, 1, -1, 1420)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    doorway(s, T, t, hr=lerp((30, -43), (56, -138), k), er=1, open_hand=(0, 5), eyes='wide', pupil=.55, mouth='flat', talk=lips(T), brow=-1.3, look=(.7 * sin(t * 2.4), 0), headrot=4 * sin(t * 5) * (t < e), lean=2 * k)
    low = ramp(t, e - .1, e + .55)      # the rifles go down
    for x, z, who in ((-.92, 4.6, 'de2'), (1.05, 4.7, 'de1')):
        s.actor(x, 0, z, lambda c, who=who, x=x: back_view(c, who, T + x, aim=lerp(-62, 24, low)), shadow=1)
    s.draw(c, 3.4, 2.4)
    soft_night(c)
    a = cam.see(0, 1.5, 6)
    c.drawPaint(glow(a[0], a[1], 1000, '#ff9a3c', .26))
    snow(c, T, 80)


def guns(c, t, T, d, w):
    cam = path(t, (0, (-.3, 1.6, .5, 4, -6, -2, 1350)), (d, (.05, 1.2, 1.15, 0, -4, 1, 1400)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    forest(s, T, 8.6, True)
    s.actor(0, 0, 8.3, lambda c: elis(c, T, hl=(-8, -90), hr=(8, -90), eyes='wide', mouth='flat' if t < 2 else 'smile', blink=blink(t, .9)), shadow=1)
    g = w('guns')

    def log_pile(c):
        for x, y in ((-50, 0), (0, 0), (50, 0), (-25, -30), (25, -30)):
            form(c, box(x - 60, y - 34, 120, 34, 16), '#8a5532', 5)
        c.drawPath(curve([(-82, -58), (-40, -70), (10, -66), (50, -71), (84, -58), (30, -56), (-30, -57)], True), fill('#ffffff'))
    s.actor(0, 0, 4.85, log_pile, shadow=.9)
    # each man lays his own rifle down: it stays in his hand until it lies on the wood
    for x, who, sd, a, y, r in ((-1.0, 'us1', 1, .5, -72, 3), (1.0, 'de1', -1, .85, -80, -5)):
        k = ramp(t, a, a + 1.15)
        free = a + 1.2
        o = ramp(t, free, free + .4)
        h = lerp((47, -98), (58, y), k)
        ang = lerp(-66, r, k)

        def gun(c, h=h, ang=ang):
            with at(c, h[0], h[1], 1, ang):
                c.translate(lerp(8, 26, clamp((ang + 66) / 66)), 0)
                rifle(c)

        def man(c, who=who, k=k, o=o, h=h, sd=sd, gun=gun, free=free):
            c.scale(sd, 1)
            actor(c, who, T + sd, hl=lerp(lerp((-4, -92), (30, -74), k), (-34, -48), o), hr=lerp(h, (46, -86), o), el=1, er=-1, bob=5 * k * (1 - o), look=(.7, .7 * k * (1 - o)), eyes='wide' if o > .5 else 'sly', mouth='flat' if o < .6 else 'smile', brow=.4,
                  open_hand=(0, 5 if o > .4 else 0), blink=blink(t, 1.1 + .4 * (sd < 0)), held=None if t >= free else gun)
        if t >= free:
            s.actor(x, 0, 4.62, lambda c, gun=gun, sd=sd: (c.scale(sd, 1), gun(c)))
        s.actor(x, 0, 4.6, man, shadow=1)
    s.draw(c, 3.7, 2.4)
    soft_night(c)
    c.drawPaint(glow(W / 2, 1000, 800, '#ff9a3c', .22))
    snow(c, T, 80, 30)


def chicken(c, t):
    form(c, oval(0, 0, 62, 13), '#e9eef6', 4)
    form(c, curve([(-38, -6), (-34, -32), (-8, -44), (22, -38), (40, -20), (36, -5), (0, 0)], True), '#d98a34', 5, .4, .35)
    form(c, curve([(20, -18), (34, -30), (54, -36), (58, -30), (42, -16), (28, -8)], True), '#c8742a', 4)
    c.drawPath(oval(59, -35, 6), fill('#fff6e4'))
    for i in range(3):
        u = (t * .5 + i / 3) % 1
        c.drawPath(curve([(-18 + i * 18 + 6 * sin(u * 9 + q), -48 - u * 50 - q * 9) for q in range(4)]), pen(5, '#ffffff', .5 * (1 - u)))


def dinner(c, t, T, d, w):
    cam = path(t, (0, (.25, 2.75, .2, -2, -15, 2, 1300)), (d, (-.05, 2.5, .4, 0, -14, -1, 1330)))
    s = Scene(cam)
    inside(s, T, 'ww')
    pas = ramp(t, .5, 1.25)             # a German hands the bowl to an American
    bowl = lambda c: (form(c, curve([(-20, -8), (20, -8), (13, 7), (-13, 7)], True), '#5a8ab0', 4), [c.drawPath(oval(x, -11, 7), fill('#f0cf7a')) for x in (-10, 0, 10)])
    seat = [('us1', -.58, .72, 5.6), ('de3', .58, .72, 5.6), ('us2', -1.3, .3, 5.0), ('de4', 1.3, .3, 5.0), ('us3', -1.25, -.5, 4.1), ('de1', 1.25, -.5, 4.1), ('de2', 0, 1.27, 6.2)]
    for i, (who, x, y, z) in enumerate(seat):
        sd = 1 if x <= 0 else -1
        e = .5 + .5 * sin(t * 4.2 + i * 1.7)
        spoon = lerp((24, -80), (14, -121), e)

        def man(c, who=who, i=i, sd=sd, e=e, spoon=spoon):
            c.scale(sd, 1)
            k = dict(hl=(-24, -80), hr=spoon, er=-1)
            if who == 'de3':
                k = dict(hl=(-18, -80), hr=lerp((26, -86), (58, -92), pas), er=1) if t < 1.3 else dict(hl=(-18, -80), hr=(28, -80))
            if who == 'us1':
                k = dict(hl=(-18, -80), hr=lerp((26, -80), (50, -90), pas), er=1)
            hold = k['hr'] == spoon
            actor(c, who, T + i, legs=False, eyes='wide' if who in ('de3', 'us1', 'us3') else 'sly', look=(.6, .35), mouth='smile' if t > .3 + i * .12 else 'flat', blink=blink(t, .4 + i * .31), headrot=3 * sin(t * 2 + i), **k,
                  held=(lambda c: c.drawPath(poly((spoon[0] - 2, spoon[1] - 12), (spoon[0] + 3, spoon[1] + 8), close=False), pen(4, '#dfe6f0'))) if hold else None)
        s.actor(x, y, z, man)
    dd = table(s, 0, 4.35, 1.02, .92)
    on_table(s, dd, 0, 4.35, lambda c: c.drawPath(oval(0, 0, 80), glow(0, 0, 80, '#ffd98a', .5)), .925)
    stand_table(s, dd, .0, 4.2, lambda c: chicken(c, T))
    for x in (-.68, .7):
        stand_table(s, dd, x, 4.35, lambda c: candle(c, T))
    for x, z in ((-.66, 3.85), (.66, 3.85), (-.22, 3.62), (.24, 3.62)):
        stand_table(s, dd, x, z, lambda c: (form(c, oval(0, 0, 15, 5), '#e9eef6', 3), c.drawPath(oval(0, -3, 8, 4), fill('#e0b060'))))
    s.actor(lerp(.12, -.1, ramp(t, .85, 1.4)), 1.62, 5.45, bowl)
    s.draw(c, 4.2, 1.2)
    light(c, 'lamp')
    motes(c, T)


def medic(c, t, T, d, w):
    m = w('treats') - .2
    cam = path(t, (0, (.12, 1.4, .1, 0, -6, 2, 1350)), (m, (0, 1.25, .75, 0, -6, 0, 1400)), (d, (-.0, 1.18, .95, 0, -5, -1, 1400)))
    s = Scene(cam)
    inside(s, T)
    q = w('treats')
    pain = t < q + .1
    calm = ramp(t, q + .1, q + .9)
    US_ = CAST['us3']['top']

    def leg(c, *p):                     # trouser leg with an outline
        c.drawPath(curve(p), pen(25))
        c.drawPath(curve(p), pen(15, dark(US_, .15)))

    def patient(c):
        form(c, box(-36, -58, 62, 58, 5), '#7a4428', 5)
        leg(c, (-6, -58), (22, -54), (24, -30), (22, -10))
        form(c, box(10, -11, 32, 13, 5), '#4a3020', 4)
        form(c, box(78, -42, 40, 42, 5), '#8a5532', 5)
        leg(c, (6, -62), (50, -61), (98, -54))
        form(c, box(97, -78, 15, 33, 5), '#4a3020', 4)
        actor(c, 'us3', T, legs=False, hl=(-31, -64), hr=(31, -76), eyes='squint' if pain and sin(t * 5) > -.3 else 'wide', mouth='grit' if pain else 'small' if calm < .7 else 'smile', look=(.8, .5), brow=1.4 * (1 - calm), sweat=2 * pain, lean=-5 + 4 * calm, blink=blink(t, 2.7))
        n = int(clamp((t - m) / (d - m - .5)) * 7)
        if n < 4:
            c.drawPath(oval(66, -61, 8, 7), fill('#d8303a', .9))
        for i in range(n):
            form(c, box(47 + i * 5, -75, 9, 29, 3), '#fff8ee', 2.6, .1)
    s.actor(-.72, 0, 4.4, patient, shadow=1.2)

    def doc(c):
        g = t * 7
        u = ramp(t, m - .35, m)
        c.drawPath(poly((-8, -40), (-28, -30), (-26, 0), (-38, 0), close=False), pen(9))
        c.drawPath(poly((10, -40), (20, -4), (48, -2), close=False), pen(9))
        with at(c, 0, 28 - 10 * (1 - u)):
            hx, hy = lerp((-14, -86), (-52 + 8 * cos(g), -94 + 13 * sin(g)), u)
            actor(c, 'de3', T + 1, legs=False, hl=(hx, hy), hr=lerp((8, -84), (-34 + 5 * sin(g), -86), u), el=1, er=1, lean=lerp(0, -7, u), eyes='wide' if t < m else 'sly', look=(-1, lerp(-.2, .7, u)), mouth='flat' if calm < .8 else 'smile', brow=.6, blink=blink(t, .9, 2.6), headrot=-6 * (1 - u),
                  held=lambda c: form(c, oval(hx, hy - 6, 11), '#fff8ee', 3.4))
    s.actor(.78, 0, 4.25, doc, shadow=1)
    s.actor(-.06, 0, 6.5, lambda c: elis(c, T, hl=(-10, -92), hr=(10, -92), eyes='wide', look=(0, .4), mouth='flat' if calm < .5 else 'smile', brow=1 - calm, blink=blink(t, 1.8)), shadow=1)
    s.draw(c, 3.3, 2.4)
    light(c, 'lamp')
    motes(c, T)


def dawn(c, cam, T):
    sky(c, cam, 'sunset', T)


def clasp(c, y=0.):
    """two right hands, clearly five fingers each"""
    with at(c, 0, y, 1.25):
        for sd, cc in ((-1, CAST['us1']['top']), (1, CAST['de1']['top'])):
            c.drawPath(poly((sd * 30, 3), (sd * 14, 0), close=False), pen(17))
            c.drawPath(poly((sd * 30, 3), (sd * 17, 1), close=False), pen(10, cc))
        form(c, curve([(-15, -8), (4, -10), (15, -3), (13, 8), (-4, 10), (-15, 7)], True), SKIN, 3.2, .15)
        for i in range(4):
            form(c, box(-9 + i * .8, -7 + i * 4.3, 13 - i, 4.6, 2.3), SKIN, 1.9, .1)
        c.drawPath(curve([(14, -6), (5, -13), (-4, -10)]), pen(7.4))
        c.drawPath(curve([(13, -6), (5, -12.6), (-4, -10)]), pen(3.6, SKIN))


def shake(c, t, T, d, w):
    k = w('shake')
    cam = path(t, (0, (-.4, 2.1, -.4, 3, -5, -2, 1300)), (k, (0, 1.4, 1.2, 0, -3, 0, 1420)), (d, (.0, 1.3, 1.65, 0, -3, 1, 1450)))
    dawn(c, cam, T)
    s = Scene(cam)
    forest(s, T, 10, morning=True)
    u = ramp(t, k - .35, k)
    y = 7 * sin((t - k) * 13) * (t > k)
    s.actor(-.68, 0, 4.7, lambda c: actor(c, 'us1', T, hr=lerp((30, -43), (56, -86 + y), u), er=-1, eyes='wide', look=(.9, 0), mouth='smile' if t > k - .1 else 'flat', lean=4 * u, headrot=4 * u, blink=blink(t, .6)), shadow=1)
    s.actor(.68, 0, 4.72, lambda c: actor(c, 'de1', T + 1, hl=lerp((-30, -43), (-56, -86 + y), u), el=1, eyes='wide', look=(-.9, 0), mouth='smile' if t > k + .1 else 'flat', lean=-4 * u, headrot=-4 * u, blink=blink(t, .8)), shadow=1)
    if u > .97:
        s.actor(0, .88, 4.6, lambda c: clasp(c, y), 2)
    for x, z, who in ((-1.6, 6.3, 'us2'), (1.65, 6.4, 'de2')):
        s.actor(x, 0, z, lambda c, who=who, x=x: actor(c, who, T + x, eyes='sly', mouth='smile', look=(-x / 2, 0), headrot=3 * sin(t * 4 + x)), shadow=1)
    s.draw(c, 3.2, 2.6)
    light(c, 'day')
    c.drawPaint(glow(W / 2, 500, 1100, '#ffb070', .25))
    snow(c, T, 26, 10, .8)


def apart(c, t, T, d, w):
    cam = path(t, (0, (0, 1.9, -1.0, 0, -3, 0, 1330)), (d, (0, 3.0, -2.9, 0, -5, 0, 1300)))
    dawn(c, cam, T)
    s = Scene(cam)
    forest(s, T, 9.5, morning=True)
    s.actor(-.12, 0, 9.0, lambda c: elis(c, T, hr=(44 + 6 * sin(t * 9), -148), er=1, open_hand=(0, 5), mouth='smile', eyes='wide'), shadow=1)
    s.actor(.5, 0, 8.95, lambda c: (c.scale(.72, .72), actor(c, 'fritz', T, hr=(48 + 7 * sin(t * 9 + 1), -146), er=1, open_hand=(0, 5), mouth='smile', eyes='wide')), shadow=.7)
    g = .42 * t
    a = t * 6

    def step(c, who, sd, i, **k):
        c.scale(sd, 1)
        actor(c, who, T + i, walk=a + i * 1.3, lean=4, **{**dict(hl=(-24 + 14 * sin(a + i * 1.3), -46), hr=(24 - 14 * sin(a + i * 1.3), -46), eyes='sly', mouth='smile', look=(.5, 0)), **k})
    # the wounded man is carried by his two friends
    for x, z, who, i in ((-1.92, 5.0, 'us1', 0), (-.42, 5.0, 'us2', 1)):
        s.actor(x - g, 0, z, lambda c, who=who, i=i: step(c, who, -1, i, hl=(-26, -50) if i == 0 else (24, -54), hr=(-20, -50) if i == 0 else (30, -54), er=1), shadow=1)

    def stretcher(c):
        b = 2.5 * sin(a * 2)
        c.translate(0, b)
        with at(c, -62, -9, .66, 90):
            _actor(c, 'us3', T, None, (-24, -62), (52, -138 + 5 * sin(t * 9)), er=1, open_hand=(0, 5), eyes='wide', mouth='smile', headrot=-52)
        form(c, curve([(-66, 0), (0, 5), (66, 0), (62, 17), (0, 24), (-62, 17)], True), '#fdf8ee', 4.4)
        c.drawPath(poly((-86, 0), (86, 0), close=False), pen(9))
        c.drawPath(poly((-85, 0), (85, 0), close=False), pen(4, '#b07a46'))
    s.actor(-1.17 - g, .56, 4.95, stretcher)
    for i, (x, z, who) in enumerate(((.42, 5.0, 'de3'), (1.03, 5.3, 'de2'), (1.63, 5.0, 'de4'), (2.25, 5.3, 'de1'))):
        s.actor(x + g, 0, z, lambda c, who=who, i=i: step(c, who, 1, i, **(dict(hl=(-62, -146 + 5 * sin(t * 9)), el=-1, look=(-.8, 0), open_hand=(5, 0), headrot=-5) if i == 0 else {})), shadow=1)
    s.draw(c, 6, 1.6)
    light(c, 'day')
    c.drawPaint(glow(W / 2, 560, 1200, '#ffb070', .28))
    snow(c, T, 26, 10, .8)


@functools.lru_cache(None)
def home_wall():
    w, h = 7 * PX, 4.7 * PX

    def fn(c):
        c.drawPaint(grad((0, 0), (0, h), ['#8cc0b4', '#a8d4c4']))
        for i in range(0, int(w), 60):
            c.drawRect(skia.Rect(i, 0, i + 28, h), fill('#ffffff', .13))
        c.drawRect(skia.Rect(0, h - .8 * PX, w, h), fill('#f2ead8'))
        c.drawPath(poly((0, h - .8 * PX), (w, h - .8 * PX), close=False), pen(9, '#c9b48c'))
        window(c, w * .24 - 90, h - 2.55 * PX, 190, 200, '#7cc8ff', '#ffffff')
        for s in (0, 1):
            form(c, box(w * .24 - 118 + s * 196, h - 2.7 * PX, 52, 250, 8), '#f0c45a', 5)
        x = w * .56                     # a framed picture of the cabin
        form(c, box(x, h - 2.5 * PX, 150, 130, 4), '#8a5a2c', 6)
        c.save()
        c.clipPath(box(x + 13, h - 2.5 * PX + 13, 124, 104), True)
        c.drawPaint(fill('#2a4ab4'))
        c.drawImageRect(cabin_img(), skia.Rect(x + 22, h - 2.5 * PX + 25, x + 128, h - 2.5 * PX + 110), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        c.restore()
    return paint(w, h, fn, .3)


def home(s):
    s.plane(planks(7, 9, '#c89a66', .3), (-3.5, 0, 7), (1, 0, 0), (0, 0, -1), 7, 9, 0)
    s.plane(home_wall(), (-3.5, 4.7, 7), (1, 0, 0), (0, -1, 0), 7, 4.7, .3)
    for x, a in ((-3.5, 1), (3.5, -1)):
        s.plane(planks(9, 4.7, '#9cccbc', 4.8, 2, False), (x, 4.7, -2 if a > 0 else 7), (0, 0, a), (0, -1, 0), 9, 4.7, .3)
    s.plane(planks(9, 7, '#e8e2d4', 7.5, 2, False), (-3.5, 4.7, -2), (0, 0, 1), (1, 0, 0), 9, 7, .2)


def ralph(c, t, young=0., **k):
    """the old soldier in his armchair"""
    form(c, box(-48, -128, 96, 108, 22), '#3f6a8c', 6)
    c.drawPath(poly((-12, -56), (-17, -30), (-18, -3), (-30, -3), close=False), pen(9))
    c.drawPath(poly((12, -56), (17, -30), (18, -3), (30, -3), close=False), pen(9))
    def helmet(c):
        if young > 0:
            c.saveLayer(None, skia.Paint(Alphaf=young))
            with at(c, 0, -156 + sin(t * 2.6) * 1.2, 1, k.get('headrot', 0)):
                c.drawPath(oval(0, -18, 95), glow(0, -18, 95, '#ffd98a', .55))
                hat(c, CAST['us1'])
            c.restore()
    actor(c, 'ralph', t, legs=False, held=helmet, **k)
    form(c, curve([(-34, -70), (0, -76), (34, -70), (38, -34), (0, -28), (-38, -34)], True), '#c8463c', 5)
    for x in (-18, 0, 18):
        c.drawPath(poly((x, -73), (x * 1.15, -31), close=False), pen(3, '#ffd98a'))
    for s in (-1, 1):
        form(c, box(s * 50 - 13, -80, 26, 76, 10), '#4a7a9c', 5.4)


def later(c, t, T, d, w):
    f = w('found')
    cam = path(t, (0, (-.75, 1.45, .75, 0, -4, -2, 1350)), (f, (-.1, 1.42, .95, 0, -4, 0, 1380)), (d, (.02, 1.4, 1.45, 0, -3, 1, 1430)))
    s = Scene(cam)
    home(s)
    x = lerp(-2.0, -.68, ramp(t, 0, f))
    go = t < f - .1
    n = back(t, f, f + .3)
    s.actor(x, 0, 4.8, lambda c: actor(c, 'fritz96', T, walk=t * 6.5 if go else None, hl=(-24 + 13 * sin(t * 6.5) * go, -46), hr=lerp((24 - 13 * sin(t * 6.5) * go, -46), (50, -88), n), er=-1, eyes='wide', look=(.9, .1), mouth='flat' if t < f else 'smile', brow=1, blink=blink(t, .8, 2.6), lean=3 * go, headrot=4 * n), shadow=1)
    old = ramp(t, f + .15, f + .45) * (1 - ramp(t, d - .75, d - .3))   # for a moment we see the young soldier again
    s.actor(.66, 0, 4.7, lambda c: ralph(c, T, old, hl=(-36, -76), hr=(36, -76), eyes='sly' if t < f + .1 else 'wide', look=(-.5, 0), mouth='flat' if t < f + .3 else 'smile', brow=.8 * n, headrot=-5 * n, blink=blink(t, 1.2, f + .1)), shadow=1.1)
    s.draw(c, 3.6, 2.4)
    light(c, 'day')
    motes(c, T, '#ffffff')


def saved(c, t, T, d, w):
    m, e = w('mother'), w('life', end=True)
    cam = path(t, (0, (.05, 1.4, 1.5, 0, -2, 0, 1450)), (m, (.13, 1.42, 1.75, 0, 0, 0, 1460)), (d, (.16, 1.42, 1.95, 0, 1, 0, 1460)))
    s = Scene(cam)
    home(s)
    s.actor(-.46, 0, 4.9, lambda c: actor(c, 'fritz96', T, hr=(62, -90), er=-1, eyes='wide', look=(.9, .1), mouth='smile', brow=1, blink=blink(t, 1.0, 2.4), lean=3, headrot=5))
    end = ramp(t, e, e + .3)
    s.actor(.66, 0, 4.7, lambda c: ralph(c, T, hl=(-54, -88), hr=(36, -76), el=1, eyes='wide' if t < e + .12 else 'closed', look=(-.4, 0), mouth='smile', talk=lips(T) * .8 if w('Your') - .05 < t < e else 0, brow=1.1, headrot=-4 - 3 * end))
    s.draw(c, 2.6, 2.4)
    light(c, 'day')
    x, y, z = cam.see(.66, 1.62, 4.7)
    u = clamp((t - m - .3) / 1.6)
    if u > 0:                           # a tear
        q = cam.f / z / 100
        drop(c, x - 25 * q, y + (12 + 24 * u) * q, q * .5 * min(1, u * 5))
    k = ramp(t, m - .15, m + .35)       # his memory: the mother in the lit doorway
    if k > 0:
        with at(c, 300, 330, .72 + .08 * k):
            c.drawPath(oval(0, 0, 400), glow(0, 0, 400, '#ffcf70', .7 * k))
            c.saveLayer(None, skia.Paint(Alphaf=k))
            p = oval(0, 0, 250, 265)
            c.save()
            c.clipPath(p, True)
            c.drawPaint(grad((0, -260), (0, 260), ['#1c2f78', '#3a55b0']))
            form(c, box(-130, -230, 260, 560), '#ffcf70', 14)
            with at(c, 0, 290, 2.35):
                elis(c, T, hr=(52 + 4 * sin(t * 6), -138), er=1, open_hand=(0, 5), eyes='closed' if blink(t, 1.2) else 'wide', pupil=.55, mouth='smile')
            r = random.Random(2)
            for i in range(26):
                c.drawPath(oval((r.uniform(-260, 260) + 10 * sin(T + i)), (r.uniform(0, 540) + T * 90) % 540 - 270, r.uniform(3, 7)), fill('#ffffff', .9))
            c.restore()
            c.drawPath(p, pen(14, '#fff2c8'))
            c.restore()
    motes(c, T, '#fff2c8', 40)


def after(prev, i, draw):
    """soft dissolve from shot i (0 = first) into the next one, for a jump in time"""
    def go(c, t, T, d, w):
        draw(c, t, T, d, w)
        if t < .22:
            import film
            x = json.loads(pathlib.Path(__file__).with_name('timing.json').read_text())['shots'][i]
            c.saveLayer(None, skia.Paint(Alphaf=1 - t / .22))
            prev(c, x['length'] - .001, T, x['length'], film.word_time(x))
            c.restore()
    return go


K, KW = 'knock.wav', 'wind.wav'
SHOTS = [
    dict(say='Christmas Eve, 1944.', draw=eve, sfx=[(KW, 0, .32), ('bell', 1.2, .14), ('whoosh', .1, .22)]),
    dict(say="Three American soldiers are hiding in a German mother's cabin.", draw=hiding, sfx=[('fire', .1, .16), ('whoosh', 'German-.3', .2)]),
    dict(say='Then... a', draw=then, cut='whip', sfx=[('whoosh', 0, .3), ('riser', .1, .25)]),
    dict(say='knock.', draw=knock, cut='whip', sfx=[(K, 'knock', .85)]),
    dict(say='Four German soldiers.', draw=four, sfx=[('boom', 0, .5), ('snowsteps.wav', .1, .35), (KW, 0, .3)]),
    dict(say='Sheltering the enemy means death.', draw=death, cut='whip', sfx=[('whoosh', 0, .3), ('rumble', 0, .3), ('boom', 'death', .65)]),
    dict(say="But Elisabeth Vincken doesn't lie.", draw=truth, sfx=[(KW, 0, .3)]),
    dict(say='"It\'s Christmas Eve.', draw=itseve, sfx=[('bell', 'Eve', .12)]),
    dict(say='There will be no shooting here."', draw=noshoot, cut='whip', sfx=[('whoosh', 0, .28), ('boom', 'no', .28)]),
    dict(say='Slowly, both sides give up their guns.', draw=guns, sfx=[('snowsteps.wav', 0, .15), ('thud', 'guns-.05', .45), ('thud', 'guns+.25', .4)]),
    dict(say='Seven enemies share one small table.', draw=after(guns, 9, dinner), sfx=[('fire', 0, .16), ('sparkle', 'share', .14)]),
    dict(say='A German with medical training even treats a wounded American.', draw=medic, sfx=[('fire', .5, .14), ('flutter', 'treats', .2)]),
    dict(say='By morning, they shake hands,', draw=after(medic, 11, shake), sfx=[('bell', .1, .12), ('pop', 'shake', .25)]),
    dict(say='and walk away alive.', draw=apart, sfx=[('snowsteps.wav', 0, .32)]),
    dict(say='Fifty years later, her son found one of those Americans.', draw=after(apart, 13, later), sfx=[('whoosh', 0, .3), ('steps', .3, .14), ('sparkle', 'found', .14)]),
    dict(say='He said, "Your mother saved my life."', draw=saved, sfx=[('sparkle', 'mother', .16)]),
]
