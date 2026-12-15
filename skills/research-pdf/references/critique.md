# Critique passes

Run each pass on the rendered text (`pdftotext main.pdf - | less`), start to finish. Fix, rebuild, and run the passes again until one full round finds nothing. A pass that finds nothing on the first round usually means it was skimmed.

## 1. Overclaim

For every sentence containing a claim about novelty, priority, generality or impact:

- Find its Phase 2 line (known / not found / ours). If none exists, the claim is unsupported.
- **"Known" must be cited to the anticipating source**, with the source's own words if possible, re-verified by grep.
- **"Not found" must name what was searched and what is still unread.**
- **Measured results must state their conditions** (simulated or real, parameters assumed or published, seeds held out or not).
- **Anything that failed stays in the document:** a failed pre-registered prediction, a metric that was confounded. One sentence each.

### Novelty wording that survives review

- "The leak itself is known [ALLOSAUR]. What I did not find in [A, B, C] is …; [D] and [E] are still unread."
- "The parts are old [X, Y]; the combination I did not find."
- "We claim no novelty for this part; the closest system is [Z]."

Wording that does not survive: "for the first time", "novel", "no prior work", "a breakthrough", "unlike all existing approaches".

## 2. Correctness

- Every equation: substitute and check it holds. Every soundness or hiding sentence: state the reason in one line (see `math.md`).
- Every quote: grep it in the source text. Every paraphrase of a paper: check it against the paper, not against a reader's summary. (A real error caught this way: a paper's "the epoch decides how long a credential stays linkable" meant same-verifier tag linkability, not the stale-state crowd we attributed to it.)
- Every number: `check_document.py numbers`.
- Every absolute ("a verifier never insists on …"): look for the counterexample. There usually is one.

## 3. Performative

Mark every sentence that is about the writing, the author's feelings, or the reader's attention rather than about the subject. Delete it or rewrite it to state its content. Use `language.md` for patterns.

## 4. Bloat and repetition

- For each paragraph: delete it mentally. If the argument still stands and nothing specific is lost, delete it for real.
- For each point: search for its second statement. Keep the better one.
- Catalogue paragraphs listing alternatives exist to show coverage. They belong in the search log, not in the argument.

## 5. Flow

- Write the argument in five sentences from the headings and first sentences alone. If you cannot, the structure is wrong, not the prose.
- Each section's first sentence should say why it follows from the previous one, and without a signpost: the content itself makes the link.
- The last section states what is ours, what is known, and what is unchecked.

## 6. Layout

`contact_sheet.sh main.pdf`, then look at the image:

- no last page holding a couple of reference lines;
- no page starting with one orphan line;
- figures near their first reference;
- legends not covering data;
- every figure readable at print size.

## Independent reviewer brief (for documents that matter)

Spawn one agent that did not see the drafting and give it only the PDF text and the source ledger:

> You are a hostile expert reviewer for <venue/reader>. Read the document in full. Report: (1) the three weakest claims and why; (2) any statement that is wrong, with the correction; (3) any claim of novelty that the cited literature already contains; (4) any paragraph that could be deleted without loss. Quote the exact sentence for each item. Do not praise.

Verify every finding yourself before acting on it. Record each fix, or each rejected finding with its reason.
