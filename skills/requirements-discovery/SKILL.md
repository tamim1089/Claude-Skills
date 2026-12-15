---
name: requirements-discovery
description: Find the needs a request or plan left out before building or planning something. Walk through who uses the thing and how, ask what breaks at each step (interruption, partial failure, change over time, misuse, scale, legal), and turn each answer into a need with a check. Use when a request or plan leaves details out, before a spec or plan is frozen, when the user says "what are we missing", "unstated requirements", "edge cases", "what could go wrong", or gives an example like "it must still boot if power fails mid-update".
---

# Requirements discovery

A request names what the person thought of. The needs that hurt later are the ones they did not think of, so asking them to list more finds little. This skill walks through real use instead, and asks the user only for decisions.

Yang et al. (2025) measured this in LLM prompts: models guessed an unstated requirement in 41.1% of cases, and underspecified prompts were twice as likely to regress when the model or prompt changed. Their fix is the same as the classic one: discover requirements on purpose, then check them.

## Procedure

1. **Look at the real thing first.** Read the plan, the files, the existing checks. Note what is already covered and where. Do not ask the user for a fact you can look up.

2. **List who touches it.** Include people who use it, run it, maintain it, pay for it, review it, are affected without using it, and people who would misuse it (Volere's stakeholder trawl; Sindre & Opdahl's hostile actor).

3. **List each way it is used.** Each user, each medium or environment, each stage of its life: first use, daily use, update, handover, retirement.

4. **Walk each use step by step,** as a short concrete story. At every step ask:
   - **Interruption:** what if this stops halfway? Power loss, the person quits, the project pauses. Is what exists still usable?
   - **Partial failure:** one part works and the next does not. What state is left?
   - **Change over time:** dependencies update, facts go stale, links rot, people leave. What breaks a year later?
   - **Misuse:** what would a careless or hostile person do here? Write it as a misuse case and ask what need would stop it.
   - **Scale:** ten times more users, data or pages. What gives out first?
   - **Wrong environment:** another OS, offline, old version, printed on paper, read on a phone.
   - **Legal and ethics:** licences, permissions, privacy, laws on tools and disclosure.
   - **Own claim:** does the thing pass the test it sets for others?

5. **Turn each answer into a need with a check.** One plain sentence for the need. One check that a person could run and get a yes or no (Volere's fit criterion; ISO/IEC/IEEE 29148 says every requirement must be verifiable). If you cannot write the check, the need is not clear yet. Rewrite it.

6. **Mark coverage.** For each need, cite where the current plan or code already handles it, or write "no".

7. **Rank by severity if missed.** Ask how badly the whole thing fails without it. Rank severity first, as FMEA practice does; do not let a likely-but-minor item outrank a rare one that ends the project. Put uncovered needs first.

8. **Send only decisions to the user.** Facts are your job. A need that depends on a choice only the user can make (budget, audience, risk they accept) goes to them as a question with your recommended answer. Use the `grill-me` skill for that round.

## Output

One table, ranked:

| need | why it went unsaid | how we would check it | already covered? (file and section, or "no") |

A short note above it on how the needs were found. Mark any unsure claim as a lead. Never invent a number or a source to fill a cell.

## Stop when

Every use has been walked, every break question asked at every step, and no new need appeared in the last full pass. More rows that change no decision are not progress.

## Sources

- Robertson, S. & Robertson, J., *Mastering the Requirements Process* (Volere template): stakeholder trawl, a fit criterion for every requirement.
- Gause, D. & Weinberg, G., *Exploring Requirements: Quality Before Design* (1989): context-free questions, ambiguity found before design.
- ISO/IEC/IEEE 29148:2018, requirements engineering: each requirement necessary, unambiguous, verifiable.
- Klein, G., "Performing a Project Premortem", *Harvard Business Review*, Sept 2007: imagine it failed, then list why.
- Sindre, G. & Opdahl, A., "Eliciting security requirements with misuse cases", *Requirements Engineering* 10(1), 2005: use cases written for a hostile actor.
- FMEA: US MIL-P-1629 (1949), now IEC 60812:2018: list failure modes per step, rank by severity.
- Yang, C., Shi, Y., Ma, Q., Liu, M. X., Kästner, C. & Wu, T., "What Prompts Don't Say: Understanding and Managing Underspecification in LLM Prompts", arXiv 2505.13360; Findings of ACL 2026. Abstract checked 2026-11-15 (41.1% and the 2x regression figure confirmed there); full text not read.

The other sources are cited from memory, not re-read for this skill. Check a detail before quoting it in published work.
