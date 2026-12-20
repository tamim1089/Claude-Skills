"""A lesson where the Python on screen is run, and the picture is what it asked for.
python3 film.py still 12.5 20   frames at those seconds, on one sheet
python3 film.py film            the whole thing"""
import sys, json, subprocess, wave, cairo, numpy as np
from math import sin, cos, pi
from multiprocessing import Pool
import art
from art import W, H, INK

FPS = 60
A = ["circle(960, 600, 30)"]
B = ["for i in range(40):", "    circle(960, 600, 30)"]
C = ["for i in range(40):", "    x = 380 + i * 30", "    circle(x, 600, 30)"]
D = ["for i in range(40):", "    x = 380 + i * 30", "    y = 600 + 70 * sin(i / 6 + t)", "    circle(x, y, 30)"]
E = ["for i in range(40):", "    x = 380 + i * 30", "    y = 600 + 70 * sin(i / 6 + t)", "    r = 8 + i", "    circle(x, y, r)"]
F = E[:-1] + ["    dragon(x, y, r)"]


def run(code, t):
    """run the program exactly as it is written on screen and collect what it draws"""
    got = []
    draw = lambda x, y, r: got.append((x, y, r))
    exec("\n".join(code), {"circle": draw, "dragon": draw, "sin": sin, "range": range, "t": t})
    return got


assert len(run(B, 0)) == len(run(F, 0)) == 40 and len(set(run(B, 0))) == 1 and len(set(run(C, 0))) == 40

# ---- time: voice lines, then everything hangs off them
span = {int(k): v for k, v in json.load(open("span.json")).items()}
heard = [(dict(zip("0123", ("zero", "one", "two", "three"))).get(a, a), b, c) for a, b, c in json.load(open("heard.json"))]
GAP = [.5, .9, .5, 1.1, 1.7, .5, 1.9, 2.3, 1.4]        # silence before each line
at, clock = {}, 0
for i in range(9):
    clock += GAP[i]; at[i] = clock; clock += span[i][1] - span[i][0]
END = clock + 6.5
word = lambda line, w, nth=0: at[line] + [h for h in heard if h[0] == w and span[line][0] - .01 <= h[1] <= span[line][1]][nth][1] - span[line][0]


def edit(lines, ops):
    """every keystroke of an edit: ('new', row, text) types a line, ('swap', row, old, new) retypes part of one"""
    out, L = [], list(lines)
    for op in ops:
        if op[0] == "new":
            L.insert(op[1], ""); ind = len(op[2]) - len(op[2].lstrip())
            for k in range(ind, len(op[2]) + 1): L[op[1]] = op[2][:k]; out.append((list(L), op[1], k))
        elif op[0] == "indent":
            L[op[1]] = "    " + L[op[1]]; out.append((list(L), op[1], 4))
        else:
            s = L[op[1]]; p = s.index(op[2]); tail = s[p + len(op[2]):]
            for k in range(len(op[2]), -1, -1): L[op[1]] = s[:p] + op[2][:k] + tail; out.append((list(L), op[1], p + k))
            for k in range(1, len(op[3]) + 1): L[op[1]] = s[:p] + op[3][:k] + tail; out.append((list(L), op[1], p + k))
    return out


rng = np.random.default_rng(3)
EDITS, KEYS, STEPS = [], [], []
def type_at(t, old, ops, until):
    STEPS.append(len(EDITS)); steps = edit(old, ops); gaps = rng.uniform(.6, 1.4, len(steps)); gaps *= (until - t) / gaps.sum()
    for g, s in zip(gaps, steps): t += g; EDITS.append((t, *s)); KEYS.append(t)


WIPE0 = at[0] + span[0][1] - span[0][0] + .05          # the finished dragon leaves
type_at(at[1] + .1, [], [("new", 0, A[0])], at[1] + 1.7);                                         RUN_A = at[1] + 2.0
type_at(at[2] - .2, A, [("indent", 0), ("new", 0, B[0])], at[2] + 1.0);                           RUN_B = at[2] + 1.35
type_at(word(5, "use") - .1, B, [("new", 1, C[1]), ("swap", 2, "960", "x")], at[5] + span[5][1] - span[5][0]);   RUN_C = EDITS[-1][0] + .3
type_at(at[6] + .5, C, [("new", 2, D[2]), ("swap", 3, "600", "y")], at[6] + span[6][1] - span[6][0] + .1);      RUN_D = EDITS[-1][0] + .3
type_at(at[7] + .3, D, [("new", 3, E[3]), ("swap", 4, "30", "r")], at[7] + span[7][1] - span[7][0]);            RUN_E = EDITS[-1][0] + .25
type_at(word(8, "now") - .35, E, [("swap", 4, "circle", "dragon")], word(8, "dragon") - .1);      RUN_F = word(8, "dragon") + .1
STEP_B, STEP_C = .04, .045

ease = lambda x: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, x)))
clock_t = lambda s: max(0, s - RUN_D) * 2              # t, the clock in the program
FONT, X0, Y0 = "JetBrains Mono", 72, 124
WHITE, YELLOW, AQUA = (.97, .98, .96), (1, .83, .36), (.55, .93, .90)


def size_at(s):
    """big while there is little code, smaller as it grows"""
    if s < at[1] - .5: return 44
    return 70 - 10 * ease((s - EDITS[STEPS[2]][0] + .5) / .6) - 16 * ease((s - EDITS[STEPS[3]][0] + .5) / .6)


def code(c, lines, size, cur=None, blink=True):
    LH = size * 1.42
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    cw = c.text_extents("m" * 20).x_advance / 20
    for r, s in enumerate(lines):
        for k, ch in enumerate(s):
            lone = not ((k and (s[k - 1].isalnum())) or (k + 1 < len(s) and s[k + 1].isalnum()))
            c.set_source_rgb(*(YELLOW if ch == "i" and lone else AQUA if ch == "t" and lone else WHITE))
            c.move_to(X0 + k * cw, Y0 + r * LH); c.show_text(ch)
    if cur and blink:
        c.rectangle(X0 + cur[1] * cw + 1, Y0 + cur[0] * LH - size * .85, 4, size * 1.1); c.set_source_rgb(*WHITE); c.fill()
    return cw


def label(c, s, x, y, col, size=44):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.move_to(x - c.text_extents(s).x_advance / 2, y); c.text_path(s)
    c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()


def pop(age):
    return 0 if age <= 0 else 1 if age > .32 else 1 + .28 * sin(age / .32 * pi) * (1 - age / .32) - (1 - ease(age / .12))


def frame(c, world, s):
    way = (s * 150 if s < WIPE0 + 2 else 0)
    u = max(0, s - RUN_D); way = way if s < WIPE0 + 2 else (WIPE0 + 2) * 150 + 200 * (u - 1.6 * (1 - np.exp(-u / 1.6)))
    if s < WIPE0 + 2: way = min(s, WIPE0) * 150 + 150 * .5 * (1 - np.exp(-max(0, s - WIPE0) / .5)) + 0
    else: way -= 150 * 2 - 75
    world.paint(c, way)
    wp = (s - WIPE0) / .9
    if wp < 1:                                          # the finished thing first, then a bright edge takes it away
        t = s * 2 + 1
        c.save(); c.rectangle(max(0, wp) * W, 0, W, H); c.clip(); art.dragon(c, run(F, t), t); c.restore()
    elif s >= RUN_A:
        t = clock_t(s)
        if s < RUN_C:
            x, y, r = run(A, 0)[0]
            k = pop(s - RUN_A)
            n = int((s - RUN_B) / STEP_B)
            if 0 <= n < 46: k *= 1 + .10 * (1 - ((s - RUN_B) / STEP_B) % 1) * (n < 40)
            fan = ease((s - at[4] + .1) / .5) * (1 - ease((s - at[4] - 1.75) / .45))     # open the stack so the forty can be seen
            for q in range(40 if fan > 0 else 1): art.circle(c, x + q * 9 * fan, y - q * 6.5 * fan, r * k)
            if s >= RUN_B and s < word(5, "zero") - .1: label(c, f"{min(40, n + 1)} drawn", x, y + 110, WHITE, 52)
            else:
                for q, w in enumerate(("zero", "one", "two", "three")):
                    if s >= word(5, w): say = q
                if s >= word(5, "zero"): label(c, f"i = {say}", x, y + 110, YELLOW, 52)
        else:
            now = C if s < RUN_D else D if s < RUN_E else E
            parts = run(now, t)
            m, mr = ease((s - RUN_D) / .9), ease((s - RUN_E) / .8)
            edge = (s - RUN_F) / 1.15 * W
            shown = min(40, int((s - RUN_C) / STEP_C) + 1)
            if edge < W:
                c.save()
                if edge > 0: c.rectangle(edge, 0, W, H); c.clip()
                for i, (x, y, r) in enumerate(parts[:shown]):
                    g = ease((s - RUN_C - i * STEP_C) / .22)
                    art.circle(c, 960 + (x - 960) * g, 600 + (y - 600) * m, 30 + (r - 30) * mr if now is E else r)
                if s < RUN_C + 40 * STEP_C + .9:
                    i = shown - 1; label(c, f"i = {i}", parts[i][0], 520, YELLOW)
                c.restore()
            if edge > 0:
                c.save(); c.rectangle(0, 0, min(edge, W), H); c.clip(); art.dragon(c, parts, t); c.restore()
    world.front(c, way)
    for e in (wp * W, (s - RUN_F) / 1.15 * W):
        if 0 < e < W: c.rectangle(e - 5, 0, 10, H); c.set_source_rgb(1, .95, .78); c.fill()
    if s < WIPE0:
        code(c, F, 44)
    elif s >= at[1] - .4:
        st = [e for e in EDITS if e[0] <= s]
        lines, row, col = (st[-1][1:] if st else ([""], 0, 0))
        busy = st and s - st[-1][0] < .25
        cw = code(c, lines, size_at(s), (row, col), s < RUN_F and (busy or (s * 1.7) % 1 < .6))
        if RUN_D <= s < RUN_F and len(lines) > 2:
            c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44); c.set_source_rgb(*AQUA)
            c.move_to(X0 + 36 * cw, Y0 + 2 * 44 * 1.42); c.show_text(f"t = {clock_t(s):.1f}")


def canvas():
    b = np.zeros((H, W, 4), np.uint8)
    s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H)
    return b, cairo.Context(s)


def chunk(a):
    k, lo, hi = a; world = art.World(); b, c = canvas()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast",
                          "-crf", "16", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", f"part{k}.mp4"], stdin=subprocess.PIPE)
    for n in range(lo, hi): frame(c, world, n / FPS); p.stdin.write(b.tobytes())
    p.stdin.close(); p.wait()


def sound():
    sr = 24000; w = wave.open("take2.wav"); v = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; assert w.getframerate() == sr
    mix = np.zeros(int(END * sr)); r = np.random.default_rng(1)
    for i in range(9):
        a, b = int(max(0, span[i][0] - .08) * sr), int(min(span[i][1] + .6, span[i + 1][0] - .1 if i < 8 else 1e9) * sr); clip = v[a:b].copy()
        f = int(.03 * sr); clip[:f] *= np.linspace(0, 1, f); clip[-f:] *= np.linspace(1, 0, f)
        p = int((at[i] - (span[i][0] - a / sr)) * sr); mix[p:p + len(clip)] += clip[:len(mix) - p]
    mix *= .11 / np.sqrt(np.mean(mix[np.abs(mix) > .02] ** 2))
    for k in KEYS:                                                      # quiet key clicks
        n = int(.03 * sr); e = np.exp(-np.arange(n) / sr * 190); p = int(k * sr)
        mix[p:p + n] += (r.normal(size=n) * .5 + np.sin(np.arange(n) / sr * 2 * pi * r.uniform(1500, 2100)) * .5) * e * .035
    t = np.arange(len(mix)) / sr                                        # air under the wings, loudest on the down stroke
    noise = np.convolve(r.normal(size=len(mix)), np.hanning(90) / 45, "same")
    for flying, tt in (((t < WIPE0 + .5), t * 2 + 1), ((t > RUN_F), np.maximum(0, t - RUN_D) * 2)):
        amp = np.clip(-np.cos(tt * 1.5), 0, 1) ** 2 * flying
        mix += noise * np.convolve(amp, np.hanning(4800) / 2400, "same") * .16
    out = open("mix.raw", "wb"); out.write((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); out.close()


if __name__ == "__main__":
    if sys.argv[1] == "still":
        world = art.World(); T = [float(x) for x in sys.argv[2:]]; cols = 2
        sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 960 * cols, 540 * -(-len(T) // cols)); sc = cairo.Context(sheet)
        for k, s in enumerate(T):
            b, c = canvas(); frame(c, world, s); sc.save(); sc.translate(k % cols * 960, k // cols * 540); sc.scale(.5, .5); sc.set_source_surface(c.get_target()); sc.paint(); sc.restore()
        sheet.write_to_png("still.png")
    elif sys.argv[1] == "cues":
        print({k: round(v, 2) for k, v in at.items()}); print(dict(WIPE0=WIPE0, A=RUN_A, B=RUN_B, C=RUN_C, D=RUN_D, E=RUN_E, F=RUN_F, END=END))
    else:
        N, J = int(END * FPS), 7; cut = [N * k // J for k in range(J + 1)]
        with Pool(J) as p: p.map(chunk, [(k, cut[k], cut[k + 1]) for k in range(J)])
        sound(); open("list.txt", "w").write("".join(f"file part{k}.mp4\n" for k in range(J)))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "list.txt", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "mix.raw", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5,aresample=48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", "python-dragon.mp4"], check=True)
        print("DONE", END)
