# LaTeX build and layout

## Typography (in `assets/preamble.tex`)

- **Charter** body font: sturdy, readable, not thin. `lmodern`/Computer Modern looks thin on screen.
- `setstretch{1.12}` and `parskip 0.6em` with no indent. Reads well on screen, where most readers open the PDF.
- `microtype`, which removes most overfull lines by itself.
- `xurl` plus `\urlstyle{same}`: long URLs break anywhere, in the body font rather than a thin typewriter font.
- `float` for `[H]`, so figures stay next to their text in a document read top to bottom.
- `hyperref` with dark blue links; `titlesec` for compact section headings.

## Build

`bash scripts/build.sh main.tex` runs pdflatex twice and prints:
- the error count;
- the overfull box count;
- the undefined reference count;
- the page count.

Zero, zero, zero is the only acceptable state.

## Bibliography

- Use `thebibliography` in `references.tex`, input at the end of `main.tex`. It is simpler than BibTeX for a hand-verified list.
- Each entry has authors, title, venue and year, and a URL when one exists. Do not invent titles: if you cannot verify a title, give authors, venue, year and URL only.
- Run `python3 scripts/prune_bib.py main.tex references.tex` after editing. It keeps only cited entries and orders them by first citation.

## Layout fixes

| Problem | Fix, in order of preference |
|---|---|
| Last page holds only a few reference lines | `\setlength{\itemsep}{0pt}` in the bibliography; `\small` references; shrink the largest late figure by 0.1 `\linewidth` |
| Page starts with one orphan line of a paragraph | Move the next figure before the paragraph that describes it |
| Overfull line from a long file name or identifier | `\nolinkurl{...}` or `\path{...}` |
| Figure far from its reference | Use `[H]`; move the figure block right after the paragraph that first refers to it |
| Two related small figures | Side-by-side minipages |
| `echo '\end{document}'` in zsh writes an escape character | Use `printf '%s\n' '\end{document}'` |

After any layout change, rebuild and regenerate the contact sheet.
