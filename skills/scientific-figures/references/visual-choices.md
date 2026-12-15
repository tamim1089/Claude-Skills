# Which form will make the reader see it?

| Reader needs to see | First candidates | Source of truth |
| --- | --- | --- |
| What the object really looks like | Photo, scan, contact sheet, screenshot, annotated specimen, actual generated output | Original assets, metadata and specimen or sample IDs |
| A small local difference | Matched crop, magnifier, difference image, contour overlay, aligned before and after | Same object or explicitly comparable conditions, verified alignment and zoom |
| A process unfolding | Sequence strip, numbered marks, execution trace, animation with still frames | Events or positions with order and timebase |
| A system's structure | Architecture, dataflow, sequence, state diagram or a worked input and output | Code, interface contract or documented conceptual model |
| Where a mechanism acts | Localized cutaway, annotated example, layered schematic or symbolic circuit | Procedure, causal interpretation and actual data or clearly marked schematic |
| Inputs, transformations and outputs | Tensor shapes, named variables, matrix, code listing, pseudocode, equation with an example | Implementation, proof or data representation |
| Exact values | Table or small inline expression | Verified records, units, rounding and denominator |
| Distribution, trend or uncertainty | Scatter, dot plot, small multiples, interval plot, calibration or residual plot | Analysis pipeline with labels and uncertainty definition |
| Shared spatial structure | Overlay, map, registered crop, field, contour, section or mesh | Coordinate system, scale, transformations and measured units |
| Proof or counterexample | Construction, diagram with a small instance, witness trace, case split or equation | Definitions, assumptions, exact labels and rules |
| A relationship the reader should explore | Interactive SVG/HTML, notebook, annotated animation or a linked demo alongside a static image where useful | Validated interaction and the same source data |

## A production decision

Write a one-sentence reader task. Use a real artifact if the thing being judged is its shape or behavior. Sketch where the eye starts, what it follows, and which labels can live on the art. Use consistent encoding within a comparison. A composite may join a specimen, diagram and plot if the parts answer different questions; separate them spatially when simultaneous reading gets hard.

Start at the venue's physical figure width. For dense art, try an overview plus a separate detail figure as well as a composite. Use a vector PDF or SVG for lines, text, formulas and diagram geometry when the target accepts it. Use native-resolution raster for rendered specimens and tell the tools explicitly when resampling. Mark departures from common axes or aspect ratio. Show magnitude and uncertainty without three-dimensional decoration when those are the quantities under study. Pair color with shape, pattern, line style, labels or panel order as needed. Try grayscale or color-vision checks, especially for overlapping categories.

Make the caption specific enough for a reader who landed on the figure first. Include measurement conditions and the rule that selected example cases when it affects interpretation. For web distribution add alt text and a longer description when a dense figure needs it. For motion, include an informative poster or sequence strip if the PDF must stand alone.

[Rougier, Droettboom and Bourne, Ten Simple Rules for Better Figures](https://doi.org/10.1371/journal.pcbi.1003833) · [Cleveland and McGill, Graphical Perception](https://doi.org/10.1080/01621459.1984.10478080) · [Crameri et al., Scientific use of colour](https://doi.org/10.1038/s41467-020-19160-7)
