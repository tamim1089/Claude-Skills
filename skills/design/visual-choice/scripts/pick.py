#!/usr/bin/env python3
"""Rank visual forms from references/catalogue.tsv for one reader's job.

  pick.py --job compare --rel magnitude --data quantitative --media print
  pick.py --job trace understand-mechanism --rel sequence state --data code -n 6
  pick.py --categories      row count per category
  pick.py --check           validate every tag in the catalogue

Scoring: 3 per matching job, 3 per matching relation, 1 per matching data kind.
--media and --cat filter. Text options (categories none and table) print first,
because a sentence or a table often does the job (SKILL.md step 4).
"""
import argparse, csv, difflib, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
CAT = os.path.join(HERE, "..", "references", "catalogue.tsv")

V = {
    "jobs": "identify recognize locate compare rank trace verify look-up see-trend see-spread "
            "see-outlier see-correlation see-part-whole understand-mechanism see-inside assemble "
            "act decide remember imagine feel explore",
    "relations": "identity appearance magnitude order change sequence cause branch state interaction "
                 "containment hierarchy topology adjacency location scale composition deviation "
                 "distribution correlation uncertainty flow layout difference atmosphere",
    "data": "quantitative ordinal categorical temporal geographic network hierarchical set "
            "physical-object interface code bytes text events none",
    "media": "print slide web interactive",
    "category": "none data table concept mechanism structure network process decision state sequence "
                "timeline map plan-section schematic cutaway-exploded photo screenshot instrument-image "
                "primary-source comparison identification instructional reference-sheet math "
                "model-render reconstruction simulation motion narrative explanatory-illustration "
                "editorial identity wayfinding typographic promotional atmospheric artwork composite",
}
V = {k: set(v.split()) for k, v in V.items()}


def tags(s):
    return {t.strip() for t in s.split(";") if t.strip()}


def load():
    with open(CAT, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def need_valid(field, given):
    for t in given:
        if t not in V[field]:
            near = difflib.get_close_matches(t, V[field], n=3)
            sys.exit(f"unknown {field} tag '{t}'. Close: {near or sorted(V[field])}")


def check(rows):
    bad, seen = 0, set()
    for r in rows:
        if r["id"] in seen:
            print("duplicate id", r["id"]); bad += 1
        seen.add(r["id"])
        if r["category"] not in V["category"]:
            print("category", r["id"], r["category"]); bad += 1
        for f in ("jobs", "relations", "data", "media"):
            for t in tags(r[f]) - V[f]:
                print(f, r["id"], t); bad += 1
    ex = sum(1 for r in rows if r["example"].strip())
    print(f"{len(rows)} rows, {bad} problems, {ex} with a published example")
    return bad


def show(r, score=None):
    head = f"{score:>3}  " if score is not None else "     "
    print(f"{head}{r['id']}  [{r['category']}]  {r['form']}")
    print(f"       get right: {r['must_get_right']}")
    if r["avoid_when"].strip():
        print(f"       avoid when: {r['avoid_when']}")
    if r["example"].strip():
        print(f"       example: {r['example']}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--job", nargs="*", default=[])
    p.add_argument("--rel", nargs="*", default=[])
    p.add_argument("--data", nargs="*", default=[])
    p.add_argument("--media")
    p.add_argument("--cat")
    p.add_argument("-n", type=int, default=8)
    p.add_argument("--categories", action="store_true")
    p.add_argument("--check", action="store_true")
    a = p.parse_args()
    rows = load()

    if a.check:
        sys.exit(1 if check(rows) else 0)
    if a.categories:
        c = Counter(r["category"] for r in rows)
        for k in sorted(V["category"], key=lambda k: -c[k]):
            print(f"{c[k]:>4}  {k}")
        return
    if not (a.job or a.rel):
        p.error("give at least --job or --rel (see SKILL.md step 1 and 2)")
    need_valid("jobs", a.job); need_valid("relations", a.rel); need_valid("data", a.data)
    if a.media: need_valid("media", [a.media])
    if a.cat: need_valid("category", [a.cat])

    scored = []
    for r in rows:
        if a.media and a.media not in tags(r["media"]):
            continue
        if a.cat and r["category"] != a.cat:
            continue
        j = len(tags(r["jobs"]) & set(a.job))
        rel = len(tags(r["relations"]) & set(a.rel))
        if j + rel == 0:
            continue
        scored.append((3 * j + 3 * rel + len(tags(r["data"]) & set(a.data)), r))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))

    text = [x for x in scored if x[1]["category"] in ("none", "table")][:2]
    rest = [x for x in scored if x[1]["category"] not in ("none", "table")][: a.n]
    if text:
        print("Text first: use one of these if it does the job.")
        for s, r in text:
            show(r, s)
        print()
    print("Visual forms, best match first. Compare the top two before choosing.")
    for s, r in rest:
        show(r, s)
    if not rest:
        print("     none matched; loosen the tags or write it as text.")


if __name__ == "__main__":
    main()
