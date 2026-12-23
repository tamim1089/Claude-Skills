# Decide what it is before how it is built

Contents: pick what decides · twenty questions · by kind of project · what kind of thing · form follows the work · one model, many views · keep the intention · the cheapest valid answer · core and shells · promises to the person · who helps · documents that grow · tests for the design

An AI likes to start with the architecture and the tools, and quietly guesses everything above them. The result can look impressive and make no sense. So the guesses come out into the open first.

A design answer that only agrees and makes a list has decided nothing. Every line that matters needs a choice, the alternative you rejected, and what would change your mind.

## Pick what decides, leave the rest
This page is a menu. For each project:
1. Name the kind of project (table below). If it is a mix, take both rows.
2. Give each of the twenty questions one letter: D decides here, U take the usual answer, N doesn't apply. Say the N and U ones in one line, so the owner can object.
3. Work out the D ones, five to eight, in `DESIGN.md`. More than eight means you haven't chosen yet.
4. Turn every open D question into items on the problems page, with `(decides)` where it fits.
5. When a test or the owner changes an answer, go back to that question and check everything below it. The layers depend on each other in both directions: a limit found in question 11 can change question 5.

## Twenty questions, from the top down

| # | Layer | Question |
|---|---|---|
| 1 | Problem | What exactly makes it hard today? Did we watch somebody do it? |
| 2 | First principles | Which limits come from nature or law, and which only from how others built it? |
| 3 | What exists | Who does this already, and where do they fail? |
| 4 | Principles | Which three to five rules settle later arguments? |
| 5 | Identity | What kind of thing is it? |
| 6 | People | Who uses it, with what knowledge, equipment and patience? |
| 7 | Scenarios | What do they do with it, from start to finish, on a bad day too? |
| 8 | The field | Which objects and relations is this field made of, and what are they called? |
| 9 | Requirements | What must it do, in a form somebody can check? |
| 10 | Limits | Money, time, power, size, memory, rules, places |
| 11 | The core method | How is the central problem written down and solved? |
| 12 | Interaction | How does the person say what they want? |
| 13 | Order of information | How is it sorted, so that people find things? |
| 14 | Appearance | What is seen, where, and what first? |
| 15 | Structure | Which parts are there, and what may each know about the others? |
| 16 | Tools and materials | What fits the answers above? |
| 17 | Growth | How is something added later without breaking what is there? |
| 18 | Proof | How do we know that it's right (against known answers) and that it's the right thing (with real people and real cases)? |
| 19 | Upkeep | Who pays, builds, hosts and repairs it in two years? |
| 20 | Say | Who decides about changes, standards and contributions? |

## Which questions usually decide, by kind of project
A starting guess. Change it when the project says otherwise, and say why.

| Kind | Usually decide | Reality check that comes first |
|---|---|---|
| Software or tool | 1, 5, 7, 11, 12, 15, 18 | watch three people do the job the old way |
| Hardware, instrument | 2, 10, 11, 16, 18, 19 | one measurement with borrowed or household parts |
| Research, simulation | 2, 3, 8, 11, 18 | one case with a known answer |
| Company, product to sell | 1, 3, 6, 9, 19 | five talks with people who would pay |
| Course, workshop, talk, book | 1, 6, 7, 13, 18 | teach one piece to one real person |
| Website, content | 1, 6, 7, 13, 14 | show a rough page to somebody for ten seconds |
| Data, analysis, dashboard | 1, 7, 8, 9, 18 | answer the main question once by hand |
| Event, service, operation | 6, 7, 10, 19, 20 | walk through one full day on paper with somebody who did it |

No row fits? Answer all twenty in one line each, then choose.

## What kind of thing is it?
The word sets what people expect, and how much you promise to maintain.

| Word | Promise |
|---|---|
| Application | does a set of tasks |
| Toolkit, library | parts that others use in their own work |
| Framework | a frame that others fill |
| Engine | does the hard work underneath |
| Studio, workbench | a place where specialists make things |
| Notebook | thinking, sums and text together |
| Platform | others build on it, so you may not break it |
| Suite | several programs that fit together |
| Ecosystem | people, tools and add-ons that keep each other alive |
| Language | a formal way to say problems |
| Study, method, instrument, kit, course, service | outside software: a finding, a way of doing it, a device, parts to build, a path to learn, somebody does it for you |

Start with the smallest word that solves the problem. A platform or language comes later, when several real users need it. The parts may have different words: a studio on the outside, an engine inside. A working name stays a working name until somebody has checked who else uses it.

## Form follows the work
Look at what the person does most of the time and take the form that suits it. Watching: a feed or player. Writing: a page. Comparing numbers: a table. Things connected to each other: a graph. Things in space: a view of the space. Things in time: a timeline. Exploring with sums: a notebook. Keeping watch: a board with a few signals. Choosing between designs: a table beside pictures that change together.

If people do several of these, give them several views and don't press all work into one. Sort the main areas by the stages of their work, for example make, define, try, compare, explain, share. A menu sorted by your own list of features makes them learn your thinking.

Where it runs, which size it has and what it's made of follow from the work too: does it need to work offline, on a cheap laptop, with gloves, in class, in rain?

## One model, many views
Keep one true record. Drawings, tables, text, code and screens are views of it. A change in one shows in all.

Settle early:
- Which record is the true one?
- Which views may change it, and which only show it?
- What happens if two changes disagree? Example: a width is defined as "twice the shaft", and somebody drags the width. Does the shaft change, does the rule break, or do we ask?

This works outside software too: one parts list, one budget, one set of facts for the paper, the slides and the page.

## Keep the intention
Each time a wish is translated into steps, its reason is lost, and with the reason the chance to find a better way. "Compute this table" can only be done faster; "find the thinnest plate that bends less than 0.5 mm" can be solved in a different way.

- Write down what is wanted, the limits and how exact it must be. Leave the "how" open as long as you can.
- Hand the purpose down to helpers, files and programs along with the task.
- Make wrong things hard to say: units with each number, fixed words for states, a form that refuses an impossible entry. Force plus temperature should be refused at the door.
- Look for what different parts share underneath, and give that one common form. Design this common form first. Invent your own language, format or framework only when the existing ones have failed in a test.
- When you mix several ways of working, write down how they meet. Mixing without rules gives something nobody understands.

## The cheapest valid answer
Ask which quantity the person needs, how exact, and with what budget. Then look for the least work that gives it and can still be trusted. In this order:

1. Is it known already, or is there a formula or a simple rule?
2. Can the problem be made smaller: symmetry, fewer variables (combine them into ratios without units), a simpler model that is good enough?
3. Can one piece of work serve many questions? Example: for one point on a beam, one solve gives the bend for hundreds of loads by plain multiplication, as long as the beam stays the same.
4. Can effort go only where the answer depends on it? Find the inputs that matter, refine there.
5. After a change, can only the affected part be redone?
6. Can a cheap guess be made first and checked exactly?
7. Is less precision enough here, with the error known?
8. Only then: more machines.

For each shortcut write when it stops being valid. The `levers` skill has a longer list. Some problems stay expensive; say so.

## Core and shells
- The core (the facts, the model, the method) should outlive screens, vendors and fashions. Put the care there.
- Three levels: the core you make, the frame around it, and the ground it stands on (accounts, payments, hosting, standard parts). Borrow the ground unless you do it clearly better.
- Start with proven tools and replace a piece with your own when it has earned it.
- Let others add things without asking you, through one described door. The best sign: somebody brings a method you never thought of, and every part can use it.
- Same core for beginner and expert: simple controls for the first, full control for the second, both doing the same operation. Advanced things show up when they are needed. Count AI agents among the users.
- If it's free, make sure your costs don't grow with each user.

## Promises to the person
Choose those that fit and put them into `GOAL.md` as yes or no questions:
- Every number has its unit.
- Every result can be opened to show where it comes from: inputs, assumptions, method, error.
- Every shortcut says where it stops being true.
- Every run records its settings, so that somebody else gets the same result.
- Everything slow can be stopped. Every change can be undone.
- Changing one thing updates what depends on it.
- The work belongs to the person and opens without us.

## Aim for more than one kind of gain
Ask once: what new knowledge, what usable thing, and what learning could come out of this? Often a small addition gives a second gain. Say which is first.

"Free", "light", "in the browser" or "all in one" is seldom enough to make people switch, because somebody has it already. Find the one claim that is yours, write it as a question that can turn out false, and test it early.

## Fair tests of a design
- Pick one modest, real reference: this laptop, this room, this kind of person. A budget is measured there.
- Write budgets as targets until they are measured: "under 100 ms, target".
- Compare with rivals on the same problem, the same exactness and the same machine.
- Watch real people first. The hard part is often another one than you think: preparing, understanding the result, moving data.
- A throwaway trial is allowed when a design choice hangs on a number. Write down the question it answers, and delete it afterwards.

## Who helps, only when there is a question for them
Roles are hats. One AI can wear several; start a separate helper only as `team.md` says.

| Hat | Asks |
|---|---|
| Researcher | What is known, and where is it written? |
| Expert of the field | Which assumption would make an expert laugh? |
| Mathematician | Does the derivation hold, and where does the approximation end? |
| Keeper of the whole | Does this still fit the governing question? |
| Designer | What does the person try to do here? |
| Structure | Who may know what about whom? |
| Measurer | How fast, how much, on the reference? |
| Checker | Does it match a known answer, made independently? |
| Attacker | Which case breaks it? |
| Builder | Is the card filled in? Then build it |

The checker and the builder are never the same.

## Documents grow when they are needed
Start with the files in `plan`. When a section gets longer than a page or several people need it, give it its own file: users, terms of the field, requirements, method, structure, performance, checks against known answers, checks with real people, security, licences, decisions. Link it in `RESTART.md`. Hundreds of pages about things nobody has tested are a problem of their own.

The first thing to hand over is the design with its open questions. The long list of tasks comes out of it.

## Before you leave this step
- Can you say in one sentence what it is, for whom, and which question governs it?
- Does each deciding line have a rejected alternative and something that would change it?
- What did you guess without noticing? Name three guesses.
- If the strongest rival copied you tomorrow, what would be left?
- Could the smallest version answer the governing question once, for one real person?

Where it comes from: a design talk of the owner with another AI in December 2026, sorted, shortened and changed by us. The layers follow the idea of NASA's Systems Engineering Handbook, whose four design processes are expectations, requirements, breaking down and solution, done in loops (https://www.nasa.gov/reference/4-0-system-design-processes, seen as a search summary on 2026-12-23). "Form ever follows function" is from Louis Sullivan's essay of 1896 (https://en.wikiquote.org/wiki/Louis_Sullivan, same). The table by kind of project is our own judgement and untested.
