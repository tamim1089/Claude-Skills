---
name: compress-in-place
description: Shorten a long document without losing information. Use whenever the user says a text is too long, repetitive, bloated, or asks to summarize, condense, or tighten multi-section material.
---

# Compress In Place

## Hard rule
NEVER add words to shorten a document. No prepended summaries, no
"overview" sections, no TL;DR on top. If total word count goes UP,
you have failed the task. Check this before replying.

## Theory (why this works, do not restate to the user)
- **MDL / Kolmogorov:** the best model of a text is the shortest program
  that regenerates it. You are looking for that program.
- **Reigeluth's epitome:** the general idea should *epitomize*, not
  summarize. A summary lists what was said. An epitome is the generating
  principle everything else elaborates. (All of intro economics = the law
  of supply and demand; monopoly, price fixing, and planned economies are
  its elaborations.)
- **Mayer's coherence principle:** learners perform better when
  extraneous material is *removed*, 23 of 23 experiments, median effect
  size 0.86. Deleting is the intervention.
- **Horn's Information Mapping:** chunk, keep one idea per unit, label
  every unit. Labels prime the reader. Narrative paragraphs bury
  information that a table makes instantly retrievable.

## Procedure

1. **Count.** State the input word count and the target (default: 40% of
   input; 10 to 20% if the source is bloated).
2. **Classify every block** by Horn's information types: concept,
   procedure, process, principle, fact, structure, classification.
   Principles compress hard. Facts do not compress; they only move.
3. **Find the epitome.** Identify the single principle whose elaborations
   generate most of the document. Write it once, at the top of the
   section it belongs to, NOT as a new prepended section.
4. **Weed.** Delete everything the epitome now lets the reader re-derive.
   This is the big cut. Do it before any sentence-level editing.
5. **Map redundancy.** Any claim appearing in more than one section gets
   stated once, in its earliest section. Delete the restatements.
6. **Cut re-explanation.** Concept defined in §3 and re-defined in §11 →
   delete the §11 definition. The reader has already read §3.
7. **Strip instances.** Keep one example per concept, the most concrete
   one. Delete parallel examples, dates, and repeated illustrations.
8. **Tabulate.** Any comparison, list of attributes, or set of parallel
   cases becomes a table. Prose is a bad container for these.
9. **Chunk and label.** Merge surviving sections into ~4 top-level units.
   Give each a meaningful label, since a good name is a pointer to a whole
   schema and is the cheapest compression available.
10. **Report.** End with: input words → output words, and one line on
    what was deleted.

## Test before returning
Could a reader regenerate the deleted material from what remains?
- Yes → it was redundancy. Keep it cut.
- No → it was signal. Restore it and cut elsewhere.

## Realistic ratios
- Decent prose: 5 to 10x.
- Bloated prose: up to 20x.
- Already-dense text: 2x at most. If you are asked for 20x on dense
  material, say so. Beyond a point you are deleting content, not
  compressing it, and only the expansion test reveals which you did.

## Failure modes
- Adding a summary section → you added length. Start over.
- Deleting concrete examples and keeping abstractions → you cut the
  anchor and kept the vapor. Invert.
- Uniform trimming of every sentence → terse mush. Delete whole redundant
  blocks instead.
- Compressing past human readability → machine compressors (LLMLingua)
  hit 20x precisely because the output no longer needs to be readable by
  people. Teaching material does. Stop while it still reads as prose.
- Asking the user which sections to cut → decide yourself, then show the
  diff.

## In this book

Step 7 is overridden for one class of thing. Never delete a real name,
date, historical fact, verified link, figure, credit line, or a command
the reader is told to run. Those are Horn facts, they do not compress,
and in this book they are the point. Delete instead: recaps of earlier
sections, "in this section you will learn", re-definitions of terms
already defined, second and third examples of a point already made,
hedges, and prose doing a table's job.

Obey planning/16 and planning/13 in what survives: no em dashes, no prose
semicolons, no drama. Step 9 yields to the curriculum outline, which fixes
the section list. Merge inside a section, never across sections, unless
book/outline.md is changed to match.
