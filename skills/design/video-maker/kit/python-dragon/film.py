"""A lesson where the Python on screen is run for every frame, and the picture is what it asked for.
python3 film.py cues | still 12.5 20 | film | sound   (sound redoes only the audio)"""
import sys, json, subprocess, cairo, numpy as np
from math import sin, cos, pi
from multiprocessing import Pool
import art
from art import W, H, INK
from cut import load, SR, key as norm

FPS = 60
WARM = "bass=g=2:f=180:w=0.7,treble=g=-2:f=4500:w=0.7"      # a little more low tone, a little less hiss
A = ["circle(960, 600, 30)"]
B = ["for i in range(40):", "    circle(960, 600, 30)"]
C = ["for i in range(40):", "    x = 380 + i * 30", "    circle(x, 600, 30)"]
S = ["for i in range(40):", "    x = 380 + i * 30", "    y = 600 + 70 * sin(i / 6)", "    circle(x, y, 30)"]
D = S[:2] + ["    y = 600 + 70 * sin(i / 6 + t)"] + S[3:]
E = D[:3] + ["    r = 8 + i", "    circle(x, y, r)"]
F = E[:4] + ["    dragon(x, y, r)"]
G = F[:2] + ["    y = 600 + 120 * sin(i / 6 + t)"] + F[3:]


def run(code, t=0):
    """run the program exactly as it is written on screen and collect what it draws"""
    got = []
    draw = lambda x, y, r: got.append((x, y, r))
    exec("\n".join(code), {"circle": draw, "dragon": draw, "sin": sin, "range": range, "t": t})
    return got


assert len(set(run(B))) == 1 and len(run(B)) == 40 and [p[0] for p in run(C)[:3]] == [380, 410, 440] and run(E)[0][2] == 8 and run(E)[-1][2] == 47

# ---- time: one voice line after another. The number is the silence before the line
LINES = json.load(open("lines.json"))
GAP = dict(open=.6, one=1.0, across=.8, down=.5, size=.5, want=1.1, range=1.5, why=2.0, same=2.6, count=1.1, x=.9, sums=1.3, y=1.4, seventy=.9, frozen=.9, alive=.9, r=1.3, last=1.1, under=2.2, **{"try": 1.3})
at, now = {}, 0
for k, g in GAP.items(): at[k] = now + g * .8; now = at[k] + LINES[k]["b"] - LINES[k]["a"]
to = {k: at[k] + LINES[k]["b"] - LINES[k]["a"] for k in at}
END = now + 5


def say(k, word, nth=0, end=False):
    hits = [w for w in LINES[k]["words"] if w[0] == norm(word)]
    assert len(hits) > nth, (k, word, [w[0] for w in LINES[k]["words"]])
    return at[k] + hits[nth][2 if end else 1]


def edit(lines, ops):
    """every keystroke of an edit: ('new', row, text), ('indent', row), ('swap', row, old, new), ('add', row, before, text)"""
    out, L = [], list(lines)
    for op in ops:
        if op[0] == "new":
            L.insert(op[1], ""); ind = len(op[2]) - len(op[2].lstrip())
            for k in range(ind, len(op[2]) + 1): L[op[1]] = op[2][:k]; out.append((list(L), op[1], k))
        elif op[0] == "indent": L[op[1]] = "    " + L[op[1]]; out.append((list(L), op[1], 4))
        else:
            s = L[op[1]]; old, new = ("", op[3]) if op[0] == "add" else op[2:]
            p = s.index(op[2]) ; tail = s[p + len(old):]
            for k in range(len(old) - 1, -1, -1): L[op[1]] = s[:p] + old[:k] + tail; out.append((list(L), op[1], p + k))
            for k in range(1, len(new) + 1): L[op[1]] = s[:p] + new[:k] + tail; out.append((list(L), op[1], p + k))
    return out


rng = np.random.default_rng(3)
EDITS, KEYS, STEPS = [], [], []
def type_at(t, old, ops, until):
    STEPS.append(t); steps = edit(old, ops); gaps = rng.uniform(.6, 1.4, len(steps)); gaps *= max(until - t, len(steps) * .03) / gaps.sum()
    for g, s in zip(gaps, steps): t += g; EDITS.append((t, *s)); KEYS.append(t)
    return t


WIPE0 = to["open"] + .1
RUN_A = type_at(at["one"] + .2, [], [("new", 0, A[0])], say("one", "draw")) + .15
WALL0, WALL1 = say("want", "write"), say("want", "but") - .1
type_at(WALL1 + .75, A, [("indent", 0), ("new", 0, B[0])], to["want"])
RUN_B = to["range"] + .1; STEP_B = .045
type_at(say("x", "make"), B, [("new", 1, C[1])], say("x", "start") - .35)
RUN_C = type_at(to["x"] + .05, C[:2] + [B[1]], [("swap", 2, "960", "x")], to["x"] + .7) + .2
COUNT = [say("sums", "0"), say("sums", "1"), say("sums", "2")]; REST, STEP_C = say("sums", "so"), .05
type_at(at["y"] + .9, C, [("new", 2, S[2])], say("y", "sine") + .3)
RUN_S = type_at(say("y", "sine") + .7, S[:3] + [C[2]], [("swap", 3, "600", "y")], say("y", "sine") + 1.4) + .25
type_at(say("frozen", "add"), S, [("add", 2, ")", " + t")], say("frozen", "t") + .3)
RUN_D = to["frozen"] + .1
type_at(say("r", "we") - .1, D, [("new", 3, E[3]), ("swap", 4, "30", "r")], say("r", "well", end=True) + .2)
RUN_E = say("r", "first") - .05
RUN_F = type_at(say("last", "function") - .2, E, [("swap", 4, "circle", "dragon")], say("last", "dragon") - .1) + .2
RUN_G = type_at(say("try", "change"), F, [("swap", 2, "70", "120")], say("try", "number", end=True)) + .25
RUNS = [RUN_A, RUN_B, RUN_C, RUN_S, RUN_D, RUN_E, RUN_F, RUN_G]; assert RUNS == sorted(RUNS) and [e[0] for e in EDITS] == sorted(e[0] for e in EDITS)

# what to light up in the code while it is being talked about: from, until, row, text, which one
LIGHT = [(say("across", "first"), to["across"] + .2, 0, "960"), (say("down", "second"), to["down"] + .2, 0, "600"), (say("size", "third"), to["size"] + .3, 0, "30"),
         (say("range", "range"), say("range", "and") - .1, 0, "range(40)"), (say("range", "line"), to["range"], 1, "circle(960, 600, 30)"), (say("same", "gave"), say("same", "place", end=True) + .3, 1, "960, 600"),
         (say("count", "letter"), say("count", "counter", end=True) + .3, 0, "i"), (say("x", "start"), say("x", "and", 2) - .05, 1, "380"), (say("x", "move"), to["x"], 1, "30"),
         (say("seventy", "6"), say("seventy", "70") - .1, 2, "600"), (say("seventy", "70"), say("seventy", "every") - .2, 2, "70"), (say("seventy", "every"), say("seventy", "so"), 2, "i"),
         (RUN_D, to["alive"], 2, "t"), (say("r", "8") - .3, say("r", "and", 1) - .1, 3, "8"), (say("r", "and", 1), say("r", "so") - .1, 3, "i"), (say("last", "last"), say("last", "the", 1) - .1, 4, "circle"), (RUN_G - .2, to["try"] + 1.2, 2, "120")]

ease = lambda x: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, x)))
span = lambda s, a, b, f=.25: ease((s - a) / f) * (1 - ease((s - b) / f))     # fades in at a, out after b
clock_t = lambda s: max(0, s - RUN_D) * 1.7
FONT, X0 = "JetBrains Mono", 72
WHITE, YELLOW, AQUA, PALE = (.97, .98, .96), (1, .83, .36), (.55, .93, .90), (1, .95, .78)


def size_at(s):
    if s < WIPE0 + 2: return 44
    if WALL0 < s < WALL1 + .7: return 70 - 51.5 * (ease((s - WALL0) / .9) - ease((s - WALL1) / .6))
    return 70 - 10 * ease((s - STEPS[2] + .6) / .6) - 16 * ease((s - at["y"]) / .7)


def font(c, size, bold=False): c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)


def code(c, lines, size, cur=None, light=None):
    LH = size * 1.42; Y = 54 + size; font(c, size); cw = c.text_extents("m" * 20).x_advance / 20
    lit = None
    if light and light[2] < len(lines):
        row = lines[light[2]]; p = row.find(light[3])
        while len(light[3]) == 1 and p >= 0 and ((p and row[p - 1].isalnum()) or (p + 1 < len(row) and row[p + 1].isalnum())): p = row.find(light[3], p + 1)
        if light[3] == "30" and light[2] == 1: p = row.rfind("30")
        if light[3] == "30" and light[2] == 0: p = row.rfind("30")
        if p >= 0:
            g = min(1, span(light[4], light[0], light[1], .15)); lit = (light[2], p, p + len(light[3])) if g > .5 else None
            x, y, w, h = X0 + p * cw - size * .12, Y + light[2] * LH - size * .88, len(light[3]) * cw + size * .24, size * 1.16
            c.save(); c.translate(x + w / 2, y + h / 2); c.scale(.8 + .2 * g, .8 + .2 * g); c.translate(-w / 2, -h / 2); r = size * .18
            c.new_sub_path(); c.arc(w - r, r, r, -pi / 2, 0); c.arc(w - r, h - r, r, 0, pi / 2); c.arc(r, h - r, r, pi / 2, pi); c.arc(r, r, r, pi, 1.5 * pi); c.close_path()
            c.set_source_rgba(*YELLOW, g); c.fill(); c.restore()
    for r, s in enumerate(lines):
        for k, ch in enumerate(s):
            if ch == " ": continue
            lone = not ((k and s[k - 1].isalnum()) or (k + 1 < len(s) and s[k + 1].isalnum()))
            c.set_source_rgb(*(INK if lit and lit[0] == r and lit[1] <= k < lit[2] else YELLOW if ch == "i" and lone else AQUA if ch == "t" and lone else WHITE))
            c.move_to(X0 + k * cw, Y + r * LH); c.show_text(ch)
    if cur: c.rectangle(X0 + cur[1] * cw + 1, Y + cur[0] * LH - size * .85, 4, size * 1.1); c.set_source_rgb(*WHITE); c.fill()
    return cw, Y, LH


def label(c, s, x, y, col=WHITE, size=50, a=1, left=False):
    if a <= 0: return
    font(c, size, True); w = c.text_extents(s).x_advance
    c.push_group(); c.move_to(x if left else min(max(x - w / 2, 40), W - 40 - w), y); c.text_path(s)
    c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(a)


def ruler(c, x0, y0, x1, y1, g, dash=False, col=YELLOW):
    """a measuring line that draws itself, with a tick at each end"""
    if g <= 0: return
    X, Y = x0 + (x1 - x0) * g, y0 + (y1 - y0) * g; n = np.hypot(x1 - x0, y1 - y0); u, v = -(y1 - y0) / n * 15, (x1 - x0) / n * 15
    for w, k in ((12, INK), (5, col)):
        c.set_source_rgb(*k); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if dash: c.set_dash([2, 18] if w == 5 else [2, 18])
        c.move_to(x0, y0); c.line_to(X, Y); c.stroke(); c.set_dash([])
        if not dash:
            for a, b in ((x0, y0), (X, Y)): c.move_to(a - u, b - v); c.line_to(a + u, b + v); c.stroke()


def pop(age): return 0 if age <= 0 else 1 if age > .32 else 1 + .28 * sin(age / .32 * pi) * (1 - age / .32) - (1 - ease(age / .12))


def first_circle(c, s):
    """everything that happens while all the circles still sit at 960, 600"""
    x, y, r = run(A)[0]
    n = int((s - RUN_B) / STEP_B); k = pop(s - RUN_A) * (1 + .12 * (1 - ((s - RUN_B) / STEP_B) % 1) * (0 <= n < 40))
    g = span(s, say("across", "far"), to["across"] + .2); m = ease((s - say("across", "far")) / 1.1)
    if g > 0: ruler(c, 4, y, x, y, m * g); label(c, "960", 480, y - 30, YELLOW, a=g)
    g = span(s, say("down", "far"), to["down"] + .2); m = ease((s - say("down", "far")) / .9)
    if g > 0: ruler(c, x, 4, x, y, m * g); label(c, "600", x + 80, 320, YELLOW, a=g)
    fan = ease((s - say("same", "gave")) / .7) * (1 - ease((s - at["x"] + .1) / .6))
    for q in range(40 if fan > 0 else 1): art.circle(c, x + q * 9 * fan, y - q * 6.5 * fan, r * k)
    g = span(s, say("size", "third"), to["size"] + .6, .35)
    if g > 0:                                          # a magnifying glass, because 30 is small
        X, Y, R = 1330, 660, 190 * g
        for q in (-1, 1): c.move_to(x, y + q * r); c.line_to(X, Y + q * R)
        c.set_source_rgb(*PALE); c.set_line_width(4); c.stroke()
        c.arc(X, Y, R, 0, 2 * pi); c.set_source_rgb(.26, .52, .62); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke_preserve(); c.set_source_rgb(*PALE); c.set_line_width(8); c.stroke()
        art.circle(c, X, Y, 135 * g); m = ease((s - say("size", "middle")) / .9)
        if m > 0: c.arc(X, Y, 8, 0, 2 * pi); c.set_source_rgb(*INK); c.fill(); ruler(c, X, Y, X + 133, Y, m); label(c, "30", X + 64, Y - 26, YELLOW, 46, m)
    if n >= 0 and s < at["count"]: label(c, f"{min(40, n + 1)} drawn", x, y + 110, WHITE, 52)
    i = None
    for q, w in enumerate("012"):
        if s >= say("count", w): i = q
    if i is not None:
        a, b = say("count", "keeps"), say("count", "9" if any(w[0] == "9" for w in LINES["count"]["words"]) else "39")
        if s > a: i = int(min(39, 3 + 36 * ((s - a) / max(b - a, .5)) ** 1.6))
        a = 1 - ease((s - at["x"] + .2) / .3); X, Y = x + i * 9 * fan, y - i * 6.5 * fan
        c.arc(X, Y, r * 1.28, 0, 2 * pi); c.set_source_rgba(*YELLOW, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, f"i = {i}", X - 70 - (150 if i < 10 else 180), Y + 8, YELLOW, 52, a, True)
    g = span(s, say("x", "3"), say("x", "and", 2) - .1)
    if g > 0: ruler(c, 4, y, 380, y, ease((s - say("x", "3")) / .8) * g); label(c, "380", 200, y - 30, YELLOW, a=g)


def row(c, s, t):
    """the circles once each one has its own place"""
    parts = run(C if s < RUN_S else S if s < RUN_D else D if s < RUN_E else E, t)
    m, mr = ease((s - RUN_S) / 1.1), ease((s - RUN_E) / 1.6)
    born = [COUNT[i] if i < 3 else REST + .3 + (i - 3) * STEP_C for i in range(40)]
    g0 = 1 - ease((s - RUN_C) / .35)
    if g0 > 0: art.circle(c, 960, 600, 30 * g0)
    n = sum(s >= b for b in born)
    for i, (x, y, r) in enumerate(parts[:n]): art.circle(c, x, 600 + (y - 600) * m, (30 + (r - 30) * mr) * pop(s - born[i]) if s < RUN_E else 30 + (r - 30) * mr)
    if 0 < n and s < at["y"] + .3:
        i = n - 1; label(c, f"380 + {i} * 30 = {380 + i * 30}", parts[i][0], 520, YELLOW, 50, 1 - ease((s - at["y"]) / .3))
    g = span(s, say("seventy", "6"), say("seventy", "every") - .1)
    if g > 0: ruler(c, 250, 600, 1680, 600, ease((s - say("seventy", "6")) / .8), True, PALE); label(c, "600", 1765, 618, PALE, 46, g)
    u = ease((s - say("seventy", "70")) / .8)
    if u > 0 and g > 0:
        for q, w in ((-1, "above"), (1, "below")):
            v = ease((s - say("seventy", w)) / .5)
            if v > 0: ruler(c, 310, 600, 310, 600 + q * 70, v); label(c, "70", 245, 600 + q * 35 + 16, YELLOW, 44, v * g)
    p = (s - say("seventy", "every")) / (to["seventy"] - say("seventy", "every"))
    if 0 < p < 1.06: i = int(min(39, max(0, p * 40))); X, Y, R = parts[i]; c.arc(X, Y, R * 1.28, 0, 2 * pi); c.set_source_rgb(*YELLOW); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); label(c, f"i = {i}", X, Y - 90, YELLOW, 46)
    for q, w, i in (("8", "8", 0), ("40", "47", 39)):
        a = say("r", q)
        g = span(s, a, to["r"] + .5)
        if g > 0 and s > RUN_E: label(c, w, parts[i][0], parts[i][1] - (34 if i == 0 else 72), YELLOW, 50, g)


def frame(c, world, s):
    u = max(0, s - RUN_D); way = 150 * (min(s, WIPE0) + .5 * (1 - np.exp(-max(0, s - WIPE0) / .5))) + 200 * (u - 1.6 * (1 - np.exp(-u / 1.6)))
    world.paint(c, way); t = clock_t(s); wp, ep = (s - WIPE0) / .9, (s - RUN_F) / 1.3
    if wp < 1:
        c.save(); c.rectangle(max(0, wp) * W, 0, W, H); c.clip(); t0 = s * 1.7 + 1; art.dragon(c, run(F, t0), t0); c.restore()
    elif RUN_A <= s < RUN_C: first_circle(c, s)
    elif s >= RUN_C:
        if ep < 1:
            c.save()
            if ep > 0: c.rectangle(ep * W, 0, W, H); c.clip()
            row(c, s, t); c.restore()
        if ep > 0:
            g = ease((s - RUN_G) / 1.8); parts = [(x, y + (z[1] - y) * g, r) for (x, y, r), z in zip(run(F, t), run(G, t))]
            c.save(); c.rectangle(0, 0, min(ep, 1) * W, H); c.clip(); art.dragon(c, parts, t); c.restore()
            g = span(s, say("under", "underneath") - .1, to["under"] + .9, .5)
            if g > 0:
                for i, (x, y, r) in enumerate(parts):
                    q = ease((s - say("under", "underneath") + .1 - i * .02) / .3) * g
                    for w, k in ((9, INK), (4.5, PALE)): c.arc(x, y, r, 0, 2 * pi); c.set_source_rgba(*k, q); c.set_line_width(w); c.stroke()
    world.front(c, way)
    for e in (wp, ep):
        if 0 < e < 1: c.rectangle(e * W - 5, 0, 10, H); c.set_source_rgb(*PALE); c.fill()
    light = next(((*l, s) for l in LIGHT if l[0] <= s < l[1] + .15), None); light = light and (light[0], light[1], light[2], light[3], s)
    if s < WIPE0: code(c, F, 44); return
    st = [e for e in EDITS if e[0] <= s]
    if not st: return
    lines, r0, col = st[-1][1:]
    if WALL0 < s < WALL1 + .7:
        n = int(1 + 39 * (ease((s - WALL0) / (max(1.2, (WALL1 - WALL0) * .6))) - ease((s - WALL1) / .6))); code(c, A * max(1, n), size_at(s)); return
    cw, Y, LH = code(c, lines, size_at(s), (r0, col) if s < RUN_G + 1.5 and (s - st[-1][0] < .25 or (s * 1.7) % 1 < .6) else None, light)
    g = span(s, say("range", "underneath"), to["range"], .2)
    if g > 0: ruler(c, X0 + 4, Y + LH - 22, X0 + 4 * cw - 18, Y + LH - 22, ease((s - say("range", "underneath")) / .4) * g)
    a = span(s, say("frozen", "t") + .3, RUN_F)
    if a > 0: label(c, f"t = {t:.1f}", X0 + 37 * cw, Y + 2 * LH, AQUA, 44, a, True)


def canvas():
    b = np.zeros((H, W, 4), np.uint8)
    return b, cairo.Context(cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H))


def chunk(a):
    k, lo, hi = a; world = art.World(); b, c = canvas()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast",
                          "-crf", "17", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", f"part{k:02}.mp4"], stdin=subprocess.PIPE)
    for n in range(lo, hi): frame(c, world, n / FPS); p.stdin.write(b.tobytes())
    p.stdin.close(); p.wait(); print("part", k, flush=True)


def sound():
    mix = np.zeros(int(END * SR)); r = np.random.default_rng(1); cache = {}
    for k, l in LINES.items():
        x = cache.setdefault(l["file"], load(l["file"])); clip = x[int(l["a"] * SR):int(l["b"] * SR)].copy(); f = int(.02 * SR)
        clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f); p = int(at[k] * SR); mix[p:p + len(clip)] += clip
    mix *= .11 / np.sqrt(np.mean(mix[np.abs(mix) > .02] ** 2))
    for k in KEYS:
        n = int(.03 * SR); e = np.exp(-np.arange(n) / SR * 190); p = int(k * SR); mix[p:p + n] += (r.normal(size=n) * .5 + np.sin(np.arange(n) / SR * 2 * pi * r.uniform(1300, 1800)) * .5) * e * .022
    t = np.arange(len(mix)) / SR; noise = np.convolve(r.normal(size=len(mix)), np.hanning(90) / 45, "same")
    for flying, tt in ((t < WIPE0 + .5, t * 1.7 + 1), (t > RUN_F, np.maximum(0, t - RUN_D) * 1.7)):
        mix += noise * np.convolve(np.clip(-np.cos(tt * 1.5), 0, 1) ** 2 * flying, np.hanning(4800) / 2400, "same") * .13
    mix[-SR:] *= np.linspace(1, 0, SR)
    (np.clip(mix, -1, 1) * 32767).astype(np.int16).tofile("mix.raw")


def captions():
    stamp = lambda s: f"{int(s // 3600):02}:{int(s // 60 % 60):02}:{int(s % 60):02},{int(s % 1 * 1000):03}"; out = []
    for k, l in LINES.items():
        words, n = l["text"].split(), 0
        while n < len(words):
            m = n + 1
            while m < len(words) and not (words[m - 1][-1] in ".?" or (words[m - 1][-1] == "," and m - n > 5) or m - n >= 13): m += 1
            out.append((at[k] + l["words"][n][1], at[k] + l["words"][m - 1][2] + .25, " ".join(words[n:m]))); n = m
    open("python-dragon.srt", "w").write("".join(f"{i + 1}\n{stamp(a)} --> {stamp(min(b, out[i + 1][0]) if i + 1 < len(out) else b)}\n{w}\n\n" for i, (a, b, w) in enumerate(out)))


if __name__ == "__main__":
    if sys.argv[1] == "cues": print({k: round(v, 1) for k, v in at.items()}, "\n", [round(float(x), 1) for x in RUNS], "end", round(END, 1))
    elif sys.argv[1] == "still":
        world = art.World(); T = [float(x) for x in sys.argv[2:]]; cols = 3
        sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 720 * cols, 405 * -(-len(T) // cols)); sc = cairo.Context(sheet)
        for k, s in enumerate(T):
            b, c = canvas(); frame(c, world, s); sc.save(); sc.translate(k % cols * 720, k // cols * 405); sc.scale(.375, .375); sc.set_source_surface(c.get_target()); sc.paint(); sc.restore()
        sheet.write_to_png("still.png")
    else:
        N, J = int(END * FPS), 14; cut = [N * k // J for k in range(J + 1)]
        if sys.argv[1] == "film":
            with Pool(7) as p: p.map(chunk, [(k, cut[k], cut[k + 1]) for k in range(J)], 1)
        sound(); captions(); open("list.txt", "w").write("".join(f"file part{k:02}.mp4\n" for k in range(J)))
        I = float(subprocess.run("ffmpeg -hide_banner -f s16le -ar 24000 -ac 1 -i mix.raw -af " + WARM + ",ebur128 -f null - 2>&1 | grep -E '^ +I:' | tail -1 | grep -oE '[-0-9.]+'", shell=True, capture_output=True, text=True).stdout)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "list.txt", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "mix.raw", "-c:v", "copy", "-af", f"{WARM},volume={-16.5 - I:.2f}dB,aresample=96000,alimiter=limit=0.7:level=false,aresample=48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "python-dragon.mp4"], check=True)
        print("DONE", round(END, 1))
