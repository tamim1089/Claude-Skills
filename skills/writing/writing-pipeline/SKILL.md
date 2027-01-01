---
name: writing-pipeline
description: The end-to-end pipeline for writing or revising any serious teaching text (book chapter, section, lab, explainer) in Data Structures Under Attack, my-notes, or any other book project. It decides what is true, what the reader needs, what to show (code, figure, diagram, screenshot, table, derivation, problem), drafts with organic-composition, then runs four review loops (truth, learning, composition, voice) including a layered AI-writing scan with a linter. Use it every time prose is planned, drafted, revised, reviewed or judged, and whenever the user mentions a chapter, section, the book, AI-sounding text, slop, voice, or "what should this section show".
---

# Writing pipeline

One pipeline for writing teaching text. It decides three things in order: what is true, what the reader needs next, and what to put on the page. Then it checks the result.

It is a controller. The material and the reader decide the form of the text, and no template does.

**Skills it uses** (load them when a stage names them):
- `organic-composition`, the drafting controller. Its casebook and research live in `~/my-notes/.claude/skills/organic-composition/`.
- `book-prose` and `humanizer` for line-level voice.
- `chapter-pipeline`, when working inside `~/my-notes`.
- `unlazy`, when a chapter-sized job needs completion gates.

**References in this skill:**
- `references/what-to-show.md`: decision table for code, figures, diagrams, screenshots, tables, derivations and problems.
- `references/teaching-moves.md`: when to define, contrast, derive, predict, fade, detour or cut.
- `references/ai-tells-by-layer.md`: the layered catalogue of AI-writing signs, each with a fix and a source.
- `references/evidence-rules.md`: status labels, CVE and source checks, numbers, honesty about people.
- `scripts/tells_lint.py`: flags clusters of AI-writing signs.

**Sentence order, at every stage.** Chain the sentences with `thematic-progression`: start each one from what the reader just got, add one new thing, and start the next from that. Its two-column table is the check for a paragraph that feels jumpy.

## Stage 0. Load the project

Read before writing. Reading is part of the job.

**Data Structures Under Attack:**
- `Book/Final/dsa-book/planning/README.md`;
- the chapter's entry in `planning/07-book-architecture.md`;
- `planning/05-theory-spine.md`, for terms;
- `VOICE_GUIDE.md` and `WRITING_RULES.md`;
- `planning/09-sources.md`.

**my-notes:**
- `planning/16-content-authoring-contract.md`, `15-teaching-beginners-from-zero.md` and `13-writing-and-figure-rules.md`;
- `writing-approach.md`;
- `book/outline.md`, for the section.

**Every project:**
- Read the actual end of the previous section and the actual start of the next one. If either doesn't exist, mark the join as pending. Never invent it.
- The project's own rules override this skill wherever they conflict.

## Stage 1. The subject problem: what is true

Write a short working note for yourself, not for the reader:

1. **The one claim** the section must establish, in one plain sentence.
2. **Every load-bearing fact** under it. Give each a status:
   - measured;
   - inspected source;
   - known from memory, to be checked;
   - lead;
   - your own derivation.

   Use `references/evidence-rules.md`.
3. **The mechanism:** states, inputs, steps, outputs, the conditions under which it holds, and what would make it false.
4. **The secure near-neighbour:** the closest case where the claim does *not* hold, and why.

**Gate:** no drafting while a load-bearing fact is only "known" or "lead". Verify it, derive it, qualify it in the text, or cut it. A polished rewrite does not count as verification.

## Stage 2. The reader problem: what they need next

1. **What the reader has now:** the named objects, notation, earlier examples and capabilities established by previous sections. Take them from the files themselves.
2. **The target capability,** written as a task the reader could be tested on: "derive…", "construct a witness…", "tell X from Y…", "repair…". Use the notes project's capability states: encountered, used, understood, transferable.
3. **For each new demand, decide which it is:**
   - already established, so use it without re-teaching;
   - derivable now, so give enough for the reader to infer it;
   - new and necessary, so give it;
   - not needed now, so defer it without teasing;
   - unsupported, so go back to Stage 1.
4. **The likely wrong model** this reader will form, and the case that would break it.

**Gate:** the target capability has a task, and every term the section uses is either established or introduced here.

## Stage 3. Decide what goes on the page

This is the "what to show" decision. For each step of the explanation, pick the **one** representation that most improves the reader's model at that point. Use `references/what-to-show.md`; a short version follows.

| The reader needs to… | Show |
|---|---|
| see a mechanism change state | a state diagram drawn from a real run, before and after |
| trust that something happened | the real output (a screenshot or captured text) with the version and command |
| see a trend or a cost | a plot computed from measured data, with axes, ticks and units |
| see exactly where a check falls short | a short listing (≤ 25 lines) with the line marked |
| see what a fix changed | the real patch as a diff, linked to the commit |
| follow an argument | a derivation in full the first time, with a proof idea before any proof |
| compare cases | two side-by-side cases that differ in one thing, or a small table |
| hold a framework in mind | the project's one recurring diagram, redrawing only what changed |
| act on it | a lab step with a prediction written first, and a control |
| test themselves | a problem that needs choosing and using an idea |

Then choose the **teaching moves** from `references/teaching-moves.md`:
- start from something concrete the reader can work on, or define directly when trying first would only confuse;
- contrast cases before stating the rule;
- derive in full the first time, and fade support later;
- bring in historical origin when it explains why the design exists;
- add a cross-field connection only if it passes the admission test (what inference it enables, where it breaks).

**Gate:** each figure, listing and screenshot answers a question the text raises. Anything decorative is cut.

## Stage 4. Draft with organic-composition

Load `organic-composition` and follow it:
- find the real hinge that makes the next idea necessary;
- keep the reader-state hypothesis from Stage 2;
- choose the next move from the material;
- carry the intellectual state across every heading;
- let the draft send you back to Stage 1 or Stage 3 when it exposes a gap.

**While drafting, hold these defaults.** They come from the research in `references/ai-tells-by-layer.md`:
- **Real actors and literal verbs.** Write "the allocator reuses the slot". A machine-sounding draft says "memory wants to be reused" instead.
- **Name the actual thing.** No abstract placeholder nouns ("the gap", "the landscape", "the intersection") doing the work of a mechanism. If a technical term like "gap" is needed, define it once, formally, and use it only in that sense.
- **Plain "is" and "has"** where they are true.
- **Stance where you have one.** Say what you think and how sure you are. Ask the reader a real question when it helps. Models omit hedges, questions and asides, and that makes text sound impersonal.
- **Register fits the genre and the reader.** Do not default to dense, academic, noun-heavy prose.
- **Let sentence length follow the content.** Varying it for rhythm is its own tell.
- **No summaries of what was just said,** no "in this section we will", and no closing line written to be quoted.

## Stage 5. Four review loops

Run them in this order, and fix problems at the earliest layer that is wrong. A voice fix cannot repair a truth problem.

1. **Truth.**
   - Is each load-bearing claim evidenced or correctly derived?
   - Are scope, conditions, direction, versions and counterexamples handled?
   - Are sources and captions real?
   - Is a protocol-specific fact being sold as a general rule?
2. **Learning.**
   - Can the reader predict or explain a changed case without parroting the text?
   - Are prerequisites present at the point of need?
   - Does the contrast pair actually separate the competing models?
3. **Composition.**
   - Hide the headings. Does the section still develop as one idea?
   - Are detours earned?
   - Is anything repeated, padded or summarised for no reason?
4. **Voice:** a layered AI-writing scan.
   - Run `python3 ~/.claude/skills/writing-pipeline/scripts/tells_lint.py <file.md>`. Add `--baseline <dir>` with human-written text in the same genre whenever you have it, because the ratio to that baseline matters more than raw counts.
   - Read every flagged **cluster**, meaning a paragraph or section with several different signs. Single hits are weak evidence.
   - **Calibration** (measured 2026-10-25):
     - CLRS 4th ed. chapter 11, 16,598 words of human prose: 0.12 flagged paragraphs per 1,000 words.
     - DSUA draft Chapter 1: 0.22 per 1,000, with abstract placeholder nouns (mostly "the gap") at 11× the CLRS rate.
     - Codex's v13 outline: "rather than" at 14× and aphorism-shaped lines at 14× the human baseline.
     - Use `--hits FEATURE` to list every match for one feature.
   - Then read the section aloud, layer by layer, using `references/ai-tells-by-layer.md`: typography, punctuation, words, word combinations, sentence structure, meaning, paragraph and section structure, rhetoric, register, narrative, and evidence.
   - Fix each hit by **rewriting the thought**. Swapping synonyms leaves the same shape underneath.
   - **After any fix, rescan the whole section.** Every fix tends to create the next tell: removing em dashes produces comma splices; cutting "not X but Y" produces "rather than".

**Gate:** all four loops are clean. The linter shows no unexplained clusters. Anything kept on purpose (a defined technical term, a list that really has three items) gets a one-line reason in the working note.

## Stage 6. Evidence and artifacts

- **Code** compiles and runs in the pinned environment. Its output in the text is the real output.
- **Figures** are generated from data or from real structures, never hand-drawn curves. Every figure states what it shows and where it came from.
- **Links:** every advisory, patch and paper link was opened, and its date recorded in the project's source register or CVE log.
- **No invented people, quotes, memories or results.** A first-person scene must have happened.
- **Never claim a check you didn't do** ("built", "verified", "tested").

## Stage 7. Definition of done

A section is done when:

1. its one claim is established at the stated evidence level;
2. its target capability has a problem, with a hint and a solution;
3. every representation on the page answers a question;
4. the joins with the previous and next sections read as one development;
5. the four review loops are clean;
6. the project's own checks pass:
   - DSUA: `planning/tools/audit_book.py`;
   - my-notes: the chapter pipeline's definition of done;
   - slide decks: `slide-guard`.

**Report back to the author:**
- what changed;
- what was verified and how;
- what is still unverified;
- any decision that needs them.

Keep the report to a few plain sentences.

## Failure modes this pipeline exists to stop

- Writing before the facts are checked, then polishing prose around an error.
- Using a fixed chapter template, or a quota of devices per section.
- A figure or screenshot added for decoration.
- Fixing AI tells by swapping words, which leaves the AI-shaped thought underneath.
- Claiming "verified" or "done" without having run the check.
