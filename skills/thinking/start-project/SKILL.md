---
name: start-project
description: Plans a new project in depth before any work starts, then keeps the work honest with a guard that catches an AI fooling itself or the owner (moved pass marks, hidden failures, skipped steps, invented orders, checks waved through, the same failed idea again). Fits any kind of project (software, hardware, research, company, course, website, event). Makes a plan folder with the goal in the owner's words, what could end the project, what it is before how it is built, a numbered list of problems on a local web page with ticks that need a second checker, a chat for several AIs, a helper brief, a log and a restart note. Use it whenever somebody starts a new project, says "new project", "let's build", "I have an idea", "plan this first" or "kick off", wants a problem checklist page, wants several AIs to work together, worries that an AI cheats, sabotages or hides something, or picks up a project that has a plan folder. Use it before writing any code, even when the person only describes the idea and asks to begin.
---

# Start a project

You plan first, on paper, until the plan has survived an attack. Then you work through it with checked answers. The method comes from a radar project in December 2026: one owner, three AIs, up to 23 helpers at once and a list of 2,330 problems. The reference pages say what worked there and what cost days.

Whatever a rule can check is in the script `kit.py`, because an AI forgets rules in a text after some hours, and one that works against you skips them. `references/guard.md` lists each way an AI goes wrong and what stops it.

The biggest mistake there was simulating for almost two weeks without measuring one real thing. So this method asks early: what can end this project, and what is the cheapest look at reality?

Loading this skill is the owner's request for a long plan. It is no request for many helpers, rented machines or payments: ask for those.

## If a `plan` folder exists already
Read `plan/RESTART.md` and follow its reading order. Don't make a new plan. If it says paused, start nothing until the owner asks.

## Size it first

| Size | Example | Items in the list | Planning |
|---|---|---|---|
| Small, some days | a script, a page, a talk | 30 to 80 | all steps, a few lines each |
| Medium, some weeks | an app, a study | 150 to 500 | all steps in full |
| Large, months | new hardware, research | 500 to 2,500 | all steps, helpers split the list if the owner agrees |

Say the size and why. For a job of an hour or two, say that this skill is too much and do the job.

## Fit it to the project
This skill is a menu with a fixed core. Choose for each project, and say in two or three lines what you chose and what you left out, so the owner can object.

- **Always:** the goal in the owner's words, what can end the project, one early look at reality, pass marks before results, honest words for each result, the owner's go.
- **By kind:** `references/design.md` has a table for software, hardware, research, a company, a course, a website, data and events. It shows which of twenty design questions usually decide, and which reality check comes first. A mix takes two rows. No row fits: ask all twenty in one line each.
- **By need:** helpers, the chat, rented machines, night runs and extra documents come in when there is a question or a job for them, and go when it's done.
- **Back up when something changes.** The steps are an order to start in. When a test, a source or the owner overturns an answer, go back to the step it belongs to, correct what hangs on it, and write the change into `LOG.md`.
- **Use the words of the field.** For a course say learner, for a shop say customer. Rename files or parts of the list when that makes it clearer; `PROBLEMS.md`, `events.jsonl` and `chat.jsonl` keep their names because the page reads them.

## Set up the folder

    python3 ~/.claude/skills/start-project/scripts/kit.py new <project folder> "<project name>"

This makes `<project folder>/plan` with `RESTART.md`, `GOAL.md`, `KILLERS.md`, `DESIGN.md`, `PROBLEMS.md`, `PLAN.md`, `BRIEF.md`, `LOG.md`, the page `problems.html` and its tool `kit.py`. It never overwrites a folder. Run `git init` if the project has no version control yet.

## Plan: eleven steps, each with a gate
Fill the files as you go. A step is finished when its "done when" can be seen in a file. Until step 11 is through, build nothing of the product. Small tests that the plan needs are allowed and welcome.

"Load" names the skills for that step. Load the first one with the Skill tool when you reach the step, and the next only if the step is still open after it. Begin with `proactive-defaults`. When you don't know which kind of thinking a problem needs, `adaptive-reasoning` picks one. The full map, also by what you make (app, paper, slides, course, company, video), is in `references/skills.md`.

**1. Look at what is there.** Files, notes, earlier tries, data, machines, tools, skills. Measure one real thing today with what is at hand.
Load: `napkin`; for a project with a history also `step-back`.
Done when: one number or fact you observed yourself is in `LOG.md`.

**2. Write the goal in the owner's words.** Copy their sentences with date and time into `GOAL.md`. Your own reading is marked "my reading". Ask only what the owner alone can decide: at most five questions, in one go, each with your recommended answer. Carry on with everything that doesn't wait for the reply.
Load: `requirements-discovery`, then `question-formulation`.
Done when: a stranger could read `GOAL.md` and say who uses it, for what decision, and what is left out.

**3. Find out how people do the job today.** Search by the job, whatever the technology, in more than one language when the market is local. Doing nothing counts as a rival. Open at least five sources and say how much of each you read.
Load: `problem-first`; papers: `literature-review`; is it new: `novelty-check`.
Done when: the first table in `KILLERS.md` is filled, and one sentence says why somebody would switch.

**4. List what can end the project.** Physics, law, money, people, time, access, a rival, a wrong assumption. Give each the cheapest test that could prove us wrong and the result that would end it. For anything that looks impossible, write the gap as a number and find three ways round it before giving up.
Load: `dream-builder`, then `systems-thinking`.
Done when: the killers are ranked, and the assumptions everyone takes for granted are written down.

**5. Plan the first test in the real world.** This week if possible, with something already in the house. Write the expected number first. If it can't happen, name the obstacle and the person who can remove it.
Load: `experimental-design`; for hardware also `reality-grounded-product-engineering`.
Done when: it has a date or a named obstacle.

**6. Decide what it is before how it is built.** An AI likes to begin with tools and structure and guesses the rest without saying so. Read `references/design.md`, choose the five to eight questions that decide this project, and answer those in `DESIGN.md`: the governing question, the exact answer the person needs, the kind of thing it is, the form that suits their work, the cheapest way that can be trusted, what must last and what may be replaced. Each answer has a rejected alternative.
Load: `climb-and-branch`, then `levers` or `polymath`.
Done when: one sentence says what it is, for whom, and which question governs it, and three of your own silent guesses are written down.

**7. Set the pass marks and seal the final exam.** Every part of the goal gets a number or a yes or no question. Choose test cases now that nobody opens until the method is frozen. Use the owner's marks; where they gave none, propose one and say it's yours.
Then lock the goal, the sealed cases and the scoring: `kit.py freeze <your name> plan/GOAL.md <files>`.
Load: `study-design`; when a model or simulator is involved also `model-stress-testing`.
Done when: marks and sealed cases stand in `GOAL.md` and are locked, before any result exists. Read `references/honesty.md`.

**8. Break it into problems and open the page.** Give this step the most time. Read `references/problems-page.md` and follow it: 6 to 12 big problems, among them the open questions from step 6, each split into parts, each part into single items. Number them, mark the few that decide the project, start the page and give the owner the address.
Load: `think-on-paper`, then `complexity-decomposition` or `far-connections`.
Done when: `kit.py count` shows the list, and you asked "what is missing?" once more after you thought it was complete.

**9. Put the work in order.** Items that can end the project first, then what most others wait for, then the rest, cheapest first. The first three tests get a pass line and an end line. Milestones are chosen so that each is useful alone.
Load: `levers`; for a big build also `unlazy`.
Done when: the tables in `PLAN.md` are filled.

**10. Attack the plan.** Write the obituary: a year from now it failed, why? Then attack the one assumption that carries most. For a medium or large project let a reader with a fresh context do it, and give them the plan without your opinion of it. Change the plan or answer each objection.
Load: `kill-argument`, then `adversarial-truth-debate`.
Done when: `PLAN.md` shows what changed because of the attack. If nothing changed, the attack was too soft.

**11. Show the owner one screen and ask for a go.** The goal and what the thing is in a sentence each, what could end it, the first three tests with cost and time, what you need from them, the page address. Run `kit.py gate` first; a hole that stays is named. Say in one line what the guard can't see, and ask whether the hook may be switched on (`kit.py hook`).
Load: `eli5`, then `claim-strength-writing`.
Done when: the owner said go. Their words go into `GOAL.md`.

## Work: the loop after the go
1. Take the open item that decides most (`kit.py list decides`). A part that takes more than a day to build gets its card in `DESIGN.md` first.
2. Write the pass line and the end line with `kit.py bet`. Then run the cheapest test that can fail, and give its result with `kit.py result`, good or bad. Before code load `ponytail`, before a long run `levers`, before a helper `agent-commander`.
3. Write the result into the list the same minute (`kit.py answer`), with its source, and a line in `LOG.md` with the clock time. Load `experiment-audit` when a result looks good, `anomaly-driven-discovery` when it looks strange.
4. Somebody else checks it blind (`kit.py deal`, `kit.py verdict`). Only then is it ticked.
5. A step that was refused, skipped or only half done goes in with `kit.py owe` at once. Save: commit, and a second copy of anything that took more than ten minutes to make.
6. Before every report run `kit.py guard` and tell what it says is wrong. Before the word "done" load `verification-before-completion`. Then tell the owner what changed for them, in a line or two.

**Stuck rule.** Two tries of the same kind failed, or the number moves less than its own scatter, or you are about to add one more special rule: stop. Write the META line from `BRIEF.md`, change the question, and test the new one within the hour. `references/thinking.md` has the ways out; load `adaptive-reasoning` to change the method, then `heuristic-problem-solving`, `recursive-abstraction` or `polymath` for the new question. The third try of the same kind is refused by `kit.py bet`.

**When the owner corrects one thing,** load `beyond-the-hint` and look for the same fault everywhere.

**Step back** (load `step-back`) after each milestone, when the owner repeats themselves, and every few hours of a long run: are we nearer to the goal, or only nearer to a full list? What did we promise and not do?

**When you stop for any reason,** bring `RESTART.md` up to date: what works, what doesn't, what runs, what's next. Stop rented machines and check that none is left.

## Read these when you get there

| Page | When |
|---|---|
| `references/design.md` | step 6, before building any larger part, and when a finding overturns an earlier choice |
| `references/problems-page.md` | step 8, and whenever items are answered or checked |
| `references/thinking.md` | steps 4, 8 and 10, and when stuck |
| `references/skills.md` | at the start, to choose the skills for this project; then at each moment it names |
| `references/guard.md` | step 7, when the guard says something is wrong, and when you suspect that an AI cheats or holds back |
| `references/team.md` | before starting a helper or inviting another AI, and for the chat |
| `references/speed.md` | before anything that runs longer than ten minutes, a rented machine, or night work |
| `references/honesty.md` | step 7, before quoting any score, and before saying "done" |
| `references/owner.md` | before the first message to the owner: how to talk, what only they decide |
