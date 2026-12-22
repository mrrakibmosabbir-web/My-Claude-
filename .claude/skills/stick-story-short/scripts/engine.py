"""Drawing engine: a real 3D camera moving through painted 2D sets, with flat stick-figure actors.

World: metres. x = right, y = up, z = away from the viewer. Actors and props are drawn in units (100 units = 1 metre),
feet at (0, 0), up is negative y. See references/engine.md for the full list."""
import functools
import math
import pathlib
import random

import skia

W, H, FPS = 1080, 1920, 30
INK = '#1d1426'
sin, cos, pi = math.sin, math.cos, math.pi


# ------------------------------------------------------------------ small helpers
def col(h, a=1.):
    h = h.lstrip('#')
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(max(0, min(1, a)) * 255))


def mix(a, b, k):
    p = [int(a.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    q = [int(b.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % tuple(int(x + (y - x) * max(0, min(1, k))) for x, y in zip(p, q))


def lite(h, k): return mix(h, '#ffffff', k)
def dark(h, k): return mix(h, '#1a0c34', k)
def clamp(x, a=0., b=1.): return max(a, min(b, x))


def ramp(t, a, b):
    u = clamp((t - a) / max(1e-6, b - a))
    return u * u * (3 - 2 * u)


def back(t, a, b):
    """0 -> 1 with a small overshoot"""
    u = clamp((t - a) / max(1e-6, b - a))
    return 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2


def lerp(a, b, k):
    return tuple(x + (y - x) * k for x, y in zip(a, b)) if isinstance(a, (tuple, list)) else a + (b - a) * k


def pen(w, color=INK, a=1.):
    return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=col(color, a), StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def fill(color, a=1., blur=0):
    p = skia.Paint(AntiAlias=True, Color=col(color, a))
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def grad(p0, p1, colors, pos=None):
    return skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [x if isinstance(x, int) else col(x) for x in colors], pos))


def glow(x, y, r, color, a=1., mode=skia.BlendMode.kPlus):
    return skia.Paint(AntiAlias=True, BlendMode=mode, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [col(color, a), col(color, a * .35), col(color, 0)], [0, .45, 1]))


def poly(*pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def curve(pts, close=False):
    """smooth line through the points"""
    p, n = skia.Path(), len(pts)
    g = (lambda i: pts[i % n]) if close else (lambda i: pts[max(0, min(n - 1, i))])
    p.moveTo(*pts[0])
    for i in range(n if close else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        p.cubicTo(b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6, c[0] - (d[0] - b[0]) / 6, c[1] - (d[1] - b[1]) / 6, *c)
    if close:
        p.close()
    return p


def oval(x, y, rx, ry=None):
    p = skia.Path()
    ry = rx if ry is None else ry
    p.addOval(skia.Rect(x - rx, y - ry, x + rx, y + ry))
    return p


def box(x, y, w, h, r=0):
    p = skia.Path()
    p.addRoundRect(skia.Rect(x, y, x + w, y + h), r, r)
    return p


def form(c, path, color, w=5., shade=.32, light=.22):
    """filled shape with soft light from the right, shade on the left and a thick outline"""
    b = path.getBounds()
    c.drawPath(path, grad((b.left(), b.top()), (b.right(), b.top() + b.height() * .25), [dark(color, shade), color, color, lite(color, light)], [0, .35, .7, 1]))
    if w:
        c.drawPath(path, pen(w))


class at:
    """with at(c, x, y, scale, rot): ..."""
    def __init__(s, c, x=0, y=0, k=1., rot=0., sx=1., sy=1.):
        s.c, s.v = c, (x, y, k, rot, sx, sy)

    def __enter__(s):
        x, y, k, r, sx, sy = s.v
        s.c.save()
        s.c.translate(x, y)
        s.c.rotate(r)
        s.c.scale(k * sx, k * sy)

    def __exit__(s, *a):
        s.c.restore()


# ------------------------------------------------------------------ text
@functools.lru_cache(None)
def face(*names):
    m = skia.FontMgr()
    for n in names:
        if str(n).lower().endswith(('.ttf', '.otf')):
            if pathlib.Path(n).exists():
                return skia.Typeface.MakeFromFile(str(n))
        else:
            f = m.matchFamilyStyle(n, skia.FontStyle(900, 5, skia.FontStyle.kUpright_Slant))
            if f:
                return f
    return skia.Typeface('Arial', skia.FontStyle.Bold())


SIGN = ('Rockwell', 'Georgia', 'Arial')
CAPTION = ('Franklin Gothic', 'Arial Black', 'Arial', 'Helvetica Neue')


def text(c, s, x, y, size, color='#ffffff', names=SIGN, stroke=0, ink=INK, center=True, spread=1.):
    f = skia.Font(face(*names), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    w = f.measureText(s)
    with at(c, x, y, 1, 0, spread):
        x0 = -w / 2 if center else 0
        if stroke:
            c.drawString(s, x0, 0, f, pen(stroke, ink))
        c.drawString(s, x0, 0, f, fill(color))
    return w * spread


# ------------------------------------------------------------------ camera and scene
class Cam:
    """position, yaw (+ = right), pitch (+ = up), roll in degrees, f = lens (bigger = closer)"""
    def __init__(s, x=0, y=1.4, z=0, yaw=0, pitch=0, roll=0, f=1500):
        s.v = (x, y, z, yaw, pitch, roll, f)
        a, b, r = (math.radians(q) for q in (yaw, pitch, roll))
        fw = (sin(a) * cos(b), sin(b), cos(a) * cos(b))
        ri = (cos(a), 0, -sin(a))
        up = (-sin(a) * sin(b), cos(b), -cos(a) * sin(b))
        s.r = tuple(p * cos(r) + q * sin(r) for p, q in zip(ri, up))
        s.u = tuple(q * cos(r) - p * sin(r) for p, q in zip(ri, up))
        s.w, s.f, s.roll = fw, f, roll

    def turn(s, v):
        return tuple(sum(p * q for p, q in zip(ax, v)) for ax in (s.r, s.u, s.w))

    def see(s, x, y, z):
        """world point -> (screen x, screen y, depth)"""
        a = s.turn((x - s.v[0], y - s.v[1], z - s.v[2]))
        d = max(a[2], 1e-3)
        return W / 2 + s.f * a[0] / d, H / 2 - s.f * a[1] / d, a[2]


def path(t, *keys):
    """camera path: path(t, (0, Cam values), (1.2, Cam values), ...) eased between the keys, with a little hand-held life"""
    k = [(a, tuple(v) + (0, 1.4, 0, 0, 0, 0, 1500)[len(v):]) for a, v in keys]
    v = k[0][1] if t <= k[0][0] else k[-1][1]
    for (a, p), (b, q) in zip(k, k[1:]):
        if a <= t <= b:
            v = lerp(p, q, ramp(t, a, b))
    v = list(v)
    v[3] += .35 * sin(t * 1.7) + .15 * sin(t * 4.1)
    v[4] += .3 * sin(t * 1.3 + 1)
    v[5] += .35 * sin(t * 1.1 + 2)
    return Cam(*v)


class Scene:
    """collect things, then draw(): far things first, blurred by their distance from the focus"""
    def __init__(s, cam):
        s.cam, s.items = cam, []

    def add(s, layer, depth, fn, sharp=False, rect=None):
        s.items.append((layer, -depth, len(s.items), fn, sharp, rect))

    def plane(s, img, o, u, v, wm, hm, layer=1, sharp=False):
        """picture on a flat surface: o = world position of its top left corner, u and v = unit vectors along width and height"""
        cam = s.cam
        q = [tuple(o[i] + u[i] * a * wm + v[i] * b * hm for i in range(3)) for a in (0, 1) for b in (0, 1)]
        z = [cam.see(*p)[2] for p in q]
        if max(z) < .15:
            return
        kx, ky = wm / img.width(), hm / img.height()
        s.add(layer, sum(max(0, d) for d in z) / 4, lambda c: s._warp(c, o, tuple(x * kx for x in u), tuple(x * ky for x in v), lambda: c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))), sharp)

    def _warp(s, c, o, u, v, fn):
        k = s.cam
        o, u, v = k.turn(tuple(p - q for p, q in zip(o, k.v))), k.turn(u), k.turn(v)
        n = 1 / max(1e-6, abs(o[2]), abs(u[2]) * 1000, abs(v[2]) * 1000)
        m = []
        for a, b, z in ((k.f, 0, W / 2), (0, -k.f, H / 2), (0, 0, 1)):
            m += [(a * q[0] + b * q[1] + z * q[2]) * n for q in (u, v, o)]
        c.save()
        c.concat(skia.Matrix.MakeAll(*m))
        fn()
        c.restore()

    def flat(s, x, y, z, fn, layer=1.5, sharp=False):
        """fn(c) drawn on a horizontal surface at height y (units, +y towards the viewer)"""
        if s.cam.see(x, y, z)[2] > .1:
            s.add(layer, s.cam.see(x, y, z)[2], lambda c: s._warp(c, (x, y, z), (.01, 0, 0), (0, 0, -.01), lambda: fn(c)), sharp)

    def actor(s, x, y, z, fn, layer=2, k=1., sharp=False, shadow=0, size=0):
        """fn(c) drawn upright, always facing the camera; shadow = width of the ground shadow in metres,
        size = radius in metres for small things, it makes the blur much faster"""
        px, py, d = s.cam.see(x, y, z)
        if d < .12:
            return

        def go(c):
            with at(c, px, py, s.cam.f / d / 100 * k, s.cam.roll):
                fn(c)
        if shadow:
            s.flat(x, y + .004, z, lambda c: c.drawPath(curve([(-22, 8), (0, 14), (22, 8), (shadow * 100, -40), (shadow * 100, -62), (0, -10)], True), fill('#2b1a66', .55, 7)))
        r = size * s.cam.f / d * k
        s.add(layer, d, go, sharp, skia.Rect(px - r, py - r, px + r, py + r) if size else None)

    def draw(s, c, focus=5., lens=5.):
        """lens = strength of the background blur, 0 = everything sharp"""
        def blur(d):
            b = min(15., abs(1 / max(d, .2) - 1 / focus) * focus * lens)
            return 0 if b < .9 else 2 if b < 3 else 5 if b < 7 else 11
        items, group = sorted(s.items, key=lambda q: q[:3]), {}
        for q in items:                     # ground and houses: one blur for the whole layer, that saves a lot of time
            if q[0] < 2:
                group.setdefault(math.ceil(q[0]), []).append(-q[1])
        group = {k: blur(sorted(v)[len(v) // 2]) for k, v in group.items()}
        run, level = [], None
        for layer, d, _, fn, sharp, rect in items:
            b = 0 if sharp else group[math.ceil(layer)] if layer < 2 else blur(-d)
            if b and rect:                  # small things get a small blurred picture of their own
                s._flush(c, run, level)
                run = []
                c.save()
                c.clipRect(rect.makeOutset(3 * b, 3 * b))
                c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(b, b, skia.TileMode.kDecal)))
                fn(c)
                c.restore()
                c.restore()
                continue
            if b != level and run:
                s._flush(c, run, level)
                run = []
            level = b
            run.append(fn)
        s._flush(c, run, level)

    @staticmethod
    def _flush(c, run, b):
        if not run:
            return
        if not b:
            for f in run:
                f(c)
            return
        q = skia.Surface(W // 2, H // 2)        # blurred things are drawn at half size: four times faster, looks the same
        k = q.getCanvas()
        k.clear(0)
        k.scale(.5, .5)
        for f in run:
            f(k)
        n = q.makeImageSnapshot()
        c.save()
        c.scale(2, 2)
        c.drawImage(n, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(ImageFilter=skia.ImageFilters.Blur(b * .5, b * .5, skia.TileMode.kClamp)))
        c.restore()


# ------------------------------------------------------------------ painted textures (made once, then reused)
def paint(w, h, fn, grain=.5):
    s = skia.Surface(int(w), int(h))
    c = s.getCanvas()
    c.clear(0)
    fn(c)
    if grain:       # brush strokes and paper grain, only where something is painted
        for fx, fy, a in ((.012, .012, .16), (.06, .06, .09)):
            sh = skia.PerlinNoiseShader.MakeFractalNoise(fx, fy, 3, 4)
            f = skia.ColorFilters.Matrix([1.6, 0, 0, 0, -.3, 1.6, 0, 0, 0, -.3, 1.6, 0, 0, 0, -.3, 0, 0, 0, 0, a * grain * 2])
            layer = skia.Paint(BlendMode=skia.BlendMode.kSrcATop)
            c.saveLayer(None, layer)
            c.drawPaint(skia.Paint(Shader=sh, ColorFilter=f, BlendMode=skia.BlendMode.kSrc))
            c.restore()
    return s.makeImageSnapshot().withDefaultMipmaps()


PX = 130        # texture pixels per metre


def window(c, x, y, w, h, glass='#1c3a78', trim='#efe3c4', lit=False):
    form(c, box(x - 9, y - 9, w + 18, h + 18, 3), trim, 5, .2, .1)
    g = ['#fff0a8', '#ffb347'] if lit else [lite(glass, .35), glass, dark(glass, .4)]
    c.drawPath(box(x, y, w, h), grad((x, y), (x + w, y + h), g))
    c.save()
    c.clipPath(box(x, y, w, h), True)
    c.drawPath(poly((x + w * .1, y + h), (x + w * .55, y), (x + w * .8, y), (x + w * .35, y + h)), fill('#ffffff', .16))
    c.restore()
    for p in (poly((x + w / 2, y), (x + w / 2, y + h), close=False), poly((x, y + h / 2), (x + w, y + h / 2), close=False)):
        c.drawPath(p, pen(9))
        c.drawPath(p, pen(4, trim))
    c.drawPath(box(x, y, w, h), pen(5))


@functools.lru_cache(None)
def facade(wm, hm, color, sign='', trim='#efe3c4', top=0, lit=False, seed=1):
    """front of a wooden house, top = 0 flat, 1 stepped, 2 gable, 3 arch"""
    r = random.Random(seed)
    w, h = wm * PX, hm * PX

    def fn(c):
        e = 95
        out = [poly((4, 14), (w - 4, 14), (w - 4, h), (4, h)),
               poly((4, e), (w * .2, e), (w * .2, 14), (w * .8, 14), (w * .8, e), (w - 4, e), (w - 4, h), (4, h)),
               poly((4, 150), (w / 2, 10), (w - 4, 150), (w - 4, h), (4, h)),
               curve([(4, h), (4, h / 2), (4, e), (w * .2, e - 10), (w * .3, 30), (w / 2, 12), (w * .7, 30), (w * .8, e - 10), (w - 4, e), (w - 4, h / 2), (w - 4, h)], True)][top]
        c.drawPath(out, grad((0, 0), (w * .3, h), [lite(color, .12), color, dark(color, .35)]))
        c.save()
        c.clipPath(out, True)
        for y in range(0, int(h), 24):
            c.drawRect(skia.Rect(0, y, w, y + 24), fill(r.choice(['#ffffff', '#000000']), r.random() * .07))
            c.drawPath(curve([(0, y), (w / 2, y + r.uniform(-2, 2)), (w, y)]), pen(2.6, dark(color, .65), .8))
        for _ in range(int(w / 26)):
            x, y = r.uniform(0, w), r.uniform(0, h)
            c.drawPath(poly((x, y), (x + r.uniform(14, 60), y), close=False), pen(3, dark(color, .5), .5))
        c.drawRect(skia.Rect(0, h - 3.1 * PX, w, h), grad((0, h - 3.1 * PX), (0, h), [col('#120828', .75), col('#120828', .15)]))
        c.restore()
        c.drawPath(out, pen(20))
        c.drawPath(out, pen(11, trim))
        n = max(1, int(wm / 1.7))
        if hm > 5:
            for i in range(n):
                window(c, w * (i + .5) / n - 38, h - 4.75 * PX, 76, 130, trim=trim, lit=lit and r.random() < .7)
        if sign:
            y = h - (5.55 if hm > 5 else 3.95) * PX
            form(c, box(w * .1, y - 48, w * .8, 86, 6), '#241a36', 6)
            c.drawPath(box(w * .1 + 9, y - 39, w * .8 - 18, 68, 4), pen(3, '#e9b93f'))
            f = skia.Font(face(*SIGN), 58)
            text(c, sign, w / 2, y + 16, 58, '#f6dfa0', spread=min(1.3, w * .7 / f.measureText(sign)))
        d = w * .5 - 58
        form(c, box(d, h - 2.35 * PX, 116, 2.35 * PX), dark(color, .45), 6)
        c.drawPath(box(d + 16, h - 2.2 * PX, 84, 120), grad((0, 0), (0, h), ['#ffcf6a', '#ff9d3c']) if lit else fill('#1a2c5c'))
        c.drawPath(box(d + 16, h - 2.2 * PX, 84, 120), pen(5))
        for x in (w * .14, w * .86 - 110):
            if x + 120 < d or x > d + 120:
                window(c, x, h - 2.1 * PX, 110, 140, trim=trim, lit=lit)
    return paint(w, h, fn)


@functools.lru_cache(None)
def planks(wm, hm, color, step=.22, seed=2, ink=True):
    """wooden boards along the width"""
    r = random.Random(seed)
    w, h = wm * PX, hm * PX

    def fn(c):
        y = 0
        while y < h:
            q = r.random()
            c.drawRect(skia.Rect(0, y, w, y + step * PX + 1), fill(mix(lite(color, .1), dark(color, .25), q)))
            for _ in range(int(w / 200)):
                x = r.uniform(0, w)
                c.drawPath(curve([(x, y + 8), (x + 60, y + 11 + r.uniform(-3, 3)), (x + r.uniform(90, 220), y + 9)]), pen(2.2, dark(color, .5), .5))
            c.drawPath(poly((0, y), (w, y), close=False), pen(4 if ink else 2.5, dark(color, .75)))
            x = r.uniform(0, w)
            c.drawPath(poly((x, y), (x, y + step * PX), close=False), pen(3, dark(color, .75)))
            y += step * PX
        if ink:
            c.drawRect(skia.Rect(0, 0, w, h), pen(11))
    return paint(w, h, fn)


@functools.lru_cache(None)
def sand(color='#dcae72', seed=5):
    r = random.Random(seed)
    w, h = 1680, 3360

    def fn(c):
        c.drawPaint(fill(color))
        for _ in range(240):
            x, y = r.uniform(0, w), r.uniform(0, h)
            c.drawPath(oval(x, y, r.uniform(50, 230), r.uniform(20, 80)), fill(r.choice([lite(color, .28), dark(color, .3), '#c98d58']), r.uniform(.05, .17), 24))
        for x in (w * .36, w * .60):
            q = curve([(x + 34 * sin(i * 1.1), i * h / 8) for i in range(9)])
            c.drawPath(q, pen(26, dark(color, .35), .35))
            c.drawPath(q, pen(6, dark(color, .6), .45))
        for _ in range(330):
            x, y, k = r.uniform(0, w), r.uniform(0, h), r.uniform(3, 10)
            c.drawPath(oval(x, y + 3, k * 1.3, k * .8), fill('#5a3a5c', .4))
            c.drawPath(oval(x, y, k * 1.2, k * .7), fill(lite(color, .25)))
            c.drawPath(oval(x, y, k * 1.2, k * .7), pen(1.8, '#6b4636', .8))
    return paint(w, h, fn, .7)


@functools.lru_cache(None)
def wallpaper(wm, hm, a='#8e1d2c', b='#b5303a', wood='#5a2a22', wins=2, door=False):
    """saloon wall: damask paper, wooden panels, night windows, swing doors"""
    w, h = wm * PX, hm * PX

    def fn(c):
        c.drawPaint(grad((0, 0), (0, h), [dark(a, .55), a, dark(a, .2)]))
        for i in range(int(w / 78) + 1):
            for j in range(int(h / 100) + 1):
                with at(c, i * 78 + (39 if j % 2 else 0), j * 100, 1):
                    c.drawPath(curve([(0, -36), (15, -10), (26, 6), (8, 16), (0, 34), (-8, 16), (-26, 6), (-15, -10)], True), fill(b, .55))
                    c.drawPath(oval(0, 0, 6, 10), fill(a))
        y = h - 1.25 * PX
        c.drawRect(skia.Rect(0, y, w, h), grad((0, y), (0, h), [wood, dark(wood, .5)]))
        for x in range(0, int(w), 112):
            form(c, box(x + 14, y + 34, 84, h - y - 66, 4), lite(wood, .06), 4)
        form(c, box(-9, y - 14, w + 18, 28), lite(wood, .16), 5)
        form(c, box(-9, h - 24, w + 18, 34), dark(wood, .2), 5)
        for i in range(wins):
            x = w * (i + .5) / wins - 76
            if door and i == wins // 2:
                x = w * .5 - 105
                c.drawRect(skia.Rect(x, h - 2.7 * PX, x + 210, h), grad((0, h - 2.7 * PX), (0, h), ['#16245e', '#3a4f9c', '#54407a']))
                c.drawPath(oval(x + 150, h - 2.3 * PX, 22), fill('#fff3cf'))
                c.drawPath(box(x, h - 2.7 * PX, 210, 2.75 * PX), pen(26, INK))
                c.drawPath(box(x, h - 2.7 * PX, 210, 2.75 * PX), pen(15, lite(wood, .2)))
                for s in (0, 1):
                    form(c, curve([(x + 9 + s * 99, h - 1.62 * PX + s * 22), (x + 55 + s * 99, h - 1.6 * PX), (x + 101 + s * 99, h - 1.45 * PX - s * 22), (x + 101 + s * 99, h - .5 * PX), (x + 9 + s * 99, h - .5 * PX)], True), '#96502c', 6)
                    for q in range(5):
                        c.drawPath(poly((x + 24 + s * 99, h - 1.3 * PX + q * 20), (x + 86 + s * 99, h - 1.3 * PX + q * 20), close=False), pen(4))
            else:
                window(c, x, h - 2.75 * PX, 152, 190, '#22367e', lite(wood, .25))
                c.drawPath(oval(x + 40, h - 2.5 * PX, 3), fill('#fff3cf'))
                c.drawPath(oval(x + 112, h - 2.2 * PX, 3), fill('#fff3cf'))
                for s in (-1, 1):
                    q = x + 76 + s * 88
                    form(c, curve([(q - 30, h - 2.95 * PX), (q + 30, h - 2.95 * PX), (q + 18 + s * 12, h - 2 * PX), (q + s * 26, h - 1.2 * PX), (q - 22 + s * 12, h - 1.25 * PX), (q - 22 + s * 6, h - 2 * PX)], True), '#5b1f58', 5)
    return paint(w, h, fn)


@functools.lru_cache(None)
def bar(wm, hm):
    """shelves with bottles"""
    w, h = wm * PX, hm * PX
    r = random.Random(8)

    def fn(c):
        c.drawPaint(fill('#38182c'))
        for j in range(3):
            y = h * (.30 + j * .25)
            x = 26
            while x < w - 50:
                k, cc = r.uniform(54, 86), r.choice(['#2f8f6a', '#c07a2a', '#8a2f4a', '#3b6fb0', '#d9b45a'])
                form(c, curve([(x, y), (x, y - k * .6), (x + 9, y - k * .8), (x + 10, y - k * 1.2), (x + 24, y - k * 1.2), (x + 25, y - k * .8), (x + 34, y - k * .6), (x + 34, y)], True), cc, 4)
                c.drawRect(skia.Rect(x + 5, y - k * .45, x + 29, y - k * .15), fill('#f3e4be'))
                x += r.uniform(44, 74)
            form(c, box(0, y, w, 18), '#8a4a2a', 5)
        form(c, box(0, h * .86, w, h * .15), '#6b3020', 6)
        c.drawRect(skia.Rect(0, 0, w, h), pen(24))
        c.drawRect(skia.Rect(0, 0, w, h), pen(13, '#8a4a2a'))
    return paint(w, h, fn)


# ------------------------------------------------------------------ sets
SKY = dict(day=['#0a5fe0', '#2f95f7', '#a5dcff', '#ffe9c4'], sunset=['#46489c', '#8a62b0', '#ff9a4a', '#ffd070'], night=['#050a3c', '#0d1f78', '#2a4ab4', '#5a6ad0'])


def sky(c, cam, when='day', t=0.):
    y = clamp(cam.see(cam.v[0] + cam.w[0] * 900, 0, cam.v[2] + cam.w[2] * 900)[1], -400, H + 600)     # horizon
    c.drawPaint(grad((0, y - 1650), (0, y), SKY[when], [0, .45, .85, 1]))
    x0 = -cam.v[3] * 16 + W / 2
    if when == 'night':
        r = random.Random(4)
        for _ in range(90):
            c.drawPath(oval((r.uniform(0, 2400) + x0) % 1500 - 200, y - r.uniform(300, 1700), r.uniform(1.5, 4)), fill('#ffffff', .4 + .5 * abs(sin(t * 2 + _))))
        c.drawPath(oval(x0 + 250, y - 1060, 230), glow(x0 + 250, y - 1060, 230, '#9fb4ff', .7))
        c.drawPath(oval(x0 + 250, y - 1060, 78), fill('#fff6dc'))
        c.drawPath(oval(x0 + 226, y - 1080, 16), fill('#e4d8c8'))
        c.drawPath(oval(x0 + 276, y - 1040, 24), fill('#e4d8c8'))
        return
    for i, (x, q, k) in enumerate(((-420, 560, 1.1), (330, 760, .9), (40, 360, .7), (700, 480, 1.2))):
        x += x0 + t * 7
        cl = box(x - 165 * k, y - q - 62 * k, 330 * k, 62 * k, 31 * k)
        for a, b, e in ((-70, 66, 56), (12, 88, 70), (92, 62, 46)):
            cl = skia.Op(cl, oval(x + a * k, y - q - b * k, e * k), skia.PathOp.kUnion_PathOp)
        c.drawPath(cl, grad((0, y - q - 120 * k), (0, y - q), ['#ffffff', '#ffffff' if when == 'day' else '#ffb27a', '#cfe6ff' if when == 'day' else '#c07ab0']))


TOWN = dict(left=[(5.2, 6.2, '#2f55c4', 'HOTEL', 1), (4.4, 4.6, '#d5b98a', 'BARBER', 0), (5.0, 6.4, '#a83232', 'FEED & SEED', 2), (4.6, 4.7, '#4a6d8c', 'STORE', 3), (5.4, 6.0, '#7a4a78', 'POST', 1)],
            right=[(5.0, 6.0, '#b8472f', 'SALOON', 3), (4.6, 4.7, '#3d6a5a', 'TAILOR', 1), (5.2, 6.3, '#d8a24a', 'BANK', 0), (4.8, 4.6, '#5a4a9c', 'DENTIST', 2), (5.0, 6.0, '#8c3b46', 'GOODS', 1)])


def street(s, when='day', z0=-3., width=4.2, town=None):
    """western street along z; the houses stand at x = -width and x = +width"""
    town = town or TOWN
    lit = when == 'night'
    g = sand()
    for i in range(-1, 5):
        for j in (-1, 0, 1):
            s.plane(g, (j * 12.9 - 6.47, 0, z0 + 25.8 * (i + 1)), (1, 0, 0), (0, 0, -1), 12.95, 25.85, 0)
    for side, houses in ((-1, town['left']), (1, town['right'])):
        z, x = z0, side * width
        for n, (wm, hm, color, sign, top) in enumerate(houses * 2):
            img = facade(wm, hm, color, sign, top=top, lit=lit, seed=n % len(houses) + (9 if side > 0 else 1))
            lay = 1 - z / 1000                    # near houses over far houses
            if side < 0:
                s.plane(img, (x, hm, z), (0, 0, 1), (0, -1, 0), wm, hm, lay)
            else:
                s.plane(img, (x, hm, z + wm), (0, 0, -1), (0, -1, 0), wm, hm, lay)
            # end wall, boardwalk, porch roof with posts
            s.plane(planks(4, hm - .7, dark(color, .5), .3), (x if side > 0 else x - 4, hm - .7, z), (1, 0, 0), (0, -1, 0), 4, hm - .7, lay - .0001)
            wd, px = '#8a5a3c', x - side * 1.35
            walk, edge = planks(wm, 1.35, wd), planks(wm, .24, dark(wd, .3), .24)
            roof = planks(wm, 1.45, dark(mix(color, '#7a5a4a', .5), .25), .24)
            u0 = z + wm
            s.plane(walk, (min(x, px), .24, z), (0, 0, 1), (1, 0, 0), wm, 1.35, lay + .0001)
            s.plane(edge, (px, .24, z if side < 0 else u0), (0, 0, 1 if side < 0 else -1), (0, -1, 0), wm, .24, lay + .0002)
            s.plane(roof, (px, 2.75, z), (0, 0, 1), (side * .92, .39, 0), wm, 1.45, lay + .0003)
            s.plane(planks(wm, .26, '#efe3c4', .3), (px, 2.8, z if side < 0 else u0), (0, 0, 1 if side < 0 else -1), (0, -1, 0), wm, .26, lay + .0005)
            for q in (.12, wm / 2, wm - .12):
                s.actor(px, .24, z + q, lambda c: (form(c, box(-9, -256, 18, 256), '#7d4a30', 5), form(c, box(-15, -256, 30, 22), '#9a6240', 5), form(c, box(-13, -18, 26, 18), '#9a6240', 5)), lay + .0004)
            z += wm + .05

    def far(c):
        c.scale(1, 1)
        for x, w, h, k in ((-2600, 1500, 900, '#e0896a'), (-700, 1300, 620, '#ee9d78'), (900, 1700, 1000, '#dd8468')):
            q = k if when == 'day' else mix(k, '#2a2a7a', .75) if when == 'night' else mix(k, '#7a3a7a', .45)
            m = curve([(x, 40), (x + w * .1, -h * .6), (x + w * .2, -h), (x + w * .5, -h * 1.02), (x + w * .8, -h), (x + w * .9, -h * .55), (x + w, 40)], True)
            c.drawPath(m, grad((0, -h), (0, 0), [lite(q, .12), q, lite(q, .4)]))
    s.actor(0, -.4, 62, far, .5)
    wires(s)


def wires(s, x=3.1, h=5.4, z0=3., step=9., n=6):
    """telegraph poles along the street with hanging wires"""
    for i in range(n):
        s.actor(x, 0, z0 + i * step, lambda c: (form(c, box(-8, -h * 100, 16, h * 100), '#5a3a34', 4), form(c, box(-70, -h * 100 + 24, 140, 13), '#5a3a34', 4)), 1.2)

    def go(c):
        for q in (-.62, .62):
            for i in range(-1, n - 1):
                p = [s.cam.see(x + q, h - .2 - .5 * sin(pi * k / 8), z0 + (i + k / 8) * step) for k in range(9)]
                p = [a for a in p if a[2] > .4]
                if len(p) > 1:
                    c.drawPath(poly(*[a[:2] for a in p], close=False), pen(2.6, INK, .75))
    s.add(.9, 30, go)


def tuft(c, k=1.):
    for i in range(-3, 4):
        c.drawPath(curve([(i * 2, 0), (i * 5 * k, -10 * k), (i * 9 * k, -(24 - abs(i) * 4) * k)]), pen(3.4, '#b98a35'))


def saloon(s, t=0.):
    """room 7 x 7 m, z 0..7, table at (0, 0, 3.6)"""
    s.plane(planks(7, 9, '#7c4426', .3), (-3.5, 0, 7), (1, 0, 0), (0, 0, -1), 7, 9, 0)
    s.plane(wallpaper(7, 3.8, door=True, wins=3), (-3.5, 3.8, 7), (1, 0, 0), (0, -1, 0), 7, 3.8, .3)
    s.plane(wallpaper(9, 3.8, wins=3), (-3.5, 3.8, -2), (0, 0, 1), (0, -1, 0), 9, 3.8, .3)
    s.plane(wallpaper(9, 3.8, wins=0), (3.5, 3.8, 7), (0, 0, -1), (0, -1, 0), 9, 3.8, .3)
    s.plane(bar(5, 2.3), (3.4, 3.1, 6.4), (0, 0, -1), (0, -1, 0), 5, 2.3, .31)
    s.plane(wallpaper(7, 3.8, wins=2), (3.5, 3.8, -2), (-1, 0, 0), (0, -1, 0), 7, 3.8, .3)
    s.plane(planks(9, 7, '#4a2430', .5), (-3.5, 3.8, -2), (0, 0, 1), (1, 0, 0), 9, 7, .2)
    for z in (0, 2, 4, 6):
        s.plane(planks(7, .3, '#6b3826', .3), (-3.5, 3.8, z), (1, 0, 0), (0, -1, 0), 7, .3, .4)


def lamp(c, sw=0.):
    with at(c, 0, 0, 1, sw):
        c.drawPath(poly((0, -400), (0, -40), close=False), pen(5))
        form(c, box(-9, -52, 18, 22, 4), '#d9a441', 4)
        c.drawPath(oval(0, 8, 24, 20), fill('#fff6c4'))
        form(c, curve([(-62, 0), (-40, -28), (-10, -38), (10, -38), (40, -28), (62, 0), (0, 7)], True), '#e8c06a', 5)
        c.drawPath(oval(0, 6, 150, 130), glow(0, 6, 150, '#ffcf70', .55))


def table(s, x=0, z=3.6, r=.95, h=.92):
    def top(c, q=0):
        c.drawPath(oval(0, 0, r * 100 + 3), fill(INK))
        c.drawPath(oval(0, 0, r * 100), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(0, 0), r * 110, [col('#d88a48'), col('#b5622e'), col('#6e3026')], [0, .55, 1])))
        c.save()
        c.clipPath(oval(0, 0, r * 100), True)
        for i in range(-5, 6):
            c.drawPath(poly((i * 19, -120), (i * 19, 120), close=False), pen(1.6, '#4a1c1e', .8))
            c.drawPath(curve([(i * 19 + 7, -90), (i * 19 + 10, -20), (i * 19 + 6, 60)]), pen(1, '#5a2420', .6))
        c.restore()
        c.drawPath(oval(0, 0, r * 100 - 5), pen(1.4, '#f3b878', .6))
    d = s.cam.see(x, h, z)[2]
    s.actor(x, 0, z, lambda c: (form(c, box(-13, -88, 26, 88), '#5a2a22', 5), form(c, curve([(-50, 0), (-20, -20), (20, -20), (50, 0)], True), '#5a2a22', 5)), 1.6)
    for i in range(7):
        s.flat(x, h - .07 + i * .011, z, lambda c: (c.drawPath(oval(0, 0, r * 100 + 3), fill(INK)), c.drawPath(oval(0, 0, r * 100), fill('#5e2a22'))), 2)
        s.items[-1] = (2, -d, s.items[-1][2], s.items[-1][3], False, s.items[-1][5])
    s.flat(x, h, z, top, 2)
    s.items[-1] = (2, -d, s.items[-1][2], s.items[-1][3], False, s.items[-1][5])
    return d


def on_table(s, d, x, z, fn, h=.922):
    """something lying on the table; d = value returned by table()"""
    s.flat(x, h, z, fn, 2)
    s.items[-1] = (2, -d + 1e-4, s.items[-1][2], s.items[-1][3], False, s.items[-1][5])


def stand_table(s, d, x, z, fn, h=.922, k=1.):
    """something standing on the table"""
    s.actor(x, h, z, fn, 2, k)
    s.items[-1] = (2, -d + 2e-4 - z * 1e-6, s.items[-1][2], s.items[-1][3], False, s.items[-1][5])


# ------------------------------------------------------------------ props
def suit(c, k, x=0, y=0, s=1., color=None):
    color = color or ('#d3202e' if k in 'hd' else INK)
    with at(c, x, y, s):
        if k == 'd':
            c.drawPath(poly((0, -13), (9, 0), (0, 13), (-9, 0)), fill(color))
        elif k == 'h':
            p = skia.Path()
            p.moveTo(0, 13)
            p.cubicTo(-22, -3, -9, -20, 0, -7)
            p.cubicTo(9, -20, 22, -3, 0, 13)
            c.drawPath(p, fill(color))
        elif k == 's':
            c.drawPath(curve([(0, -13), (7, -5), (13, 3), (6, 9), (0, 4), (-6, 9), (-13, 3), (-7, -5)], True), fill(color))
            c.drawPath(poly((0, 0), (6, 14), (-6, 14)), fill(color))
        else:
            for a, b in ((0, -7), (-7, 3), (7, 3)):
                c.drawPath(oval(a, b, 6.4), fill(color))
            c.drawPath(poly((0, 0), (6, 14), (-6, 14)), fill(color))


def card(c, rank='A', k='s', back=False, w=60, h=86, ink=4.):
    """playing card, centre at 0,0"""
    if back:
        form(c, box(-w / 2, -h / 2, w, h, 6), '#c42a3c', ink, .15)
        c.drawPath(box(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12, 3), pen(2, '#ffe2b0'))
        for i in range(-2, 3):
            for j in range(-3, 4):
                if abs(i * 9) < w / 2 - 9 and abs(j * 10) < h / 2 - 10:
                    c.drawPath(poly((i * 9, j * 10 - 4), (i * 9 + 3.4, j * 10), (i * 9, j * 10 + 4), (i * 9 - 3.4, j * 10)), fill('#ffe2b0'))
        return
    form(c, box(-w / 2, -h / 2, w, h, 6), '#fff8ea', ink, .10, 0)
    cc = '#d3202e' if k in 'hd' else INK
    for r in (0, 180):
        with at(c, 0, 0, 1, r):
            text(c, rank, -w / 2 + 12, -h / 2 + 20, 18, cc, CAPTION)
            suit(c, k, -w / 2 + 12, -h / 2 + 30, .48)
    suit(c, k, 0, 0, 1.45)


def coin(c, a=0., r=12):
    """gold coin turning around its axis, a = angle"""
    k = max(.14, abs(cos(a)))
    with at(c, 0, 0, 1, 0, k):
        form(c, oval(0, 0, r), '#ffc52e', 3.4, .2, .5)
        c.drawPath(oval(0, 0, r * .66), pen(1.8, '#a8650c'))
        text(c, '$', 0, r * .42, r * 1.15, '#a8650c')


def sack(c, k=1.):
    with at(c, 0, 0, k):
        form(c, curve([(-14, -62), (-34, -46), (-46, -16), (-34, 0), (34, 0), (46, -16), (34, -46), (14, -62)], True), '#cfa268', 5)
        form(c, curve([(-14, -62), (-24, -82), (-8, -76), (0, -84), (10, -76), (24, -82), (14, -62)], True), '#cfa268', 5)
        c.drawPath(poly((-15, -62), (15, -62), close=False), pen(8, '#7a4a26'))
        text(c, '$', 0, -12, 46, '#4a2c1a')
        c.drawPath(curve([(-30, -34), (-34, -20), (-30, -10)]), pen(4, '#ffe6b0', .7))


def chips(c, n=5, color='#d8404a', w=15):
    for i in range(n):
        y = -i * 5.4
        c.drawPath(oval(0, y, w, 5.6), fill(INK))
        c.drawPath(box(-w, y - 5, 2 * w, 5), fill(INK))
        c.drawPath(oval(0, y, w - 1.6, 4.2), fill(dark(color, .3)))
        c.drawPath(oval(0, y - 4, w - 1.2, 4.6), fill(color))
        for a in (-.7, 0, .7):
            c.drawPath(oval(a * w, y - 1, 2, 2.2), fill('#fff4dc'))
    c.drawPath(oval(0, -(n - 1) * 5.4 - 4, w * .5, 2.4), pen(1.5, '#fff4dc'))


def barrel(c):
    """wooden barrel to wear, top edge at -128"""
    form(c, curve([(-36, -126), (-44, -90), (-36, -52), (36, -52), (44, -90), (36, -126)], True), '#a5622e', 5)
    for x in (-22, -7, 8, 23):
        c.drawPath(curve([(x, -126), (x * 1.2, -90), (x, -52)]), pen(2.6))
    for y, w in ((-113, 40), (-66, 40)):
        form(c, box(-w, y, 2 * w, 9, 3), '#8b93a8', 4)


# ------------------------------------------------------------------ effects
def drop(c, x, y, k=1., rot=0.):
    with at(c, x, y, k, rot):
        form(c, curve([(0, -13), (6, -2), (6, 5), (0, 10), (-6, 5), (-6, -2)], True), '#8fdcf5', 3, .1, .5)


def puff(c, u, n=7, r=60, color='#f0d6a8', seed=1):
    """dust cloud, u = 0..1 life"""
    q = random.Random(seed)
    for i in range(n):
        a, k = q.uniform(pi, 2 * pi), q.uniform(.5, 1)
        c.drawPath(oval(cos(a) * r * k * (.4 + u), sin(a) * r * .5 * k * (.3 + u), r * .32 * k * (.5 + u)), fill(color, .75 * (1 - u), 5))


def aura(c, t, h=230, w=62, color='#ffc21e', k=1.):
    """golden power flames around an actor (feet at 0,0)"""
    for lay, (cc, a, s) in enumerate(((color, .5, 1.25), ('#ffe36a', .65, 1.), ('#fff8d0', .5, .75))):
        pts = [(-w * s, 0)]
        for i in range(13):
            u = i / 12
            env = sin(pi * u) ** .55
            tip = (1 if i % 2 else .68) + .14 * sin(t * 17 + i * 2.1 + lay)
            pts.append((w * s * (u * 2 - 1) * 1.15 + 7 * sin(t * 13 + i), -h * s * env * tip * .95))
        pts.append((w * s, 0))
        c.drawPath(curve(pts, True), skia.Paint(AntiAlias=True, Color=col(cc, a * k), BlendMode=skia.BlendMode.kPlus if lay else skia.BlendMode.kSrcOver, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5 - lay)))
    r = random.Random(3)
    for i in range(16):
        u = (t * r.uniform(.9, 1.7) + r.random()) % 1
        c.drawPath(oval(r.uniform(-1.4, 1.4) * w, -u * h * 1.15, r.uniform(1.5, 4) * (1 - u * .5)), fill('#fff0a0', k * (1 - u)))


def rays(c, x, y, r0, r1, n=18, t=0., color='#fff2b0', a=.6):
    p = skia.Path()
    for i in range(n):
        g, w = i * 2 * pi / n + t * .25, pi / n * .42
        p.moveTo(x + cos(g - w) * r0, y + sin(g - w) * r0)
        p.lineTo(x + cos(g - w) * r1, y + sin(g - w) * r1)
        p.lineTo(x + cos(g + w) * r1, y + sin(g + w) * r1)
        p.lineTo(x + cos(g + w) * r0, y + sin(g + w) * r0)
        p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r1, [col(color, a), col(color, a * .4), col(color, 0)], [0, .5, 1])))


def lines(c, t, x=W / 2, y=H / 2, n=46, r=520, color='#ffffff', a=.55):
    """comic speed lines towards a point"""
    q = random.Random(int(t * 15))
    for _ in range(n):
        g, k = q.uniform(0, 2 * pi), q.uniform(1, 1.5)
        c.drawPath(poly((x + cos(g) * r * k, y + sin(g) * r * k * 1.4), (x + cos(g - .012) * 1500, y + sin(g - .012) * 1500), (x + cos(g + .012) * 1500, y + sin(g + .012) * 1500)), fill(color, a))


def star(c, x, y, k=1., a=1.):
    with at(c, x, y, k):
        c.drawPath(oval(0, 0, 30), glow(0, 0, 30, '#fff2b0', .8 * a))
        c.drawPath(curve([(0, -26), (2, -2), (26, 0), (2, 2), (0, 26), (-2, 2), (-26, 0), (-2, -2)], True), fill('#ffffff', a))


def light(c, when):
    """colour of the whole picture: day, sunset, night, lamp (inside)"""
    k = dict(day=('#ffffff', '#ffe8c8', '#7a5ac0', .30), sunset=('#ffd9a8', '#ffb070', '#4a2a8a', .55), night=('#7688e8', '#5468d8', '#0a0c40', .75), lamp=('#ffe0b4', '#e0906a', '#2a0c3c', .85))[when]
    c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kMultiply, Shader=skia.GradientShader.MakeRadial(skia.Point(W / 2, H * .46), 1250, [col(k[0]), col(mix('#ffffff', k[1], .8)), col(mix('#ffffff', k[2], k[3]))], [0, .55, 1])))


def motes(c, t, color='#fff2c8', n=26, a=.5):
    r = random.Random(11)
    for i in range(n):
        x, y = (r.uniform(0, W) + t * r.uniform(-25, 25)) % W, (r.uniform(0, H) - t * r.uniform(8, 40)) % H
        c.drawPath(oval(x, y, r.uniform(1.5, 4.5)), fill(color, a * (.4 + .6 * abs(sin(t * 1.5 + i)))))


# ------------------------------------------------------------------ actors
CAST = {
    'you': dict(top='#ff8a1f', trim='#5a2c1c', hat='bowler', hatc='#6d4428', band='#e8b23a', vest='braces', brow='#3a2018'),
    'mabel': dict(top='#7a2f8f', trim='#35c0b0', hat='wide', hatc='#8c1f45', band='#35c0b0', vest='coat', hair='#2a1a30', lash=1, brow='#2a1a30'),
    'old': dict(top='#4f7fc0', trim='#263a6a', hat='slouch', hatc='#8a7a5a', band='#4a3a2a', vest='braces', beard='#e8e2d4', brow='#b8b0a0'),
    'jo': dict(top='#3f9a5a', trim='#1f4a34', hat='slouch', hatc='#3a3448', band='#c9483a', vest='plain', stache='#5a2c1c', brow='#5a2c1c'),
}
SKIN = '#fffaf2'


def limb(c, a, b, l0, l1, side, w=8.5, color=INK):
    """arm or leg with an elbow; returns the end point"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = min(math.hypot(dx, dy), (l0 + l1) * .998) or 1e-3
    g = math.atan2(dy, dx)
    b = (a[0] + cos(g) * d, a[1] + sin(g) * d)
    q = math.acos(clamp((l0 ** 2 + d ** 2 - l1 ** 2) / (2 * l0 * d), -1, 1)) * side
    e = (a[0] + cos(g + q) * l0, a[1] + sin(g + q) * l0)
    p = skia.Path()
    p.moveTo(*a)
    p.quadTo(*e, *b)
    c.drawPath(poly(a, e, b, close=False), pen(w, color))
    return b


def fist(c, x, y, r=8., fingers=0, rot=0.):
    c.drawPath(oval(x, y, r), fill(INK))
    for i in range(fingers):
        g = math.radians(rot + (i - (fingers - 1) / 2) * 26)
        c.drawPath(poly((x, y), (x + cos(g) * r * 2, y + sin(g) * r * 2), close=False), pen(4.4))


def hat(c, k, r=40.):
    """hat sitting on a head with radius r, centre of the head = 0,0"""
    h, b = k['hatc'], k['band']
    with at(c, 0, -r * .56, r / 40):
        if k['hat'] == 'bowler':
            form(c, curve([(-27, 0), (-27, -20), (-14, -36), (14, -36), (27, -20), (27, 0)], True), h, 5)
            form(c, box(-28, -10, 56, 10), b, 3.6)
            form(c, curve([(-50, -6), (-42, 2), (0, 6), (42, 2), (50, -6), (40, -3), (0, -1), (-40, -3)], True), h, 5)
        elif k['hat'] == 'wide':
            form(c, curve([(-24, 0), (-25, -30), (-10, -38), (0, -33), (10, -38), (25, -30), (24, 0)], True), h, 5)
            c.drawPath(curve([(16, -8), (34, -40), (58, -56), (78, -48)]), pen(17))
            c.drawPath(curve([(16, -8), (34, -40), (58, -56), (78, -48)]), pen(9, k['trim']))
            c.drawPath(curve([(16, -8), (34, -40), (58, -56), (78, -48)]), pen(2, lite(k['trim'], .6)))
            form(c, box(-25, -13, 50, 12), b, 3.6)
            form(c, curve([(-76, -8), (-50, 5), (0, 8), (50, 5), (76, -8), (46, -4), (0, -1), (-46, -4)], True), h, 5)
        else:
            form(c, curve([(-24, 0), (-28, -26), (-12, -34), (0, -27), (14, -35), (28, -24), (24, 0)], True), h, 5)
            form(c, box(-25, -10, 50, 9), b, 3.6)
            form(c, curve([(-62, 4), (-40, 0), (0, 7), (44, 1), (62, -6), (40, -7), (0, -3), (-44, -6)], True), h, 5)


def head(c, who, eyes='sly', mouth='flat', look=(0, 0), brow=0., talk=0., tint=None, tk=0., pupil=.45, blink=0., hatup=0., puffed=0., sweat=0., dirt=0, t=0., r=40.):
    """eyes: sly, wide, closed, squint | mouth: flat, smile, smirk, grit, open, small | talk 0..1 opens the mouth | tint, tk: face colour"""
    k = CAST[who]
    skin = mix(SKIN, tint, tk) if tint else SKIN
    if k.get('hair'):
        for s in (-1, 1):
            form(c, curve([(s * 26, -24), (s * 44, -6), (s * 46, 20), (s * 36, 36), (s * 30, 20), (s * 34, 0)], True), k['hair'], 5)
    P = curve([(0, -r), (r * .72, -r * .7), (r * (1 + puffed * .1), 0), (r * (.74 + puffed * .3), r * .7), (0, r), (-r * (.74 + puffed * .3), r * .7), (-r * (1 + puffed * .1), 0), (-r * .72, -r * .7)], True)
    c.drawPath(P, grad((-r, r * .4), (r, -r * .3), [mix(skin, '#8d7bd8', .42), skin, lite(skin, .5)], [0, .45, 1]))
    c.save()
    c.clipPath(P, True)
    c.drawPath(oval(0, -r * 1.02, r * 1.25, r * .62), fill('#6a62c0', .30, 3))
    if puffed:
        for s in (-1, 1):
            c.drawPath(oval(s * r * .72, r * .42, r * .42), fill('#ff4a5a', .5 * puffed, 6))
    if dirt:
        for x, y, q in ((-20, 14, 9), (16, 24, 7), (22, -6, 6)):
            c.drawPath(oval(x, y, q, q * .7), fill('#a8703c', .6, 2))
    c.restore()
    c.drawPath(P, pen(5.6))
    lx, ly = look[0] * 6, look[1] * 5
    ex, ey = 14.5, -3.5
    with at(c, lx, ly):
        if k.get('beard'):
            form(c, curve([(-30, 8), (-20, 14), (0, 10), (20, 14), (30, 8), (27, 32), (12, 50), (0, 56), (-12, 50), (-27, 32)], True), k['beard'], 4.6)
        for s in (-1, 1):
            x = s * ex
            if blink > .5 or eyes == 'closed':
                c.drawPath(curve([(x - 8, ey), (x, ey + 3.4), (x + 8, ey)]), pen(3.8))
            elif eyes == 'wide':
                c.drawPath(oval(x, ey, 11.5, 12.5), fill('#ffffff'))
                c.drawPath(oval(x, ey, 11.5, 12.5), pen(3.8))
                q = 2.2 + 8 * pupil
                c.drawPath(oval(x + look[0] * 3, ey + look[1] * 3, q), fill(INK))
                c.drawPath(oval(x + look[0] * 3 + q * .3, ey + look[1] * 3 - q * .35, q * .28), fill('#ffffff'))
            elif eyes == 'squint':
                c.drawPath(poly((x - 8 * s, ey - 6), (x + 7 * s, ey), (x - 8 * s, ey + 6), close=False), pen(4))
            else:
                c.drawPath(poly((x - 9.5, ey - 3), (x + 9.5, ey - 3), close=False), pen(3.8))
                c.save()
                c.clipRect(skia.Rect(x - 12, ey - 3, x + 12, ey + 14))
                c.drawPath(oval(x + look[0] * 3, ey + .5, 5.6, 7), fill(INK))
                c.restore()
            if k.get('lash') and eyes != 'squint':
                for j in (0, 1):
                    c.drawPath(poly((x + s * (8 + j * 2), ey - 4 + j * 2), (x + s * (15 + j), ey - 10 + j * 5), close=False), pen(2.8))
            by, tilt = -20 - (5 if eyes == 'wide' else 0) - brow * 3, -brow if eyes == 'wide' else brow
            c.drawPath(curve([(x - 9, by + (2 if s < 0 else -2) * -tilt), (x, by - 3.4), (x + 9, by + (2 if s < 0 else -2) * tilt)]), pen(4.4, k['brow']))
        my = 17
        if k.get('stache'):
            form(c, curve([(0, my - 9), (12, my - 7), (22, my + 3), (10, my + 2), (0, my - 2), (-10, my + 2), (-22, my + 3), (-12, my - 7)], True), k['stache'], 3)
            my += 5
        if talk > .06:
            M = curve([(-9 - talk * 2, my), (0, my - 3), (9 + talk * 2, my), (6, my + 4 + talk * 12), (-6, my + 4 + talk * 12)], True)
            c.drawPath(M, fill('#5a1420'))
            c.save()
            c.clipPath(M, True)
            c.drawPath(oval(0, my + 6 + talk * 12, 7, 5), fill('#ff6a7a'))
            c.restore()
            c.drawPath(M, pen(3.4))
        elif mouth == 'smile':
            c.drawPath(curve([(-14, my - 2), (0, my + 7), (14, my - 2)]), pen(3.8))
        elif mouth == 'smirk':
            c.drawPath(curve([(-9, my + 2), (3, my + 4), (13, my - 4)]), pen(3.8))
        elif mouth == 'open':
            M = oval(0, my + 8, 10, 14)
            c.drawPath(M, fill('#5a1420'))
            c.drawPath(oval(0, my + 16, 6, 5), fill('#ff6a7a'))
            c.drawPath(M, pen(3.6))
        elif mouth == 'grit':
            form(c, box(-13, my - 4, 26, 12, 4), '#ffffff', 3.4, 0)
            for x in (-6.5, 0, 6.5):
                c.drawPath(poly((x, my - 4), (x, my + 8), close=False), pen(2.2))
        elif mouth == 'small':
            c.drawPath(oval(0, my + 1, 3.4, 3), fill(INK))
        else:
            c.drawPath(poly((-9, my), (9, my), close=False), pen(3.8))
        if who == 'mabel':
            c.drawPath(oval(15, my - 4, 1.8), fill(INK))
    if k.get('hair'):
        for s in (-1, 1):
            c.drawPath(oval(s * r * .98, r * .46, 4.6), fill('#ffd34a'))
            c.drawPath(oval(s * r * .98, r * .46, 4.6), pen(2.6))
    with at(c, 0, -hatup, 1, hatup * .35):
        hat(c, k, r)
    for i, (x, y, g) in enumerate(((-r * 1.02, -8, -25), (r * 1.05, -14, 25), (r * .96, 14, 40), (-r * .98, 18, -40))[:int(math.ceil(sweat))]):
        u = (t * 1.2 + i * .37) % 1
        drop(c, x + (x / r) * u * 7, y + u * 20, .55 * min(1, 3 * (1 - u)), g)


def actor(c, who, t=0., walk=None, hl=(-34, -64), hr=(34, -64), el=1, er=-1, lean=0., bob=0., legs=True, body=True, wear=None, held=None, behind=None, open_hand=(0, 0), headrot=0., **face_args):
    """whole figure, about 2 metres tall. hl, hr = hand positions, el, er = elbow direction (1/-1),
    walk = phase of a walk cycle, held(c) is drawn in front of the body, behind(c) behind it; the rest goes to head()"""
    k = CAST[who]
    br = sin(t * 2.6) * 1.2 + bob
    if walk is not None:
        br -= abs(sin(walk)) * 5
    hip, sh = -66 + br, -112 + br
    if legs:
        for i in (-1, 1):
            if walk is None:
                foot = (i * 13, -2)
            else:
                g = walk + (pi if i > 0 else 0)
                foot = (cos(g) * 30, -2 - max(0, sin(g)) * 14)
            f = limb(c, (i * 10, hip), foot, 34, 34, -1 if walk is not None else i * .2, 8)
            d = 1 if walk is not None else i
            c.drawPath(poly((f[0], f[1]), (f[0] + d * 12, f[1] + 1), close=False), pen(9))
    c.save()
    c.translate(0, hip)
    c.rotate(lean)
    c.translate(0, -hip)
    if behind:
        behind(c)
    if body:
        limb(c, (-19, sh + 7), hl, 34, 34, el, 8.5)
        B = curve([(-14, sh - 8), (0, sh - 12), (14, sh - 8), (25, sh + 14), (27, hip - 8), (20, hip + 6), (0, hip + 9), (-20, hip + 6), (-27, hip - 8), (-25, sh + 14)], True)
        form(c, B, k['top'], 5.6)
        c.save()
        c.clipPath(B, True)
        v = k['vest']
        if v == 'braces':
            for s in (-1, 1):
                c.drawPath(curve([(s * 8, sh - 14), (s * 14, sh + 18), (s * 15, hip + 8)]), pen(8, INK))
                c.drawPath(curve([(s * 8, sh - 14), (s * 14, sh + 18), (s * 15, hip + 8)]), pen(4.4, k['trim']))
        elif v == 'coat':
            c.drawPath(poly((-9, sh - 14), (9, sh - 14), (3, hip + 10), (-3, hip + 10)), fill('#fff3dc'))
            for s in (-1, 1):
                c.drawPath(curve([(s * 9, sh - 14), (s * 6, sh + 20), (s * 3, hip + 10)]), pen(5))
                c.drawPath(curve([(s * 16, sh - 14), (s * 14, sh + 18), (s * 10, hip + 10)]), pen(2.6, k['trim']))
            for y in (sh + 4, sh + 18, sh + 32):
                c.drawPath(oval(0, y, 2.2), fill(k['trim']))
        else:
            for y in (sh + 4, sh + 18, sh + 32):
                c.drawPath(oval(0, y, 2.6), fill('#fff3dc'))
        c.drawRect(skia.Rect(-40, hip - 8, 40, hip + 2), fill('#2f1c22'))
        c.restore()
        c.drawPath(B, pen(5.6))
        form(c, box(-7, hip - 10, 14, 13, 3), '#e8b23a', 3)
    if wear:
        wear(c)
    if not body or wear:
        limb(c, (-24, sh + 7), hl, 34, 34, el, 8.5)
    with at(c, 0, sh - 44, 1, headrot):
        head(c, who, t=t, **face_args)
    if held:
        held(c)
    e = limb(c, (19 if not wear else 24, sh + 7), hr, 34, 34, er, 8.5)
    fist(c, *e, fingers=open_hand[1], rot=-60)
    d = math.hypot(hl[0] + 19, hl[1] - sh - 7)
    q = min(1, 67.8 / max(d, 1))
    fist(c, -19 + (hl[0] + 19) * q, sh + 7 + (hl[1] - sh - 7) * q, fingers=open_hand[0], rot=-120)
    c.restore()


def eyeball(c, open_=.5, t=0., look=(0, 0), show=None):
    """macro shot of one eye filling the frame, open_ = pupil 0..1, show(c) = reflection drawn in the pupil"""
    c.drawPaint(grad((0, 0), (W, H), ['#fffdf6', '#fff3e4', '#d9cdf0']))
    x, y = W / 2 + look[0] * 60, H * .43 + look[1] * 60
    for i in range(16):
        g = i * 2 * pi / 16 + .2
        c.drawPath(curve([(x + cos(g) * 920, y + sin(g) * 1200), (x + cos(g + .06) * 720, y + sin(g + .05) * 860), (x + cos(g - .03) * 560, y + sin(g - .04) * 600)]), pen(5, '#ff8a8a', .45))
    R = 440
    c.drawPath(oval(x, y + 14, R + 40), fill('#6a5ac0', .30, 28))
    c.drawPath(oval(x, y, R), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), R, [col('#ffd257'), col('#e88a24'), col('#8a3c14'), col('#4a1c18')], [.15, .5, .88, 1])))
    r = random.Random(2)
    rp = 120 + 255 * open_
    for i in range(120):
        g = i * 2 * pi / 120 + r.uniform(-.02, .02)
        c.drawPath(poly((x + cos(g) * rp, y + sin(g) * rp), (x + cos(g) * r.uniform(max(rp, 330), 432), y + sin(g) * r.uniform(max(rp, 330), 432)), close=False), pen(r.uniform(2, 6), r.choice(['#fff0a0', '#a84a14', '#ffb440']), .55))
    c.drawPath(oval(x, y, R), pen(26))
    c.drawPath(oval(x, y, rp), fill(INK))
    c.drawPath(oval(x, y, rp + 9), pen(7, '#5a2010', .8))
    if show:
        c.save()
        c.clipPath(oval(x, y, rp - 6), True)
        with at(c, x, y, rp / 100):
            show(c)
        c.restore()
    c.drawPath(oval(x + 190, y - 230, 74, 58), fill('#ffffff', .95))
    c.drawPath(oval(x - 220, y + 210, 34, 26), fill('#ffffff', .6))
    return x, y, rp


def lids(c, k):
    """eyelids over the macro eye, k = 0 open .. 1 closed"""
    for s in (-1, 1):
        y = H * .43 + s * lerp(1500, 0, k)
        q = curve([(-100, y), (W * .25, y + s * -120 * (1 - k)), (W / 2, y + s * -10), (W * .75, y + s * -120 * (1 - k)), (W + 100, y), (W + 100, y + s * 2600), (-100, y + s * 2600)], True)
        form(c, poly((-100, y), (W / 2, y + s * 60 * (1 - k)), (W + 100, y), (W + 100, y + s * 2600), (-100, y + s * 2600)), '#ffeedd', 26, .12, 0)
