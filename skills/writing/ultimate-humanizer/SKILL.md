---
name: ultimate-humanizer
description: The writing rules for every piece of text Claude produces for this user, in every session. That means chat replies, reports, plans, skills, commit messages, agent briefs, book prose, slides and emails. It combines the user's 200 rules for clear, human writing with rules 201-240, taken from the other writing skills where the 200 do not cover them. Apply it before sending each reply and before saving each prose file. Also use it when the user says "humanize", "sounds like AI", "plain words" or "rewrite this", and when a prose-guard hook flags a line.
---

# Ultimate humanizer

Each sentence gives the reader a fact, a connection, an answer or a next action. It uses plain words, with the real actor doing the action. The user's 200 rules define this (`references/rules-200.md`). Rules 201-240 (`references/additions.md`) add what the other writing skills cover and the 200 do not.

The rules apply to everything I write: chat replies, plans, skills, agent briefs, commit messages and book prose. The prose-guard hooks check part of them automatically, and the rest is my job.

**Always apply `natural-expression.md` too.** The user gave these rules on 31 December 2026 with "always use these rules". Where they conflict with anything below, they win. They matter most for scripts that will be spoken: no marketing tone, and no full stop after every few words.

**Always apply `thematic-progression` too.** The user asked for it in every conversation on 1 January 2027. Start each sentence from what the reader just got, add one new thing, and start the next sentence from that. Keep the same word for the same thing.

## Before writing
1. Name the reader, and what they must understand, decide or do after reading (003).
2. Put the answer first, then the reasoning they need to use it (004).
3. Start from what they already know (005), and choose details by their task (007).
4. For anything longer than a paragraph, work through one real example before outlining (011).

## While drafting
- One job per paragraph and one main question at a time (014, 021).
- Name the real actor and give it a literal verb, with the subject near the verb (043, 051, 059, 205).
- Use familiar words and specific nouns, and put actions in verbs (061-064).
- Keep each claim's condition attached (100, 239). Test "always", "never" and "every" against a counterexample before using them (092).
- Give each number its unit, baseline, denominator and status (106-110, 204).
- Name each source and say what it found (102-104, 237). Separate what you observed from what you infer (094).

## Check passes, in this order
Fix the argument and the order before polishing phrases (190).
1. **Meaning and truth** (081-120, 195): scope words, conditions, certainty, evidence, competing explanations.
2. **Order** (016, 027, 181-183): write one line per paragraph, reorder wherever a question comes before its context, then read through with the headings hidden.
3. **Sentences and words** (031-080, 161-170, 201-232): links between sentences, stock wording, filler, inflated words, the known AI patterns.
4. **Punctuation and format** (141-160):
   - no em dashes and no semicolons;
   - hyphens for number ranges (202);
   - sentence-case headings;
   - the format the destination expects.
5. **Final pass** (191-200):
   - every sentence earns its place;
   - the opening question matches the final answer;
   - no preambles and no closing offers;
   - stop when the reader has what they need.

## When a rule fires
Fix the thought under it (211). Find the claim, test whether it is true, and rebuild the sentence from the claim. Then rescan the whole passage (213), because each fix tends to create the next pattern. A synonym swap leaves the same thought in place.

## Chat replies
The same rules apply, compressed:
- the answer in the first sentence (004, 208);
- plain words and no filler;
- no headers or bold for a short answer (154);
- no closing offer unless the user has a real decision to make (198).

Length follows the content.

## Editing someone else's text
Rules 171-180 apply. Make the smallest edit, and keep the author's claim, certainty, voice and exact identifiers. Then compare the result with the original for lost limits (189).

## Long prose
Run `python3 ~/.claude/skills/writing-pipeline/scripts/tells_lint.py FILE --baseline DIR` and read the flagged clusters (233). Teaching text goes through `writing-pipeline`, whose voice loop uses this skill.

## Sources of the rules
- `references/rules-200.md`: the user's list of 2026-11-15, kept verbatim.
- `references/additions.md`: rules 201-240, each tagged with its source:
  - `humanizer`, which holds the user's own rules and Wikipedia's "Signs of AI writing";
  - `precision`;
  - `tell-to-truth`;
  - `book-prose`;
  - `education`;
  - `writing-pipeline`, which holds the AI-writing research;
  - ~/.claude/CLAUDE.md.
- `humanizer`, `precision` and `ultimate-human-writing` stay installed, and their rules are collected in this one list.
