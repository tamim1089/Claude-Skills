---
name: heuristic-problem-solving
description: >-
  Solve unfamiliar or stuck problems with Pólya-inspired heuristics: work backward, relax constraints, solve auxiliary problems, and check the solution. Use for mathematics, engineering, debugging, exam problems, or a design whose direct approach has failed.
---

# Heuristic Problem Solving

## Workflow
1. **Understand:** restate the unknown, known quantities, conditions, units, and success test. Draw or instantiate a tiny example. Separate facts from assumptions and identify what is missing.
2. **Choose a heuristic:** select two moves whose mechanism fits the obstacle, not a random catalog of tricks.
   - Work backward: start from the desired result and find necessary prerequisites; check that the reversed steps are sufficient.
   - Relax a constraint: solve the easier case, restore the constraint, and identify what breaks.
   - Solve an auxiliary problem: find a smaller, neighboring, or already solved problem that provides a lemma, invariant, component, or reduction.
   - Change representation: diagram, algebra, graph, table, simulation, or a constructive example.
   - Generalize or specialize: find the invariant in a simpler instance, then test its extension.
3. **Execute:** translate the chosen move into a derivation, algorithm, or minimal experiment; state assumptions and check each transition.
4. **Look back:** independently check the result against the original conditions, including an edge case. Compare effort with the alternative move; record the reusable pattern.

## Output
Unknown and constraints; two candidate moves and their rationale; solution or partial result; independent check; transferable insight. If neither move progresses, identify the specific blocked premise and switch representation or ask for the missing fact.

## Example
For a shortest-path question with a hard constraint on usable edges, first remove that constraint and solve the ordinary graph; use the relaxed solution as a lower bound, then reintroduce valid edges or augment the state. A relaxed optimum is not the constrained answer unless it also satisfies the original constraint.

## Boundaries
Do not enumerate every heuristic or claim a proof from patterns in examples. On routine questions, apply only the relevant move. For many tightly coupled subproblems load [complexity-decomposition](../complexity-decomposition/SKILL.md); for an experimental claim use [model-stress-testing](../model-stress-testing/SKILL.md).

Adapted from George Pólya, [How to Solve It](https://press.princeton.edu/books/paperback/9780691164076/how-to-solve-it), not a verbatim reproduction.
