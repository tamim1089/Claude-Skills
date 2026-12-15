#!/usr/bin/env bash
# Two-pass pdflatex build with a one-line problem summary.  Usage: build.sh main.tex
set -u
tex="${1:-main.tex}"; dir="$(cd "$(dirname "$tex")" && pwd)"; base="$(basename "$tex" .tex)"
cd "$dir" || exit 2
for i in 1 2; do pdflatex -interaction=nonstopmode -halt-on-error "$base.tex" >/dev/null 2>&1; done
log="$base.log"
errs=$(grep -c '^!' "$log" 2>/dev/null || true)
over=$(grep -c 'Overfull' "$log" 2>/dev/null || true)
undef=$(grep -cE "undefined|There were undefined references" "$log" 2>/dev/null || true)
pages=$(pdfinfo "$base.pdf" 2>/dev/null | awk '/Pages/{print $2}')
echo "build: errors=$errs overfull=$over undefined=$undef pages=${pages:-none}"
[ "$errs" = "0" ] && [ -n "${pages:-}" ]
