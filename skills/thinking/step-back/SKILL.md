---
name: step-back
description: Stop the task at set moments and reread the whole record (the user's messages, plan files, git log and status, memory, earlier reviews), compare what was promised with what was delivered against the user's goal in their own words, and find drift, repeated mistakes, missed connections and the next three moves. Writes a short review file and tells the user only what changes the plan. Use at the start of a session that continues earlier work, after a big deliverable, when the user repeats a request or sounds frustrated, before a commit or final report, at each phase boundary of a long task, and when work goes in circles; also when the user says "step back", "big picture", "look at everything we did", "where are we", "what did we miss".
---

# Step back

During a task Claude looks at the next step only. Promises made three requests ago fall out of view, the user's goal drifts toward what is easy to finish, and the same mistake comes back in a new form. This skill stops the work at fixed points, reads the record from outside Claude's memory, and turns what it finds into changed files and a ranked next move.

## When to run it, and why

| trigger | reason |
|---|---|
| a session that continues earlier work | Claude's picture of the project is stale, and a stale picture decides what gets noticed (Boyd: orientation shapes observation) |
| after a big deliverable | the end of a phase is the planned stopping point (FM 7-0 K-18); students who shut the book here miss the instructive part (Pólya) |
| the user repeats a request or is frustrated | a repeat is evidence that something was missed; surprise is the signal to reflect (Schön) |
| before a commit or final report | the last cheap moment to catch a promise not kept |
| each phase boundary of a long task | stopping points are planned at the end of each critical phase (FM 7-0 K-18) |
| the same fix, search or edit a second time | step repetition is the most common multi-agent failure mode in MAST (15.7%) |

Do not run it more often than this. Mid-step on a small task it only stalls the work.

## Procedure

1. **Read the record.** In this order: the user's messages this session; `git log --oneline -20` and `git status`; the plan index (for this book, `Book/Final/dsa-book/planning/README.md`); the memory directory (`MEMORY.md` and each file it links); `.remember/` files if present; files changed today, including other agents' output (`find <repo> ~/.claude/skills -name '*.md' -newermt "$(date +%F)"`); the last step-back review, open items first.
   Done when: the review file lists each source read, with its mtime or commit.
2. **Write the goal in the user's words.** Quote the latest definition and note its date. If the record holds only a paraphrase, use the closest one, label it "paraphrase", and ask that the user's exact words be saved to memory next time they state the goal. Say which plan files still follow an older definition.
   Done when: the goal is a dated quote, or a dated paraphrase marked as such.
3. **Promised against delivered.** List every user ask and every promise Claude made ("next", "pending", "awaiting approval", "I will"). For each, give the evidence: a path, a commit, a memory file, or "none found" with the search you ran.
   Done when: every row has evidence or "none found" (FM 7-0 K-6: what was supposed to happen, what did happen; GTD: review past items for open actions). The file keeps only the gaps; delivered items become one count.
4. **Name the cause of each gap in the process.** Judge each decision by what was known then (Kerth's Prime Directive). The cause is a missing step: an unread file, an unasked question, an unchecked claim, an approval not recorded.
   Done when: each gap has one cause that names a step.
5. **Find repeated mistakes.** Compare this session's corrections and findings with the feedback memories and earlier reviews. Two instances of one kind make a repeat. Each repeat must end in a change: a rule in a memory file, a check, a skill edit, or a question to the user.
   Done when: each repeat has its two instances cited and one concrete change, or is marked "change under way" with where.
6. **Find missed connections.** For each recent finding, ask which plan file, open decision or other work it should change (Pólya: can you use the result for some other problem?). Grep the plan to see if the link exists.
   Done when: each recent finding is shown linked (file and line) or listed as missing.
7. **Rank the next three moves** by value to the user's goal, then by cost. Each move is one action with a done test. Mark moves that need the user's decision.
   Done when: three moves, ranked, each with a done test.
8. **Write and report.** Re-run `git status` and recheck mtimes; if the record changed, update the affected rows. Save the review to the scratchpad (at most about 40 lines). Tell the user only what changes the plan, in this order: decisions only they can make, gaps that change priorities, the three moves. If nothing changes the plan, say so in one line.
   Done when: the message to the user holds nothing they already know, and decisions come first.

## Output file

```
# Step-back review, <date>, trigger: <which>
Read: <sources with dates or commits>
Goal (user's words, date): "<quote>"
Delivered: <count>, with evidence in the table of step 3 (not repeated here)
Promised, not delivered: <item -> evidence of absence -> cause>
Repeated mistakes: <kind: instance 1, instance 2 -> change>
Missed connections: <finding -> where it should land>
Next three moves: 1. <action; done test; needs user?> 2. ... 3. ...
```

## Worked example (2026-11-15, this project, round 1 run)

Trigger: a big deliverable (planning/10) and a repeated user complaint. Read: HEAD `4e822c7`, `git status` (06, 07, 09, README modified; planning/10 untracked), planning README, three memory files, `.remember/`.
- Goal: memory holds only a paraphrase of the user's definition (one method: need, check, search, fix; attacks as footnoted data), so it was marked "paraphrase".
- 13 asks: 9 delivered. Gaps: the Chapter 1 pilot (ask 8; `chapter-01` unchanged since 2d061ae); no saved file for the "massive checklist" (ask 2) or the undergraduate answer (ask 6); the uncommitted plan edits.
- Cause found: the Chapter 1 fixes were parked as "await user go-ahead" (`.remember/archive.md`), but README says "Fixing errors in the existing drafts is welcome at any time".
- Repeat: a case put in the wrong chapter twice (Dirty Pipe in v12/v13, 01 line 122; Heartbleed called "Chapter 2" today while 07 line 212 says Chapter 6). Change: a deep-case field in `tools/architecture.json`.
- Missed connection: X27 is "closest formal prior art for the theory spine" (09 line 178), but a grep of 05 and 06 finds no citation of it in either.
- Moves: 1. fix Chapter 1's three load-bearing claims (06 §7 step 1); 2. create `planning/decisions.md`, get approval, commit and push (needs user); 3. add the deep-case field and an audit check.

## Failure modes

- **Status report that praises progress.** Fix: every line is a gap, a cause, a repeat, a connection or a move, and cites a record.
- **Review from memory.** Models rarely fix their own reasoning without outside feedback (Huang et al.). Fix: step 1 reads files; every finding cites one.
- **Too long.** Fix: about 40 lines; details stay in the file.
- **Too often.** Fix: triggers only.
- **Self-blame or apology.** Fix: the cause is a missing step, and the fix changes that step.
- **Lesson noted, nothing changed.** Fix: step 5 requires a changed file, check or question.
- **Trusting a summary of the history.** Fix: check each summary item against a file or commit.
- See `goal-truth` for holding the goal in the owner's words and `unlazy` for gates; this skill feeds the mistakes ledger in `proactive-defaults` step 11.

## Stop rule

Run one review per trigger, and stop when the seven sections are filled with evidence. Run again only when a new trigger fires.

## Sources (checked 2026-11-15)

- [read] US Army FM 7-0, Training, 14 Jun 2021, App. K (K-2, K-6, K-18). https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN35076-FM_7-0-000-WEB-1.pdf
- [read] Pólya, G., How to Solve It (1945), "Looking back" and Part I §13; archive.org full text. https://archive.org/details/how-to-solve-it-a-new-aspect-of-mathematical-method-george-polya
- [read] Kerth, N., Retrospective Prime Directive and four key questions, retrospectives.com via Wayback (23 Oct and 5 Nov 2017). https://web.archive.org/web/20171023082929/http://retrospectives.com:80/pages/retroPrimeDirective.html
- [read] Boyd, J., The Essence of Winning and Losing (1996), ed. Richards & Spinney 2012. https://slightlyeastofnew.com/wp-content/uploads/2010/03/essence_of_winning_losing.pdf
- [abstract] Schön, D., The Reflective Practitioner (1983), pp. 68, 165, via M. K. Smith, infed.org (Wayback 14 Jan 2020). https://web.archive.org/web/20200114093926/http://infed.org/mobi/donald-schon-learning-reflection-change/
- [read] David Allen Company, GTD Weekly Review checklist. https://gettingthingsdone.com/wp-content/uploads/2014/10/Weekly_Review_Checklist.pdf
- [read] Shinn, N. et al., Reflexion, NeurIPS 2023: stored verbal reflections; limits (false-positive tests, local minima). https://arxiv.org/abs/2303.11366
- [read] Huang, J. et al., Large Language Models Cannot Self-Correct Reasoning Yet, ICLR 2024. https://arxiv.org/abs/2310.01798
- [read] Cemri, M. et al., Why Do Multi-Agent LLM Systems Fail?, NeurIPS 2025 D&B (step repetition 15.7%). https://arxiv.org/abs/2503.13657
