# Choose what the mathematics has to do

| Job | Candidate form | Verification |
| --- | --- | --- |
| Name a measured object | Function, estimand, distribution, geometric object or equivalence class | Domain, units, indexing, invariance and edge cases |
| Express a mechanism | Recurrence, conservation equation, probabilistic dependency, operator or state transition | Inspect signs, boundary conditions and a worked step |
| State a criterion | Objective with constraints, metric or decision rule | Relate the written objective to the code and examiner's interpretation |
| Expose a useful limit | Theorem, proposition, construction or counterexample | Quantifiers, assumptions, logical dependency and proof |
| Make a procedure repeatable | Pseudocode, actual minimal code, trace or typed specification | Inputs, outputs, loop/termination assumptions, exact correspondence |
| Explain through a picture | Diagram with a named object, comparison or operation | Labels point to the same mathematical objects and show direction or scale faithfully |

## A distinction expressed compactly

Let \(L(h,b)\) be the loss after ablating component \(h\) and allowing \(b\) recovery steps. Let \(L_0(b)\) be the loss of a matched intact control at the same budget. Define \(\Delta_h(b)=L(h,b)-L_0(b)\). Immediate excess loss is \(\Delta_h(0)\), and the residual excess loss at budget \(B\) is \(\Delta_h(B)\). Write out what is updated and how losses are estimated. If the intact control does not train or the budget differs, say what counterfactual the comparison represents. Avoid equating residual loss within a finite budget with absolute necessity. A small trace can establish how the measurement works before the study makes an empirical claim.

## Tools

Start with the project's mathematics. Hand-check a small case. Python exact arithmetic, NumPy or [SymPy](https://docs.sympy.org/) can evaluate or simplify terms. Use numerical tests to probe conditioning and counterexamples. For existing formal work use the appropriate checker, such as [Lean](https://lean-lang.org/learn/), Rocq, Isabelle or Z3 for a suitably encoded fragment. Keep the exact statement and assumptions visible even if a tool checks it. A solver result depends on the encoding. Use LaTeX or Typst math, MathJax or KaTeX for suitable HTML, and TikZ or a semantic SVG when a geometric relation needs a drawing. Check actual render at distribution size.

[Knuth, Larrabee and Roberts, Mathematical Writing](https://www-cs-faculty.stanford.edu/~knuth/klr.html)
