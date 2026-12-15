# Choose a manuscript build

| Format | Use when | Tools |
| --- | --- | --- |
| Venue-native LaTeX | The conference/journal gives a class/style or the work has advanced typesetting | Existing engine with TeX Live, `latexmk`, BibTeX/Biber, TikZ/PGFPlots and venue classes. Check the class's requirements before switching engines. |
| Typst | The user wants a new document and the target accepts Typst or standalone PDF | [Typst](https://typst.app/docs/) for markup, math, bibliographies and reproducible export. Vendor or pin necessary packages where appropriate. |
| Portable source and web companion | Source needs multiple outputs, code references, diagrams or a demonstrable research artifact | [Pandoc](https://pandoc.org/MANUAL.html) or [Quarto](https://quarto.org/docs/authoring/figures.html). Choose CSL/BibTeX, an HTML math renderer and a PDF engine as needed. |
| Executable analysis | Data analysis or a training probe should be inspectable and repeatable | Jupyter, Jupyter Book, Quarto, R Markdown, a Makefile, or the project's scripts with pinned dependencies and well-defined inputs. Re-run from a clean state and inspect execution order. |
| Interactive supplement | Interaction exposes details a static page cannot | HTML/SVG, a reproducible notebook or demonstration app. Include a static form and requirements where appropriate. |
| Word, journal production or archival submission | A required office, archival or journal workflow governs | Use the venue-supplied template, LibreOffice or Pandoc conversion where suitable, or the existing publishing workflow. Validate comments, references and equations after conversion. |

## Verify the output

- Run the project's documented build in a temporary output directory or a clean checkout when feasible. Follow venue constraints for anonymous submissions, accessibility, figure formats and supplementary files. Confirm active submission rules before uploading anywhere.
- Check all cross-references, figure filenames and case, citations, warnings and fonts. Test fresh dependencies as allowed. Avoid filling absent information with placeholders that look like real data.
- PDF: inspect page geometry, full spreads and raster overlays at expected print size. Test searchable text and fonts. Re-render fonts or math after any pipeline change. Use targeted inspections and `qpdf --check` if installed.
- HTML: verify controls, links, mobile layout, follow-along order, alternative text and formulas. Make the visible core usable when its enhancements are unavailable. Record whether local assets and network dependencies were used.
- Confirm the package contains all inputs needed for the target. Journal and arXiv upload rules differ; verify target-specific build rules where they matter. Keep editable components with their output.

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
pandoc draft.md --citeproc --mathml --standalone -o draft.html
typst compile main.typ main.pdf
```

Commands are conditional choices. Existing project commands take precedence. Use `rg` over build logs to find unresolved references and consequential warnings.

[arXiv submission guide](https://info.arxiv.org/help/submit/index.html) · [Pandoc manual](https://pandoc.org/MANUAL.html) · [Jupyter Book](https://jupyterbook.org/)
