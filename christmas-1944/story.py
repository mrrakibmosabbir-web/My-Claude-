"""Christmas Eve, 1944 - 38-second film. Narration: own_voice.mp3 (word times in prepare.py)."""
import functools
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
                c.drawPath(oval(s * 14.5, -3, 14.5), pen(3, '#6a5a3a'))
            c.drawPath(poly((-2, -3), (2, -3), close=False), pen(3, '#6a5a3a'))
        else:
            form(c, curve([(-39, 6), (-40, -20), (-20, -40), (0, -34), (20, -40), (40, -20), (39, 6), (30, -14), (0, -27), (-30, -14)], True), '#8a5426', 4.4)
            form(c, curve([(-43, 14), (-47, -18), (-32, -46), (0, -57), (32, -46), (47, -18), (43, 14), (37, -16), (18, -36), (0, -40), (-18, -36), (-37, -16)], True), h, 5)
            for x, y in ((-34, -30), (-14, -47), (14, -47), (34, -30), (-42, -10), (42, -10)):
                c.drawPath(oval(x, y, 3), fill(k['band']))


E.hat = hat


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


def back_view(c, who, t, gun=True, bob=0., stool=False):
    """a soldier seen from behind"""
    k = CAST[who]
    if stool:
        form(c, box(-34, -56, 68, 16, 5), '#8a5532', 5)
        for i in (-1, 1):
            c.drawPath(poly((i * 24, -40), (i * 30, 0), close=False), pen(9))
    for i in () if stool else (-1, 1):
        limb(c, (i * 10, -66), (i * 14, -2), 34, 34, i * .2, 8)
    form(c, curve([(-14, -120 + bob), (14, -120 + bob), (27, -96), (29, -52), (-29, -52), (-27, -96)], True), k['top'], 5.6)
    form(c, box(-29, -78, 58, 9), '#33261f', 3)
    form(c, box(-17, -108 + bob, 34, 28, 6), dark(k['top'], .25), 4.4)
    for s in (-1, 1):
        c.drawPath(curve([(s * 24, -106 + bob), (s * 36, -84), (s * 27, -62)]), pen(8.5))
    if gun:
        with at(c, 6, -96 + bob, 1, -62):
            rifle(c)
    with at(c, 0, -156 + bob + sin(t * 2.6)):
        form(c, oval(0, 0, 40), SKIN, 5.6, .4)
        h = k['hatc']
        form(c, curve([(-42, 2), (-42, -34), (-24, -56), (0, -61), (24, -56), (42, -34), (42, 2), (47, 16), (0, 21), (-47, 16)], True), h, 5.4)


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
            form(c, oval(x + 68, h - 1.65 * PX, 30), '#2f7a4a', 5)
            c.drawPath(oval(x + 68, h - 1.65 * PX, 13), fill('#6b3a22'))
            c.drawPath(oval(x + 68, h - 1.44 * PX, 9), fill('#e0303a'))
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
    for s in (-1, 1):
        with at(c, 0, -4, 1, s * 12):
            form(c, box(-60, -9, 120, 18, 8), '#6a3a22', 4)


def xmas(c, t):
    img = pine_img(2)
    c.drawImageRect(img, skia.Rect(-55, -190, 55, 0), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    for i, (x, y) in enumerate(((-24, -50), (20, -62), (-10, -84), (16, -104), (-14, -122), (4, -36), (34, -34), (-38, -30), (3, -140))):
        c.drawPath(oval(x, y, 16), glow(x, y, 16, '#ffd970', .5 + .4 * sin(t * 5 + i * 2)))
        c.drawPath(oval(x, y, 4.4), fill(('#ff5a4a', '#ffd34a', '#6ac8ff')[i % 3]))
    star(c, 0, -188, .8)


def inside(s, T, back_='f', side=True):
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
    cam = path(t, (0, (-3.2, 5.4, -7, 13, -7, -5, 1150)), (1.5, (-.8, 2.6, -2.5, 4, 0, -1, 1300)), (d, (0, 1.6, 1.6, 0, 3, 0, 1400)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    forest(s, T)
    for x, z, h in ((-2.8, -2, 5), (3.0, -.5, 6), (-3.3, 2, 6), (3.6, 3.4, 5.5)):
        pine(s, x, z, h, int(z + 5))
    s.draw(c, 7, 2.5)
    light(c, 'night')
    for x in (-1.85, 1.85):
        a = cam.see(x, 1.1, 9)
        c.drawPaint(glow(a[0], a[1], 420, '#ff9a3c', .5))
    snow(c, T, 130)


def hiding(c, t, T, d, w):
    g = w('German') - .3
    cam = path(t, (0, (-1.3, 1.6, .4, -3, -12, -4, 1350)), (g, (-.75, 1.3, 1.1, -3, -9, 0, 1450)), (w("mother's") + .12, (.8, 1.45, .8, 6, -5, 1, 1400)), (d, (.95, 1.45, 1.25, 6, -4, 0, 1450)))
    s = Scene(cam)
    inside(s, T)
    look = -.2 + .8 * ramp(t, .4, 1.2)
    s.actor(-1.95, 0, 4.7, lambda c: sit(c, 'us2', T, hl=(-24, -86), hr=(26, -86), eyes='wide', look=(look, -.1), mouth='flat', blink=blink(t, 1.7), sweat=1), shadow=.5)
    s.actor(-1.15, 0, 4.1, lambda c: sit(c, 'us3', T + 1, True, hl=(-26, -80), hr=(30, -70), eyes='squint' if t < 1.1 else 'wide', look=(look, -.1), mouth='grit', sweat=3), shadow=.5)
    s.actor(-.3, 0, 4.8, lambda c: sit(c, 'us1', T + 2, hl=(-24, -86), hr=(26, -86), eyes='wide', look=(look, -.1), mouth='small', blink=blink(t, .9)), shadow=.5)
    s.actor(1.35, 0, 4.5, lambda c: elis(c, T, hl=(-34, -86), hr=(30, -96), el=1, er=-1, eyes='wide', look=(-.8 + .8 * ramp(t, g, g + .5), 0), mouth='flat', blink=blink(t, 2.3), brow=.8, held=lambda c: (c.translate(34, -100), candle(c, T), c.translate(-34, 100))), shadow=1)
    s.actor(2.05, 0, 4.9, lambda c: (c.scale(.72, .72), actor(c, 'fritz', T, hl=(-40, -92), hr=(30, -70), eyes='wide', look=(-.6, 0), mouth='small', blink=blink(t, 1.4))), shadow=.7)
    s.draw(c, 3.6, 3.5)
    light(c, 'lamp')
    motes(c, T)


def then(c, t, T, d, w):
    cam = path(t, (0, (-.1, 1.12, .9, 0, -3, -3, 1500)), (d, (.05, 1.18, 1.75, 0, -1, 2, 1650)))
    s = Scene(cam)
    inside(s, T)
    k = ramp(t, .25, .5)
    for x, z, who, m in ((-.85, 4.1, 'us2', 'flat'), (0, 3.8, 'us3', 'small'), (.88, 4.15, 'us1', 'flat')):
        s.actor(x, 0, z, lambda c, who=who, m=m, x=x: sit(c, who, T + x, hl=(-24, -86), hr=(26, -86), eyes='wide', pupil=lerp(.5, .2, k), look=(lerp(-.4, 1, k), -.2), mouth=m, headrot=7 * k, sweat=3, brow=1 * k))
    s.draw(c, 2.2, 4)
    light(c, 'lamp')
    motes(c, T)


def knock(c, t, T, d, w):
    n = w('knock')
    hit = max([math.exp(-(t - n - q) * 13) if t > n + q else 0 for q in (0, .22, .44)])
    cam = path(t, (0, (.5, 1.2, 2.4, -5, 0, 4, 1300)), (d, (.1, 1.45, 4.0, -1, 0, -2, 1450)))
    s = Scene(cam)
    inside(s, T, 'ww', False)
    s.plane(planks(1.75, 2.6, '#c79a62', .4), (-.87, 2.58, 6.98), (1, 0, 0), (0, -1, 0), 1.75, 2.6, .5)
    j = .035 * hit * sin(t * 90)
    s.plane(door_img(), (-.7 + j, 2.42 + j * .6, 6.94 - .09 * hit), (1, 0, 0), (0, -1, 0), 1.4, 2.4, .6)
    s.actor(0, 1.3, 6.8, lambda c: [c.drawPath(curve([(sd * (85 + i * 15), -70 + i * 6), (sd * (96 + i * 18), -30), (sd * (85 + i * 15), 14 - i * 6)]), pen(7, '#fff2c0', min(1, hit * 1.5))) for sd in (-1, 1) for i in range(3)], 2)
    s.actor(0, 2.4, 6.7, lambda c: puff(c, clamp((t - n) / .8), 9, 90, '#e6cfa8') if t > n else None, 2)
    s.draw(c, 4, 0)
    light(c, 'lamp')


def four(c, t, T, d, w):
    cam = path(t, (0, (-.7, .5, .4, 6, 8, 5, 1300)), (d, (.15, .85, 1.0, -1, 7, -1, 1350)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    g = snow_ground('#e9eeff')
    for j in (-1, 0, 1):
        s.plane(g, (j * 13 - 6.5, 0, 38), (1, 0, 0), (0, 0, -1), 13.05, 40, 0)
    for i in range(14):
        pine(s, -9 + i * 1.4 + (i % 2) * .4, 9 + (i * 5 % 7), 7 + i % 3, i)
    z = 1.0 * (1 - clamp(t / d))
    for i, (x, q, who) in enumerate(((-1.5, 6.1, 'de2'), (1.45, 6.0, 'de4'), (.62, 5.2, 'de3'), (-.55, 4.9, 'de1'))):
        a = t * 7 + i * 1.3

        def go(c, who=who, a=a, i=i):
            with at(c, 0, -abs(sin(a)) * 4, 1, 1.6 * sin(a)):
                actor(c, who, T + i, hl=(-20, -84), hr=(24, -72), el=1, er=-1, eyes='sly', mouth='flat', brow=1.4, blink=blink(t, .7 + i * .2),
                      held=lambda c: (c.save(), c.translate(4, -80), c.rotate(-28), rifle(c), c.restore()))
        s.actor(x, 0, q + z, go, shadow=1.1)
    s.draw(c, 4.2, 3)
    light(c, 'night')
    c.drawPaint(glow(W / 2, 1500, 900, '#ff9a3c', .22))
    snow(c, T, 130, 160)


def death(c, t, T, d, w):
    q = w('death')
    k = ramp(t, q - .1, q + .1)
    cam = path(t, (0, (.35, 1.5, 1.7, -4, 2, -3, 1500)), (q - .1, (.1, 1.6, 2.45, -1, -1, 0, 1600)), (q + .15, (.0, 1.62, 2.9, 0, -2, 3, 1700)), (d, (0, 1.62, 2.95, 0, -2, 3, 1700)))
    s = Scene(cam)
    inside(s, T, '', False)

    def shade(c):       # shadows of helmets and rifles on the wall behind her
        for x, h in ((-150, 215), (-52, 240), (58, 235), (160, 210)):
            with at(c, x + 6 * sin(T + x), 0, h / 205):
                p = skia.Op(oval(0, -156, 38, 40), curve([(-46, -140), (-40, -190), (0, -216), (40, -190), (46, -140), (52, -132), (-52, -132)], True), skia.PathOp.kUnion_PathOp)
                p = skia.Op(p, curve([(-14, -122), (14, -122), (34, -94), (34, 0), (-34, 0), (-34, -94)], True), skia.PathOp.kUnion_PathOp)
                c.drawPath(p, fill('#12061e', .72 * ramp(t, .1, .7), 5))
                c.drawPath(poly((26, -60), (54, -232), close=False), pen(9, '#12061e', .72 * ramp(t, .1, .7)))
    s.actor(0, 0, 6.9, shade, 1)
    s.actor(0, 0, 5, lambda c: elis(c, T, hl=(-14, -92), hr=(14, -90), el=1, er=-1, eyes='wide', pupil=lerp(.5, .22, k), mouth='flat' if t < q else 'small', brow=1.3, sweat=4 * ramp(t, .3, 1.2), look=(.4 * sin(t * 5) * (1 - k), 0), blink=blink(t, .5)))
    s.draw(c, 2.5, 2.2)
    light(c, 'lamp')
    c.drawPaint(skia.Paint(Color=col('#ff2030', .30 * k), BlendMode=skia.BlendMode.kMultiply))
    c.drawPaint(fill('#c01028', .16 * k))


def soft_night(c):
    """night, but faces near the lit door stay warm"""
    c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=skia.GradientShader.MakeRadial(skia.Point(W / 2, H * .45), 1250, [col('#efe0ea'), col('#a9a4e2'), col('#2c2f80')], [0, .5, 1])))


def doorway(s, T, t, z=6.2, **k):
    forest(s, T, z, True)
    s.actor(0, 0, z - .25, lambda c: elis(c, T, **k), shadow=1)


def truth(c, t, T, d, w):
    cam = path(t, (0, (.0, 2.1, -1.6, 0, -5, 5, 1300)), (d, (.0, 1.62, .9, 0, -1, 0, 1500)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    n = w("doesn't")
    doorway(s, T, t, hl=(-34, -66), hr=(34, -66), eyes='wide' if t < n else 'sly', mouth='flat', brow=lerp(.5, 1.5, ramp(t, n - .1, n + .1)), blink=blink(t, .3, 1.3), headrot=6 * sin((t - n) * 13) * (n < t < n + .5))
    for x, z, who in ((-.95, 3.1, 'de2'), (.98, 2.9, 'de1'), (-1.75, 4.2, 'de3'), (1.8, 4.1, 'de4')):
        s.actor(x, 0, z, lambda c, who=who, x=x: back_view(c, who, T + x), shadow=1)
    s.draw(c, 4.8, 3)
    soft_night(c)
    a = cam.see(0, 1.2, 6)
    c.drawPaint(glow(a[0], a[1], 700, '#ff9a3c', .28))
    snow(c, T, 90)


def itseve(c, t, T, d, w):
    cam = path(t, (0, (.7, 1.45, 2.0, -9, 1, -3, 1500)), (d, (.25, 1.55, 2.9, -4, 0, 1, 1600)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    k = back(t, w('Christmas') - .1, w('Christmas') + .2)
    doorway(s, T, t, hl=lerp((-34, -66), (-8, -94), k), hr=(34, -66), el=1, eyes='sly', mouth='flat', talk=mouth(t, .02, w('Eve', end=True)), brow=1.1, blink=blink(t, .9))
    s.draw(c, 3.2, 3)
    soft_night(c)
    a = cam.see(0, 1.2, 6)
    c.drawPaint(glow(a[0], a[1], 900, '#ff9a3c', .26))
    snow(c, T, 80)


def noshoot(c, t, T, d, w):
    n = w('no')
    k = back(t, n - .12, n + .1)
    cam = path(t, (0, (-.4, .95, 2.1, 5, 7, 3, 1450)), (n, (-.2, 1.1, 2.6, 3, 5, 0, 1500)), (n + .2, (-.05, 1.15, 3.1, 0, 6, -2, 1550)), (d, (0, 1.2, 3.2, 0, 5, -2, 1550)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    doorway(s, T, t, hl=(-34, -66), hr=lerp((34, -66), (54, -146), k), er=1, open_hand=(0, 5), eyes='sly' if t < n else 'wide', pupil=.55, mouth='flat', talk=mouth(t, .02, w('here', end=True)), brow=1.6, lean=2 * k)
    s.draw(c, 3, 3)
    soft_night(c)
    a = cam.see(0, 1.5, 6)
    c.drawPaint(glow(a[0], a[1], 1000, '#ff9a3c', .26))
    if t > n - .05:
        rays(c, a[0], a[1], 230, 1500, 20, T * 1.5, a=.5 * ramp(t, n - .05, n + .1))
    snow(c, T, 80)


def guns(c, t, T, d, w):
    cam = path(t, (0, (-.6, 1.75, .3, 7, -8, -3, 1350)), (d, (.1, 1.15, 1.0, -1, -5, 1, 1400)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    forest(s, T, 9)
    a, b = .25, w('guns') - .05
    u = ramp(t, a, b)
    v = ramp(t, a + .45, b + .25)

    def log_pile(c):
        for x, y in ((-46, 0), (0, 0), (46, 0), (-23, -30), (23, -30)):
            form(c, box(x - 60, y - 34, 120, 34, 16), '#8a5532', 5)
        c.drawPath(curve([(-78, -58), (-40, -72), (10, -68), (50, -73), (80, -58), (30, -56), (-30, -57)], True), fill('#ffffff'))
    s.actor(0, 0, 4.75, log_pile, shadow=.9)
    for i, (x, q, sd) in enumerate(((-.12, .70, -1), (.1, .74, 1))):
        s.actor(x, q, 4.7, lambda c, i=i: (c.rotate((-7, 9)[i]), c.scale((-1, 1)[i], 1), rifle(c, '#6a4a30')), 2)
    for x, k, who, sd in ((-.98, u, 'us1', 1), (.98, v, 'de1', -1)):
        h = lerp((30, -108), (56, -70), k)

        def man(c, who=who, k=k, sd=sd, h=h):
            c.scale(sd, 1)
            with at(c):
                actor(c, who, T + sd, hl=lerp((-14, -96), (2, -76), k), hr=h, el=1, er=-1, lean=7 * k, look=(.7, .5 * k), eyes='sly', mouth='flat', brow=-.6, blink=blink(t, 1.1 + .4 * (sd < 0)))
        s.actor(x, 0, 4.6, man, shadow=1)
        wx, wy = x + sd * lerp(.18, .72, k), lerp(1.05, .80, k)
        s.actor(wx, wy, 4.5, lambda c, sd=sd, k=k: (c.scale(sd, 1), c.rotate(lerp(-62, 4, k)), rifle(c)), 2)
    for x, z, who in ((-1.75, 5.7, 'us2'), (1.8, 5.8, 'de2')):
        s.actor(x, 0, z, lambda c, who=who, x=x: actor(c, who, T + x, eyes='sly', look=(-.6 * x / abs(x), .2), mouth='flat', blink=blink(t, .8)), shadow=1)
    s.draw(c, 3.7, 3)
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
    k = w('share')
    cam = path(t, (0, (.0, 1.75, 1.7, 0, -13, -3, 1300)), (k, (.1, 2.5, .0, 0, -17, 0, 1250)), (d, (-.05, 2.75, -.7, 0, -17, 1, 1300)))
    s = Scene(cam)
    inside(s, T)
    eat = lambda i: .5 + .5 * sin(t * 4 + i * 1.7)
    for i, (x, y, z, who) in enumerate(((-.95, .5, 5.5, 'us1'), (0, .55, 5.6, 'de3'), (.95, .5, 5.5, 'us2'))):
        s.actor(x, y, z, lambda c, who=who, i=i: actor(c, who, T + i, legs=False, hl=(-26, -78), hr=lerp((28, -76), (16, -122), eat(i) * (i != 1)), eyes='wide' if i == 1 else 'sly', look=((.8, -.5, -.8)[i], .3), mouth='smile', blink=blink(t, .4 + i * .6)))
    for i, (x, z, who) in enumerate(((-1.55, 4.5, 'de2'), (1.55, 4.5, 'us3'))):
        s.actor(x, .18, z, lambda c, who=who, i=i: actor(c, who, T + i * 2, legs=False, hl=(-28, -80), hr=(28, -80), eyes='sly', look=((1, -1)[i], .3), mouth='smile', talk=mouth(t, 1.2 + i * .7, 1.8 + i * .7), blink=blink(t, 1.0 + i)))
    dd = table(s, 0, 4.1, 1.15, .92)
    on_table(s, dd, 0, 4.1, lambda c: c.drawPath(oval(0, 0, 90), glow(0, 0, 90, '#ffd98a', .5)), .925)
    stand_table(s, dd, .0, 4.15, lambda c: chicken(c, T))
    for x in (-.62, .68):
        stand_table(s, dd, x, 4.3, lambda c: candle(c, T))
    for x, z in ((-.75, 3.7), (.75, 3.7), (-.25, 3.4), (.3, 3.4)):
        stand_table(s, dd, x, z, lambda c: (form(c, oval(0, 0, 17, 5), '#e9eef6', 3), c.drawPath(oval(0, -3, 9, 4), fill('#e0b060'))))
    for x, who in ((-.98, 'de1'), (1.0, 'de4')):
        s.actor(x, -.12, 3.0, lambda c, who=who, x=x: back_view(c, who, T + x, False, 1.5 * sin(t * 3 + x), True))
    s.draw(c, 4.6, 2.4)
    light(c, 'lamp')
    motes(c, T)


def medic(c, t, T, d, w):
    m = w('treats') - .2
    cam = path(t, (0, (.75, 1.5, .5, 0, -6, 3, 1350)), (m, (.1, 1.25, .85, 0, -6, 0, 1400)), (d, (-.12, 1.15, 1.05, 0, -5, -2, 1420)))
    s = Scene(cam)
    inside(s, T)
    pain = t < w('treats') + .3

    def patient(c):
        form(c, box(-36, -60, 62, 60, 5), '#7a4428', 5)
        c.drawPath(poly((-4, -58), (22, -54), (20, -3), (32, -3), close=False), pen(9))
        form(c, box(74, -44, 40, 44, 5), '#8a5532', 5)
        c.drawPath(poly((6, -60), (50, -58), (104, -52), (108, -66), close=False), pen(9.5))
        actor(c, 'us3', T, legs=False, hl=(-34, -62), hr=(24, -64), eyes='squint' if pain else 'wide', mouth='grit' if pain else 'smile', look=(.8, .4), sweat=3 * pain, lean=-4, blink=blink(t, 3.0))
        n = 1 + int(clamp((t - .3) / (d - .8)) * 6)
        for i in range(n):
            form(c, box(52 + i * 5, -70, 9, 26, 3), '#fff8ee', 2.6, .1)
        if n < 4:
            c.drawPath(oval(66, -57, 7), fill('#e0303a', .9))
    s.actor(-.75, 0, 4.4, patient, shadow=1.2)

    def doc(c):
        g = t * 7
        c.drawPath(poly((-8, -40), (-28, -30), (-26, 0), (-38, 0), close=False), pen(9))
        c.drawPath(poly((10, -40), (20, -4), (48, -2), close=False), pen(9))
        with at(c, 0, 28):
            hx, hy = -50 + 9 * cos(g), -88 + 13 * sin(g)
            actor(c, 'de3', T + 1, legs=False, hl=(hx, hy), hr=(-30 + 5 * sin(g), -84), el=1, er=1, lean=-7, eyes='sly', look=(-1, .7), mouth='flat', blink=blink(t, 1.2, 2.6),
                  held=lambda c: form(c, oval(hx, hy, 11), '#fff8ee', 3.4))
    s.actor(.72, 0, 4.25, doc, shadow=1)
    s.actor(1.6, 0, 5.9, lambda c: elis(c, T, hl=(-10, -92), hr=(10, -92), el=1, er=-1, eyes='wide', look=(-.7, .3), mouth='smile', blink=blink(t, 1.8)), shadow=1)
    s.draw(c, 3.1, 3)
    light(c, 'lamp')
    motes(c, T)


def dawn(c, cam, T):
    sky(c, cam, 'sunset', T)


def shake(c, t, T, d, w):
    k = w('shake')
    cam = path(t, (0, (-.5, 2.3, -.6, 4, -4, -3, 1300)), (k, (0, 1.5, 1.35, 0, -2, 0, 1450)), (d, (.05, 1.4, 1.8, 0, -3, 1, 1500)))
    dawn(c, cam, T)
    s = Scene(cam)
    forest(s, T, 10, morning=True)
    u = back(t, k - .3, k)
    y = 6 * sin((t - k) * 15) * (t > k)
    s.actor(-.62, 0, 4.7, lambda c: actor(c, 'us1', T, hl=(-34, -64), hr=lerp((34, -64), (62, -92 + y), u), er=1, eyes='sly', look=(.9, 0), mouth='smile' if t > k else 'flat', lean=3 * u, blink=blink(t, .7)), shadow=1)
    s.actor(.62, 0, 4.72, lambda c: actor(c, 'de1', T + 1, hr=(34, -64), hl=lerp((-34, -64), (-62, -92 + y), u), el=-1, eyes='sly', look=(-.9, 0), mouth='smile' if t > k else 'flat', lean=-3 * u, blink=blink(t, 1.2)), shadow=1)
    for x, z, who in ((-1.6, 6.3, 'us2'), (1.65, 6.4, 'de2')):
        s.actor(x, 0, z, lambda c, who=who, x=x: actor(c, who, T + x, eyes='sly', mouth='smile', look=(-x / 2, 0)), shadow=1)
    s.draw(c, 3.2, 3)
    light(c, 'day')
    c.drawPaint(glow(W / 2, 500, 1100, '#ffb070', .25))
    snow(c, T, 26, 10, .8)


def apart(c, t, T, d, w):
    cam = path(t, (0, (0, 1.5, 1.2, 0, 0, 0, 1350)), (d, (0, 3.2, -1.6, 0, -4, 0, 1300)))
    dawn(c, cam, T)
    s = Scene(cam)
    forest(s, T, 9.5, morning=True)
    s.actor(0, 0, 9.0, lambda c: elis(c, T, hr=(44 + 6 * sin(t * 9), -148), er=1, open_hand=(0, 4), mouth='smile'), shadow=1)
    g = .85 * t
    for i, (x, z, who) in enumerate(((-.5, 5.0, 'us1'), (-1.25, 5.4, 'us3'), (-1.95, 5.0, 'us2'), (.5, 5.0, 'de1'), (1.2, 5.5, 'de2'), (1.85, 5.0, 'de3'), (2.4, 5.6, 'de4'))):
        sd = -1 if x < 0 else 1
        s.actor(x + sd * g, 0, z, lambda c, who=who, sd=sd, i=i: (c.scale(sd, 1), actor(c, who, T + i, walk=t * 7 + i, lean=4, hl=(-24 + 12 * sin(t * 7 + i), -62), hr=(26 - 12 * sin(t * 7 + i), -62) if i not in (0, 3) else (40, -150), eyes='sly', mouth='smile', look=(.5, 0))), shadow=1)
    s.draw(c, 6, 2)
    light(c, 'day')
    c.drawPaint(glow(W / 2, 560, 1200, '#ffb070', .28))
    snow(c, T, 26, 10, .8)


@functools.lru_cache(None)
def home_wall():
    w, h = 7 * PX, 3.2 * PX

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
    s.plane(home_wall(), (-3.5, 3.2, 7), (1, 0, 0), (0, -1, 0), 7, 3.2, .3)
    for x, a in ((-3.5, 1), (3.5, -1)):
        s.plane(planks(9, 3.2, '#9cccbc', 3.3, 2, False), (x, 3.2, -2 if a > 0 else 7), (0, 0, a), (0, -1, 0), 9, 3.2, .3)
    s.plane(planks(9, 7, '#e8e2d4', 7.5, 2, False), (-3.5, 3.2, -2), (0, 0, 1), (1, 0, 0), 9, 7, .2)


def ralph(c, t, **k):
    """the old soldier in his armchair"""
    form(c, box(-48, -128, 96, 108, 22), '#3f6a8c', 6)
    c.drawPath(poly((-12, -56), (-17, -30), (-18, -3), (-30, -3), close=False), pen(9))
    c.drawPath(poly((12, -56), (17, -30), (18, -3), (30, -3), close=False), pen(9))
    actor(c, 'ralph', t, legs=False, **k)
    form(c, curve([(-34, -70), (0, -76), (34, -70), (38, -34), (0, -28), (-38, -34)], True), '#c8463c', 5)
    for x in (-18, 0, 18):
        c.drawPath(poly((x, -73), (x * 1.15, -31), close=False), pen(3, '#ffd98a'))
    for s in (-1, 1):
        form(c, box(s * 50 - 13, -80, 26, 76, 10), '#4a7a9c', 5.4)


def later(c, t, T, d, w):
    f = w('found')
    cam = path(t, (0, (-1.4, 1.5, .8, 3, -2, -3, 1350)), (f, (-.3, 1.45, 1.0, 1, -3, 0, 1400)), (d, (.05, 1.4, 1.35, 0, -3, 1, 1450)))
    s = Scene(cam)
    home(s)
    x = lerp(-2.3, -.72, ramp(t, 0, f))
    go = t < f - .1
    n = back(t, f, f + .3)
    s.actor(x, 0, 4.8, lambda c: actor(c, 'fritz96', T, walk=t * 6.5 if go else None, hl=(-30, -64), hr=lerp((30, -66), (50, -104), n), er=1, eyes='wide' if t > f else 'sly', look=(.8, .2), mouth='smile', blink=blink(t, .8, 2.9), lean=3 * go), shadow=1)
    s.actor(.8, 0, 4.7, lambda c: ralph(c, T, hl=(-36, -76), hr=(36, -76), eyes='sly' if t < f + .2 else 'wide', look=(-.8, -.1), mouth='flat' if t < f + .3 else 'smile', brow=.8 * n, headrot=-5 * n, blink=blink(t, 1.2, f + .1)), shadow=1.1)
    s.draw(c, 3.6, 3)
    light(c, 'day')
    motes(c, T, '#ffffff')


def saved(c, t, T, d, w):
    m, e = w('mother'), w('life', end=True)
    cam = path(t, (0, (.35, 1.45, 1.7, 2, 0, 1, 1500)), (m, (.62, 1.55, 2.4, 2, 3, 0, 1500)), (e, (.72, 1.6, 2.75, 1, 4, -1, 1500)), (d, (.75, 1.62, 2.8, 1, 4, -1, 1500)))
    s = Scene(cam)
    home(s)
    s.actor(-.42, 0, 4.9, lambda c: actor(c, 'fritz96', T, hl=(-30, -64), hr=(56, -92), er=1, eyes='wide', look=(.8, .2), mouth='smile', blink=blink(t, 1.0)))
    s.actor(.8, 0, 4.7, lambda c: ralph(c, T, hl=(-56, -96), hr=(36, -76), el=1, eyes='wide' if t < e else 'closed', look=(-.6, 0), mouth='smile', talk=mouth(t, w('Your') - .02, e) * .8, brow=-.8))
    s.draw(c, 2.3, 3.5)
    light(c, 'day')
    x, y, z = cam.see(.8, 1.62, 4.7)
    u = clamp((t - m - .3) / 1.4)
    if u > 0:                           # a tear
        q = cam.f / z / 100
        drop(c, x - 20 * q, y + (4 + 30 * u) * q, q * .55)
    k = ramp(t, m - .15, m + .35)       # his memory: the mother in the lit doorway
    if k > 0:
        with at(c, W / 2, 430, .8 + .2 * k):
            c.drawPath(oval(0, 0, 420), glow(0, 0, 420, '#ffcf70', .8 * k))
            n = c.saveLayer(None, skia.Paint(Alphaf=k))
            p = oval(0, 0, 250, 265)
            c.drawPath(p, fill('#ffb04a'))
            c.save()
            c.clipPath(p, True)
            c.drawPaint(grad((0, -260), (0, 260), ['#1c2f78', '#3a55b0']))
            form(c, box(-130, -230, 260, 560), '#ffcf70', 14)
            with at(c, 0, 290, 2.35):
                elis(c, T, hl=(-34, -66), hr=(44 + 4 * sin(t * 6), -142), er=1, open_hand=(0, 4), eyes='closed' if blink(t, 1.2) else 'sly', mouth='smile')
            snow(c, T, 1)
            r = random.Random(2)
            for i in range(26):
                c.drawPath(oval((r.uniform(-260, 260) + 10 * sin(T + i)), (r.uniform(0, 540) + T * 90) % 540 - 270, r.uniform(3, 7)), fill('#ffffff', .9))
            c.restore()
            c.drawPath(p, pen(16, '#fff2c8'))
            c.restore()
    motes(c, T, '#fff2c8', 40)


K, KW = 'knock.wav', 'wind.wav'
SHOTS = [
    dict(say='Christmas Eve, 1944.', draw=eve, sfx=[(KW, 0, .32), ('bell', 1.2, .14), ('whoosh', .1, .22)]),
    dict(say="Three American soldiers are hiding in a German mother's cabin.", draw=hiding, cut='flash', sfx=[('fire', .1, .16), ('whoosh', 'German-.3', .2)]),
    dict(say='Then... a', draw=then, cut='whip', sfx=[('whoosh', 0, .3), ('riser', .1, .25)]),
    dict(say='knock.', draw=knock, cut='whip', sfx=[(K, 'knock', .85)]),
    dict(say='Four German soldiers.', draw=four, cut='flash', sfx=[('boom', 0, .5), ('snowsteps.wav', .1, .35), (KW, 0, .3)]),
    dict(say='Sheltering the enemy means death.', draw=death, cut='whip', sfx=[('whoosh', 0, .3), ('rumble', 0, .3), ('boom', 'death', .65)]),
    dict(say="But Elisabeth Vincken doesn't lie.", draw=truth, sfx=[(KW, 0, .3)]),
    dict(say='"It\'s Christmas Eve.', draw=itseve, sfx=[('bell', 'Eve', .12)]),
    dict(say='There will be no shooting here."', draw=noshoot, cut='whip', sfx=[('whoosh', 0, .28), ('boom', 'no', .5)]),
    dict(say='Slowly, both sides give up their guns.', draw=guns, sfx=[('snowsteps.wav', 0, .15), ('thud', 'guns-.05', .45), ('thud', 'guns+.25', .4)]),
    dict(say='Seven enemies share one small table.', draw=dinner, cut='flash', sfx=[('fire', 0, .16), ('sparkle', 'share', .14)]),
    dict(say='A German with medical training even treats a wounded American.', draw=medic, sfx=[('fire', .5, .14), ('flutter', 'treats', .2)]),
    dict(say='By morning, they shake hands,', draw=shake, cut='flash', sfx=[('bell', .1, .12), ('pop', 'shake', .25)]),
    dict(say='and walk away alive.', draw=apart, sfx=[('snowsteps.wav', 0, .32)]),
    dict(say='Fifty years later, her son found one of those Americans.', draw=later, cut='flash', sfx=[('whoosh', 0, .3), ('steps', .3, .14), ('sparkle', 'found', .14)]),
    dict(say='He said, "Your mother saved my life."', draw=saved, sfx=[('sparkle', 'mother', .16)]),
]
