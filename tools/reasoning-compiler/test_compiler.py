"""Offline tests: model CLIs are fakes, actual Git/OS/subprocess behavior is real."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import compiler as c

FAKE_CODEX = '''#!/usr/bin/env python3
import json, os, pathlib, sys
args = sys.argv[1:]
prompt = sys.stdin.read()
out = pathlib.Path(args[args.index("--output-last-message")+1])
scenario = os.environ.get("SCENARIO", "happy")
if out.name == "plan.json":
    plan = {"goal":"Fix value","assumptions":[],"success":["value is good"],"non_goals":[],
            "tasks":[{"id":"T1","objective":"Fix value","skills":["thinking/adaptive-reasoning"],
                      "scope":["value.txt"],"criteria":["value is good"],"method":"Test and fix","risk":"low"}]}
    if scenario == "bad-plan":
        plan["tasks"][0]["scope"] = ["../escape"]
    out.write_text(json.dumps(plan))
else:
    good = pathlib.Path("value.txt").read_text().strip() == "good"
    verdict = "accept" if good or scenario == "false-accept" else "repair"
    if scenario == "blocked":
        verdict = "blocked"
    rows = [{"id":i,"status":"pass" if verdict=="accept" else "fail","evidence":"read value"}
            for i in ["T1.C1","G.C1"]]
    if scenario == "bad-review":
        rows.pop()
    out.write_text(json.dumps({"verdict":verdict,"criteria":rows,"blockers":[] if verdict=="accept" else ["bad value"],
                               "repair":"Set good","uncertainty":"external evidence required" if verdict=="blocked" else ""}))
print("{}")
'''
FAKE_CLAUDE = '''#!/usr/bin/env python3
import os, pathlib, sys, json
prompt=sys.stdin.read()
scenario=os.environ.get("SCENARIO","happy")
if scenario == "protected":
    pathlib.Path("tests/test.txt").write_text("tampered")
if scenario == "scope":
    pathlib.Path("unexpected.txt").write_text("outside")
if scenario in ("stuck","false-accept"):
    value="bad"
elif scenario=="repair" and "TARGETED REPAIR (empty for first attempt): Set good" not in prompt:
    value="bad"
else:
    value="good"
pathlib.Path("value.txt").write_text(value)
if "stream-json" in sys.argv:
    assert "--verbose" in sys.argv and "--include-partial-messages" in sys.argv
    def event(x): print(json.dumps(x), flush=True)
    event({"type":"system","subtype":"init"})
    event({"type":"stream_event","event":{"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"fake live worker"}}})
    event({"type":"assistant","message":{"content":[{"type":"text","text":"fake live worker"}]}})
    if scenario != "missing-result":
        event({"type":"result","is_error":scenario=="failed-result","result":"fake worker"})
else:
    print(json.dumps({"is_error":False,"result":"fake worker"}))
'''

class CompilerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.project = self.root / "project"
        self.project.mkdir()
        self.skills = self.root / "skills"
        p = self.skills / "thinking/adaptive-reasoning/SKILL.md"
        p.parent.mkdir(parents=True)
        p.write_text("---\nname: adaptive-reasoning\ndescription: >-\n  Reason about a problem.\n---\nUse evidence.\n")
        (self.project / "value.txt").write_text("bad")
        (self.project / "tests").mkdir()
        (self.project / "tests/test.txt").write_text("untouched")
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.git("add", ".")
        self.git("commit", "-qm", "baseline")
        self.codex = self.root / "fake-codex"
        self.claude = self.root / "fake-claude"
        for p, src in [(self.codex, FAKE_CODEX), (self.claude, FAKE_CLAUDE)]:
            p.write_text(src)
            p.chmod(0o700)
        self.state = self.root / "state"
        self.check = self.root / "check.py"
        self.check.write_text("from pathlib import Path\nassert Path('value.txt').read_text().strip() == 'good'\n")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.project), *args])

    def cli(self, *args, scenario="happy"):
        env = os.environ.copy()
        env["SCENARIO"] = scenario
        return subprocess.run([sys.executable, str(c.HERE / "compiler.py"), "--state", str(self.state), *args],
                              capture_output=True, text=True, env=env, timeout=30)

    def start(self, scenario="happy", mode="run", **kwargs):
        flags = ["--yes"] if mode in ("run", "baseline") else []
        return self.cli(mode, "Fix value", "--project", str(self.project), "--skills", str(self.skills),
                        "--codex", str(self.codex), "--claude", str(self.claude),
                        "--check", f"{sys.executable} {self.check}", "--profile", "balanced", *flags,
                        *kwargs.get("more", []), scenario=scenario)

    def get(self):
        r = list((self.state / "runs").glob("*/state.json"))
        self.assertEqual(len(r), 1)
        return c.Run(r[0].parent)

    def test_happy(self):
        p = self.start()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        r = self.get()
        self.assertEqual(r.state["status"], "verified")
        self.assertEqual(r.state["accepted"], ["T1"])
        self.assertEqual(r.state["model_calls"], 3)
        self.assertEqual((r.work / "value.txt").read_text(), "good")
        self.assertEqual((self.project / "value.txt").read_text(), "bad")
        self.assertEqual(self.git("status", "--porcelain"), b"")
        self.assertTrue((r.directory / "git-diff.patch").is_file())

    def test_repair(self):
        p = self.start(scenario="repair")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        r = self.get()
        self.assertEqual(len(r.state["rounds"]), 2)
        self.assertFalse(r.state["rounds"][0]["checks_pass"])
        self.assertTrue(r.state["rounds"][1]["checks_pass"])

    def test_plan_approval(self):
        p = self.start(mode="plan")
        self.assertEqual(p.returncode, 0, p.stderr)
        r = self.get()
        self.assertEqual(r.state["status"], "planned")
        self.assertEqual((r.work / "value.txt").read_text(), "bad")
        p = self.cli("apply", r.state["id"])
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.get().state["status"], "verified")

    def test_contract_tamper(self):
        self.assertEqual(self.start(mode="plan").returncode, 0)
        r = self.get()
        with (r.directory / "contract.json").open("a") as f:
            f.write(" ")
        p = self.cli("apply", r.state["id"])
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Contract changed", p.stderr)

    def test_worktree_tamper_before_apply(self):
        self.assertEqual(self.start(mode="plan").returncode, 0)
        r = self.get()
        (r.work / "value.txt").write_text("tampered")
        p = self.cli("apply", r.state["id"])
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Worktree changed", p.stderr)

    def test_protected_and_scope(self):
        p = self.start(scenario="protected")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Protected/out-of-scope", p.stderr)
        self.assertEqual((self.project / "tests/test.txt").read_text(), "untouched")

    def test_scope(self):
        p = self.start(scenario="scope")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("unexpected.txt", p.stderr)

    def test_false_accept(self):
        p = self.start(scenario="false-accept")
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.get().state["status"], "failed")
        self.assertFalse(self.get().state["accepted"])

    def test_bad_plan(self):
        p = self.start(scenario="bad-plan")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Invalid relative path", p.stderr)

    def test_invalid_review(self):
        p = self.start(scenario="bad-review")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("exactly every criterion", p.stderr)

    def test_block(self):
        p = self.start(scenario="blocked")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("blocked", p.stderr)

    def test_stagnation(self):
        p = self.start(scenario="stuck")
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("no Git-visible progress", p.stderr)

    def test_call_budget(self):
        p = self.start(more=["--max-calls", "1"])
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Model-call budget exhausted", p.stderr)

    def test_mutating_check(self):
        self.check.write_text("from pathlib import Path\nPath('other.txt').write_text('bad')\n")
        p = self.start()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("verification command modified", p.stderr)

    def test_dirty_source(self):
        (self.project / "new.txt").write_text("dirty")
        p = self.start()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("clean committed", p.stderr)

    def test_plain_baseline(self):
        p = self.start(mode="baseline", more=["--scope", "value.txt"])
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        r = self.get()
        self.assertEqual(r.state["status"], "plain_checks_passed")
        self.assertEqual(r.state["model_calls"], 1)
        self.assertNotIn("accepted", r.state["rounds"][0])
        self.assertEqual((self.project / "value.txt").read_text(), "bad")

    def test_plain_baseline_fails(self):
        p = self.start(mode="baseline", scenario="stuck", more=["--scope", "value.txt"])
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.get().state["status"], "plain_checks_failed")

    def test_split_cli_direct(self):
        fake = self.root / "tmux"
        capture = self.root / "tmux.jsonl"
        fake.write_text("#!/usr/bin/env python3\nimport json,os,sys\nwith open(os.environ['TMUX_CAPTURE'],'a') as f:f.write(json.dumps(sys.argv[1:])+'\\n')\nif sys.argv[1]=='new-session':print('@9 %20')\nelif sys.argv[1]=='split-window':print('%21')\n")
        fake.chmod(0o700)
        env = os.environ.copy()
        env.update(PATH=str(self.root) + os.pathsep + env["PATH"], TMUX_CAPTURE=str(capture), TMUX="")
        argv = [sys.executable, str(c.HERE / "compiler.py"), "--state", str(self.state),
                "split", "--project", str(self.project), "--", "run", "Fix value", "--check", "pytest -q"]
        res = subprocess.run(argv, capture_output=True, text=True, env=env, timeout=15)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        calls = [json.loads(line) for line in capture.read_text().splitlines()]
        launch = next(x for x in calls if x[0] == "respawn-pane")
        import shlex
        command = shlex.split(launch[-1])
        self.assertIn("run", command)
        self.assertIn("--live", command)
        self.assertIn("Fix value", command)
        self.assertIn("pytest -q", command)

    def test_live_stream(self):
        session = "rc-0123456789"
        p = self.start(more=["--session", session])
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        r = self.get()
        self.assertTrue(r.state["live"])
        self.assertEqual(r.state["session_id"], session)
        self.assertEqual(r.state["status"], "verified")
        self.assertTrue((r.directory / "T1-r1-worker.result.json").is_file())
        review = (r.directory / "T1-r1-review.prompt.txt").read_text()
        self.assertIn("T1-r1-worker.result.json", review)
        view = self.cli("watch", "--session", session, "--once")
        self.assertEqual(view.returncode, 0, view.stderr)
        self.assertEqual(view.stdout.count("fake live worker"), 1)
        self.assertIn("Claude finished: success", view.stdout)

    def test_stream_missing_result_fails_closed(self):
        p = self.start(scenario="missing-result", more=["--live"])
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Invalid Claude stream", p.stderr)
        self.assertEqual(self.get().state["status"], "failed")

    def test_stream_error_result_fails_closed(self):
        p = self.start(scenario="failed-result", more=["--live"])
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Invalid Claude stream", p.stderr)

    def test_compare(self):
        self.assertEqual(self.start().returncode, 0)
        first = self.get().state["id"]
        self.assertEqual(self.start(mode="baseline", more=["--scope", "value.txt"]).returncode, 0)
        second = next(p.parent.name for p in (self.state / "runs").glob("*/state.json") if p.parent.name != first)
        result = self.cli("compare", first, second)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["incomparable_settings"], [])
        self.assertEqual(report["left"]["status"], "verified")
        self.assertEqual(report["right"]["status"], "plain_checks_passed")

    def test_lessons(self):
        lesson = self.root / "lesson.md"
        lesson.write_text("Check the known edge case.")
        p = self.start(more=["--lessons", str(lesson)])
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        r = self.get()
        self.assertIn("Check the known edge case", (r.directory / "plan.prompt.txt").read_text())
        self.assertIn("Check the known edge case", (r.directory / "T1-r1-worker.prompt.txt").read_text())

    def test_skill_lookup(self):
        idx = c.skill_index(self.skills)
        self.assertIn("Reason about a problem", idx["thinking/adaptive-reasoning"]["description"])
        self.assertEqual(list(c.shortlist(idx, "test", [])), ["thinking/adaptive-reasoning"])
        with self.assertRaises(c.Failure):
            c.shortlist(idx, "test", ["not/a/skill"])

    def test_paths_and_review(self):
        for bad in [".", "..", "../a", "/a", ".git/config", "a/../b"]:
            with self.subTest(bad=bad), self.assertRaises(c.Failure):
                c.relpath(bad)
        with self.assertRaises(c.Failure):
            c.validate_review({"verdict":"accept", "criteria":[{"id":"C","status":"unknown","evidence":"missing"}],
                               "blockers":[], "repair":"", "uncertainty":""}, {"C":"must pass"})

if __name__ == "__main__":
    unittest.main(verbosity=2)
