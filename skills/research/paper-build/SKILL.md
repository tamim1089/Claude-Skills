---
name: paper-build
description: Build and validate scientific manuscripts, supplements, figures and companion HTML using a project's existing toolchain or a suitable new one. Use for LaTeX, BibTeX, Typst, Quarto, Pandoc, journal export, PDF, HTML, or research artifact packaging.
---
# Manuscript build

Find the existing build command, source of truth and target venue. Preserve the existing editable source and use its chain first. Choose a format or forked companion only if the user asks for it or the target requires it. Read [production tool choices](references/build-tools.md) when a format or renderer needs a decision.

Build the requested output using pinned or recorded versions where relevant. Inspect warnings for missing citations, unresolved labels, font substitution and clipped or overfull material. Review the rendered first page, math-heavy sections, figure spreads and bibliography. Verify wide layouts, link behavior and mobile readability in HTML where relevant. Compare PDF page text or image rendering against source when extraction can hide details.

Keep local dependencies and assumptions explicit. Preserve an offline rendering fallback or static figure when an interactive extra is used. Package required sources and outputs for the actual venue. Ensure generated files stay out of editable collections when the repository already separates them. Report the build command, artifact paths, the checks that ran and any validation the environment prevented.
