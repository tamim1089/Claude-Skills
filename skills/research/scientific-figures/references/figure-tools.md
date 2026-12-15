# Practical figure tools on Ubuntu

Choose the required representation first. Inspect dependencies already in the repository and local machine. Pin or record versions for reproducible work and prefer a plain local fallback. The first tool in each row is a sensible starting point if it fits the evidence and the existing project. No packages are required merely to use the text skills.

| Job | Tools and tradeoffs |
| --- | --- |
| Quantities and inferential graphics | [Matplotlib](https://matplotlib.org/) for precise scripted static output. Seaborn or [ggplot2](https://ggplot2.tidyverse.org/) for statistical grammar. Gnuplot for small CLI pipelines. PGFPlots when TeX-native labels and a shared font stack matter. Plotly, Altair and [Vega-Lite](https://vega.github.io/vega-lite/) where vetted interactivity serves a reader task. Export and check the static fallback separately. |
| Precise custom plates and publication diagrams | [Inkscape](https://inkscape.org/doc/inkscape-man.html) and source SVG for mixed panels. Native SVG or scripted Matplotlib patches for exact repeatable geometry. TikZ for labels woven into LaTeX, Typst drawing packages when the project builds there. Inkscape CLI can export PDF and PNG. Check fonts and trim after export. |
| Software architecture and relations | [Graphviz](https://graphviz.org/docs/layouts/) for DAGs, trees and program traces. [Mermaid](https://mermaid.js.org/intro/), [D2](https://d2lang.com/tour/intro/) or [PlantUML](https://plantuml.com/) for declarative flow/state/sequence and suitable UML. For heavily annotated composites, use controlled geometry and edit at final size. NetworkX or igraph can generate layouts or clean the data before drawing. |
| Real software and typeset code | [Playwright](https://playwright.dev/docs/screenshots) for stable screenshots of running web software at a stated width and device scale. Native screenshot tooling for desktop. Use approved fixture data or redact sensitive content. Pygments, Listings, Minted or Pandoc highlighting for actual code and configurations. Keep selectable text or provide a code link for important listings. |
| Photographs, scans and comparison plates | [Pillow](https://pillow.readthedocs.io/), [ImageMagick](https://imagemagick.org/script/command-line-processing.php), Inkscape, GIMP or Krita for reversible annotation and composition. Keep originals and scripted crops when feasible. Use scikit-image or OpenCV for registration, masks and differences from measurements. Verify spatial alignment and preserve grayscale and original color as evidence requires. |
| Video and timed observations | [FFmpeg](https://www.ffmpeg.org/documentation.html) for reading streams, clipping, extracting identified frames and reproducible encoding. Manim for explanatory animations from an exact construction. Keep real timestamps for observations. For motion in a PDF, offer a strip of key frames and a companion link when allowed. |
| Field data and maps | [QGIS](https://docs.qgis.org/) and GeoPandas for real layers with projections and metadata. Cartopy for geographic plots. Leaflet or MapLibre for a justified interactive map. Preserve CRS, units, scale and map/data attribution. Use a meaningful projection for area or distance comparisons. |
| Multidimensional fields and geometry | [ParaView](https://docs.paraview.org/), VTK/PyVista for meshes, fields and flow. Blender for verified geometry or clearly labeled explanatory renders. Export camera settings and keep a scale reference. |
| Microscopy, volumes and materials | [Fiji/ImageJ](https://imagej.net/software/fiji/), napari or domain-native tools. Preserve raw/calibrated files, voxel dimensions, contrast choices and fields of view. For molecular structures use verified data with PyMOL, ChimeraX or domain tooling. |
| Signals, networks and time | SciPy and Matplotlib for spectrograms, waveform panels and calibration. Perfetto or project-native trace tools for time-order evidence. For an actual screenshot or trace, preserve capture settings and the corresponding test run. |
| HTML, interactivity and slide-like explanation | HTML/CSS with accessible SVG, Vega-Lite, D3, Observable Plot, Quarto or Jupyter Book. Choose static PDF alongside an interactive resource when the venue accepts only static assets. Verify axes, focus order, touch behavior, fonts and what remains visible with JavaScript disabled where relevant. |
| Quality checks | Poppler `pdfinfo`, `pdffonts`, `pdftotext` and `pdftoppm` for dimensions, fonts, searchable text and physical-size previews. Browser screenshots for HTML. Examine samples with high zoom and at target column size. Compare rendered marks against raw evidence. |

## Tested local patterns to adapt

Use shell commands explicitly. Distinguish capabilities checked in the current environment from those available in theory.

```bash
dot -Tsvg architecture.dot -o architecture.svg
inkscape architecture.svg --export-filename=architecture.pdf
pdftoppm -f 1 -l 1 -r 144 -png manuscript.pdf review-page
pdffonts manuscript.pdf
```

Avoid taking pixel counts as measurements unless the image's mapping to physical units is established. Watch for transparency, font substitutions, invalid SVG masks or clipping differences across renderers. A PDF can contain both vector overlays and correctly embedded raster evidence. Verify captions, code, metrics and figure marks against their sources after all exports.

Image synthesis can be used for an explicitly illustrative scene when useful and authorized. Label that role near the image. Research data, charts, screenshots, observed specimens and diagrams with exact technical meaning should be created from the underlying objects and validated.
