#!/usr/bin/env python3
"""Scaffold a research document directory.

Usage: new_document.py <dir> --title "Literature review" [--subtitle "..."] [--author "Name"] [--date "September 2026"]

Creates <dir>/main.tex (preamble + section skeleton + \\input{references}), references.tex,
numbers.json, derivations.txt, figs/, and GATES.md wired to check_document.py.
The skeleton sections are an argument chain to adapt, not headings to keep.
"""
import argparse
import json
import os
import shutil

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BODY = r"""\documentclass[11pt]{article}
\input{preamble}

\title{\bfseries %(title)s%(subtitle)s}
\author{%(author)s}
\date{%(date)s}

\begin{document}
\maketitle

%% Each section exists because the previous one creates a need for it.
%% Replace the comments with the argument; delete sections that do no work.

\section{The problem}
%% Who has the problem, what goes wrong today, why it matters. Concrete scene first.
State the problem here~\cite{placeholder}.

\section{How the existing tool works}
%% Define the objects, give the construction, substitute to show it verifies.

\section{Where it fails}
%% The observation, how you reached it, and who pays. Cite what is already known.

\section{The fix}
%% Reasoning, construction, why a cheater fails, why the verifier learns nothing, measured cost.

\section{What is ours, and what is not checked}
%% known / not found / ours; name the sources still unread.

\input{references}
\end{document}
"""

REFS = r"""\begin{thebibliography}{99}
\small
\setlength{\itemsep}{0pt}

\bibitem{placeholder} Replace with: Authors. Title. Venue Year. \url{https://example.org}

\end{thebibliography}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("--title", required=True)
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--author", default="")
    ap.add_argument("--date", default=r"\today")
    a = ap.parse_args()
    os.makedirs(os.path.join(a.dir, "figs"), exist_ok=True)
    main_tex = os.path.join(a.dir, "main.tex")
    if os.path.exists(main_tex):
        raise SystemExit(f"{main_tex} exists; refusing to overwrite")
    sub = (r"\\[4pt]\large " + a.subtitle) if a.subtitle else ""
    open(main_tex, "w").write(BODY % dict(title=a.title, subtitle=sub, author=a.author, date=a.date))
    shutil.copy(os.path.join(SKILL, "assets", "preamble.tex"), os.path.join(a.dir, "preamble.tex"))
    open(os.path.join(a.dir, "references.tex"), "w").write(REFS)
    json.dump([], open(os.path.join(a.dir, "numbers.json"), "w"))
    open(os.path.join(a.dir, "derivations.txt"), "w").write(
        "# One LaTeX fragment per line that must stay in the document, e.g. a key substitution.\n")
    gates = open(os.path.join(SKILL, "assets", "GATES.md")).read().replace("<skill-dir>", SKILL)
    open(os.path.join(a.dir, "GATES.md"), "w").write(gates)
    print(f"scaffolded {a.dir}: main.tex preamble.tex references.tex numbers.json derivations.txt figs/ GATES.md")
    print(f"build:  bash {SKILL}/scripts/build.sh {main_tex}")
    print(f"check:  python3 {SKILL}/scripts/check_document.py {a.dir} all")


if __name__ == "__main__":
    main()
