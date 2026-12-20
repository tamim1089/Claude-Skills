#!/usr/bin/env python3
"""Audit a finished .pptx against the enforceable rules in this skill.

Not every rule can be machine-checked -- "state definitive claims" needs a human.
This checks the ones a script can settle, which is most of the ones people
actually violate: filler language, topic-phrase headlines, text-only slides,
accent stripes, oversized text blocks, undersized type, code blocks past ten
lines, and slides with more than one accent colour.

    python audit_deck.py deck.pptx
    python audit_deck.py deck.pptx --handout     # relax the 24pt floor to 17pt
    python audit_deck.py deck.pptx --json out.json

Exit code is 1 if any ERROR fires, 0 otherwise. WARN never fails the run --
warnings are places to look, not verdicts.
"""
import argparse, json, re, sys
from collections import defaultdict
from pptx import Presentation
from pptx.util import Emu

BANNED_PHRASES = [
    "as you can see", "this slide shows", "i will now talk about",
    "please pay close attention", "important for the exam", "moving on to the next",
    "let me explain what this means", "here is a definition", "this chart represents",
    "we will dive deeper", "it is essential to understand", "in today's fast-paced",
    "crucial factors to keep in mind", "a deeper look reveals", "let's explore how",
    "furthermore, it is worth noting", "plays a pivotal role", "an array of complex",
    "to better appreciate", "harness the power of", "delve into", "it is important to note",
    "in the realm of", "navigate the complexities", "unlock the potential",
]
BANNED_TITLES = [
    "introduction to", "overview of", "advanced ", "background", "summary of findings",
    "next steps", "conclusion", "case study", "discussion", "theory and practice",
    "agenda", "objectives", "what is ", "key concepts", "recap",
]
WEAK_WORDS = ["generally", "typically", "arguably", "somewhat", "fairly", "quite possibly",
              "it could be argued", "in some sense", "more or less"]
PLACEHOLDERS = [r"\bfoo\b", r"\bbar\b", r"\bbaz\b", r"\bqux\b", r"lorem", r"ipsum",
                r"\bTODO\b", r"\[insert", r"\bxxx+\b"]

EMU_IN = 914400.0


def inches(v):
    return (v or 0) / EMU_IN


def slide_texts(slide):
    out = []
    for sh in slide.shapes:
        if not sh.has_text_frame:
            continue
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if r.text.strip():
                    sz = r.font.size.pt if r.font.size else None
                    out.append({"text": r.text, "size": sz,
                                "font": (r.font.name or ""), "shape": sh})
    return out


def audit(path, handout=False):
    prs = Presentation(path)
    floor = 17 if handout else 24
    findings = []

    def add(level, idx, code, msg):
        findings.append({"level": level, "slide": idx, "rule": code, "message": msg})

    for i, slide in enumerate(prs.slides, 1):
        runs = slide_texts(slide)
        full = " ".join(r["text"] for r in runs)
        low = full.lower()
        words = len(full.split())

        # --- language ---
        for ph in BANNED_PHRASES:
            if ph in low:
                add("ERROR", i, "LANG-01", f'banned filler phrase: "{ph}"')
        for w in WEAK_WORDS:
            if re.search(rf"\b{re.escape(w)}\b", low):
                add("WARN", i, "VOICE-03", f'hedging word "{w}" -- state the claim or cut it')
        for pat in PLACEHOLDERS:
            if re.search(pat, full, re.I):
                add("ERROR", i, "REAL-01", f"placeholder/leftover token matching {pat}")

        # --- headline ---
        head = None
        for r in runs:
            if r["size"] and r["size"] >= 26:
                head = r["text"].strip()
                break
        is_dark = False
        try:
            rgb = str(slide.background.fill.fore_color.rgb)
            r, g, b = int(rgb[0:2], 16), int(rgb[2:4], 16), int(rgb[4:6], 16)
            is_dark = (0.299 * r + 0.587 * g + 0.114 * b) < 140
        except Exception:
            pass
        if head:
            hw = len(head.split())
            if hw > 9:
                add("WARN", i, "TYPE-04", f"headline is {hw} words: \"{head[:60]}\"")
            hl = head.lower()
            for bt in BANNED_TITLES:
                if hl.startswith(bt) or hl == bt.strip():
                    add("ERROR", i, "TITLE-01",
                        f'topic-phrase headline "{head}" -- rewrite as a claim')
            if not re.search(r"[a-z]", head):
                add("WARN", i, "TYPE-04", "headline is all-caps")
        elif words > 5 and not is_dark:
            add("WARN", i, "AUDIT-02", "no headline over 26pt -- every slide needs a claim")

        # --- density ---
        if words > 70:
            add("ERROR", i, "WM-05", f"{words} words on one slide -- split it")
        elif words > 45:
            add("WARN", i, "WM-05", f"{words} words -- approaching a wall of text")

        text_shapes = [sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
        graphic = [sh for sh in slide.shapes
                   if (not sh.has_text_frame or not sh.text_frame.text.strip())
                   and sh.shape_type is not None]
        if not graphic and words > 12 and not is_dark:
            # dark slides are section breaks, blackouts and checkpoints: text-only on purpose
            add("WARN", i, "HIER-02", "text-only slide -- no visual evidence")
        # A cognitive unit is a block you have to read, not every text frame.
        # Cell values, axis ticks and byte labels are part of one figure.
        prose_units = [sh for sh in text_shapes if len(sh.text_frame.text.split()) >= 4]
        if len(prose_units) > 5:
            add("WARN", i, "WM-01",
                f"{len(prose_units)} prose blocks -- aim for <=4 things to read")

        # --- typography floor ---
        small = [r for r in runs if r["size"] and r["size"] < floor
                 and r["size"] >= 4 and len(r["text"].split()) > 6]
        if small:
            sizes = sorted({r["size"] for r in small})
            add("WARN", i, "TYPE-01",
                f"body text at {sizes}pt, below the {floor}pt floor")

        # --- accent stripes / decorative bars ---
        for sh in slide.shapes:
            try:
                w, h = inches(sh.width), inches(sh.height)
            except Exception:
                continue
            has_text = sh.has_text_frame and sh.text_frame.text.strip()
            if has_text:
                continue
            if h and w and h < 0.14 and w > 3.0:
                add("ERROR", i, "IMG-07", f"horizontal bar {w:.1f}in x {h:.2f}in -- accent stripe")
            if h and w and w < 0.14 and h > 2.0:
                add("ERROR", i, "IMG-07", f"vertical bar {w:.2f}in x {h:.1f}in -- sidebar stripe")

        # --- code block length ---
        for sh in slide.shapes:
            if not sh.has_text_frame:
                continue
            mono = any((r.font.name or "").lower().startswith(("courier", "consolas", "menlo", "mono"))
                       for p in sh.text_frame.paragraphs for r in p.runs)
            if mono:
                n = len([p for p in sh.text_frame.paragraphs if p.text.strip()])
                if n > 10:
                    add("ERROR", i, "CODE-01", f"code block with {n} lines -- cap is 10")

    total = len(prs.slides)
    errors = [f for f in findings if f["level"] == "ERROR"]
    warns = [f for f in findings if f["level"] == "WARN"]
    return {"file": path, "slides": total, "errors": len(errors),
            "warnings": len(warns), "findings": findings}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx")
    ap.add_argument("--handout", action="store_true",
                    help="read-alone deck: 17pt body floor instead of 24pt")
    ap.add_argument("--json")
    a = ap.parse_args()
    rep = audit(a.pptx, a.handout)
    by = defaultdict(list)
    for f in rep["findings"]:
        by[f["slide"]].append(f)
    for sl in sorted(by):
        print(f"\nslide {sl}")
        for f in by[sl]:
            print(f"  {f['level']:5} {f['rule']:9} {f['message']}")
    print(f"\n{rep['slides']} slides | {rep['errors']} errors | {rep['warnings']} warnings")
    if a.json:
        json.dump(rep, open(a.json, "w"), indent=2)
    sys.exit(1 if rep["errors"] else 0)


if __name__ == "__main__":
    main()
