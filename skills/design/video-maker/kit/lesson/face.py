"""Worked example of a lesson scene: "How does your phone know your face after a haircut?"

One picture that keeps changing: face -> one line across it -> a curve -> one number -> a limit.
Every curve and gap is computed from a 3D face mesh, so nothing on screen is drawn by guess.
The mesh is MediaPipe's canonical face model (Apache 2.0). The noise, the second face and the limit are made up
for teaching and labelled as a simplified model on screen.

    python3 face.py out.mp4            full film
    python3 face.py sheet.png 2 8 13   frames at these seconds, on one sheet
"""
import math, os, subprocess, sys
import cairo
import numpy as np
from scipy.interpolate import LinearNDInterpolator

W, H, FPS, END = 1920, 1080, 60, 31.0
INK, BLUE, RED, HAIR = (.07, .07, .08), (.04, .36, .95), (.86, .16, .13), (.20, .13, .10)
FONT = "Inter"
here = os.path.dirname(os.path.abspath(__file__))

# ---------- data ----------
lines = open(os.path.join(here, "canonical_face_model.obj")).read().splitlines()
V = np.array([l.split()[1:4] for l in lines if l.startswith("v ")], float)                    # cm
F = np.array([[int(p.split("/")[0]) - 1 for p in l.split()[1:4]] for l in lines if l.startswith("f ")])
LIPS = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]
MOUTH = [61, 78, 191, 80, 81, 82, 13, 312, 311, 310, 415, 308, 291]
EYES = [[33, 246, 161, 160, 159, 158, 157, 173, 133, 155, 154, 153, 145, 144, 163, 7],
        [263, 466, 388, 387, 386, 385, 384, 398, 362, 382, 381, 380, 374, 373, 390, 249]]
BROWS = [[70, 63, 105, 66, 107, 55, 65, 52, 53, 46], [300, 293, 334, 296, 336, 285, 295, 282, 283, 276]]

# a different person: narrower and longer face, narrow chin, wider mouth and nose, nose sticks out more
V2 = V * [.84, 1.09, 1.0]
V2[:, 0] *= 1 - .20 * np.clip(-(V[:, 1] + 3) / 6, 0, 1) * np.clip(np.abs(V[:, 0]) / 4, 0, 1)
V2[:, 0] += .45 * np.tanh(V[:, 0]) * np.exp(-(((V[:, 1] + 1.5) / 1.6) ** 2)) * np.exp(-(V[:, 0] / 2.2) ** 2)
V2[:, 2] += 1.2 * np.exp(-((V[:, 0] / 1.8) ** 2 + ((V[:, 1] + .6) / 2.6) ** 2)) - .05 * np.abs(V[:, 0])

SLICE_Y = -0.9                      # the line across the nose and cheeks
EDGE = 5.8
xs = np.linspace(-EDGE, EDGE, 221)


def depth_along(mesh):
    return LinearNDInterpolator(mesh[:, :2], mesh[:, 2])(xs, np.full_like(xs, SLICE_Y))


rng = np.random.default_rng(4)
noise = np.convolve(rng.normal(size=xs.size + 24), np.hanning(25) / np.hanning(25).sum(), "valid")
stored = depth_along(V)
again = stored + noise / np.abs(noise).mean() * .06      # same face, 0.6 mm of scan error
other = depth_along(V2)
again, other = (c - c.mean() + stored.mean() for c in (again, other))   # same distance from the phone
gap = lambda c: float(np.mean(np.abs(c - stored))) * 10   # mm, the shaded area in the chart
GAP_SAME, GAP_OTHER, LIMIT = gap(again), gap(other), 2.0


# ---------- helpers ----------
def seg(t, a, b):
    p = min(1, max(0, (t - a) / (b - a)))
    return p * p * (3 - 2 * p)


def mix(a, b, p):
    return tuple(x + (y - x) * p for x, y in zip(a, b))


def text(c, s, x, y, size, col=INK, align="left", bold=False, a=1):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(s).x_advance
    c.move_to(x - {"left": 0, "center": w / 2, "right": w}[align], y)
    c.set_source_rgba(*col, a)
    c.show_text(s)
    c.new_path()          # cairo leaves a point behind, which joins up with the next dot
    return w


# ---------- the head ----------
CX, CY, S = 520, 452, 29


def head(c, t):
    yaw = math.radians(15) * math.sin(t * .75) * (1 - seg(t, 9.5, 11.5))
    cut, swap = seg(t, 4.3, 5.8), seg(t, 20.2, 21.6)
    mesh = V + (V2 - V) * swap
    cy_, sy_ = math.cos(yaw), math.sin(yaw)

    def proj(p):
        return CX + S * (p[..., 0] * cy_ + p[..., 2] * sy_), CY - S * p[..., 1]

    def shape(pts, z=0):
        x, y = proj(np.array([[a, b, z] for a, b in pts], float))
        c.move_to(x[0], y[0])
        for i in range(1, len(x)):
            c.line_to(x[i], y[i])
        c.close_path()

    wide, top, low = 9.9 - 1.5 * cut, 12.6 - 1.7 * cut, -12.6 + 15.2 * cut
    arc = [(wide * math.cos(a), 2.6 + (top - 2.6) * math.sin(a)) for a in np.linspace(0, math.pi, 50)]
    shape(arc + [(-wide, low + 1.2), (-wide + 1.2, low), (wide - 1.2, low), (wide, low + 1.2)], -3)   # hair behind
    c.set_source_rgb(*HAIR); c.fill()

    skin = np.array([.93, .80, .71])
    shape([(-4.2, -4), (4.2, -4), (4.3, -12), (10.5, -14.6), (-10.5, -14.6), (-4.3, -12)], -2)          # neck
    c.set_source_rgb(*(skin * .84)); c.fill()
    for side in (-1, 1):
        ex, ey = proj(np.array([side * 7.7 * (1 - .08 * swap), .6, -1.5]))
        c.save(); c.translate(ex, ey); c.scale(.8, 1.6); c.arc(0, 0, S, 0, 7); c.restore()
        c.set_source_rgb(*(skin * .9)); c.fill()

    P = mesh @ np.array([[cy_, 0, -sy_], [0, 1, 0], [sy_, 0, cy_]])
    sx, sy = CX + S * P[:, 0], CY - S * P[:, 1]
    T = P[F]
    N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    light = np.array([-.35, .45, .82]); light = light / np.linalg.norm(light)
    c.set_line_width(1)
    for i in np.argsort(T[:, :, 2].mean(1)):
        if N[i, 2] <= 0:
            continue
        c.set_source_rgb(*np.clip(skin * (.66 + .40 * max(0, N[i] @ light)), 0, 1))
        a, b, d = F[i]
        c.move_to(sx[a], sy[a]); c.line_to(sx[b], sy[b]); c.line_to(sx[d], sy[d]); c.close_path()
        c.fill_preserve(); c.stroke()

    def ring(idx, col, fill=True, width=3):
        c.move_to(sx[idx[0]], sy[idx[0]])
        for i in idx[1:]:
            c.line_to(sx[i], sy[i])
        c.set_source_rgb(*col)
        if fill:
            c.close_path(); c.fill()
        else:
            c.set_line_width(width); c.stroke()

    for e in EYES:
        ring(e, (1, 1, 1))
        mx, my = sx[e].mean(), sy[e].mean()
        c.save()
        c.move_to(sx[e[0]], sy[e[0]]); [c.line_to(sx[i], sy[i]) for i in e[1:]]; c.close_path(); c.clip()
        c.arc(mx, my, 13, 0, 7); c.set_source_rgb(*HAIR); c.fill(); c.restore()
        ring(e[:9], INK, False, 4)
    for b in BROWS:
        ring(b, HAIR)
    ring(LIPS, (.78, .47, .43)); ring(MOUTH, (.45, .22, .20), False, 3)

    # hair in front: covers the top of the forehead, and the sides while it is long
    line = [(x, 5.2 + 2.3 * (1 - (x / 8) ** 2) + .5 * math.sin(x * 1.3)) for x in np.linspace(-8, 8, 40)]
    over = [(8.4 * math.cos(a) * (1 + .12 * (1 - cut)), 5 + (top - 5) * math.sin(a)) for a in np.linspace(0, math.pi, 40)]
    shape(over + line, 1); c.set_source_rgb(*HAIR); c.fill()
    for side in (-1, 1):
        if cut < 1:
            lo = low + (4.6 - low) * cut
            shape([(side * wide * .95, 6), (side * 6.2, 7), (side * 6.9, 1 + 4 * cut), (side * 6.9, lo + .5), (side * wide * .97, lo)], 1)
            c.set_source_rgb(*HAIR); c.fill()

    # infrared dots, darker when closer
    on = seg(t, 7.0, 9.0) * (1 - .78 * seg(t, 11.3, 12.3))
    if on > 0:
        pts = np.vstack([P, T.mean(1)])
        nz = np.concatenate([np.ones(len(P)), N[:, 2]])
        z = (pts[:, 2] - pts[:, 2].min()) / np.ptp(pts[:, 2])
        r = np.hypot(pts[:, 0], pts[:, 1])
        reach = seg(t, 7.0, 9.0) * 13
        for p, zz, rr, n in zip(pts, z, r, nz):
            if n > .05 and rr < reach and p[1] < 6.2:
                c.arc(CX + S * p[0], CY - S * p[1], 2.6 + 1.2 * zz, 0, 7)
                c.set_source_rgba(*mix((.62, .80, 1), (.0, .16, .62), zz), on); c.fill()


# ---------- the chart ----------
X0, X1, Y0, Y1 = 1085, 1800, 560, 190      # screen box
px = lambda x: X0 + (x + 6.4) / 12.8 * (X1 - X0)
py = lambda z: Y0 + (z + 1) / 11 * (Y1 - Y0)


def curve(c, ys, col, upto=1.0, width=6, dash=None, a=1):
    n = max(2, int(len(xs) * upto))
    c.set_line_width(width); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_dash(dash or [])
    c.move_to(px(xs[0]), py(ys[0]))
    for i in range(1, n):
        c.line_to(px(xs[i]), py(ys[i]))
    c.set_source_rgba(*col, a); c.stroke(); c.set_dash([])


def band(c, a_, b_, col, al):
    c.move_to(px(xs[0]), py(a_[0]))
    for x, y in zip(xs, a_): c.line_to(px(x), py(y))
    for x, y in zip(xs[::-1], b_[::-1]): c.line_to(px(x), py(y))
    c.close_path(); c.set_source_rgba(*col, al); c.fill()


def chart(c, t):
    a = seg(t, 10.6, 11.6)
    if a <= 0:
        return
    draw, back, swap = seg(t, 11.8, 14.6), seg(t, 15.6, 16.6), seg(t, 20.2, 21.6)
    live = again + (other - again) * swap
    col = mix(BLUE, RED, swap)

    # the line across the face, and the point that links face and chart
    c.set_line_width(5); c.set_source_rgba(*col, a)
    c.move_to(CX - S * EDGE, CY - S * SLICE_Y); c.line_to(CX - S * EDGE + 2 * S * EDGE * max(draw, .001), CY - S * SLICE_Y); c.stroke()
    if 0 < draw < 1:
        x = xs[0] + draw * (xs[-1] - xs[0]); z = np.interp(x, xs, again)
        for cx_, cy_ in ((CX + S * x, CY - S * SLICE_Y), (px(x), py(z))):
            c.arc(cx_, cy_, 13, 0, 7); c.set_source_rgb(*BLUE); c.fill()

    c.set_source_rgba(*INK, a); c.set_line_width(2)
    c.move_to(X0, Y1 - 10); c.line_to(X0, Y0); c.line_to(X1, Y0); c.stroke()
    for v in (0, 4, 8):
        c.move_to(X0 - 8, py(v)); c.line_to(X0, py(v)); c.stroke()
        text(c, str(v), X0 - 16, py(v) + 9, 26, align="right", a=a)
    for v in (-5, 0, 5):
        c.move_to(px(v), Y0); c.line_to(px(v), Y0 + 8); c.stroke()
        text(c, str(v), px(v), Y0 + 38, 26, align="center", a=a)
    text(c, "depth (cm)", X0 - 8, Y1 - 30, 28, a=a)
    text(c, "across the face (cm)", X1, Y0 + 74, 28, align="right", a=a)

    if back > 0:
        band(c, stored, live, col, .28 * back)
        curve(c, stored, INK, 1, 4, [2, 11], back)
        text(c, "stored before", px(-6), py(9.0), 30, a=back, bold=True)
    if draw > 0:
        curve(c, live, col, draw)
        if draw >= 1:
            lab = "another person" if swap > .5 else "after the haircut"
            text(c, lab, px(-6), py(8.0), 30, col, bold=True, a=seg(t, 14.6, 15.2) if swap < .5 else abs(2 * swap - 1))


# ---------- the one number that decides ----------
AX0, AX1, AY, AMAX = 1085, 1800, 800, 10.0
gx = lambda g: AX0 + g / AMAX * (AX1 - AX0)


def axis(c, t):
    a = seg(t, 17.2, 18.0)
    if a <= 0:
        return
    lim = seg(t, 25.0, 26.2)
    if lim > 0:
        c.rectangle(AX0, AY - 58, (gx(LIMIT) - AX0) * lim, 58); c.set_source_rgba(*BLUE, .14); c.fill()
        c.set_source_rgba(*INK, lim); c.set_line_width(5); c.move_to(gx(LIMIT), AY - 98); c.line_to(gx(LIMIT), AY); c.stroke()
        text(c, "unlocks", gx(LIMIT) - 16, AY - 72, 30, BLUE, align="right", bold=True, a=lim)
        text(c, "stays locked", gx(LIMIT) + 16, AY - 72, 30, RED, bold=True, a=lim)
    c.set_source_rgba(*INK, a); c.set_line_width(2); c.move_to(AX0, AY); c.line_to(AX1, AY); c.stroke()
    for v in range(0, int(AMAX) + 1, 2):
        c.move_to(gx(v), AY); c.line_to(gx(v), AY + 8); c.stroke()
        text(c, str(v), gx(v), AY + 38, 26, align="center", a=a)
    text(c, "average gap (mm)", AX1, AY + 74, 28, align="right", a=a)
    for g, col, t0 in ((GAP_SAME, BLUE, 17.8), (GAP_OTHER, RED, 22.4)):
        p = seg(t, t0, t0 + 1.2)
        if p > 0:      # the gap leaves the chart and lands on the axis
            x, y = px(1.3) + (gx(g) - px(1.3)) * p, py(6.5) + (AY - 26 - py(6.5)) * p
            c.arc(x, y, 17, 0, 7); c.set_source_rgba(*col, min(1, p * 4)); c.fill()
            if p >= 1:
                text(c, f"{g:.1f}", x + 28, AY - 16, 32, col, bold=True, a=seg(t, t0 + 1.2, t0 + 1.5))


SAY = [(0.4, 3.9, "Your phone unlocks for this face."),
       (4.1, 6.8, "You get a haircut. Will it still unlock?"),
       (7.0, 10.6, "It projects infrared dots and reads the distance to each one. Darker is closer."),
       (10.9, 15.2, "Take one line across the face. Its depth makes a curve."),
       (15.5, 19.8, "The curve from before the haircut is almost the same, because hair is not on it."),
       (20.2, 24.6, "Now keep the hair and change the person. The curve moves."),
       (25.0, 30.8, "Two scans of you never match exactly, so the phone accepts a small enough gap.")]


def frame(c, t):
    c.set_source_rgb(1, 1, 1); c.paint()
    c.save(); c.translate((W / 2 - CX) * (1 - seg(t, 9.6, 10.8)), 0)   # moves aside when the chart needs room
    head(c, t); c.restore()
    chart(c, t); axis(c, t)
    for a, b, s in SAY:
        if a <= t < b:
            text(c, s, W / 2, 978, 44, align="center", a=min(seg(t, a, a + .3), 1 - seg(t, b - .25, b)))
    text(c, "Simplified model on a standard 3D face. Apple does not publish its exact measure.", W / 2, 1046, 24, align="center")


def image(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    frame(cairo.Context(s), t); s.flush()
    return s


if __name__ == "__main__":
    out = sys.argv[1]
    assert GAP_SAME < LIMIT < GAP_OTHER < AMAX, (GAP_SAME, LIMIT, GAP_OTHER)
    print(f"same face {GAP_SAME:.2f} mm, other person {GAP_OTHER:.2f} mm")
    if out.endswith(".png"):
        from PIL import Image
        ts = [float(x) for x in sys.argv[2:]]
        ims = [Image.frombuffer("RGB", (W, H), bytes(image(t).get_data()), "raw", "BGRX", W * 4, 1).resize((960, 540)) for t in ts]
        sheet = Image.new("RGB", (2 * 970, (len(ims) + 1) // 2 * 550), "gray")
        for i, im in enumerate(ims):
            sheet.paste(im, (i % 2 * 970, i // 2 * 550))
        sheet.save(out)
    else:
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS),
                               "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for i in range(int(END * FPS)):
            ff.stdin.write(image(i / FPS).get_data())
        ff.stdin.close(); sys.exit(ff.wait())
