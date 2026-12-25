"""Was it really the atomic bomb that made Japan surrender? One scene for every phrase of the narration."""
import functools
import engine
from engine import *  # noqa

MUSIC = 'tension.wav'
CAPTIONS, CAPTION_LETTERS = True, 9
CAPTION_FONT = CAPTION
TAIL = 1.1
RED, GOLD, CREAM = '#e0413c', '#ffd34a', '#fff3dc'

# ------------------------------------------------------------------ cast (nobody real: generic figures)
CAST['gen'] = dict(top='#a8b06a', trim='#ffd34a', hat='cap', hatc='#96a058', band='#e0413c', vest='plain', stache='#3a2a2a', brow='#3a2a2a')
CAST['gen2'] = dict(top='#8fa86a', trim='#ffd34a', hat='cap', hatc='#7f9858', band='#ffd34a', vest='plain', brow='#6a6a70')
CAST['min'] = dict(top='#5a86c8', trim='#e0413c', hat='hair', hatc='#4a4a58', band='#4a4a58', vest='coat', brow='#4a4a58')
CAST['dip'] = dict(top='#4fa89a', trim='#ffd34a', hat='hair', hatc='#33303c', band='#33303c', vest='coat', stache='#33303c', brow='#33303c')
CAST['sov'] = dict(top='#d0a868', trim='#e0413c', hat='ushanka', hatc='#b08850', band='#e0413c', vest='plain', brow='#6a4a2a')
CAST['his'] = dict(top='#e8863a', trim='#fff3dc', hat='bun', hatc='#8a4a2a', band='#8a4a2a', vest='plain', hair='#8a4a2a', brow='#8a4a2a')
CAST['his2'] = dict(top='#6a7ad8', trim='#ffd34a', hat='hair', hatc='#d8d2c8', band='#d8d2c8', vest='coat', beard='#e8e2d4', brow='#b8b0a0')
CAST['pa'] = dict(top='#7ab0d8', trim='#fff3dc', hat='hair', hatc='#3a3440', band='#3a3440', vest='plain', brow='#3a3440')
CAST['ma'] = dict(top='#d88aa0', trim='#fff3dc', hat='bun', hatc='#3a3440', band='#3a3440', vest='plain', hair='#3a3440', brow='#3a3440')


def star5(c, x, y, r, color, ink=3.):
    p = poly(*[(x + (r if i % 2 == 0 else r * .42) * sin(i * pi / 5), y - (r if i % 2 == 0 else r * .42) * cos(i * pi / 5)) for i in range(10)])
    c.drawPath(p, fill(color))
    if ink:
        c.drawPath(p, pen(ink))


def hat3(c, k, r=40.):
    h = k['hatc']
    with at(c, 0, -r * .56, r / 40):
        if k['hat'] == 'cap':
            form(c, curve([(-34, -8), (-44, -26), (-20, -38), (20, -38), (44, -26), (34, -8)], True), h, 5)
            form(c, box(-33, -14, 66, 14, 3), k['band'], 4)
            form(c, curve([(-32, 0), (0, 11), (32, 0), (0, -3)], True), '#2f2a38', 4)
            c.drawPath(oval(0, -24, 5), fill(GOLD))
        elif k['hat'] == 'ushanka':
            for s in (-1, 1):
                form(c, curve([(s * 30, -14), (s * 46, -8), (s * 46, 26), (s * 36, 34), (s * 32, 10)], True), dark(h, .2), 5)
            form(c, curve([(-34, 0), (-37, -30), (0, -40), (37, -30), (34, 0)], True), h, 5)
            form(c, box(-38, -20, 76, 20, 8), lite(h, .22), 5)
            star5(c, 0, -11, 10, RED, 2.4)
        elif k['hat'] in ('hair', 'bun'):
            if k['hat'] == 'bun':
                form(c, oval(0, -28, 16, 13), h, 5)
            form(c, curve([(-37, 10), (-36, -12), (-18, -26), (10, -27), (34, -14), (37, 10), (24, -5), (-6, -9), (-26, -3)], True), h, 5)


engine.hat = hat3
# brighter faces and cleaner walls than the engine's default
_mix, _fill, _paint = engine.mix, engine.fill, engine.paint
engine.mix = lambda a, b, k: _mix(a, b, k * .35 if b == '#8d7bd8' else k)
engine.fill = lambda color, a=1., blur=0: _fill(color, a * .4 if color == '#6a62c0' else a, blur)
engine.paint = lambda w, h, fn, grain=.5: _paint(w, h, fn, grain * .35)


def blink(t, *when):
    return 1. if any(a < t < a + .11 for a in when) else 0


def mouth(t, k=1.):
    return k * abs(sin(t * 14)) * (.4 + .6 * abs(sin(t * 5.3)))


def specs(c, br=0):
    for s in (-1, 1):
        c.drawPath(oval(s * 14.5, -159.5 + br, 13, 12), pen(3.2, '#5a3a2a'))
    c.drawPath(poly((-2, -160 + br), (2, -160 + br), close=False), pen(3, '#5a3a2a'))


# ------------------------------------------------------------------ light, cameras, sets
def bright(c, warm='#fffaf0', edge='#e6def6'):
    c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=skia.GradientShader.MakeRadial(skia.Point(W / 2, H * .42), 1300, [col(warm), col(warm), col(edge)], [0, .55, 1])))


def med(t, d, side=1, near=0., x=0., y=1.05):
    """medium shot: the actor (z = 5) is about half of the picture high"""
    return path(t, (0, (x - .55 * side, y + .12, 1.35 + near, 7 * side, -1, 2.4 * side, 1500)), (d, (x + .12 * side, y, 1.75 + near, -2 * side, 0, -1.2 * side, 1500)))


def halo(s, x, z=5.4, color='#fff2c0', a=.75, r=150):
    s.actor(x, 1.25, z, lambda c: c.drawPath(oval(0, 0, r), glow(0, 0, r, color, a)))


@functools.lru_cache(None)
def wallset(kind):
    w, h = 9 * PX, 4.6 * PX
    a, wood = dict(war=('#7fa08a', '#a8683a'), moscow=('#c8604a', '#8a4a34'), lib=('#e0b878', '#9a5a30'), home=('#f0e0bc', '#b88a50'), plain=('#d8b890', '#a06a40'))[kind]

    def fn(c):
        c.drawPaint(grad((0, 0), (0, h), [lite(a, .05), lite(a, .2)]))
        c.drawRect(skia.Rect(0, h - 1.05 * PX, w, h), fill(wood))
        for x in range(0, int(w), 116):
            form(c, box(x + 12, h - .9 * PX, 92, .74 * PX, 4), lite(wood, .1), 4)
        form(c, box(-9, h - 1.12 * PX, w + 18, 20), lite(wood, .25), 5)
        if kind == 'war':
            for x in (w * .23, w * .77):
                window(c, x - 85, h - 3.3 * PX, 170, 230, '#6ab0e8', lite(wood, .35))
            form(c, box(w / 2 - 190, h - 3.45 * PX, 380, 265, 4), lite(wood, .3), 6)
            c.drawPath(box(w / 2 - 174, h - 3.45 * PX + 16, 348, 233), fill('#a8d8e8'))
            with at(c, w / 2, h - 2.42 * PX, .235):
                for p in (HONSHU, KYUSHU, SHIKOKU, HOKKAIDO):
                    q = poly(*[((x - 137.) * 62, -(y - 38) * 78) for x, y in p])
                    c.drawPath(q, fill('#f0d080'))
                    c.drawPath(q, pen(16))
        elif kind == 'moscow':
            for i in (0, 1, 2):
                x = w * (i + .5) / 3
                form(c, box(x - 105, h - 3.7 * PX, 210, 330, 6), CREAM, 6)
                c.drawPath(box(x - 90, h - 3.6 * PX, 180, 300), grad((0, h - 3.6 * PX), (0, h - 1.2 * PX), ['#8fc8f0', '#ffe2b0']))
                c.save()
                c.clipPath(box(x - 90, h - 3.6 * PX, 180, 300))
                for dx, k, cc in ((-45, .9, '#4fa89a'), (12, 1.3, '#ffd34a'), (62, .8, '#6a7ad8')):
                    y = h - 1.6 * PX - 60 * k
                    form(c, box(x + dx - 16 * k, y, 32 * k, 200), '#f4ead8', 4)
                    form(c, curve([(x + dx, y - 62 * k), (x + dx + 9 * k, y - 40 * k), (x + dx + 26 * k, y - 18 * k), (x + dx + 14 * k, y + 2), (x + dx - 14 * k, y + 2), (x + dx - 26 * k, y - 18 * k), (x + dx - 9 * k, y - 40 * k)], True), cc, 4)
                c.restore()
                for s in (-1, 1):
                    q = x + s * 112
                    form(c, curve([(q - 26, h - 3.85 * PX), (q + 26, h - 3.85 * PX), (q + 18, h - 2.4 * PX), (q + 28, h - .95 * PX), (q - 28, h - .95 * PX), (q - 18, h - 2.4 * PX)], True), '#e0413c', 5)
        elif kind == 'lib':
            r = random.Random(5)
            for j in range(5):
                y = 40 + j * 98
                c.drawRect(skia.Rect(0, y, w, y + 86), fill('#7a4428'))
                x = 6
                while x < w - 20:
                    bw, bh = r.uniform(16, 32), r.uniform(56, 80)
                    form(c, box(x, y + 86 - bh, bw, bh, 2), r.choice(['#e0604a', '#5a86c8', '#4fa87a', '#f0c050', '#a86ab8', '#f4e4c0', '#3f9aa8']), 3)
                    x += bw + (r.uniform(8, 40) if r.random() < .12 else 1)
                form(c, box(-9, y + 86, w + 18, 13), '#c88a50', 4)
        elif kind == 'home':
            for i in range(6):
                x = w * i / 6
                form(c, box(x + 8, h - 3.7 * PX, w / 6 - 16, 3.7 * PX, 2), '#b88a50', 5)
                for a_ in range(2):
                    for b_ in range(5):
                        c.drawPath(box(x + 20 + a_ * (w / 12 - 16), h - 3.6 * PX + b_ * 92, w / 12 - 24, 82), grad((x, 0), (x + 200, 0), ['#fffaf0', '#fff0d0']))
                        c.drawPath(box(x + 20 + a_ * (w / 12 - 16), h - 3.6 * PX + b_ * 92, w / 12 - 24, 82), pen(3.4))
    return paint(w, h, fn, .12)


def room(s, kind, floor='#e8b878'):
    s.plane(planks(9, 11, floor, .32), (-4.5, 0, 8), (1, 0, 0), (0, 0, -1), 9, 11, 0)
    s.plane(wallset(kind), (-4.5, 4.6, 8), (1, 0, 0), (0, -1, 0), 9, 4.6, .3)
    other = 'plain' if kind == 'war' else kind
    s.plane(wallset(other), (-4.5, 4.6, -1), (0, 0, 1), (0, -1, 0), 9, 4.6, .3)
    s.plane(wallset(other), (4.5, 4.6, 8), (0, 0, -1), (0, -1, 0), 9, 4.6, .3)
    s.plane(planks(11, 9, '#fff0d4', .7), (-4.5, 4.6, -3), (0, 0, 1), (1, 0, 0), 11, 9, .2)


def table_front(c, w=170, color='#b8703a'):
    for x in (-w + 26, w - 26):
        form(c, box(x - 9, -80, 18, 80, 2), dark(color, .3), 5)
    form(c, box(-w, -96, w * 2, 20, 5), color, 5.4)
    form(c, box(-w + 14, -76, w * 2 - 28, 15, 2), dark(color, .25), 4)


class flat2:
    """a drawn (not 3D) scene with a slow zoom"""
    def __init__(s, c, t, d, a=1., b=1.08, r0=-1., r1=1., x=W / 2, y=760):
        s.c, k = c, ramp(t, -.3 * d, d)
        s.v = (x, y, lerp(a, b, k), lerp(r0, r1, k))

    def __enter__(s):
        s.c.save()
        s.c.translate(s.v[0], s.v[1])
        s.c.rotate(s.v[3])
        s.c.scale(s.v[2], s.v[2])
        s.c.translate(-s.v[0], -s.v[1])

    def __exit__(s, *a):
        s.c.restore()


BIG = skia.Rect(-400, -500, W + 400, H + 500)

# ------------------------------------------------------------------ map (longitude, latitude)
HONSHU = [(140.9, 41.5), (141.5, 41.3), (141.5, 40.4), (142.0, 39.6), (141.5, 38.3), (141.0, 37.7), (140.9, 36.9), (140.6, 36.3), (140.85, 35.7), (140.3, 35.1), (139.8, 34.95), (139.8, 35.6), (139.2, 35.2), (138.8, 34.65), (138.2, 34.6), (137.0, 34.6), (136.9, 35.0), (136.5, 34.6), (136.9, 34.3), (136.2, 33.9), (135.8, 33.45), (135.1, 33.9), (135.2, 34.6), (134.2, 34.65), (133.0, 34.3), (132.3, 34.25), (131.9, 33.9), (130.95, 33.95), (130.9, 34.4), (131.8, 34.75), (132.7, 35.45), (133.3, 35.55), (134.3, 35.6), (135.3, 35.75), (136.0, 35.7), (136.1, 36.2), (136.7, 36.9), (137.3, 37.5), (137.05, 36.8), (137.6, 36.95), (138.5, 37.3), (139.0, 38.0), (139.6, 38.5), (140.0, 39.4), (139.9, 40.5), (140.3, 41.1), (140.7, 40.9)]
KYUSHU = [(130.9, 33.9), (131.7, 33.6), (131.9, 33.0), (131.5, 32.0), (131.1, 31.3), (130.7, 31.1), (130.2, 31.3), (130.2, 32.1), (129.8, 32.7), (129.7, 33.3), (130.4, 33.6)]
SHIKOKU = [(134.5, 34.2), (134.7, 33.8), (134.2, 33.25), (133.5, 33.5), (133.0, 32.75), (132.5, 33.0), (132.1, 33.4), (132.8, 33.9), (133.6, 34.2)]
HOKKAIDO = [(140.0, 41.5), (141.1, 41.8), (140.5, 42.5), (141.8, 42.6), (143.2, 42.0), (144.3, 42.95), (145.5, 43.3), (145.0, 44.2), (143.5, 44.2), (141.9, 45.45), (141.6, 44.3), (141.3, 43.3), (140.4, 43.3), (139.9, 42.6)]
ASIA = [(90, 62), (142, 62), (141, 52), (140.5, 48.5), (138.5, 46.5), (135.5, 44.5), (132, 43.1), (130.7, 42.3), (129.8, 41.5), (127.5, 39.5), (129.4, 37), (129, 35.2), (126.4, 34.5), (126.5, 37.3), (125.2, 38.5), (124.3, 39.9), (122, 40.5), (121.2, 38.9), (121, 40.8), (117.8, 39), (118.8, 37.6), (122.5, 37), (120, 35), (121.8, 31), (119, 25), (90, 22)]
MANCHU = [(121, 53), (127.5, 49.8), (131, 47.7), (134.8, 48.3), (133, 45), (131, 43.5), (130.6, 42.4), (128, 42), (124.3, 40), (121.5, 39.2), (121, 40.8), (119.8, 40.1), (117.5, 42.5), (116, 46.5), (118, 49.5)]
BURNED = [(139.7, 35.7), (139.6, 35.35), (136.9, 35.2), (135.5, 34.7), (135.0, 34.75), (130.55, 31.6), (137.7, 34.75), (140.9, 38.3), (140.7, 40.8), (137.2, 36.7), (136.2, 36.1), (133.9, 34.75), (134.5, 34.05), (133.9, 34.15), (133.5, 33.55), (132.8, 33.75), (130.4, 33.55), (130.7, 32.8), (131.6, 33.2), (138.85, 37.45), (140.5, 36.4), (138.6, 35.75), (136.7, 35.5), (138.4, 35.0), (135.3, 34.1), (134.6, 34.95), (139.9, 36.6), (139.1, 36.4)]


def geo(lon0, lat0, sc):
    return lambda lon, lat: (W / 2 + (lon - lon0) * .79 * sc, 760 - (lat - lat0) * sc)


def worldmap(c, g, sc, jp='#ffd98a', land='#cfe0a0', man=None):
    c.drawRect(BIG, grad((0, 0), (0, H), ['#7fd0e8', '#4aa8d8', '#3a88c8']))
    r = random.Random(2)
    for _ in range(46):
        x, y = r.uniform(-100, W + 100), r.uniform(-100, H + 100)
        c.drawPath(curve([(x, y), (x + 14, y - 7), (x + 28, y), (x + 42, y - 7), (x + 56, y)]), pen(4, '#ffffff', .3))
    for p, cc in ((ASIA, land), (MANCHU, man), (HOKKAIDO, jp), (HONSHU, jp), (SHIKOKU, jp), (KYUSHU, jp)):
        if not cc:
            continue
        q = poly(*[g(*a) for a in p])
        with at(c, 0, 12):
            if p is not MANCHU:
                c.drawPath(q, fill('#1a4a78', .35, 6))
        c.drawPath(q, fill(cc))
        c.drawPath(q, pen(8 if p is not MANCHU else 6))


def flame(c, k, t):
    if k <= .03:
        return
    f = 1 + .1 * sin(t * 17)
    with at(c, 0, 0, k):
        c.drawPath(oval(0, -14, 44), glow(0, -14, 44, '#ff9a3c', .7))
        for z, cc in ((1, '#ff5a2a'), (.62, '#ffd34a')):
            p = curve([(0, -52 * z * f), (13 * z, -26 * z), (19 * z, -8 * z), (10 * z, 5 * z), (-10 * z, 5 * z), (-19 * z, -8 * z), (-9 * z, -24 * z)], True)
            c.drawPath(p, fill(cc))
            if z == 1:
                c.drawPath(p, pen(4))


# ------------------------------------------------------------------ props
def label(c, s, x, y, size=70, color=CREAM, ink=INK, k=1.):
    with at(c, x, y, k):
        text(c, s, 0, 0, size, color, CAPTION, size * .24, ink)


def bombshape(c, k=1.):
    with at(c, 0, 0, k):
        for a in (-1, 1):
            form(c, poly((a * 8, -112), (a * 52, -150), (a * 52, -96), (a * 26, -62)), '#5a6a80', 7)
        form(c, box(-7, -156, 14, 70), '#7a8aa0', 6)
        form(c, curve([(0, -100), (42, -66), (54, 0), (42, 66), (0, 100), (-42, 66), (-54, 0), (-42, -66)], True), '#7f93ac', 8, .4, .4)
        c.drawPath(curve([(-49, -28), (0, -14), (49, -28)]), pen(12, GOLD))
        c.drawPath(curve([(-22, 60), (-32, 20), (-33, -10)]), pen(6, '#ffffff', .6))


def calendar(c, day, nxt, u, T):
    """tear-off calendar; u = how far the old page has flown"""
    def page(n):
        form(c, box(-250, -230, 500, 560, 14), '#fffaf0', 10, .06, .1)
        c.drawPath(box(-245, -225, 490, 130, 10), fill(RED))
        text(c, 'AUGUST', 0, -128, 92, '#ffffff', CAPTION)
        text(c, str(n), 0, 205, 330, '#2a2438', CAPTION)
        text(c, '1945', 0, 300, 76, RED, CAPTION)
    form(c, box(-270, -262, 540, 610, 18), '#b8703a', 10)
    page(nxt)
    if u < 1:
        with at(c, 700 * u * u, 260 * u - 700 * u * (1 - u), 1 - .25 * u, 55 * u):
            page(day)
    for x in (-150, 0, 150):
        c.drawPath(poly((x, -290), (x, -205), close=False), pen(22))
        c.drawPath(poly((x, -290), (x, -205), close=False), pen(10, '#d8d8e8'))


def clock(c, h, m, r=330, color='#fffaf0'):
    form(c, oval(0, 0, r + 34), '#c88a3a', 11)
    form(c, oval(0, 0, r), color, 8, .08, .1)
    for i in range(12):
        g = i * pi / 6
        c.drawPath(poly((sin(g) * r * .84, -cos(g) * r * .84), (sin(g) * r * .94, -cos(g) * r * .94), close=False), pen(16 if i % 3 == 0 else 8))
    for n, x, y in (('12', 0, -r * .58), ('3', r * .66, 26), ('6', 0, r * .77), ('9', -r * .66, 26)):
        text(c, n, x, y, r * .24, '#2a2438', CAPTION)
    for g, l, w in (((h % 12 + m / 60) * pi / 6, .5, 26), (m * pi / 30, .8, 17)):
        c.drawPath(poly((-sin(g) * r * .1, cos(g) * r * .1), (sin(g) * r * l, -cos(g) * r * l), close=False), pen(w))
    c.drawPath(oval(0, 0, 20), fill(RED))
    c.drawPath(oval(0, 0, 20), pen(6))


def letter(c, k=1., seal=RED, rot=0.):
    with at(c, 0, 0, k, rot):
        form(c, box(-30, -20, 60, 40, 3), '#fffaf0', 4, .1, .1)
        c.drawPath(poly((-29, -19), (0, 5), (29, -19), close=False), pen(3.4))
        c.drawPath(oval(0, 5, 7), fill(seal))
        c.drawPath(oval(0, 5, 7), pen(2.6))


def signpost(c, s, color, turn=1.):
    form(c, box(-7, -190, 14, 190, 2), '#a8683a', 5)
    with at(c, 0, -165, 1, 0, max(.05, abs(turn))):
        form(c, box(-55, -26, 110, 46, 6), color, 5)
        text(c, s, 0, 6, 22, '#ffffff', CAPTION, 7)


def shade(c, a=1., pipe=True, color='#2a1830'):
    """an anonymous shadow: peaked cap and coat"""
    p = fill(color, a)
    c.drawPath(curve([(-78, 0), (-74, -78), (-48, -108), (0, -118), (48, -108), (74, -78), (78, 0)], True), p)
    c.drawPath(oval(0, -150, 34, 40), p)
    c.drawPath(curve([(-42, -176), (-52, -196), (-20, -210), (20, -210), (52, -196), (42, -176)], True), p)
    c.drawPath(curve([(-44, -176), (0, -186), (44, -176), (50, -166), (0, -172), (-36, -168)], True), p)
    if pipe:
        c.drawPath(curve([(24, -132), (48, -124), (60, -128)]), pen(7, color, a))
        c.drawPath(box(54, -146, 15, 22, 4), p)


def radio(c, t):
    form(c, curve([(-62, 0), (-62, -70), (-36, -104), (36, -104), (62, -70), (62, 0)], True), '#c87a3a', 5.4)
    c.drawPath(oval(0, -62, 31), fill('#f4dca0'))
    c.drawPath(oval(0, -62, 31), pen(4.4))
    for i in (-18, -9, 0, 9, 18):
        c.drawPath(poly((i, -62 - (31 ** 2 - i * i) ** .5 + 4), (i, -62 + (31 ** 2 - i * i) ** .5 - 4), close=False), pen(3))
    for x in (-34, 34):
        form(c, oval(x, -16, 9), GOLD, 3.4)
    for i in range(3):
        u = (t * 1.1 + i / 3) % 1
        for s in (-1, 1):
            q = skia.Path()
            q.addArc(skia.Rect(-60 - 90 * u, -62 - 60 - 90 * u, 60 + 90 * u, -62 + 60 + 90 * u), 150 if s < 0 else -30, 60)
            c.drawPath(q, pen(5, '#ff8a3a', 1 - u))


def mic(c):
    form(c, box(-26, -10, 52, 11, 4), '#8a90a8', 4.4)
    form(c, box(-4, -96, 8, 88, 2), '#8a90a8', 4)
    form(c, box(-19, -146, 38, 54, 16), '#d8dcea', 5)
    for y in (-132, -120, -108):
        c.drawPath(poly((-13, y), (13, y), close=False), pen(3.4))


def plane_(c, k=1.):
    """aircraft high above, seen from below"""
    with at(c, 0, 0, k):
        form(c, curve([(-190, 6), (-20, -22), (20, -22), (190, 6), (190, 20), (20, 16), (-20, 16), (-190, 20)], True), '#dfe8f4', 6)
        form(c, curve([(0, -98), (14, -76), (15, 60), (6, 112), (-6, 112), (-15, 60), (-14, -76)], True), '#eef4fb', 6)
        form(c, curve([(-58, 98), (0, 82), (58, 98), (58, 108), (0, 104), (-58, 108)], True), '#dfe8f4', 5)
        for x in (-116, -62, 62, 116):
            form(c, box(x - 8, -26, 16, 34, 6), '#c0ccdc', 4.4)


def cloud2(c, x, y, k, a=1., color='#ffffff'):
    for dx, dy, r in ((-90, 10, 52), (-30, -18, 72), (46, -8, 62), (104, 14, 44), (0, 24, 60)):
        c.drawPath(oval(x + dx * k, y + dy * k, r * k), fill(color, a))


def hills(c, y, color, seed=1, h=150):
    r = random.Random(seed)
    pts = [(-420, y + 60)] + [(-420 + i * 190, y - r.uniform(.25, 1) * h) for i in range(11)] + [(W + 420, y + 60)]
    p = curve(pts)
    p.lineTo(W + 420, H + 500)
    p.lineTo(-420, H + 500)
    p.close()
    c.drawPath(p, fill(color))
    c.drawPath(curve(pts), pen(8))


def town(c, y, seed=3, colors=('#e8a86a', '#d88a6a', '#c8b078', '#a8b890'), n=17):
    r = random.Random(seed)
    for i in range(n):
        x, w_, h_ = -160 + i * 84 + r.uniform(-14, 14), r.uniform(64, 98), r.uniform(48, 108)
        form(c, box(x, y - h_, w_, h_ + 60), r.choice(colors), 6)
        form(c, curve([(x - 20, y - h_ + 6), (x + 8, y - h_ - 14), (x + w_ / 2, y - h_ - 36), (x + w_ - 8, y - h_ - 14), (x + w_ + 20, y - h_ + 6)], True), '#5a6a90', 6)
        for j in range(2):
            c.drawPath(box(x + 12 + j * (w_ / 2 - 6), y - h_ + 22, 18, 20), fill('#fff0b0'))


def mushroom(c, x, y, k, t):
    """far away, seen as a sign on the horizon"""
    if k <= .02:
        return
    c.drawPath(oval(x, y - 330 * k, 560 * k), glow(x, y - 330 * k, 560 * k, '#ffcf80', .75))
    with at(c, x, y, k):
        form(c, curve([(-70, 20), (-44, -90), (-38, -230), (-62, -330), (62, -330), (38, -230), (44, -90), (70, 20)], True), '#f0b080', 7)
        for i, (dx, dy, r) in enumerate(((-150, -350, 82), (150, -350, 82), (-88, -420, 104), (88, -420, 104), (0, -460, 122), (0, -350, 104))):
            rr = r * (1 + .025 * sin(t * 4 + i))
            c.drawPath(oval(dx, dy, rr + 5), fill(INK))
        for i, (dx, dy, r) in enumerate(((-150, -350, 82), (150, -350, 82), (-88, -420, 104), (88, -420, 104), (0, -460, 122), (0, -350, 104))):
            rr = r * (1 + .025 * sin(t * 4 + i))
            c.drawPath(oval(dx, dy, rr - 2), grad((dx, dy - r), (dx, dy + r), ['#fff0d0', '#ffc890', '#e88a6a']))
        form(c, curve([(-110, 8), (-60, -26), (0, -34), (60, -26), (110, 8), (0, 26)], True), '#e8a080', 6)


# ------------------------------------------------------------------ the scenes
def s_bomb(c, t, T, d, w):
    with flat2(c, t, d, 1, 1.12, -2, 2):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#5ab8f0', '#a8e0f8', '#fff0c8']))
        for i, (x, y, k) in enumerate(((180, 330, 1.1), (900, 520, 1.3), (240, 1020, 1.5), (860, 1180, 1.2))):
            cloud2(c, x + t * 26 * (1 if i % 2 else -1), y - t * 60, k, .92)
        k = back(t, 0, .3)
        rays(c, W / 2, 740, 200, 1200, 18, T, a=.55)
        with at(c, W / 2, 740 + 14 * sin(t * 3), 2.7 * k, 12 * sin(t * 2.4)):
            bombshape(c)
        q = back(t, w('What') + .15, w('What') + .4)
        for x, y, s, g in ((190, 640, 300, -14), (900, 760, 360, 12)):
            with at(c, x, y, max(0.01, q), g + 4 * sin(t * 5)):
                text(c, '?', 0, 0, s, GOLD, CAPTION, 44)


def s_flag(c, t, T, d, w):
    with flat2(c, t, d, 1.0, 1.1, 2, -1):
        g = geo(137.4, 37.9, 76)
        worldmap(c, g, 76)
        k = back(t, w('surrender') - .15, w('surrender') + .15)
        x, y = g(138.2, 36.3)
        if k > .02:
            with at(c, x, y, 2.6 * k, -6 + 3 * sin(t * 5)):
                c.drawPath(poly((0, 0), (0, -190), close=False), pen(16))
                c.drawPath(poly((0, 0), (0, -190), close=False), pen(8, '#c88a50'))
                f = [(0, -186)] + [(i * 26, -186 + 7 * sin(t * 8 - i)) for i in range(1, 6)] + [(i * 26, -106 + 7 * sin(t * 8 - i)) for i in range(5, 0, -1)] + [(0, -106)]
                form(c, poly(*f), '#ffffff', 5, .12, 0)
        q = back(t, w("didn't") - .05, w("didn't") + .15)
        label(c, "DIDN'T?", 330, 300, 130, RED, INK, max(.01, q))


def s_aug6(c, t, T, d, w):
    with flat2(c, t, d, .94, 1.04, -2, 1):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#8fd8f8', '#ffe8b0', '#ffc890']))
        c.drawPath(oval(W / 2, 760, 800), glow(W / 2, 760, 800, '#ffffff', .6))
        cloud2(c, 170 + t * 14, 300, 1.1, .9)
        cloud2(c, 930 - t * 14, 1130, 1.1, .9)
        hills(c, 1420, '#9ac888', 4, 170)
        town(c, 1560, 7)
        with at(c, W / 2, 720 - 900 * (1 - back(t, 0, .3)), 1.15, 2 * sin(t * 3)):
            calendar(c, 5, 6, ramp(t, w('sixth') - .22, w('sixth') + .2), T)


def s_hiro(c, t, T, d, w):
    b = w('destroys')
    with flat2(c, t, d, 1.0, 1.1, 0, 0):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#4a9ae0', '#a8dcf4', '#ffe0a8']))
        k = ramp(t, b, d + .2)
        if t > b:
            c.drawRect(BIG, fill('#ff9a5a', .42 * ramp(t, b, b + .5)))
        cloud2(c, 200, 420, 1.1, .8)
        hills(c, 1130, '#8ab0c8', 9, 160)
        mushroom(c, 560, 1120, 1.45 * k, t)
        hills(c, 1260, '#7ab07a', 5, 120)
        if t < b:
            with at(c, lerp(250, 640, t / b), lerp(560, 430, t / b), .8, 62):
                plane_(c)
        town(c, 1420, 11)
        c.drawRect(skia.Rect(-400, 1440, W + 400, H + 500), grad((0, 1440), (0, H), ['#8ad0e8', '#4a98c8']))
        for i in range(12):
            c.drawPath(poly((60 + i * 90, 1500 + (i * 71) % 330), (150 + i * 90, 1500 + (i * 71) % 330), close=False), pen(5, '#ffffff', .5))
    if b < t < b + .35:
        c.drawPaint(fill('#fffbe8', 1 - (t - b) / .35))


def s_days(c, t, T, d, w):
    n = (t / d) * 3
    a, b, e = w('three') - .1, w('days'), w('later') + .05
    day = 6 + (t > a) + (t > b) + (t > e)
    u = max(ramp(t, a, a + .24) if day == 7 else 0, ramp(t, b, b + .24) if day == 8 else 0, ramp(t, e, e + .24) if day == 9 else 0) if day > 6 else 1
    q = (n % 1)
    night = max(0, sin(q * 2 * pi - pi / 2))
    with flat2(c, t, d, 1.0, 1.08, 1, -2):
        c.drawRect(BIG, grad((0, 0), (0, H), [mix('#6ac0f0', '#4a58b8', night), mix('#ffe0a0', '#a890d8', night)]))
        for i, cc in ((0, '#ffd34a'), (.5, '#fff6dc')):
            g = pi + ((n + i) % 1) * 2 * pi
            x, y = W / 2 + cos(g) * 560, 1150 + sin(g) * 960
            c.drawPath(oval(x, y, 210), glow(x, y, 210, cc, .8))
            c.drawPath(oval(x, y, 80), fill(cc))
            c.drawPath(oval(x, y, 80), pen(8))
        hills(c, 1450, '#8ab88a', 8, 130)
        town(c, 1590, 5)
        with at(c, W / 2, 770, 1.05, -2):
            calendar(c, day - 1, day, u, T)


def s_argue(c, t, T, d, w):
    cam = path(t, (0, (-.7, 1.45, .75, 8, -3, 2, 1350)), (d, (.35, 1.35, 1.25, -4, -2, -1, 1400)))
    s = Scene(cam)
    room(s, 'war')
    a = w('arguing')
    halo(s, 0, 5.8, r=230)
    who = (('min', -1.02, 5.2, .9), ('gen', -.36, 5.5, 1.), ('gen2', .36, 5.5, -1.), ('dip', 1.02, 5.2, -.9))
    for i, (p, x, z, l) in enumerate(who):
        up = abs(sin(t * 6 + i * 1.7))
        say = (sin(t * 4.2 + i * 2) > -.2)
        s.actor(x, .1, z, lambda c, p=p, i=i, l=l, up=up, say=say: actor(c, p, T + i, legs=False, lean=5 * l * sin(t * 5 + i), hl=(-44, -96 - 44 * up) if i % 2 else (-20, -84), hr=(20, -84) if i % 2 else (46, -96 - 46 * up), el=1, er=1 if not i % 2 else -1, open_hand=(4, 0) if i % 2 else (0, 1), eyes='wide' if i % 2 else 'sly', look=(l * .8, 0), brow=1.6, talk=mouth(T + i * .7) if say else 0, mouth='grit', tint='#ff8a6a', tk=.28 * ramp(t, 0, a)))
    s.actor(0, 0, 4.75, lambda c: table_front(c, 160))
    for x, g in ((-.8, -8), (-.1, 6), (.65, -4)):
        s.actor(x, .97 + .03 * abs(sin(t * 12 + x)), 4.7, lambda c, g=g: letter(c, .75, '#5a86c8', g))
    s.draw(c, 3.8, 3)
    bright(c)


def s_why(c, t, T, d, w):
    k = back(t, 0, .22)
    s = Scene(med(t, d, -1, .25))
    room(s, 'war')
    halo(s, 0)
    s.actor(0, 0, 5, lambda c: actor(c, 'min', t, hl=lerp((-34, -64), (-78, -116), k), hr=lerp((34, -64), (78, -116), k), el=1, er=-1, open_hand=(4, 4), eyes='wide', mouth='small', pupil=.3, brow=1.4, headrot=7 * sin(t * 4)), shadow=1.2)
    s.draw(c, 3.2, 3.4)
    bright(c)
    for x, y, z, g in ((190, 560, 300, -16), (900, 520, 340, 14), (540, 330, 230, 0)):
        with at(c, x, y, max(.01, k), g + 5 * sin(t * 6 + x)):
            text(c, '?', 0, 0, z, GOLD, CAPTION, 40)


def s_burn(c, t, T, d, w):
    with flat2(c, t, d, 1.02, 1.12, -2, 1):
        g = geo(137.4, 37.9, 76)
        worldmap(c, g, 76)
        for i, p in enumerate(sorted(BURNED, key=lambda q: (q[0] * 7.3 + q[1] * 3.1) % 1)):
            a = .1 + i * (w('burned') - .1) / len(BURNED)
            with at(c, *g(*p)):
                flame(c, 1.12 * back(t, a, a + .2), t + i)
        n = int(clamp((t - .1) / (w('burned') - .1)) * 60)
        label(c, 'CITIES BURNED', 330, 250, 66, CREAM)
        label(c, 'DOZENS', 330, 370, 124, '#ff8a3a')


def s_hope(c, t, T, d, w):
    k = back(t, w('secret') - .1, w('secret') + .25)
    s = Scene(med(t, d, 1, .1))
    room(s, 'war')
    halo(s, 0)
    h = lerp((24, -92), (46, -150), k)
    s.actor(0, 0, 5, lambda c: actor(c, 'min', t, hl=(-40, -72), hr=h, el=1, er=1, eyes='sly' if t < w('hope') else 'closed', look=(.9 * sin(t * 5), 0) if t < w('secret') else (.7, -.6), mouth='smile', brow=.4,
                                     held=lambda c: (c.drawPath(oval(h[0], h[1] - 16, 80), glow(h[0], h[1] - 16, 80, '#ffe07a', .95 * k)), c.translate(h[0], h[1] - 16), letter(c, 1.05, RED, -8 + 4 * sin(t * 4)), c.translate(-h[0], -h[1] + 16))), shadow=1.2)
    s.draw(c, 3.2, 3.4)
    bright(c)
    x, y, _ = s.cam.see(.46, 1.66, 5)
    for i, (dx, dy) in enumerate(((-130, -90), (120, -120), (140, 60))):
        star(c, x + dx, y + dy, 2.2 * abs(sin(t * 4 + i)) * clamp(k))


def s_stalin(c, t, T, d, w):
    k = back(t, 0, .25)
    s = Scene(med(t, d, -1, .1))
    room(s, 'moscow', '#d8906a')
    s.actor(0, 1.3, 6, lambda c: c.drawPath(oval(0, 0, 260), glow(0, 0, 260, '#ffb060', .85)))
    s.actor(0, .78, 5.1, lambda c: with_scale(c, .76 + .06 * k, lambda c: shade(c)))
    s.actor(0, 0, 4.8, lambda c: table_front(c, 125, '#a8522e'))
    s.actor(0, 1.0, 4.72, lambda c: (form(c, box(-62, -20, 124, 36, 4), GOLD, 5), text(c, 'STALIN', 0, 8, 28, '#5a1420', CAPTION)))
    u = (t * .6) % 1
    for i in range(3):
        q = (t * .7 + i / 3) % 1
        s.actor(.62 + .08 * sin(q * 6), 1.75 + q * .6, 5.05, lambda c, q=q: c.drawPath(oval(0, 0, 8 + 14 * q), fill('#ffffff', .7 * (1 - q))), size=.3)
    s.draw(c, 3.2, 3)
    bright(c, '#fff4e4', '#ecccd4')


def with_scale(c, k, fn):
    with at(c, 0, 0, k):
        fn(c)


def field(c, cam, T, top='day'):
    sky(c, cam, top, T)


@functools.lru_cache(None)
def grass():
    w, h = 1200, 2000

    def fn(c):
        c.drawPaint(fill('#a8cc70'))
        r = random.Random(3)
        for _ in range(500):
            x, y = r.uniform(0, w), r.uniform(0, h)
            c.drawPath(curve([(x, y), (x + 3, y - 14), (x + 9, y - 20)]), pen(4, r.choice(['#7aa850', '#c8e08a', '#8ab85a'])))
        c.drawPath(poly((w * .4, 0), (w * .6, 0), (w * .66, h), (w * .34, h)), fill('#e8cc90'))
    return paint(w, h, fn, .12)


def outside(s):
    s.plane(grass(), (-9, 0, 24), (1, 0, 0), (0, 0, -1), 18, 27, 0)
    for x, z, r in ((-6, 23, 3.4), (0, 24, 2.6), (6, 23, 3.8)):
        s.actor(x, -.3, z, lambda c, r=r: form(c, curve([(-r * 130, 30), (-r * 60, -r * 55), (0, -r * 80), (r * 70, -r * 50), (r * 130, 30)], True), '#8ac0a0', 14), .5)


def s_neutral(c, t, T, d, w):
    cam = med(t, d, 1, 0, 0)
    field(c, cam, T)
    s = Scene(cam)
    outside(s)
    n = back(t, w('neutral') - .12, w('neutral') + .15)
    s.actor(-.56, 0, 5, lambda c: actor(c, 'sov', t, hl=(14, -84), hr=(-14, -78), el=1, er=-1, eyes='sly' if t < w('neutral') else 'closed', mouth='flat', headrot=4 * sin(t * 2.4), blink=blink(t, .5)), shadow=1.2)
    s.actor(.56, 0, 5.05, lambda c: with_scale(c, max(.02, n), lambda c: signpost(c, 'NEUTRAL', '#4fa87a')), shadow=.8)
    s.draw(c, 3.2, 3)
    bright(c)


def s_ask(c, t, T, d, w):
    cam = path(t, (0, (-.45, 1.2, 1.1, 5, -1, 1.5, 1450)), (d, (.25, 1.1, 1.5, -3, 0, -1, 1450)))
    s = Scene(cam)
    room(s, 'moscow', '#d8906a')
    halo(s, -.5, 5.6)
    a = back(t, w('asking') - .15, w('asking') + .2)
    h = lerp((30, -78), (64, -112), a)
    s.actor(-.62, 0, 5, lambda c: actor(c, 'dip', t, hl=(-32, -70), hr=h, el=1, er=1, lean=12 * a, eyes='wide', look=(.9, 0), mouth='smile', talk=mouth(t, .7), pupil=.5, brow=1, held=lambda c: (c.translate(h[0] + 12, h[1] - 14), letter(c, .9, RED, 6), c.translate(-h[0] - 12, -h[1] + 14))), shadow=1.1)
    s.actor(.72, 0, 5.1, lambda c: actor(c, 'sov', t + 1, hl=(-16, -84), hr=(16, -78), el=1, er=-1, eyes='sly', look=(-.8, 0), mouth='flat', headrot=-3), shadow=1.1)
    s.draw(c, 3.5, 3)
    bright(c, '#fffaf0', '#eed2d8')


def dove(c, t):
    f = sin(t * 13)
    form(c, curve([(-6, -4), (-32, -34 - 26 * f), (-58, -30 - 40 * f), (-34, 0)], True), '#e8f0fa', 4)
    form(c, curve([(46, -8), (30, -20), (8, -14), (-26, -2), (-60, -8), (-46, 6), (-20, 16), (16, 14), (38, 2)], True), '#ffffff', 4.6)
    form(c, curve([(6, -6), (-16, -38 - 28 * f), (-40, -46 - 44 * f), (-20, 0)], True), '#ffffff', 4)
    c.drawPath(oval(34, -10, 2.8), fill(INK))
    c.drawPath(curve([(46, -6), (58, 0), (66, 6)]), pen(3.4, '#4fa87a'))
    for x in (55, 62):
        c.drawPath(oval(x, 6, 5, 3), fill('#6ac088'))


def s_peace(c, t, T, d, w):
    with flat2(c, t, d, 1, 1.1, 1.5, -1.5):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#6ac8f0', '#c0ecf8', '#fff4d0']))
        rays(c, W / 2, 780, 100, 1500, 20, T * .6, '#fff6c0', .8)
        cloud2(c, 180, 350, 1.2, .9)
        cloud2(c, 930, 1250, 1.3, .9)
        k = back(t, 0, .3)
        with at(c, W / 2, 860, 1.0 * k, -3 + 2 * sin(t * 3)):
            form(c, box(-290, -300, 580, 640, 16), '#fffaf0', 10, .08, .1)
            text(c, 'PEACE', 0, -150, 132, '#3f9a7a', CAPTION)
            text(c, 'TERMS', 0, -48, 80, '#2a2438', CAPTION)
            for i in range(4):
                u = clamp((t - .15 - i * .16) / .3)
                if u > 0:
                    c.drawPath(poly((-220, 40 + i * 58), (-220 + 440 * u * (1 if i < 3 else .55), 40 + i * 58), close=False), pen(13, '#b8b0c0'))
            star5(c, 190, 268, 44, GOLD, 6)
        with at(c, lerp(150, 770, t / d), 400 - 80 * sin(t * 2), 3.1, -10):
            dove(c, t)


def s_midnight(c, t, T, d, w):
    m = w('midnight')
    with flat2(c, t, d, .95, 1.14, 3, -2):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#2f3a9a', '#5a62c8', '#a084d8']))
        r = random.Random(4)
        for i in range(70):
            c.drawPath(oval(r.uniform(-100, W + 100), r.uniform(-100, 1500), r.uniform(2, 6)), fill('#ffffff', .5 + .5 * abs(sin(t * 3 + i))))
        c.drawPath(oval(880, 300, 260), glow(880, 300, 260, '#fff0c0', .8))
        c.drawPath(oval(880, 300, 92), fill('#fff6dc'))
        hills(c, 1480, '#6a78b8', 6, 140)
        mm = lerp(52, 61, clamp(t / (m + .2)))
        with at(c, W / 2, 780, 1.1 + .06 * back(t, m, m + .2) * (1 - ramp(t, m + .2, m + .5)), 2.5 * sin(t * 40) * (m < t < m + .4)):
            clock(c, 11 if mm < 60 else 12, mm % 60 if mm >= 60 else mm)


def s_died(c, t, T, d, w):
    a = w('hope')
    x = w('died')
    s = Scene(med(t, d, -1, .1))
    room(s, 'war')
    halo(s, 0, a=.75 * (1 - .5 * ramp(t, x - .1, x + .2)))
    k = ramp(t, x - .1, x + .35)
    h = lerp((46, -140), (36, -66), k)
    s.actor(0, 0, 5, lambda c: actor(c, 'min', t, hl=(-36, -68), hr=h, el=1, er=1 if k < .5 else -1, lean=3 * k, headrot=12 * k, eyes='wide', look=(.7 * (1 - k), .9 * k - .3), mouth='small' if t < x else 'open', pupil=.3, brow=1.5, sweat=2 * (t > a), tint='#8ab0e8', tk=.35 * k), shadow=1.2)
    for i, sd in enumerate((-1, 1)):            # the letter tears and falls
        u = clamp((t - a) / .8)
        yy = 1.62 - (1.0 * clamp((t - x) / .7) ** 2 if t > x else 0)
        s.actor(.46 + sd * .16 * ramp(t, a, a + .25), yy, 4.9, lambda c, sd=sd: (c.rotate(sd * (18 * u + 60 * k)), c.clipRect(skia.Rect(-40, -30, 1, 30) if sd < 0 else skia.Rect(-1, -30, 40, 30)), letter(c, 1.05, '#8a8a98' if t > x else RED)), size=.5)
    s.draw(c, 3.2, 3.4)
    bright(c, '#f4f4ff' if t > x else '#fffaf0', '#ccd0f0')


def s_march(c, t, T, d, w):
    cam = path(t, (0, (-1.0, 1.9, .3, 9, -6, 2, 1350)), (d, (.4, 2.2, .4, -3, -8, -1, 1350)))
    field(c, cam, T)
    s = Scene(cam)
    outside(s)
    for r in range(7):
        for q in range(4 if r else 3):
            z = 5 + r * 1.25 - t * .5
            x = (q - (1.5 if r else 1)) * .95 + (.0 if r % 2 else .12)
            s.actor(x, 0, z, lambda c, r=r, q=q: actor(c, 'sov', T, walk=t * 9 + (r + q) % 2 * pi, hl=(-32, -70 - 14 * sin(t * 9 + q)), hr=(30, -76 + 14 * sin(t * 9 + q)), el=1, er=-1, eyes='sly', mouth='flat', brow=1), shadow=.7 if r < 3 else 0)
    for x, z in ((-2.0, 7), (2.1, 8.5)):
        s.actor(x, 0, z, lambda c: (form(c, box(-4, -330, 8, 330), '#a8683a', 4), form(c, poly(*[(4 + i * 22, -326 + 7 * sin(t * 7 - i)) for i in range(7)], *[(4 + i * 22, -240 + 7 * sin(t * 7 - i)) for i in range(6, -1, -1)]), RED, 5), star5(c, 62, -284, 22, GOLD, 3)))
    s.draw(c, 4, 2.4)
    bright(c)
    k = back(t, w('million') - .1, w('million') + .15)
    if k > .02:
        label(c, '1,000,000+', W / 2, 330, 150, GOLD, INK, k)


def arrow(c, a, b, k, w=54, color=RED):
    if k <= .03:
        return
    b = lerp(a, b, k)
    g = math.atan2(b[1] - a[1], b[0] - a[0])
    n, f = (-sin(g), cos(g)), (cos(g), sin(g))
    q = (b[0] - f[0] * w * 1.3, b[1] - f[1] * w * 1.3)
    form(c, poly((a[0] + n[0] * w * .3, a[1] + n[1] * w * .3), (q[0] + n[0] * w * .5, q[1] + n[1] * w * .5), (q[0] + n[0] * w * 1.1, q[1] + n[1] * w * 1.1), b, (q[0] - n[0] * w * 1.1, q[1] - n[1] * w * 1.1), (q[0] - n[0] * w * .5, q[1] - n[1] * w * .5), (a[0] - n[0] * w * .3, a[1] - n[1] * w * .3)), color, 9, .15, .2)


def s_manchuria(c, t, T, d, w):
    a = w('stormed')
    m = w('Manchuria')
    with flat2(c, t, d, 1, 1.14, -2, 2, 470, 700):
        g = geo(128.2, 43.6, 54)
        u = ramp(t, m - .1, m + .6)
        worldmap(c, g, 54, man=mix('#ffe08a', '#ff8a6a', u))
        for i, (p, q) in enumerate((((112.8, 46.2), (123.2, 44.6)), ((125, 53.6), (125, 46.8)), ((137.4, 46.0), (128.6, 44.6)))):
            arrow(c, g(*p), g(*q), back(t, a - .05 + i * .1, a + .35 + i * .1))
        label(c, 'MANCHURIA', *g(125.6, 42.6), 58, CREAM)
        label(c, 'SOVIET UNION', *g(133.2, 53.2), 56, '#ffb0a0')
        label(c, 'JAPAN', *g(135.6, 39.2), 46, CREAM)


def s_nomed(c, t, T, d, w):
    k = back(t, w('mediator') - .1, w('mediator') + .12)
    s = Scene(med(t, d, 1, 0, 0, 1.0))
    room(s, 'moscow', '#d8906a')
    halo(s, 0, 5.8)

    def chair(c):
        form(c, box(-46, -190, 92, 130, 14), RED, 6)
        for x in (-40, 28):
            form(c, box(x, -64, 13, 64, 2), '#a8683a', 5)
        form(c, box(-54, -84, 108, 24, 8), '#f06a5a', 6)
    s.actor(.5, 0, 5, lambda c: with_scale(c, .82, chair), shadow=.8)
    s.actor(-.62, 0, 5, lambda c: actor(c, 'dip', t, hl=(-34, -66), hr=(40, -100), el=1, er=1, open_hand=(0, 4), eyes='wide', look=(.9, 0), mouth='small', brow=1.4, pupil=.35, sweat=2), shadow=1.1)
    s.draw(c, 3.2, 3)
    bright(c, '#fffaf0', '#eed2d8')
    if k > .02:
        x, y, _ = s.cam.see(.5, 1.0, 5)
        for q in (-1, 1):
            for ww, cc in ((70, INK), (44, '#ff3a3a')):
                c.drawPath(poly((x - 165 * q * k, y - 185 * k), (x + 165 * q * k, y + 185 * k), close=False), pen(ww, cc))


def s_enemy(c, t, T, d, w):
    e = w('enemy')
    cam = med(t, d, -1, 0, 0)
    field(c, cam, T, 'sunset')
    s = Scene(cam)
    outside(s)
    halo(s, -.56, 5.5, '#ffb080', .8)
    u = clamp((t - e + .25) / .3)
    k = ramp(t, e - .2, e + .1)
    s.actor(-.56, 0, 5, lambda c: actor(c, 'sov', t, hl=lerp((14, -84), (-44, -78), k), hr=lerp((-14, -78), (54, -106), k), el=1, er=-1 if k < .5 else 1, lean=5 * k, eyes='sly', look=(.4, 0), mouth='flat' if t < e else 'grit', brow=2 * k), shadow=1.2)
    s.actor(.56, 0, 5.05, lambda c: signpost(c, 'NEUTRAL' if u < .5 else 'ENEMY', '#4fa87a' if u < .5 else '#e02f2f', cos(pi * u)), shadow=.8)
    s.draw(c, 3.2, 3)
    bright(c, '#fff4e4', '#e8c8dc')


def s_second(c, t, T, d, w):
    with flat2(c, t, d, 1, 1.1, -3, 2):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#3a90e0', '#8ad0f4', '#e4f6fc']))
        for i, (x, y, k) in enumerate(((160, 380, 1.3), (930, 620, 1.1), (300, 1180, 1.7), (820, 1330, 1.8), (520, 1560, 2))):
            cloud2(c, x - t * (50 + 20 * i), y + t * 40, k, .92)
        with at(c, lerp(330, 640, t / d), lerp(800, 640, t / d), 2.0, 38 + 2 * sin(t * 2)):
            plane_(c)
        k = back(t, 0, .25)
        with at(c, 830, 330, .5 * k):
            mm = lerp(-5, 2, clamp(t / d))
            clock(c, 10 if mm < 0 else 11, mm % 60)
        q = back(t, w('second') - .1, w('second') + .15)
        if q > .02:
            label(c, '2', 270, 420, 330, RED, INK, q)


def lantern(c, k=1.):
    with at(c, 0, 0, k):
        c.drawPath(oval(0, -26, 74), glow(0, -26, 74, '#ffc860', .85))
        form(c, box(-22, -52, 44, 52, 5), '#ffe4a0', 4.4, .1, .3)
        for y in (-52, -6):
            form(c, box(-26, y, 52, 8, 2), '#b8703a', 3.6)


def s_nagasaki(c, t, T, d, w):
    b = w('hit')
    with flat2(c, t, d, 1.0, 1.08, 1, 0):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#7a78c8', '#f0a888', '#ffe0a0']))
        k = ramp(t, b - .1, b + .75)
        hills(c, 1100, '#8a9ac0', 13, 230)
        mushroom(c, 540, 1090, 1.35 * k, t)
        hills(c, 1220, '#7aa890', 21, 210)
        town(c, 1350, 17)
        c.drawRect(skia.Rect(-400, 1370, W + 400, H + 500), grad((0, 1370), (0, H), ['#f0b890', '#5a80b8']))
        for i in range(9):          # paper lanterns on the water, for the people of the city
            u = ramp(t, b + .2 + i * .05, b + .7 + i * .05)
            if u > 0:
                x, y = 70 + i * 122, 1560 + (i * 83) % 230
                with at(c, x + 6 * sin(t * 2 + i), y + 5 * sin(t * 3 + i), 1.35 * u):
                    lantern(c)
    if b < t < b + .3:
        c.drawPaint(fill('#fffbe8', .95 * (1 - (t - b) / .3)))


def s_six(c, t, T, d, w):
    q = clamp((t - .05) / max(.1, d - .35)) * 6
    day = 9 + min(6, int(math.ceil(q)))
    u = 1 if day == 9 or q >= 6 else (q % 1) or 1
    with flat2(c, t, d, 1, 1.08, -2, 2):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#ffd890', '#ffb8a0', '#c8a0e0']))
        c.drawPath(oval(W / 2, 770, 800), glow(W / 2, 770, 800, '#ffffff', .6))
        cloud2(c, 180 + t * 20, 260, 1.2, .8)
        cloud2(c, 910 - t * 20, 1300, 1.3, .8)
        with at(c, W / 2, 770, 1.12, 2 * sin(t * 4)):
            calendar(c, day - 1, day, u, T)


def s_surrender(c, t, T, d, w):
    a = w('surrender')
    k = ramp(t, a - .1, a + .5)
    cam = path(t, (0, (-.5, 1.3, 1.0, 6, -2, 2, 1420)), (d, (.2, 1.2, 1.5, -2, -2, -1, 1420)))
    s = Scene(cam)
    room(s, 'home', '#d8b070')
    halo(s, 0, 5.8, r=200)
    for i, (p, x, z) in enumerate((('pa', -.84, 5.1), ('ma', .84, 5.1))):
        g = 1 if x < 0 else -1
        s.actor(x, 0, z, lambda c, p=p, g=g, i=i: actor(c, p, t + i, hl=(-20, -72), hr=(20, -72), el=1, er=-1, lean=9 * g * k, headrot=15 * g * k, eyes='wide' if k < .4 else 'closed', look=(g * .9, .2), mouth='small', brow=.6), shadow=1.1)
    s.actor(0, 0, 5.2, lambda c: table_front(c, 52, '#a8683a'))
    s.actor(0, .95, 5.15, lambda c: with_scale(c, .62, lambda c: radio(c, t)))
    s.draw(c, 3.6, 3)
    bright(c)


def s_speech(c, t, T, d, w):
    s = Scene(med(t, d, -1, .1, .1))
    room(s, 'home', '#d8b070')
    s.actor(-.1, 0, 5.6, lambda c: (form(c, box(-122, -262, 244, 262, 4), '#b88a50', 6), c.drawPath(box(-110, -250, 220, 240), grad((0, -250), (0, 0), ['#fff6d8', '#ffe0a0'])), c.save(), c.clipPath(box(-110, -250, 220, 240)), who_shadow(c, t), c.restore(), [c.drawPath(poly((x, -250), (x, -10), close=False), pen(5, '#a87a44')) for x in (-55, 0, 55)], [c.drawPath(poly((-110, y), (110, y), close=False), pen(5, '#a87a44')) for y in (-190, -130, -70)]), sharp=True, shadow=1.4)
    s.actor(.5, 0, 4.7, lambda c: with_scale(c, 1.1, mic), shadow=.5)
    for i in range(3):
        u = (t * 1.2 + i / 3) % 1
        s.actor(.5, 1.32, 4.65, lambda c, u=u: c.drawPath(oval(0, 0, 26 + 80 * u), pen(5, '#ff8a3a', .9 * (1 - u))), size=1.2)
    s.draw(c, 3.2, 3)
    bright(c)


def who_shadow(c, t):
    """plain shadow behind paper: no face, no likeness"""
    p = fill('#7a5a68', .8)
    b = 1.5 * sin(t * 3)
    c.drawPath(curve([(-64, 0), (-58, -76), (-34, -104 + b), (0, -110 + b), (34, -104 + b), (58, -76), (64, 0)], True), p)
    c.drawPath(oval(0, -142 + b, 28, 34), p)
    c.drawPath(box(-22, -96, 44, 62, 3), fill('#fff6e0', .9))


def s_cruel(c, t, T, d, w):
    b = w('bomb')
    with flat2(c, t, d, 1, 1.1, 2, -1):
        c.drawRect(BIG, grad((0, 0), (0, H), ['#f8c878', '#f0a070', '#c87a88']))
        k = back(t, 0, .3)
        with at(c, W / 2, 790, k, -2 + 1.5 * sin(t * 3)):
            form(c, box(-370, -410, 740, 860, 10), '#fff6dc', 10, .1, .1)
            for y in (-440, 420):
                form(c, box(-410, y, 820, 62, 28), '#b8703a', 9)
            for x in (-280, -190, 190, 280):
                for i in range(7):
                    u = clamp((t - .1 - i * .06) / .15)
                    if u > 0:
                        c.drawPath(poly((x - 20, -320 + i * 104), (x + 20 * u, -320 + i * 104), close=False), pen(12, '#5a4a58'))
                        c.drawPath(curve([(x + 14, -316 + i * 104), (x - 4, -296 + i * 104), (x - 16, -272 + i * 104)]), pen(9, '#5a4a58'))
                        c.drawPath(curve([(x + 2, -298 + i * 104), (x + 18, -272 + i * 104)]), pen(8, '#5a4a58'))
            q = back(t, w('cruel') - .1, w('cruel') + .2)
            if q > .02:
                c.drawPath(oval(0, 10, 210 * q), pen(16, RED))
                with at(c, 0, 26, 1.28 * q, 8 * sin(t * 4)):
                    bombshape(c)


def s_hist(c, t, T, d, w):
    s = Scene(med(t, d, 1))
    room(s, 'lib')
    halo(s, 0, a=.6)
    k = back(t, w('historians') - .15, w('historians') + .15)
    s.actor(0, 0, 5, lambda c: actor(c, 'his', t, hl=(-26, -86), hr=lerp((26, -80), (52, -146), k), el=1, er=1, open_hand=(0, 1), eyes='wide', pupil=.5, mouth='smile', talk=mouth(t, .8), brow=.8, blink=blink(t, .6),
                                     held=lambda c: (specs(c, sin(t * 2.6) * 1.2), c.translate(-24, -90), form(c, poly((-30, -20), (0, -13), (30, -20), (30, 18), (0, 25), (-30, 18)), '#4fa8c8', 4.4), c.drawPath(poly((0, -13), (0, 25), close=False), pen(3.4)), c.translate(24, 90))), shadow=1.2)
    s.draw(c, 3.2, 3.2)
    bright(c)


def s_shock(c, t, T, d, w):
    a = w('Stalin')
    k = ramp(t, w('shock') - .15, a + .1)
    s = Scene(med(t, d, -1, 0))
    room(s, 'war')
    s.actor(.0, .1, 7.6, lambda c: with_scale(c, lerp(.5, 2.0, k), lambda c: shade(c, .8 * clamp(k * 3), color='#5a2048')), sharp=True)
    halo(s, 0, 5.4, '#ffd8a0', .55, 120)
    q = back(t, w('shock') - .05, w('shock') + .15)
    s.actor(0, 0, 5, lambda c: actor(c, 'min', t, hl=lerp((-34, -66), (-78, -130), q), hr=lerp((34, -66), (78, -130), q), el=1, er=-1, open_hand=(4, 4), eyes='wide', look=(.6 * sin(t * 3), -.7), pupil=.22, mouth='small' if q < .5 else 'open', brow=1.6, sweat=3 * (q > .5), lean=2 * sin(t * 30) * (t > a)), shadow=1.2)
    s.draw(c, 3.2, 3)
    bright(c)


def s_disagree(c, t, T, d, w):
    a = w('strongly')
    cam = path(t, (0, (.45, 1.2, 1.15, -5, -1, -2, 1450)), (d, (-.15, 1.1, 1.55, 2, 0, 1, 1450)))
    s = Scene(cam)
    room(s, 'lib')
    halo(s, 0, 5.8, a=.6, r=200)
    k = back(t, a - .1, a + .12)
    s.actor(.62, 0, 5, lambda c: actor(c, 'his2', t, hl=lerp((-28, -76), (-60, -128), k), hr=(36, -72), el=-1, er=-1, open_hand=(1, 0), lean=-7 * k, eyes='sly', look=(-.8, 0), brow=2, mouth='grit', talk=mouth(t), tint='#ff8a6a', tk=.3 * k, held=lambda c: specs(c, sin(t * 2.6) * 1.2)), shadow=1.1)
    s.actor(-.66, 0, 5.05, lambda c: actor(c, 'his', t + 1, hl=(-46, -92), hr=(40, -96), el=1, er=-1, open_hand=(4, 4), eyes='wide', look=(.9, 0), brow=1, mouth='flat', headrot=-5 * k, held=lambda c: specs(c, sin((t + 1) * 2.6) * 1.2)), shadow=1.1)
    s.draw(c, 3.5, 3)
    bright(c)


def balance(c, tilt, t, glowl=0, glowr=0):
    form(c, curve([(-120, 0), (-60, -30), (0, -40), (60, -30), (120, 0)], True), '#c88a3a', 8)
    form(c, box(-13, -560, 26, 530, 6), GOLD, 8)
    with at(c, 0, -560, 1, tilt):
        form(c, box(-330, -13, 660, 26, 10), GOLD, 8)
    form(c, oval(0, -560, 32), '#ff8a3a', 8)
    g = math.radians(tilt)
    for s, gl in ((-1, glowl), (1, glowr)):
        x, y = s * 318 * cos(g), -560 + s * 318 * sin(g)
        for q in (-104, 104):
            c.drawPath(poly((x, y), (x + q, y + 270), close=False), pen(7))
        if gl:
            c.drawPath(oval(x, y + 190, 270), glow(x, y + 190, 270, '#fff0a0', gl))
        if s < 0:
            with at(c, x, y + 172, .86, 3 * sin(t * 3)):
                bombshape(c)
        else:
            with at(c, x, y + 206, 1.0, -4):          # the broken pact
                for z in (-1, 1):
                    with at(c, z * 14, 0, 1, z * 8):
                        form(c, poly((0, -88), (z * 74, -88), (z * 74, 62), (0, 62), (z * 14, 30), (0, 0), (z * 14, -40)), '#fffaf0', 6, .1, .1)
                star5(c, 0, -10, 34, RED, 5)
        form(c, curve([(x - 120, y + 268), (x + 120, y + 268), (x + 70, y + 316), (x - 70, y + 316)], True), '#ffb84a', 8)


def stage2(c, t, T, d, tilt, gl, gr, z0, z1, x0=W / 2, x1=W / 2):
    c.drawRect(BIG, grad((0, 0), (0, H), ['#5a8ae0', '#a8b8f0', '#ffe0b8']))
    k = ramp(t, -.2 * d, d)
    x, z = lerp(x0, x1, k), lerp(z0, z1, k)
    rays(c, W / 2, 700, 120, 1500, 20, T * .7, '#ffffff', .55)
    with at(c, W / 2 + (W / 2 - x) * z, 760, z):
        c.translate(0, 470)
        balance(c, tilt, t, gl, gr)


def s_scale(c, t, T, d, w):
    stage2(c, t, T, d, 9 * sin(t * 3.2), 0, 0, 1.0, 1.12)
    k = back(t, w('ended') - .1, w('ended') + .15)
    if k > .02:
        with at(c, W / 2, 330, k, 6 * sin(t * 5)):
            text(c, '?', 0, 0, 300, GOLD, CAPTION, 44)


def s_left(c, t, T, d, w):
    k = back(t, w('bomb') - .15, w('bomb') + .2)
    stage2(c, t, T, d, -13 * k, .9 * clamp(k), 0, 1.15, 1.35, 430, 380)


def s_right(c, t, T, d, w):
    a = w('betrayal')
    k = back(t, a - .15, a + .2)
    e = ramp(t, a + .7, a + 1.2)
    stage2(c, t, T, d, lerp(-13, 13, k) * (1 - e) + 5 * sin(t * 4) * e, .7 * e, .9 * clamp(k), 1.3, 1.02, 690, 540)
    if e > 0:
        with at(c, W / 2, 330, max(.01, back(t, a + .7, a + 1.0)), 6 * sin(t * 5)):
            text(c, '?', 0, 0, 300, GOLD, CAPTION, 44)


SHOTS = [
    dict(say='What if the atomic bomb', draw=s_bomb, sfx=[('whoosh', 0, .35), ('riser', .1, .25)]),
    dict(say="didn't make Japan surrender?", draw=s_flag, cut='whip', sfx=[('whoosh', 0, .3), ('thud', "didn't", .4), ('flutter', 'surrender', .35)]),
    dict(say='August sixth, 1945.', draw=s_aug6, cut='flash', sfx=[('thud', .1, .3), ('flutter', 'sixth-.15', .45)]),
    dict(say='One bomb destroys Hiroshima.', draw=s_hiro, sfx=[('rumble', 0, .25), ('boom', 'destroys', .7)]),
    dict(say='But three days later,', draw=s_days, cut='whip', sfx=[('flutter', 'three', .4), ('flutter', 'days', .4), ('flutter', 'later', .4)]),
    dict(say="Japan's leaders are still arguing.", draw=s_argue, cut='whip', sfx=[('whoosh', 0, .25), ('thud', 'still', .4), ('thud', 'arguing', .4)]),
    dict(say='Why?', draw=s_why, cut='whip', sfx=[('boom', 0, .35)]),
    dict(say='Dozens of their cities had already burned.', draw=s_burn, cut='whip', sfx=[('fire', 0, .4), ('fire', 1.2, .35)]),
    dict(say='And they still had one secret hope.', draw=s_hope, sfx=[('flutter', 'secret-.1', .35), ('sparkle', 'hope', .3)]),
    dict(say='Stalin.', draw=s_stalin, cut='flash', sfx=[('boom', 0, .5)]),
    dict(say='The Soviet Union was neutral.', draw=s_neutral, cut='whip', sfx=[('whoosh', 0, .25), ('thud', 'neutral', .4)]),
    dict(say='Tokyo was asking Moscow to help', draw=s_ask, cut='whip', sfx=[('whoosh', 0, .25), ('flutter', 'asking', .35)]),
    dict(say='negotiate a better peace.', draw=s_peace, sfx=[('flutter', .1, .3), ('sparkle', 'peace', .3)]),
    dict(say='Then, just after midnight', draw=s_midnight, cut='whip', sfx=[('tick', .2, .5), ('tick', .6, .5), ('tick', 1.0, .5), ('bell', 'midnight', .4)]),
    dict(say='on August ninth, that hope died.', draw=s_died, sfx=[('flutter', 'hope', .45), ('thud', 'died', .5)]),
    dict(say='More than a million Soviet soldiers', draw=s_march, cut='flash', sfx=[('steps', 0, .5), ('rumble', 0, .35), ('boom', 'million', .4)]),
    dict(say='stormed into Manchuria.', draw=s_manchuria, sfx=[('whoosh', 0, .4), ('boom', 'Manchuria', .5)]),
    dict(say='No mediator.', draw=s_nomed, cut='whip', sfx=[('buzz', 'mediator', .3)]),
    dict(say='A new enemy.', draw=s_enemy, sfx=[('whoosh', 'enemy-.2', .4), ('thud', 'enemy', .5)]),
    dict(say='Hours later, a second atomic bomb', draw=s_second, cut='flash', sfx=[('tick', .1, .4), ('tick', .5, .4), ('rumble', 0, .35)]),
    dict(say='hit Nagasaki.', draw=s_nagasaki, sfx=[('boom', 0, .7)]),
    dict(say='Six days after that,', draw=s_six, cut='whip', sfx=[('flutter', 0, .4), ('flutter', .35, .4), ('flutter', .7, .4)]),
    dict(say='Japan announced its surrender.', draw=s_surrender, sfx=[('buzz', 0, .1), ('bell', 'surrender', .25)]),
    dict(say="The emperor's speech", draw=s_speech, cut='whip', sfx=[('whoosh', 0, .2)]),
    dict(say='named a cruel new bomb.', draw=s_cruel, sfx=[('flutter', 0, .35), ('thud', 'cruel', .4)]),
    dict(say='But some historians say', draw=s_hist, cut='whip', sfx=[('whoosh', 0, .25), ('ding', 'historians', .2)]),
    dict(say='the real shock was Stalin.', draw=s_shock, sfx=[('riser', 0, .3), ('boom', 'Stalin', .5)]),
    dict(say='Others strongly disagree.', draw=s_disagree, cut='whip', sfx=[('whoosh', 0, .25), ('thud', 'strongly', .45)]),
    dict(say='So what ended the war?', draw=s_scale, cut='flash', sfx=[('chips', .1, .25)]),
    dict(say='The bomb,', draw=s_left, sfx=[('thud', 'bomb', .5)]),
    dict(say='or the betrayal?', draw=s_right, sfx=[('whoosh', 0, .3), ('thud', 'betrayal', .5), ('bell', 'betrayal+.7', .25)]),
]
