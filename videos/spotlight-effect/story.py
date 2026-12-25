"""Nobody Saw It - the spotlight effect (original story)."""
import functools
import engine
from engine import *  # noqa

VOICE, RATE = 'en-US-AndrewNeural', '+5%'
MUSIC = 'waltz.wav'
CAPTIONS, CAPTION_LETTERS = True, 9
CAPTION_FONT = CAPTION
TAIL = .9

# ------------------------------------------------------------------ cast
CAST['you'] = dict(top='#f6f1e6', trim='#c9483a', hat='top', hatc='#33405e', band='#e8b23a', vest='plain', brow='#3a2018')
CAST['bare'] = dict(CAST['you'], hat='none')
CAST['rosa'] = dict(top='#b51f5c', trim='#ffd34a', hat='rose', hatc='#ff5a7a', band='#ffd34a', vest='plain', hair='#5a1f2a', lash=1, brow='#5a1f2a')
CAST['duke'] = dict(top='#2f5fb0', trim='#ffd34a', hat='top', hatc='#2a2440', band='#c9483a', vest='coat', stache='#7a4a2a', brow='#7a4a2a')
CAST['ada'] = dict(top='#2f9a7a', trim='#ffe08a', hat='plume', hatc='#2f9a7a', band='#ffe08a', vest='plain', hair='#d98a2a', lash=1, brow='#8a4a1a')
CAST['otto'] = dict(top='#7a4ab0', trim='#ffd34a', hat='bowler', hatc='#4a2f6a', band='#ffd34a', vest='coat', beard='#e8e2d4', brow='#b8b0a0')
CAST['bea'] = dict(top='#e8a02a', trim='#fff3dc', hat='plume', hatc='#d8404a', band='#fff3dc', vest='plain', hair='#2a1a30', lash=1, brow='#2a1a30')
CAST['stu'] = dict(top='#ffd23a', trim='#c9483a', hat='slouch', hatc='#3a78c8', band='#fff3dc', vest='none', brow='#5a2c1c')
LADY = ('rosa', 'ada', 'bea')
_hat = engine.hat


def hat2(c, k, r=40.):
    h, b = k['hatc'], k['band']
    if k['hat'] == 'none':
        return
    if k['hat'] in ('bowler', 'wide', 'slouch'):
        return _hat(c, k, r)
    with at(c, 0, -r * .56, r / 40):
        if k['hat'] == 'top':
            form(c, curve([(-25, 0), (-27, -30), (-30, -56), (0, -60), (30, -56), (27, -30), (25, 0)], True), h, 5)
            form(c, box(-26, -15, 52, 12), b, 3.6)
            form(c, curve([(-48, -8), (-38, 2), (0, 6), (38, 2), (48, -8), (36, -3), (0, -1), (-36, -3)], True), h, 5)
        elif k['hat'] == 'rose':
            form(c, curve([(-34, 6), (-30, -18), (0, -28), (30, -18), (34, 6), (0, -8)], True), k['hair'], 5)
            form(c, oval(0, -32, 17, 14), k['hair'], 5)
            for a in range(6):
                form(c, oval(24 + 11 * cos(a * 1.05), -20 + 11 * sin(a * 1.05), 9), h, 3)
            form(c, oval(24, -20, 7), lite(h, .35), 3)
        else:
            form(c, curve([(-34, 6), (-30, -18), (0, -28), (30, -18), (34, 6), (0, -8)], True), k['hair'], 5)
            form(c, curve([(12, -14), (8, -44), (22, -72), (34, -62), (30, -38), (20, -14)], True), h, 4)
            c.drawPath(curve([(16, -14), (18, -40), (25, -62)]), pen(2.6))
            c.drawPath(curve([(-33, -2), (0, -15), (33, -2)]), pen(9))
            c.drawPath(curve([(-33, -2), (0, -15), (33, -2)]), pen(4.6, b))


engine.hat = hat2


def mouth(t, a, b):
    return abs(sin(t * 15)) * (.35 + .65 * abs(sin(t * 5.3))) if a < t < b else 0


def blink(t, *when):
    return 1. if any(a < t < a + .11 for a in when) else 0


def blob(c, x, y, k, color, drip=0.):
    """soup stain"""
    if k <= .02:
        return
    with at(c, x, y, k):
        p = curve([(q * 1.2 * cos(i * pi / 5), q * sin(i * pi / 5)) for i, q in enumerate((13, 11, 12.5, 10, 11.5, 13.5, 11, 12, 10, 12))], True)
        if drip:
            for q, l in ((-6, 15), (3, 24), (8, 12)):
                c.drawPath(poly((q, 5), (q, 6 + l * drip), close=False), pen(6.6))
                c.drawPath(poly((q, 5), (q, 6 + l * drip), close=False), pen(3.6, color))
        form(c, p, color, 2.8, .12, .3)
        for a, b, r in ((-17, -11, 3), (18, -9, 2.4), (15, 13, 2.8)):
            form(c, oval(a, b, r), color, 1.8, 0, 0)
        c.drawPath(oval(-4, -5, 3.4, 2), fill('#ffffff', .75))


SOUP, CUSTARD = '#f0592a', '#ffd84a'


def bow(c, br=0):
    for s in (-1, 1):
        form(c, poly((0, -117 + br), (s * 13, -124 + br), (s * 13, -110 + br)), '#c9483a', 3)
    form(c, oval(0, -117 + br, 3.6), '#c9483a', 2.6)


def suit_you(c, t, soup=1., drip=1.):
    br = sin(t * 2.6) * 1.2
    blob(c, 1, -90 + br, 1.05 * soup, SOUP, drip)
    bow(c, br)


def gown(c, color, sw=0., trim='#ffe08a', stain=0.):
    form(c, curve([(-17, -74), (17, -74), (33 + sw, -44), (47 + sw * 2, -6), (24 + sw * 2, -1), (0 + sw * 2, -5), (-24 + sw * 2, -1), (-47 + sw * 2, -6), (-33 + sw, -44)], True), color, 5.4)
    for q in (-.5, 0, .5):
        c.drawPath(curve([(q * 20, -66), (q * 50 + sw, -36), (q * 66 + sw * 2, -10)]), pen(2.8, dark(color, .5), .8))
    c.drawPath(curve([(-42 + sw * 2, -13), (-22 + sw * 2, -8), (sw * 2, -12), (22 + sw * 2, -8), (42 + sw * 2, -13)]), pen(3.6, trim))
    c.drawPath(poly((-18, -73), (18, -73), close=False), pen(8))
    c.drawPath(poly((-18, -73), (18, -73), close=False), pen(4, trim))
    blob(c, 2, -95, stain * .9, CUSTARD, .6)


def lady(c, who, t, sw=0., stain=0., **k):
    actor(c, who, t, held=lambda c: gown(c, CAST[who]['top'], sw, CAST[who]['trim'], stain), **k)


def guest(s, x, z, who, T, **k):
    k = dict(dict(hl=(-34, -70), hr=(34, -70), eyes='sly', mouth='smile', blink=blink((T + x) % 2.7, .8)), **k)
    s.actor(x, 0, z, lambda c: (lady(c, who, T + x, 4 * sin(T * 3 + x), **k) if who in LADY else actor(c, who, T + x, **k)), shadow=.9)


# ------------------------------------------------------------------ ballroom
@functools.lru_cache(None)
def wall(wm, hm, wins=3, a='#1d5a72'):
    w, h = wm * PX, hm * PX

    def fn(c):
        c.drawPaint(grad((0, 0), (0, h), [dark(a, .5), a, lite(a, .08)]))
        for i in range(int(w / 70) + 1):
            for j in range(int(h / 90) + 1):
                with at(c, i * 70 + (35 if j % 2 else 0), j * 90, .8):
                    c.drawPath(poly((0, -24), (13, 0), (0, 24), (-13, 0)), fill(lite(a, .2), .5))
        for i in range(wins):
            x, ww, y0 = w * (i + .5) / wins, 170, h - 3.9 * PX
            arch = lambda e: curve([(x - ww / 2 - e, h - 1.1 * PX), (x - ww / 2 - e, y0 + 60), (x - ww * .33, y0 - 20 - e), (x, y0 - 62 - e), (x + ww * .33, y0 - 20 - e), (x + ww / 2 + e, y0 + 60), (x + ww / 2 + e, h - 1.1 * PX)], False)
            c.drawPath(arch(13), fill(INK))
            c.drawPath(arch(8), fill('#e9c25a'))
            c.drawPath(arch(-6), grad((0, y0), (0, h), ['#0f1c5a', '#2f4ba8', '#7a6ac0']))
            for q in range(5):
                c.drawPath(oval(x - 55 + q * 27, y0 + 40 + (q * 53) % 120, 3), fill('#fff3cf'))
            c.drawPath(poly((x, y0 - 50), (x, h - 1.1 * PX), close=False), pen(6, '#e9c25a'))
            for s in (-1, 1):
                q = x + s * (ww / 2 + 18)
                form(c, curve([(q - 28, y0 - 40), (q + 28, y0 - 40), (q + s * 20, h - 2 * PX), (q + s * 30, h - .6 * PX), (q - 24, h - .6 * PX), (q - 20, h - 2 * PX)], True), '#a3264a', 5)
        for i in range(wins + 1):
            x = w * i / wins
            form(c, box(x - 26, 40, 52, h - 40, 4), '#f0e2c4', 5)
            for q in (-10, 0, 10):
                c.drawPath(poly((x + q, 90), (x + q, h - 60), close=False), pen(3, '#b89a6a', .8))
            form(c, box(x - 38, 30, 76, 34, 6), '#e9c25a', 5)
        form(c, box(-9, 0, w + 18, 36), '#e9c25a', 5)
        form(c, box(-9, h - 46, w + 18, 50), '#f0e2c4', 5)
    return paint(w, h, fn)


@functools.lru_cache(None)
def tiles(wm, hm):
    w, h, q = wm * PX, hm * PX, PX * .75

    def fn(c):
        for i in range(int(w / q) + 1):
            for j in range(int(h / q) + 1):
                c.drawRect(skia.Rect(i * q, j * q, i * q + q, j * q + q), fill('#f2dfba' if (i + j) % 2 else '#a8485a'))
                c.drawRect(skia.Rect(i * q, j * q, i * q + q, j * q + q), pen(2.4, '#5a2440', .7))
    return paint(w, h, fn, .35)


def room(s):
    s.plane(tiles(9, 12), (-4.5, 0, 10), (1, 0, 0), (0, 0, -1), 9, 12, 0)
    s.plane(wall(9, 5.4, 3), (-4.5, 5.4, 10), (1, 0, 0), (0, -1, 0), 9, 5.4, .3)
    s.plane(wall(12, 5.4, 4), (-4.5, 5.4, -2), (0, 0, 1), (0, -1, 0), 12, 5.4, .3)
    s.plane(wall(12, 5.4, 4), (4.5, 5.4, 10), (0, 0, -1), (0, -1, 0), 12, 5.4, .3)
    s.plane(planks(12, 9, '#3a2a4a', .6), (-4.5, 5.4, -2), (0, 0, 1), (1, 0, 0), 12, 9, .2)


def chandelier(c, T):
    with at(c, 0, 0, 1, 2 * sin(T * 1.3)):
        c.drawPath(poly((0, -200), (0, -50), close=False), pen(6))
        for w, y in ((95, 0), (58, -34)):
            c.drawPath(curve([(-w, y), (0, y + 24), (w, y)]), pen(12))
            c.drawPath(curve([(-w, y), (0, y + 24), (w, y)]), pen(6, '#e9c25a'))
            for i in range(5):
                x = (i - 2) / 2 * w
                yy = y + 16 * (1 - (x / w) ** 2)
                form(c, box(x - 4, yy - 24, 8, 20, 2), '#fff3dc', 3)
                c.drawPath(oval(x, yy - 32, 4.5, 8), fill('#ffd85a'))
                form(c, poly((x - 5, yy + 8), (x + 5, yy + 8), (x, yy + 24)), '#bfeaff', 2.6)
        c.drawPath(oval(0, -10, 210), glow(0, -10, 210, '#ffcf70', .5))


def cone(c, w=70, h=520, a=.5, color='#fff0b0'):
    c.drawPath(poly((-10, -h), (10, -h), (w, 0), (-w, 0)), skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeLinear([skia.Point(0, -h), skia.Point(0, 0)], [col(color, a), col(color, a * .4)]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5)))


def pool(s, x, z, r=80, a=.5):
    s.flat(x, .006, z, lambda c: c.drawPath(oval(0, 0, r), glow(0, 0, r, '#fff0b0', a)), 1.4)


def confetti(s, t, n=26, seed=6, z0=4.6, z1=7.6):
    r = random.Random(seed)
    for i in range(n):
        x, z, v, p = r.uniform(-2, 2), r.uniform(z0, z1), r.uniform(.7, 1.3), r.random()
        y, cc = 4.2 - ((t * v / 4.2 + p) % 1) * 4.2, r.choice(['#ffd34a', '#ff6a8a', '#6ad8d0', '#fff3dc'])
        s.actor(x + .1 * sin(t * 3 + i), y, z, lambda c, i=i, cc=cc: (c.rotate(t * 200 + i * 40), c.scale(1, max(.2, abs(cos(t * 6 + i)))), c.drawPath(box(-4, -3, 8, 6), fill(cc))), size=.08)


def crowd(s, T, z=8.2, **k):
    for x, dz, who in ((-2.7, 0, 'duke'), (-1.75, .5, 'ada'), (1.7, .4, 'otto'), (2.65, 0, 'bea')):
        guest(s, x, z + dz, who, T, **dict(dict(look=(-x * .3, .1)), **k))


def spin(c, ph, fn):
    k = cos(ph)
    with at(c, 0, 0, 1, 0, max(.22, abs(k)) * (1 if k >= 0 else -1)):
        fn(c)


# ------------------------------------------------------------------ shots
def dance(c, t, T, d, w):
    cam = path(t, (0, (-1.9, .6, .9, 15, 9, -6, 1250)), (1.2, (-.7, 1.0, 2.3, 7, 4, -2, 1400)), (d, (.0, 1.35, 3.6, 0, -1, 0, 1500)))
    s = Scene(cam)
    room(s)
    crowd(s, T)
    pool(s, 0, 6.2, 130, .55)
    s.actor(0, 4.3, 7.0, lambda c: chandelier(c, T))
    stop = w('rule') - .15
    ph = 4 * pi * ramp(t, 0, stop)
    k = back(t, stop, stop + .3)
    s.actor(0, 0, 6.2, lambda c: spin(c, ph, lambda c: lady(c, 'rosa', t, 16 * sin(t * 6) * (1 - ramp(t, stop, d)), hl=lerp((-60, -140), (-38, -74), k), el=1, hr=lerp((58, -146), (50, -166), k), er=1, eyes='closed' if t < stop else 'sly', mouth='smirk')), shadow=1.3)
    confetti(s, t)
    s.draw(c, 4.4 - t * .5, 4)
    light(c, 'lamp')
    motes(c, T)


def stain(c, t, T, d, w):
    a = w('stain') - .05
    cam = path(t, (0, (.0, 1.35, 3.6, 0, -1, 0, 1500)), (a, (.0, 1.15, 3.8, 0, -1, 1, 1500)), (d, (.02, 1.05, 4.15, 0, 0, 3, 1550)))
    s = Scene(cam)
    room(s)
    crowd(s, T)
    pool(s, 0, 6.2, 130, .55)
    u = back(t, a, a + .2)
    s.actor(0, 0, 6.2, lambda c: lady(c, 'rosa', t, 3 * sin(t * 4), stain=1.5 * u, hl=(-38, -74), el=1, hr=lerp((50, -166), (56, -92), ramp(t, a - .3, a)), er=1, open_hand=(0, 4), eyes='sly', mouth='smirk', brow=.4, blink=blink(t, a + .35), headrot=-5 * u), shadow=1.3)
    s.draw(c, 2.0, 4)
    light(c, 'lamp')
    x, y, _ = cam.see(.02, .95, 6.2)
    if t > a:
        rays(c, x, y, 150, 900, 18, T * 2, a=.2 * ramp(t, a, a + .12))
        for i, (p, q) in enumerate(((-250, -90), (240, -170), (-200, 130))):
            star(c, x + p, y + q, 2.6 * sin(pi * clamp((t - a - i * .07) / .45)))


def behind_you(c, t, walk=None):
    k = CAST['you']
    for i in (-1, 1):
        limb(c, (i * 10, -66), (i * 13, -2), 34, 34, i * .2, 8)
        limb(c, (i * 19, -105), (i * 36, -62), 34, 34, -i, 8.5)
    form(c, curve([(-14, -120), (14, -120), (25, -98), (27, -74), (20, -60), (-20, -60), (-27, -74), (-25, -98)], True), '#33405e', 5.6)
    c.drawPath(poly((0, -84), (0, -60), close=False), pen(4))
    for s_ in (-1, 1):
        form(c, poly((s_ * 2, -66), (s_ * 22, -66), (s_ * 14, -30)), '#33405e', 5)
    with at(c, 0, -156 + sin(t * 2.6) * 1.2):
        form(c, oval(0, 0, 40), SKIN, 5.6, .4)
        hat2(c, k)


def ball(c, t, T, d, w):
    cam = path(t, (0, (1.3, 4.3, -1.5, -7, -12, 7, 1150)), (d, (.35, 2.0, .7, -4, -1, 0, 1350)))
    s = Scene(cam)
    room(s)
    s.actor(0, 4.0, 6.0, lambda c: chandelier(c, T))
    r = [(-2.7, 6.4, 'duke'), (-1.9, 6.8, 'ada'), (-.7, 8.2, 'otto'), (.4, 8.4, 'bea'), (1.5, 7.0, 'duke'), (2.3, 6.6, 'bea'), (3.1, 8, 'ada'), (-3.3, 8.2, 'bea')]
    for i, (x, z, who) in enumerate(r):
        guest(s, x + .12 * sin(T * 3 + i), z, who, T, lean=5 * sin(T * 3 + i), hl=(-44, -112), hr=(44, -96))
    s.actor(0, 0, 3.4, lambda c: behind_you(c, t), shadow=1.2)
    confetti(s, t, 22, 9, 3.5, 8)
    s.draw(c, 3.6, 3)
    light(c, 'lamp')
    motes(c, T)


def soup(c, t, T, d, w):
    a = w('soup') - .1
    cam = path(t, (0, (.0, 1.62, 2.4, 0, -2, -2, 1500)), (a - .15, (.0, 1.55, 2.7, 0, -4, 0, 1550)), (a + .25, (.0, 1.02, 3.65, 0, -4, 3, 1600)), (d, (.0, 1.0, 3.8, 0, -4, -1, 1650)))
    s = Scene(cam)
    room(s)
    crowd(s, T)
    dr = .3 + .7 * ramp(t, a, d)
    s.actor(0, 0, 5.1, lambda c: actor(c, 'you', t, hl=(-52, -84), hr=(52, -84), el=1, er=-1, open_hand=(4, 4), eyes='wide', look=(0, ramp(t, .2, a)), mouth='flat' if t < a - .3 else 'open', pupil=.4,
                                       held=lambda c: suit_you(c, t, back(t, .05, .25), dr)), shadow=1.2)
    s.draw(c, 1.6, 4)
    light(c, 'lamp')


def eyes_pair(c, k, lx, ly, i, t):
    if k <= .03 or blink((t + i * .37) % 2.1, 1.0):
        return
    for s in (-1, 1):
        with at(c, s * 13, 0, 1, 0, 1, clamp(k, 0, 1.2)):
            c.drawPath(oval(0, 0, 11, 13), fill('#fffbe8'))
            c.drawPath(oval(lx * 4.5, ly * 5, 5), fill(INK))


def freeze(c, t, T, d, w):
    e = w('everyone')
    cam = path(t, (0, (.0, 1.0, .6, 0, 1, -4, 1400)), (e - .1, (.0, 1.2, 1.9, 0, 0, 0, 1450)), (d, (.0, 1.12, 2.5, 0, 0, 3, 1500)))
    c.drawPaint(grad((0, 0), (0, H), ['#0a0a2a', '#181440', '#2a1a4a']))
    s = Scene(cam)
    pool(s, 0, 5.4, 150, .9)
    r, spots = random.Random(12), []
    while len(spots) < 30:
        q = (r.uniform(-2.3, 2.3), r.uniform(.7, 3.6))
        if abs(q[0]) > .78 and all(math.hypot(q[0] - a, (q[1] - b) * 1.5) > .5 for a, b in spots):
            spots.append(q)
    for i, (x, y) in enumerate(spots):
        s.actor(x, y, 6.6, lambda c, i=i, x=x, y=y: eyes_pair(c, back(t, e - .45 + (i % 10) * .07, e - .25 + (i % 10) * .07), clamp(-x, -1, 1), clamp((y - 1.5) * .8, -1, 1), i, T), sharp=True)
    sh = .01 * sin(t * 55) * ramp(t, e - .2, e)
    s.actor(sh, 0, 5.4, lambda c: (cone(c, 80, 560, .5 * ramp(t, .05, .15)), actor(c, 'you', t, hl=(-50, -78), hr=(50, -78), el=1, er=-1, open_hand=(4, 4), eyes='wide', pupil=.2, mouth='small' if t < e else 'grit', sweat=3, look=(.9 * sin(t * 6) * (t > e), 0), brow=1.2, held=lambda c: suit_you(c, t))), sharp=True, shadow=1.1)
    s.draw(c, 3, 3)


def pot(c, t):
    r = random.Random(3)
    for i in range(15):
        g = -pi / 2 + (i - 7) * .235
        l = r.uniform(62, 92)
        x, y = cos(g) * l, -72 + sin(g) * l * .62
        sw = 2.5 * sin(t * 9 + i)
        n = (-sin(g) * 10, cos(g) * 10)
        m = (x * .55, -72 + (y + 72) * .6 - 8)
        form(c, curve([(0, -66), (m[0] + n[0], m[1] + n[1]), (x + sw, y), (m[0] - n[0], m[1] - n[1])], True), ['#2f8f5a', '#3fae6a', '#1f7a52'][i % 3], 4)
        c.drawPath(curve([(0, -68), m, (x * .9 + sw, -72 + (y + 72) * .9)]), pen(2, '#165a3c'))
    form(c, curve([(-46, -66), (46, -66), (36, -4), (0, 0), (-36, -4)], True), '#d8763a', 5.4)
    form(c, box(-52, -76, 104, 17, 5), '#e8924a', 5.4)
    c.drawPath(curve([(-41, -40), (-20, -33), (0, -40), (20, -33), (41, -40)]), pen(4.4, '#fff3dc'))


def hide(c, t, T, d, w):
    a, b, v = w('hide'), w('sweat'), w('vanish')
    cam = path(t, (0, (-.9, 1.5, 1.3, 9, -3, 4, 1400)), (b - .15, (-.2, 1.35, 2.4, 2, -3, 0, 1500)), (b + .2, (.0, 1.4, 3.0, 0, -3, -2, 1650)), (d, (.0, 1.2, 3.25, 0, -3, 2, 1650)))
    s = Scene(cam)
    room(s)
    crowd(s, T, look=(0, 0))
    x = lerp(1.6, 0, ramp(t, -.1, a + .12))
    dn = 12 * back(t, a + .02, a + .3) + 44 * ramp(t, v - .1, v + .4) - 6 * abs(sin(t * 20)) * (b < t < v)
    s.actor(x, 0, 5.25, lambda c: (c.translate(0, dn), actor(c, 'you', t, legs=False, hl=(-34, -92), hr=(34, -92), el=1, er=-1, eyes='wide', look=(sin(t * 7), 0), mouth='grit' if t < v else 'small', pupil=.3, sweat=4 if t > b - .1 else 1, brow=1, tint='#7ab0ff', tk=.3 * ramp(t, b, v), held=lambda c: suit_you(c, t))))
    s.actor(0, 0, 5.05, lambda c: pot(c, t if t > a else 0), shadow=1.1)
    s.draw(c, 2.2, 4)
    light(c, 'lamp')


def asks(c, t, T, d, w):
    a = w('who')
    cam = path(t, (0, (1.2, 1.5, 2.6, -15, -1, -4, 1350)), (a - .1, (.5, 1.3, 3.2, -8, -1, 0, 1450)), (d, (.1, 1.2, 3.55, -2, -1, 2, 1500)))
    s = Scene(cam)
    room(s)
    crowd(s, T, 7.6, eyes='wide', mouth='flat')
    pool(s, 0, 6, 120, .5)
    k = back(t, a - .15, a + .1)
    s.actor(0, 0, 6, lambda c: lady(c, 'rosa', t, 4 * sin(t * 5), stain=1.4, hl=(-38, -74), el=1, hr=lerp((36, -74), (54, -160), k), er=1, open_hand=(0, 4), eyes='sly', mouth='smirk', talk=mouth(t, a, w('soup', end=True)), brow=.5, look=(.5 * sin(t * 3), 0), blink=blink(t, .4)), shadow=1.2)
    s.draw(c, 2.4, 4)
    light(c, 'lamp')
    motes(c, T)


def nobody(c, t, T, d, w):
    n = w('nobody')
    cam = path(t, (0, (-.35, 1.4, .9, 4, 0, 3, 1250)), (d, (.12, 1.3, 1.5, -1, 0, -1, 1300)))
    s = Scene(cam)
    room(s)
    k = back(t, n - .15, n + .1)
    for i, (x, z, who) in enumerate(((-1.2, 5.9, 'duke'), (-.42, 5.6, 'ada'), (.42, 5.6, 'otto'), (1.2, 5.9, 'bea'))):
        up = i == 3
        guest(s, x, z, who, T, hl=lerp((-28, -70), (-38, -112), 0 if up else k), hr=lerp((28, -70), (40, -172) if up else (38, -112), k), el=1, er=1 if up else -1, open_hand=(0, 4) if up else (4, 4), eyes='wide' if up else 'sly', mouth='small' if up else 'flat', brow=1., headrot=(0 if up else 9 * sin(t * 9 + i) * k), look=(0, 0), bob=-4 * k)
    s.draw(c, 2.8, 4)
    light(c, 'lamp')


def how(c, t, T, d, w):
    k = back(t, .02, .22)
    cam = path(t, (0, (.0, 1.5, 2.6, 0, 0, -5, 1500)), (min(.25, d * .5), (.0, 1.68, 3.35, 0, 0, 3, 1600)), (d, (.0, 1.7, 3.55, 0, 0, 5, 1600)))
    s = Scene(cam)
    room(s)
    s.actor(0, 0, 5.25, lambda c: actor(c, 'you', t, legs=False, hl=(-76, -136), hr=(76, -136), el=1, er=-1, open_hand=(4, 4), eyes='wide', mouth='open', pupil=.16, hatup=36 * k, brow=1.6, held=lambda c: suit_you(c, t)))
    s.actor(0, -.12, 5.05, lambda c: pot(c, t * 2))
    s.draw(c, 1.8, 4)
    light(c, 'lamp')
    lines(c, t, W / 2, 860, 40, 600)


@functools.lru_cache(None)
def class_wall(wm, hm):
    w, h = wm * PX, hm * PX

    def fn(c):
        c.drawPaint(grad((0, 0), (0, h), ['#8fc8b8', '#b8e0c8']))
        c.drawRect(skia.Rect(0, h - 1.0 * PX, w, h), fill('#e8c890'))
        c.drawPath(poly((0, h - 1.0 * PX), (w, h - 1.0 * PX), close=False), pen(7))
        if wm < 8:
            form(c, box(w / 2 - 300, h - 3.0 * PX, 600, 240, 6), '#a8683a', 6)
            c.drawPath(box(w / 2 - 282, h - 3.0 * PX + 18, 564, 204), fill('#2a5a4a'))
            c.drawPath(curve([(w / 2 - 240, h - 2.0 * PX), (w / 2 - 150, h - 2.6 * PX), (w / 2 - 60, h - 1.9 * PX), (w / 2 + 40, h - 2.4 * PX)]), pen(6, '#f0f4e8', .8))
            for q in range(3):
                c.drawPath(poly((w / 2 + 100, h - 2.6 * PX + q * 44), (w / 2 + 240, h - 2.6 * PX + q * 44), close=False), pen(6, '#f0f4e8', .7))
        else:
            for i in range(3):
                window(c, w * (i + .5) / 3 - 90, h - 2.9 * PX, 180, 210, '#6ab8f0')
    return paint(w, h, fn, .35)


def duck(c, br=0):
    """silly shirt print"""
    with at(c, 0, -91 + br, .62):
        form(c, oval(0, 0, 22, 20), '#7ad0ff', 3.4)
        for s in (-1, 1):
            c.drawPath(oval(s * 8, -6, 6, 7), fill('#ffffff'))
            c.drawPath(oval(s * 8, -6, 6, 7), pen(2.4))
            c.drawPath(oval(s * 6, -5, 2.6), fill(INK))
        form(c, curve([(-15, 5), (0, 1), (15, 5), (10, 13), (-10, 13)], True), '#ff7a2a', 3)


def experiment(c, t, T, d, w):
    p, r2 = w('thought') - .15, w('really') - .1
    s0 = w('shirt')
    cam = path(t, (0, (-1.0, 1.6, 1.6, 11, -2, 4, 1300)), (s0 - .1, (.0, 1.25, 3.3, 0, -1, 0, 1500)), (max(p, s0 + .3), (.0, 1.2, 3.7, 0, -1, -2, 1550)))
    if t < p + .3:
        s = Scene(cam)
        s.plane(planks(7, 10, '#c8945a', .3), (-3.5, 0, 8), (1, 0, 0), (0, 0, -1), 7, 10, 0)
        s.plane(class_wall(7, 4), (-3.5, 4, 8), (1, 0, 0), (0, -1, 0), 7, 4, .3)
        s.plane(class_wall(10, 4), (-3.5, 4, -2), (0, 0, 1), (0, -1, 0), 10, 4, .3)
        s.plane(class_wall(10, 4), (3.5, 4, 8), (0, 0, -1), (0, -1, 0), 10, 4, .3)
        s.plane(planks(10, 7, '#e8dcc0', .8), (-3.5, 4, -2), (0, 0, 1), (1, 0, 0), 10, 7, .2)
        for x, who in ((-1.35, 'otto'), (1.35, 'ada')):
            guest(s, x, 6.6, who, T, eyes='closed', mouth='flat', hl=(-16, -90), hr=(16, -90))
            s.actor(x, .74, 6.5, lambda c: form(c, poly((-24, -22), (0, -16), (24, -22), (24, 10), (0, 16), (-24, 10)), '#d8404a', 4))
        s.actor(0, 0, 5.4, lambda c: actor(c, 'stu', t, hl=(-46, -70), hr=(46, -70), el=1, er=-1, open_hand=(4, 4), eyes='wide', look=(sin(t * 5), 0), mouth='grit', pupil=.35, sweat=2, tint='#ff7a7a', tk=.35, held=lambda c: duck(c, sin(t * 2.6) * 1.2)), shadow=1.2)
        s.draw(c, 2, 4)
        light(c, 'day')
    u = ramp(t, p, p + .28)
    if u <= 0:
        return
    # board that slides in: guessed against real, two to one
    z = 1 + .05 * ramp(t, p, d)
    with at(c, W / 2 + (1 - u) * 1300, 760, z, 1.2 * sin(t * 1.2) + 6 * (1 - u)):
        c.translate(-W / 2, -760)
        c.drawRect(skia.Rect(-300, -400, W + 300, H + 400), grad((0, 0), (0, H), ['#2a2f6a', '#4a3a8a', '#7a4a8a']))
        c.drawPath(poly((-300, -400), (-300, H + 400), close=False), pen(26))
        for y0, n, title, color, t0, step in ((330, 6, 'THEY GUESSED', '#ffd34a', p + .25, .14), (860, 3, 'REALLY NOTICED', '#6ae0c8', r2, .12)):
            on = ramp(t, t0 - .15, t0)
            if on <= 0:
                continue
            form(c, box(90, y0 - 90, 900, 440, 36), mix('#2a2050', color, .22), 9, .1, .1)
            text(c, title, W / 2, y0 + 5, 76, color, CAPTION, 16)
            for i in range(n):
                k = back(t, t0 + i * step, t0 + i * step + .2)
                if k > .02:
                    x = W / 2 + (i - (n - 1) / 2) * 140
                    with at(c, x, y0 + 215 + 6 * sin(t * 6 + i), 1.42 * k):
                        head(c, ('duke', 'ada', 'otto', 'bea', 'stu', 'rosa')[i], eyes='wide', mouth='small', look=(0, .4), t=t + i)


def stage_lamp(c, on, T):
    form(c, box(-7, -150, 14, 110, 3), '#4a4a6a', 5)
    with at(c, 0, 0, 1, -28):
        form(c, poly((-34, -44), (34, -44), (48, 44), (-48, 44)), '#3a3f6a', 6)
        form(c, box(-54, 38, 108, 17, 6), '#e9c25a', 5)
        for i in (-1, 0, 1):
            c.drawPath(poly((-22, -20 + i * 14), (22, -20 + i * 14), close=False), pen(4))
        if on:
            c.drawPath(oval(0, 58, 46, 12), fill('#fffbe0'))
            c.drawPath(oval(0, 58, 160), glow(0, 58, 160, '#fff0b0', .9 * on))


def effect(c, t, T, d, w):
    a = w('spotlight') - .03
    on = ramp(t, a, a + .06) * (1 - .5 * (a + .1 < t < a + .15))
    cam = path(t, (0, (-1.2, 3.6, .4, 7, -12, -7, 1250)), (a, (-.7, 2.9, 1.0, 5, -9, -3, 1350)), (d, (.0, 2.0, 1.6, 0, -4, 1, 1450)))
    c.drawPaint(grad((0, 0), (0, H), ['#0c0c30', '#1c1648', '#3a2258']))
    s = Scene(cam)
    s.plane(tiles(9, 12), (-4.5, 0, 10), (1, 0, 0), (0, 0, -1), 9, 12, 0)
    s.draw(c, 5, 2)
    c.drawPaint(fill('#0c0a30', .72))
    s = Scene(cam)
    if on:
        pool(s, 0, 5.6, 170, .95 * on)
    s.actor(0, 0, 5.6, lambda c: actor(c, 'you', t, hl=(-48, -84), hr=lerp((48, -84), (42, -166), on), el=1, er=1 if on else -1, open_hand=(4, 4), eyes='wide' if t < a else 'squint', mouth='small' if t < a else 'grit', pupil=.6, held=lambda c: suit_you(c, t)), shadow=1.4, sharp=True)
    lx, ly, lz = -1.05, 3.1, 4.6
    s.actor(lx, ly, lz, lambda c: stage_lamp(c, on, T), sharp=True)
    s.draw(c, 4, 2)
    if on:
        x0, y0, _ = cam.see(lx + .27, ly - .52, lz)
        x1, y1, _ = cam.see(-.85, 0, 5.6)
        x2, y2, _ = cam.see(.85, 0, 5.6)
        c.drawPath(poly((x0 - 70, y0 + 20), (x0 + 70, y0 - 40), (x2, y2), (x1, y1)), skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14), Shader=skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point((x1 + x2) / 2, y1)], [col('#fff3b8', .42 * on), col('#fff3b8', .10 * on)])))
        motes(c, T, a=.7)
    if a < t < a + .2:
        c.drawPaint(fill('#fff6dc', .5 * (1 - (t - a) / .2)))


def again(c, t, T, d, w):
    cam = path(t, (0, (1.9, .55, 2.4, -24, 9, 7, 1250)), (d, (.7, 1.15, 3.3, -13, 2, 0, 1400)))
    s = Scene(cam)
    room(s)
    for i, (x, z, who) in enumerate(((-2.4, 7.6, 'duke'), (-1.5, 7.9, 'ada'), (1.4, 8.0, 'otto'), (.6, 8.4, 'bea'))):
        guest(s, x + .15 * sin(T * 4 + i), z, who, T, lean=7 * sin(T * 4 + i), hl=(-46, -130), hr=(46, -130), mouth='smile')
    pool(s, 0, 6, 130, .55)
    ph = 2 * pi * ramp(t, .0, d * .55)
    s.actor(0, 4.3, 7.0, lambda c: chandelier(c, T))
    s.actor(0, 0, 6, lambda c: spin(c, ph, lambda c: lady(c, 'rosa', t, 14 * sin(t * 6), stain=1.4, hl=(-58, -146), hr=(46, -76), el=1, er=-1, eyes='sly', mouth='smile', lean=5 * sin(t * 5))), shadow=1.3)
    confetti(s, t + 3, 30, 4, 4, 7.5)
    s.draw(c, 2.9, 4)
    light(c, 'lamp')
    motes(c, T)


def dome(c, t, off, down):
    """the top of your head is open: a tiny you under a tiny spotlight"""
    y = -170 + sin(t * 2.6) * 1.2
    if down < 1:
        P = curve([(-39, y), (-40, y - 34), (-24, y - 66), (0, y - 75), (24, y - 66), (40, y - 34), (39, y)], True)
        c.drawPath(P, grad((0, y - 75), (0, y), ['#14123c', '#2a2060']))
        c.save()
        c.clipPath(P, True)
        if not off:
            c.drawPath(oval(0, y - 6, 26, 6), glow(0, y - 6, 26, '#fff0b0', .9))
            c.drawPath(poly((-3, y - 70), (3, y - 70), (20, y - 4), (-20, y - 4)), skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Color=col('#fff0b0', .42)))
        with at(c, 0, y - 6, .25):
            actor(c, 'you', t, hl=(-50, -80), hr=(50, -80), el=1, er=-1, eyes='wide' if not off else 'closed', mouth='small' if not off else 'smile', pupil=.3, held=lambda c: suit_you(c, t))
        if off:
            c.drawPath(P, fill('#0c0a30', .55))
        form(c, poly((-5, y - 76), (5, y - 76), (8, y - 65), (-8, y - 65)), '#e9c25a', 1.8)
        c.restore()
        c.drawPath(P, pen(4.6))
        c.drawPath(curve([(-29, y - 32), (-22, y - 52), (-12, y - 63)]), pen(3, '#ffffff', .6))
    with at(c, 0, y + 14 - (1 - down) * 92, 1, 7 * sin(t * 3) * (1 - down)):
        hat2(c, CAST['you'])


def inside(c, t, T, d, w):
    a = w('head', end=True) + .02
    cam = path(t, (0, (.0, 2.02, 4.1, 0, 0, -4, 1700)), (w('only') - .1, (.0, 2.0, 3.85, 0, 0, 0, 1650)), (w('head') + .05, (.0, 1.72, 2.6, 0, 0, 2, 1500)), (d, (.0, 1.62, 2.45, 0, 0, 0, 1500)))
    s = Scene(cam)
    room(s)
    crowd(s, T, 8, look=(0, 0), lean=5 * sin(T * 4))
    off, dn = t > a, back(t, a + .16, a + .36)
    s.actor(0, 0, 5.1, lambda c: actor(c, 'bare', t, hl=(-38, -72), hr=lerp((38, -72), (46, -150), dn), el=1, er=1 if dn > .3 else -1, open_hand=(0, 4), eyes='wide' if t < a + .16 else 'sly', look=(0, -.9 if t < a else 0), mouth='small' if t < a else 'smile', pupil=.45, held=lambda c: (suit_you(c, t), dome(c, t, off, clamp(dn)))), shadow=1.2, sharp=True)
    s.draw(c, 2.2, 4)
    light(c, 'lamp')
    motes(c, T)


SHOTS = [
    dict(say='The calmest dancer in the city had one rule.', draw=dance, sfx=[('whoosh', .1, .35), ('whoosh', .9, .3), ('sparkle', 'rule', .3)]),
    dict(say='Never hide a stain.', draw=stain, sfx=[('pop', 'stain-.05', .5), ('ding', 'stain', .3)]),
    dict(say="Imagine you're at the grandest ball in town,", draw=ball, cut='flash', sfx=[('whoosh', 0, .3), ('bell', 'ball', .16)]),
    dict(say='with soup all over your shirt.', draw=soup, cut='whip', sfx=[('whoosh', 0, .35), ('boing', 'soup', .4)]),
    dict(say='You freeze. It feels like everyone is staring.', draw=freeze, sfx=[('boom', .05, .5), ('riser', 'like', .3), ('pop', 'everyone', .35), ('pop', 'everyone+.2', .3)]),
    dict(say='You hide. You sweat. You want to vanish.', draw=hide, cut='whip', sfx=[('steps', 0, .2), ('flutter', 'hide', .5), ('squeak', 'sweat', .25), ('flutter', 'vanish', .4)]),
    dict(say='Then Velvet Rosa asks, who saw the soup?', draw=asks, cut='whip', sfx=[('whoosh', 0, .35), ('sparkle', 'Velvet', .25)]),
    dict(say='Almost nobody.', draw=nobody, sfx=[('boing', 'nobody', .3)]),
    dict(say='How?', draw=how, cut='whip', sfx=[('boing', 0, .45), ('thud', 0, .4)]),
    dict(say='In a real experiment, students in an embarrassing shirt thought twice as many people noticed as really did.', draw=experiment, cut='flash', sfx=[('squeak', 'shirt', .22), ('whoosh', 'thought-.15', .45), ('chips', 'twice', .35), ('ding', 'really', .35)]),
    dict(say='Psychologists call it the spotlight effect.', draw=effect, sfx=[('riser', 'call', .22), ('boom', 'spotlight', .6)]),
    dict(say='So Rosa never hides a stain.', draw=again, cut='whip', sfx=[('whoosh', 0, .35), ('sparkle', 'stain', .3)]),
    dict(say='She knows the spotlight is only in your head.', draw=inside, cut='flash', sfx=[('whoosh', 'only', .3), ('tick', 'head+.42', .6), ('pop', 'head+.62', .45)]),
]
