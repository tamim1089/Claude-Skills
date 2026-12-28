"""Worked example for ideas: one thought climbing four levels, and a proof you can see.
Run: python3 ideas_example.py [output folder]"""
import os
import sys

import gzip_example as gz
import ieee_style as ie
import numpy as np
from ieee_style import BLUE, INK, RED, WASH
from matplotlib.patches import ConnectionPatch, Rectangle

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SPACE, RARE = 32, max((s for s in gz.LEN if 64 < s < 91), key=lambda s: (gz.LEN[s], -gz.COUNT[s]))
N = sum(gz.COUNT.values())


def codes():
    """The real codes gzip gave out, rebuilt from their lengths."""
    c, out = 0, {}
    for n in range(1, 16):
        for s in sorted(gz.LEN):
            if gz.LEN[s] == n:
                out[s] = format(c, f"0{n}b")
                c += 1
        c <<= 1
    return out


def ladder():
    """Up means true for more cases. The red thread is the same thing, the space, at every level.
    The counts are of what gzip still writes out after copying repeats, so they are far lower than in the full text."""
    W, H = 6.4, 7.95
    f = ie.plt.figure(figsize=(W, H))
    bg = f.add_axes([0, 0, 1, 1])
    bg.set(xlim=(0, W), ylim=(0, H))
    bg.axis("off")
    size, x0, wide = 11, 2.12, 4.16
    level = [("One text", "true for this file", .12, .95), ("Counts", "true for any text\nwith these counts", 1.62, 1.1),
             ("Codes", "true for any 96 things\nwith these shares", 3.27, 1.35), ("Law", "true for anything\nyou can be\nunsure about", 5.2, 2.4)]
    drop = ["copy repeats, forget the order", "forget which letter it is", "forget text"]
    ax = []
    for i, (name, scope, y, h) in enumerate(level):
        bg.text(.08, y + h, name, va="top", weight="bold", size=13)
        bg.text(.08, y + h - .26, scope, va="top", size=size, linespacing=1.18)
        ax.append(f.add_axes([x0 / W, y / H, wide / W, h / H]))
        if i < 3:
            top, low = level[i + 1][2], y + h
            bg.annotate("", (.2, top - .04 + .0), (.2, low + .07), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.1, shrinkA=0, shrinkB=0))
            bg.text(.32, (top + low) / 2, drop[i], va="center", size=size, style="italic")

    a, cols = ax[0], 29                                                # level 1: the text itself
    i0 = gz.TEXT.index(b"The GNU General Public License is a free")
    chars = [c for c in gz.TEXT[i0:i0 + 200].decode().replace("\n", " ")][:cols * 3]
    for i, c in enumerate(chars):
        x, y = i % cols, 2 - i // cols
        if c == " ":
            a.add_patch(Rectangle((x + .06, y + .08), .88, .84, fc=RED, lw=0))
        a.text(x + .5, y + .5, c, ha="center", va="center", size=size)
    a.set(xlim=(0, cols), ylim=(0, 3))
    last = max(i for i, c in enumerate(chars[:cols]) if c == " ")

    b = ax[1]                                                          # level 2: how often
    order = sorted(gz.COUNT, key=lambda s: -gz.COUNT[s])
    v = [gz.COUNT[s] for s in order]
    b.bar(range(len(v)), v, width=.8, color=[RED if s == SPACE else INK if s == RARE else "#b9d5e6" for s in order])
    k, r = order.index(SPACE), order.index(RARE)
    b.text(k + 2, v[k] * 1.12, f"space, {v[k]} left to write", color=RED, va="bottom")
    b.annotate(f"“{chr(RARE)}”, {gz.COUNT[RARE]} left", (r, v[r]), (r - 4, max(v) * .3), ha="right", va="center",
               arrowprops=dict(arrowstyle="-", lw=.7, shrinkB=1))
    b.set(xlim=(-1, len(v)), ylim=(0, max(v) * 1.02))

    c, C = ax[2], codes()                                              # level 3: the tree of codes, one step per bit
    pos = lambda code: (len(code), sum((.5 if b == "0" else -.5) * .5 ** i for i, b in enumerate(code)))
    seen = set()
    for s, code in C.items():
        for n in range(1, len(code) + 1):
            if code[:n] not in seen:
                seen.add(code[:n])
                p, q = pos(code[:n - 1]), pos(code[:n])
                c.plot((p[0], q[0]), (p[1], q[1]), color="#b9d5e6", lw=.8)
    for s, col, lw in ((RARE, INK, 1.5), (SPACE, RED, 2)):
        P = [pos(C[s][:n]) for n in range(len(C[s]) + 1)]
        c.plot(*zip(*P), color=col, lw=lw, marker="o", ms=3, mfc="white", mec=col, zorder=4)
    sp, ra = pos(C[SPACE]), pos(C[RARE])
    c.text(sp[0] + .25, sp[1] + .12, f"{C[SPACE]}, {len(C[SPACE])} steps", color=RED, va="center")
    c.text(ra[0], ra[1] - .12, f"{C[RARE]}, {len(C[RARE])} steps", ha="right", va="top")
    c.set(xlim=(-.2, 14), ylim=(-1.4, 1.05))

    d = ax[3]                                                          # level 4: the law, and what else obeys it
    p = np.geomspace(2 ** -14, 1, 300)
    d.plot(p, -np.log2(p), color=INK, lw=1.4)
    share = gz.COUNT[SPACE] / N
    for q, name in ((1, "sunrise, 0 bits"), (.5, "a coin, 1 bit"), (1 / 6, "a die, 2.6 bits")):
        d.plot(q, -np.log2(q), marker="o", ms=5.5, mfc="white", mec=INK, zorder=4)
        d.text(q * (.72 if q < 1 else .78), -np.log2(q) + (.12 if q < 1 else -.25), name, ha="right", va="center")
    rare, n, m = gz.COUNT[RARE] / N, len(C[SPACE]), len(C[RARE])            # filled dots are gzip's real code lengths, so they can miss the line
    d.plot(share, n, marker="o", ms=7.5, color=RED, zorder=5)
    d.text(share * 1.35, n + .85, f"a space, {n} steps for {-np.log2(share):.1f} bits", color=RED, va="bottom")
    d.plot(rare, m, marker="o", ms=5.5, color=INK, zorder=5)
    d.text(rare * 1.6, m + .1, f"“{chr(RARE)}”, {m} for {-np.log2(rare):.1f}", va="bottom")
    d.text(1.1, 11.4, "filled: gzip's real codes\nopen: calculated", ha="right", va="top", linespacing=1.18)
    d.text(1.1, 12.4, "surprise $= -\\log_2 p$", ha="right", size=14)
    d.set(xscale="log", xlim=(2 ** -14, 1.35), ylim=(-.9, 14.2))
    for q in ax:
        q.set(xticks=[], yticks=[])
        q.minorticks_off()
        q.axis("off")

    link = [((last + .5, 3), a, (k, 0), b), ((k, v[k]), b, (sp[0], sp[1]), c), ((sp[0], sp[1]), c, (share, n), d)]
    for A, axa, B, axb in link:
        f.add_artist(ConnectionPatch(A, B, "data", "data", axesA=axa, axesB=axb, color=RED, lw=1, ls=(0, (2, 2))))
    ie.save(f, os.path.join(OUT, "ladder"), "The short code for a space is one case of a law about surprise that also covers coins and dice.",
            "the filled dots, which are gzip's real code lengths, sat far from the line at the top, or the thread had to jump to another object on the way up",
            position="up means true for more cases, and each step up forgets one thing")


def proof():
    f, (a, b) = ie.panels(1, 2, height=3.55, width_ratios=(1.12, 1))
    files, short = [format(i, "03b") for i in range(8)], ["0", "1", "00", "01", "10", "11", "(empty)"]
    y, z = np.linspace(7, 0, 8), np.linspace(6.7, .3, 7)
    for i in range(8):
        hit = min(i, 6)
        a.plot((1.05, 2.55), (y[i], z[hit]), color=RED if i >= 6 else INK, lw=1.8 if i >= 6 else .9)
        a.add_patch(Rectangle((0, y[i] - .36), 1.05, .72, fc="white", ec=INK, lw=.9))
        a.text(.525, y[i], files[i], ha="center", va="center")
    for j in range(7):
        a.add_patch(Rectangle((2.55, z[j] - .36), 1.05, .72, fc=WASH["red"] if j == 6 else "white", ec=RED if j == 6 else INK, lw=1.4 if j == 6 else .9))
        a.text(3.075, z[j], short[j], ha="center", va="center")
    a.text(.525, 7.62, "8 files", ha="center", va="bottom")
    a.text(3.075, 7.62, "7 shorter names", ha="center", va="bottom")
    a.set(xlim=(-.15, 4), ylim=(-.6, 8.3), xticks=[], yticks=[])
    for s in a.spines.values():
        s.set_visible(False)
    ie.tag(a, "a", "two files must share a name, so\nunpacking cannot tell them apart")

    p, l = np.array([1 / 2, 1 / 4, 1 / 8, 1 / 16] + [1 / 64] * 4), np.array([1, 2, 3, 4, 6, 6, 6, 6])
    assert abs((2.0 ** -l).sum() - 1) < 1e-12 and (p * l).sum() == 2           # a complete code, 2 bits on average
    left = np.concatenate(([0], np.cumsum(p)[:-1]))
    for x, w, h in zip(left, p, l):
        b.add_patch(Rectangle((x, 0), w, h, fc=WASH["blue"] if h <= 3 else WASH["red"], ec=INK, lw=.8))
    b.plot((0, 1), (3, 3), color=INK, lw=1.2, ls=(0, (4, 2)))
    b.text(.03, 3.14, "before, 3 bits for all", va="bottom")
    for x, w, h, t in zip(left, p, l, ("1/2", "1/4", "1/8", "1/16")):
        b.text(x + w / 2, h / 2, t, ha="center", va="center", rotation=90 if h == 4 else 0)
    b.annotate("1/64 each", (.97, 6), (.86, 6.55), ha="right", va="center", arrowprops=dict(arrowstyle="-", lw=.7, shrinkB=1))
    b.set(xlim=(0, 1), ylim=(0, 7.2), xticks=(.25, .5, .75, 1), xlabel="chance of each file, as width", ylabel="length of its name (bits)")
    ie.tag(b, "b", "so bet: likely files get short names.\nThe average falls from 3 bits to 2")
    ie.save(f, os.path.join(OUT, "proof"), "No method can shorten every file, so compression is a bet on which files are likely.",
            "every file on the left had its own box on the right, or no bar in (b) rose above the dashed line",
            position="left is before and right is after, and in (b) area is the cost of each file")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    ie.use("readme")
    ladder()
    proof()
