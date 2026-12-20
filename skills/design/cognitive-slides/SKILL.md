---
name: cognitive-slides
description: "Build technical teaching decks (maths, CS, security, engineering) that follow cognitive-load and assertion-evidence research instead of corporate slide defaults - claim headlines, one figure per slide, four cognitive units, no bullet walls, no AI filler, no accent stripes. Use this skill whenever the user asks for slides, a deck, a lecture, a course module, teaching material, or an explainer, and especially when they complain that slides look generic, templated, AI-generated, corporate, or 'like slop', or when they ask for diagram-heavy or human-feeling educational material. Also use it to audit or fix an existing .pptx against these standards."
---

# Cognitive slide engineering

Most decks fail for one reason: they are documents that got projected. This skill builds
the other thing — a sequence of claims, each proved by a figure, paced so the material has
somewhere to land. It encodes 300 rules distilled from cognitive load research,
assertion-evidence studies, information design, and the mnemonic tradition that predates
all of it.

## Read this first

`references/cognitive-basis.md` — the six findings the rules are derived from, plus the
places where the rules are genuinely contested and when to break them. Read it once per
project, not once per slide. If you skip it you will apply the rules where they misfire:
to expert audiences, to read-alone handouts, and to charts where minimalism costs recall.

## The workflow

### 1. Establish the frame before writing any slide

Three questions, and the answers change everything downstream:

- **Projected or read alone?** Projection means a 24pt body floor and a speaker carrying
  the elaboration. A handout deck means a 17pt floor and the slide carrying more of the
  load. Most course decks are secretly handouts. Decide explicitly, then pass
  `bodySize: 17` to the kit and `--handout` to the auditor if so.
- **Novice or practitioner?** The scaffolding here — worked traces, integrated labels,
  step-by-step reveals — helps novices and measurably hurts experts (expertise reversal).
  For a senior audience, cut the traces and hand them the problem.
- **What is the exit test?** Write the checklist of things the learner must do unaided
  before you write slide one. Every slide either serves an item on that list or is cut.

### 2. Write the claim spine

Before any layout, write the ordered list of headlines — one sentence each, each a
falsifiable claim. This is the deck. If two adjacent claims are the same claim, merge them.
If a claim has no figure that could prove it, you do not understand it yet.

A claim headline states what is true, not what the topic is:

- not "Introduction to Pointers" → **"A pointer is an integer with a promise"**
- not "Big-O Notation" → **"Big-O throws away everything except the growth"**
- not "Buffer Overflows" → **"Byte 65 lands on the saved return address"**

`references/banned-language.md` has the full conversion table, the banned filler
inventory, and rewrites for the twenty canonical textbook sentences.

### 3. Choose the figure for each claim

Each slide gets exactly one dominant figure that *proves* the headline — not one that
decorates it. The test: could a learner infer the headline from the figure alone?

`references/figure-recipes.md` is the catalogue — vectors, transformations, byte columns,
stack frames, handshakes, exploit paths, complexity crossovers, clock arithmetic — with the
kit call for each and the anti-patterns to avoid.

### 4. Build with the kit

`assets/deck_kit.js` is a pptxgenjs layer where the rules are the defaults. Copy it next
to your generator and require it. It has no function that draws an accent stripe, its code
blocks throw past ten lines, and its headline slot warns when you exceed nine words.

```js
const K = require('./deck_kit');
const d = K.deck({ accent: 'D62828', bodySize: 24 });

const s = d.page('Rows meet columns, one dot product per cell');
K.matrix(s, { x: 1.0, y: 2.6, vals: [[1,2],[0,3]], name: 'A', mark: { row: 0 } });
K.matrix(s, { x: 3.2, y: 2.6, vals: [[4,1],[2,0]], name: 'B', mark: { col: 0 } });
K.matrix(s, { x: 5.4, y: 2.6, vals: [[8,1],[6,0]], name: 'C', mark: { row: 0, col: 0 } });
K.body(s, 1.0, 4.4, 6.0, 'C[0][0] = 1x4 + 2x2 = 8', { mono: true, size: 20 });

K.checkpoint(d, 'What is C[1][0], and which row and column produced it?');
d.save('/mnt/user-data/outputs/linear-algebra.pptx');
```

Available: `page` `body` `label` `panel` `box` `arrow` `seg` `axes` `matrix` `byteColumn`
`nodeChain` `timeline` `codeBlock` `mathImage` `breakSlide` `checkpoint`.

Past about six nodes, stop hand-placing and let Graphviz do the layout:

```bash
python scripts/render_graph.py --edges "client>proxy,proxy>app,app>db" --mark app --out figs/arch.png
```

It emits a transparent 300dpi PNG in the deck palette; place it with `mathImage`.

**Maths must be real LaTeX.** pptxgenjs cannot typeset it, so render to transparent PNG
first and place with `mathImage`:

```bash
python scripts/render_math.py "\nabla_\theta L(\theta) = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}" figs/grad.png
```

The script uses pdflatex when it is available (full amsmath: `bmatrix`, `align`, `\pmod`)
and falls back to matplotlib mathtext when it is not. Better still, derive and verify the
expression in SymPy and pass `sp.latex(expr)` straight in — then the equation you rendered
and the equation you checked are the same object.

Improvised Unicode (`∇θ L(θ)`) breaks alignment, renders inconsistently across machines,
and looks exactly like what it is. Matrices are the exception — draw those as real cells
with `K.matrix` so individual entries can be marked.

### 5. Pace the sequence

- Section breaks: `K.breakSlide` — dark, full bleed, marks a conceptual shift.
- Recovery: `K.breakSlide(d, { blank: true })` — a blank dark slide, deliberately empty, so
  the last idea consolidates instead of being overwritten.
- Retrieval: `K.checkpoint` — a question with the answer absent. These are the slides that
  produce durable memory; a deck with none is a deck that will be forgotten.

Roughly one checkpoint per five to seven content slides, always after a hard idea, never
after an easy one.

### 6. Audit before shipping

```bash
python scripts/audit_deck.py deck.pptx            # or --handout
python /mnt/skills/public/pptx/scripts/office/validate.py deck.pptx
```

The auditor checks what a script can settle: banned filler, topic-phrase headlines,
text-only slides, accent stripes, word counts past the budget, type below the floor, code
blocks past ten lines, placeholder tokens. Errors must be fixed. Warnings are places to
look, not verdicts.

Then render and *look at every slide* — the auditor cannot see overlap, collision or
misalignment:

```bash
python /mnt/skills/public/pptx/scripts/office/soffice.py --headless --convert-to pdf deck.pptx
pdftoppm -jpeg -r 100 deck.pdf slide && ls "$PWD"/slide-*.jpg
```

## Tools beyond the kit

`references/toolchain.md` covers 50 tools grouped by job — Manim when motion is the
content, Reveal.js for web decks, Typst for print handouts, SymPy for verifying the maths
before it ships, Scapy/Capstone/Pwntools for producing real bytes on security slides — with
a note on which are preinstalled here and a minimal install list. Read it when the figure
you need is outside what `deck_kit.js` draws, or before choosing a non-`.pptx` target.

## The rules

`references/rules.md` holds all 300, in thirty clusters of ten, each cluster prefaced by
the reason it exists. Read the cluster relevant to what you are building rather than the
whole file — the maths clusters when building maths slides, the security clusters when
building security slides.

If you internalise nothing else, these seven generate most of the rest:

1. **One claim per canvas.** No claim, no slide.
2. **Adjacency.** What must be understood together must be seen together.
3. **One critical path.** Exactly one accent-coloured thing per slide.
4. **Subtract until it breaks.** Ink must do work.
5. **Ground abstraction in execution.** Formula next to the code that runs it.
6. **Pace for recovery.** Consolidation happens in the gaps you leave.
7. **Compress the slide, elaborate with the voice.** Never both.

## Building at scale

For a large deck (50+ slides), build in modules of 20–30 and audit each before continuing.
One generator file per module, sharing one `deck_kit.js` and one palette object, so the
visual language stays identical across the course. Merge at the end, or ship modules
separately — a 300-slide file is unpleasant to edit and nobody reads it linearly anyway.

Keep the claim spine in a plain text file alongside the generators. When the course changes,
the spine changes first and the slides follow.

## What this skill will not do

It will not make a deck impressive-looking on its own — that is not the target. A deck built
this way looks plain, technical, and slightly austere. That is correct. The measure is
whether someone who sat through it can do the exit-test list unaided, and every rule here
is subordinate to that.
