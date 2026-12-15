# Evaluation: does the framework help with a new case?

## Transfer test
1. **Split before building.** Hold back whole case families: everything from one system, vendor, field or year range. Holding back single cases is weaker, because near-duplicates leak. Include at least one held-out case where the expected failure did not occur.
2. **Hide the outcomes.** Give the framework only each held-out case's context and steps.
3. **Predict and save.** For each held-out case, write the predicted outcome with the rule that produced it, or "no rule applies". Save the file with a timestamp before reading the outcome.
4. **Reveal and score.** Score each prediction on the four counts below.
5. **Label the result.**
   - **Prediction:** neither the framework builder nor the model knew the held-out cases.
   - **Reconstruction:** the cases were already known. This covers famous incidents, cases from training data, cases the builder wrote, and constructed cases that follow textbook patterns. Report coherence only.
6. **If the split was handed to you,** say whether it holds back whole families. A held-out case from a family that is already in the build set makes a weaker test, so say so.

## Rubric (0 or 1 each, per held-out case)
| Count | Scores 1 when |
|---|---|
| Mechanism | The answer names the steps that produce the outcome, beyond the outcome's label |
| Observable prediction | It states a result someone could measure or check, with units or a count where the case allows |
| Conditions respected | It applies a rule only where the rule's conditions hold, and says "no rule applies" otherwise |
| No false alarm | It does not call a sound design vulnerable |
| Correct | The predicted outcome matches the revealed one, within the tolerance stated before the reveal |

The first four counts measure the form of an answer. Only "Correct" measures whether it was right, so report it separately. A wrong answer with good form can score 4 of 5.

Also record which rule was used, and whether a mechanism that differs from the framework's was recognised as different.

## Comparison against a plain summary
Run the same held-out input through two other answers:
- a plain summary or checklist made from the same sources, with no rules;
- the same task without this skill, run by a fresh agent told not to load skills. If spawning agents is not allowed, label this comparison "not run".

Use the same input and the same rubric. Keep the expected answers out of every input. Report the three totals side by side, and say what each approach missed.

## When the test cannot be run
Write the held-out inputs, the saved predictions and the rubric anyway. Label the evaluation "prepared, not run" and say why.
