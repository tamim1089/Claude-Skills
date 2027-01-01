---
name: book-prose
description: Write, edit, and compress prose for the beginners' teaching book in this repository, and strip AI writing tells from any draft. Use this skill whenever writing or revising a chapter section, whenever a draft reads generic, templated, corporate, or AI-generated, whenever a text needs to be shortened without losing information, and whenever the user mentions the book, a section, a chapter, the writing rules, the figure rules, slop, or asks for a draft to be tightened, humanized, or cut down. Use it even when the user does not name it, since almost any writing task in this repository is covered by it.
---

# Book prose

This repository is a hand-built teaching book for absolute beginners. The
author cares about it intensely and previous models wasted hours by not reading
the rules first. This skill exists so that does not happen again.

Two jobs, and they use the same underlying idea. Writing a section well, and
cutting a section down. Both come from one observation: good teaching prose is
dense with things a model does not naturally produce, and thin on things a
model produces by default. The work is adding the first and removing the
second.

## Start here

Read these in full before writing or editing any content. Skipping them gets
the voice, the teaching order, and the figures wrong every single time.

1. `planning/16-content-authoring-contract.md`, the hard rules and the exact
   mistakes not to repeat
2. `planning/15-teaching-beginners-from-zero.md`, build the model before the
   machinery
3. `planning/13-writing-and-figure-rules.md` and `writing-approach.md`
4. `planning/00-mission.md`, `planning/01-learning-philosophy.md`

## The eight mistakes that must never happen again

1. **Never name a thing and jump to a command.** Anchor in something the reader
   already knows, show a picture, explain what the thing is and why it exists,
   and only then a command that CONFIRMS the idea. A beginner shown `lscpu`
   before being told what a CPU is has learned nothing.
2. **Figures come from the author's own books in `~/books/downloaded_books`,
   credited under the figure.** Extract with `tools/figures/`, look at the
   candidates, pick the clean beginner-appropriate one, add a credit line
   ("Adapted from <Author>, <Title>, <year>, Fig <n>."). Do not grab images off
   the open web when a book on the shelf covers it.
3. **Never trace, vectorize, or filter a figure into a fake redraw.** Real book
   figure with credit, or a deliberately drawn original. Nothing mechanical.
4. **Human and grounded, not dry textbook prose and not performative.** Poetic
   or dramatic openers are banned outright. Start every section plainly, with a
   concrete fact, a concrete situation, or a short piece of true history.
5. **Weave in real history, real names, real scenarios, casually.** Thompson
   and Ritchie at Bell Labs, 1969. Von Neumann's 1945 EDVAC report. Names and
   dates correct, offhand and woven in, never boxed off.
6. **Go deep and cover everything, with many diagrams.** A section is a few
   thousand words. Four diagrams is the floor, not the goal.
7. **Link every reference.** Every real person, paper, book, blog, or doc
   becomes a hyperlink to a URL verified with curl. Never invent one. Figure
   credit lines link the title too. Prefer the primary source, fall back to
   Wikipedia.
8. **No em dashes, no semicolons, no filler.** Define terms at first use. Never
   announce that you are about to explain. `lint.py` catches the
   mechanical half of this.

**Order of the sentences.** Chain the sentences with `thematic-progression`: start each one from what the reader just got, add one new thing, and start the next from that.

## The hard rule for shortening

Never add words to shorten a document. No prepended summaries, no overview
sections, no summary line on top. If total word count goes UP, the task
failed.

This has to be a hard rule rather than a judgment call for a specific reason.
Preference models reward length, so the pull toward padding is a trained
reflex with a measurable gradient behind it. Left to its own judgment a model
will make a document longer while sincerely believing it improved it. See
`references/why-models-write-this-way.md` for the mechanism.

## Workflow

### Writing a section

Three stages per section, kept in each chapter's `plan/` directory. Plan first,
write second, verify third. Never jump straight to prose.

1. **Resources.** Find the figures in the author's books. Find the real history,
   with names and dates. Verify every link with curl.
2. **Skeleton.** A beat sheet: what the reader knows at the start of each beat,
   what they know at the end, and which anchor carries them across. Read
   `references/writing-approach.md` before this step, since the teaching order
   is decided here and is expensive to fix later.
3. **Write.** Then verify with the checklist below.

### Verifying a draft

```bash
python3 lint.py book/content/<field>/<chapter>.md
```

The script measures what can be measured and explains each finding. Read
`references/ai-writing-tells.md` for anything it flags that you want to argue
with, since a threshold is a prompt to look, not proof the text is wrong.

Then check by hand the three things a script cannot see:

- Every named person, paper, and figure verified with curl. A taxonomy of 100
  fabricated citations found in NeurIPS 2025 submissions classified 66 percent
  as total fabrication, and every single one had compound failure modes making
  the reference look verifiable. This is the highest-yield check available.
- At least one specific the author owns and a model could not invent. A page
  number, a date, a measured value, a mistake he actually made.
- The section builds the model before the machinery.

Finally, build and look at it:

```bash
python3 tools/build_book.py
```

Serve `index.html` and open it in a real browser before claiming a change
works.

### Shortening a section

Read `references/compression.md` and follow the procedure there. The short
version: classify blocks by information type, find the epitome (the single
principle whose elaborations generate the rest), delete everything that
principle now lets the reader re-derive, then chunk and label what survives.

## The two checks that matter most

If there is time for nothing else, do these.

**Count "because".** Models use it at one fifth the human rate. This is the
most damning number in the corpus data for a teaching book, whose entire job is
causes. A section with almost no explicit causes has named almost no causes,
however fluent it reads.

**Find every sentence ending in a comma plus an "-ing" word.** Measured at
roughly five times the human rate, and it is the strongest single grammatical
tell. For each one, ask what the tail does. If it states a consequence, make it
its own sentence with a cause. If it states significance, delete it. If it
states a simultaneous action, keep it, and check there is only one.

Both are in the linter. Both are worth doing by eye anyway, because fixing them
properly means rewriting the thought, not the sentence.

**Watch the drop.** A short declarative sentence dropped after a long one for
emphasis raises the linter's own rhythm score, so the tool rewards the tell. The
`empty_drops` check flags the lexically empty case, but the rule is by hand: a
short sentence has to carry a fact the long one could not hold. If it only adds
weight, fold it back in. See `references/grammatical-fingerprints.md`.

## Why any of this works

The rules are not taste. Each answers a specific mechanism in how models are
trained, and knowing which one lets you judge when a rule does not apply.

| Mechanism | What it produces | The rule that answers it |
| --- | --- | --- |
| Typicality bias in preference data | The standard explanation of the topic, the one already in fifty textbooks | Real history, the author's own angle, the book on the shelf |
| Instruction tuning | Noun-heavy participial register | Un-nominalize, name causes with "because" |
| Length and format bias in reward models | Padding, bulleting, bolding, summaries | Never add words to shorten |
| Maximisation during decoding | Flat rhythm, no surprise | Vary sentence length, prefer the specific |

Three of the four pull toward the centre of the distribution, and the fourth
says good writing lives off the centre. Everything here is a way of pushing
back on purpose.

Two facts that should govern how hard you apply any of it. The style is a
tuning artifact with a shelf life, since base models sit inside the human range
and only instruction-tuned ones diverge. And word lists punish non-native
writers hardest: seven detectors over 91 TOEFL essays flagged more than half as
AI, one flagged nearly 98 percent, while the same tools called over 90 percent
of US eighth-grade essays human. The author writes as a non-native speaker.
Nothing here is evidence about a person, only a checklist for a draft.

## Failure modes

- **Adding a summary to shorten something.** Length went up. Start over.
- **Scrubbing tells mechanically until the prose is clean and empty.** The tells
  are symptoms of a missing specific. Removing the symptom without supplying
  the specific makes the draft worse than it was.
- **Cutting the author's admitted confusion or first-person presence because it
  looked like editorializing.** Wikipedia bans editorializing because it is an
  encyclopedia with no author. This book has one.
- **Deleting concrete examples and keeping abstractions.** That cuts the anchor
  and keeps the vapor. Invert.
- **Uniform trimming of every sentence.** Produces terse mush. Delete whole
  redundant blocks instead.
- **Treating a linter finding as a verdict.** Density is the signal. One hit is
  noise, eight in a paragraph is a diagnosis.
- **Asking the user which sections to cut.** Decide, then show the diff.

## Reference files

Read these as needed rather than up front.

- `references/writing-approach.md`, the thirteen principles that generate the
  book's voice and teaching order. Read before drafting.
- `references/ai-writing-tells.md`, fifteen tell clusters plus the full
  1,030-entry word list in four tiers. Read when the linter flags something.
- `references/grammatical-fingerprints.md`, the measured over- and underuse
  rates, the four cognitive theories underneath them, and the homogenization
  result. Read when a section is fluent but flat.
- `references/why-models-write-this-way.md`, the four training mechanisms, plus
  a first-person account from the model of what it can and cannot supply. Read
  when a rule seems arbitrary.
- `references/compression.md`, the procedure for shortening. Read before
  cutting anything.

## The bar

Before handing anything back: would the author be proud of it, or would they
have to yell to get the same things fixed again? If the second, you are not
done.
