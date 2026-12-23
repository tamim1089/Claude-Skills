---
name: anomaly-driven-discovery
description: >-
  Turn surprising observations, systematic failures, and conflicting research findings into testable hypotheses; cluster anomalies, expose hidden assumptions, and compare frameworks without prematurely declaring a paradigm shift. Use for research discovery, debugging, model failures, or unexplained benchmark behavior.
---

# Anomaly Driven Discovery

## Workflow
1. Define the expected prediction and its domain before interpreting the observation. Record the raw observation, uncertainty, provenance, and what differs.
2. Audit artifacts: reproduce the result, check instrumentation, data leakage, preprocessing, implementation errors, and baseline definitions. Distinguish genuine unexplained residuals from measurement errors.
3. Build an anomaly ledger: observation, expected value or behavior, magnitude or uncertainty, reproduction status, affected assumptions, alternative explanations, and cheapest discriminating test.
4. Cluster anomalies by a shared violated assumption or mechanism, not merely visual similarity. Inspect non-anomalous controls and counterexamples to the cluster.
5. Form at least two competing explanations when warranted: a local repair to the current model and a structurally different explanation. For each state a prediction that risks being wrong and specify where the alternatives disagree.
6. Run the least expensive discriminating test. Track replication, failed predictions, and unexplained cases. Compare changes in predictive scope, parsimony, accuracy and testability. Retain a useful existing framework until an alternative earns its advantage.

## Example
Several transformer ablations disagree with a head-importance ranking. First verify that the interventions and metrics match. Then compare redundant-path compensation against a metric artifact using distinct predictions and held-out interventions. A disagreement alone establishes neither explanation; record null and contradictory results.

## Output
Anomaly ledger, competing mechanisms, predictions, test plan and evidence status; separate established results from conjectures. If the anomaly is not reproducible, report that instead of deriving a theory. Use [model-stress-testing](../model-stress-testing/SKILL.md) to challenge candidate mechanisms and [experimental-design](../../research/experimental-design/SKILL.md) for confirmatory studies.

Inspired by Thomas Kuhn, [The Structure of Scientific Revolutions](https://press.uchicago.edu/ucp/books/book/chicago/S/bo13179781.html), and Karl Popper, [The Logic of Scientific Discovery](https://www.routledge.com/Logic-of-Scientific-Discovery/Popper/p/book/9780415278447). Anomalies can motivate research; they do not automatically overturn a paradigm.
