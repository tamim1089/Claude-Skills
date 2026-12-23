---
name: adaptive-reasoning
description: >-
  Route a substantive task to the smallest useful combination of thinking skills, choose evidence and stopping gates, detect stalled reasoning, and change method when warranted. Use for open-ended research, difficult engineering, exams, ambiguous projects, or repetitive failed attempts; avoid loading every skill on routine tasks.
---

# Adaptive Reasoning

## Route by the actual obstacle
First state the user's goal, deliverable, available evidence, constraints, time/compute budget, and a concrete success test. Decide whether the task is straightforward; if so solve and verify directly. For complex work select one primary method and one independent check, loading their full SKILL.md only when needed.

| Obstacle | Primary skill | Companion/check |
| --- | --- | --- |
| Unknown goal or question | goal-truth / question-formulation | climb-and-branch |
| Unfamiliar problem or stalled derivation | heuristic-problem-solving | recursive-abstraction |
| Representation hides the mechanism | recursive-abstraction | heuristic-problem-solving |
| Many coupled pieces | complexity-decomposition | systems-thinking |
| Feedback, time delays, unintended effects | systems-thinking | model-stress-testing |
| Surprising residuals or research anomalies | anomaly-driven-discovery | experimental-design |
| Competing claims or disagreement | adversarial-truth-debate | model-stress-testing |
| Need a major efficiency or design shift | levers | polymath |
| Exam preparation under a deadline | heuristic-problem-solving | independent worked questions, error log |

## Control loop
1. Set a small working budget and a measurable intermediate check. Write the chosen method and why it fits.
2. Apply it until there is a concrete result, actionable failure, or missing prerequisite. Check against real inputs, tests, counterexamples, or source evidence. For exam learning, teach the concept, generate representative questions, attempt them without notes, diagnose errors, and repeat on new questions; do not confuse recognition with recall.
3. If the check fails, classify the failure: bad assumption, wrong level, missing evidence, coupling, or flawed execution. Switch to the matching method rather than repeating the same prompt.
4. Stop when acceptance criteria are met, time runs out, or the next step needs unavailable evidence/permission. Do not invent test results, repeat indefinitely, or load every method. Report remaining uncertainty and the smallest next action.

## Example
A researcher observes that an intervention ranking disagrees across tasks. Start with anomaly discovery to reproduce and cluster the disagreements, then design a discriminating test. If the test exposes a wrong metric, change the metric and rerun independent checks; do not switch to brainstorming unrelated architectures.

## Relationships
Load existing skills by their names in the table (or read their files when no skill loader is available). Use [levers](../levers/SKILL.md) for candidate generation; use [model-stress-testing](../model-stress-testing/SKILL.md) for verification. The router is an original synthesis of the repository's methods, not a claim that prompting increases a model's inherent capabilities.
