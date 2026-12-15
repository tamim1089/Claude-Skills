#!/usr/bin/env python3
"""Keep only cited \\bibitem entries, ordered by first citation.
Usage: prune_bib.py main.tex references.tex   (rewrites references.tex; keeps a .bak)"""
import re, shutil, sys

main, bib = sys.argv[1], sys.argv[2]
body = open(main).read()
order = {}
for m in re.finditer(r"\\cite[pt]?\*?(?:\[[^]]*\])?\{([^}]*)\}", body):
    for k in m.group(1).split(","):
        order.setdefault(k.strip(), len(order))
src = open(bib).read()
head, rest = src.split("\\bibitem", 1)
rest = "\\bibitem" + rest
tail = ""
if "\\end{thebibliography}" in rest:
    rest, tail = rest.split("\\end{thebibliography}", 1)
    tail = "\\end{thebibliography}" + tail
items = [x.strip() for x in re.split(r"\n(?=\\bibitem)", rest.strip()) if x.strip()]
key = lambda it: re.match(r"\\bibitem(?:\[[^]]*\])?\{([^}]*)\}", it).group(1)
have = {key(i) for i in items}
keep = sorted([i for i in items if key(i) in order], key=lambda i: order[key(i)])
shutil.copy(bib, bib + ".bak")
open(bib, "w").write(head + "\n\n".join(keep) + "\n\n" + tail)
print(f"kept {len(keep)} of {len(items)}; dropped {sorted(have - set(order))}; missing entries {sorted(set(order) - have)}")
