---
name: visual-choice
description: Decide whether a passage, slide or page needs a visual at all, which of 39 categories and which exact form, where the visual must come from, and how to compose and check it. Use before making, sourcing, placing or reviewing any figure, chart, diagram, screenshot, terminal capture, photo or illustration in any project (books, decks, papers, web pages). Includes scripts/pick.py, which ranks about 300 catalogued forms for a stated reader job.
---

# Visual choice

A model can draw every object correctly and still miss the relationship that makes the subject worth showing. In Chapter 1 of the hash-table book, the code has a client, a parser, a check and a table. The reader needs to see that a small request creates a large amount of work. Those are two different drawing briefs, and only the second one teaches anything.

So the visual is chosen by its job. Two facts decide it: what the viewer needs it for, and what it is made of.

## The engine

Run these steps for every visual. For a small figure they take a few lines in your notes.

0. **Read before drawing.** Read the surrounding lesson and look at the rendered pages. Write down the reader, the prerequisite they need, the inference the figure must carry, the likely misconception, and what the reader should predict or explain afterwards. Check the definitions, code, measured data and assets the figure will show, and mark every assumption. Load the other skills the job touches (charts: `dataviz`; diagrams: `artifact-diagramming`; teaching: `education`). Before redrawing a batch, read the publication's figure system (fonts and their roles, sizes at final placement, column width, stroke roles, colour meanings, caption style) from the project's STYLE.md or from measured pages, not from a screenshot guess.
1. **Write the job sentence.** "At this point this reader must be able to [verb] [what] from [which marks]." Take the verb from the job list below. If you cannot finish the sentence, the passage gets no visual.
2. **Name the relationship.** "This is about hash tables" names a subject. "One request passes a cheap check and then costs a quadratic amount of work" names what to draw. Pick the relation tags that fit: change, comparison (difference), sequence, cause, state, containment, topology, location, scale, distribution and the rest in the list below.
3. **Name the material.** What will the visual be made of: measured data, a real object or place, a real interface or terminal, an original record or someone else's figure, a model's output, or only an idea? The material decides the source (step 6).
4. **Try text first.** One simple fact goes in a sentence ("the port changed from 6600 to 16600"). Exact values the reader must retrieve go in a table. When the reader needs both a pattern and exact values, draw the pattern and print the values beside it. Go on only if the visual gives the reader a way to see something the sentence does not.
5. **Pick the category and form.** Run
   `python3 ~/.claude/skills/visual-choice/scripts/pick.py --job <verbs> --rel <relations> --data <kinds> --media print|slide|web|interactive`
   It lists text options first, then forms ranked by fit, each with the one thing makers get wrong and when to use something else. For a figure central to the lesson, sketch two materially different forms and keep the one that makes the inference visible at print size. Categories and what each is for: `references/categories.md`. All forms: `references/catalogue.tsv`.
6. **Source it from its material.**

   | Material | Use | Verify |
   |---|---|---|
   | documentary evidence (a real object, event, output) | the original photo, capture or measurement | what it shows, where it came from, what the crop changes |
   | an exact chart, map, schematic or layout | real data or an audited drawing, plotted by a tool | values, labels, topology and scale agree with the source |
   | an idea someone already drew well | that original, shown as it is, with a credit line under the caption | the exact source, figure number, licence |
   | a mechanism with no original | your own drawing, from verified facts | that it shows the mechanism and no invented detail |
   | mood, a cover, an opener | illustration or licensed art | that a reader will not take it for evidence |

   Never redraw, trace or recolour an original to make it match the house style. Label reconstructions and simulations as such.
7. **Compose around the relationship.**
   - Decide what the eye lands on first and what it compares next, and give those the space and the contrast. Everything at one weight is the most common AI failure.
   - Draw the relationship before the inventory: the growth, the divergence, the fork, the one edge that differs. Add parts only when they explain it.
   - Give position one meaning per figure (time, sequence, address, distance) and keep it.
   - Put each label on its part. Label each arrow with its verb (sends, reads, frees, depends on).
   - Keep the condition that changes the outcome. A process with its exception removed hides the fork the chapter is about.
   - Keep the same thing recognisable across states: same name, shape and place.
   - For quantities, use the most accurate channel for the most important variable: position on a common scale, then position on unaligned scales, then length, then angle or slope, then area, then volume, density or colour saturation. Bars start at zero; areas scale by area.
   - Give colour one role (focus, category or magnitude), and keep any distinction that matters readable without colour.
   - Use motion only when timing or continuous change is the point. Otherwise show static steps the reader can compare.
   - Title states the finding or question; labels give local facts; caption gives method and source. Each says something different.
   - Get the semantics right before the look (`references/patterns-200.md`, group D): name the invariant, the check and the precondition separately; put the signal on the first bad operation, not only on the bad final state; mark the same cell before and after with old and new contents; separate measured, computed and expected values; show the ordinary baseline next to the special case with everything else held fixed.
   - Run the project's automatic figure check if it has one (in this book, `figures/figure_guard.py` runs inside every build). Passing it proves the absence of collisions, not that the figure teaches.
8. **Render and test with the job question.** Look at the output at its real size and in its real medium: page, slide, phone. Read the smallest label and trace the hardest connection. Then ask a cold reader the job question ("which request costs more?", "where does the check stop looking?"), not "does this look good?". If answering takes searching, change the composition. If the job is gone, delete the figure. Finish with a transfer check: can the reader apply the pictured reasoning to a new input or say what would change the outcome?
9. **Write a design note** for each figure that matters, three lines in the project's figure notes: the teaching job, the form chosen over the runner-up, and the checks or assumptions. Then scan `references/patterns-200.md` for the groups that fit and fix what it finds.

**Jobs:** identify, recognize, locate, compare, rank, trace, verify, look-up, see-trend, see-spread, see-outlier, see-correlation, see-part-whole, understand-mechanism, see-inside, assemble, act, decide, remember, imagine, feel, explore.

**Relations:** identity, appearance, magnitude, order, change, sequence, cause, branch, state, interaction, containment, hierarchy, topology, adjacency, location, scale, composition, deviation, distribution, correlation, uncertainty, flow, layout, difference, atmosphere.

**Data:** quantitative, ordinal, categorical, temporal, geographic, network, hierarchical, set, physical-object, interface, code, bytes, text, events, none.

## Rules and their sources

| Rule | Source | Where it stops |
|---|---|---|
| The form should match the structure of the idea (a sequence drawn as a sequence, a branch as a branch). | Tversky, Morrison & Bétrancourt 2002, Congruence Principle | A congruent form can still be hard to perceive; see the next row. |
| The form must be read quickly and correctly. Animations often fail this, and their reported wins often came from showing more information or adding interactivity. | Tversky et al. 2002, Apprehension Principle | Motion wins when timing or trajectory is the content. |
| Encode all the facts and only those facts, then pick the most accurate perceptual channel for each. | Mackinlay 1986 (expressiveness, effectiveness); Cleveland & McGill 1984; replicated by Heer & Bostock 2010 | The ranking is for reading values. Recognition, mood and identity follow other rules. |
| A diagram pays when it puts related facts next to each other, so search and recognition become cheap. | Larkin & Simon 1987 | For one fact, the sentence is faster. |
| Edge crossings hurt graph reading more than bends or lack of symmetry, among the factors tested. | Purchase 1997 | Tested on small abstract graphs. For many links, use a matrix. |
| Decide the reader's task before the encoding. | Munzner 2009 nested model; Brehmer & Munzner 2013 | |
| Words next to the part they name; cut what does not serve the job; signal the one feature needed now. | Mayer 2005, coherence, signalling and spatial contiguity principles | Expressive work (covers, posters) has a different job. |
| Guidance that helps a novice hurts an expert; fade worked steps as skill grows. | Kalyuga et al. 2003 (expertise reversal); Kalyuga & Sweller 2004; Renkl, Atkinson & Große 2004 | Decide density per reader, not per book. |
| Show originals as they are, with credit. | `education` skill, law 2; project memory `figures-standard` | |

## What people notice in AI visuals

| Seen | Cause | Fix |
|---|---|---|
| Everything has the same weight | equal boxes, equal gaps, no starting point | step 7: first glance, second glance |
| Laid out by a machine | auto-layout puts the two things to compare far apart | place the compared things first, route the rest around them |
| Following a line is a maze | crossings and colliding labels | remove crossings on the main path; a matrix for many links |
| The tool's style shows through | default palettes, fonts, rounded cards; cream ground with a terracotta accent | take the style from the material and the publication; a project's STYLE.md wins |
| Lots of detail, little observation | the brief named a category, not the feature | find the identifying feature first, then pick view and crop |
| Fake window chrome round terminal text | web component kits | real text, prompt regular, command bold, thin rules, machine in the caption |
| Text says the same thing three times | title, caption, legend and labels repeat each other | one job each (step 7, last item) |
| Hatching and texture that shimmer | regular line patterns | flat fills; texture only where it carries a material |

## Worked example and test

`references/worked-example.md` runs the engine on Chapter 1 and Chapter 2 of *Data Structures Under Attack*, and compares it with the plain checklist on held-out cases.

## Files

- `references/categories.md`: the 39 categories, what each is for, what it is made of.
- `references/catalogue.tsv`: the forms, tagged; `catalogue-sources.md` says where each came from.
- `references/patterns-200.md`: 200 failure patterns with fixes, in ten groups, used as a diagnostic list.
- `references/sources.md`: the papers behind the rules, with DOIs and what was checked.
- `scripts/pick.py`: the ranker. `--check` validates tags, `--categories` counts rows.

Related: `education` (visual laws), `artifact-diagramming` (inline SVG for web pages), `dataviz` (chart palettes), `slide-guard` (decks), `scientific-visualization` (matplotlib plates). Project rules override this skill where they conflict.
