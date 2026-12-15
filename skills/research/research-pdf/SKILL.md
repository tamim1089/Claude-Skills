---
name: research-pdf
description: End-to-end method for producing a research PDF that a professor, reviewer or committee will actually read - literature reviews, research reports, paper drafts, technical reports, thesis chapters, explainers, project write-ups. Covers reading sources in full, deciding what is and is not new, building one argument, deriving the math, gathering figures from papers and from data, plain non-performative language, LaTeX build, repeated self-critique, and scripted verification of every citation, figure and number. Use it whenever someone asks for a literature review, research document, report or paper as a PDF or LaTeX, wants figures pulled from papers, wants a document "for my professor/conference/committee", asks to de-bloat or fact-check an existing research PDF, or says the writing sounds like AI, even if they never say "skill" or "PDF".
---

# Research PDF

Produce a research document that survives a hostile expert reader: every claim traceable, every number measured, the math derived rather than asserted, novelty stated exactly as strongly as the evidence allows, in plain language that sounds like the author and not like a model.

The failure modes this skill exists to prevent all happened in real use:

- a title that announced itself ("Literature review, with the figures from the papers");
- signposting and drama ("Now the gap.", "This surprised me");
- a catalogue of "paper X did Y" paragraphs instead of an argument;
- math shown as results with no derivation;
- a finding that turned out to be known, because only abstracts had been read;
- simulated parameters that contradicted published data;
- a rounded number that did not match its result file.

Each phase below has a check, because every one of these passed a confident "done" before a check caught it.

## Phase 0: Frame the document

Settle these before writing, from the conversation where possible. Ask only what you cannot infer.

- **Reader** (a professor, a conference reviewer, a teammate) and what they must be able to do after reading.
- **Job:** a review of what exists, a report of what was built, an argument for a contribution, or a teaching explainer. One document has one job.
- **Length and voice.** When the user will present the document as their own, write in their first person, at their level of English: plain, correct, not childish, not ornate.
- **Deliverable path,** and whether the user wants it opened, committed or pushed. Follow their attribution preferences for commits.

Scaffold with `python3 <skill-dir>/scripts/new_document.py <dir> --title "..." --author "..."`. This creates `main.tex`, `references.tex`, `numbers.json`, `derivations.txt`, `figs/` and a `GATES.md` wired to the checker.

## Phase 1: Read the sources in full

Abstract-level reading is what makes a document overclaim. Before a source may carry a claim, read its full text:

- Extract text with `pdftotext -layout`.
- Read everything. For long papers, send parallel readers, each with the same pointed questions: what exactly does it do; does it already contain our idea; the exact quotes with section numbers.
- **Verify every quote you will use against the source text with grep yourself.** Reader summaries are leads, not evidence.

Keep a source ledger: key, what the source does, what step of the argument it supports, and whether it was read in full, skimmed, or abstract only. Keep a separate search log for sources screened and dropped. Cite a source only where it supports a step of the argument; a source that only shows breadth goes in the search log, not in the document.

Store third-party PDFs and extracted text outside version control when the repository is public.

## Phase 2: Decide what is known and what is yours

For each candidate contribution, write one line:

- **known**, with the citation that anticipates it;
- **not found**, meaning found in none of the named sources read in full;
- **ours**, meaning built or measured here.

Run an adversarial prior-art search that tries to kill each "not found":

- adjacent fields that use other vocabulary for the same phenomenon;
- standards and specifications, not only papers;
- the related-work sections of the closest papers.

Name the sources still unread. "I did not find this in X, Y, Z; A and B are still unread" is a strong sentence. "Nobody has done this" is not.

Read `references/critique.md` § Novelty before stating any contribution.

## Phase 3: Build one argument

Write the section list as a chain in which each section exists because the previous one creates a need for it. For example: problem → the tool → how the tool works (math) → where it fails → how I found that → the fix → why the fix is correct → what it costs → what is ours → what is unchecked.

Rules that keep it an argument:

- **Papers support steps; they are not the subject of paragraphs.** Replace "Smith and colleagues propose X. Jones and colleagues propose Y." with the step itself, citing Smith and Jones inside it.
- **Include the "how I reached it" reasoning** where the author made a non-obvious move. Readers trust a conclusion they can follow.
- **One idea per paragraph.**
- **No recap sections.** The conclusion says what is ours and what is not checked, and nothing else.
- **Cut every paragraph whose removal loses nothing,** including breadth catalogues ("other credential families exist…").

## Phase 4: Derive the math

Show the reader why each equation holds, not only that it does:

- define symbols once;
- give the construction;
- substitute to show correctness;
- give the one-line reason for soundness and for hiding or privacy;
- give measured cost.

Keep notation consistent across the document (multiplicative or additive, one name per object). Read `references/math.md` for the patterns: Schnorr extraction, OR-proof simulation, commitment linking, what to say about security without overclaiming. List every derivation the reader must see in `derivations.txt`; the checker then fails if one goes missing in an edit.

## Phase 5: Gather figures

A figure earns its place only if the text refers to it and the reader would understand less without it. Two kinds:

- **Figures from papers.** Run `python3 <skill-dir>/scripts/extract_figs.py --papers <dir> --out <dir>`. It crops each region above a "Figure N" caption and writes `index.json`. Look at every crop you intend to use: automatic crops cut off columns and pick up body text. Re-crop with `--page N --clip x0,y0,x1,y1` or `--find "caption text"`. The caption states what the figure shows and "From <paper>, Fig. N". Figures are not narrated ("Figure 3 is the clearest picture I found").
- **Figures from our data.** Generate them from the result files with a committed script, never by hand. The legends must not cover the data, and the axes must be labelled with units. Read `references/figures.md` before drawing.

No decorative diagrams, no ASCII art, no stock illustrations.

## Phase 6: Tie every number to a file

Every measured number in the text comes from a result file produced by a committed script. Record each number in `numbers.json` (text as written, source file, key path, format). The checker formats the file value and fails if the text differs; this is how "26.3" versus a file value of 26.25 gets caught. Rounding follows the formatter, not your judgement.

When a benchmark is re-run, re-run the checker; numbers drift between runs.

Simulation parameters also need sources. Replace assumed parameters with published measurements where they exist, and label the remaining assumptions as assumptions in the text. If an experiment is pre-registered, keep the pre-registration file and report failed predictions too.

## Phase 7: Write in plain language

Read `references/language.md`. It holds the banned-word list the checker enforces and before-and-after rewrites from real corrections. In short:

- no signposting;
- no drama;
- no self-narration about the writing process ("I use them because…");
- no marketing words;
- no hedging stacks;
- no titles that describe the document's features;
- sentences that state the thing.

First person is fine and often better, as long as it reports what the author did and found, not how they felt about it.

## Phase 8: Build

Use `assets/preamble.tex`, which sets up:

- the Charter body font;
- 1.12 line stretch;
- microtype;
- `xurl` with `\urlstyle{same}`;
- `float [H]`;
- side-by-side minipage figures.

Build with `bash <skill-dir>/scripts/build.sh main.tex`; it runs pdflatex twice and prints errors, overfull boxes and undefined references. Keep the bibliography to cited entries in order of first citation: `python3 <skill-dir>/scripts/prune_bib.py main.tex references.tex`. Read `references/latex.md` for layout fixes: stub last pages, orphan lines, figure placement, long URLs.

## Phase 9: Critique, fix, repeat

Critique passes come after the draft exists and are repeated until a full pass finds nothing. Do each pass on the rendered PDF text (`pdftotext`), not on the source; you read differently there. The passes, detailed in `references/critique.md`:

1. **Overclaim:** every "new", "first", "no prior work" against the Phase 2 lines.
2. **Correctness:** every equation substituted, every quote re-grepped, every number checked.
3. **Performative:** every sentence that performs instead of informs.
4. **Bloat and repetition:** every paragraph removable without loss, and every point made twice.
5. **Flow:** does each section follow from the last; could a reader restate the argument in five sentences?
6. **Layout:** contact sheet (`bash <skill-dir>/scripts/contact_sheet.sh main.pdf`), with no stub pages, orphans, overlapping legends or unreadable figures.

For a document that matters, add one independent reviewer agent that has not seen the drafting. Brief it to find the three weakest claims and any statement a hostile expert would call wrong. Treat its findings as leads and verify each one yourself.

## Phase 10: Verify and deliver

Run every gate: `python3 <skill-dir>/scripts/check_document.py <dir> all`. The gates are:

| Gate | Checks |
|---|---|
| build | no errors, overfull boxes or undefined references |
| cites | cited set equals bibliography set |
| figures | every figure file exists and is referenced |
| language | no banned words in the rendered text |
| derivations | every line of `derivations.txt` present in the source |
| numbers | every `numbers.json` entry matches its file |
| layout | warnings only: stub last page, one-line page tops |

Prove the negative gates can fail by running them once on a known-bad input: a banned word, a changed number.

Then do the manual review:
- novelty wording;
- does it read as one argument.

Record the evidence in `GATES.md`. If the `unlazy` skill is available, run the ledger through it.

When handing over:
- Open the PDF.
- In two or three sentences, say what changed, what the checks measured, and what is still weak or unread.
- Never report "done" with a failing or unrun gate. If time forces a handoff, say which gate is open.

## Bundled files

| File | Use |
|---|---|
| `scripts/new_document.py` | scaffold a document directory |
| `scripts/build.sh` | two-pass pdflatex with a problem summary |
| `scripts/check_document.py` | the verification gates |
| `scripts/extract_figs.py` | crop figures from paper PDFs (automatic, clip, or find) |
| `scripts/prune_bib.py` | keep cited references only, in order of first citation |
| `scripts/contact_sheet.sh` | one image of all pages for layout review |
| `assets/preamble.tex` | typography and packages |
| `assets/GATES.md` | gate ledger template |
| `references/language.md` | banned words, rewrite patterns, voice |
| `references/critique.md` | the six passes, novelty wording, reviewer brief |
| `references/math.md` | derivation patterns and security wording |
| `references/figures.md` | extraction, captions, data figures |
| `references/latex.md` | build and layout fixes |
