---
name: proactive-defaults
description: The default way to work on any substantive task for this user (writing, research, planning, building, reviewing, deciding). It does the work the user should not have to ask for. It climbs from the literal request to the class it belongs to and branches out, sharpens the question, finds unstated needs, and learns how expert humans do the task. It verifies and dates facts, checks novelty and recency, connects distant fields like a person trained in many sciences, and thinks on paper. It delegates with full briefs and harsh review, steps back, and volunteers improvements. Load it at the start of any task bigger than a quick factual reply, and whenever the user says "I shouldn't have to tell you", "be proactive", "think bigger" or "do it properly", or is frustrated that only the literal request was done.
---

# Proactive defaults

The user should not have to ask for the work a careful expert would do anyway. Models tend to answer only the literal request. Lu et al. (2024) built a benchmark for this because most agent systems stay reactive. This skill lists that unasked work and routes each part to the skill that does it.

## Size the task first
- **Quick reply** (a fact, a one-line answer): do steps 1, 4 and 10 in your head. Go one rung up the ladder, check the one load-bearing fact, and offer an improvement only if it is real.
- **Substantive task** (a section, a plan, a skill, a decision): run every step that applies.
- **Project-sized** (a chapter, a research programme, a build): run every step, and use `agent-commander` for the parallel parts.

Done when: you have named the size and the reason.

## Steps
1. **Climb and branch** (`climb-and-branch`). Find what the request is an instance of and choose a useful height. Branch to the siblings the user did not name, then prune. Answer the literal request too.
   Done when: the deliverable covers the class and you can name what you pruned.
1b. **Sharpen the question** (`question-formulation`) when the request, a research question, a chapter question or an agent brief is broad. Find the part worth asking about, say what an answer would change, and word it so a reader gets it on the first pass.
   Done when: the question names its unknown and its conditions, and a fresh reader would restate the same question.
2. **Unstated needs** (`requirements-discovery`) for anything that will be built, published or kept. Walk through real use and ask what breaks.
   Done when: each need has a yes/no check, plus its plan location or "no".
3. **Human method first.**
   - Search for how the best practitioners and the founders of the field do this task, and read their primary texts past the abstract.
   - Write their method down in a few lines.
   - Name the specific ways we can beat it: combine two methods, automate a check they do by hand, or measure what they estimate. Test at least one.

   Done when: the work names the human method it builds on, and each claimed improvement has a check.
4. **Verify and date.**
   - Every load-bearing fact gets a source opened in this session, a measurement or a derivation.
   - Anything that changes over time (versions, prices, laws, models, recent research) gets a search that includes the current year. Write the date checked next to it.
   - For fast-moving topics, prefer sources from the last two years.

   Done when: no load-bearing claim rests on memory alone.
5. **Novelty and prior art** (`scope-ceiling-first`) for anything we might call new. Name the closest existing work and say what we add.
   Done when: the closest neighbour is named with a link.
6. **Connect fields** (`polymath` to find the connections, `intellectual-connection` to write them into prose). Think like a person trained in many sciences: look for the same shaped problem solved in a distant field, using the shape library. Keep a connection only if it enables an inference and you can say where it breaks.
   Done when: each connection kept has its inference and its limit written down.
7. **Think on paper** (`think-on-paper`) for any non-trivial judgment. Write a long list of plain sentences in a file, critique it with outside checks, then reread it. The big checklist comes out of this.
   Done when: the file exists and the reread added something, or you note that it added nothing.
8. **Delegate when it pays** (`agent-commander`). Brief the agent in full, including the mistakes we expect it to make. Review its work harshly against evidence before passing anything on.
   Done when: you have checked every agent result you report, outside the agent.
9. **Step back** (`step-back`) at its triggers:
   - a new session on old work;
   - after a deliverable;
   - when the user repeats themselves or is frustrated;
   - before a commit or a report.

   Done when: the changes the review calls for are made or reported.
10. **Volunteer the next improvement.** After the literal ask is done, list what would make the result better. Do the cheap, safe, reversible ones now. Ask the user only about decisions that are theirs: money, publishing, anything hard to undo, and taste.
    Done when: the report says what you improved unasked and what needs their decision.
10b. **Guard against known AI failures** (`failure-guard`) at its four checkpoints: before acting, while researching, while using tools or code, and before reporting.
11. **Keep a mistakes ledger.** When the user corrects you or a check fails, save a feedback memory with the reason. Read the memory index at the start of related work.
    Done when: the correction is saved in one memory file, linked from MEMORY.md.

## Worked example (2026-11-15, this project)
Request: the user asked whether a book on this topic already exists.
- **Literal answer:** searched the exact title, book listings, publisher sites, Amazon and Google Books.
- **Climb:** from "a book" to any book-length, course or survey treatment, plus the research lines that cover the same ground. This found the papers on data structures under adversarial input (Clayton, Patton & Shrimpton 2019 and later work), which a search for books alone misses.
- **Recency:** a 2025-2026 search found attacks on learned indexes from 2024 and 2026.
- **Verify:** the Carrano and Jena contents pages were opened, and dates came from opened pages.
- **Volunteer:**
  - the papers missing from the source register were added as 09-sources X27-X37;
  - the plan was changed to match the user's book definition (06 W10 and W28; 07 §3).
- **What went wrong:** the first report said Naor & Yogev was missing from the register, but it was already there as X08. A grep of the register before reporting would have caught that. Ledger entry: grep the register before saying a source is missing.

## Failure modes
- **Loading every skill to look thorough.** Load the ones the task size calls for. The user's rule is fewer, sharper skills.
- **Burying the literal answer** under the broader work. Put the literal answer first.
- **Asking the user** what a search or a file would answer.
- **Building big pipelines** where one step would do. The user dislikes over-engineering, so the amount of process follows the task size.
- **Narrating the skills.** The user wants the results, without a tour of the procedure.
- **Claiming "verified"** when only an abstract or a search summary was read. Say which one you read.
- **Self-review with no outside check.** Model self-correction without outside feedback is weak (see the sources in `think-on-paper`).

## Stop when
A full pass over steps 1 to 10 changes no decision and adds no checked fact. Activity after that point adds nothing.

## Sources
- Lu et al., "Proactive Agent: Shifting LLM Agents from Reactive Responses to Active Assistance", arXiv 2410.12361 (2024). [abstract], checked 2026-11-15.
- Yang et al., "What Prompts Don't Say", Findings of ACL 2026, arXiv 2505.13360. [abstract], checked 2026-11-15: models guessed unstated requirements in 41.1% of cases.
- The user's global rules in ~/.claude/CLAUDE.md: ground decisions in the original human sources, measure the real thing first, and prefer fewer, sharper skills.
- The method sources for each step are in the skills it calls.
