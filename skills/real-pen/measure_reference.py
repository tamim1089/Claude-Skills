"""Measure real pen lines in the notebook reference photo: width and darkness across the line, scaled by the ruled lines."""
import cv2, numpy as np, sys
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
g = cv2.imread(sys.argv[1], 0).astype(np.float32); H, W = g.shape
# rule spacing from rows of an area holding only ruled lines
for (x0, x1, y0, y1) in ((300, 700, 780, 900), (20, 240, 900, 960), (560, 700, 700, 860)):
    r = g[y0:y1, x0:x1].mean(1); r = r - gf(r, 12); ac = np.correlate(r, r, 'full')[len(r) - 1:]
    pk = [i for i in range(15, len(ac) - 1) if ac[i] > ac[i - 1] and ac[i] > ac[i + 1]]
    print('rule spacing px', (x0, y0), pk[:3])
paper = gf(cv2.dilate(g, np.ones((15, 15), np.uint8)), 6)
d = np.clip(paper - g, 0, None)                         # darkness above local paper
s = 1.0; D = gf(d, s)
dx, dy = np.gradient(D); dyy, dxy = np.gradient(dx); _, dxx = np.gradient(dy)
# ridge: strongest curvature across the line
tmp = np.sqrt(((dxx - dyy) / 2) ** 2 + dxy ** 2); l2 = (dxx + dyy) / 2 - tmp
theta = .5 * np.arctan2(2 * dxy, dxx - dyy)
ridge = (l2 < -1.2) & (D > 22)
ys, xs = np.nonzero(ridge); rng = np.random.default_rng(1); pick = rng.choice(len(xs), min(9000, len(xs)), replace=False)
W_, Dp, Ar = [], [], []
ts = np.arange(-7, 7.01, .25)
for i in pick:
    x, y = xs[i], ys[i]
    if x < 8 or y < 8 or x > W - 9 or y > H - 9: continue
    # normal direction = eigenvector of the most negative curvature
    th = theta[y, x] + np.pi / 2 * 0
    a = .5 * np.arctan2(2 * dxy[y, x], dxx[y, x] - dyy[y, x]) + np.pi / 2
    nx, ny = np.cos(a), np.sin(a)
    pr = mc(d, [y + ts * ny, x + ts * nx], order=1)
    c = len(ts) // 2; j = c - 4 + np.argmax(pr[c - 4:c + 5]); pk = pr[j]
    if pk < 25: continue
    base = np.median(np.r_[pr[:6], pr[-6:]]); h = pk - base
    if h < 20: continue
    l = j
    while l > 0 and pr[l] > base + h / 2: l -= 1
    r = j
    while r < len(ts) - 1 and pr[r] > base + h / 2: r += 1
    if l == 0 or r == len(ts) - 1: continue
    W_.append((r - l) * .25); Dp.append(pk); Ar.append(np.clip(pr[l:r + 1] - base, 0, None).sum() * .25)
W_, Dp, Ar = map(np.array, (W_, Dp, Ar))
print('samples', len(W_), 'paper grey median', round(float(np.median(paper)), 1), 'darkest pixel', g.min())
print('FWHM px  p5 %.2f p25 %.2f p50 %.2f p75 %.2f p95 %.2f' % tuple(np.percentile(W_, [5, 25, 50, 75, 95])))
print('darkness above paper  p5 %.0f p25 %.0f p50 %.0f p75 %.0f p95 %.0f' % tuple(np.percentile(Dp, [5, 25, 50, 75, 95])))
for a, b in ((20, 45), (45, 70), (70, 100), (100, 130), (130, 255)):
    m = (Dp >= a) & (Dp < b); print('darkness %3d-%3d: n %5d median FWHM %.2f px' % (a, b, m.sum(), np.median(W_[m]) if m.sum() else 0))
print('corr(width, darkness) %.2f' % np.corrcoef(W_, Dp)[0, 1])
