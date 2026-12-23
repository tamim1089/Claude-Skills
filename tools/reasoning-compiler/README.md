# Reasoning Compiler

A local, dependency-light engineering supervisor for Ubuntu/Linux. Explain the goal once; Codex compiles it into a constrained engineering contract, Claude implements one bounded task at a time, and the harness runs **your** checks before a fresh Codex reviewer accepts or rejects the result. This is a separate executable, not a prompt pasted into every session.

The repository's thinking skills are retrieved on demand. The user approves the compiled contract before any implementation. Nothing commits, pushes, deploys, installs model hooks, or modifies the original project automatically.

## Install

Requires Python 3.10+, Git, and current, authenticated Codex CLI and Claude Code. No pip packages, API keys in this script, or extra framework. The two CLIs use their own login/configuration and quotas.

```bash
git clone https://github.com/tamim1089/Claude-Skills.git ~/Claude-Skills
# If already cloned: git -C ~/Claude-Skills pull --ff-only
bash ~/Claude-Skills/tools/reasoning-compiler/install.sh
export PATH="$HOME/.local/bin:$PATH"
reasoning-compiler doctor
```

If the clone is elsewhere, use that path in the install command. The installer creates one symlink into the checkout; it refuses to overwrite an unrelated command. Add the PATH export to ~/.bashrc if needed. To uninstall, remove the symlink (the checkout and run evidence are unaffected).

## Live split screen (v1.2)

Install tmux once on Ubuntu:

```bash
sudo apt install tmux
# Update this checkout if you installed v1.0:
git -C ~/Claude-Skills pull --ff-only
```

From your actual project directory, start the two-pane console:

```bash
cd /path/to/your-project
reasoning-compiler split
```

**Left:** the real interactive Codex CLI, started with supervisor instructions. Talk to Codex normally; it will discuss the goal, select checks, compile a contract and request your approval before running it. If the nested compiler requires access outside Codex's sandbox, use normal approval only when you trust the action. The launcher never disables provider permissions.

**Right:** a live, read-only view of the Claude Code processes launched by the compiler. It shows public streamed assistant text, tool names/available file paths, task assignments, phase transitions and check exit codes. It is not a separate interactive Claude conversation or an internal reasoning trace; all prompts and edits remain controlled through the approved compiler contract. Output depends on the provider emitting stream events. Actual logs, including the complete JSONL Claude transcript and terminal result, are retained.

### Interactive Claude continuation and scrolling

Want to open the most recent Claude Code conversation in the original project rather than the read-only worker view?

```bash
reasoning-compiler split --project ~/Bogie --claude-continue
```

Use the actual case-sensitive path of your checkout (e.g., `~/bogie` if it is lowercase). Left: interactive Codex with native terminal scrollback (`--no-alt-screen`). Right: the real `claude -c` command, started in the specified project's Git root. It continues whichever Claude conversation is available for that directory under your configured account. If there is no matching prior conversation, Claude itself reports that. This interactive session is **independent** of the compiler's noninteractive supervised Claude worker; do not have both manually change the original project while compiling a plan. The supervised worker's real output remains available in the separate `worker-stream` tmux window (Ctrl+b then w, select worker-stream; use Ctrl+b then w again to return).

Mouse support is enabled only for this tmux session: scroll over either pane independently, click to focus, and drag the divider to resize. To enter terminal scrollback explicitly, focus the pane and press Ctrl+b then [; use Page Up/Down or arrows, then q or Escape to leave copy mode (depending on tmux key mode). Codex runs in inline mode for scrollback. Claude may handle scrolling itself while it has focus; tmux copy mode is available for terminal history. Existing global tmux settings are not changed.

You can skip the conversation and start the compiler directly in the left pane:

```bash
reasoning-compiler split -- run --goal-file ~/goal.md \
  --profile deep --check 'python3 -m pytest -q'
```

The direct mode shows Codex's public planning/review messages and tool activity in the left pane, with plan approval there; Claude streams in the right. Both modes use the same execution gates, worktree isolation and budgets as before. The view filters by split-session ID, so separate runs or other repositories do not leak into your display. All runs still appear in `reasoning-compiler list`.

**Controls:** use Ctrl+b then Left/Right to switch panes, Ctrl+b then d to detach without stopping a run. Use `tmux ls` and `tmux attach -t rc-...` to return (the launcher prints the session name). Never kill the tmux session during a running task; interrupt and inspect the compiler first. When both models are idle, you can close the session with `tmux kill-session -t rc-...`.

If tmux is not installed, the ordinary compiler remains usable. `reasoning-compiler doctor` reports tmux availability as optional. The split screen is a presentation feature, not a new security boundary or a promise of more intelligent reasoning.

## Recommended workflow

Start from a clean, committed Git project. Use a trusted check you already know how to run (install project dependencies beforehand as necessary **in the isolated worktree**, or provide a check that can use prepared dependencies). The worktree starts from HEAD, not from your ignored local files, virtualenv, .env or node_modules.

```bash
cd ~/your-project
reasoning-compiler run "Reduce peak memory while preserving numerical accuracy" \
  --check 'python3 -m pytest -q' \
  --check 'python3 /home/me/validation/solver_benchmark.py'
```

Replace both checks with real commands for your project. The second command illustrates an external benchmark: the benchmark must enforce the actual memory/accuracy thresholds and exit nonzero on failure; printing a number isn't enough. Commands are parsed into argv, not evaluated as shell expressions. Repeat --check for each. If you need a script with pipelines, author and review it yourself, then explicitly invoke it as a check. The tool never executes model-proposed commands.

For a longer conversation, save the goal/discussion in a text or Markdown file:

```bash
reasoning-compiler plan --goal-file ~/goal.md \
  --check 'python3 -m pytest -q' \
  --skill thinking/levers \
  --skill thinking/model-stress-testing

# The compiler prints the contract and run ID (and stores contract.json).
# Read it, then explicitly approve:
reasoning-compiler apply RUN_ID

reasoning-compiler list
reasoning-compiler status RUN_ID
```

The `run` command performs plan + interactive approval + execution. On noninteractive stdin it leaves a planned run without executing unless `--yes` was explicitly supplied. `plan` never implements; `apply` authorizes a specific stored contract. If you reject a plan, refine the goal and create a new one. Approved scope is frozen, not silently expanded mid-run.

### Profiles and controls

| Profile | Maximum tasks | Attempts per task | Model effort |
| --- | ---: | ---: | --- |
| lean | 1 | 2 | medium |
| balanced (default) | 4 | 3 | high |
| deep | 6 | 4 | high |

These are ceilings, not quotas. A simple goal should compile into one task. Global limits are stricter: default 18 model calls, 60 active subprocess minutes, and 600 seconds per subprocess. The limits count actual process time, not time you spend reading the plan. They are not guaranteed monetary/token caps; both providers bill or count quota according to their own systems.

```bash
reasoning-compiler run --goal-file ~/goal.md \
  --profile deep --budget 90 --max-calls 24 --step-timeout 900 \
  --check 'python3 -m unittest discover -q' \
  --protect fixtures/reference.json
```

Model selection uses your installed CLI defaults unless you set `--codex-model` / `--claude-model` (or RC_CODEX_MODEL / RC_CLAUDE_MODEL). Set the exact model identifiers available to your account; the compiler does not assume an Astra or Opus entitlement. `--effort` and `--claude-effort` override profile defaults; use values your selected models support. RC_CODEX and RC_CLAUDE can select installed CLI executables (also `--codex` / `--claude`). No fallback silently downgrades the model.

### Engineering workflow

1. **Goal contract:** inspect the project read-only; separate the goal, assumptions, hard constraints, non-goals, overall outcomes and individual task criteria. Avoid unnecessary abstractions and speculative optimization.
2. **Skill routing:** index actual SKILL.md frontmatter from this checkout; rank by lexical relevance, include a few verification/routing anchors and any user-required skills. Codex chooses 1–4 shortlisted methods per micro-task. Retain full selected skill snapshots and hashes. By default each skill contributes up to 14,000 characters to the worker prompt (explicit truncation); `--skill-chars` adjusts this. No loading all skills into every prompt.
3. **Approve:** present the JSON contract, including explicit file/directory scopes and evidence requirements. The contract hash and initial Git-visible snapshot prevent accidental changes between planning and execution.
4. **Execute Claude:** one fresh print-mode call per task/repair, with read and file edit tools only, no built-in Bash or MCP tools, and no permission bypass. Selected skill text plus the concrete task, criteria and evidence replace broad prompting.
5. **Deterministic gate:** run user-supplied checks before work (baseline) and after each attempt. Checks may fail at baseline if the task fixes a bug. No task is accepted until *all* checks pass. Checks must not alter Git-visible files. By default protect existing tests, CI, instruction/config paths and explicit file arguments to checks. To change tests deliberately, use --no-default-protect and explicit --protect paths, then review independently; prefer a separate trusted fixture or external held-out grader.
6. **Fresh review:** read-only Codex assesses the actual repository and test logs, not Claude's confidence. Each criterion needs an exact ID, pass/fail/unknown status and evidence. Reject contradictions or missing criteria. The final task also checks the global outcome.
7. **Repair:** pass only concrete findings and bounded log excerpts to Claude with the original contract. Stop on an unchanged failed repair, blocked criterion, timeout, out-of-scope edit, protected change, invalid model output, exhausted calls/attempts/time, or user interruption.
8. **Receipt:** retain goal, base commit, frozen contract/skills, prompts, process logs, check codes, reviewer findings, task acceptance and active durations in a private local run directory. The final diff is advisory; untracked files are listed in git-status.txt and remain in the worktree.

### Verified results versus claims

A `verified` receipt means every supplied command returned success and every declared criterion received an accepting review under the approved contract. It **does not prove** correctness, security, fairness, performance, or a theorem beyond the quality of those tests and reviewer evidence. A model can incorrectly accept a candidate and tests can omit important cases. Use external tests, known counterexamples, and real benchmarks. The tool cannot override model/provider restrictions or turn a model into a generally unbiased oracle.

### Regression memory

Do not automatically convert model failures into global rules. Review the saved run evidence, write only confirmed lessons with their applicability and verification method into a file, and pass it consciously on a future run:

```bash
reasoning-compiler run --goal-file ~/goal.md --lessons ~/reviewed-lessons.md \
  --check 'python3 -m pytest -q'
```

Both supervisor and executor receive those reviewed lessons as local project constraints. Nothing is learned silently or broadcast between projects.

### Worktree, integration and cleanup

Runs live under `$XDG_STATE_HOME/reasoning-compiler/runs` (default ~/.local/state/reasoning-compiler/runs). Use global --state before the subcommand to select another external directory. Each run has a detached worktree at an immutable recorded base SHA. No automatic commit or merge. Inspect status and changes in that directory, including untracked files; if satisfied, manually create a branch there and commit exactly the reviewed changes.

```bash
reasoning-compiler status RUN_ID
# Substitute the actual worktree path printed by status:
git -C /path/to/run/worktree status --short
git -C /path/to/run/worktree diff HEAD
git -C /path/to/run/worktree switch -c reviewed-ai-change
# Manually stage only the intended files and commit.
```

A failed or interrupted execution is terminal; the worktree and evidence stay available. Inspect or discard it before starting another run. There is no unsafe automatic replay of a partially executed task. To clean up a worktree you no longer need, use `git worktree remove /path/to/run/worktree` from the original repository once clean (never force-remove unreviewed changes). Logs can then be deleted manually if desired. The compiler never deletes user work.

### Privacy and safety boundary

Use only trusted repositories and explicitly approved checks. Git worktrees, permissions, path scopes, and post-action hashes are **not an OS security sandbox**. The model CLIs run with your account rights, may load their own configuration and hooks, and may access eligible files/network. Claude's tools are restricted and MCP is disabled for this invocation, but CLI settings and local hooks must themselves be trusted. Check programs execute candidate code as your Ubuntu user; use a dedicated disposable VM/container/account without credentials for untrusted code. The Git-visible snapshot does not cover ignored files, arbitrary external writes, or code side effects; scopes detect deviations after the fact, not before. The harness itself sends no analytics and makes no provider API requests directly; invoking the two CLIs sends prompts and eligible source/evidence to **both providers** under your credentials. Logs may contain private source, prompts, and command outputs; keep them private and don't put secrets in goals/check output.

## Evaluate the compiler against plain Claude

gstack's strongest lesson is to test the workflow rather than assume layering prompts works. Its published evaluations report gains on some bug-review tasks and high overhead or no measured gain on other tasks, including saturation of strong models. See [gstack README](https://github.com/garrytan/gstack), [gstack skill routing/contracts](https://github.com/garrytan/gstack/blob/main/docs/skill-routing-and-contracts.md) and [gstack-evals](https://github.com/garrytan/gstack-evals). We use the ideas of opt-in workflow, narrowly scoped review, output contracts, receipts and comparison against a simpler control; no gstack code or hooks are copied or installed.

Run both arms from the **same clean commit**, with the same goal, supplied checks, Claude model and effort; compare against independent held-out criteria:

```bash
reasoning-compiler run "Correct the parser's handling of blank lines" \
  --profile lean --check 'python3 /path/to/held_out_parser_tests.py'
reasoning-compiler baseline "Correct the parser's handling of blank lines" \
  --profile lean --scope src --check 'python3 /path/to/held_out_parser_tests.py'
reasoning-compiler compare COMPILER_RUN_ID BASELINE_RUN_ID
```

The baseline runs Claude once, without skill compilation, Codex review or repair, under the same executor tool restrictions. It reports **check pass/fail only**, not independently reviewed acceptance. The comparison prints recorded calls/time, status and incompatible settings; it is not a statistical proof or dollar-cost estimate. Repeat paired trials on a representative held-out set, record correctness, performance, false positives and time/cost from provider usage, and retain only methods with measured incremental value. See [Evaluation protocol](EVAL.md).

## Test and implementation

```bash
cd ~/Claude-Skills/tools/reasoning-compiler
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_compiler.py test_split_view.py
```

Tests use fake Codex/Claude executables and real Git worktrees, real check subprocesses and real persistent state. The split screen tests verify stream parsing, session isolation and tmux command construction; live provider/tmux display needs a local smoke test. The suite verifies orchestration, not real model quality. A live two-model smoke test requires your authenticated CLIs. See [Codex non-interactive repair loops](https://developers.openai.com/cookbook/examples/codex/build_iterative_repair_loops_with_codex) and [Claude Code CLI reference](https://code.claude.com/docs/en/cli-reference) for provider flags.
