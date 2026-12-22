"""Sample: "Never watch the cards" - a complete 30-second film. Change the words, the cast and the shots for your own story."""
from engine import *  # noqa

VOICE, RATE = 'en-US-AndrewNeural', '+3%'
MUSIC = 'auto'                       # 'auto' = built-in tune, a file name inside the project, or None
CAPTIONS, CAPTION_LETTERS = True, 9  # two words share a caption when they have at most this many letters
CAPTION_FONT = CAPTION               # for Bengali, Hindi ... give a font file: ('C:/.../HindSiliguri-Bold.ttf',)
TAIL = .7                            # seconds after the last word


def mouth(t, a, b):
    """mouth movement between two times"""
    return abs(sin(t * 15)) * (.35 + .65 * abs(sin(t * 5.3))) if a < t < b else 0


def blink(t, *when):
    return 1. if any(a < t < a + .11 for a in when) else 0


# every shot: draw(c, t, T, d, w) - t = seconds in this shot, T = in the film, d = length of the shot, w('word') = when it is spoken
def rich(c, t, T, d, w):
    cam = path(t, (0, (-1.5, .5, 1.1, 13, 8, -5, 1250)), (1.2, (-.5, .95, 2.4, 6, 3, -1, 1400)), (d, (.05, 1.45, 3.9, 0, -1, 0, 1500)))
    sky(c, cam, 'day', T)
    s = Scene(cam)
    street(s)
    up = back(t, w('rule') - .25, w('rule') + .1)
    s.actor(-.95, 0, 6.1, lambda c: sack(c, 1.25), shadow=.8)
    s.actor(1.0, 0, 6.5, lambda c: sack(c, 1.05), shadow=.8)
    s.actor(.62, 0, 6.0, lambda c: sack(c, .7), shadow=.5)
    s.actor(0, 0, 6.2, lambda c: actor(c, 'mabel', t, hl=(-40, -70), el=1, hr=lerp((36, -66), (44, -148), up), er=1, eyes='sly', mouth='smirk', blink=blink(t, 1.3),
                                       held=lambda c: fan(c, lerp((36, -66), (44, -148), up), 5, True) if up > .02 else None), shadow=1.5)
    r = random.Random(6)
    for i in range(34):
        x, z, v, p = r.uniform(-1.9, 1.9), r.uniform(4.4, 7.6), r.uniform(2.2, 3.4), r.random()
        y = 4.6 - ((t * v / 4.6 + p) % 1) * 4.6
        s.actor(x, y, z, lambda c, i=i: coin(c, t * 9 + i, 9), 2, size=.13)
    for x, z in ((-1.7, 4.6), (1.6, 5.2), (-2.2, 7), (2.3, 8)):
        s.actor(x, 0, z, tuft, size=.35)
    s.draw(c, 4.6 - t * .6, 4)
    light(c, 'day')
    motes(c, T)


def fan(c, p, n=4, back_=False, step=13, k=.62, show=9.):
    """a hand of cards held at p"""
    suits = 'shcd'
    with at(c, p[0], p[1] - 6, k):
        for i in range(n):
            with at(c, 0, 0, 1, (i - (n - 1) / 2) * step):
                with at(c, 0, -52, 1, 0, 1):
                    card(c, 'A' if i < 4 else 'K', suits[i % 4], back_ or i >= show)


def never(c, t, T, d, w):
    cam = path(t, (0, (.05, 1.45, 3.9, 0, -1, 0, 1500)), (d, (.0, 1.5, 4.25, 0, 0, 2, 1550)))
    sky(c, cam, 'day', T)
    s = Scene(cam)
    street(s)
    go = w('cards') - .32
    s.actor(-.95, 0, 6.1, lambda c: sack(c, 1.25), shadow=.8)
    s.actor(1.0, 0, 6.5, lambda c: sack(c, 1.05), shadow=.8)
    s.actor(.62, 0, 6.0, lambda c: sack(c, .7), shadow=.5)
    u = ramp(t, go - .2, go)
    h = lerp((44, -148), (54, -112), u)
    s.actor(0, 0, 6.2, lambda c: actor(c, 'mabel', t, hl=(-40, -70), el=1, hr=h, er=1, eyes='closed' if t < go else 'sly', mouth='smirk', lean=u * 5, headrot=5 * sin(t * 9) * (t < go),
                                       held=lambda c: fan(c, h, 5, True) if t < go else None), shadow=1.5)
    s.draw(c, 2.1, 4)
    light(c, 'day')
    if t > go:                                  # the cards fly at the viewer
        for i in range(5):
            q = clamp((t - go - i * .05) / (d - go - .02))
            if q > 0:
                x, y = lerp((850, 740), (540 + (i - 2) * 250, 900 + (i % 2) * 420 - 200), q)
                if i == 2:
                    x, y = lerp((850, 740), (540, 930), q)
                with at(c, x, y, .8 + q ** 2.4 * (16 if i == 2 else 5), q * 420 + i * 40, max(.15, abs(cos(q * 9 + i)) if q < .85 else 1)):
                    card(c, back=True)


def poker(s, t, T, you=True, mabel=True, you_args=None, mabel_args=None, others=True, front=False):
    """everything around the table: Mabel at the back, you in front (front = you are seen from Mabel's side)"""
    saloon(s, T)
    d = table(s)
    s.flat(0, .925, 3.6, lambda c: c.drawPath(oval(0, 0, 95), glow(0, 0, 95, '#ffd98a', .45)))
    s.items[-1] = (2, -d + 5e-5, s.items[-1][2], s.items[-1][3], False, None)
    r = random.Random(5)
    for i in range(12):
        a, q = r.uniform(0, 6.3), r.uniform(.05, .34)
        on_table(s, d, cos(a) * q, 3.6 + sin(a) * q, lambda c, i=i: (c.rotate(i * 47), chips(c, 1, ['#d8404a', '#3a78c8', '#f0ead8'][i % 3], 7)))
    for x, z, n, cc in ((-.45, 3.95, 7, '#d8404a'), (-.6, 3.75, 4, '#3a78c8'), (.5, 4.0, 6, '#2f9a5a')):
        stand_table(s, d, x, z, lambda c, n=n, cc=cc: chips(c, n, cc, 9))
    if others:
        s.actor(-1.25, .16, 4.35, lambda c: actor(c, 'old', T, legs=False, hl=(-30, -80), hr=(30, -84), eyes='sly', look=(.8, .2), blink=blink(T % 3, 1.1)))
        s.actor(1.3, .12, 4.3, lambda c: actor(c, 'jo', T + 1, legs=False, hl=(-30, -84), hr=(30, -80), eyes='sly', look=(-.8, .2), blink=blink(T % 2.6, .6)))
    if mabel:
        s.actor(0, .14, 4.85, lambda c: actor(c, 'mabel', T, legs=False, **(mabel_args or {})))
    s.actor(0, 3.15, 3.6, lambda c: lamp(c, 3 * sin(T * 1.6)), 2)
    return d


def night(c, t, T, d, w):
    cam = path(t, (0, (.35, 3.3, .3, -4, -14, 6, 1250)), (d, (.75, 1.95, 1.0, -11, -9, 0, 1420)))
    s = Scene(cam)
    poker(s, t, T, mabel_args=dict(hl=(-22, -92), hr=(20, -92), el=1, er=-1, eyes='sly', mouth='flat', held=lambda c: fan(c, (0, -86), 4, True)))
    s.actor(-.05, .12, 2.35, lambda c: from_back(c, T))
    s.draw(c, 3.4, 4)
    light(c, 'lamp')
    motes(c, T)


def from_back(c, t):
    """you, seen from behind on a chair"""
    k = CAST['you']
    form(c, box(-34, -112, 68, 74, 8), '#6b3423', 5)
    form(c, curve([(-14, -120), (14, -120), (27, -96), (28, -60), (-28, -60), (-27, -96)], True), k['top'], 5.6)
    for a, b in (((-10, -122), (12, -60)), ((10, -122), (-12, -60))):
        c.drawPath(poly(a, b, close=False), pen(8))
        c.drawPath(poly(a, b, close=False), pen(4.4, k['trim']))
    for x in (-24, 0, 24):
        form(c, box(x - 5, -104, 10, 66, 3), '#8a4a2c', 4)
    form(c, box(-38, -110, 76, 14, 5), '#8a4a2c', 5)
    with at(c, 0, -160 + sin(t * 2.6) * 1.2):
        form(c, oval(0, 0, 40), SKIN, 5.6, .4)
        hat(c, k)


def quiet(c, t, T, d, w):
    cam = path(t, (0, (.75, 1.95, 1.0, -11, -9, 0, 1420)), (w('calls'), (.74, 1.72, 2.2, -15, -5, 0, 1500)), (w('Quiet') + .1, (.18, 1.6, 2.5, -4, -3, 0, 1650)), (d, (.06, 1.62, 2.75, -1, -1, -2, 1800)))
    s = Scene(cam)
    poker(s, t, T, others=True, mabel_args=dict(hl=(-22, -92), hr=(20, -92), el=1, er=-1, eyes='sly', mouth='flat' if t < w('Mabel') else 'smirk', brow=.6 * ramp(t, w('Mabel'), w('Mabel') + .2),
                                                blink=blink(t, w('Quiet') + .1), held=lambda c: fan(c, (0, -86), 4, True)))
    s.actor(-.05, .12, 2.35, lambda c: from_back(c, T))
    s.draw(c, lerp(3.4, 2.2, ramp(t, 0, .8)), 4.5)
    light(c, 'lamp')
    motes(c, T)


def hand(c, t, T, d, w):
    """close-up of the four aces"""
    cam = Cam(0, 1.7, 1.2, 0, -22, 0, 1300)
    s = Scene(cam)
    poker(s, t, T, mabel=False, others=False)
    s.draw(c, .75, 3)
    a = w('aces')
    light(c, 'lamp')
    z = 1 + .10 * ramp(t, 0, d) + .16 * back(t, a, a + .16)
    if t > a:
        rays(c, W / 2, 820, 60, 1300, 20, T * 2, a=.55 * ramp(t, a, a + .15))
    rise = lerp(900, 0, back(t, 0, .4))
    with at(c, W / 2, 1210 + rise + 6 * sin(T * 2), 7.2 * z):
        for i in range(4):
            turn = ramp(t, a - .55 + i * .13, a - .37 + i * .13)            # they flip one after the other
            with at(c, 0, 0, 1, (i - 1.5) * 15 * back(t, .25, .6)):
                with at(c, 0, -62, 1, 0, max(.06, abs(cos(pi * turn)))):
                    card(c, 'A', 'shcd'[i], turn < .5)
        c.drawPath(curve([(-6, 124), (10, 80), (18, 36), (14, 6)]), pen(17))
        form(c, oval(3, 4, 19, 17), '#2a2034', 4, .3, .2)
        for i in range(4):
            c.drawPath(curve([(-13, -8 + i * 7), (-20, -8 + i * 7.5), (-24, -5 + i * 7.5)]), pen(7.4))
        c.drawPath(curve([(12, -8), (6, -24), (-4, -27)]), pen(8))
    if t > a:
        for x, y, q in ((270, 560, 0), (800, 500, .1), (540, 400, .2), (900, 800, .15)):
            u = clamp((t - a - q) / .5)
            star(c, x, y, 3.4 * sin(pi * u))


def still(c, t, T, d, w):
    """your poker face, seen from Mabel's side"""
    b = w('breathe')
    cam = path(t, (0, (.0, 1.7, 1.9, 0, -3, 0, 1500)), (d, (.0, 1.78, 2.35, 0, -2, 4, 1750)))
    s = Scene(cam)
    k = ramp(t, w('even') - .2, d)
    saloon(s, T)
    x = lambda q: .012 * sin(t * 60) * k * q
    p = ramp(t, b - .3, b + .1)
    s.actor(x(1), .22, 4.1, lambda c: aura(c, T, 220, 58, k=.95 * ramp(t, .1, .5)))
    s.actor(x(1), .22, 4.1, lambda c: actor(c, 'you', t, legs=False, hl=(-20, -78), hr=(16, -78), el=1, er=-1, eyes='wide', mouth='flat' if t < b - .3 else 'small', pupil=.5, tint='#e0457a' if k < .8 else '#a85ae0',
                                            tk=.75 * p, puffed=1.25 * p, sweat=lerp(0, 4, ramp(t, .1, 1.2)), brow=.5, held=lambda c: fan(c, (0, -66), 4, True, k=.55)))
    d2 = table(s, z=3.3)
    stand_table(s, d2, -.42, 3.3, lambda c: chips(c, 6, '#d8404a', 9))
    stand_table(s, d2, .45, 3.35, lambda c: chips(c, 8, '#3a78c8', 9))
    s.draw(c, 2.1, 4)
    light(c, 'lamp')
    if k > .2:
        lines(c, t, W / 2, 860, 30, 620, '#ffe9a8', .35 * k)
    motes(c, T)


def fold(c, t, T, d, w):
    f = w('fold')
    cam = path(t, (0, (.1, 1.62, 2.5, -1, -2, 0, 1700)), (f - .1, (.05, 1.66, 2.75, -1, -2, 0, 1850)), (f + .25, (.05, 1.72, 2.55, -1, -11, 1, 1650)), (d, (.05, 1.72, 2.6, -1, -11, 1, 1650)))
    s = Scene(cam)
    u = ramp(t, f - .05, f + .22)
    d2 = poker(s, t, T, mabel_args=dict(hl=(-24, -92), hr=lerp((20, -92), (30, -80), u), el=1, er=-1, eyes='sly' if t < f + .25 else 'closed', mouth='flat', talk=mouth(t, w('I'), w('fold', end=True)), brow=.3,
                                        held=lambda c: fan(c, (0, -86), 4, True) if u < .05 else None, blink=blink(t, .25)))
    if u >= .05:
        for i in range(4):
            y = .925 + .5 * (1 - u) ** 1.5 + i * .002
            on_table(s, d2, lerp(0, (i - 1.5) * .15, u), lerp(4.6, 3.95 + .05 * (i % 2), u), lambda c, i=i: (c.rotate(lerp(0, -40 + i * 33, u)), c.scale(.34, .34), card(c, back=True)), y)
    s.draw(c, 2.2, 4.5)
    light(c, 'lamp')
    motes(c, T)


def how(c, t, T, d, w):
    k = back(t, .02, .22)
    cam = path(t, (0, (.0, 1.75, 2.0, 0, -2, -4, 1500)), (min(.25, d * .5), (.0, 1.78, 2.15, 0, 0, 3, 1600)), (d, (.0, 1.80, 2.3, 0, 0, 4, 1600)))
    s = Scene(cam)
    saloon(s, T)
    s.actor(0, .22, 4.1, lambda c: actor(c, 'you', t, legs=False, hl=lerp((-20, -78), (-58, -128), k), hr=lerp((16, -78), (58, -128), k), el=1, er=-1, open_hand=(4, 4), eyes='wide', mouth='open', pupil=.16, hatup=34 * k, brow=1.6))
    for i in range(4):
        s.actor((-.62, -.44, .44, .62)[i] * (1 + t * .5), 1.2 + t * (2.2 + i * .3) - t * t * 4, 3.7, lambda c, i=i: (c.rotate(t * 400 + i * 50), c.scale(.4, .4), card(c, 'A', 'shcd'[i])), size=.3)
    table(s, z=3.3)
    s.draw(c, 1.5, 4)
    light(c, 'lamp')
    lines(c, t, W / 2, 800, 40, 560)


def looked(c, t, T, d, w):
    """Mabel's view: a frame around your face, then a dive into the eye"""
    o = w('Only')
    cam = path(t, (0, (.0, 1.74, 2.2, 0, -2, 0, 1600)), (o - .1, (.0, 1.76, 2.35, 0, -1, 0, 1650)), (d, (-.150, 1.798, 3.90, 0, 0, 0, 1900)))
    s = Scene(cam)
    saloon(s, T)
    s.actor(0, .22, 4.1, lambda c: actor(c, 'you', t, legs=False, hl=(-20, -78), hr=(16, -78), el=1, er=-1, eyes='wide', mouth='grit' if t < o else 'small', pupil=.45, sweat=2 * (t < o), blink=blink(t, .35),
                                         held=lambda c: fan(c, (0, -66), 4, True, k=.55)), sharp=True)
    table(s, z=3.3)
    s.draw(c, 1.8, 4)
    light(c, 'lamp')
    k = ramp(t, .1, .35) * (1 - ramp(t, o, o + .2))
    if k > 0:                       # a red cross over the face: not this
        x, y, _ = cam.see(0, 1.8, 4.1)
        n = back(t, w('face') - .05, w('face') + .15)
        if n > 0:
            for a, b in ((-1, 1), (1, 1)):
                c.drawPath(poly((x - 230 * a * n, y - 230 * b * n), (x + 230 * a * n, y + 230 * b * n), close=False), pen(64, INK, k))
                c.drawPath(poly((x - 230 * a * n, y - 230 * b * n), (x + 230 * a * n, y + 230 * b * n), close=False), pen(38, '#ff3040', k))


def aces(c):
    for i in range(4):
        with at(c, (i - 1.5) * 34, 8 + abs(i - 1.5) * 8, .72, (i - 1.5) * 11):
            card(c, 'A', 'shcd'[i])


def pupils(c, t, T, d, w):
    a = w('open')
    k = .10 + .06 * sin(t * 9) * (t < a) + .78 * back(t, a, a + .5)
    z = 1.12 - .12 * ramp(t, 0, d)
    with at(c, W / 2 * (1 - z), H * .43 * (1 - z), z):
        x, y, r = eyeball(c, k, T, (.15 * sin(t * 3), 0), lambda c: (c.drawPath(oval(0, 0, 100), glow(0, 0, 100, '#ffc84a', .55)), aces(c)) if t > w('want') - .3 else None)
        if t > a:
            rays(c, x, y, r, 1400, 22, T * 2, '#ffd97a', .5 * (1 - ramp(t, a + .2, d)))
    lids(c, max(1 - ramp(t, 0, .22), 0))


def stop(c, t, T, d, w):
    """a tiny you tries to push the pupil shut"""
    s2 = w('stop')
    k = .46 + .05 * sin(t * 21) * (t < s2) + .54 * back(t, s2, s2 + .22)
    x, y, r = eyeball(c, k, T, (0, 0))
    lose = back(t, s2, s2 + .3)
    for s in (-1, 1):
        px = x + s * (r + 122 + 18 * abs(sin(t * 11)) * (1 - ramp(t, s2, s2 + .1)))
        with at(c, px + s * 30 * lose, y + 300 - 40 * lose, 3.0, s * (-14 + 46 * lose), -s):
            actor(c, 'you', t, hl=(38, -112), hr=(42, -98), el=-1, er=-1, lean=16, eyes='squint' if t < s2 else 'wide', mouth='grit' if t < s2 else 'open', tint='#ff5a5a', tk=.4, sweat=4, hatup=24 * max(0, lose))
    if t > s2:
        rays(c, x, y, r, 1500, 24, T * 3, '#ffd97a', .55 * (1 - ramp(t, s2, d)))


def reads(c, t, T, d, w):
    cam = path(t, (0, (-1.5, 1.75, 2.5, 26, -6, -3, 1300)), (d, (-.8, 1.6, 2.9, 15, -4, 0, 1500)))
    s = Scene(cam)
    r = w('reads')
    d2 = poker(s, t, T, mabel_args=dict(hl=(-46, -88), hr=(lerp(48, 20, ramp(t, r - .2, r + .3)), -88), el=1, er=-1, eyes='sly', look=(-.6, 0), mouth='smirk', blink=blink(t, .3)))
    for i in range(4):
        on_table(s, d2, .1 + i * .11, 4.2, lambda c, i=i: (c.rotate(-20 + i * 13), c.scale(.34, .34), card(c, back=True)))
    for i, (x, n, cc) in enumerate(((-.36, 9, '#d8404a'), (-.18, 12, '#3a78c8'), (0, 8, '#2f9a5a'), (-.5, 6, '#e8b23a'))):
        u = back(t, .1 + i * .1, .4 + i * .1)
        stand_table(s, d2, x, 4.12, lambda c, n=n, cc=cc, u=u: chips(c, max(1, int(n * clamp(u))), cc, 9))
    s.draw(c, 2.2, 4)
    light(c, 'lamp')
    motes(c, T)


def away(c, t, T, d, w):
    cam = path(t, (0, (-.3, .75, .5, 3, 7, 3, 1300)), (d, (.0, 1.35, 1.5, 0, 2, 0, 1450)))
    sky(c, cam, 'night', T)
    s = Scene(cam)
    street(s, 'night')
    x = lerp(-.9, .95, clamp(t / d))
    s.actor(x, 0, 4.7, lambda c: actor(c, 'mabel', t, walk=t * 7, hl=(-30, -72), hr=(24, -122), er=1, lean=6, eyes='sly', mouth='smirk', blink=blink(t, 1.1), behind=lambda c: (c.translate(-34, -86), c.rotate(-18), sack(c, 1.05), c.rotate(18), c.translate(34, 86))), shadow=1.2)
    look = clamp((x + .3) * 1.2, -1, 1)
    s.actor(-.62, 0, 6.4, lambda c: actor(c, 'you', t, body=False, wear=barrel, hl=(-40, -122), hr=(40, -122), el=1, er=-1, eyes='wide', mouth='small', look=(look, .1), pupil=.4 + .6 * back(t, w('read') - .1, w('read') + .4), sweat=2, blink=blink(t, .8)), shadow=1.0)
    for a, z in ((-1.5, 4), (1.7, 5), (2, 7.4)):
        s.actor(a, 0, z, tuft, size=.35)
    s.draw(c, 4.2, 3.4)
    light(c, 'night')
    for s_, h in ((-1, 900), (1, 860)):         # warm windows spill into the street
        c.drawPaint(glow(W / 2 + s_ * 620, h, 520, '#ff9a3c', .28))


SHOTS = [
    dict(say='The richest gambler in the West had one rule.', draw=rich, sfx=[('coins', 0, .35), ('coins', 1.2, .25), ('whoosh', 1.75, .3)]),
    dict(say='Never watch the cards.', draw=never, sfx=[('flutter', 'cards-.3', .5), ('whoosh', 'cards-.15', .6)]),
    dict(say="Imagine you're in the saloon at midnight,", draw=night, cut='flash', sfx=[('bell', 'midnight', .16)]),
    dict(say='facing a woman everyone calls Quiet Mabel.', draw=quiet, sfx=[('whoosh', .1, .35), ('twang', 'Mabel', .4)]),
    dict(say='You pick up your hand. Four aces.', draw=hand, cut='whip', sfx=[('whoosh', 0, .4), ('flutter', 'Four-.45', .45), ('sparkle', 'aces', .4)]),
    dict(say="You don't smile. You don't even breathe.", draw=still, sfx=[('fire', 0, .35), ('riser', 'even-.2', .35)]),
    dict(say='And Mabel just says, I fold.', draw=fold, cut='whip', sfx=[('whoosh', 0, .35), ('thud', 'fold+.15', .5), ('flutter', 'fold', .4)]),
    dict(say='How?', draw=how, cut='whip', sfx=[('boing', 0, .45), ('thud', 0, .4)]),
    dict(say='She never looked at your face. Only your eyes.', draw=looked, sfx=[('buzz', 'face-.05', .28), ('whoosh', 'eyes-.2', .55)]),
    dict(say='Because when you see something you want, your pupils open wide.', draw=pupils, sfx=[('pop', .1, .3), ('sparkle', 'want-.2', .28), ('boom', 'open', .6)]),
    dict(say="You can't feel it, and you can't stop it.", draw=stop, sfx=[('squeak', .3, .25), ('squeak', .9, .25), ('boom', 'stop', .55), ('pop', 'stop+.05', .4)]),
    dict(say='So Mabel never reads the cards.', draw=reads, cut='whip', sfx=[('whoosh', 0, .35), ('chips', .15, .4), ('chips', .5, .35)]),
    dict(say='She waits, and lets your eyes read them to her.', draw=away, sfx=[('steps', .1, .3), ('steps', 1.2, .3), ('twang', 'read', .35)]),
]
