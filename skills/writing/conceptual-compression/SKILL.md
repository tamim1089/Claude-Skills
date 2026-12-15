---
name: conceptual-compression
description: >
  Compress a large body of teaching material into its minimal, high-signal core
  (an epitome, a section opener, a "what you can now do" closer, or a single
  load-bearing paragraph) without losing the signal. Use when a draft is bloated,
  when twenty paragraphs need to become one, when a section needs an opening
  mental model, or when a summary must let a reader re-derive what it omits.
  Sits on top of this book's three-stage writing pipeline (planning/16).
---

# Conceptual compression

The one idea: **understanding is compression.** A good explanation is a short
program that outputs the long material. This is not a metaphor. It is the same
claim made by [Ockham's razor](https://en.wikipedia.org/wiki/Occam%27s_razor),
[Ernst Mach's *Denkökonomie*](https://en.wikipedia.org/wiki/Ernst_Mach) (science
as the economical description of experience), [Kolmogorov
complexity](https://en.wikipedia.org/wiki/Kolmogorov_complexity) (the length of
the shortest program that reproduces the data), and Jorma Rissanen's
[Minimum Description Length](https://en.wikipedia.org/wiki/Minimum_description_length)
principle (1978): the best model of a body of data is the one that compresses it
most, and MDL is a computable, formal statement of Occam's razor.

In teaching, the compressed core has a name. Charles Reigeluth's
[elaboration theory](https://www.instructionaldesign.org/theories/elaboration-theory/)
calls it the **epitome**: not a summary or an abstract overview, but the few most
fundamental ideas taught **at the application level**, from which everything else
is an elaboration. The reader who holds the epitome can regenerate the rest. That
is the target of this skill.

This is the compression direction. It does **not** override the book's rule to
teach beginners by building the model first and going deep (planning/15, rule 6
in planning/16). Depth and compression are the same discipline seen twice: you
go deep to *find* the generating principle, and you compress so the reader can
*hold* it. Use this skill to produce the load-bearing summary pieces, not to thin
out the teaching.

## When to reach for it

- A section opener that must install the whole mental model in one paragraph.
- A "what you can now do" closer that has to let the reader re-derive the section.
- A draft that sprawls: twenty paragraphs of instances where four principles hide.
- Any place where a single named idea should replace a page of description.

## The pipeline: twenty paragraphs to one

Run these seven steps in order. Each has a test. The whole thing fails if you
skip step 7.

### 1. Extract the invariants
Strip every instance, date, number, and worked example. Keep only what recurs
across all the material. Instances are the *output* of the idea, not the idea. If
a sentence would change when you swap the example, it is output, so cut it here
and recover it in step 2.
*Test:* what is left is true of every one of the original paragraphs at once.

### 2. Find the generating principle
Ask: what single rule, if the reader knew only that, would let them re-derive
most of the material you just discarded? That rule is the function. Everything
you cut in step 1 was its output on particular inputs. There is usually exactly
one such rule per section. If you find several, you have several sections, or one
of them is the real principle and the others are its consequences.
*Test:* name the rule, then pick three discarded examples and derive each from it
out loud. If you cannot, you have the wrong rule.

### 3. Chunk to about four units
Collapse the surviving elements into roughly four groups. Four, not seven:
Miller's [1956 "seven plus or minus two"](https://en.wikipedia.org/wiki/The_Magical_Number_Seven,_Plus_or_Minus_Two)
was a rough figure and partly rhetorical, and Nelson Cowan's
[2001 reconsideration](https://en.wikipedia.org/wiki/Working_memory) put the real
focus-of-attention limit at about four chunks. Write to the tighter bound. If you
have nine points, they are not nine, they are three groups of three, and the
reader can only hold the three.
*Test:* you can list the units on one hand and say why each is distinct.

### 4. Name the chunks
Give each surviving unit a precise term. A well-chosen name is a pointer to a
whole schema, and naming is the highest-leverage compression a human has: once a
reader owns the word "commit" or "vector" or "epitome", one token stands in for a
page. Reuse the book's existing canonical names (the concept registry in the
authoring contract) rather than minting synonyms.
*Test:* the name is repeatable, and using it later retrieves the whole unit
without re-explanation.

### 5. Fix one anchor
Attach the abstraction to one concrete thing the reader already knows. This is
[David Ausubel's](https://en.wikipedia.org/wiki/David_Ausubel) advance organizer:
his finding was that the single largest factor in learning is what the learner
already knows, so bridge to it. One anchor, not five: a folder of hand-named file
copies for version control, a vending machine for a function. Without the anchor
the compression is correct and unreadable.
*Test:* a beginner can restate the anchor before understanding the abstraction.

### 6. Encode for high surprisal per word
Phrase the core so each clause eliminates the most possibilities. In Shannon's
terms the information in a statement is its
[self-information](https://en.wikipedia.org/wiki/Information_content),
`-log2(p)`: a clause that rules out many prior guesses carries more signal than
one that confirms what was expected. This is why physical laws and proverbs
survive, they are maximally surprising per word. Cut any clause the reader could
have predicted. This step is where compression meets the book's voice rules: high
surprisal is achieved by a true, specific, far-reaching statement said flatly
(rule 38), never by emphasis words or drama (rule 34).
*Test:* remove any word and a real distinction is lost.

### 7. Test by expansion
Hand the compressed paragraph to someone (or a fresh model instance) and ask them
to regenerate the original material from it. If they can reconstruct the twenty
paragraphs, you compressed redundancy. If they cannot, you deleted signal, and
must restore what they could not derive. This is the lossless check: MDL rewards
the shortest encoding *that still reproduces the data*, not the shortest encoding.
*Test:* the expansion covers every load-bearing point of the original. Anything
missing was signal, not noise.

## Worked example (from this book)

Chapter 02 could have taught Git as twenty separate command recipes: how to
commit, how to branch, how to merge, how to rebase, how to reset, each with its
own rules. The compression:

- **Invariants (1):** across all of them, a recorded version is a complete
  snapshot, and each snapshot points at the one before it.
- **Generating principle (2):** *a commit is a snapshot with a parent.* From that
  one rule you re-derive branches (a moving pointer to a commit), merges (a commit
  with two parents), history (follow the parents back), and reset (move the
  pointer). Most of the twenty recipes are consequences.
- **Chunks (3):** the working tree, the index, the repository, and the object
  model. Four.
- **Names (4):** snapshot, parent, ref, HEAD. Each a pointer to a schema.
- **Anchor (5):** the folder everyone has made called
  `essay-final-v2-REALLY-final`, version control done by hand.
- **Surprisal (6):** "a recorded version is a snapshot of the whole project, not
  a list of edits" eliminates the reader's most likely wrong model in one clause.
- **Expansion test (7):** a reader holding "snapshot with a parent" can predict
  what branching, merging, and reset must do before reading those sections. The
  chapter is built to confirm that prediction, which is the proof the epitome is
  lossless.

## Output contract

When invoked, produce the compressed piece and, beneath it, show your work: the
one-line generating principle (step 2), the four named chunks (steps 3 and 4),
the anchor (step 5), and one sentence on how you ran the expansion test (step 7).
Obey every rule in planning/16 and planning/13, especially no em dashes, no prose
semicolons, and no drama. If the expansion test fails, say what signal you had to
restore rather than shipping a lossy summary as if it were complete.
