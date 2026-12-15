---
name: distill-frameworks
description: Distills a large collection of papers, case studies, incident reports or research notes into a small framework of rules. The rules explain the cases and help someone investigate a new one. Each rule is traced to its evidence, its exceptions are kept, and a transfer test shows whether it predicts held-out cases. Use it when the user wants a framework, theory, set of rules or "universal recipe" from many sources, asks what a body of cases has in common, or wants to know whether a set of rules transfers to new cases. The first use is the security book Data Structures Under Attack, and it works in any field.
---

# Distill frameworks

A summary condenses what the sources say. A distillation proposes rules that a reader can apply to a case outside the sources.

The search works like symbolic regression (Cranmer et al. 2020). Propose several explanations, keep the simplest one that still separates the cases correctly, and write it as an explicit rule that can be checked. State the rule in plain words. Add a formula, table or state diagram where it makes a prediction easier to check.

The framework leaves details out of its main text. The evidence records keep those details, with their original conditions, numbers and exceptions.

## Output
Write these files in the project's folder for the work, or in the scratchpad if there is none:
1. `framework.md`: the opening question, then the rules in reading order. Each rule has its conditions, a prediction, a counter-observation and evidence IDs.
2. `evidence.md` (use `.jsonl` for large sets): one record per finding.
3. `cases.md`: the case table and the contrast pairs.
4. `ledger.md`: what each rule leaves out, with each item classified.
5. `transfer.md`: the held-out predictions, the results, and the comparison with a plain summary.

## Workflow
Copy this checklist into your notes and tick it as you go.
- [ ] 1 Evidence records
- [ ] 2 Case table and contrast pairs
- [ ] 3 Competing rules
- [ ] 4 Ledger of what the rules leave out
- [ ] 5 Transfer test
- [ ] 6 Revise the framework and the writing together

### 1. Build the evidence records
Write one record per relevant finding:

| Field | Content |
|---|---|
| id | stable, such as E017 |
| locator | the source, plus a page, section, figure, table or code revision |
| observed | what the source measured or saw, with its conditions and numbers |
| authors_inferred | what the authors concluded from it |
| proposed | what you propose (left empty at this step) |
| same_as | IDs of other accounts of the same underlying event |
| disagrees_with | IDs, and the point of disagreement |

Keep what was observed separate from what was inferred. A blog post retelling a paper adds no new evidence, so link it with `same_as`. Each interpretation stays traceable to the passage it came from (Thomas & Harden 2008).

Done when: every record has a locator a reader can open, and duplicates are linked.

### 2. Compare cases before naming rules
For each case, write a row with:
- the context: the conditions that held;
- the steps: what happened, in order, and who did what;
- the outcome: what was observed;
- the evidence IDs.

This follows the context, mechanism and outcome configurations of realist review (Pawson et al. 2005).

Then build two kinds of contrast pairs:
- **Different look, same mechanism:** two cases from different systems or fields that may work the same way. Write down the steps they share.
- **Same look, different outcome:** two similar cases where one failed and one did not. Name the one detail that could explain the difference.

Include cases where the expected failure did not happen. They stop a rule from calling every design vulnerable.

Done when: there are at least as many contrast pairs as the rules you expect, and each "same look" pair names its deciding detail.

### 3. Propose competing rules
Write a rule card for each candidate:
- **Rule:** one plain sentence of the form "When C, mechanism M produces O."
- **Conditions:** each one that must hold.
- **Prediction:** an observable result, with units where possible.
- **Supporting cases:** their IDs.
- **Counter-observation:** what you would see if the rule were wrong.
- **Simpler rival:** the simplest explanation that might do as well, and the case that separates the two.

Keep the simplest rule that still gets every contrast pair right. Reject a rule that only restates the outcome, such as "limits fail when they are not enforced". Also reject a rule that fits only because you know the result. The test: would the rule have predicted the outcome from the context and steps alone?

If no case separates a rule from its rival, mark the pair "untested". Then write down the observation that would separate them, such as "a database that deletes receipts after one hour".

Done when: every rule has a counter-observation, and every rival is either kept or rejected because of a named case, or marked untested with its deciding observation.

### 4. Account for what the rules leave out
Link each rule to the evidence IDs it uses. Mark every other relevant record as one of:
- **local detail:** true, but it does not change the prediction;
- **unresolved disagreement;**
- **counterexample:** the rule predicts wrongly here;
- **unexplained:** the framework has no account of it yet.

Keep the locator, so a reader can recover the detail. A counterexample either narrows a rule's conditions or adds a rule. It never gets deleted.

Done when: every relevant record is accounted for.

### 5. Test whether the rules transfer
Follow `references/evaluation.md`. In short:
1. Before writing any rule, hold back whole case families (by system, vendor or field). Include at least one case where the expected failure did not occur.
2. For each held-out case, write the prediction from the context and steps alone, and save it before reading the outcome. Jansen et al. (2026) score predictions against later literature in the same spirit.
3. Give the same input to a plain summary or checklist of the sources. Score both on four counts:
   - the mechanism is named;
   - an observable result is predicted;
   - the conditions are respected;
   - a sound design is not called vulnerable.
4. If you already knew the held-out cases, label the exercise a reconstruction. It shows coherence and does not show prediction.

Done when: `transfer.md` holds the saved predictions, the results, both scores and the label.

### 6. Revise the framework and the writing together
When a case changes a rule, go back to the opening question and the outline, because drafting can change the goal (Flower & Hayes 1981). In `framework.md`, say what was different about the case and why it changes the explanation.

Keep several rules when the evidence shows several mechanisms. Put the final text in the order a reader needs to work through the idea:
1. the question;
2. the case that motivates the first rule;
3. the rule and its conditions;
4. the contrast that limits it;
5. the next rule.

Done when: the opening question matches what the rules answer, and every rule change is recorded with the case that caused it.

## Size
- **Under about 30 cases:** do every step by hand.
- **Hundreds or thousands of cases:** tag every record automatically as a first guess, and read in full only the contrast cases and the held-out set. Report what was sampled and how.
- **A check on the result:** a framework with more rules than contrast pairs is still a list of cases.

## Failure modes
- **Summarising.** The rules restate the sources and predict nothing new. Fix: every rule must make a prediction on a held-out case.
- **Hindsight rules.** Conditions are picked because the outcome is known. Fix: the test in step 3.
- **One rule for everything.** Fix: keep several rules when the contrast pairs call for them.
- **Losing the detail.** Fix: the ledger and the locators.
- **Calling a sound design vulnerable.** Fix: include cases where the failure did not happen, and score false alarms.
- **Reporting a reconstruction as a prediction.** Fix: the label in step 5.

## Files
- `references/evaluation.md`: the transfer test, the scoring rubric, and the comparison run with and without the skill.
- `references/worked-example.md`: a full run on forgetting in rate limiters and job queues.
- `references/sources.md`: the methods this skill draws on, what each one contributes, and its status.

Related skills: `question-formulation` for the opening question, `think-on-paper` for long candidate lists, `polymath` for contrast pairs across fields, and `ultimate-humanizer` for the final text.
