# Evaluation protocol: does the compiler earn its overhead?

An engineering harness is a hypothesis, not a capability claim. The unit test suite checks deterministic orchestration. Run this controlled evaluation before claiming real reasoning or performance improvements.

## Before running

- Freeze repository commits, held-out tasks, exact goals, both model versions, provider effort settings, check commands and hardware. Use disposable worktrees or externally isolated sandboxes with no secrets.
- Include at least four strata: ordinary bugs, ambiguous/research tasks with checkable hypotheses, complex architecture tasks, and performance tasks with numerical tolerances. Include several no-op/already-correct cases and hard negative cases. Do not pick only work where the compiler succeeded.
- Create held-out graders independent of the executor. Use assertions, numerical tolerances, security regression fixtures, reference implementations or human experts blind to treatment; for performance, warm up and repeat, report hardware and variance. Avoid a model's self-report as the outcome.
- Prespecify primary success (e.g., all frozen grader tests pass); secondary results (false accepts, false blockers, model calls, time, tokens/dollars from CLI/provider logs, memory/runtime of artifact, human review time). Specify the minimum quality gain that justifies additional cost and stopping criteria before looking at results.

## Paired trial

1. From the same base, run the compiler with the frozen goal/checks and a chosen profile.
2. From the same base, run the plain baseline with the same goal/checks, scope, Claude model and effort. Alternate order across tasks or randomize order; do several repetitions to observe variance. A second useful control is plain Claude plus one fresh Codex review, using equivalent budgets.
3. Keep the worktree/receipt of every trial, including timeouts and errors. Do not fix a candidate after seeing held-out results. Grade the final artifacts blind where possible.
4. Use the comparison command to retrieve recorded run metadata. Separately run frozen hidden tests or expert assessment, since a pass from the supplied checks and a model critic is not independent ground truth.
5. Compare paired differences and uncertainty intervals, including failures. Report sample sizes, model versions, the compute/time/cost ratio, false blocks, and the number of tasks for which each method actually improves outcomes; do not present one successful example as proof.

## Keep or remove a method

Retain a skill or extra review stage only if it makes a measurable difference on tasks where it is intended to help, within cost/risk limits. When plain models already solve tasks reliably, prefer the lean profile or plain execution. Investigate false blockers and failed checks before adding more prompts. Freeze changes and run a fresh held-out confirmation before claiming improvement.

This protocol is inspired by gstack's public evaluation and ablation discipline. No real-provider results for this compiler have been measured by the offline test suite.
