#!/usr/bin/env python3
"""Render notes pages through realpen from the stroke JSON that notes2.ts writes when REALPEN_DUMP=1.
Usage: notes_render.py PEN OUTDIR page1.strokes.json [page2.strokes.json ...]"""
import json, os, sys, numpy as np, cv2
from realpen import Sheet
pen, outdir, files = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(outdir, exist_ok=True)
for f in files:
    d = json.load(open(f)); name = os.path.basename(f).split('.')[0]
    s = Sheet(*d['page_mm'], pen=pen, seed=sum(map(ord, name)))
    rng = np.random.default_rng(sum(map(ord, name)))
    base = .85; n = len(d['strokes'])
    wander = np.zeros(n)                                                            # the hand presses a little harder and softer, then settles back
    for j in range(1, n): wander[j] = .998 * wander[j - 1] + rng.normal(0, .008)
    for i, st in enumerate(d['strokes']):
        pts = np.array(st['p'], float)
        gap = np.hypot(*(pts[0] - np.array(d['strokes'][i - 1]['p'][-1]))) if i else 50.
        pause = .03 + min(.4, gap / 200) + (rng.exponential(4) if rng.random() < .01 else 0)    # lifts between letters are short, a longer stop now and then
        s.stroke(pts, force=np.clip(base + wander[i], .45, 1.5), pause_s=pause)
    s.finish(); s.save_pdf(f'{outdir}/{name}.pdf')
    cv2.imwrite(f'{outdir}/{name}.png', s.grey(120)); cv2.imwrite(f'{outdir}/{name}_zoom.png', s.crop(20, 15, 110, 75, dpi=300))
    print(name, s.report(), flush=True)
