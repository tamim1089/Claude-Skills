---
name: think-on-paper
description: Think in a file instead of in the head. Write a long numbered list of short plain sentences (claims, ideas, needs, risks, questions) to a scratch file, label every line keep, cut, check, merge or expand with a reason, verify each "check" line against a file, search, run or measurement, then reread the whole list from the top and add what the reread shows. Report the conclusions, not the list. Use for any non-trivial thinking task: planning, deciding, auditing a draft, finding risks, designing a checklist, answering "what must X contain" or "what could go wrong"; and when the user says "think it through", "make a big checklist", "list everything", "talk to yourself on paper", "critique your own reasoning", or when a first answer came too fast.
---

# Think on paper

Ideas held in the head stop at the first plausible ones, and a model that reviews its own answer without outside evidence often makes it worse. This skill moves the thinking into a file, where a long list gets past the obvious first ideas, every line gets judged on its own, and every factual line gets checked against something outside the model.

## Procedure

1. **Open a scratch file.** Use `<scratchpad>/think/<topic>.md`, or the project's own notes folder; keep it out of reader-facing text. Write the question as a plain line starting "Question:", then list the files and sources you will draw on.
   Done when: the file exists with the question and its inputs.

2. **Pass 1: write without judging.** Number every line. One claim per line, with a subject and a verb, no hedges. Tag each line C (claim), I (idea), N (need), R (risk) or Q (question). Do not fix or delete anything in this pass; Elbow found that editing while producing is what stalls writing. Work in headed categories and switch on purpose. The first lines come from memory and are the obvious ones; Beaty and Silvia trace the better later ideas to switching strategy and category, and Barbot et al. found that time or length alone buys little. Prompts for switching: who reads, uses or attacks it; each part; before and after; cost; what breaks; what the files say against what you believe; what the newest instruction from the user says.
   Done when: at least five categories and 30 lines (a working default, not a number from research), and at least two categories came from the prompt list instead of your first idea.

3. **Pass 2: critique every line.** Write each line as "n. LABEL: reason. So: what follows." Labels:
   - keep: true, specific, and useful as written;
   - cut: wrong, empty, or off the question;
   - check: a fact that needs evidence from outside;
   - merge with line n: says the same as n;
   - expand: true but too vague to act on.
   For each keep that a conclusion will rest on, also write one way it could be wrong. Write reasons as a concrete fault and a concrete action; Self-Refine found generic feedback helped less than feedback naming the phrase and the fix, and that models judged their own math "everything looks good" 94% of the time.
   Done when: no line has a bare label, and if nothing was cut, merged or refuted you have written why.

4. **Run every check outside your own head.** Start with the checks a conclusion rests on. For each, name the check (file and line, search and URL, a run, a measurement), do it, and record confirmed, refuted or unknown. "Unknown" names the places you looked. Huang et al. found self-correction without outside feedback lowered accuracy (GPT-4 on GSM8K: 95.5% to 89.0% after two rounds).
   Done when: every check line has a result and a pointer.

5. **Pass 3: reread from the top.** Do this after the checks, as its own pass, reading every line in order. Write new lines under a "Reread" header: links between lines ("12 and 31 together mean ..."), contradictions, a missing category, a conclusion. Bezos describes good memos as set aside and then edited "with a fresh mind".
   Done when: you have read every line and written either new lines or "nothing new" with the reason.

6. **Turn the kept lines into the output.** Rank the conclusions by what they change. List separately the decisions only the user can make, each with your recommendation, and the errors you found outside the question ("found on the way", with file and line). If a checklist is wanted, build it the way Degani and Wiener advise for flight decks: each item states the required state or value, not "check X"; long lists split into chunks by part or phase; the most critical items first; a completion line last. Pronovost's line-infection checklist covered one problem in five steps (Gawande 2007).
   Done when: each conclusion cites its line numbers, and each checklist item can be answered yes or no by looking at something.

7. **Report the conclusions, not the list.** Give the user the ranked conclusions, the decisions, the found-on-the-way errors, what is still unverified, and the file path. Show the full list only if asked.
   Done when: the reply has those five parts, or says which are empty.

## Worked example (round 2 test run)

Question: "What could make a reader stop reading Chapter 1 in the first ten pages?" File: `<scratchpad>/think/ch1-first-ten-pages.md`. Input: `chapter-01/01-first-principles.md` lines 1-459 (4,000 words by `awk`).

- Pass 1: 43 lines in 8 categories (first page; reader background; accuracy; unsupported claims; fit with the user's newest instruction; form and length; before and after; cost). Sample lines: "19. C The draft says DNS FLaRE used the browser to map a household's entire DNS cache." "38. Q Does the draft ask the reader to predict anything in the first ten pages?"
- Pass 2: "17. check: the draft's two passages on chain length contradict each other." "5. keep: the anchor case starts at line 1229, after 10,682 words. So: the case must move to page 1."
- Checks, decisive ones first: the local paper `Book/usenixsecurity25-moav.pdf` is a Flush-Reload timing attack on DNS forwarder caches and has 0 matches for "hash", so line 19 is refuted. The KeyTrap abstract (arXiv 2406.03133) says "some" resolvers stalled "for as long as 16 hours", against the draft's "every resolver on earth". Line 17 is refuted: the two passages agree, and the error is the liveness label (05 section 2). UBSan confirms `INT_MIN / -1` breaks the divide example. The epigraph's source is still unknown after two searches.
- Reread: the DNS FLaRE misreading also sits in the plan (05 line 73, 07 line 316).

Reported: (1) 4,000 words with no task, no case and no prediction; (2) three wrong facts and four unsourced claims in one argument (lines 343-364); (3) the liveness label; (4) the divide example; (5) narrated history. Found on the way: the plan's DNS FLaRE error. Unverified: the epigraph.

## Failure modes and fixes

- **A short list of obvious lines.** The first ideas come from memory retrieval; better ones come after switching strategy or category (Beaty & Silvia). Fix: the category switches in step 2.
- **Fragments.** "Hash flooding" says nothing; "The draft has no passage on bucket-index collisions" does. Fix: subject and verb on every line.
- **Judging while writing.** Lines get deleted before their neighbours exist. Fix: no edits in pass 1.
- **"Check" with no check.** Fix: step 4 names the tool and records the result.
- **Generic critique.** Fix: every reason names a fault and an action.
- **Lenient critique.** Every line kept, nothing cut. Fix: one way each keep could be wrong; checks on the lines conclusions rest on.
- **Reread folded into the critique.** Fix: pass 3 comes after the checks and reads in order.
- **Padding.** Thirty rewordings of five ideas. Fix: the merge label; count distinct lines.
- **Dumping the list on the user.** Fix: step 7.

## Stop rule

Stop pass 1 when two category switches in a row add no new line. Stop when every line is labelled, every check has a result or sits on the unverified list, and one full reread adds nothing. A small question still gets all three passes, in about 15 lines. Skip the skill for quick factual answers.

## Related skills

Categories for pass 1: `climb-and-branch` (siblings, around, inside, before and after) and `requirements-discovery` (use steps). Gates for long builds: `unlazy`. Wording of the final report: `humanizer`.

## Sources (all checked 2026-11-15)

- [read] P. Elbow, *Writing Without Teachers* (1973), pp. 1-7, excerpt: "The problem is that editing goes on at the same time as producing." https://www.research.ucsb.edu/sites/default/files/RD/docs/FREEWRITING-by-Peter-Elbow.pdf
- [abstract] Bangert-Drowns, Hurley & Wilkinson, *Review of Educational Research* 74(1), 2004: 48 writing-to-learn programs, small positive effect; metacognitive prompts raised it. My computation on the published data (metadat package): d = 0.17 fixed, 0.22 random; with metacognitive prompts 0.35, without 0.12. https://doi.org/10.3102/00346543074001029
- [read] Chi, Bassok, Lewis, Reimann & Glaser, *Cognitive Science* 13, 1989: good students explain each step and relate it to principles. https://education.asu.edu/sites/default/files/lcl/chibassoklewisreimannglaser_1.pdf
- [read] Beaty & Silvia, *Psychology of Aesthetics, Creativity, and the Arts* 6(4), 2012: later ideas rated more creative; explained by strategy switching. https://beatylab.la.psu.edu/files/2020/08/2012_Beaty_PACA.pdf
- [read] Barbot, Van den Noortgate & Said-Metwaly, *Journal of Intelligence* 14, 100, 2026: the serial order effect is reliable but explains at most 3.5% of variance. https://doi.org/10.3390/jintelligence14060100
- [read] Degani & Wiener, NASA CR-177549, 1990, Appendix A guidelines 4, 6, 7, 10. https://ntrs.nasa.gov/citations/19910017830
- [read] A. Gawande, "The Checklist", *The New Yorker*, 10 Dec 2007. https://www.newyorker.com/magazine/2007/12/10/the-checklist
- [read] J. Bezos, 2017 Letter to Shareholders, "Six-Page Narratives". https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders
- [read] Madaan et al., "Self-Refine", NeurIPS 2023: specific, actionable feedback beat generic feedback; math gains near 0 without an outside error signal. https://arxiv.org/abs/2303.17651
- [read] Huang et al., "Large Language Models Cannot Self-Correct Reasoning Yet", ICLR 2024. https://arxiv.org/abs/2310.01798
