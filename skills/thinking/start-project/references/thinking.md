# Ways of thinking, and the skills that go with them

## When stuck: change the question
In the radar project about ten filters were tried on the same data in one day, and all failed. The way out came each time from an assumption nobody had looked at: the height we stood at, the kind of wave, how much of the walk was used, which way the antenna was turned. Trying harder at the old question brought nothing.

Stuck means: two tries of the same kind failed; the number moves less than its own scatter; or you want to add one more special rule. Then write:

    META: stuck on <what>. I took for granted that <assumption>. New question: <question>. Cheapest test: <what, how long, what would prove me wrong>.

After two failures the next try must use different information: another sensor, another place, another source, a person who knows. A third filter on the same data doesn't count.

### Five kinds of lever
- Less work: cut computing, storage, steps.
- Other structure: say the problem in another form, split it where it is loosely tied.
- Less doubt: remove wrong explanations one by one.
- New places: look outside the designs you already know.
- Watch yourself: find the weak spot in your own reasoning.

### Twenty jumps
| Jump | Do this |
|---|---|
| Work backward | start at the goal, ask what must be true just before |
| Drop a limit | solve it without the limit, then put the limit back |
| Side problem | solve a neighbour that unlocks this one |
| Split loosely tied parts | solve each alone, join them later |
| Good enough | stop when the real need is met; which mark is tighter than anyone needs? |
| Stable steps | build stages that are useful alone |
| Change level | from parts to whole, from symptom to maker |
| Build the exception | make the one case where our rule must fail |
| Apply it to itself | check the checkers, plan the planning |
| Fix the loop | change what keeps producing the bad result |
| Move information | who decides without knowing something that somebody else knows? |
| Faster feedback | test on stored data first; shorten the wait before pushing harder |
| Right target | is the thing we score the thing the user needs? |
| Splitting test | run the test where two explanations predict different results |
| Extremes | empty, full, zero, huge |
| Units | does the formula even give the right unit? |
| Change the model | change its form, beyond its settings |
| Group the failures | do three odd failures have one cause? |
| Other framework | would another field describe this differently? |
| Wider border | what did we leave out that belongs to the system? |

## Twelve ways to walk through a group of items
Take items that share a cause, and write one line for each step:
1. Purpose: what does the user do with this answer? If nothing, why is it here?
2. What counts as good: the owner's mark
3. The one question these items share
4. The parts, and which part decides
5. The mechanism, step by step. No mechanism, no answer
6. The model or sum, with its limits
7. What must follow, with a number, before looking at the result
8. The one test that would show it
9. The evidence, and what would prove it wrong
10. Does it hold for a second case?
11. What else changes if it's true, and who must know?
12. Scenarios: night, rain, crowd, broken part, somebody in a hurry. Which breaks it?

## Which skill at which step
Skills were loaded about 204 times in the radar project. We never measured which of them helped, so this table is judgement. One or two at a time worked better than ten at once: load the one for the step you are on, use its way of thinking, go on. If a skill isn't installed, the step still stands.

| Step | Skill |
|---|---|
| Goal and unstated needs | `requirements-discovery`, `question-formulation` |
| What exists today, who pays | `problem-first`, `founder-competitors` |
| Research | `research-lookup`, `literature-review`, `deep-research` |
| Is it new? | `novelty-check` |
| Hard limits | `dream-builder` (three ways round), `levers` |
| The list of problems | `climb-and-branch`, `think-on-paper` |
| Knock-on effects | `systems-thinking` |
| Ideas from other fields | `polymath`, `far-connections` |
| Designing tests | `experimental-design` |
| Attack on the plan | `kill-argument`, `adversarial-truth-debate` |
| Big build with many outcomes | `unlazy` |
| Briefing helpers | `agent-commander` |
| Before saying done | `verification-before-completion`, `experiment-audit`, `claim-strength-writing` |
| Owner corrects one thing | `beyond-the-hint` |
| Regular look back | `step-back` |
| Code | `ponytail`, `test-driven-development` |
| Screens and figures | `taste`, `unslop-ui`, `visual-choice` |
| Talking to the owner | `eli5`, `humanizer` |

Before searching the web, search the project's own files. Many answers were found once and forgotten.
