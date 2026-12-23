# The problems page

A list of everything that is unknown, on one web page, where each line shows its honest state. The owner opens it at any time and sees what is solved, what waits and what they must decide. The AIs work from the same list, so nothing is done twice or forgotten.

## How we made the first one
1. The owner asked for a list of every big problem with all its parts, "hundreds of items each problem", before two AIs debated the project.
2. We wrote 11 big problems, split into 115 parts, and those into 2,330 items. Each got a fixed number such as P2.3.18, so any AI could point to a line.
3. A small server on the laptop showed the list as a page with a search box, folded parts, and filters for solved items and questions for the owner. The page read its answers from files every ten seconds, so a tick showed up without a reload.
4. The parts were shared out, 160 to 190 items for each helper. Every helper wrote one row per item: number, status, answer, source. A script refused rows without a source, rows that were too short, and the same sentence used twice.
5. A second helper checked the rows. Later the checks became blind: the checker saw only the question, the present words and the source, without the author or any earlier verdict.
6. One script moved all rows to the page. Another set the ticks.

What happened with the ticks: an early random test of 40 ticked rows failed 22 of them. In the full check about 3 in 10 old ticks fell. After every tick was checked again on its present words 949 stood, and it grew to 1,082 of 2,330 before the pause. The rest was labelled: 711 need a test, 490 need something real, 46 need the owner.

## What was good, and what this version does better
Good: we saw everything we didn't know, each question had an owner, and nobody could hide a hole.

| Trouble then | Now |
|---|---|
| All 2,330 items had the same weight, so easy ones were answered first | `(decides)` marks the few that can end or save the project, with their own filter and count |
| The count became the goal | the page shows what is unconfirmed next to what is ticked; report the deciding items first |
| Ticks stayed when the words were changed | a changed answer loses its tick by itself |
| Ticks were set by hand | no command sets a tick; it follows from another checker's RIGHT |
| Old verdicts beat newer ones, because files were sorted by name | one record in the order things happened; each checker's last word counts |
| A checker could wave rows through | a sheet can hold one planted error; calling it RIGHT voids the sheet |
| "By the owner's order" for an AI's own reading | the words must be found in something the owner wrote |
| Five scripts and three data files | one script, `kit.py`, and one record, `events.jsonl` |

A tick means "this answer was checked". It doesn't mean that the product works. Say so when you quote the count.

## Make the list
**First the big problems, 6 to 12.** Each is a question whose answer changes the project. Start with the questions marked D in `DESIGN.md`. More starting points, take what fits:
1. Is it possible at all? Is the information, material or demand there?
2. What gets in the way or fools us?
3. What do we use, where, and how?
4. The core result, part by part: one big problem for each thing the owner asked for
5. What we may know beforehand, and what would be cheating
6. Where our model, data or test differs from reality
7. Help from outside: other tools, fields, people
8. Proof: what the marks mean, how a score can lie, what a hostile expert asks
9. The person who uses it: situations, seconds that count, what must be on the screen, how it can do harm
10. Law, safety, privacy, money, rivals
11. How we work: machines, saving, how an AI goes wrong here

Under each: `**Question:**` one line, `**Today:**` what is known now, with "measured", "simulated" or "nobody knows".

**Then the parts, 5 to 12 each.** Ways in: by place, by time, by component, by person, by failure, by kind of test. Give every big problem a part "why earlier tries failed" and a part "tests that settle it".

**Then the items, 5 to 20 each.** One thing per line, concrete enough that somebody could answer it. "Walls behind a tiled bathroom" works; "wall issues" doesn't. To find what's missing, walk through: normal case, extremes, wrong use, night and rain, first use and hundredth use, half broken, ten times bigger, a year later, somebody who wants to cheat. Then ask: which real case fits nowhere?

Stop when two passes in a row add nothing that would change a decision. Don't pad: a line that nobody would act on is noise. For a large list write one big problem at a time into the file, so nothing is lost.

**Then mark `(decides)`.** Test: if this turns out badly, does the project stop or change course? Five to ten in all.

    python3 plan/kit.py number        numbers new lines; old numbers stay
    python3 plan/kit.py serve         run it in the background, it prints the address
    python3 plan/kit.py count

The page shows only on this computer. Give the owner the printed address. New lines may be added at any time; run `number` again.

## Answer items without filler
Many items hang on one fact. For each part find the three to six facts that settle most of it: look them up, calculate them or test them. Then write each item its own line. Sort into three piles:
- **Settle now:** the answer is in a file we have, a source you open, or a sum.
- **One test, one thing changed:** say what you expect and what would end the idea before it runs. Pick the test that settles the most items.
- **Not from the desk:** `real` with the cheapest measurement, or `owner` with a question and your recommended answer.

Row: `P2.3.18 | test | what is known, with number, unit and "simulated" or "measured" | source`

| Status | Means |
|---|---|
| solved | a result, a sum, an opened source or the owner's words stand behind it |
| ruled out | doesn't work or isn't allowed, with the number or the words; one failed try isn't enough |
| test | a sum or a run can settle it |
| real | only the real world can settle it |
| owner | only the owner can decide |

An item that names a danger is solved when we know how big it is and what we do about it. An item that names an idea is solved when we know whether it works.

    python3 plan/kit.py answer <name> rows.txt

Solved and ruled out need a link, an existing file, or `owner: "their words"` as source. Everything refused is printed with the reason; fix it and send it again.

## Check blind, then it ticks
    python3 plan/kit.py deal <checker> 40       writes a sheet without the author's name
    python3 plan/kit.py verdict <checker> their_file.txt

The checker opens the source, reruns it or does the sum, and writes RIGHT, WRONG, TOO STRONG, NOT ANSWERED or CAN'T TELL with what they did. Take a checker with a fresh context, best of all another AI model. The one who wrote an answer can't check it; giving yourself a second name to get round that makes the page worthless.

If you work alone without helpers, leave answers at "waiting for a check" and say so. Let one fresh reader check the deciding items; that is where a wrong answer costs most.

Faults that slipped through, look for them on purpose: the right title on the wrong test; one case reported as "it works"; a plan called a solution; two scores with different counts compared; an old result from before a repair; a source that doesn't contain the claim; words wider than the number.

    python3 plan/kit.py list disputed     what a checker rejected
    python3 plan/kit.py list owner        questions to bring to the owner, a few at a time

Files: `PROBLEMS.md` is the list, `events.jsonl` every answer and verdict in order, `chat.jsonl` the chat, `checks/` the sheets. All plain text; commit them.
