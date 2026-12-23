# Honest results

## Before the test
- Write the pass mark, the count (which cases, which parts) and the end line, with the clock time.
- Three groups of cases: some to build on, some to choose settings on, and the sealed ones. A case somebody has looked at is no exam any more.
- Add a control that must fail: empty input, shuffled data, the thing taken out. If it passes too, the test proves nothing.
- Try the scoring on a known right and a known wrong answer first.
- Say in advance how many sealed cases must pass. "2 of 3" was ours; 1 of 3 came, and we said failed.

## Reading a result
- A surprising success is a bug until shown otherwise. Look at the picture or the raw rows, case by case, before you repeat a score.
- Compare only scores with the same count, the same rule and the same cases.
- Look at what the test did: did the change arrive, was it the right shape, the right place? We once "settled" an outside corner with a test of another corner.
- Change a setting by almost nothing. If the result jumps, the scorer is fragile.
- Run it twice. If two equal runs differ, that difference is the smallest effect you can claim.
- Blaming the tool comes last, after you printed what is at the test spot. When a tool is really wrong, note the date of the repair and never mix results from before and after.
- Work out every deciding number a second way.

## Saying it
| Word | Allowed when |
|---|---|
| measured | we or a named source measured it in the real world |
| simulated | a model produced it; say on how many cases |
| calculated | a sum; say with what it leaves out |
| solved | the answer stands and somebody else checked it |
| works | it passed its mark on cases nobody had seen |
| done | every part asked for is there; name each part that isn't |

Never say "it works" for one case, "impossible" before three ways round failed, or "nobody has done it" after one search. Report on every part of the goal, also on those without progress. In the radar project the owner heard about one part only for a week, and rightly complained.

A wrong number that reached the owner is corrected in the next message, in one sentence: what was said, what is true, how it was noticed. Check the correction as hard as the number: one of ours was itself wrong.

## Mistakes that cost us days
| Mistake | Rule |
|---|---|
| Almost two weeks of simulation and no real measurement | step 5: the first real test has a date |
| More filters on the same data | the stuck rule |
| "Solved" because a plan existed | solved needs a result, a source or the owner's words |
| One case reported as success | always write how many cases |
| Settings chosen while looking at the exam | sealed cases |
| Scores with different counts compared | same count or no comparison |
| Ticks checked by the mind that wrote them | blind check by somebody else |
| "By the owner's order" for my own reading; 23 ticks had to come off | quote their words or leave the question open |
| Simulator had hidden limits: dropped, doubled or too strong echoes | test the tool on cases with a known answer before using it |
| Two processes in one folder | one folder each |
| A refused step not told; a paid machine stood idle | tell it in the same message, write it in `RESTART.md` |
| Scripts in the scratch folder, lost at a restart | keep them in the project |
| Laptop asleep or empty, rented run lost | check power, hold both locks, fetch at once |
| Counting ticks | report the deciding items first |
| Too many skills and helpers at once | one or two for the step you are on |
