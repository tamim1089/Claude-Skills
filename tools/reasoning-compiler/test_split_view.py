"""Offline viewer and tmux launch tests; no live provider or tmux required."""
import io
import json
import os
from pathlib import Path
import shlex
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import split_view as v


class ViewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.stream = io.StringIO()

    def tearDown(self):
        self.tmp.cleanup()

    def emit(self, text, end="\n"):
        self.stream.write(text + end)

    def test_partial_lines_and_utf8(self):
        p = self.root / "log"
        data = (json.dumps({"type": "assistant", "text": "héllo"}, ensure_ascii=False) + "\n").encode()
        cut = data.index("é".encode()) + 1
        p.write_bytes(data[:cut])
        reader = v.JsonTail(p)
        self.assertEqual(reader.poll(), [])
        with p.open("ab") as f:
            f.write(data[cut:])
        self.assertEqual(reader.poll(), [{"type": "assistant", "text": "héllo"}])
        self.assertEqual(reader.poll(), [])
        with p.open("ab") as f:
            f.write(b'{"type":"result"}')
        self.assertEqual(reader.poll(), [])
        self.assertEqual(reader.poll(final=True), [{"type": "result"}])

    def test_claude_text_and_tool_deduplication(self):
        renderer = v.ClaudeView(self.emit)
        renderer.feed({"type":"stream_event","event":{"type":"message_start"}})
        renderer.feed({"type":"stream_event","event":{"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"Hi "}}})
        renderer.feed({"type":"stream_event","event":{"type":"content_block_delta","index":0,"delta":{"type":"text_delta","text":"there"}}})
        renderer.feed({"type":"stream_event","event":{"type":"content_block_stop","index":0}})
        tool = {"type":"tool_use","id":"abc","name":"Read","input":{}}
        renderer.feed({"type":"stream_event","event":{"type":"content_block_start","index":1,"content_block":tool}})
        renderer.feed({"type":"assistant","message":{"content":[{"type":"text","text":"Hi there"},tool,{"type":"thinking","thinking":"PRIVATE"}]}})
        renderer.feed({"type":"result","is_error":False})
        out = self.stream.getvalue()
        self.assertEqual(out.count("Hi there"), 1)
        self.assertEqual(out.count("[tool] Read"), 1)
        self.assertNotIn("PRIVATE", out)

    def test_full_assistant_without_partials(self):
        renderer = v.ClaudeView(self.emit)
        renderer.feed({"type":"assistant","message":{"content":[{"type":"text","text":"A normal answer"}]}})
        self.assertIn("A normal answer", self.stream.getvalue())

    def test_sanitizes_terminal_escape(self):
        source = "hello\x1b]52;c;evil\x07\x1b[31mred\x1b[0m\x00"
        self.assertEqual(v.safe_text(source), "hellored")

    def test_result_requires_exactly_one_success(self):
        f = self.root / "stdout"
        for payload in [
            '{"type":"assistant"}\n',
            '{"type":"result","is_error":true}\n',
            '{"type":"result","is_error":false}\n{"type":"assistant"}\n',
        ]:
            f.write_text(payload)
            with self.assertRaises(v.ViewError):
                v.claude_result(f)
        f.write_text('{"type":"assistant"}\n{"type":"result","is_error":false,"result":"done"}\n')
        self.assertEqual(v.claude_result(f)["result"], "done")

    def test_monitor_only_same_session(self):
        for run, session in [("r1","rc-0123456789"),("r2","rc-9876543210")]:
            p = self.root / "runs" / run
            p.mkdir(parents=True)
            (p / "state.json").write_text(json.dumps({"session_id":session,"events":[{"tag":"T1-r1-worker","kind":"claude","code":0}],"status":"verified","message":"done"}))
            (p / "T1-r1-worker.stdout").write_text(json.dumps({"type":"assistant","message":{"content":[{"type":"text","text":f"output {run}"}]}}) + "\n")
        monitor = v.WorkerMonitor(self.root, "rc-0123456789", self.emit)
        monitor.tick()
        monitor.tick()
        out = self.stream.getvalue()
        self.assertEqual(out.count("output r1"), 1)
        self.assertNotIn("output r2", out)
        self.assertEqual(out.count("exit 0"), 1)

    def test_codex_public_events_only(self):
        renderer = v.CodexView(self.emit)
        renderer.feed({"type":"item.completed","item":{"type":"reasoning","text":"PRIVATE"}})
        renderer.feed({"type":"item.completed","item":{"type":"agent_message","text":"actual response"}})
        self.assertIn("actual response", self.stream.getvalue())
        self.assertNotIn("PRIVATE", self.stream.getvalue())

    def test_split_command_quoting_and_session(self):
        goal = "parse '; touch /tmp/never; echo '"
        left, right = v.split_commands("/usr/bin/python3", "/path with spaces/compiler.py",
                                        "/local/state", "/my project", "rc-0123456789", None,
                                        ["run", goal, "--check", "pytest -q"])
        self.assertIn(goal, left)
        self.assertIn("--live", left)
        self.assertEqual(shlex.split(shlex.join(left)), left)
        self.assertEqual(shlex.split(shlex.join(right)), right)
        interactive, _ = v.split_commands("python3", "/p/compiler.py", "/state", "/project",
                                          "rc-0123456789", "/usr/bin/codex", [])
        self.assertEqual(interactive[0], "/usr/bin/codex")
        self.assertEqual(interactive[1], "--no-alt-screen")
        self.assertIn("explicit approval", interactive[2])
        self.assertIn("--session rc-0123456789 --live", interactive[2])

    def test_tmux_launch_parameters(self):
        calls = []
        def fake_run(argv, **kwargs):
            calls.append(argv)
            result = {"new-session":"@7 %15\n","split-window":"%16\n"}.get(argv[1], "")
            return subprocess.CompletedProcess(argv, 0, stdout=result, stderr="")
        with patch.object(v.sp, "run", side_effect=fake_run), patch.dict(os.environ, {"TMUX":""}):
            v.launch("/state", "/project", "/p/compiler.py", [], codex="/bin/codex",
                     tmux="/bin/tmux", session="rc-0123456789")
        commands = [a[1] for a in calls]
        self.assertIn("split-window", commands)
        self.assertIn("respawn-pane", commands)
        self.assertEqual(commands[-1], "attach-session")
        self.assertTrue(any("pane-border-status" in x and "@7" in x for x in calls))
        self.assertTrue(any("CLAUDE | Worker" in x for x in calls))
        self.assertTrue(any(x[1:] == ["set-option", "-t", "rc-0123456789", "mouse", "on"] for x in calls))

    def test_interactive_claude_continuation(self):
        calls = []
        def fake_run(argv, **kwargs):
            calls.append(argv)
            result = {"new-session":"@7 %15\n","split-window":"%16\n",
                      "new-window":"@8 %17\n"}.get(argv[1], "")
            return subprocess.CompletedProcess(argv, 0, stdout=result, stderr="")
        with patch.object(v.sp, "run", side_effect=fake_run), patch.dict(os.environ, {"TMUX":""}):
            v.launch("/state", "/home/hex/Bogie", "/p/compiler.py", [], codex="/bin/codex",
                     tmux="/bin/tmux", session="rc-0123456789",
                     claude_continue=True, claude="/bin/claude")
        right = next(x for x in calls if x[1] == "split-window")
        self.assertEqual(shlex.split(right[-1]), ["/bin/claude", "-c"])
        self.assertIn("/home/hex/Bogie", right)
        stream = next(x for x in calls if x[1] == "new-window")
        self.assertIn("worker-stream", stream)
        self.assertIn("watch", shlex.split(stream[-1]))
        left = next(x for x in calls if x[1] == "respawn-pane")
        self.assertIn("--no-alt-screen", shlex.split(left[-1]))
        self.assertIn("not the supervised worker", shlex.split(left[-1])[-1])
        self.assertTrue(any(x[1] == "select-window" and "@7" in x for x in calls))


if __name__ == "__main__":
    unittest.main(verbosity=2)
