# What the line-drawing paper does on the page

Read Chan, Durand and Isola, *Learning to generate line drawings that convey geometry and semantics*, arXiv v3. The examples below identify reading decisions and their consequences. The supplied handwriting images are a separate preference set.

## An object before a definition

Figure 1 puts photos above their line drawings. The reader can look at the birds, portrait and bridge before reading the machinery. The opening makes it possible to ask what survived the translation. When an artifact is itself the contribution, a real specimen can do this work. A proof may instead begin with a three-object construction. A systems paper may open with one trace of behavior that matters.

## Give the interpretation a measurable form

Section 3 treats a sparse drawing as an encoding. Figure 2 follows one road photograph into a generated drawing, then uses the actual drawing, a depth image and style specimens to make the objectives distinguishable. Equations 2 and 3 specify two particular comparisons. Geometry compares decoded depth with photo-derived pseudo-depth. Semantics compares photo and drawing embeddings in CLIP space. Equation 5 brings these together with the style and cycle terms. The symbols appear where the reader has an operation to attach them to. The paper also distinguishes the notation in its objective from implementation details such as its choice of error functions. Ask the same of your own method at the exact point where shorthand could hide the calculation.

## Let different displays answer different questions

- Figure 3 holds the scene while varying styles. The style examples at the top orient each column.
- Figure 4 holds the photo and exposes how competing outputs differ. The visual comparison and quantitative evidence support related questions at different scales.
- Figure 5 colors strokes added when a loss is included, making the visible difference easier to inspect than a standalone image grid. Table 2 answers how often participants preferred full outputs across tested styles. The depth component behaves differently for sparse contours and anime examples. Preserve that qualification when drawing a conclusion.
- Tables 3 and 4 use tasks to get at geometry and semantics. The relative-depth reference is pseudo-ground truth, and the caption comparisons use CLIP embeddings. These operational choices put boundaries around the claims.
- The limitations acknowledge biases inherited from estimated depth and difficulty with some textures, lighting and styles. Supplementary comparisons further localize what the method buys.

## Transfer the decisions

Look for the native object of your research and the point a reader could misunderstand. Choose a demonstration, mathematical object or data encoding that resolves that moment. Keep the formula close to its inputs and outputs. Pair a visible case with aggregate evidence if both are needed. Use the argument to determine the order.

[Versioned paper with figures and equations](https://arxiv.org/html/2203.12691v3) · [Author project page and demo](https://carolineec.github.io/informative_drawings/)
