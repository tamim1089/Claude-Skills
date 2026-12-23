---
name: model-stress-testing
description: >-
  Stress-test mathematical, causal, simulation, machine learning, and conceptual models against units, extreme cases, structural alternatives, and withheld evidence. Use when validating an equation, evaluating a research claim, checking a forecast, or assessing a design before trusting its outputs.
---

# Model Stress Testing

## Workflow
1. State purpose, target domain, assumptions, inputs, outputs, measurement process, and acceptance tolerances. Record the baseline and evidence supporting the structure.
2. Check dimensions and types: terms added must have compatible units; rates and stocks must be distinguished; constants and boundary conditions have defined domains. Unit consistency is necessary, not sufficient.
3. Derive extreme or limiting cases (zero, saturation, small/large input, symmetry, resource exhaustion) that are meaningful for the model. Predict behavior before observing outputs. Do not expect out-of-domain validity unless explicitly claimed.
4. Vary plausible parameters and initial conditions; record changes in the decision or quantity of interest. Then vary structure: feedback edges, functional forms, omitted mechanisms, errors, alternative causal graphs, or boundary definitions. Distinguish parameter uncertainty from model-form uncertainty.
5. Contrast competing models using predictions on data not used to fit them when feasible. Identify tests where predictions disagree, use independent controls, and predefine the decision rule for confirmatory tests.
6. Trace failures back to assumptions, data, numerical implementation, or the target domain. Revise and re-test previously passing cases. Never hide a failed test or tune on held-out data and still call it held out.

## Output
Test matrix (assumption, intervention/case, predicted result, observed result, pass/fail/unknown, decision implication), revised scope, uncertainty and evidence needed. Do not label a model correct merely because it fits historical data.

## Example
For a queue model, check arrival and service rate units, zero arrivals, near-saturation and overloaded cases. Compare independent-arrival and burst-arrival models using held-out traces. Agreement on average waiting time can conceal divergent tail predictions.

Adapted from John Sterman, [Business Dynamics](https://mitmgmtfaculty.mit.edu/jsterman/business-dynamics/) and [All Models Are Wrong](https://www.mit.edu/~jsterman/All_Models_Are_Wrong_%28SDR%29.pdf). For designed interventions use [experimental-design](../../research/experimental-design/SKILL.md).
