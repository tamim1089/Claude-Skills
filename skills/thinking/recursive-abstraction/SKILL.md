---
name: recursive-abstraction
description: >-
  Reason across implementation, mechanism, representation, rules, and meta-rules; detect self-reference and use disciplined recursive or diagonal constructions. Use when a literal solution is stuck, a proof concerns a class of objects, or changing the level of explanation may reveal a simpler design.
---

# Recursive Abstraction

## Workflow
1. Write the concrete problem and the observable acceptance test.
2. Build a short abstraction ladder: instance -> structure -> operation/rule -> rule about rules. At each jump, name what information was discarded, what invariant survives, and the map back down.
3. Choose a move:
   - Level switch: solve at the representation where the invariant is simplest, then map the answer to the original instance.
   - Self-application: only when the operation's domain includes its own encoding, apply it to that encoding; name the type or closure conditions.
   - Recursion: define the base case, decreasing measure or fixed-point conditions, and composition rule. Self-reference by itself does not establish termination or recursion.
   - Diagonal construction: when given an enumerated family and an admissible per-index difference, construct an object differing from item i at coordinate i. Prove membership in the target class and each difference before claiming escape.
4. Descend: produce a specific implementation, worked instance, or proof. Check the discarded information against original constraints.
5. Stop after two unsuccessful level changes or when the abstraction no longer changes a concrete decision. Return the blocked level, not speculation.

## Example
A validator is initially written for each configuration file. Abstract from files to a schema plus a single validator, then instantiate it on two conflicting configurations. If the schema itself may be invalid, define a meta-schema and check its assumptions independently; merely running the validator on itself proves nothing.

## Evidence and limits
Keep semantic, syntactic and implementation levels distinct. Do not invoke incompleteness unless the relevant formal system and hypotheses are established. A clever analogy is not a theorem. For goal-first exploration also see [heuristic-problem-solving](../heuristic-problem-solving/SKILL.md).

Inspired by Douglas Hofstadter, [Gödel, Escher, Bach](https://www.hachettebookgroup.com/titles/douglas-r-hofstadter/g%C3%B6del-escher-bach/9780465026562/), and Cantor's diagonal argument (1891). The workflow is an engineering adaptation.
