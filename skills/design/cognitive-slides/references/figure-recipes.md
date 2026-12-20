# Figure recipes

The rules say "draw the mechanism." This is the catalogue of mechanisms that recur in a CS,
maths and security curriculum, with the kit calls that build them. Each recipe is a claim
headline plus a figure; copy the shape, change the content.

`K` is `require('assets/deck_kit.js')` throughout.

---

## Maths

**A vector is an arrow and a list.** Axes with `K.axes`, one accent arrow to the point,
dashed drop-lines to each axis, the column of numbers to the left. The dashed lines are
what connect the two representations — without them it is two unrelated pictures.

**A matrix is a transformation.** Two panels: a light grid with the unit square's two basis
arrows, then the same two arrows after the map, with the parallelogram outlined. Put the
matrix itself between them with a single arrow labelled "apply to every point". Do not fill
the transformed region with a rectangle — the shape is a parallelogram, and a mismatched
fill teaches the wrong thing.

**Matrix multiply.** `K.matrix` three times with `mark: {row: 0}`, `mark: {col: 0}`,
`mark: {row: 0, col: 0}`. The marked row, marked column and single marked output cell are
the entire lesson. Add the arithmetic as one mono line beneath.

**Norms.** Three cards with the formula, then the three unit balls (diamond, circle,
square) drawn at the same scale on the same crosshair. The shapes are the payoff: L1's
corners sit on the axes, which is why it produces sparsity.

**Gradient descent.** Four nested ellipses as contours, accent arrow stepping inward,
labelled `−∇f`. Do not draw a 3D bowl; the contour view is what matches the maths.

**Distributions.** Native `addChart` area plot for continuous densities; `K.matrix`-style
bars for discrete. Pair every distribution with the NumPy line that samples it.

---

## Systems and memory

**Pointer / indirection.** `K.byteColumn` with `base: 0x7ffd0000` and `mark` on the cell
holding the address, plus an accent arrow from that cell to the cell it names. The arrow is
the concept.

**Stack and heap.** Two byte columns at opposite ends of one vertical track, growth arrows
pointing toward each other, free space between. Label the gap, because the gap is what
runs out.

**Buffer overflow.** One byte column with the buffer boundary drawn as a solid line, and
the write extending past it in the accent colour onto the saved return address cell.
Never illustrate this with a padlock or a warning triangle.

**Stack frame / call sequence.** Frames as stacked boxes, with `K.arrow` for call and
return along the side. Push and pop annotated on the arrows, not in a caption.

**Scheduling.** `K.timeline` for the run queue; threads on separate tracks with
`K.nodeChain` per track if you need to show dependencies.

---

## Algorithms

**Complexity.** Two curves on one `K.axes`, the crossover point marked and labelled with
its actual n. State the constant factors in a label — "O(n log n) with a 40× constant" is
the fact that makes the crossover believable.

**Trace tables.** `K.matrix` with one row per iteration and `mark` moving down. Pair with
`K.codeBlock` and align the marked row with the line number that produced it.

**Trees and graphs.** `K.nodeChain` for paths; for trees, `K.box` circles positioned by
level with `K.seg` links. Keep links thin and grey so the nodes dominate.

**Recursion.** Draw the call tree, not the code. Mark the base case in the accent colour
and the returning values on the upward edges.

---

## Security

**Protocol handshake.** Two vertical lifelines, numbered horizontal arrows between them,
message contents in mono on each arrow. Number every step; you will refer to them by number.

**Exploit path.** The architecture as boxes first, in one colour. Then the path as accent
arrows crossing the boundaries, numbered. One slide, one path — a second path is a second
slide.

**Plaintext vs ciphertext.** Two identical-width mono blocks side by side, same line count,
so the eye compares position for position.

**Trust boundary.** A solid low-saturation rectangle enclosing the trusted components, with
crossing arrows marked where they pierce it. The piercing points are the attack surface,
and they should be the only accent-coloured thing on the slide.

**Modular arithmetic.** A clock face: an ellipse, positions computed with trig, the target
position marked in accent, an arrow from the centre. Wrap-around is the intuition; the
remainder definition goes in a label.

---

## Anti-patterns for figures

- A diagram with a legend. If it needs a legend, the labels are in the wrong place.
- Icons standing in for mechanisms (padlock for encryption, cloud for a network, gear for
  processing). Draw the thing.
- Colour used to distinguish five categories. Use position, grouping and direct labels;
  keep colour for the one active path.
- A figure that only illustrates the headline rather than proving it. The test: could the
  learner infer the headline from the figure alone? If not, the figure is decoration.
- 3D anything. Perspective distorts the quantity you are trying to compare.
