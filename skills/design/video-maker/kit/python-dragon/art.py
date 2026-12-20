"""The picture: a woodblock-style sky and mountains, plain circles, and the dragon that uses the same circles."""
import math, cairo, numpy as np
from math import sin, cos, pi

W, H = 1920, 1080
INK = (.07, .10, .16)
RED, DEEP, GOLD, CREST = (.85, .22, .14), (.62, .12, .10), (.96, .74, .30), (.10, .36, .38)
rng = np.random.default_rng(7)


def surf(arr):
    """float rgba array, straight alpha, to a cairo surface"""
    a = np.clip(arr, 0, 1).astype(np.float32)
    out = np.empty(a.shape[:2] + (4,), np.uint8)
    for k, c in enumerate((2, 1, 0)):
        out[..., k] = a[..., c] * a[..., 3] * 255
    out[..., 3] = a[..., 3] * 255
    out = np.ascontiguousarray(out)
    return cairo.ImageSurface.create_for_data(out, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]), out


def grain(w, h, amount):
    """long horizontal wood grain that repeats every w pixels"""
    x, y = np.arange(w) / w * 2 * pi, np.arange(h)[:, None]
    g = np.zeros((h, w))
    for _ in range(7):
        k, f, p, a = rng.integers(1, 4), rng.uniform(.05, .35), rng.uniform(0, 7), rng.uniform(3, 14)
        g += np.sin((y + a * np.sin(k * x + p)) * f + p)
    return (g / 7 * amount)[..., None]


def sky():
    y = np.linspace(0, 1, H)[:, None, None]
    top, mid, low = np.array([.04, .15, .33]), np.array([.20, .49, .62]), np.array([.80, .88, .82])
    c = np.where(y < .45, top + (mid - top) * (y / .45) ** .9, mid + (low - mid) * np.clip((y - .45) / .38, 0, 1) ** 1.1)
    img = np.ones((H, W, 4)); img[..., :3] = c + grain(W, H, .022)
    s, keep = surf(img)
    c = cairo.Context(s)
    c.arc(1470, 330, 118, 0, 2 * pi); c.set_source_rgb(.97, .90, .68); c.fill()
    return s, keep


def ridge(w, base, height, seed, jag):
    r = np.random.default_rng(seed)
    x = np.arange(w + 1) / w * 2 * pi
    y = np.zeros(w + 1)
    for k in range(1, 26):
        y += np.abs(np.sin(k * x / 2 * 2 + r.uniform(0, 6))) * r.uniform(.4, 1) / k ** jag
    y = (y - y.min()) / (y.max() - y.min())
    return base - height * y


def layer(base, height, seed, jag, top, bottom, hatch, snow=0, w=3000):
    """one mountain range that repeats every w pixels, with cut lines down its slopes"""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, H)
    c = cairo.Context(s)
    y = ridge(w, base, height, seed, jag)
    def path():
        c.move_to(0, H)
        for x in range(0, w + 1, 3): c.line_to(x, y[x])
        c.line_to(w, H); c.close_path()
    path(); g = cairo.LinearGradient(0, base - height, 0, base + 190)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bottom); c.set_source(g); c.fill()
    c.save(); path(); c.clip()
    r = np.random.default_rng(seed + 1)
    peaks = [x for x in range(160, w - 160) if y[x] == y[x - 160:x + 161].min()]
    if snow:
        for px in peaks:
            if y[px] < base - height * .45:
                c.move_to(px - 150, y[px] - 10)
                for k in range(13):
                    c.line_to(px - 110 + k * 18.3, y[px] + snow * (.55 + .45 * (k % 2)) * (1 - abs(k - 6) / 11))
                c.line_to(px + 150, y[px] - 10); c.close_path(); c.set_source_rgb(.95, .96, .92); c.fill()
    c.set_source_rgba(*INK, hatch); c.set_line_width(2)
    for x in range(8, w - 8, 13):
        n = r.uniform(30, 150); side = 1 if y[min(w, x + 7)] > y[max(0, x - 7)] else -1
        c.move_to(x, y[x] + 6); c.curve_to(x + side * n * .10, y[x] + n * .4, x + side * n * .28, y[x] + n * .7, x + side * n * .34, y[x] + n); c.stroke()
    c.restore()
    c.move_to(0, y[0])
    for x in range(0, w + 1, 3): c.line_to(x, y[x])
    c.set_source_rgb(*INK); c.set_line_width(3.5); c.stroke()
    return s


def cloud(c, x, y, s):
    """flat banded cloud with curled ends, the way woodblock prints cut them"""
    bars = [(-150, 0, 330), (-60, -34, 250), (-210, 34, 300), (-20, 66, 220)]
    for pas in (0, 1):
        for bx, by, bw in bars:
            r = 19 * s
            X, Y, L = x + bx * s, y + by * s, bw * s
            c.new_sub_path(); c.arc(X, Y, r, pi / 2, 3 * pi / 2); c.arc(X + L, Y, r, -pi / 2, pi / 2); c.close_path()
            if pas == 0: c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
            else:
                c.set_source_rgb(.95, .96, .93); c.fill()
                c.set_source_rgb(*INK); c.set_line_width(2.2)
                c.arc(X + L - 4 * s, Y, 9 * s, -2.4, 1.9); c.stroke()


class World:
    def __init__(self):
        self.sky = sky()
        self.far = layer(890, 330, 3, 1.15, (.22, .42, .58), (.66, .80, .80), .16, snow=70)
        self.mid = layer(985, 220, 11, 1.0, (.10, .30, .42), (.38, .60, .62), .30)
        self.near = layer(1075, 170, 23, .95, (.05, .17, .25), (.09, .26, .33), .55)

    def paint(self, c, way):
        c.set_source_surface(self.sky[0]); c.paint()
        for x, y, s, v in ((1668, 205, .8, .006), (2560, 450, 1.0, .25), (3500, 470, .85, .25)):
            cloud(c, (x - way * v + 700) % 3600 - 700, y, s)
        for s, speed in ((self.far, .18), (self.mid, .45)): self.roll(c, s, way * speed)

    def front(self, c, way):
        self.roll(c, self.near, way * 1.0)

    def roll(self, c, s, d):
        w = s.get_width(); x = -(d % w)
        while x < W:
            c.set_source_surface(s, x, 0); c.paint(); x += w


def circle(c, x, y, r, a=1):
    c.arc(x, y, max(r, .1), 0, 2 * pi); c.set_source_rgba(*RED, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()


def smooth(c, pts, start=True):
    """curve through every point"""
    n = len(pts)
    if start: c.move_to(*pts[0])
    else: c.line_to(*pts[0])
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)


def wing(c, x, y, tilt, flap, size, back):
    """bat wing: four fingers from one shoulder, skin hung between their tips"""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(size, size)
    lift = flap
    tips = []
    for k, (ang, length) in enumerate(((-1.75, 300), (-2.15, 330), (-2.55, 310), (-2.95, 250))):
        a = ang * (.5 + .5 * lift) + (1 - lift) * (-.15 - 2.6 + k * -.22) * .5
        tips.append((cos(a) * length, sin(a) * length * (.25 + .75 * abs(lift)) * (1 if lift > 0 else -1)))
    elbow = (tips[0][0] * .42 + 46, tips[0][1] * .52)
    c.move_to(0, 0); c.line_to(*elbow); c.line_to(*tips[0])
    for a, b in zip(tips, tips[1:]):
        mx, my = (a[0] + b[0]) / 2 * .80, (a[1] + b[1]) / 2 * .80
        c.curve_to(mx, my, mx, my, *b)
    c.curve_to(tips[-1][0] * .6, tips[-1][1] * .4, -60, 10, -70, 20); c.close_path()
    c.set_source_rgb(*((.66, .42, .12) if back else GOLD)); c.fill_preserve()
    c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    for t in tips[1:]:
        c.move_to(*elbow); c.curve_to(elbow[0] * .7 + t[0] * .3, elbow[1] * .75 + t[1] * .25, t[0] * .8, t[1] * .7, *t); c.set_line_width(4); c.stroke()
    c.move_to(0, 0); c.line_to(*elbow); c.line_to(*tips[0]); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.move_to(0, 0); c.line_to(*elbow); c.line_to(*tips[0]); c.set_source_rgb(*(DEEP if back else RED)); c.set_line_width(8); c.stroke()
    c.restore()


def leg(c, x, y, tilt, s, sway):
    c.save(); c.translate(x, y); c.rotate(tilt + sway); c.scale(s, s)
    p = [(0, 0), (-26, 46), (-74, 62)]
    for w, col in ((30, INK), (21, RED)):
        c.move_to(*p[0]); c.curve_to(6, 30, -10, 44, *p[1]); c.line_to(*p[2]); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.stroke()
    for dx, dy in ((-34, -6), (-34, 12), (-20, 26)):
        c.move_to(-74, 56); c.curve_to(-88, 54 + dy * .2, -74 + dx, 60 + dy * .6, -78 + dx, 64 + dy); c.curve_to(-80, 72 + dy * .5, -76, 70, -70, 68); c.close_path()
        c.set_source_rgb(.95, .93, .84); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.restore()


def head(c, x, y, a, r, jaw, t):
    c.save(); c.translate(x, y); c.rotate(a); s = r / 47; c.scale(s, s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def ink(col, w=4.5): c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(w); c.stroke()
    for k, (hx, hy, L, dr) in enumerate(((-30, 16, 74, 22), (-34, -2, 92, 4), (-28, -18, 84, -16))):       # mane
        w = 7 * sin(t * 2.4 + k)
        c.move_to(hx + 20, hy - 12); c.curve_to(hx - L * .4, hy - 16 + w, hx - L * .8, hy + dr + w, hx - L, hy + dr + w * 1.6)
        c.curve_to(hx - L * .6, hy + dr + 12, hx - L * .2, hy + 18, hx + 22, hy + 14); c.close_path(); ink(CREST, 4)
    for dx in (0, 22):                                                                                       # horns
        c.move_to(-6 + dx, -38); c.curve_to(-26 + dx, -78, -66 + dx, -96, -104 + dx, -88); c.curve_to(-70 + dx, -78, -46 + dx, -54, -30 + dx, -30); c.close_path(); ink((.95, .93, .84), 4)
    c.save(); c.translate(6, 18); c.rotate(jaw)                                                              # lower jaw
    c.move_to(-20, 0); c.curve_to(10, 34, 60, 36, 112, 12); c.curve_to(118, 6, 112, 0, 104, 0); c.line_to(0, -6); c.close_path(); ink(GOLD)
    for tx in (58, 76, 94): c.move_to(tx, 2); c.line_to(tx + 5, -13); c.line_to(tx + 11, 1); c.close_path(); ink((.97, .96, .9), 2.5)
    c.restore()
    c.move_to(-46, 10); c.curve_to(-52, -34, -22, -52, 14, -48); c.curve_to(36, -46, 46, -32, 66, -28); c.curve_to(88, -34, 118, -32, 130, -14)
    c.curve_to(138, 0, 132, 14, 118, 14); c.curve_to(84, 12, 52, 20, 14, 26); c.curve_to(-14, 32, -40, 30, -46, 10); c.close_path(); ink(RED)
    for tx in (64, 84, 104): c.move_to(tx, 14); c.line_to(tx + 6, 30); c.line_to(tx + 12, 13); c.close_path(); ink((.97, .96, .9), 2.5)
    c.arc(116, -14, 5, 0, 2 * pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(8, -26); c.curve_to(20, -42, 42, -36, 50, -20); c.curve_to(36, -14, 20, -14, 8, -26); c.close_path(); ink((.99, .93, .62), 4)
    c.arc(33, -25, 6.5, 0, 2 * pi); c.set_source_rgb(*INK); c.fill()
    c.move_to(0, -36); c.curve_to(18, -56, 44, -48, 56, -30); c.set_line_width(8); c.stroke()
    for up in (-1, 1):                                                                                       # whiskers
        w = 10 * sin(t * 2 + up)
        c.move_to(122, -2); c.curve_to(150, 10 + up * 22, 96, 44 + up * 40 + w, 30, 60 + up * 44 + w * 2); c.set_line_width(7); c.set_source_rgb(*INK); c.stroke_preserve(); c.set_line_width(3); c.set_source_rgb(*GOLD); c.stroke()
    c.restore()


def dragon(c, parts, t):
    """parts are the very circles the program asked for: (x, y, r), tail first"""
    n = len(parts)
    P = np.array(parts, float)
    d = np.gradient(P[:, :2], axis=0); ang = np.arctan2(d[:, 1], d[:, 0])
    nx, ny = -np.sin(ang), np.cos(ang)          # points to the belly
    R = P[:, 2] * .92
    R[-2:] *= (.86, .62)
    back = [(P[i, 0] - nx[i] * R[i], P[i, 1] - ny[i] * R[i]) for i in range(n)]
    belly = [(P[i, 0] + nx[i] * R[i], P[i, 1] + ny[i] * R[i]) for i in range(n)]
    seam = [(P[i, 0] + nx[i] * R[i] * .34, P[i, 1] + ny[i] * R[i] * .34) for i in range(n)]
    flap = sin(t * 1.5)
    w = 28
    wing(c, P[w, 0] + 44, P[w, 1] - R[w] * .5, ang[w] + .22, .25 + .75 * flap, .92, True)
    for i, s in ((31, .9), (15, .7)): leg(c, P[i, 0] + 26, P[i, 1] + R[i] * .5, ang[i] - .1, s, .12 * sin(t * 1.5 + i))
    c.save(); c.translate(*P[0, :2]); c.rotate(ang[0])                     # tail fin
    for k in (-1, 0, 1):
        c.move_to(10, 0); c.curve_to(-20, k * 34 - 8, -66, k * 46, -96, k * 40 + 6 * sin(t * 3)); c.curve_to(-60, k * 22 + 10, -30, k * 8 + 10, 10, 6); c.close_path()
        c.set_source_rgb(*CREST); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()
    for i in range(3, n - 2):                                               # spines
        a, s = ang[i], R[i]
        bx, by = back[i]
        c.save(); c.translate(bx, by); c.rotate(a); c.move_to(17, 7); c.curve_to(8, -s * .3, -14, -s * .62, -26, -s * .8); c.curve_to(-20, -s * .4, -18, -2, -17, 7); c.close_path()
        c.set_source_rgb(*CREST); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.restore()
    def body(): smooth(c, back); smooth(c, belly[::-1], False); c.close_path()
    body(); c.set_source_rgb(*RED); c.fill()
    c.save(); body(); c.clip()
    smooth(c, seam); smooth(c, [(x + 0, y + 60) for x, y in belly[::-1]], False); c.close_path(); c.set_source_rgb(*GOLD); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(2.6)
    for i in range(n):                                                      # belly plates, then scales cut along the back
        c.move_to(*seam[i]); c.curve_to(seam[i][0] + 7, seam[i][1] + R[i] * .2, belly[i][0] + 9, belly[i][1] - R[i] * .2, *belly[i]); c.stroke()
    for i in range(1, n):
        for row in range(3):
            q = -.74 + row * .42; s = R[i] * .30
            x = P[i, 0] + nx[i] * R[i] * q + (15 if row % 2 else 0) * cos(ang[i]); y = P[i, 1] + ny[i] * R[i] * q + (15 if row % 2 else 0) * sin(ang[i])
            c.arc(x, y, s, ang[i] + pi / 2 + .25, ang[i] + 3 * pi / 2 - .25); c.set_source_rgba(*INK, .8); c.set_line_width(2.3); c.stroke()
    c.restore()
    smooth(c, seam); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    body(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for i, s in ((33, 1.05), (17, .8)): leg(c, P[i, 0] + 20, P[i, 1] + R[i] * .45, ang[i], s, .12 * sin(t * 1.5 + i + 2))
    wing(c, P[w, 0], P[w, 1] - R[w] * .45, ang[w], flap, 1.05, False)
    head(c, P[-1, 0] + 10, P[-1, 1] - 4, ang[-1] * .7, R[-1] * 1.12, .16 + .10 * sin(t * 1.3), t)


if __name__ == "__main__":
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H * 2); c = cairo.Context(s); w = World()
    for k, t in enumerate((.5, 1.7)):
        c.save(); c.translate(0, k * H); c.rectangle(0, 0, W, H); c.clip(); w.paint(c, 300 + k * 900)
        parts = [(380 + i * 30, 600 + 70 * sin(i / 6 + t), 8 + i) for i in range(40)]
        dragon(c, parts, t); w.front(c, 300 + k * 900); c.restore()
    s.write_to_png("art.png")
