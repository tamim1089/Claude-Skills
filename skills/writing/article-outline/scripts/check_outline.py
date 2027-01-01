#!/usr/bin/env python3
"""Check an article outline. Usage: check_outline.py new.md [--old old.md ...] [--max 5]"""
import argparse, re
from pathlib import Path

SKIP = set("a an and any as at by each every for from in into is it its of on or that the then these this to was what which who why with your".split())

def topics(path):
    """Table rows ("| 3 | Topic |"), or numbered list lines ("3. Topic") when there is no such table."""
    found, lines = [], Path(path).read_text(encoding="utf-8").splitlines()
    rows = [re.match(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", x) for x in lines]
    if not any(rows):
        rows = [re.match(r"\s*(\d+)\.\s+(.+)", x) for x in lines]
    for m in rows:
        if m:
            text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", m[2])
            found.append((int(m[1]), re.split(r"\s\(|:\s*`", text)[0].strip(" *`")))
    return found

def words(text):
    """Main words, cut to five letters so that 'quantization' meets 'quantize'."""
    return {w[:5] for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in SKIP}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("new"); p.add_argument("--old", nargs="*", default=[]); p.add_argument("--max", type=int, default=5)
    a = p.parse_args()
    text, new = Path(a.new).read_text(encoding="utf-8"), topics(a.new)
    problems = []
    if not new: raise SystemExit(f"no numbered topics in {a.new}")
    nums = [n for n, _ in new]
    if nums != list(range(1, len(nums) + 1)): problems.append("numbers are not 1, 2, 3 ... without gaps")
    problems += [f"{n}: {len(t.split())} words: {t}" for n, t in new if len(t.split()) > a.max]
    if re.search("[\u2013\u2014]", text): problems.append("has an en dash or em dash")
    if re.search(r"^#+.*\blimit(s|ations)\b", text, re.I | re.M): problems.append("has a Limits heading, see step 5")
    for link in re.findall(r"\]\(([^)#\s]+)", text):
        if not re.match(r"[a-z]+:", link) and not (Path(a.new).parent / link).exists(): problems.append(f"missing file: {link}")
    print(f"{len(new)} topics"); print("\n".join("  fix  " + x for x in problems) or "  no problems")
    for old in a.old:
        lost = []
        for n, t in topics(old):
            w = words(t)
            best = max(new, key=lambda x: len(w & words(x[1])))
            if w and len(w & words(best[1])) / len(w) < 0.5: lost.append(f"  look  {n}. {t}")
        print(f"\n{old}: {len(lost)} topics without a close match"); print("\n".join(lost))
    return 1 if problems else 0

if __name__ == "__main__":
    raise SystemExit(main())
