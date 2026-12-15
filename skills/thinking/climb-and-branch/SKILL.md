---
name: climb-and-branch
description: Before answering, climb from the literal request to the goal it serves and the class it belongs to, pick the highest class that still gives concrete actions inside that goal, branch down to the sibling cases the user did not name, and keep only branches that change the deliverable or the user's decision. The literal answer comes first. Use for any request bigger than a factual lookup, especially when the user names one instance (one data structure, one chapter, one tool, one bug, one product) and the real need is the family; when the user says "think bigger", "bigger picture", "what am I missing", "you only did what I said", "if I say fruits I mean plants", "branch out"; and before writing a list, plan, recommendation, outline or audit.
---

# Climb and branch

A request names one instance, while the person usually needs the class it belongs to and the goal it serves. When Claude answers only the instance, the user has to come back and ask for each sibling case by hand. This skill climbs two short ladders, branches back down, and cuts the branches that would not change what gets delivered.

## Procedure

1. **Write the literal request, its minimal correct answer, and what already exists.** One line each in the scratchpad. Look at the existing instance before reasoning about it: open the file, run the code, measure the machine.
   Done when: you could deliver the literal answer alone and it would be correct, and you have one fact you observed yourself.

2. **Find the newest statement of the goal.** Read the user's latest words on the subject, then the most recently changed project files (`git status`, file dates). Where an older file disagrees, note the conflict and follow the newest statement.
   Done when: you can quote the goal and say where it is written, with any conflict listed.

3. **Climb the goal ladder.** Ask "what is this for?" and write each answer as the next rung, up to the goal from step 2. This is the d.school why-how ladder. Do not ask "why did this happen?"; that climbs Ohno's chain of causes, a tool for incidents.
   Done when: the top rung is the goal from step 2 and each rung explains the one below it.

4. **Climb the class ladder.** Replace one concrete word of the request with a wildcard (Victor) and name what the members share (Hayakawa: each rung keeps only shared features). Three to five rungs.
   Done when: each rung adds members and drops features; no rung is a synonym of another.

5. **Pick the height on the class ladder.** Test rungs from the top down. A rung passes when (a) you can name three or more branches the user would recognise, each tied to a file, measurement or source, and (b) most of those branches land inside the deliverable the goal ladder names. The height is the highest rung that passes. A rung true of nearly everything fails (Hayakawa's "wealth"; the d.school's "need to be healthy").
   Done when: one rung is chosen and the rung above it is shown failing (a) or (b).

6. **Branch down from the chosen rung.** Fill the wildcard with other values, using these prompts:
   - siblings: other members of the class;
   - around it: what uses it, feeds it, or is harmed by it (TRIZ super-system);
   - inside it: its parts (sub-system);
   - before and after: how it is made, changed, copied, retired (past and future windows).
   Make the branches differ in kind, because models tend to repeat one idea (Yasunaga et al.). Then ask: what relevant case fits none of these branches?
   Done when: the "fits none" question has been asked once and no two branches are one idea reworded.

7. **Prune.** For each branch ask: does it change what we deliver, or what the user will decide? Keep it if yes, and write the change next to it. Write one line naming the dropped branches and where they belong.
   Done when: every kept branch names its change and the dropped line exists.

8. **Ground each kept branch.** Point it at a file and section, a source with URL, a measurement, or write "lead to verify". Date any fact that goes stale (prices, versions, models).
   Done when: no kept branch lacks a pointer.

9. **Ask only if the goal splits.** If two readings lead to different deliverables and nothing you can read or measure settles it, ask one question with your recommended answer. Agents rarely ask unless told to (Vijayvargiya et al.). Put the question after the literal answer, and wait for the reply first only when the literal answer depends on it. If a file settles it, do not ask.
   Done when: the question is sent, or you can name what settled it.

10. **Deliver the literal answer first, then the additions.** The literal block stands alone. The additions follow under a short label, then the dropped line. Show the ladders only if they changed the answer, in one line ("I read this as X, because Y").
    Done when: a reader who stops after the first block still has the full literal answer.

## Worked example (book project, round 2 test run)

Request: "List the attacks on hash tables for Chapter 1."

- Step 1. Minimal answer, from `planning/07-book-architecture.md` (Chapter 1 entry): flooding a chained table, full-hash versus bucket-index collisions, one failed attack, two repairs (chain budget, secret seed). Observed: draft section 1.7 opens with Bro's history (`chapter-01/01-first-principles.md`, lines 1231-1240) and has no passage separating the two kinds of collision.
- Step 2. Newest goal: the user's definition from today (attacks are the data and the test, credited in small footnotes, no history narration) and 07 section 3, line 95 (changed today). Conflict: the 07 Chapter 1 entry still says "Crosby & Wallach (2003) as the historical case".
- Step 3. Goal ladder: this list; Chapter 1's job (a valid request can stop a service; name the missing assumption); the book's method (requirement, check, input that passes the check and breaks the requirement, repair).
- Step 4. Class ladder: hash tables; keyed lookup structures; structures whose cost depends on attacker-chosen input (`planning/05-theory-spine.md` section 4, rows D4, D5); checks that see less than the requirement needs (05 section 4 lemma).
- Step 5. The top rung has real branches (Heartbleed, request smuggling, Rowhammer), but they land in Chapters 6, 16 and 20, so it fails (b). Height: attacker-chosen cost.
- Step 6. "Before and after" (copying a table) gave the "fits none" case: Rust issue #36481 (opened 14 Sep 2016) shows that inserting one HashMap's entries into another in iteration order goes quadratic with no attacker, and an attacker who sees the order can force it. "Around it" gave each repair's own failure condition (05 section 7, moves M4 and M5).

Delivered (abridged):

> Each row: requirement / what the check sees / input that passes the check and breaks the requirement / repair.
> 1. Chained table, keys with equal full hashes. Chains stay short / each key is valid / n keys with one hash / chain budget.
> 2. Keys with different hashes and an equal bucket index (hash mod m). Same requirement and check / keys chosen modulo the table size / chain budget.
> 3. The same attempt against a table with a secret seed fails, because the attacker cannot compute which keys collide.
> 4. The seed fails when its effect is visible: by round-trip timing when the secret is small (Bar-Yosef and Wool 2007) or by iteration order (Rust #36481). Both are new to the plan: 05 section 3 cites DNS FLaRE here, a cache-timing paper with no hash seed.
> 5. The budget fails when set above the harm threshold, or when harm comes from many small operations (05 section 7, M4).
> Source notes: Crosby and Wallach 2003; Rust #36481. Later chapters: Bloom filters (13), regex and KeyTrap (11), cache identity (8), availability (14), treeified buckets (12).
> I read "for Chapter 1" as what the chapter needs to teach the method, so each row shows the check and the input that passes it.

## Failure modes and fixes

- **Climbing causes.** "Why did this happen?" climbs a fault chain. Fix: ask "what is this for?" for requests; keep five whys for incidents.
- **Too high.** The class is so wide that its branches belong to other deliverables or turn into slogans. Fix: step 5, condition (b).
- **Synonym rungs.** "Hash table" to "hash map" is not a climb. Fix: each rung adds members and drops features.
- **Following an old file.** A plan line written before the user's latest definition steers the answer. Fix: step 2.
- **Reasoning about a thing you have not looked at.** Fix: step 1, observe one fact first.
- **Burying the literal answer.** Fix: step 10 order; the literal block must stand alone.
- **One idea five times.** Fix: the distinctness check in step 6.
- **Branches from memory.** Plausible siblings the source does not contain. Fix: step 8 pointers.
- **Doing every branch.** Fix: step 7, and `scope-ceiling-first` when scope grows.
- **Ladder as ceremony.** Fix: show it only when it changed the answer.

## Stop rule

A small request runs the same steps in a few scratch lines; a purchase, a plan or a chapter gets them written out. Stop climbing when the next rung fails step 5. Stop branching when one full pass adds no branch that changes the deliverable or the decision. Skip the skill for plain lookups and one-line edits: Zheng et al. found abstraction gives nothing on questions like "who was US president in 2000?".

## Related skills

Unstated needs for each use step: `requirements-discovery`. Knock-on effects and loops: `systems-thinking`. One generating principle for teaching text: `conceptual-compression`. Routes around a hard limit: `dream-builder`. Prior art and ceiling: `scope-ceiling-first`. Long lists and line-by-line critique: `think-on-paper`.

## Sources (all checked 2026-11-15)

- [read] S. I. Hayakawa, *Language in Thought and Action* (1949 ed., with B. H. Pillard; the ladder follows Korzybski). Bessie-to-wealth ladder; "dead-level abstracting" stuck low or high. https://archive.org/details/in.ernet.dli.2015.30957
- [read] Bret Victor, "Up and Down the Ladder of Abstraction" (2011). Abstracting is a wildcard on one variable; step up for patterns, step down to explain them. http://worrydream.com/LadderOfAbstraction/
- [read] Stanford d.school, *Bootcamp Bootleg* (2010), "Why-How Laddering": why gives abstract needs, how gives specific ones; aim for needs that are meaningful and actionable. https://www.cs.kent.ac.uk/people/staff/saf/patterns/gallery/BootlegBootcamp.pdf
- [read] G. Pólya, *How to Solve It*, 2nd ed. (1957), generalization and the inventor's paradox: the more ambitious plan can be easier, if it rests on a vision of things beyond the present problem and not on pretension. Scanned copy, archive.org item polya-how-to-solve-it.
- [read] Toyota Global, "Ask 'why' five times about every matter" (Ohno), 2006; a causal chain. http://web.archive.org/web/2012/http://www.toyota-global.com/company/toyota_traditions/quality/mar_apr_2006.html
- [read] D. Mann, "System Operator Tutorial 1: 9-Windows On The World", TRIZ Journal (2001); Mann says the tool's origin is unclear. https://metodolog.ru/triz-journal/archives/2001/09/c/index.htm
- [read] Christensen Institute, "Jobs to Be Done Theory": a job is the progress a person tries to make in a circumstance. https://www.christenseninstitute.org/jobs-to-be-done/
- [read] Zheng et al., "Take a Step Back", ICLR 2024. PaLM-2L: MMLU Physics 66.4% to 73.2%; TimeQA 41.5% to 68.7% with retrieval; over 90% of remaining errors were in reasoning, few in the abstraction step. https://arxiv.org/abs/2310.06117
- [read] Yasunaga et al., "Large Language Models as Analogical Reasoners", ICLR 2024. Self-generated related problems must be told to be distinct; 3 to 5 worked best. https://arxiv.org/abs/2310.01714
- [read] Vijayvargiya et al., "Ambig-SWE", ICLR 2026 (arXiv v3, Feb 2026). Agents default to not asking; interaction lifted underspecified tasks by up to 74%. https://arxiv.org/abs/2502.13069
- [read] Bar-Yosef & Wool, "Remote Algorithmic Complexity Attacks against Randomized Hash Tables", SECRYPT 2007: seed found by RTT search for 13-14-bit secrets (used in the example). https://www.scitepress.org/Papers/2007/21181
- [read] Community skill ponomr/thinking-toolkit, `references/abstraction-laddering.md` and `issue-trees.md`: the cause-versus-purpose pitfall, the influence boundary, the "fits none" check. https://github.com/ponomr/thinking-toolkit (repo ships scripts; none run, no text copied).
