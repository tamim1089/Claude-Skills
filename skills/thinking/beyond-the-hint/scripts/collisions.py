#!/usr/bin/env python3
"""Find text over text, lines through text, text on pictures and text off the page in a slide PDF.  usage: collisions.py deck.pdf"""
import sys, pymupdf
R = pymupdf.Rect; total = 0
for n, p in enumerate(pymupdf.open(sys.argv[1]), 1):
    W, H = p.rect.width, p.rect.height; m = .02 * W; out = []; spans = []
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                if not s["text"].strip(): continue
                flat = abs(l["dir"][0]) > .9; x0, y0, x1, y1 = s["bbox"]; z = s["size"]; y = s["origin"][1]
                core = R(x0 + .6, y - .45 * z, x1 - .6, y - .05 * z) if flat else R(x0 + .25 * (x1 - x0), y0 + .6, x1 - .25 * (x1 - x0), y1 - .6)   # x-height band, the part that must stay clear
                spans.append((core, s["text"].strip()[:40], z))
                if x0 < m or x1 > W - m or y1 > H or y0 < 0: out.append("off the page: " + s["text"][:50])
    for i, (a, t, _) in enumerate(spans):
        for b, u, _ in spans[i + 1:]:
            if not (a & b).is_empty and (a & b).width > .8 and (a & b).height > .8: out.append("text on text: %r / %r" % (t, u))
    edges = []; fills = []
    for k, g in enumerate(p.get_drawings()):
        if g["fill"] == (1, 1, 1) and g["type"] == "f": fills.append((k, g["rect"]))
        if "s" not in g["type"]:
            if min(g["rect"].width, g["rect"].height) < 1.5 and not g["rect"].is_empty: edges.append((k, g["rect"]))   # rules drawn as thin filled boxes
            continue
        for it in g["items"]:
            if it[0] == "l": edges.append((k, R(it[1], it[2]).normalize()))
            elif it[0] == "re": r = it[1]; edges += [(k, R(r.x0, r.y0, r.x1, r.y0)), (k, R(r.x0, r.y1, r.x1, r.y1)), (k, R(r.x0, r.y0, r.x0, r.y1)), (k, R(r.x1, r.y0, r.x1, r.y1))]
    for a, t, _ in spans:
        for k, e in edges:
            if e.x0 <= a.x1 and e.x1 >= a.x0 and e.y0 <= a.y1 and e.y1 >= a.y0 and not any(j > k and f.contains(a) for j, f in fills): out.append("line through text: %r" % t); break
        for im in p.get_image_info():
            q = R(im["bbox"]) & a
            if not q.is_empty and q.width > 1: out.append("text on picture: %r" % t); break
    total += len(out); [print("slide %d  %s" % (n, o)) for o in out]
print("problems:", total)
