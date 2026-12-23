---
name: complexity-decomposition
description: >-
  Break a complex system into nearly decomposable, testable components using coupling, timescales, interfaces, stable intermediate states, and explicit satisficing criteria. Use for large codebases, system architecture, engineering research, learning difficult subjects, or an overloaded plan.
---

# Complexity Decomposition

## Workflow
1. Establish the whole-system goal, acceptance criteria, constraints, and boundary. List components and draw dependencies; distinguish data, control, shared state, resource, and causal couplings.
2. Group strongly coupled elements and expose weaker links between groups. Document why the separation is plausible, the relevant timescale, and interactions it omits. For each proposed interface write its contract and a test.
3. Solve a small viable horizontal slice before adding layers. Each intermediate milestone must run, demonstrate an invariant, or produce independently usable evidence; avoid a long chain of untestable partial builds.
4. Within a group, solve local constraints. Between groups, model coupling, coordinate shared resources and reconcile interface assumptions. Quantify or bound approximation error where feasible.
5. Integrate progressively. Test cross-group failures, concurrency, feedback, boundary conditions, and whole-system performance. If coupling dominates, merge groups or change interfaces rather than pretending they are independent.
6. Satisfice only against explicit thresholds: correctness, constraints, cost, risk and acceptable uncertainty. Compare with a simple integrated baseline. Stop optimizing when thresholds are demonstrated or when the next test costs more than its plausible decision value; report unmet thresholds.

## Example
An analysis engine has geometry ingestion, a solver, and rendering. Treat their interfaces separately only if geometry representations and solver tolerances can be specified without hidden rendering dependencies. Test a complete small model, measure memory and numerical error, then grow it. A component-level success alone is not system-level success.

## Output
Dependency graph, coupling rationale, contracts, viable milestones, local tests, integration tests, unresolved risks and stop criteria. Load [systems-thinking](../systems-thinking/SKILL.md) when feedback or long delays are dominant.

Sources: Herbert Simon, [The Sciences of the Artificial](https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/) and [The Architecture of Complexity (1962)](https://www.andrew.cmu.edu/course/15-440/assets/READINGS/simon-architecture-of-complexity-1962.pdf). Approximate independence is a hypothesis, not an assumption of exact isolation.
