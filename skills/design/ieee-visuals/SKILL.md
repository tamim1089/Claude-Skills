---
name: ieee-visuals
description: Make figures, diagrams and paper-style pages with an IEEE journal look in which every part shows real evidence, so the visual is rich and carries an argument. Use when the user asks for IEEE style, paper-like, intellectual, expressive or rich visuals, says a figure looks cheap or generic, or needs a system or pipeline diagram, a "how it works" figure, or figures for a README, paper, thesis, web page or slide on any subject (software, AI, security, radar, biology, business, history). Includes a Matplotlib style with size profiles and a check that stops boxes with only words, touching labels and tiny text.
---

# IEEE visuals

A plain chart in a Times font is still a plain chart. In a good journal figure, the reader can see the thing happen and check the claim. This skill gives a method for that, a style file, and a check.

Look at `examples/before-after.png` first. Both sides hold the same facts about gzip. On the left each box names a step. On the right each box shows what the step did to one real file.

## The rule

**Every part shows its own evidence.** Cover the words with your hand. The reader should still see what each step does to the example.

## Step 1: write the argument

Load `visual-choice` to decide whether a figure is needed and which form fits. Then answer these in your notes, one line each, before any drawing:

1. **Question and answer.** What does the reader want to know, and what is the answer with its number?
2. **One real example.** Which single input goes through the whole figure? A sentence, a file, a patient, an invoice, a battle.
3. **Mechanism.** What does each step change, and what does it pass on?
4. **Rule.** What decides the outcome? Write the equation or the condition with its real constants.
5. **Other choices.** What else was tried, and what is the usual choice?
6. **Failure.** Where does it stop working?
7. **Status.** Is each number measured, simulated, calculated or from a source?

If lines 2 to 4 have no real material, get it first: run the code, measure, open the source. If it cannot be had, draw a schematic and write "schematic" in the caption. Never invent data to fill a box.

## Step 2: choose what makes it intellectual

Use the ones the argument needs. Three good ones beat all eight.

| Move | Draw | In the gzip example |
|---|---|---|
| A picture in every block | the signal, image, table or shape at that step, from the real run | bytes, copy arcs, symbol counts, codes, bits |
| One example all the way through | the same input in every panel, on a shared axis when it unfolds in time | one licence text from first byte to last bit |
| Arrows that say what moves | the symbol, unit or rate next to the arrow | "letters and (length, distance) pairs" |
| The rule on top of the data | the threshold or equation drawn through the points it decides | the line l = -log2 p through 96 symbols |
| The other choices | every setting tried, with the chosen one and the usual one marked | nine gzip levels, bzip2 and xz |
| The failure | the input that breaks it, or what a simpler rule would have done | random bytes: 0% saved |
| All the cases | each case as a mark, with the count, before any average | all 4,281 copies |
| One set of names | the same symbol in the figure, the equation and the code | p and l |

`references/evidence-by-field.md` lists what to put inside the blocks for other subjects.

## Step 3: make it expressive

Expressive has an exact meaning here. Mackinlay (1986) calls a graphic expressive when it can say the facts you want to say. Add facts to make a figure richer. Decoration adds none.

- **Let the subject be the drawing.** For text, set the text. For hands, draw the tracked hand. For a house, draw its walls. For 135 files, draw 135 squares.
- **Shape the figure like the subject.** Two inputs make two columns. Time makes stacked panels on one axis. A loop closes. A part inside another is drawn inside it.
- **Give one thing the red.** Red marks the choice, the path or the limit the figure is about. Blue is the data or the second series. Ink is everything else. Keep these meanings through the whole set.
- **Give the answer the most space.** Setup panels are small. The panel that answers the question is the largest or comes last.
- **Put a dense panel beside a quiet one.** The eye needs a place to start.
- **Show the surprise.** Find the one thing in the data that a reader would not guess, and label it on the figure. Gzip starts many copies in the middle of a word.

## Step 4: build it

```python
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/ieee-visuals/scripts"))
import ieee_style as ie

ie.use("readme")                                     # col1, col2, readme or slide
f = ie.Flow(height=1.4)                              # a block diagram, sizes in inches
a = f.box(.06, .1, 2.86, 1.18, "Microphone", "16,000 samples\na second")
a.plot(wave, color=ie.INK, lw=.5)                    # the picture inside the block
b = f.box(3.48, .1, 2.86, 1.18, "Spectrum", "80 bands")
b.imshow(mel, cmap=ie.MAP, aspect="auto", origin="lower")
f.link(a, b, "$y(t)$")
ie.save(f.fig, "docs/fig/system")                    # checks, then writes .svg, .pdf and .png

fig, ax = ie.panels(1, 2, height=2.6)                # plots with lettered captions
ie.tag(ax[0], "a", "what this panel shows")
```

`examples/gzip_example.py` is a full script to copy from. `examples/detail.png` is its second figure.

| Profile | Width | Body text | For |
|---|---|---|---|
| `col1` | 3.5 in | 8.5 pt | one IEEE column |
| `col2` | 7.16 in | 9 pt | both IEEE columns |
| `readme` | 6.4 in | 11 pt | GitHub and web pages, still readable on a phone |
| `slide` | 12 in | 20 pt | a 13.33 in slide |

Draw at the final size and never scale a figure afterwards, because the text scales with it.

**House style.** STIX or Times type. White ground. Ink `#111111`, blue `#00629b`, red `#c4381a`, white-to-blue map for images. Thin frame on all four sides with ticks pointing in. Lettered captions under the panels. No grid, shadow, gradient, rounded card or legend box. Label lines directly when there is room. Name every axis in words with its unit in brackets: "time (ms)".

**Red and blue turn into the same grey in print.** Any two series that matter also differ in dash, width or marker.

**Other tools.** The rules hold in TikZ, SVG, D3 and slide software. For a web page that reads like a paper, start from `assets/paper.css`: Times type, two columns on a laptop, one on a phone, numbered figures and references.

**Caption.** First sentence: what the reader sees. Then the method, the count and the status of the numbers ("measured on one laptop, best of 15 runs"). Then the source.

## Step 5: check, then look

`ie.save` refuses to write a figure with an error: text cut off, labels touching, text under the size limit, or a block with only words. It prints warnings for marks under labels, series that match in grey, unnamed axes and small text on a phone. If a label sits on a mark on purpose, wrap it in `ie.fine(...)` after looking.

Passing the check does not make a figure good. Open the PNG at its real size and at phone width, and answer these from the picture:

- [ ] With the words covered, can I tell what each step does?
- [ ] Can I follow the one example from the first block to the last?
- [ ] Can a reader check the rule against the points?
- [ ] Is there a mark for what was rejected or what fails?
- [ ] Is the answer the first thing I see?
- [ ] Does every mark come from data, code or a source I can name?
- [ ] Would removing any part lose a fact? If no fact is lost, remove it.

Fix and render again until every answer is yes or has a reason.

## When to stop or choose something else

- One fact goes in a sentence. Exact values to look up go in a table.
- A project's own style file, brand or slide rules win over this house style. The method in steps 1 to 3 still applies.
- For a real IEEE submission, check the journal's current author page. Sizes and file rules differ between journals.
- This is a style. Do not add the IEEE logo or a layout that suggests IEEE published the work.

## Mistakes seen while making this

| Mistake | Fix |
|---|---|
| Changed the font and called it IEEE | go back to step 1, the evidence is missing |
| A decorative picture in a block (icon, brain, gear) | draw the data at that step |
| A different example in each panel | one input, all panels |
| Every panel the same size and weight | enlarge the answer, quiet the rest |
| Invented wiggles that look like a signal | use the recorded signal or write "schematic" |
| 4,000 dots saved as vector shapes, 3 MB | `ie.save` turns dense dots into pixels |

Sources and what was checked: `references/sources.md`. Related skills: `visual-choice` picks the form, `scientific-visualization` covers journal export and uncertainty, `paper-figure` covers LaTeX inclusion, `slide-guard` covers decks.
