#!/usr/bin/env python3
"""Crop figures out of paper PDFs.

Automatic:  extract_figs.py --papers papers/ --out figs_raw/ [--max-pages 40]
    For each 'Figure N' / 'Fig. N' caption, crop the union of vector drawings and images
    between the previous caption (or page top) and the caption. Writes <out>/index.json.
By clip:    extract_figs.py --pdf paper.pdf --page 3 --clip x0,y0,x1,y1 --out figs/name.png
By text:    extract_figs.py --pdf paper.pdf --find "Figure 2:" --out figs/name.png [--height 320]
    Crops the region above the first occurrence of the text (use when auto-crop fails).
Always look at a crop before using it: two-column layouts and body text fool the heuristic.
Needs PyMuPDF (pip install pymupdf).
"""
import argparse, glob, json, os, re, sys
import pymupdf as fitz

CAP = re.compile(r"^\s*(Figure|Fig\.)\s*(\d+)[\.:]?", re.I)


def auto(papers, out, max_pages):
    os.makedirs(out, exist_ok=True)
    index = {}
    for pdf in sorted(glob.glob(os.path.join(papers, "*.pdf"))):
        name = os.path.splitext(os.path.basename(pdf))[0]
        doc = fitz.open(pdf)
        n = 0
        for pno, page in enumerate(doc):
            if pno >= max_pages:
                break
            W, H = page.rect.width, page.rect.height
            caps = sorted([b for b in page.get_text("blocks") if CAP.match(b[4])], key=lambda b: b[1])
            if not caps:
                continue
            shapes = [d["rect"] for d in page.get_drawings() if d["rect"].width > 2 or d["rect"].height > 2]
            for img in page.get_images(full=True):
                try:
                    bb = page.get_image_bbox(img)
                    if not bb.is_infinite:
                        shapes.append(bb)
                except Exception:
                    pass
            top = 40
            for cb in caps:
                cy = cb[1]
                region = [r for r in shapes if r.y1 <= cy + 6 and r.y0 >= top - 2
                          and r.width < W * 0.98 and not (r.height < 3 and r.width > W * 0.6)]
                if region:
                    u = fitz.Rect(region[0])
                    for r in region[1:]:
                        u |= r
                    u = fitz.Rect(max(u.x0 - 6, 0), max(u.y0 - 6, 0), min(u.x1 + 6, W), min(cy - 1, H))
                    if u.width > 120 and u.height > 60:
                        n += 1
                        fn = os.path.join(out, f"{name}_p{pno + 1}_f{CAP.match(cb[4]).group(2)}.png")
                        page.get_pixmap(clip=u, dpi=220).save(fn)
                        index[fn] = {"paper": name, "page": pno + 1,
                                     "caption": " ".join(cb[4].split())[:300],
                                     "w": round(u.width), "h": round(u.height)}
                top = cb[3]
        print(f"{name:<24} {n} figures")
    json.dump(index, open(os.path.join(out, "index.json"), "w"), indent=1)
    print("total", len(index), "->", os.path.join(out, "index.json"))
    return index


def clip(pdf, page, box, out):
    doc = fitz.open(pdf)
    r = fitz.Rect(*[float(v) for v in box.split(",")])
    doc[page - 1].get_pixmap(clip=r, dpi=220).save(out)
    print(out)


def find(pdf, text, out, height):
    doc = fitz.open(pdf)
    for page in doc:
        hits = page.search_for(text)
        if hits:
            y = hits[0].y0
            r = fitz.Rect(20, max(0, y - height), page.rect.width - 20, y - 1)
            page.get_pixmap(clip=r, dpi=220).save(out)
            print(out, "page", page.number + 1)
            return
    sys.exit(f"text not found: {text!r}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--papers"); ap.add_argument("--out", required=True)
    ap.add_argument("--max-pages", type=int, default=40)
    ap.add_argument("--pdf"); ap.add_argument("--page", type=int); ap.add_argument("--clip")
    ap.add_argument("--find"); ap.add_argument("--height", type=float, default=320)
    a = ap.parse_args()
    if a.papers:
        auto(a.papers, a.out, a.max_pages)
    elif a.pdf and a.clip and a.page:
        clip(a.pdf, a.page, a.clip, a.out)
    elif a.pdf and a.find:
        find(a.pdf, a.find, a.out, a.height)
    else:
        ap.error("use --papers, or --pdf with --page/--clip, or --pdf with --find")
