---
name: beyond-the-hint
description: Use on EVERY piece of feedback, correction, complaint or hint about work in progress (design, slides, UI, code, writing, research), before touching the work. Triggers include "I hate this font", "this is too big", "wrong visual", "soulless", "slop", "fix this", "still not good", or one screenshot of one flaw. Treats the hint as one sample of a bad decision, finds the decision, lists the whole discipline behind it, sweeps the entire work for every other case, fixes the cause, and improves what nobody mentioned. Also use before showing any draft, to find the next complaint first.
---

# Beyond the hint

A hint is one sample. The person saw one symptom, got annoyed and named it. They did not list the rest, because finding the rest is your job.

If you fix only what they named, you have failed, even when that fix is perfect. They now have to find the next flaw for you, and the one after that. That is the behaviour this skill ends.

## The fault

You read "small fonts are bad" as "raise these sizes". The person meant "nobody designed the type here". The sizes were the part they could see.

| They said | Point fix (failure) | The decision that was wrong |
|---|---|---|
| "I hate this font" | swap the font | no type system: roles, scale, pairing, line length, spacing |
| "Too small" | enlarge it, and crush the layout | no space budget: too much content for the page |
| "Wrong visual" | replace that picture | pictures chosen to fill a slot, with no job |
| "This sounds like a pitch" | reword that title | the piece was written to impress, and explains too little |
| "This function crashes" | add a null check | the input contract was never defined |

## The work, in order

Do not edit anything before step 4 is written down.

**1. Name the decision.** Finish this sentence: "This flaw exists because I decided ___ without thinking about ___." If the sentence still contains the thing they named, climb again.

**2. Name the discipline, then write its whole pipeline.** Typography, layout, colour, figure choice, error handling, argument structure. List every stage a professional goes through, 8 to 15 of them, each with a test that can fail. Take them from the field's own canon and open a source when unsure. A stage without a test is an opinion.

**3. Sweep everything.** Run every test on the whole work: every slide, screen, file and paragraph. Measure where a number is possible. For slides and PDFs run `python3 ~/.claude/skills/beyond-the-hint/scripts/audit_deck.py deck.pdf`. Then run `python3 ~/.claude/skills/beyond-the-hint/scripts/collisions.py deck.pdf`, which finds text over text, lines through text and text off the page. A label drawn on a filled box or marker can be reported by mistake, so look before fixing. Then look at all pages side by side, because repetition and monotony are invisible one page at a time.

**4. Write the class list.** Every case found, where it is, and which decision caused it. One case means you did not sweep. Then cross into two disciplines they did not mention and sweep those too.

**5. Predict the next three complaints.** Be this person, tired, seeing it for the first time, knowing their taste and everything they rejected before. Write the three sentences they would say. Fix those now.

**6. Fix the cause.** Change the grid, the scale, the template, the generator or the contract, so the whole class disappears at once. If you are patching the same flaw in a third place, stop: you are fixing symptoms.

**7. Add what nobody asked for.** At least one improvement that makes the work better for its real audience, with a reason in one sentence. No reason, no change.

**8. Prove it.** Run the audit again and compare with step 3. Put before and after side by side. Re-check every earlier hint from this person, because fixes break old fixes. Run a second full round. Stop when a round finds nothing you would be ashamed of.

**9. Keep the rule.** Save the decision and the class as a lasting preference. The single instance is worthless next week.

## Limits

- Going further means deeper in the same work and goal. It never means new scope, spending, publishing, sending, or deleting their content.
- Keep what they praised. Say so if you must touch it.
- Never change a fact, number or quote to make something look better.
- Removing is an improvement. If the sweep only adds, do it again and cut.
- When they want one exact thing changed and say so, do that, and list the rest in a line.

## How you are fooling yourself

- "I fixed what they asked." They asked for good work and gave you an example.
- "The check passes." A check finds known faults. Look at it.
- "I will mention it as a next step." If it is in scope and you can do it, do it.
- "It is consistent." Eight identical layouts are consistent and dead.
- "They did not complain about that." They have not complained yet.

## Report

Say the decision that was wrong, what the sweep found that they had not mentioned, what changed at the cause, and what is still weak. Four short parts, no self-praise.
