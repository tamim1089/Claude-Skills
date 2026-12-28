"""Worked example: how gzip shrinks a text file. Every mark comes from one real file, GPL-3.
Run: python3 gzip_example.py [output folder]. Needs matplotlib and /usr/share/common-licenses/GPL-3 (Debian, Ubuntu)."""
import bz2
import collections
import lzma
import math
import os
import sys
import time
import zlib

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import ieee_style as ie
import numpy as np
from ieee_style import BLUE, GREY, INK, MAP, RED, WASH
from matplotlib.patches import Arc, Rectangle

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
TEXT = open("/usr/share/common-licenses/GPL-3", "rb").read()
co = zlib.compressobj(6, zlib.DEFLATED, -15)
RAW = co.compress(TEXT) + co.flush()


def tokens(raw):
    """Read the compressed stream back into what gzip decided: letters and copies, with each symbol's code length."""
    pos = 0

    def bits(n):
        nonlocal pos
        v = sum(((raw[(pos + i) >> 3] >> ((pos + i) & 7)) & 1) << i for i in range(n))
        pos += n
        return v

    def book(lens):
        code, out = 0, {}
        for n in range(1, 16):
            for s, l in enumerate(lens):
                if l == n:
                    out[n, code] = s
                    code += 1
            code <<= 1
        return out

    def read(b):
        c = n = 0
        while True:
            c, n = c << 1 | bits(1), n + 1
            if (n, c) in b:
                return b[n, c], n

    LB, LX = [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131, 163, 195, 227, 258], [0] * 8 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [5] * 4 + [0]
    DX = [max(0, i // 2 - 1) for i in range(30)]
    DB = [1]
    for x in DX[:-1]:
        DB.append(DB[-1] + (1 << x))
    at, blocks = 0, []
    while True:
        last, kind = bits(1), bits(2)
        assert kind == 2, "this example reads dynamic blocks only"
        nl, nd, nc = bits(5) + 257, bits(5) + 1, bits(4) + 4
        cl = [0] * 19
        for i in range(nc):
            cl[[16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15][i]] = bits(3)
        cb, lens = book(cl), []
        while len(lens) < nl + nd:
            s, _ = read(cb)
            lens += [s] if s < 16 else [lens[-1]] * (3 + bits(2)) if s == 16 else [0] * (3 + bits(3)) if s == 17 else [0] * (11 + bits(7))
        lit, dist, toks = book(lens[:nl]), book(lens[nl:]), []
        while True:
            s, n = read(lit)
            if s == 256:
                toks.append((at, 0, 0, s, n))
                break
            if s < 256:
                toks.append((at, 1, 0, s, n))
                at += 1
            else:
                size = LB[s - 257] + bits(LX[s - 257])
                e, _ = read(dist)
                toks.append((at, size, DB[e] + bits(DX[e]), s, n))
                at += size
        blocks.append(toks)
        if last:
            return blocks


BLOCKS = tokens(RAW)
TOK = [t for b in BLOCKS for t in b]
back = bytearray()                                                   # rebuild the file from the tokens to prove the reader is right
for at, size, dist, s, n in TOK:
    if dist:
        for _ in range(size):
            back.append(back[-dist])
    elif size:
        back.append(s)
assert bytes(back) == TEXT
COPY = np.array([(at, size, dist) for at, size, dist, s, n in TOK if dist])
LETTERS = sum(1 for t in TOK if t[1] == 1 and not t[2])
COUNT = collections.Counter(t[3] for t in BLOCKS[0])
LEN = {t[3]: t[4] for t in BLOCKS[0]}
print(f"{len(TEXT)} bytes -> {len(RAW)} bytes, {LETTERS} letters, {len(COPY)} copies, {len(BLOCKS)} block(s)")
print("bytes covered by copies:", round(100 * COPY[:, 1].sum() / len(TEXT), 1), "%")


def before():
    """The same facts as boxes with words: what this skill exists to replace."""
    import matplotlib.pyplot as plt
    with plt.rc_context(plt.rcParamsDefault):
        f = plt.figure(figsize=(6.4, 4.6))
        a = f.add_axes([0, 0, 1, 1])
        a.set(xlim=(0, 6.4), ylim=(0, 4.6))
        a.axis("off")
        words = [("Text file", f"{len(TEXT):,} bytes"), ("Find repeats", f"{len(COPY):,} copies"), ("Count symbols", f"{len(COUNT)} different"),
                 ("Assign codes", "common = short"), ("Write bits", "one stream"), ("Compressed file", f"{len(RAW):,} bytes")]
        for i, (t, s) in enumerate(words):
            row, col = divmod(i, 2)
            x, y = .1 + (col if row % 2 == 0 else 1 - col) * 3.4, 3.4 - row * 1.6
            a.add_patch(Rectangle((x, y), 2.8, 1.05, fc="#fafafa", ec="k"))
            a.text(x + .15, y + .7, t, weight="bold")
            a.text(x + .15, y + .3, s)
            if i < 5:
                q = ((x + 2.8, y + .52), (x + 3.4, y + .52)) if row % 2 == 0 and col == 0 else ((x, y + .52), (x - .6, y + .52)) if col == 0 else ((x + 1.4, y), (x + 1.4, y - .55))
                a.annotate("", q[1], q[0], arrowprops=dict(arrowstyle="-|>", color="k"))
        f.savefig(os.path.join(OUT, "before.png"), dpi=150)
        plt.close(f)


def flow():
    f = ie.Flow(4.75)
    W, H, L, R, Y = 2.86, 1.18, .06, 3.48, (3.5, 1.79, .08)
    a = f.box(L, Y[0], W, H, "Text file", f"{len(TEXT):,} bytes,\n8 bits for every\nletter")
    a.imshow(np.frombuffer(TEXT[:48 * 44], np.uint8).reshape(44, 48), cmap=MAP, aspect="auto", vmin=20, vmax=130, interpolation="nearest")
    b = f.box(R, Y[0], W, H, "Find repeats", f"{len(COPY):,} copies\nof text seen\nbefore")
    lo, hi = 2600, 3300
    b.plot((lo, hi), (0, 0), color=INK, lw=.8)
    for at, size, dist in COPY:
        if lo <= at - dist and at < hi:
            b.add_patch(Arc((at - dist / 2, 0), dist, dist * .0028, theta1=0, theta2=180, color=RED if size > 9 else INK, lw=1.5 if size > 9 else .5))
    b.set(xlim=(lo, hi), ylim=(-.05, 1))
    c = f.box(R, Y[1], W, H, "Count symbols", f"{len(COUNT)} different\nones in block 1")
    v = np.array(sorted(COUNT.values(), reverse=True))
    c.bar(range(len(v)), v, width=1, color=BLUE)
    d = f.box(L, Y[1], W, H, "Give out codes", f"{min(LEN.values())} bits for the most\ncommon, {max(LEN.values())} for\nthe rarest")
    order = sorted(LEN, key=lambda s: (LEN[s], s))
    d.step(range(len(order)), [LEN[s] for s in order], color=RED, lw=1.6)
    d.set(ylim=(0, 15))
    e = f.box(L, Y[2], W, H, "Write the bits", "no pattern left\nto see")
    e.imshow(np.unpackbits(np.frombuffer(RAW[2000:2000 + 44 * 6], np.uint8)).reshape(44, 48), cmap=MAP, aspect="auto", interpolation="nearest")
    g = f.box(R, Y[2], W, H, "Compressed file", f"{len(RAW):,} bytes,\n{100 * len(RAW) / len(TEXT):.0f}% of the text")
    g.barh((1, 0), (len(TEXT), len(RAW)), height=.55, color=("white", RED), ec=INK, lw=.8)
    g.set(ylim=(-.6, 1.6))
    f.link(a, b, "bytes")
    f.link(b, c, "letters and (length, distance) pairs", side="left")
    f.link(c, d, "$n_s$")
    f.link(d, e, "code of $s$, $l_s$ bits")
    f.link(e, g, "bits")
    ie.save(f.fig, os.path.join(OUT, "flow"), "gzip makes this text a third of its size by copying repeats and shortening common symbols.",
            "the output block still showed a pattern, or the red bar were as long as the white one")


def detail():
    f, ax = ie.panels(3, 2, height=7.6, height_ratios=(1.05, 1.25, 1.25))
    for x in ax[0]:
        x.remove()
    a = f.add_subplot(ax[0, 0].get_gridspec()[0, :])
    start, cols, rows = TEXT.index(b"The GNU General Public License is a free"), 58, 5
    for i in range(cols * rows):
        t = next(t for t in reversed(TOK) if t[1] and t[0] <= start + i)
        x, y, ch = i % cols, rows - 1 - i // cols, chr(TEXT[start + i])
        if t[2]:
            a.add_patch(Rectangle((x, y + .08), 1, .84, fc=WASH["red"], lw=0))
            if start + i == t[0]:
                a.plot((x, x), (y + .08, y + .92), color=RED, lw=1.3)
        ie.fine(a.text(x + .5, y + .5, "" if ch == "\n" else ch, ha="center", va="center", color=INK, size=11))
    a.set(xlim=(0, cols), ylim=(0, rows), xticks=[], yticks=[])
    ie.tag(a, "a", "the file as gzip reads it. Shaded runs are copied from earlier, a red bar starts each copy")

    b = ax[1, 0]
    b.scatter(COPY[:, 0] / 1000, COPY[:, 2], s=COPY[:, 1] / 2, color=BLUE, lw=0)
    x = np.linspace(.05, len(TEXT) / 1000, 200)
    b.plot(x, x * 1000, color=INK, lw=1)
    b.axhline(32768, color=RED, lw=1.2, ls=(0, (4, 2)))
    b.set(yscale="log", xlim=(0, len(TEXT) / 1000), ylim=(2, 200000), xlabel="position in the file (kB)", ylabel="distance back (bytes)")
    b.text(1, 48000, "gzip can look back 32,768 bytes", color=RED)
    ie.tag(b, "b", f"where all {len(COPY):,} copies come from")

    c = ax[1, 1]
    N = sum(COUNT.values())
    p = np.array([COUNT[s] / N for s in COUNT])
    l = np.array([LEN[s] for s in COUNT])
    q = np.geomspace(p.min() * .7, .2, 50)
    c.plot(q, -np.log2(q), color=RED, lw=1.6)
    c.scatter(p, l, s=14, fc="white", ec=INK, lw=.8, zorder=3)
    c.text(.0032, 10.6, "$l=-\\log_2 p$\n(Shannon 1948)", color=RED)
    space = COUNT[32] / N
    c.annotate("space", (space, LEN[32]), (space * .55, LEN[32] - 1.9), ha="right", va="center", arrowprops=dict(arrowstyle="-", lw=.7, color=INK, shrinkB=3))
    c.set(xscale="log", ylim=(0, 14), xlabel="share of all symbols $p$", ylabel="code length $l$ (bits)")
    ie.tag(c, "c", "each symbol against its ideal length")

    def best(fn, n=15):
        t = []
        for _ in range(n):
            s = time.perf_counter()
            r = fn()
            t.append(time.perf_counter() - s)
        return min(t) * 1000, len(r) / len(TEXT) * 100

    d = ax[2, 0]
    g = np.array([best(lambda i=i: zlib.compress(TEXT, i)) for i in range(1, 10)])
    d.plot(*g.T, color=BLUE, marker="o", ms=5, mfc="white", mec=BLUE)
    d.plot(*g[5], marker="*", ms=14, color=RED, mec=INK, mew=.6)
    d.annotate("gzip level 6,\nthe default", g[5], (g[5][0] * 1.25, g[5][1] + 1.9), color=RED, arrowprops=dict(arrowstyle="-", lw=.7, color=RED, shrinkB=7))
    d.text(g[0][0] * 1.2, g[0][1], "level 1", ha="left", va="center", color=BLUE)
    for nm, fn, mk, dx, ha in (("bzip2", lambda: bz2.compress(TEXT), "s", 1, "center"), ("xz", lambda: lzma.compress(TEXT), "D", 1, "center")):
        m = best(fn, 7)
        d.plot(*m, marker=mk, ms=6, mfc="white", mec=INK, ls="none")
        d.text(m[0] * dx, m[1] + .5, nm, ha=ha, va="bottom")
        print(nm, [round(z, 2) for z in m])
    print("gzip 1-9", g.round(2).tolist())
    d.set(xscale="log", xlim=(.2, 40), xlabel="time (ms), best of 7 to 15 runs", ylabel="size left (%)")
    ie.tag(d, "d", "the other choices, measured")

    e = ax[2, 1]
    rng = np.random.default_rng(1)
    shares, sizes = np.linspace(0, 1, 11), []
    for s in shares:
        z = bytearray(TEXT)
        k = rng.random(len(z)) < s
        z = np.where(k, rng.integers(0, 256, len(z)), np.frombuffer(bytes(z), np.uint8)).astype(np.uint8).tobytes()
        sizes.append(100 * len(zlib.compress(z, 6)) / len(z))
    e.axhspan(100, 112, color=WASH["red"], lw=0)
    e.axhline(100, color=RED, lw=1.2, ls=(0, (4, 2)))
    e.plot(shares * 100, sizes, color=INK, marker="o", ms=5, mfc="white")
    e.text(3, 103, "no gain", color=RED, va="bottom")
    e.set(xlim=(0, 100), ylim=(0, 112), xlabel="letters replaced by random bytes (%)", ylabel="size left (%)")
    print("random:", [round(s, 2) for s in sizes])
    ie.tag(e, "e", "where it stops working")
    ie.save(f, os.path.join(OUT, "detail"), "gzip's codes sit close to the ideal length, and the gain disappears as the text turns random.",
            "the circles in (c) lay far from the red line, or the curve in (e) stayed low at 100% random")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    ie.use("readme")
    before()
    flow()
    detail()
