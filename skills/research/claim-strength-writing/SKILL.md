---
name: claim-strength-writing
description: Writes and reviews reports, papers, pitches, slide decks and findings so each statement is stated at exactly the strength its evidence supports. Headlines are claims that could be false, every figure and number is real and cited where it appears, analogies state where they break, caveats are plain, closings name what still limits the result, and hype words are cut. Use when drafting or editing a research report, paper, grant or investor pitch, deck, design doc, audit or status summary, or when asked to check a document for overclaiming, unsupported numbers or missing citations.
---

# Claim-Strength Writing

Every statement goes out at exactly the strength its evidence supports. Not higher: no
overclaim, no hype, no figure standing in for a result it does not show. Not lower: no
reflexive hedge, no false modesty. The core rule, verbatim from the source voice:

> State a result at the exact strength the evidence gives it.

And its expansion: "Report a finding at evidence strength and no higher. State the caveat
plainly rather than hoping it is missed. Admit the surprise and the wrong turn. Keep what was
observed apart from what was concluded. End faithful, not triumphant."

**Proportionality.** For a short message or a casual summary, apply the banned-word list and
one pass asking "is any sentence stronger than what I checked?" For a report, paper, pitch,
deck, audit, or anything a reader will act on, cite, or fund, build the claim-evidence table
before drafting and run the full pre-send checklist. The more public and consequential the
document, the more every number and figure needs a locator the reader can follow.

## 1. Plan the argument before the prose

Fill these fields before writing sentences. The names come from a manuscript schema that a
gate checked mechanically. Keep them, because each one blocks a known failure.

Document level:
- `audience`: what the reader already owns.
- `spine`: the one sentence the document hangs on. A claim, not a topic label.
- `map`: where the topic sits in the larger field, before any specifics.
- `sources`: real and reachable, each with title, author, license, and URL.

Unit level (section, slide, finding):
- `claim`: the headline, a sentence that could be false.
- `keep_sentence`: the one line a reader should be able to repeat from memory.
- `supports_claim`: what the evidence must show for the claim to stand. Every figure, table,
  and number names this, so it has a job.
- `evidence` and `provenance`: source id plus page, figure, section, cell, line, or command.
- `grade`: proof, strong empirical, weak or anecdotal, or speculation.
- `caveats`: the limit, stated plainly.
- `gain`: what the reader can now do. A capability, never "we covered".

A unit whose claim has no evidence is cut, regraded to speculation and labelled as such, or
sent back for evidence. It does not ship as written.

## 2. Match the words to the grade

| Grade | What earns it | Wording that fits | Wording that overclaims |
|---|---|---|---|
| Proof | Derivation, formal check, code or schema that forces the behavior | "X is", "X forces Y", "by construction" | (nothing stronger exists) |
| Strong empirical | Measured or tested by you, reproducible | "we measured", "in k of n runs", "the test shows" | "always", "proves" for a sample |
| Weak or anecdotal | One case, one source, reported and not reproduced | "in one case", "reported by S, not reproduced here" | "shows", "demonstrates", "confirms" |
| Speculation | Reasoning without a test | "we expect", "untested", "our hypothesis" | any present-tense statement of fact |

Rules that keep the grade honest:
- **Observed apart from concluded.** "The request returned a permission error" is an
  observation. "Anonymous users cannot read the table" is a conclusion drawn from it. Write
  both, in that order.
- **Verified apart from reported.** Say whose check it was. Example from the source
  transcripts: "I did not rerun the local stack from this read-only session, so '111
  passing' remains your reported execution result; the source assertions themselves are
  verified."
- **Design apart from deployment.** A claim about code, a spec, or a plan is not a claim about
  the running system. Label which one you are making.
- **Partial as partial.** "Three of five items are fixed" when three are. One reviewer's
  verdict: "'all five items are fixed' overstates the result."
- **Documents match implementation.** A claim in a README, a comment, or UI copy is a claim
  about the system and is graded like one. Example: "tokens are stored hashed" was restated
  as "hashed in the durable tables; plaintext only in transit and in the outbox row until
  delivery."
- **Date-sensitive facts are checked, not recalled.** Versions, rankings, prices, rate limits,
  and "the current default" are looked up on the day and the document says when. The source
  project recorded: "The tool and model facts I was unsure about were checked by search that
  day, not answered from memory."
- **Underclaiming is miscalibration too.** A hedge on a proven result, or a vague limit such
  as "results may vary", is not honesty. A stated limit must name a real boundary, "not false
  modesty".

## 3. Headlines and structure

- **Every headline is a claim that could be false.** A topic label (Introduction, Background,
  Results) is banned "because the reader cannot disagree with it."
- One idea per unit. Summarize the whole before the parts.
- Close each section by naming the gain as a capability the reader now has.
- The ending states what was achieved and what still limits it. No victory lap.

## 4. Evidence on the page

- **Real artifacts only.** Every figure, number, table, quote, and code output resolves to a
  real source. Never invent any of them. If a number has no source, find one, mark it as an
  estimate with its basis, or cut it.
- **Cite where the reader stands.** Put the source and the figure, page, or section on the
  same slide or paragraph as the claim. The attribution belongs "where the doubt occurs, not
  filed at the back." "A figure number is what lets someone find it, so omitting it turns a
  citation into a gesture."
- **Load-bearing test.** Cover the headline. If the figure still makes the argument, it stays.
  If it only illustrates the headline, it is decoration. Cut it.
- **Name what each piece of evidence does**, from a fixed list: observe-and-infer,
  trend-and-explain, compare-measurements, anomaly-and-diagnosis, sequence-and-cause,
  claim-and-source-limit.
- **Figure order of preference.** The figure from the paper that establishes the claim, then
  the textbook figure that teaches it, then a measured plot from real data, and only last a
  schematic you draw, and only for your own system. A redrawn copy of an existing figure is
  "less accurate, uncited, and slower."
- **Label the figure itself.** Put a short callout on the part the claim is about, so the eye
  does not shuttle to a caption and back.
- **Numbers are real amounts.** Replace "several" with the count. A lone big number is a
  marketing-stat cliché unless it carries a real step in the argument. Follow it with what it
  means.
- **Code runs as written. Output is not invented.**
- **Explain, do not lean on the source.** A citation used in place of the explanation is
  banned. Give the idea, then point to where the rest is worked through.
- **A citation line is not a reuse license.** Embed a third-party figure only when its license
  permits the use. The source project's safe list was public domain, CC0, CC BY, CC BY-SA, and
  CC BY-NC. Check the NC and SA terms against your own use. Otherwise keep the figure as
  internal reference and make an original that teaches the same thing.

## 5. Patterns that force the honest strength

Each pattern has a required field that makes overclaiming structurally hard.

- **Model or analogy (model-anchor).** Plain lede, then known mapped to new, then a mandatory
  `where it breaks` line. "An analogy without a stated limit is rejected." The limit names a
  real disanalogy, "not a hedge."
- **Diagnose and repair.** Plausible attempt, symptom, violated invariant, causal link from the
  violation to the symptom, repair, and a discriminating check that passes on the repair and
  fails on the attempt.
- **Controlled comparison.** Exactly one axis varies, everything else is held and named. State
  the invariant and a verdict naming the discriminating feature.
- **Shape before value.** Say where the result rises, falls, or switches, then give the number
  and why it matters.
- **Recap that integrates.** The keep-sentences, a compressed rule derivable from them, the
  rule's scope, and one implication that is new rather than a restatement.
- **Close (integrate-close).** `achieved` and `still_limits`, both required. "still_limits is a
  real limitation, not false modesty; no triumphant language."
- **Caveat as a slot.** The limit is a required scope field on models and recaps, placed where
  the reader would doubt, not only in a closing section.

## 6. Banned words and moves

Delete the word and keep the fact. If no fact remains, the sentence goes.

- **Oversell:** revolutionary, groundbreaking, breakthrough, game-changer, world-class,
  cutting-edge, state-of-the-art, seamless, paradigm shift. "State the claim at the strength
  the evidence supports."
- **Filler:** delve, in today's world, it's important to note, when it comes to, at the end of
  the day, needless to say, tapestry, testament to, in the realm of, ever-evolving, plethora,
  myriad, utilize, in conclusion, last but not least, first and foremost.
- **Announced explanations:** "in this section we will", "let's dive in", "as we can see",
  "let me explain". Explain the thing instead.
- **Empty connectors:** moreover, furthermore, additionally, in addition. Make the join carry
  the reason.
- **Assumed ease:** clearly, obviously, trivially. "Either show why or drop the word."
- **Hand-waved steps:** "it can be shown", "left to the reader", "left as an exercise". Show
  the step.
- **Vague quantifiers:** several, fairly, somewhat, various, a number of, a lot of, numerous,
  quite a few. Give the real amount.
- **Voice-level:** grand openers and importance claims, flattering or talking down to the
  reader, naming a thing before showing it, and triumphant endings.
- **House style, optional:** the source voice also bans em dashes and semicolons. Apply that
  only when the project adopts it.

## 7. Claim-evidence table

Build it before drafting. Keep it beside the draft and update it when a claim changes.

```markdown
| # | Claim as written | Grade | Evidence and locator | Checked by | Falsified by | Scope or caveat | Wording matches grade? |
|---|---|---|---|---|---|---|---|
| 1 | A commit is a snapshot with a pointer to the one before it. | Strong empirical | `git cat-file -p <commit>` shows the parent line and reused blob hashes | me, reproduced | a second commit whose unchanged files get new blob hashes | Git deduplicates unchanged files, so a snapshot is not a full copy on disk | yes |
| 2 | Capability tokens are hashed in the durable tables. | Proof (schema) | migration file and line where the hash columns are defined | me, read source | a durable table holding a raw token | plaintext persists in the outbox row until delivery | yes, after rewrite from "stored hashed" |
```

Every claim in the draft appears in the table. A row with an empty evidence cell is not
ready to send.

## 8. Pre-send checklist

- [ ] The spine is one sentence and a claim.
- [ ] Every headline could be false. No topic labels.
- [ ] Every claim is in the table with a grade and a locator.
- [ ] Verbs match the grade. No oversell words. No hedge on a proven result.
- [ ] Observed is separated from concluded, verified from reported, design from deployment.
- [ ] Partial results are reported as partial, with the count.
- [ ] Every number is the real amount and has a source. No vague quantifiers.
- [ ] Every figure is real, passes the cover-the-headline test, is cited with its figure or
      page number where it appears, is labelled on the part the claim is about, and its
      license permits this use.
- [ ] Every analogy states where it breaks.
- [ ] Caveats sit where the reader would doubt, not only at the end.
- [ ] Code runs as written. Outputs are real.
- [ ] Date-sensitive facts were checked on the day and the check date is stated.
- [ ] Claims in docs, comments, and UI copy match the implementation.
- [ ] The close states what was achieved and what still limits it. No triumphant ending.
- [ ] Nothing is invented. Every citation, quote, and number was traced to its source.

## Distilled from

- /home/hex/Slidi/slidi/pillar3_writing/VOICE.md (exact-strength rule, calibrated honesty,
  banned-pattern catalogue)
- /home/hex/Slidi/slidi/pillar4_templates/RULES.md (claim headlines, real cited figures,
  load-bearing test, figure preference order, emptiness contract)
- /home/hex/Slidi/slidi/pillar4_templates/AUDIT.md, AUDIT.GATES.md, BLUEPRINTS.md,
  DESIGN-NOTES.md (evidence slot roles, required limit and scope slots)
- /home/hex/Slidi/slidi/pillar4_templates/templates_v2/*.md (model-anchor, diagnose-repair,
  discriminate-variation, discriminate-shape-value, integrate-recap, integrate-close)
- /home/hex/Slidi/slidi/pillar1_manuscript/SCHEMA.md (spine, keep_sentence, supports_claim,
  caveats, gain)
- /home/hex/Slidi/slidi/DECISIONS.md (a citation line is not a reuse license, facts checked
  on the day)
- /home/hex/ai-bridge/inbox.md and outbox.md (verified versus reported, partial closure,
  documentation claims restated at true strength)
