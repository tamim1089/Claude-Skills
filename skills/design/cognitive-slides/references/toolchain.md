# Toolchain

Fifty tools, grouped by the job they do rather than by their marketing category, because
the only question that matters at build time is *what am I making and what is the shortest
correct path to it*. Each entry says what it is for and, where relevant, why you would pick
it over the obvious alternative.

**Availability in this sandbox is marked.** ✅ preinstalled and tested here · ⚙️ present but
needs care · ❌ not installed, and network egress is off so `pip install` / `npm install`
will fail — those are for your own machine, or a container you build.

---

## 0. Pick the output target first

The 300 rules are format-independent; the toolchain is not. Get this decision right before
writing a line of generator code, because porting a deck between targets is a rewrite.

| You need | Target | Build with |
|---|---|---|
| A file colleagues can edit and reorder | `.pptx` | pptxgenjs + `deck_kit.js` |
| Motion that carries the explanation (a transformation, an algorithm running) | `.mp4` embedded in the deck | Manim |
| A deck that lives at a URL, with live code and interaction | HTML | Reveal.js |
| A dense printed handout with real typesetting | PDF | Typst or LaTeX Beamer |
| Slides tracked in git as plain text, no editor | PDF | Marp |
| Pixel-perfect image assets for any of the above | PNG/SVG | Graphviz, matplotlib, D3 + Puppeteer |

Default to `.pptx` for coursework. Institutions run on it, and a deck nobody can edit is a
deck that rots the first time the syllabus changes.

---

## 1. Presentation engines

**Manim** ❌ — programmatic mathematical animation. The one tool on this list that does
something `deck_kit.js` fundamentally cannot: show a transformation *happening*. Worth the
setup cost for exactly the concepts where the motion is the content — a matrix deforming
space, gradient descent stepping downhill, a sorting algorithm running. Render to mp4 and
embed as a slide video. Do not use it for static diagrams; you will spend an hour animating
something a rectangle would have taught.

**Reveal.js** ❌ — HTML presentation framework with real DOM scoping. Pick it when the deck
needs live code execution, embedded interactive widgets, or a shareable link. You lose
PowerPoint editability and gain everything the browser can do.

**Marp** ❌ — Markdown → PDF/HTML slides. The right choice when slides should be diffable
text in the repo alongside the code they teach. Weak layout control, which the rules
partially compensate for by keeping layouts simple anyway.

**Three.js / Babylon.js / PixiJS / Two.js / p5.js / Deck.gl** ❌ — browser rendering
engines, in rough order from 3D scene graph to 2D creative canvas to million-point
geospatial. Relevant only if you have gone the Reveal.js route. Note the rule against 3D
for quantitative comparison (perspective distorts magnitude); Three.js earns its place for
genuinely spatial content — a memory hierarchy, a mesh topology — not for bar charts.

**D3.js** ❌ — data-bound DOM manipulation. The most useful of the browser set even for a
`.pptx` workflow: build the figure in D3, screenshot with Puppeteer, place the PNG. Reach
for it when the figure is driven by real data with a custom encoding that no chart library
has.

---

## 2. Mathematics and computation

**NumPy** ✅ — the default. Every formula on a slide should have a NumPy line next to it
(MATH-10). Also the fastest way to generate honest example data for a figure.

**SymPy** ✅ — symbolic algebra. **Use it to check the maths on your slides.** This is the
highest-value item in this section and almost nobody does it: before shipping a derivation,
have SymPy verify each step actually follows. A wrong equation projected at 44pt is a
credibility event.

```python
import sympy as sp
x, n = sp.symbols('x n', positive=True)
assert sp.simplify(sp.diff(x**n, x) - n*x**(n-1)) == 0        # the slide's claim holds
sp.latex(sp.diff(sp.exp(-x**2/2), x))                          # feed straight to render_math.py
```

`sp.latex()` output going directly into `render_math.py` means the rendered equation and
the verified equation are the same object. No transcription step, no transcription errors.

**SciPy** ✅ — optimisation, integration, signal processing, statistics. Use for the real
numbers behind a curve you are about to draw.

**mpmath** ✅ — arbitrary precision. Matters when the slide's point *is* precision:
catastrophic cancellation, float error accumulation, why `0.1 + 0.2 != 0.3`.

**NetworkX** ✅ — graph construction and algorithms. Build the structure here, hand it to
`render_graph.py` for layout. Shortest paths, centrality, connected components — compute
them rather than drawing what you assume they are.

**JAX / PyTorch** ❌ — autodiff and tensors. For a course that teaches backprop, a
five-line JAX `grad` example beside the chain rule slide is the strongest possible version
of "ground abstraction in execution" (GROUND-01).

**Numba / CuPy / Taichi** ❌ — JIT, CUDA arrays, GPU kernels. Relevant when the lesson is
about performance: show the same loop at three speeds with measured timings. That is a
figure, not a claim.

---

## 3. Graphs, topology and architecture

**Graphviz** ✅ (`dot`, `neato`, `circo` on PATH) — wrapped by `scripts/render_graph.py`
with the deck palette baked in. `dot` for hierarchies, pipelines and call trees; `neato`
for undirected topology; `circo` for ring structures. Past six nodes, stop hand-placing and
use this.

**Mermaid** ❌ — Markdown-native flowcharts and sequence diagrams. Excellent for protocol
handshakes, where the sequence-diagram syntax is faster than anything else on this list.
Renders in many Markdown viewers directly.

**Cytoscape.js / Sigma.js / G6 / Vis.js / GoJS / JointJS / mxGraph** ❌ — interactive
browser graph engines, ascending in scale and licence cost. Only relevant for a web deck.
For a static slide they are all strictly worse than Graphviz, which needs no runtime.

**Apache ECharts** ❌ — chart rendering at speed. For `.pptx`, prefer pptxgenjs' native
`addChart` — a native chart stays editable in PowerPoint and an image does not.

---

## 4. Security and low-level

These exist to produce *real artefacts* for security slides. The rule they serve is REAL-01
through REAL-10: never illustrate an exploit with a padlock icon when you can show the
actual bytes.

**Capstone / Keystone** ❌ — disassembler and assembler. Paste real instruction bytes on
the slide and their decoded mnemonics beside them. This is the correct content for a slide
about shellcode, calling conventions or ROP.

**Scapy** ❌ — packet crafting and dissection. Generate the actual packet, print its
layers, put that on the slide next to the protocol diagram. Students who have seen a real
`IP()/TCP()` dissection stop treating headers as abstract.

**Pwntools** ❌ — exploit development. Its `cyclic` pattern and register dumps make the
cleanest possible buffer-overflow lesson: the pattern goes in, the offset comes out, and
the slide shows exactly which four bytes landed on the return address.

**angr / Triton** ❌ — symbolic and dynamic binary analysis. For advanced material on
constraint solving and path explosion. Triton's register-by-register trace maps directly
onto the "execution trace beside the syntax" rule.

**Frida** ❌ — runtime instrumentation. Live hooking demos.

**Radare2** ❌ — reversing suite. Terminal output makes for honest, unglamorous slides.

**cryptography** ✅ / **libsodium (PyNaCl)** ❌ — real primitives. Generate the actual
keypair, the actual ciphertext, the actual tag, and show those bytes. Never invent
plausible-looking hex for a slide; someone will try to verify it.

---

## 5. Documents, typesetting and capture

**pdflatex** ✅ — full LaTeX is installed here. `scripts/render_math.py` auto-detects it and
uses it, falling back to matplotlib mathtext only when it is missing. This means `bmatrix`,
`align`, `cases` and `\pmod` all work — see the script's docstring for the difference.

**KaTeX / MathJax** ❌ — browser maths rendering, fast and universal respectively. For a
web deck these replace the render-to-PNG step entirely; equations stay selectable text.

**Typst** ❌ — modern typesetting with a sane scripting language. The best current answer
for a dense printed handout: LaTeX-quality output, far shorter compile-and-fix loops.

**Pandoc** ✅ — format conversion. Useful glue: Markdown notes → PDF handout, or exported
deck text → a study document. Do not use it to make slides; the output is generic.

**ReportLab** ✅ — programmatic PDF with a drawing canvas. Precise vector control when you
want a PDF worksheet built from the same data as the deck.

**WeasyPrint / fpdf2** ❌ — HTML+CSS → PDF, and minimal PDF writing respectively. WeasyPrint
is the right pick when you already have HTML and want a printable version with real page
breaks.

**Puppeteer** ❌ — headless Chrome. The bridge from any browser-based figure (D3, Mermaid,
KaTeX) to a PNG you can place on a `.pptx` slide. If you build web figures for a
PowerPoint deck, this is the step that connects them.

**node-canvas** ❌ — server-side 2D drawing for Node. Generate custom raster assets in the
same script that builds the deck.

**Prism** ❌ — syntax highlighting tokeniser. `deck_kit.js`'s `codeBlock` does a
deliberately crude keyword pass; if you want language-accurate highlighting, tokenise with
Prism and map its token classes onto the two-colour scheme. Resist adding a third colour —
CODE-04 exists because rainbow highlighting turns code into texture.

---

## 6. What to actually install

You do not need fifty tools. For a maths/CS/security course producing `.pptx`:

```
node:   pptxgenjs                        # the deck
python: numpy sympy networkx matplotlib  # data, verification, plots
system: graphviz texlive-latex-extra poppler-utils libreoffice
```

That covers every figure in `figure-recipes.md`. Add exactly one more when a specific
lesson demands it — Manim when motion is the content, Scapy when the packet is the content,
Capstone when the bytes are the content. Adding tools speculatively costs you a toolchain
to maintain and buys nothing the students can see.
