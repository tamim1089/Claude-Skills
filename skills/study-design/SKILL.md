---
name: study-design
description: Design and audit empirical research, simulations, benchmarks, ablations, qualitative evaluations, or human studies. Use for a claim that needs evidence, experiment planning, protocol checks, statistical analysis, or when results are unavailable or incomplete.
---
# Study design and inference

Start with the exact claim and its strongest plausible rival. State what would differ under each explanation and choose the cheapest comparison that can tell them apart. Identify the unit that varies independently, the population or cases being described, the intervention or exposure, the outcome and the comparison rule. Use [design patterns](references/design-patterns.md) for the evidence type.

Use comparable data, preprocessing, evaluation and budgets. Justify exceptions and make them visible. Record selection, exclusions, tuning and missing runs. Check dependencies within runs, seeds, participants, specimens, tasks or clusters before pooling. For observational work, describe what identifies the association or causal effect. For theoretical work, use `mathematical-exposition` to establish the result and use experiments for narrower supplementary questions.

Keep plans, pilots and confirmed outcomes clearly distinguishable. Derive reported values from traceable logs, data or calculations. Report uncertainty in terms suited to the sampling design and distinguish effect magnitude from the strength of evidence. Explain inconclusive, negative and heterogeneous results in the same terms as positive ones. Say exactly which behaviors were measured and where the study has no leverage.

Follow applicable venue and discipline requirements from verified sources. Ethics or consent status comes from actual project records. For figures, hand off units, denominators, grouping, uncertainty definitions, example selection and raw provenance. For a study not run, deliver the design or explicitly bounded draft, leaving numerical results pending.
