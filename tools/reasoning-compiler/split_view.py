"""Live, read-only terminal views for the compiler (no model calls here)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess as sp
import sys
import time
import uuid


class ViewError(RuntimeError):
    pass


# Strip terminal control sequences, including OSC clipboard/title operations.
ANSI = re.compile(r"\x1b(?:\[[0-?]*[ -/]*[@-~]|\][^\x07\x1b]*(?:\x07|\x1b\\)|.)")
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")


def safe_text(value, limit=4000):
    if not isinstance(value, str):
        return ""
    text = CONTROL.sub("", ANSI.sub("", value))
    return text[:limit] + ("…" if len(text) > limit else "")


def terminal(text, end="\n"):
    print(safe_text(text, 16000), end=end, flush=True)


class JsonTail:
    """Read appended complete JSONL records; never interpret a partial line."""
    def __init__(self, path):
        self.path = Path(path)
        self.offset = 0
        self.pending = b""

    def poll(self, final=False):
        try:
            with self.path.open("rb") as f:
                if f.seek(0, os.SEEK_END) < self.offset:
                    self.offset, self.pending = 0, b""
                f.seek(self.offset)
                data = f.read(1024 * 1024)
                self.offset = f.tell()
                eof = self.offset == f.seek(0, os.SEEK_END)
        except OSError:
            return []
        lines = (self.pending + data).split(b"\n")
        self.pending = lines.pop()
        if final and eof and self.pending:
            lines.append(self.pending)
            self.pending = b""
        items = []
        for line in lines:
            if not line.strip():
                continue
            try:
                item = json.loads(line)
                if isinstance(item, dict):
                    items.append(item)
            except (ValueError, UnicodeError):
                # Raw transcript remains on disk; don't execute or display malformed JSON.
                continue
        return items


class ClaudeView:
    """Render public assistant text and tool activity, never reasoning blocks."""
    def __init__(self, emit=terminal):
        self.emit = emit
        self.partial = {}
        self.tools = set()
        self.tool_paths = set()
        self.text_open = False

    def line(self, value):
        if self.text_open:
            self.emit("")
            self.text_open = False
        self.emit(value)

    def content(self, value):
        if value:
            self.emit(value, end="")
            self.text_open = True

    def tool(self, block):
        key = block.get("id") or (block.get("name"), str(block.get("input", {}))[:300])
        if key not in self.tools:
            self.tools.add(key)
            self.line("[tool] " + safe_text(block.get("name"), 100))
        data = block.get("input")
        if isinstance(data, dict):
            path = data.get("file_path") or data.get("path")
            if isinstance(path, str) and (key, path) not in self.tool_paths:
                self.tool_paths.add((key, path))
                self.line("       " + safe_text(path, 500))

    def feed(self, record):
        typ = record.get("type")
        if typ == "system" and record.get("subtype") == "init":
            self.line("[Claude session started]")
        elif typ == "stream_event":
            event = record.get("event", {})
            if not isinstance(event, dict):
                return
            kind = event.get("type")
            index = event.get("index", 0)
            if not isinstance(index, int):
                return
            if kind == "message_start":
                self.partial = {}
            elif kind == "content_block_start":
                block = event.get("content_block", {})
                if not isinstance(block, dict):
                    return
                if block.get("type") == "text":
                    text = safe_text(block.get("text"))
                    self.partial[index] = text
                    self.content(text)
                elif block.get("type") == "tool_use":
                    self.tool(block)
            elif kind == "content_block_delta":
                delta = event.get("delta", {})
                if isinstance(delta, dict) and delta.get("type") == "text_delta":
                    text = safe_text(delta.get("text"))
                    self.partial[index] = self.partial.get(index, "") + text
                    self.content(text)
            elif kind == "content_block_stop" and self.text_open:
                self.emit("")
                self.text_open = False
        elif typ == "assistant":
            message = record.get("message", {})
            blocks = message.get("content", []) if isinstance(message, dict) else []
            if not isinstance(blocks, list):
                return
            # Completed messages often repeat partial text. Use the streamed prefix
            # to avoid emitting the same answer twice.
            streamed = "".join(self.partial.values())
            for block in blocks:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "text":
                    text = safe_text(block.get("text"), 16000)
                    if streamed and text.startswith(streamed):
                        text = text[len(streamed):]
                        streamed = ""
                    elif streamed and streamed.startswith(text):
                        streamed = streamed[len(text):]
                        text = ""
                    if text:
                        self.line(text)
                elif block.get("type") == "tool_use":
                    self.tool(block)
            self.partial = {}
        elif typ == "user":
            message = record.get("message", {})
            blocks = message.get("content", []) if isinstance(message, dict) else []
            if isinstance(blocks, list):
                for block in blocks:
                    if isinstance(block, dict) and block.get("type") == "tool_result":
                        self.line("[tool result] " + ("error" if block.get("is_error") else "returned"))
        elif typ == "result":
            self.line("[Claude finished: " + ("error" if record.get("is_error") is not False else "success") + "]")
            # The final report is retained separately; do not duplicate streamed output.


class CodexView:
    def __init__(self, emit=terminal):
        self.emit = emit

    def feed(self, record):
        typ = record.get("type")
        if typ == "item.started":
            item = record.get("item", {})
            if isinstance(item, dict) and item.get("type") == "command_execution":
                self.emit("[Codex tool] " + safe_text(item.get("command"), 500))
        elif typ == "item.completed":
            item = record.get("item", {})
            if isinstance(item, dict) and item.get("type") == "agent_message":
                self.emit(safe_text(item.get("text"), 12000))
        elif typ in ("turn.failed", "error"):
            self.emit("[Codex reported an error; see raw transcript]")


def follow_codex(path, stop, emit=terminal):
    reader, view = JsonTail(path), CodexView(emit)
    while not stop.wait(0.12):
        for item in reader.poll():
            view.feed(item)
    # A large transcript can take multiple reads. Drain after the process exits.
    while True:
        old = reader.offset
        for item in reader.poll(final=True):
            view.feed(item)
        if reader.offset == old:
            break


def claude_result(path):
    """Exactly one terminal result; no success from assistant/tool messages."""
    result = None
    with Path(path).open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            item = json.loads(line)
            if not isinstance(item, dict):
                raise ViewError("Malformed Claude stream event.")
            if result is not None:
                raise ViewError("Unexpected Claude event after terminal result.")
            if item.get("type") == "result":
                result = item
    if result is None or result.get("is_error") is not False:
        raise ViewError("Claude stream did not end with a successful result.")
    return result


class WorkerMonitor:
    """Watch only runs belonging to one split session."""
    def __init__(self, state, session, emit=terminal):
        self.state = Path(state)
        self.session = session
        self.emit = emit
        self.status = {}
        self.events = {}
        self.readers = {}

    def tick(self):
        for path in sorted((self.state / "runs").glob("*/state.json")):
            try:
                s = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if not isinstance(s, dict) or s.get("session_id") != self.session:
                continue
            run = str(path.parent.name)
            events = s.get("events", [])
            for event in events:
                tag = event.get("tag", "")
                if not isinstance(tag, str) or not re.fullmatch(r"[a-zA-Z0-9_-]+", tag):
                    continue
                key = (run, tag)
                kind, code = event.get("kind"), event.get("code")
                if key not in self.events:
                    self.emit(f"\n[{run} / {tag}] {kind} started")
                    self.events[key] = None
                if kind == "claude":
                    if key not in self.readers:
                        self.readers[key] = (JsonTail(path.parent / (tag + ".stdout")), ClaudeView(self.emit))
                        # Show the approved objective rather than an entire huge prompt.
                        try:
                            plan = json.loads((path.parent / "contract.json").read_text(encoding="utf-8"))
                            task = next((t for t in plan["tasks"] if tag.startswith(t["id"] + "-")), None)
                            if task:
                                self.emit("Assignment: " + safe_text(task.get("objective")))
                        except (OSError, ValueError, KeyError, TypeError):
                            pass
                    reader, view = self.readers[key]
                    # Drain completed logs before printing the terminal status.
                    while True:
                        old = reader.offset
                        for item in reader.poll(final=code is not None):
                            view.feed(item)
                        if code is None or old == reader.offset:
                            break
                if code is not None and self.events[key] != code:
                    self.emit(f"[{tag}] exit {code}" + (" ✓" if code == 0 else " — FAILED"))
                    self.events[key] = code
            status = s.get("status")
            if self.status.get(run) != status:
                self.status[run] = status
                self.emit(f"\n[{run}] {safe_text(status, 100)}: {safe_text(s.get('message'))}")
                if status == "planned":
                    self.emit("Waiting for your approval in the Codex pane.")
                elif status in ("verified", "failed", "interrupted", "plain_checks_passed", "plain_checks_failed"):
                    self.emit(f"Evidence: {path.parent}")


def watch(state, session, once=False):
    terminal("CLAUDE CODE | live supervised worker")
    terminal("Read-only display. Talk to Codex in the left pane.")
    terminal("Waiting for an approved run…")
    monitor = WorkerMonitor(state, session)
    while True:
        monitor.tick()
        if once:
            return
        time.sleep(0.25)


def split_commands(python, compiler, state, project, session, codex, direct, claude_continue=False):
    base = [str(python), str(compiler), "--state", str(state)]
    watcher = base + ["watch", "--session", session]
    if direct:
        if direct[0] not in ("run", "baseline"):
            raise ViewError("After '--', use run or baseline.")
        if any(x == "--session" or x.startswith("--session=") for x in direct):
            raise ViewError("Split assigns its own session ID.")
        left = base + direct + ["--session", session, "--live", "--project", str(project)]
    else:
        plan = shlex.join(base + ["plan", "--session", session, "--live", "--project", str(project)])
        apply = shlex.join(base + ["apply"])
        prompt = (
            "You are my interactive engineering supervisor. Discuss the goal with me first; "
            "do not edit code directly while supervising. When I request implementation, identify "
            "real user-approved verification commands and create a plan by running this exact command "
            "prefix with the goal (or --goal-file) and one or more --check arguments:\n"
            + plan + "\n"
            "Show the generated contract and ask me to approve it. Only after my explicit approval "
            "execute the stored plan with this command prefix followed by its run ID:\n"
            + apply + "\n"
            + ("The right tmux pane is my separate interactive Claude Code continuation in the original project; "
               "it is not the supervised worker. The 'worker-stream' tmux window displays actual supervised Claude output. "
               "Do not type into or hijack the interactive Claude session; avoid concurrent edits in the original checkout. "
               if claude_continue else
               "The right tmux pane is a live read-only Claude Code worker view for that session. ")
            + "Use the reasoning compiler rather than launching Claude ad hoc. Do not bypass "
            "permissions, silently commit/stash dirty work or weaken checks. Ask for normal tool "
            "approval if sandboxing blocks the harness. After a run, summarize real check/review "
            "results and the isolated worktree; never integrate automatically. Continue chatting "
            "with me between runs."
        )
        left = [str(codex), "--no-alt-screen", prompt]
    return left, watcher


def launch(state, project, compiler, direct, codex=None, tmux=None, session=None,
           claude_continue=False, claude=None):
    tmux = tmux or shutil.which("tmux")
    if not tmux:
        raise ViewError("tmux is required for split mode. Install it: sudo apt install tmux")
    codex = codex or shutil.which(os.environ.get("RC_CODEX", "codex"))
    if not direct and not codex:
        raise ViewError("Codex CLI is not installed.")
    if claude_continue:
        claude = claude or shutil.which(os.environ.get("RC_CLAUDE", "claude"))
        if not claude:
            raise ViewError("Claude Code CLI is not installed.")
    session = session or "rc-" + uuid.uuid4().hex[:10]
    left, watcher = split_commands(sys.executable, compiler, state, project, session, codex, direct,
                                   claude_continue=claude_continue)
    right = [str(claude), "-c"] if claude_continue else watcher

    def cmd(*args, capture=True):
        p = sp.run([tmux, *args], text=True, capture_output=capture)
        if p.returncode:
            raise ViewError(f"tmux {args[0]} failed: {p.stderr.strip() if capture else p.returncode}")
        return p.stdout.strip() if capture else ""

    started = False
    try:
        # Start a harmless placeholder, then configure pane retention before
        # beginning Codex. This also handles nonzero tmux base-index settings.
        created = cmd("new-session", "-d", "-P", "-F", "#{window_id} #{pane_id}", "-s", session,
                      "-c", str(project), "sleep 3600")
        started = True
        fields = created.split()
        if len(fields) != 2 or not re.fullmatch(r"@\d+", fields[0]) or not re.fullmatch(r"%\d+", fields[1]):
            raise ViewError("tmux did not return the expected window/pane IDs.")
        window, pane = fields
        cmd("set-option", "-t", session, "mouse", "on")
        cmd("set-option", "-t", session, "history-limit", "50000")
        cmd("set-window-option", "-t", window, "remain-on-exit", "on")
        # Right is normally the worker stream. Interactive continuation is
        # a separate, user-controlled session in the original project.
        other = cmd("split-window", "-h", "-P", "-F", "#{pane_id}", "-t", pane,
                    "-c", str(project), shlex.join(right))
        if not re.fullmatch(r"%\d+", other):
            raise ViewError("tmux did not return the expected worker pane ID.")
        cmd("set-window-option", "-t", window, "pane-border-status", "top")
        cmd("set-window-option", "-t", window, "pane-border-format", " #{pane_title} ")
        cmd("respawn-pane", "-k", "-t", pane, "-c", str(project), shlex.join(left))
        cmd("select-pane", "-t", pane, "-T", "CODEX | Supervisor")
        cmd("select-pane", "-t", other, "-T", "CLAUDE | Interactive -c" if claude_continue else "CLAUDE | Worker")
        if claude_continue:
            stream = cmd("new-window", "-d", "-P", "-F", "#{window_id} #{pane_id}",
                         "-t", session + ":", "-n", "worker-stream", "-c", str(project),
                         shlex.join(watcher))
            fields = stream.split()
            if len(fields) != 2 or not re.fullmatch(r"@\d+", fields[0]) or not re.fullmatch(r"%\d+", fields[1]):
                raise ViewError("tmux did not return the worker-stream window/pane IDs.")
            cmd("set-window-option", "-t", fields[0], "remain-on-exit", "on")
            cmd("set-window-option", "-t", fields[0], "pane-border-status", "top")
            cmd("select-pane", "-t", fields[1], "-T", "CLAUDE | Supervised worker stream")
            cmd("select-window", "-t", window)
        cmd("select-pane", "-t", pane)
    except BaseException:
        if started:
            # Only remove a session this launch just created if layout failed.
            # Never kill another tmux server/session.
            print(f"Split startup incomplete; inspect tmux session {session}.", file=sys.stderr)
        raise
    print(f"Split session: {session} | Reattach: tmux attach -t {session}", flush=True)
    if claude_continue:
        print("Right: interactive Claude continuation. Ctrl+b then w → worker-stream for supervised output.", flush=True)
    if os.environ.get("TMUX"):
        cmd("switch-client", "-t", session, capture=False)
    else:
        cmd("attach-session", "-t", session, capture=False)
