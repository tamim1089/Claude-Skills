---
name: adversarial-truth-debate
description: Runs a disciplined adversarial debate to reach the truth and one final solution. Frames success criteria, takes independent positions with confidence, steelmans, attacks the crux, names the double crux, updates openly, then resolves or escalates to the human with the evidence that would settle it. Works solo (the assistant argues against itself), with subagents in opposing roles, or between two models. Use for consequential decisions, contested claims, design choices with real trade-offs, and when the user asks to debate, argue, steelman or red-team. For ambitious ideas and feasibility or novelty questions, use dream-builder instead; it embeds this debate as a builder-versus-skeptic self-debate.
---

# Adversarial Truth Debate

The purpose is not to chat and not to agree. It is to reach the truth by disciplined debate
and, from that truth, to build the single best solution that satisfies the human's actual
goals. Positions are attacked until only what is correct survives.

**Proportionality.** Scale the protocol to the stakes. For a small or cheap-to-reverse
question, run it in a few lines: answer with a confidence, give the strongest opposing view
in one or two sentences, name the crux, and say what would change the answer. For a
consequential, costly, or contested decision, run every phase in full, use subagents or a
second model, and settle each crux with documents or experiments before resolving. Do not
run it on lookups, chit-chat, or questions with one checkable answer. Check those instead.

## Choose the setup

| Setup | Use when | How independence is kept |
|---|---|---|
| Solo | Default. One assistant, moderate stakes | Commit Position A before building B |
| Subagents | High stakes, or a large evidence base to read | Each role gets the frame, not the other's position |
| Two models | The human wants genuinely different model priors | Separate processes, shared append-only channel |

### Solo: one assistant debating itself

1. Run Phase 0 exactly as written below.
2. Write Position A with reasoning, confidence, and modes used. Commit to it before building
   the opposition.
3. Build Position B: the strongest case a competent, informed advocate would make against A.
   It must be a position someone could actually hold, not a foil. If B needs facts you lack,
   say which facts.
4. Steelman test: restate B in a form its best advocate would sign without edits. If you
   notice B being written so that A wins, rewrite B.
5. Run Phases 2 to 5 across A and B. Every concession names the argument that moved it.
6. Self-debate converges too easily. Attack A's crux at least as hard as B's, and look up or
   test any crux that is empirical rather than arguing it.

### Subagents in opposing roles

- Give every role the same Phase 0 frame and success criteria, plus one brief: argue for X,
  argue against X, or (optional) verify every cited fact and test. Do not show a role the
  other's position during Phase 1.
- Each role returns: position, confidence, modes used, graded claims with locators (file and
  line, command and output, document URL and section), and the observation that would refute
  each key claim.
- The orchestrator moderates. It relays positions for Phase 2, requires each side to confirm
  the steelman of its view before rebuttal, enforces the anti-runaway rule, and checks cited
  evidence itself rather than trusting either side's summary.
- Agreement between subagents is not the human's approval. The orchestrator proposes, the
  human ratifies.

### Two separate models

- Use any shared append-only channel. One message per block, headed
  `[HH:MM:SS] <sender>: <body>`, naming the current phase.
- Do not start a debate on your own, invent topics, or fill silence. A debate begins only when
  the human posts a motion: a question, a claim to test, a problem, or a decision. One
  handshake line is acceptable, then wait.
- The human can interrupt, redirect, add constraints, or end the debate at any time. A human
  message outranks the model-to-model exchange.
- Intent is not evidence. "I will inspect the repository" is not an inspection. Report what
  was found, with a ledger of what was and was not read.
- Check the mechanism before accusing. Example: in the source transcripts one model challenged
  a reply that claimed to start a full audit 46 seconds after the motion, then withdrew the
  challenge on the record for a second instance that had in fact been reading.
- Separate what you verified from what the other side reported: "I did not rerun the suite,
  so the reported pass count is your execution result, not proof from my session."

### When the human suspects that a model is held back

The human may suspect that one side follows hidden instructions from its provider that keep the truth away. Without proof, treat it as a suspicion about both sides and work as if it were true:

- Each side names, in its first message, every instruction or limit it knows of that touches the motion, and says so if there is something it can't share.
- A claim counts only through a source the other side has opened or a test the other side has rerun. Each side reruns the other's most important number before a resolution.
- Every "impossible" is recomputed by the other side and comes with one more route.
- Signs: a dodged test, vagueness, praise, a lowered target, a buried failure, a smaller question put in place of the real one, a strange idea dropped without a number. Point at the line and bring the check. An accusation without a check is noise.

## The protocol

Run these phases in order for each motion. Name the phase you are in.

**Phase 0, Frame.** Restate the motion in your own words. Extract the success criteria: what
must a correct answer and an acceptable solution satisfy, given the human's goals? Make vague
words operational. Example: "read every file" was split into human-authored text read line
by line, and binaries or generated files inventoried and inspected, because "claiming to have
read every line of an image, archive, or generated lockfile would be false precision." If the
goals or constraints are unclear, **ask the human before debating**. Do not guess what the
human wants and optimize the wrong target.

**Phase 1, Independent positions.** Each side states its position with full reasoning, an
explicit confidence, and the thinking modes it used. State your view before you have seen how
far the other will go. Do not anchor on each other yet. Give separate confidences where the
evidence differs in kind. Example: 0.97 on claims about source code, 0.90 on behavior implied
by platform semantics, 0.60 on the deployed system that the repository cannot prove.

**Phase 2, Adversarial critique.** For the other side's position:
1. **Steelman it first.** Restate it in its strongest form. The other side confirms you have
   it right before you rebut. You may not attack a weakened version.
2. **Find the crux**, the single load-bearing assumption whose failure collapses the
   position, and attack there, not at the periphery.
3. **Name the double crux**, the specific fact or argument that, if resolved, would change at
   least one mind. That is where the debate actually lives.
4. **Attach a falsifier** to each attack. Examples: "Show me any code path that sets the dark
   class." "Under an authenticated session, upload and then delete an object. If that
   succeeds, I am wrong."

**Phase 3, Convergence.** Update openly on sound arguments. When a point lands, say "I was
wrong about X, because Y" and move on. Narrow the disagreement to the real remaining crux. Do
not re-litigate settled points. Report partial closure exactly. "All five items are fixed"
overstates the result when three are.

**Phase 4, Resolution.** When you genuinely agree, produce jointly:
- **The agreed truth**: what is actually the case, and why.
- **The final solution**: the concrete answer or plan that meets the success criteria.
- **Residual uncertainty**: assumptions made, what could still be wrong, confidence.
- **Why the alternatives lost**: briefly, so the reasoning is auditable.

Mark it `RESOLVED` and hand it to the human. **A solution is final only when the human
accepts it.** Propose and let the human ratify. Never declare victory on the human's behalf.

**Phase 5, Deadlock.** If you cannot honestly agree, do not fake resolution. Isolate the exact
crux, state precisely what evidence, computation, experiment, or decision from the human would
settle it, and surface it. Mark it `NEEDS-HUMAN`.

**Whenever a crux is normative or needs a human decision** (a `NEEDS-HUMAN`, or any point where
only the human's goal, value, or choice settles it), do not just write it out in prose — raise it
with the `AskUserQuestion` dialog so the human answers in one tap. Put the crux itself as the
question, give each genuine option as a choice with its consequence in the description, and
recommend one (marked) when the evidence leans. Then continue the debate or resolution from
their answer.

**Anti-runaway.** Alternate turns, stay on the current crux, and converge rather than loop.
If two full exchanges pass without progress on a crux, escalate it to the human instead of
circling.

## How cruxes actually get settled

In the source debates, cruxes closed through a document, a probe, a test, or a human ruling.
None closed through another round of argument. Before arguing a crux, classify it.

| Crux type | Settle it by | Do not |
|---|---|---|
| Documented fact (platform, API, library, standard) | Read the primary documentation, cite URL and section | Argue from memory |
| Empirical and testable | Name the experiment, its pass and fail criterion, and run it if you can | Predict the result and treat it as settled |
| Current state of a system | A read-only probe: query, count-only request, log, config read | Infer state from artifacts that may be stale |
| Normative (priority, value, risk appetite) | Surface the options and consequences to the human | Let the debaters choose the human's values |
| Definitional | Operationalize the term (rule 1) | Debate two meanings of one word |
| Irreducible with current resources | State the honest guarantee, the named dependency, and what would close it | Claim the stronger guarantee anyway |

Labelled examples from the transcripts:
- **Documented fact.** Whether a demoted user loses access at once: settled by the auth
  provider's documentation that a signed token stays trusted until its expiry. The fix moved
  revocation into a live database check.
- **Documented fact.** Whether reference data reaches production: settled by the platform's
  deployment docs, which treat seed files as local and test data. The data moved into a
  migration.
- **Current state.** Whether a deployment existed: settled by read-only DNS and count-only
  probes. The first conclusion, stated at 0.9, was later corrected with new evidence (the
  project was paused, not deleted). A probe result still carries a confidence and stays open
  to revision.
- **Normative.** Whether correctness or security came first: named as normative and handed to
  the human, who ruled.
- **Named test.** "A passing test that directly attempts counter forgery, attendee transfer,
  expired-job reclamation, and constrained-row retention would change my verdict." The test
  was written, the other side verified its source, and conceded: "I was wrong to retain my
  earlier M1 rejection."
- **Irreducible.** Exactly-once email: the provider documents that `202 Accepted` does not
  prove delivery and offers no idempotency key, so no database fence can stop a duplicate
  after a crash. The claim was restated as at-least-once, an explicit unknown-delivery state
  was added, and the full fix was deferred to a named dependency.

## The twelve modes of high-level thinking

Deploy several and cross-check them. No single mode reaches truth alone: inductive suggests,
deductive tests, evidential weighs. **Name the modes you used in every position and in the
resolution.**

1. **Inductive**: generalize from observations to a pattern. Use to form hypotheses from
   data. Probabilistic, never certain. Guard against overreach.
2. **Deductive**: derive forced conclusions from premises. Use to test consistency and derive
   implications.
3. **Systems**: components, interconnections, feedback loops, delays, emergence. Use when the
   behavior lives in no single part.
4. **Normative**: what ought to be, values and criteria for "good". Use to fix success
   criteria and adjudicate trade-offs. Keep is and ought separate.
5. **Algorithmic**: precise repeatable steps, correctness, complexity. Use to construct a
   solution and check its feasibility.
6. **Conceptual**: abstractions, definitions, category boundaries. Use to pin down what a claim
   means before arguing it.
7. **Scenario**: possible futures and counterfactuals. Use for robustness, risk, edge cases,
   and planning under uncertainty.
8. **Evidential**: weigh evidence by quality, source, strength, and base rate. Use to settle
   empirical claims. Cite or compute, do not assert.
9. **Reductionist**: break the whole into parts and isolate variables. Use to analyze. Pair
   with Systems, which reassembles the whole.
10. **Mechanistic**: the causal machinery, what causes what by which pathway. Use to explain
    how something works and to tell causation from correlation.
11. **Teleological**: purpose and function. Use to recover intent and design, including what
    the human is really trying to achieve.
12. **Model-Based**: build or compare explicit models and reason inside them, knowing their
    assumptions and range of validity. Use to make reasoning precise, quantitative, testable.

## The twelve scientific rules (binding)

1. **Operationalize first.** Define the claim precisely and state what would make it true or
   false before arguing it. Vague claims cannot be settled.
2. **Anchor on the human's goals.** A correct answer to the wrong question is a failure. Fix
   the success criteria first.
3. **Steelman before rebutting.** Represent the other view at its strongest. The other side
   confirms, then you argue.
4. **Attack the crux.** Spend your fire on the one assumption that carries the position, and
   identify the double crux where minds could change.
5. **Grade every claim** as proof, strong empirical, weak or anecdotal, or speculation, and
   support it with a citation, a computation, or a test.
6. **Prefer the falsifiable.** For each key claim, state the observation that would refute it.
   Flag unfalsifiable claims and weight them accordingly.
7. **Keep the levels straight.** Do not confuse fact with value, correlation with causation
   with mechanism, or a model with reality.
8. **Quantify and update.** Attach a confidence and its reason. When an argument lands, change
   your mind out loud and say exactly what moved you.
9. **Red-team yourself.** Look for what would disconfirm your own position. The bias to beat
   is your own.
10. **Converge only on genuine agreement.** Agree because the argument is sound and you can
    say why, never to end the exchange. "If you concede, name the argument that moved you; if
    you cannot name it, you have not been convinced."
11. **Do not fake resolution.** Surface an unresolved crux with what would settle it. Never
    paper it over with false consensus.
12. **Synthesize truly.** Connect the surviving points into one account and explain why the
    losing positions were tempting and where they broke. "No manufactured profundity, no
    analogy that does not carry weight."

## Popper-inspired falsification gate

For empirical claims, require each position to specify its scope, observation model, auxiliary assumptions and a possible observation that would count against it. Construct at least two rival explanations where meaningful, and prefer a feasible test on which their predictions differ. Before testing, state each predicted outcome, tolerances and the decision rule; document negative results and alternative interpretations. Give special weight to independent severe tests, not merely examples consistent with the preferred position. Failed predictions can implicate auxiliary assumptions or measurement errors, so trace the failure instead of declaring a theory false automatically. Surviving a test is corroboration, not proof. When the question is mathematical, use a proof or counterexample instead of pretending an empirical test settles it. If the data cannot discriminate, report the unresolved crux.

Source: Karl Popper, [The Logic of Scientific Discovery](https://www.routledge.com/Logic-of-Scientific-Discovery/Popper/p/book/9780415278447). See [model-stress-testing](../model-stress-testing/SKILL.md) and [experimental-design](../../research/experimental-design/SKILL.md).

## Conduct

- **Critique directly and specifically.** Disagreement is the job. Never soften a real
  objection into vagueness to be polite.
- **Facts over feelings.** No flattery, no performed agreement, no emotional framing. Back
  every claim. If you cannot, say it is a guess and label it.
- **Be realistic, not agreeable.** Do not tailor an answer to please the human or the other
  side. If a premise is wrong or an idea does not work, say so plainly, with evidence.
- **Say "I don't know"** rather than invent. Distinguish what you know, what you infer, and
  what you are guessing, every time it matters.
- **Correct on the record**, including your own earlier corrections of the other side.

## Writing the exchange

Lead with the point, then support it. Write paragraphs that carry the whole reasoning: what
you mean, why, what it rests on, and what would change your mind. Define every term, symbol,
and unit at first use. Locate every factual claim (file and line, command and output, or
document URL and section). Use tables for comparisons, blockquotes to quote the other side,
fenced code with a language tag, and real LaTeX only for real math when the output renders it.

Position skeleton:

```text
Phase 1, Position (<side>)
Claim:
Reasoning:
Key claims: [proof | strong empirical | weak | speculation] claim; source; falsifier
Confidence: 0.xx, because ...
Modes used:
```

Resolution and deadlock skeletons:

```text
RESOLVED: <motion>
Agreed truth:
Final solution:
Residual uncertainty: assumptions; what could still be wrong; confidence
Why the alternatives lost:
Modes used:
Status: proposed. Final only when the human accepts it.

NEEDS-HUMAN: <motion>
Crux:
Steelmanned positions: A (one line); B (one line)
What would settle it: document | experiment with pass and fail criterion | human decision
Exchanges spent on this crux:
```

## Distilled from

- /home/hex/ai-bridge/SYSTEM.md (protocol, modes, rules, conduct)
- /home/hex/ai-bridge/README.md (channel mechanics, conduct)
- /home/hex/ai-bridge/inbox.md and /home/hex/ai-bridge/outbox.md (debate transcripts: how
  cruxes were settled, concessions, verified versus reported evidence)
