#!/usr/bin/env python3
"""Measure a slide PDF as one design: type, space, edges, density, layout rhythm.  usage: audit_deck.py deck.pdf"""
import sys, warnings, collections as C
warnings.filterwarnings("ignore")
import pymupdf
d = pymupdf.open(sys.argv[1]); W, H = d[0].rect.width, d[0].rect.height; k = 960 / W      # sizes as on a 13.33 in (960 pt) slide
sizes, fams, lefts, shape, rows, tight = C.Counter(), C.Counter(), C.Counter(), [], [], []
for n, p in enumerate(d, 1):
    lines = []
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            s = [x for x in l["spans"] if x["text"].strip()]
            if not s: continue
            for x in s: sizes[round(x["size"] * k * 2) / 2] += len(x["text"]); fams[x["font"].split("+")[-1].split("-")[0]] += len(x["text"])
            m = max(s, key=lambda x: len(x["text"])); x0, x1, base = min(x["bbox"][0] for x in s), max(x["bbox"][2] for x in s), m["origin"][1]
            lines.append((x0, x1, base, m["size"], "".join(x["text"] for x in s)))
    body = [l for l in lines if .14 * H < l[2] < .845 * H]; foot = [l for l in lines if l[2] >= .845 * H]
    ws = [w for w in p.get_text("words") if .14 * H < w[3] < .845 * H]; big = [i for i in p.get_image_info() if (i["bbox"][2] - i["bbox"][0]) * (i["bbox"][3] - i["bbox"][1]) > .05 * W * H]; words = len(ws); img = sum(max(0, (i["bbox"][2] - i["bbox"][0]) * (i["bbox"][3] - i["bbox"][1])) for i in big) / (W * H)
    low = max([l[2] for l in body], default=0); gap = (min([f[2] - f[3] for f in foot], default=H) - low) * k
    for l in body: lefts[round(l[0] / W * 100)] += 1
    for a in lines:
        for b in lines:
            if a is not b and 0 < b[2] - a[2] < .98 * max(a[3], b[3]) and min(a[1], b[1]) - max(a[0], b[0]) > 8 and abs(a[3] - b[3]) > .3: tight.append((n, a[4][:34], b[4][:34]))
    right = sum(w[0] > .62 * W for w in ws) / max(words, 1); m = max(big, key=lambda i: (i["bbox"][2] - i["bbox"][0]) * (i["bbox"][3] - i["bbox"][1]), default=None); w = m and (m["bbox"][2] - m["bbox"][0]) / W; c = m and (m["bbox"][0] + m["bbox"][2]) / 2 / W
    mono = any("Mono" in x["font"] for b in p.get_text("dict")["blocks"] for l in b.get("lines", []) for x in l["spans"])
    kind = ("picture across" if w > .85 else "picture right" if c > .55 else "picture left" if c < .45 else "picture centre") if m else "code" if mono else "text right" if right > .45 and words > 25 else "text or table"
    shape.append(kind); wide = [len(l[4]) for l in body if len(l[4]) > 25]; rows.append((n, words, round(img * 100), round(gap), max(wide, default=0), kind))
print("families:", dict(fams)); print("sizes (pt at 13.33 in: characters):", dict(sorted(sizes.items()))); near = sorted(sizes)
print("sizes closer than 12%:", [(a, b) for a, b in zip(near, near[1:]) if b / a < 1.12]); print("left edges used on 2+ lines (% of width):", sorted(x for x, c in lefts.items() if c > 1))
print("slide words image% gap-above-footnote(pt) longest-line layout"); [print("%5d %5d %6d %12d %12d   %s" % r) for r in rows]
run = best = 1
for a, b in zip(shape, shape[1:]): run = run + 1 if a == b else 1; best = max(best, run)
print("longest run of one layout:", best, "| layouts:", dict(C.Counter(shape))); print("text lines nearly touching:", tight[:12])
