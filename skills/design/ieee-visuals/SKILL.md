---
name: ieee-visuals
description: Make figures of ideas and of data in an IEEE journal look, then judge them harshly. Covers evidence, mechanisms, arguments and proofs, distinctions, trade-offs, analogies, unknowns, and one idea seen at several levels of abstraction. Use when the user asks for IEEE style, paper-like, intellectual, expressive, conceptual, abstract or rich visuals, wants to draw an idea, theory, framework or argument, says a figure looks cheap, generic or shallow, or needs a system diagram or "how it works" figure for a README, paper, thesis, web page or slide on any subject. Includes a Matplotlib style with size profiles, a check that refuses weak figures, and review tests that reject fake-deep diagrams.
---

# IEEE visuals

A figure can show measurements. It can also show why something must be true, what separates two things people confuse, or how one small case and a general law are the same thought. This skill draws both kinds in an IEEE journal look. It treats every draft as rejected until the draft passes the review in step 6.

Look at three examples first:
- `examples/before-after.png`: the same facts as boxes with words, and as boxes with evidence.
- `examples/ladder.png`: one idea climbing four levels, from a line of text to a law.
- `examples/proof.png`: an argument with nothing measured in it.

## The rule

**Every part carries meaning that its words alone do not.**

- In a figure of **data**, that meaning is evidence. Each block shows what the step did to a real example.
- In a figure of an **idea**, that meaning is structure: what is inside what, what comes before what, what touches, what is missing. Shannon's 1948 diagram of a communication system is boxes with words. It works because noise has its own box and enters at one place, and that placement is the idea.

## Step 1: name the thought

Load `visual-choice` to decide whether a figure is needed. Then pick one row. A figure that needs two rows is usually two figures.

| Thought | The reader asks | Draw | Reject it if |
|---|---|---|---|
| Evidence | What happened? | every case as a mark, with the rule through them | only the average is shown |
| Mechanism | How does it work? | one real example changing at each step | the steps are only named |
| Argument or proof | Why must it be true? | the case that would break it, with nowhere to go | the reader still has to trust you |
| Distinction | How are these two different? | both drawn the same except for the one difference | more than one thing differs |
| Levels | What is this a case of? | the same thing at each level, joined by a thread | the levels are different topics |
| Space of choices | What else could it be? | two axes that trade against each other, with the empty and impossible regions marked | the axes were picked so your thing wins |
| Cause and feedback | Why does it keep happening? | the loop, each arrow marked "more" or "less" | the arrows only mean "related" |
| Analogy | What is it like? | both sides with matching parts joined, and the part that has no match | no mismatch is shown |
| Change of view | How else can I see it? | one object drawn twice, with the same parts linked | it looks like two objects |
| Unknowns | What don't we know? | the edge of what was checked, in its own mark | the gap looks like everything else |

## Step 2: choose the level of abstraction

A weak idea figure often sits at one level. If it is only concrete, the point stays hidden. If it is only abstract, a reader cannot check it. Write the ladder in your notes:

| Level | Example | True for | Forgets |
|---|---|---|---|
| Instance | the spaces in one licence text | this file | nothing |
| Pattern | how often each symbol appears | any text with these counts | the order |
| Rule | the tree of codes | any 96 things with these shares | which letter it is |
| Principle | surprise = -log2 p | anything uncertain | that it was text |

- Show at least two levels, one that the reader can touch and one that explains it.
- **Keep one thread.** The same object appears at every level, in red, and a line joins it. If it has to become a different object on the way up, the abstraction is false.
- **Say what each step up forgets.** An abstraction that forgets nothing explains nothing.
- **Come back down.** At the top, show a case from another field that the principle also covers. A coin and a die sit on the same curve as the space.

## Step 3: write the claim before drawing

One line each:

1. **Claim.** One sentence that could be false.
2. **Wrong if.** What would this figure look like if the claim were false? If it would look the same, it is decoration.
3. **Position.** What do up, right, inside and near mean here? Readers give them a meaning even when you do not.
4. **Example.** The one real input or case that runs through the figure.
5. **Rule.** What decides the outcome, with its real constants.
6. **Counterexample.** The case that breaks the idea, or the choice that was rejected.
7. **Words.** What the drawing cannot say. Negation, force, "what if" and "must" are hard to draw without confusion, so write them.
8. **Status.** Measured, simulated, calculated, from a source, or an idea with nothing measured.

If a data figure has no real material, get it first. Never invent data. For an idea, say in the caption that it is a schematic.

## Step 4: make it expressive

Expressive here means the figure says all of its facts. Add meaning to make it richer. Decoration adds none.

- **Let the subject be the drawing.** For text, set the text. For hands, draw the tracked hand. For 135 files, draw 135 squares.
- **Shape the figure like the thought.** Two inputs make two columns. A contrast makes twins. A loop closes. A dead end stops. More general sits higher.
- **Mark by nature.** Lines connect and suggest a trend. Boxes separate. Arrows say one side acts on the other. Join the average heights of men and women with a line and some readers see "as you get more male, you get taller".
- **Give one thing the red.** Red marks what the figure is about. Blue is the data or the second series. Ink is everything else. Keep these meanings through the whole set.
- **Give the answer the most space,** and put a quiet part beside a dense one.
- **Show the surprise.** Find what a reader would not guess and label it. Gzip starts many copies in the middle of a word.

Moves that add intellect, three at most: a picture in every block, arrows that name what moves, the rule drawn on the data, the rejected choices, the failure, all the cases, the same symbol in figure, equation and code. `references/evidence-by-field.md` gives evidence and ideas to draw in ten subjects.

## Step 5: build it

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
ie.save(f.fig, "docs/fig/system",
        claim="The spectrum separates the voice from the hum.",
        wrong_if="the bright bands in the second block sat on top of each other")
```

- `ie.panels(rows, cols, height)` makes plots, and `ie.tag(ax, "a", "text")` adds the lettered caption.
- For an idea, add `position="up means true for more cases"` to `ie.save`. That allows blocks with only words, because structure is now doing the work.
- `ie.save` writes .svg, .pdf, .png and a note with the claim. It refuses a figure with no claim, cut-off text, touching labels, text under the size limit, or a data block with only words.
- Copy from `examples/gzip_example.py` for data and `examples/ideas_example.py` for ideas.

| Profile | Width | Body text | For |
|---|---|---|---|
| `col1` | 3.5 in | 8.5 pt | one IEEE column |
| `col2` | 7.16 in | 9 pt | both IEEE columns |
| `readme` | 6.4 in | 11 pt | GitHub and web pages, still readable on a phone |
| `slide` | 12 in | 20 pt | a 13.33 in slide |

**House style.** STIX or Times type on white. Ink `#111111`, blue `#00629b`, red `#c4381a`. Thin frame with ticks pointing in, lettered captions, labels placed on the lines. No grid, shadow, gradient or rounded card. Axis names in words with the unit in brackets: "time (ms)". Red and blue print as the same grey, so series also differ in dash, width or marker. Draw at final size and do not scale afterwards.

The method also works in TikZ, SVG, D3 and slides. For a web page that reads like a paper, start from `assets/paper.css`.

## Step 6: review it harshly

Start from **reject**. Look at the PNG at its real size and at phone width. Write a verdict for each test with the place in the figure that proves it. One failure means redraw.

1. **Cover the words.** Can you still tell what kind of thought it is?
2. **Swap two labels.** If the figure still looks right, its position and shape say nothing.
3. **Delete each part.** If no meaning is lost, the part goes.
4. **Make the claim false.** Would the figure change? Where? A point calculated from the law it is meant to support can never miss, so plot the measured value.
5. **Read every arrow aloud** as "A does this to B". If the sentence is false or has no verb, the arrow goes.
6. **Move something up, or inside.** Does that change the meaning? If not, that direction is unused and readers will invent a meaning for it.
7. **Find the unwritten fact.** Name one thing a reader can work out that no label says. If there is none, a sentence would have done the job.
8. **Attack it.** Write the harshest true sentence a hostile expert could say about it. Fix it, or put the limit in the caption.

Then report `reject`, `redraw` or `keep`, with reasons and no praise. Be hard on the figure and civil to the person. The script finds collisions and small text. It cannot tell that an arrow is a lie, so the tests above are yours to run.

### Fake depth

These shapes look intellectual and often say nothing. Each needs to pass its question.

| Shape | Question that kills it |
|---|---|
| Pyramid | Does each level rest on the one below, and does width mean an amount? |
| Venn circles | Can you name a real thing in every region, including the empty ones? |
| Two-by-two | Can something sit in the corner you dislike and still be right for someone? |
| Circle of arrows | Does the last step cause the first? |
| Stack of layers | What breaks if two layers trade places? |
| Iceberg | How do you know what is under the water? |
| A web where all parts connect | Which single link matters most, and what happens when it is cut? |
| Brain, gear, light bulb | What fact does it carry? |

## When to choose something else

- One fact goes in a sentence. Exact values go in a table.
- If the thought is a denial, a condition or a promise, write it, and draw only the cases it separates.
- A project's own style file, brand or slide rules win over this house style. The method and the review still apply.
- For a real IEEE submission, check the journal's current author page.
- This is a style. Do not add the IEEE logo or suggest that IEEE published the work.

Sources and what was checked: `references/sources.md`. Related skills: `visual-choice` picks the form, `recursive-abstraction` builds the ladder, `scientific-visualization` covers journal export, `slide-guard` covers decks.
