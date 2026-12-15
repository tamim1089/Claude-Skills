---
name: polymath
description: Find connections between a problem and distant fields that solved the same shaped problem, the way a person trained in many sciences would. Strip the problem to its shape, search the shape library and other fields' primary texts, map the relations, take an inference we lacked, turn it into a check, and say where the match breaks. Use for research, design, planning and theory work; when a chapter, mechanism or result needs a connection outside computer science; when the user says "connect fields", "think like an expert in many fields", "polymath", "what other field solved this", "cross-domain", "is there an analogy", "think bigger about the theory"; and before a cross-field link goes into prose, where it hands off to intellectual-connection.
---

# Polymath

People rarely notice a useful analogy unless they search for it on purpose. In Gick and Holyoak's studies, about 30% of subjects applied a story analog with no hint and about 75% applied it once told to use the story. When an analogy does come to mind, it is often a surface match that predicts nothing. This skill searches by the problem's shape, keeps only connections that give an inference plus a check, and records where each one breaks. `intellectual-connection` turns a kept connection into prose. `dream-builder` step 5 calls this skill during planning.

## Procedure

1. **Write the shape.** Four lines in field-neutral words: purpose (what must be achieved), mechanism (how it is done now), constraint, failure mode. Hope et al. (2017) retrieved better analogies from purpose and mechanism representations than from word similarity. Use `climb-and-branch` to pick the height.
   Done when: no line uses our field's jargon, and a biologist or a lawyer could say whether their field has this problem.
2. **Search.** Read `references/shape-library.md` first, then search the literature with the field-neutral words plus field names. Look for a near purpose with a far mechanism (Hope et al.). Reach at least three fields whose own textbooks do not discuss computing. Put two analogs side by side and write what they share; in Gick and Holyoak (1983) the schema people built from two analogs predicted transfer.
   Done when: three or more distant candidates are listed, each with a named mechanism or result.
3. **Structure-map.** For each candidate, write the object correspondences and the relations that carry over ("the observer sees only y", "two states give equal y"). Drop a candidate where only attributes carry over; Gentner (1983) calls that a mere-appearance match and notes its explanatory power is sharply limited.
   Done when: each kept candidate has two or more relations written as relations.
4. **Extract the inference and its check.** Ask what the other field predicts or prescribes that our model could not already derive. Turn it into a measurement, a test or a proof obligation. Drop a candidate whose inference repeats one already kept (adapted from the model-combination skill in tjboudreaux/cc-thinking-skills).
   Done when: each kept connection has one inference sentence and one check someone could run, and no two inferences are the same.
5. **Check the source's preconditions.** List what the source result assumes: a known model, random noise, a natural base rate, linearity. Mark each as holds, fails or unknown in our setting. An attacker often breaks exactly these. (Adapted from the hidden-premise check in wscytz/cross-domain-transfer and the math test in ogiberstein/lateral-thinking-skill.)
   Done when: every assumption carries one of the three marks.
6. **Find the breakpoint.** One sentence saying where the match fails and which cases it would misclassify.
   Done when: every kept connection has one.
7. **Verify in the other field's primary text.** Open it, find the sentence, record the URL and the date. Drop any citation whose page lacks the claim.
   Done when: every kept connection cites a source opened in this session, marked [read] or [abstract].
8. **Apply the admission test** in `planning/04-fields-map.md` §6 (five questions). A connection with any answer missing goes to research notes.
   Done when: each connection is marked admitted or notes-only, with the failing question named.
9. **Hand off.** Send admitted connections bound for reader-facing text to `intellectual-connection`. Add each new verified shape as a row in the library.
   Done when: the row exists, and any prose task names `intellectual-connection`.

Judge the check on our own evidence, as if you did not know which field suggested it. The analogy proposes; our data decides (adapted from NOBI327/Analogy-Engine-for-LLM, which hides an idea's origin before ranking it).

## Worked example (2026-11-15, the book's core relation)

Input: "a check that sees less than what the requirement needs" (05-theory-spine §4).
Shape: purpose, decide whether a hidden condition holds; mechanism, compute a verdict from a partial observation fixed in advance; constraint, the observation cannot change at run time; failure, two situations look the same and need different verdicts.
Search: library rows 1 to 16, then statistics, signal processing, law, immunology, economics, cybernetics, medicine.

| Field and source | Inference for the book | Check | Breakpoint |
|---|---|---|---|
| Statistics: Fisher 1922 sufficiency | Repair M1 should widen the observation only up to a statistic sufficient for the requirement | Find two situations with equal observation and different verdicts; none found means sufficient | Fisher's criterion is relative to a probability model, and an attacker chooses the inputs |
| Signal processing: Shannon 1949 sampling | A check run before use is a sample; changes between check and use are invisible (D8) | Compare the check-to-use interval with the fastest change the attacker can make and undo | The attacker times changes to the schedule, so random sampling does not help; checking at use does |
| Law: Gregory v. Helvering (1935), 26 USC 7701(o) | A check that lists elements of form invites inputs that meet every element; the remedy tests the effect | List what the check tests; if the requirement is more than their conjunction, add a post-state test | A court judges afterwards with full context; code decides at run time |
| Law: hearsay, FRE 801-802 | A sender-written length or a cached flag is a claim about the state | Mark each observed field as fact or claim; recompute claims the requirement depends on | Courts admit hearsay under reliability exceptions; code has no cross-examination |
| Immunology: Forrest 1994; Wagner & Soto 2002 | A check built from "normal" flags novelty; a normal-looking attack passes | Build one self-like input that breaks the requirement | Needs the attacker to know the model of normal |

Rejected: observability, requisite variety and Goodhart's law restate the §4 lemma for this relation without a new check (kept in the library for other shapes). The Swiss cheese model is about layers of checks, which is a different shape (Chapter 21).

## Failure modes

- **Surface match** ("a hash table is like a library"). Fix: step 3; write the relations or drop it.
- **Distance for its own sake.** Chan et al. (2011) found far examples raised novelty and the spread of quality without raising mean quality; Fu et al. (2013) found stimuli that were too far lowered novelty and quality. Fix: keep the purpose near and filter hard at steps 4 to 7.
- **Five fields, one inference.** Fix: the distinct-inference rule in step 4.
- **Citation from memory, or to a page that lacks the claim.** Fix: step 7.
- **Ignoring the source's assumptions,** such as a natural base rate where the attacker sets the rate. Fix: step 5.
- **Staying inside computer science.** Fix: the three-distant-fields rule in step 2.
- **Letting the analogy justify the check.** Fix: judge the check on our own evidence.
- **Writing the prose here.** Fix: step 9 hands it to `intellectual-connection`.

## Stop when

Three connections are admitted with distinct inferences, or a full pass over the library plus three new fields adds no new inference.

## Sources (all checked 2026-11-15)

- Gentner, D., "Structure-mapping: A theoretical framework for analogy", *Cognitive Science* 7 (1983) 155-170. [read] https://groups.psych.northwestern.edu/gentner/papers/Gentner83.2b.pdf : mapping rules, systematicity, mere-appearance matches.
- Gick, M. & Holyoak, K., "Schema induction and analogical transfer", *Cognitive Psychology* 15 (1983) 1-38. [read] https://www.gwern.net/doc/psychology/1983-gick.pdf : about 30% without a hint, about 75% with one; two analogs give a schema that predicts transfer.
- Hope, T., Chan, J., Kittur, A. & Shahaf, D., "Accelerating Innovation Through Analogy Mining", KDD 2017, arXiv 1706.05585. [read] : purpose and mechanism vectors; near-purpose far-mechanism inspirations gave 46% good ideas against 37% random and 30% TF-IDF (k=2).
- Chan, J. et al., "On the Benefits and Pitfalls of Analogies for Innovative Design", *J. Mech. Design* 133 (2011). [read] https://edrl.engr.wisc.edu/wp-content/uploads/sites/142/2022/02/2011-jmd-distancecommonness.pdf
- Fu, K. et al., "The Meaning of 'Near' and 'Far'", *J. Mech. Design* 135 (2013). [read] via web.archive.org copy of lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf
- Munger, C., "A Lesson on Elementary, Worldly Wisdom", USC Business School, 1994 (transcript). [read] https://fs.blog/great-talks/a-lesson-on-worldly-wisdom/ : "multiple models" from "multiple disciplines". One listing dates it 1995.
- Root-Bernstein, R. et al., "Avocations of Nobel, National Academy, Royal Society, and Sigma Xi Members", *J. Psychology of Science and Technology* 1(2) (2008). [read] https://www.gwern.net/doc/psychology/energy/2008-rootbernstein.pdf : Nobel laureates 2.85 times as likely as Sigma Xi members to report arts or crafts avocations. Correlational; no step rests on it.
- Community skills read in full and adapted with credit: wscytz/cross-domain-transfer, ogiberstein/lateral-thinking-skill, tjboudreaux/cc-thinking-skills (model-combination), NOBI327/Analogy-Engine-for-LLM. Each row's own source is in the library.
