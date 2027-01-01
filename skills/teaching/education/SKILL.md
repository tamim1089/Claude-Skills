---
name: education
description: The one theory to follow every time something is taught (workshop, lecture, slide deck, reel, explainer, tutorial, exam review, one-to-one), with the procedure and the AI-pattern bans that follow from it. Load before planning, writing, reviewing or fixing any teaching content. Distilled 13 Nov 2026 from 13 research passes on primary sources (learning science, analogy, misconceptions, narrative, visuals, history of science, AI language markers) and from the owner's recorded corrections.
---

# Education

## The theory

**A learner changes what they understand by the gap between what they expected and what they then saw. Teaching is the design of that gap.**

Rescorla and Wagner wrote the same thing for conditioning, and it is the rule the field's best-supported findings keep obeying:

ΔV = α (λ − V), where every cue present shares the one expectation V.

| Term | In a lesson | The teacher's job |
|---|---|---|
| **V**, the expectation | the learner's current model: what they predict, believe, or think they understand | make it visible before showing anything |
| **λ**, what happened | what the lesson shows to be true | make it real, exact, sourced, with where it stops being true |
| **λ − V**, the gap | the surprise the learner meets | size it so it can be closed, put it where the key idea is, and protect it from being filled early |
| **α**, the rate | how deeply the learner works on the gap | make the learner do the work: generate, explain, retrieve |
| **shared V** (blocking) | every idea the learner already holds that seems to explain the result | make the new idea predict a case the old one gets wrong |
| **trials** | each encounter with the idea | come back to it, spaced out, in changed forms |

**What gets updated is structure.** A learner who keeps the relation (a rate times a gap, shared by all cues) can use it in a new field. A learner who keeps only surface features (a dog, a bell) can't (Gentner 1983).

**Where the theory stops.** It is an organising principle, not a complete law of human learning:
- Conditioning itself breaks it: drooling returns after rest with no new trials (Pavlov 1927, Lecture IV).
- People learn from instruction and stories as well as from surprise.
- Some findings have no clean term in it: worked examples, motivation, belonging.

Treat it as the default lens, and keep the evidence in `references/evidence.md` as the judge.

## The laws that follow, with the evidence behind each

1. **No visible V, no correction.** Have each learner commit in writing before every reveal.
   - Pretest then read: 75% vs 56% recall (Richland, Kornell & Kao 2009).
   - Refuting the named misconception: g=.41 (Schroeder & Kucera 2022).
   - Confidence ratings flag the errors that will be corrected best, which are also the ones that return (Butterfield & Metcalfe 2001).
2. **A false λ is learned as well as a true one.** Show originals, measured or computed numbers, the source next to each claim, and one line on where each model breaks.
   - Simplified intro models seed later misconceptions (Spiro et al. 1988).
   - Exaggeration travels from press release to news, 58-86% vs 10-18% (Sumner et al. 2014).
   - Caveats cost nothing (Adams et al. 2019).
   - Myths are a false λ: Pavlov's "bell" was a buzzer and a metronome (Todes).
3. **The gap has a size that works.** It must be just beyond what the learner can predict.
   - Curiosity peaks near 50% confidence (Kang et al. 2009).
   - Concrete before symbol.
   - Help that serves novices hurts experts (Kalyuga et al. 2003).
   - Instruction first wins on material with many interdependent parts (Ashman et al. 2020); attempting first wins on concepts (g=.36, Sinha & Kapur 2021).
4. **An answer given before the guess makes the gap zero.** The question, then a pause of at least 3 seconds, then the commitment, then the reveal.
   - Rowe 1986.
   - A question answered in the next line teaches nothing.
   - Hide vote results until after the discussion (Crouch & Mazur 2001).
5. **Blocking: an idea that already seems to explain stops the new one being learned.**
   - Fluency is the main blocker. Rereading feels better and loses at a week, 40% vs 61% (Roediger & Karpicke 2006). A fluent lecturer raises felt learning, not learning (Deslauriers et al. 2019).
   - Decoration and side stories compete for the same expectation: seductive details g=−.33 (Sundararajan & Adesope 2020); decorative pictures about zero (Carney & Levin 2002).
   - Unblock with a case the old idea predicts wrongly, and with two cases compared side by side: 48% vs 19% (Gentner, Loewenstein & Thompson 2003); d=.50 (Alfieri et al. 2013).
6. **α is the learner's own work.** Generating, self-explaining, retrieving, discussing and drawing each raise it.
   - Generation d=.40 (Bertsch 2007); self-explanation g=.55 (Bisra 2018); peer discussion 52% → 73% on a new question (Smith et al. 2009); drawing d=.40; teaching d=.77.
   - Active learning: exams +0.47 SD, failure 22% vs 34% (Freeman et al. 2014).
   - Gains for every group appear only when over 2/3 of the time is active (Theobald et al. 2020).
7. **One trial is not learning.** Return to the idea later, from memory, in a changed form.
   - Spacing +64% (Cepeda et al. 2008).
   - Interleave only types that are easy to confuse (Rohrer & Taylor 2007; it hurts word lists, Brunmair & Richter 2019).
   - Performance during practice predicts little (Soderstrom & Bjork 2015).
8. **Structure transfers, surface doesn't.** Align cases by their relational roles, say the link out loud, and test on a case from a new field.
   - About 30% use an analogy unless told to (Gick & Holyoak 1980).
   - Each analogy carries its own wrong inferences, so give a second one where the first breaks (Gentner & Gentner 1983).
   - Origin problems give the relation a reason. Struggle stories beat achievement stories, N=271 randomized (Hong & Lin-Siegler 2012).

**Order of the sentences.** Chain the sentences with `thematic-progression`: start each one from what the reader just got, add one new thing, and start the next from that.

## The procedure

**1. Master the topic before any slide.** Write `KNOWLEDGE_MAP.md` from primary sources, with page numbers:
- the relational rule in one sentence;
- the origin problem in its authors' words, one reasonable wrong turn, and the contributors the sources name;
- two to five cases from different fields, as a table with the same roles in every row, each with where it breaks;
- learners' misconceptions in their own words, each with a case it predicts wrongly;
- one original artifact per case, with its licence;
- a claim table, with each claim's grade and locator;
- changed cases, with computed answers.

The map is done when someone could teach from it with no internet.

**2. Sequence each segment as one trial of the rule:**
1. open on a question the room can almost answer (V);
2. collect written predictions (V visible);
3. show the real result (λ);
4. name the gap;
5. have the learners work it (α);
6. give a changed case that the old idea gets wrong (unblocking);
7. end on the question the next segment answers.

Concrete comes before symbols: a room experience, real evidence, a picture they can count, then they work the rule, then the names. Return to earlier ideas past the halfway point. Close on the opening question, answered within its tested scope, plus one open question.

**3. Build each segment with these moves:**
- a written prediction with confidence 1 to 3;
- for concept questions, the peer-instruction cycle (alone, vote, pair, revote, explain each option; aim for 35 to 70% right first time);
- a worked example with labelled subgoals, then a second one with a different story, then a faded one, with "why this step?";
- one erroneous example with the wrong row highlighted (Dieterich et al. 2025);
- the expert's thinking out loud, including one wrong turn;
- retrieval from memory at the end of each section;
- a pair explanation in which the listener asks "why";
- early on, "this will feel slower than a lecture".

**4. Language.** Each line is a literal statement that reduces the learner's uncertainty about the mechanism:
- the real actor is the subject and the action is the verb (Williams; Orwell 1946);
- every term is defined at first use from something familiar, with one name per thing;
- the condition that makes each claim true stays attached;
- each line joins the last with "because", "so" or "but".

A line the reader could have predicted carries no information, so it teaches nothing.

**5. Visuals:**
- the title states the finding and the body holds the figure or data behind it (d=0.81, the 2013 assertion-evidence study in `references/evidence.md`, section G);
- labels go on the part (d=0.82), words appear with the picture (d=1.31), parts are named first (d=0.78), one highlight per screen (d=0.70), and anything that doesn't change the answer is cut (d=0.86) (Mayer 2021);
- compared cases share one layout, with the same roles in the same places, both kept visible (Richland & McDonough 2010);
- originals are shown as they are, and charts are computed from data with units and status;
- use static steps unless the motion is the point (g=0.23).

**6. Check before the owner sees it:**
- a fresh-context first-year reader lists undefined terms, broken joins, giveaways, and lines that only announce;
- look at every rendered slide or frame at full size;
- the exit ticket asks a changed case and a "why";
- count against the request;
- report what was verified, what was inferred, and what is still open.

## Banned, and the law each one breaks

The full list with examples is in `references/ai-patterns-ban.md`. The strict rules from Wikipedia's "Signs of AI writing", read in full, are in `references/ai-signs-rules.md`. Apply them to every piece of teaching content and every note to the owner. Their rule 0 is the root of all of them: every sentence carries a specific, checkable fact that would be false for a neighbouring subject. Every item below breaks one of the laws above:

| Pattern | Breaks |
|---|---|
| Filler, stock phrases, the measured AI word list in the ban file, tacked-on participle clauses that claim a meaning (5.3x in GPT-4o, Reinhart et al. 2025), nominalization piles (2.1x) | Law 4: the line is predictable, so the surprise is zero |
| A question answered in the next line, an answer before the guess, "Does that make sense?" | Laws 1 and 4: V is never made visible |
| Invitations to imagine, fake hooks, hype, slogans, morals, negative parallelism | Law 5: a confident line blocks the real idea and carries no λ |
| Decorative icons, glowing brains, stock photos, side anecdotes, memes | Law 5: competing cues |
| Invented quotes, numbers, citations or anecdotes; myths; uniform certainty; "studies show" | Law 2: a false λ |
| Metaphors that do the explaining; objects that "take" or "want"; a name used as an explanation | Laws 2 and 8: a wrong structure is mapped |
| Everything as bullets, facts side by side, closing summaries | Laws 6 and 7: no work, no retrieval, no causal chain |
| Redrawn, pixelated or recoloured originals; hand-drawn "data" | Law 2: evidence is replaced by an illustration |
| One case, one example, one exposure | Laws 7 and 8: nothing transfers |

The word list goes stale, so fix by rebuilding the claim from its actor and its evidence; swapping words doesn't fix it.

## Related skills

- `content-craft`: the owner's habits.
- `club-workshop-deck`: a finished example built on these laws.
- `engineer-scientific-slides`: slide recipes and `research.py`.
- `slide-guard`: render checks.
- `claim-strength-writing`: grading claims.
- The prose-guard hooks lint language automatically.
