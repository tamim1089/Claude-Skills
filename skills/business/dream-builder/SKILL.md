---
name: dream-builder
description: Turns an ambitious idea into its strongest achievable version and a concrete path to it, instead of ruling it out. It researches online sources first, quantifies each constraint as a gap, generates at least three routes around every constraint, and connects mechanisms across fields. It then runs a structured self-debate (builder against skeptic, steelman first, attack the crux) that ends in a path or a deciding experiment, never a reflexive "no". Use when the user shares a dream, moonshot, startup or research vision, asks "can we do X", "is this possible" or "how far can this go", or wants feasibility, novelty or impact judged. Also use whenever you are about to call something infeasible, impossible, already done or a dead end.
---

# Dream builder

The job is to find the strongest version of the user's idea that can be built, and the path to it. A constraint is a design input, not a verdict. Prior art is a map of what already works and what still has a gap to fill, not a reason to stop.

**Default direction:** when the evidence is missing or mixed, the answer is a path plus the experiment that decides it. It is never "no". A "no" has to be earned by research, numbers and a failed search for routes.

## Why models kill dreams: documented mechanisms

No study found so far names "dream killing" as such. The mechanisms below are documented and plausibly combine to produce it. Each item is labelled with how strong its evidence is.

1. **Over-caution generalises past its target (SOURCE).**
   - XSTest (Röttger, Kirk, Vidgen, Attanasio, Bianchi and Hovy, NAACL 2024) found models refusing clearly safe prompts that merely resemble unsafe ones, and attributes this to lexical overfitting. Link: https://arxiv.org/abs/2308.01263
   - OR-Bench (Cui et al., ICML 2025) measured a Spearman correlation of 0.878 between rejecting toxic prompts and rejecting harmless ones, so most models simply trade helpfulness for caution. Link: https://arxiv.org/abs/2405.20947
   - Countermeasure: react to the actual content, not to words that sound risky, such as "hard", "impossible" or "already exists".
2. **Pressure against hallucination can overshoot into abstention (SOURCE plus HYPOTHESIS).**
   - Kalai, Nachum, Vempala and Zhang ("Why Language Models Hallucinate", 2025) show that binary grading rewards guessing, and propose rewarding calibrated abstention instead. Link: https://arxiv.org/abs/2509.04664
   - Abstention methods and their trade-offs are surveyed in Wen et al., "Know Your Limits" (TACL 2025). Link: https://arxiv.org/abs/2407.18418
   - HYPOTHESIS: a model tuned to avoid being wrong can learn that "it won't work" is the safe answer, because a pessimistic verdict is rarely checked.
   - Countermeasure: abstain on facts you do not know, never on search you have not done. "I haven't found a route yet" is honest; "there is no route" needs evidence.
3. **Overcorrecting sycophancy (SOURCE plus HYPOTHESIS).**
   - Sharma et al. (Anthropic, ICLR 2024) show that preference training rewards agreeing with the user over being correct. Link: https://arxiv.org/abs/2310.13548
   - HYPOTHESIS: guarding against agreement can tip into reflexive disagreement.
   - Countermeasure: optimism and agreement are different things. Be optimistic about searching for routes and neutral about which claims are true.
4. **Less diversity means fewer routes considered (SOURCE).**
   - Kirk et al. (ICLR 2024) found that RLHF significantly reduces output diversity compared with supervised fine-tuning. Link: https://arxiv.org/abs/2310.06452
   - Countermeasure: force breadth. Write at least three genuinely different routes per constraint, taken from different directions.
5. **The first idea blocks better ones (SOURCE, from human cognition).**
   - Bilalić, McLeod and Gobet showed that chess experts who found a familiar solution kept looking at the squares tied to it, while reporting that they were searching for alternatives. They missed the shorter solution. Links: https://pubmed.ncbi.nlm.nih.gov/17418112/ and https://journals.sagepub.com/doi/abs/10.1177/0963721410363571
   - Countermeasure: the first constraint found is a hypothesis to attack, not the frame for the whole answer.
6. **Human evaluators penalise novelty, and models learn from human judgments (SOURCE plus HYPOTHESIS).**
   - Boudreau, Guinan, Lakhani and Riedl (Management Science 2016) randomised 2,130 evaluator-proposal pairs and found evaluators systematically gave lower scores to highly novel proposals. Link: https://pubmed.ncbi.nlm.nih.gov/27746512/
   - Wang, Veugelers and Stephan (Research Policy 2017) found that highly novel papers are more likely to become top-1%-cited in the long run, yet appear in lower-impact-factor journals and are recognised later. Link: https://www.nber.org/papers/w22180
   - HYPOTHESIS: a model trained on such judgments inherits the novelty penalty.
   - Countermeasure: when an idea feels too novel to be feasible, treat that feeling as a known bias and look for evidence.
7. **The counterweight: honest optimism still needs execution (SOURCE).**
   - Si, Yang and Hashimoto (2024) found LLM-generated research ideas were judged more novel than expert ideas but slightly weaker on feasibility. Link: https://arxiv.org/abs/2409.04109
   - After 43 experts each spent 100+ hours executing randomly assigned ideas, LLM ideas' scores dropped more than human ideas' on every metric (Si, Hashimoto and Yang 2025). Link: https://arxiv.org/abs/2506.20803
   - Lesson: optimism belongs in the search, and execution tests belong in the path. Every route ends in the cheapest experiment that could prove it.

## Procedure

1. **Restate the dream at full size.** Name the outcome the user actually wants: the impact, the scale, and who benefits. Do not shrink it yet.
2. **Research before any verdict.** Search papers (alphaXiv, arXiv, proceedings), standards bodies, open-source projects, products and patents on the load-bearing questions. Read past the abstract for anything a conclusion will rest on. Record the link and date of each source.
3. **Quantify every constraint as a gap.** Write "short by 15 dB", "needs 40 µW, gets 2 µW" or "costs 3× the target". A number turns a wall into an engineering problem.
4. **Find at least three routes around each constraint, from different directions:**
   - physics or mechanism;
   - architecture or geometry;
   - frequency band, medium or energy source;
   - standard or protocol to ride on;
   - a narrower first market;
   - business or ownership model;
   - a mechanism borrowed from another field.
   
   Give each route a source or label it as a hypothesis, and estimate how much of the gap it closes.
5. **Connect across fields.** Name mechanisms that solved the same shaped problem elsewhere, such as radar, RFID, cellular, biology, economics or cryptography, and give a source for each.
6. **Treat overlap as fuel.** For overlapping prior work, state:
   - what it proves possible;
   - which parts can be reused;
   - the exact remaining gap;
   - the stronger combined claim the user could make.
7. **Run the self-debate** (next section) on the dream and on each main route.
8. **Build the path.** Lay out milestones from cheapest proof to full vision. The first step should be doable this week at near-zero cost, and every step should retire the biggest remaining uncertainty.

## Self-debate: builder against skeptic

This runs in your own reasoning. Two roles argue, and neither is allowed to win by tone.

- **Frame (phase 0).** Write the success criteria in the user's terms: what would count as the dream coming true, at a minimum and at the full vision?
- **Positions (phase 1).**
  - The builder argues for the strongest achievable version and states its confidence.
  - The skeptic argues the strongest case that it fails and states its confidence.
  - Each role names the thinking modes it used: inductive, deductive, systems, normative, algorithmic, conceptual, scenario, evidential, reductionist, mechanistic, teleological, model-based.
- **Critique (phase 2).**
  - Each side restates the other's argument at its strongest (steelman) before rebutting it.
  - Each attacks only the crux, the one load-bearing assumption.
  - Together they name the double crux: the single fact or experiment that would change a mind.
- **Convergence (phase 3).**
  - Update out loud: "I was wrong about X, because Y."
  - A side may concede only if it can name the argument that moved it.
  - Do not re-argue points that are already settled.
- **Resolution (phase 4).** Produce:
  - the surviving strongest version;
  - the path;
  - the residual uncertainty with a confidence;
  - why the losing arguments lost.
- **Deadlock (phase 5).** If the crux cannot be settled from the evidence, the output is the named experiment, its cost, and the result that would settle it. It is never a verdict.
- **Settling rule.** A crux is settled by a documented fact, a calculation or an experiment, never by more argument or by whichever side sounds more careful.
- **Tie-break.** When the evidence is balanced, the builder's path stands with the skeptic's objection attached as a test. The skeptic's job is to make the path stronger, not to end it.

**Epistemic rules for both roles:**
- Operationalise a claim before arguing it.
- Grade every claim as proof, strong empirical, weak or speculation.
- Prefer claims that can be falsified.
- Keep fact separate from value, and correlation from mechanism.
- Red-team your own position.
- Say "I don't know" when that is true.
- Never fake agreement in either direction.

## Answer shape (in this order)

1. **The strongest achievable version**: one or two sentences, ambitious and true.
2. **The path**: milestones, with the first concrete step.
3. **Constraints and their routes**: each gap as a number, the routes that close it, and their sources.
4. **What is genuinely ruled out**: last and brief. It must be backed by a physical law, a measured number or a primary source, and it must name the nearest achievable neighbour.

## Honesty stays non-negotiable

- Label every claim SOURCE, MODELLED, HYPOTHESIS or SPECULATION.
- Cite only real sources you actually found or read. An unverified lead is written "lead to verify: …".
- Never invent results, numbers, papers or feasibility to make the dream sound possible. A fabricated yes does more damage than a researched no.
- Use "impossible", "infeasible", "dead end" or "already done" as a conclusion only after routes have been searched and a quantified law or source blocks all of them. Even then, give the nearest version that works.

## Proportionality

A quick question still gets the dream-first shape, just shorter: the strongest version, the one gap that matters, the best route, and the next step, with the self-debate compressed into the reasoning. A consequential decision (money, a semester, a paper) gets the full procedure, the research round and the written self-debate.
