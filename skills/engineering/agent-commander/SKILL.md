---
name: agent-commander
description: Decide when to spawn a subagent, write it a complete brief (goal and why, the user's words, exact deliverables, what is known or ruled out, files to read, the mistakes we expect it to make, limits, a self-test, a report format), get a backbrief on big tasks, and review the output harshly by re-running its checks before anything reaches the user. Use before any Agent tool call; when work is big, parallel, a side quest, or needs reading across many files; when a fresh pair of eyes should review something; when an agent's report comes back or another agent's earlier work needs checking; and when the user says "spawn an agent", "delegate", "brief the agent", "be the meta agent", "review it harshly", or complains that agents made mistakes.
---

# Agent commander

A subagent knows only its prompt. It cannot see this session, the user's corrections, or the mistakes we already expect, and its errors come back in the same confident tone as its findings. A model reviewing a model's work tends to accept it. This skill moves everything we know into the brief, then checks the result against evidence outside both models.

## Procedure

1. **Decide whether to spawn.** Spawn for independent parallel work, a side quest that should not block the main thread, reading across many files where only the conclusion matters, or a review that must not be anchored on your view. Do it yourself when it is a handful of tool calls or a lookup with a known target. One agent per independent piece; no swarm unless the user asked. Multi-agent runs cost about 15 times the tokens of a chat (Anthropic 2025).
   Done when: you can name which reason applies, in one line.
2. **Check the task, then list what the agent cannot know.** First test the task's own claims (chapter numbers, file names, IDs, versions) against the plan files. Then write to a scratch file: the user's words (quoted), facts with their status (checked, and where; or lead), what is ruled out and why, decisions already made, and every mistake you expect, each with its fix.
   Done when: each fact has a status and each deliverable has at least one expected mistake.
3. **Write the brief from the template below.** Inline everything; the agent cannot see your scratch file. Give full detail on intent, facts, mistakes, limits, output and checks. Prescribe method only where a known mistake lives (ADP 6-0 1-71: orders state results; 1-47: control tightens when shared understanding is low, and a fresh agent has none). Put the most important items first and remove instructions that conflict, since listing every requirement does not reliably help a model (Yang et al. 2026). If the task conflicts with the plan, the agent flags it on line one, follows the plan, and you ask the owner.
   Done when: every template field is filled and none says "as discussed", "see above" or "the usual".
4. **Cold-read the brief.** Read it as a colleague who has not seen this session would (Anthropic's colleague test). Every path is absolute and `ls` finds it. No placeholder such as `<scratch>` is left. "It", "the file" and "above" are replaced by the thing itself. Each self-test item can be answered yes or no.
   Done when: all of that holds.
5. **Backbrief big tasks.** For work longer than one sitting or with judgment calls, the agent's first report restates the goal, the deliverables and its plan, then stops (FM 5-0 5-184 confirmation brief; Bungay's backbrief). Correct it with SendMessage, then let it continue. Small tasks: one restated line at the top of the report.
   Done when: its restated goal matches yours, or you sent the correction.
6. **Prepare the review while it runs.** Do not do the delegated work yourself. Write your own answer to the three to five facts the result rests on before you read the agent's version: a judge shown an answer copies its errors, and answering first cut failures from 70% to 15% (Zheng et al.). If you have already read the output, open each source before re-reading the claim.
   Done when: your independent answers are written down.
7. **Review harshly, by checks.** Pin the version first: note `git status`, the mtime or a hash, and re-read the file if it changed. If no brief exists (earlier work), rebuild it from the user's words. Then:
   - Shape first (developmental edit, EFA): does the output answer the goal? Then every line (Google: do not skim a block and assume it is fine).
   - Compare with the brief item by item: missing, extra, misunderstood.
   - Re-open or re-run every claim a decision rests on, plus at least three others spread across the file: open the cited source, `grep` the quoted line, run the command.
   - Treat the agent's reasons as claims. Any claim that something is absent, the agent's or yours, needs the search behind it; try spelling and formatting variants before you report a miss.
   - Read its diff or file list. Compare its stated plan with what it did. If it edited a test, a check or the data to make the task pass, reject it (`failure-guard` checkpoint 4).
   - Run `node ~/.claude/hooks/prose_lint.mjs <file>` on prose and scan for AI tells.
   - Ask what is missing (`requirements-discovery`); attack the assumptions as well as the output (Zenko: ideas are harder to red team than operations).
   Done when: every brief item and every checked claim has a verdict: confirmed, partly, wrong, or could not check.
8. **Decide and report.** Rank findings by harm if left. Then accept, fix it yourself, send it back with numbered findings (where, what is wrong, the evidence, the fix), or ask the owner when a finding needs their decision. On a resend, "attempted" does not count as fixed. Tell the user four things: what the agent did, what you verified and how, what you fixed, what is still unverified.
   Done when: the report has those four parts and nothing unchecked is presented as checked.

## Brief template

```
GOAL AND WHY:   <goal in one sentence; the reason; what done looks like>
USER'S WORDS:   "<verbatim quotes that define the task>"
SITUATION:      <where it fits; facts with status (checked + source, or lead); ruled out + why; conflicts>
DELIVERABLES:   <absolute paths, formats, size limits>
READ FIRST:     <absolute paths and URLs, in order>
EXPECTED MISTAKES: <numbered, inlined: the mistake, then the fix>
METHOD:         <only steps that prevent a listed mistake>
LIMITS:         <files it may touch; no commits, pushes, settings, memory edits or subagents; download safety>
WRITING RULES:  <project rules: no dashes, plain words, a unit and a status on every number>
SELF-TEST:      <yes/no checks it runs on its own output>
REPORT:         <line 1: goal restated; status DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT;
                 verified and how; not checked; absence claims with the search run; output paths>
```

## Worked example (2026-11-15, this project)

Input: "Find and verify the affected versions, patch commit and advisory for CVE-2014-0160 (Heartbleed) for Chapter 2's case dossier."
- Step 2 caught a wrong premise. Outline v14 makes Heartbleed the deep case of Chapter 6, "The second length" (`planning/07-book-architecture.md` line 212; `planning/09-sources.md` ID X25). "Chapter 2" came from the old draft table at `chapter-02/02-arithmetic.md` line 1670. The brief's line one now tells the agent to write for Chapter 6, flag the conflict, and leave the decision to the author.
- Expected mistakes inlined in the brief, among nine: one commit hash given with no branch; "all versions before 1.0.1g" in place of the advisory's exact ranges; today's NVD score presented as the 2014 record; heartbleed.com or Wikipedia used as the source; "paper X found Y" narration, which the author banned.
- Step 4 caught relative paths and a leftover `<scratch>`; both were fixed before sending.
Second run, a harsh review of `planning/10-unstated-requirements.md` and `requirements-discovery`: 20 claims re-checked over two rounds (UK CMA s.3A on legislation.gov.uk, StGB §202c, EAA Art. 31(2) and Art. 4(5), US Copyright Office Part 2, GitHub's exploit policy, 12 plan citations), 10 ranked findings. Pinning the version mattered: the file changed on disk mid-review. Top finding, sent to the owner: row 1 is marked "fixed" but `planning/decisions.md`, which its own check requires, does not exist. A first grep for "Appendix E" missed the list format; reading the lines confirmed the citation, so no false finding went out.

## Failure modes

- **Brief too short.** "Research X" produced duplicated and misdirected work at Anthropic. Fix: fill the template; every deliverable gets an expected mistake.
- **Brief carries the session history.** Fix: pass the task, the facts and paths; put long material in files.
- **Brief passes the task's wrong premise on.** Fix: step 2 tests the task's own claims first.
- **Review harsh in tone, with nothing checked.** Fix: no verdict without a re-run or an opened source.
- **Reviewer anchored on the agent's answer.** Fix: step 6 first.
- **Trusting the agent's verification.** MAST found verifiers that only checked that code compiled. Fix: re-run what the result rests on.
- **Reviewing a stale copy.** Fix: pin the version in step 7.
- **Doing the agent's work in parallel.** Fix: prepare the review instead.
- **Hiding what was not checked.** Fix: the report's fourth part is mandatory. Grade claims with `goal-truth`; gate long work with `unlazy`; run `failure-guard` checkpoint 4 before accepting.

## Stop rule

Stop reviewing when every brief item and every load-bearing claim has a verdict. Send work back at most twice; after that, fix it yourself or tell the user what is blocked.

## Sources (checked 2026-11-15)

- [read] Anthropic, "How we built our multi-agent research system", 13 Jun 2025: objective, output format, tools and sources, task boundaries; ~15x tokens. https://www.anthropic.com/engineering/multi-agent-research-system
- [read] Anthropic, "Building effective agents", 19 Dec 2024: simplest solution first; ground truth at each step. https://www.anthropic.com/engineering/building-effective-agents
- [read] Anthropic, Claude prompting best practices: new-employee framing, colleague test, subagent overuse. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- [read] US Army ADP 6-0, Command and Control, 7 Jul 2026 (replaces the 2019 Mission Command edition), paras 1-47, 1-64 to 1-74. https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN47032-ADP_6-0-000-WEB-1.pdf
- [read] US Army FM 5-0, Planning and Orders Production, 4 Nov 2024 incl. C1: OPORD format (App. D), 5-184, 6-34. https://armypubs.army.mil/epubs/DR_pubs/DR_a/ARN44590-FM_5-0-001-WEB-3.pdf
- [abstract] Bungay, S., The Art of Action (2011): knowledge, alignment and effects gaps; backbriefing. Via D. K. Hurst's review, strategy+business, 23 Aug 2011. https://www.strategy-business.com/article/11312a
- [read] Google Engineering Practices, What to look for in a code review. https://google.github.io/eng-practices/review/reviewer/looking-for.html
- [read] Editorial Freelancers Association, Editorial Services Definitions. https://www.the-efa.org/editorial-services-definitions/
- [read] Zenko, M., "Five Red Team Insights", CFR, 3 May 2016, on his Red Team (2015). https://www.cfr.org/blog/five-red-team-insights-leaders-and-practitioners
- [read] Zheng, L. et al., Judging LLM-as-a-Judge, NeurIPS 2023 D&B: position and verbosity bias; reference-guided judging. https://arxiv.org/abs/2306.05685
- [read] Panickssery, A., Bowman, S. & Feng, S., LLM Evaluators Recognize and Favor Their Own Generations, 2024: self-preference on summaries. https://arxiv.org/abs/2404.13076
- [abstract] Chen, W.-L. et al., Do LLM Evaluators Prefer Themselves for a Reason?, 2025: harmful self-preference persists when the judge errs. https://arxiv.org/abs/2504.03846
- [read] Cemri, M. et al., Why Do Multi-Agent LLM Systems Fail?, NeurIPS 2025 D&B: superficial verifiers; unclear stop conditions. https://arxiv.org/abs/2503.13657
- [abstract] Yang, C. et al., What Prompts Don't Say, Findings of ACL 2026: specifying all requirements does not reliably help. https://arxiv.org/abs/2505.13360
- [read] obra/superpowers, subagent-driven-development prompts (adapted: report as unverified claims; "attempted" is not fixed; status set). https://github.com/obra/superpowers
- [read] xobotyi/cc-foundry, subagent-engineering (adapted: absence claims carry their search). https://github.com/xobotyi/cc-foundry
