#!/usr/bin/env python3
"""Verification gates for a research PDF.

Usage:  check_document.py <doc-dir> <gate|all> [--main main.tex]

Expects in <doc-dir>: the main .tex (default main.tex, \\input files are expanded),
its built .pdf and .log, and optionally numbers.json, derivations.txt, figs/.
Prints PASS-<gate> or FAIL-<gate> with details; exit 0 only if every requested gate passes.

Gates
  build        no LaTeX errors, overfull boxes or undefined references in the log
  cites        the set of cited keys equals the set of \\bibitem keys
  figures      every \\includegraphics file exists and every figure label is \\ref'd
  language     no banned word or phrase in the rendered PDF text
  derivations  every non-empty line of derivations.txt appears verbatim in the source
  numbers      every entry of numbers.json matches its result file and appears in the source
  layout       warnings only (never fails): stub last page
"""
import json
import os
import re
import subprocess
import sys

BANNED = [
    # drama and surprise
    r"surpris\w*", r"remarkabl\w*", r"striking\w*", r"now the gap", r"here is the catch",
    r"this is where it gets",
    # signposting and self-narration
    r"put the pieces together", r"it is worth noting", r"it is worth", r"notably", r"importantly",
    r"the important point", r"matter later", r"remember that", r"in this section we",
    r"clearest picture", r"convinced me", r"i say so", r"reminded me",
    # marketing
    r"novel", r"breakthrough\w*", r"cutting-edge", r"state-of-the-art", r"seamless\w*",
    r"revolutionar\w*", r"game-chang\w*", r"unprecedented",
    # filler intensifiers
    r"simply", r"truly", r"very", r"exactly", r"clearly", r"obviously", r"crucial\w*",
    # model tics
    r"delve\w*", r"tapestry", r"realm", r"in today's world", r"plays a key role",
]


def expand(path, seen=None):
    seen = seen or set()
    path = os.path.abspath(path)
    if path in seen or not os.path.exists(path):
        return ""
    seen.add(path)
    src = open(path, encoding="utf-8", errors="ignore").read()
    base = os.path.dirname(path)

    def repl(m):
        name = m.group(1)
        cand = os.path.join(base, name if name.endswith(".tex") else name + ".tex")
        return expand(cand, seen)
    return re.sub(r"\\input\{([^}]*)\}", repl, src)


class Doc:
    def __init__(self, d, main):
        self.dir = d
        self.main = os.path.join(d, main)
        stem = os.path.splitext(self.main)[0]
        self.pdf, self.log = stem + ".pdf", stem + ".log"
        self.src = expand(self.main)
        self.body = re.sub(r"(?<!\\)%.*", "", self.src)          # drop comments

    def text(self):
        return subprocess.run(["pdftotext", self.pdf, "-"], capture_output=True, text=True).stdout


def g_build(doc):
    if not os.path.exists(doc.log):
        return False, "no .log: build first"
    log = open(doc.log, errors="ignore").read()
    errs = len(re.findall(r"^!", log, re.M))
    over = log.count("Overfull")
    undef = len(re.findall(r"(Citation|Reference) `[^']*' .*undefined", log)) + \
        len(re.findall(r"There were undefined references", log))
    return errs == 0 and over == 0 and undef == 0, f"errors={errs} overfull={over} undefined={undef}"


def g_cites(doc):
    cited = {k.strip() for m in re.findall(r"\\cite[pt]?\*?(?:\[[^]]*\])?\{([^}]*)\}", doc.body) for k in m.split(",")}
    items = set(re.findall(r"\\bibitem(?:\[[^]]*\])?\{([^}]*)\}", doc.body))
    ok = cited == items and len(items) > 0
    return ok, f"cited-not-in-bib={sorted(cited - items)} bib-not-cited={sorted(items - cited)}"


def g_figures(doc):
    labels = set(re.findall(r"\\label\{(fig:[^}]*)\}", doc.body))
    refs = set(re.findall(r"\\(?:auto|c|C)?ref\{(fig:[^}]*)\}", doc.body))
    gpath = re.findall(r"\\graphicspath\{\{([^}]*)\}", doc.body)
    roots = [os.path.join(doc.dir, g) for g in gpath] + [doc.dir]
    missing = []
    for f in re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]*)\}", doc.body):
        if not any(os.path.exists(os.path.join(r, f)) or os.path.exists(os.path.join(r, f + ".png"))
                   or os.path.exists(os.path.join(r, f + ".pdf")) for r in roots):
            missing.append(f)
    unref = labels - refs
    return not missing and not unref, f"missing-files={missing} unreferenced={sorted(unref)}"


def g_language(doc, extra=None):
    raw = doc.text()
    # The bibliography holds other authors' titles verbatim, so the scan stops at its heading.
    cut = [m.start() for m in re.finditer(r"^\s*References\s*$", raw, re.M)]
    if cut:
        raw = raw[:cut[-1]]
    t = " ".join(raw.lower().split())
    t = re.sub(r"(\w)- (\w)", r"\1\2", t)                          # undo line-end hyphenation
    hits = []
    for pat in BANNED + (extra or []):
        m = re.search(r"\b" + pat + r"\b", t)
        if m:
            i = m.start()
            hits.append(f"{m.group(0)!r} in '...{t[max(0, i - 40):i + 40]}...'")
    return not hits, f"hits={hits}"


def g_derivations(doc):
    p = os.path.join(doc.dir, "derivations.txt")
    if not os.path.exists(p):
        return True, "no derivations.txt (skipped)"
    need = [l.rstrip("\n") for l in open(p) if l.strip() and not l.startswith("#")]
    miss = [n for n in need if n not in doc.src]
    return not miss, f"required={len(need)} missing={miss}"


def _lookup(obj, key):
    for part in str(key).split("."):
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj


def g_numbers(doc):
    p = os.path.join(doc.dir, "numbers.json")
    if not os.path.exists(p):
        return True, "no numbers.json (skipped)"
    bad = []
    entries = json.load(open(p))
    for e in entries:
        src = os.path.join(doc.dir, e["file"])
        try:
            val = _lookup(json.load(open(src)), e["key"]) * e.get("scale", 1)
            want = format(val, e.get("fmt", "")).replace(",", e.get("thousands", ","))
        except Exception as ex:                                      # noqa: BLE001
            bad.append(f"{e['text']}: cannot read {e['file']}:{e['key']} ({ex})")
            continue
        if want != e["text"]:
            bad.append(f"text says {e['text']} but {e['file']}:{e['key']} gives {want}")
        elif e["text"] not in doc.src:
            bad.append(f"{e['text']} not found in the source")
    return not bad, f"checked={len(entries)} problems={bad}"


def g_layout(doc):
    try:
        info = subprocess.run(["pdfinfo", doc.pdf], capture_output=True, text=True).stdout
        pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
        last = subprocess.run(["pdftotext", "-f", str(pages), "-l", str(pages), doc.pdf, "-"],
                              capture_output=True, text=True).stdout
        lines = [l for l in last.splitlines() if l.strip() and not l.strip().isdigit()]
        warn = [f"last page has only {len(lines)} lines"] if len(lines) < 6 else []
        return True, f"pages={pages} warnings={warn}"
    except Exception as ex:                                          # noqa: BLE001
        return True, f"layout not checked ({ex})"


GATES = {"build": g_build, "cites": g_cites, "figures": g_figures, "language": g_language,
         "derivations": g_derivations, "numbers": g_numbers, "layout": g_layout}


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    d, which = argv[1], argv[2]
    main_tex = argv[argv.index("--main") + 1] if "--main" in argv else "main.tex"
    doc = Doc(d, main_tex)
    names = list(GATES) if which == "all" else [which]
    ok_all = True
    for n in names:
        ok, detail = GATES[n](doc)
        ok_all &= ok
        print(("PASS-" if ok else "FAIL-") + n, detail)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
