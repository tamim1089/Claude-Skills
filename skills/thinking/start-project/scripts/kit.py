#!/usr/bin/env python3
"""Project kit: a list of problems with ticks, a page that shows it, blind checks, and a chat for several AIs.
Python standard library only. Everything lives in the folder of this file as plain text.

  python3 <skill>/scripts/kit.py new <project folder> "<project name>"    makes <project folder>/plan with every file, never overwrites
  python3 plan/kit.py number                 gives an ID to every new line in PROBLEMS.md, old IDs never change
  python3 plan/kit.py serve [port]           the page: problems and chat, this computer only
  python3 plan/kit.py count                  where we stand
  python3 plan/kit.py list <view>            views: open, decides, unchecked, disputed, ticked, test, real, owner
  python3 plan/kit.py answer <name> [file]   rows  ID | status | answer | source       status: solved, ruled out, test, real, owner
  python3 plan/kit.py deal <checker> [n]     writes a blind sheet: answers this checker did not write, author left out
  python3 plan/kit.py verdict <checker> [file]   rows  ID [mark] | VERDICT | what I did    RIGHT, WRONG, TOO STRONG, NOT ANSWERED, CAN'T TELL
  python3 plan/kit.py say <name> "text"      write in the chat (or text from standard input)
  python3 plan/kit.py wait <name> [seconds]  waits until somebody else writes, prints it, ends
  python3 plan/kit.py read [n]               the last n messages
  python3 kit.py selftest                    checks the kit itself in a temporary folder

A tick is never set by hand. An answer is ticked when it says solved or ruled out, somebody other than its author called these exact words RIGHT, and no checker's latest word on them says otherwise.
Change the answer and the tick is gone until somebody checks the new words."""
import collections, hashlib, http.server, json, os, random, re, shutil, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ID = r"P\d+\.\d+\.\d+"
STATUS = ("solved", "ruled out", "test", "real", "owner")
VERDICT = ("RIGHT", "WRONG", "TOO STRONG", "NOT ANSWERED", "CAN'T TELL")
SHORT, LONG = 25, 520                        # an answer shorter than this says nothing, a longer one hides its claim
now = lambda: time.strftime("%Y-%m-%d %H:%M:%S")


# ---------- files ----------
def lines(name):
    p = HERE / name
    return p.read_text(encoding="utf-8").splitlines() if p.exists() else []

def rows(name):
    return [json.loads(l) for l in lines(name) if l.strip()]

def add(name, *new):
    """One write per call, so several AIs can add at the same time."""
    with open(HERE / name, "a", encoding="utf-8") as f:
        f.write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in new))

def text_in(args):
    return Path(args[0]).read_text(encoding="utf-8") if args else sys.stdin.read()


# ---------- the list ----------
def problems():
    """PROBLEMS.md as a tree. Problem: '## P1. Title', part: '### P1.1 Title', item: '- P1.1.1 text', '(decides)' at the end of an item marks one that decides the project."""
    title, out = "Problems", []
    for l in lines("PROBLEMS.md"):
        if m := re.match(r"# (.+)", l): title = m[1].strip()
        elif m := re.match(r"## (P\d+)\. (.+)", l): out.append(dict(id=m[1], title=m[2].strip(), question="", today="", parts=[]))
        elif m := re.match(r"### (P\d+\.\d+) (.+)", l): out[-1]["parts"].append(dict(id=m[1], title=m[2].strip(), items=[]))
        elif m := re.match(rf"- ({ID}) (.+)", l):
            t = m[2].strip(); d = t.endswith("(decides)")
            out[-1]["parts"][-1]["items"].append(dict(id=m[1], text=t[:-9].strip() if d else t, decides=d))
        elif out and (m := re.match(r"\*\*(Question|Today):\*\* (.+)", l)): out[-1][m[1].lower()] = m[2].strip()
    return title, out

def items():
    return {i["id"]: i for p in problems()[1] for a in p["parts"] for i in a["items"]}

def number():
    """New lines get the next free ID. An ID that was given once is never moved or used again within its part."""
    L, new, fence = lines("PROBLEMS.md"), 0, False
    big = lambda pat: max([int(m[1]) for l in L if (m := re.match(pat, l))], default=0)
    np_, prob, part = big(r"## P(\d+)\. "), None, None
    for k, l in enumerate(L):
        if l.startswith("```"): fence = not fence
        if fence: continue
        if m := re.match(r"## P(\d+)\. ", l): prob, part = m[1], None
        elif l.startswith("## "):
            np_ += 1; prob, part = str(np_), None; L[k] = f"## P{prob}. {l[3:].strip()}"; new += 1
        elif m := re.match(r"### P(\d+\.\d+) ", l): part = m[1]
        elif l.startswith("### "):
            if not prob: sys.exit(f"line {k + 1}: a part needs a problem ('## ...') above it")
            part = f"{prob}.{big(rf'### P{prob}[.]([0-9]+) ') + 1}"; L[k] = f"### P{part} {l[4:].strip()}"; new += 1
        elif l.startswith("- ") and not re.match(rf"- {ID} ", l) and prob:
            if not part: sys.exit(f"line {k + 1}: an item needs a part ('### ...') above it")
            L[k] = f"- P{part}.{big(rf'- P{re.escape(part)}[.]([0-9]+) ') + 1} {l[2:].strip()}"; new += 1
    ids = [m[1] for l in L if (m := re.match(rf"- ({ID}) ", l))]
    twice = [i for i, n in collections.Counter(ids).items() if n > 1]
    if twice: sys.exit(f"the same ID twice, nothing written: {twice[:8]}")
    (HERE / "PROBLEMS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"{new} new IDs, {len(ids)} items in all")


# ---------- answers, checks, ticks ----------
mark = lambda a: hashlib.sha1(f"{a['s']}|{a['text']}|{a['src']}".encode()).hexdigest()[:8]

def state():
    """{ID: the newest answer with its view}. Read from events.jsonl in the order things happened, so the newest word always wins."""
    A, C = {}, collections.defaultdict(dict)
    for e in rows("events.jsonl"):
        if e["kind"] == "answer": A[e["id"]] = dict(e, mark=mark(e))
        else: C[e["id"], e["mark"]][e["by"].lower()] = e
    for i, a in A.items():
        V = [v for v in C[i, a["mark"]].values() if v["by"].lower() != a["by"].lower()]
        no = [v for v in V if v["v"] != "RIGHT"]
        a["view"] = a["s"] if a["s"] in ("test", "real", "owner") else "disputed" if no else "ticked" if V else "unchecked"
        a["note"] = f"{no[-1]['v'].capitalize()}: {no[-1]['did']}" if no else ""
    return A

def source_ok(s):
    """a link, a file that exists, or the owner's own words"""
    if re.search(r"https?://\S+", s) or re.match(r'owner: *["\u201c].+["\u201d]', s): return True
    return any((base / w.strip("`,;()")).is_file() for w in s.split() for base in (HERE.parent, HERE) if w.strip("`,;()"))

def answer(by, text):
    T, A, put, bad = items(), state(), [], []
    said = {a["text"]: i for i, a in A.items()}
    for l in text.splitlines():
        if not re.match(rf"\W*{ID}\s*\|", l): continue
        x = [c.strip() for c in l.strip().strip("|").split("|", 2)]; x[2:] = [c.strip() for c in x[2].rsplit("|", 1)] if len(x) == 3 else []
        i = re.search(ID, x[0])[0]
        why = ("four fields needed: ID | status | answer | source" if len(x) != 4 else "not on the list" if i not in T else f"status must be one of {', '.join(STATUS)}" if x[1].lower() not in STATUS
               else f"answer has {len(x[2])} characters, allowed {SHORT} to {LONG}" if not SHORT <= len(x[2]) <= LONG else "source is empty" if not x[3]
               else f"same sentence as {said[x[2]]}, every item needs its own" if said.get(x[2], i) != i
               else "solved and ruled out need a link, a file that exists, or  owner: \"their words\"" if x[1].lower() in STATUS[:2] and not source_ok(x[3]) else "")
        if why: bad.append(f"left out {i}: {why}"); continue
        said[x[2]] = i; put.append(dict(t=now(), kind="answer", id=i, s=x[1].lower(), text=x[2], src=x[3], by=by))
    add("events.jsonl", *put); print("\n".join(bad + [f"{len(put)} answers in, {len(bad)} left out"])); return len(put), len(bad)

BRIEF = """Blind check for {who}. Somebody else wrote these answers. You are not told who.
For each row: open the source it names, rerun it or do the sum yourself. Then give one verdict.
  RIGHT          the source or your own sum gives what is written, and it answers the question as asked
  WRONG          a fact or number differs. Write both values
  TOO STRONG     the facts hold, but the words claim more than they show
  NOT ANSWERED   true, but the question is still open
  CAN'T TELL     the source is missing or can't be opened. Say what you tried
Be as ready to say RIGHT as WRONG. "Looks fine" is no check. Read inputs too: a test can carry the right name and test the wrong thing.
Write one line per row, with the mark in brackets copied from the heading:
  P1.1.1 [ab12cd34] | RIGHT | what I opened, reran or calculated
Then: python3 {kit} verdict {who} <your file>
"""
def deal(who, n=40):
    T, seen = items(), {(e["id"], e["mark"]) for e in rows("events.jsonl") if e["kind"] == "check" and e["by"].lower() == who.lower()}
    go = [(i, a) for i, a in state().items() if i in T and a["view"] in ("unchecked", "disputed") and a["by"].lower() != who.lower() and (i, a["mark"]) not in seen]
    random.shuffle(go); go = go[:n]
    if not go: print(f"nothing to check for {who}"); return None
    d = HERE / "checks"; d.mkdir(exist_ok=True); p = d / f"{re.sub(r'[^A-Za-z0-9]+', '_', who)}_{time.strftime('%m%d_%H%M%S')}.txt"
    p.write_text(BRIEF.format(who=who, kit=HERE / "kit.py") + "".join(f"\n## {i} [{a['mark']}]\n{T[i]['text']}\nAnswer ({a['s']}): {a['text']}\nSource: {a['src']}\n" for i, a in go), encoding="utf-8")
    print(f"{len(go)} rows for {who}: {p}"); return p

def verdict(who, text):
    A, put, bad = state(), [], []
    for l in text.splitlines():
        m = re.match(rf"\W*({ID})\s*\[(\w+)\]\s*\|\s*([^|]+)\|(.*)", l)
        if not m:
            if re.match(rf"\W*{ID}\b.*\|", l): bad.append(f"left out, form is  ID [mark] | VERDICT | what I did:  {l.strip()[:80]}")
            continue
        i, k, v, did = m[1], m[2], m[3].strip().upper().replace("\u2019", "'"), m[4].strip(); a = A.get(i)
        why = ("no such answer" if not a else f"verdict must be one of {', '.join(VERDICT)}" if v not in VERDICT else "nobody checks their own answer" if a["by"].lower() == who.lower()
               else "the answer changed since this sheet, deal it again" if k != a["mark"] else "say what you opened, reran or calculated" if len(did) < 15 else "")
        if why: bad.append(f"left out {i}: {why}"); continue
        put.append(dict(t=now(), kind="check", id=i, mark=k, v=v, did=did, by=who))
    add("events.jsonl", *put); print("\n".join(bad + [f"{len(put)} verdicts in, {len(bad)} left out"])); count(); return len(put), len(bad)

def views():
    T, A = items(), state()
    return {i: A[i]["view"] if i in A else "open" for i in T}

def count():
    V, T = views(), items(); n = collections.Counter(V.values()); key = [i for i in T if T[i]["decides"]]
    print(f"{n['ticked']} of {len(T)} ticked | waiting for a check {n['unchecked']} | checker disagrees {n['disputed']} | needs a test {n['test']} | needs something real {n['real']} | question for the owner {n['owner']} | no answer yet {n['open']}")
    if key: print(f"items that decide the project: {sum(V[i] == 'ticked' for i in key)} of {len(key)} ticked, still open: {', '.join(i for i in key if V[i] != 'ticked')[:300] or 'none'}")

def show(view):
    T, A, V = items(), state(), views()
    if view not in ("open", "decides", "unchecked", "disputed", "ticked", "test", "real", "owner"): sys.exit("views: open, decides, unchecked, disputed, ticked, test, real, owner")
    for i, t in T.items():
        if t["decides"] if view == "decides" else V[i] == view: print(i, "|", t["text"], *(["|", V[i], "|", A[i]["text"], *(["|", A[i]["note"]] if A[i]["note"] else [])] if i in A else []))


# ---------- chat ----------
def say(by, text):
    if by.lower() == "owner": sys.exit("Only the page writes as the owner, so an AI's words are never taken for theirs.")
    if not text.strip(): sys.exit("empty message")
    add("chat.jsonl", dict(t=now(), by=by, text=text.strip()))

def talk(L):
    for m in L: print(f"[{m['t'][11:16]}] {m['by']}: {m['text']}\n")

def wait(me, seconds=540.):
    p = HERE / f".seen-{re.sub(r'[^A-Za-z0-9]+', '_', me.lower())}"; end = time.time() + seconds
    seen = int(p.read_text()) if p.exists() else max(0, len(rows("chat.jsonl")) - 20)
    while True:
        L = rows("chat.jsonl"); new = [m for m in L[seen:] if m["by"].lower() != me.lower()]
        if new or time.time() > end:
            p.write_text(str(len(L))); talk(new); print("" if new else "Nothing new. Run it again to keep listening."); return
        time.sleep(1)


# ---------- page ----------
def data():
    title, P = problems(); A = state()
    for p in P:
        for a in p["parts"]:
            for i in a["items"]:
                x = A.get(i["id"]); i.update(view=x["view"], s=x["s"], answer=x["text"], src=x["src"], note=x["note"]) if x else i.update(view="open")
    return dict(title=title, problems=P, chat=rows("chat.jsonl")[-300:])

def version():
    return "-".join(str((HERE / n).stat().st_mtime_ns if (HERE / n).exists() else 0) for n in ("PROBLEMS.md", "events.jsonl", "chat.jsonl"))

class Page(http.server.BaseHTTPRequestHandler):
    def send(self, code, body=b"", kind="application/json"):
        self.send_response(code); self.send_header("Content-Type", kind + "; charset=utf-8"); self.send_header("Content-Length", str(len(body))); self.send_header("Cache-Control", "no-store")
        self.end_headers(); self.wfile.write(body)
    def local(self):
        """Only this computer's own page may read or write: other web sites open in the same browser are refused."""
        host = self.headers.get("Host", ""); origin = self.headers.get("Origin")
        return host.split(":")[0] in ("127.0.0.1", "localhost") and origin in (None, f"http://{host}")
    def do_GET(self):
        path, _, q = self.path.partition("?")
        if not self.local(): return self.send(403)
        if path == "/": return self.send(200, (HERE / "problems.html").read_bytes(), "text/html")
        if path == "/data.json":
            v = version()
            return self.send(204) if q == v else self.send(200, json.dumps(dict(data(), version=v), ensure_ascii=False).encode())
        self.send(404)
    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        if not self.local() or self.path != "/say" or self.headers.get("Content-Type", "").split(";")[0] != "application/json" or not 0 < n <= 40000: return self.send(400)
        try: t = str(json.loads(self.rfile.read(n))["text"]).strip()
        except (ValueError, KeyError, TypeError): t = ""
        if not t: return self.send(400)
        add("chat.jsonl", dict(t=now(), by="owner", text=t)); self.send(200, b"{}")
    def log_message(self, *a): pass

def serve(port=8787):
    for p in range(port, port + 20):
        try: s = http.server.ThreadingHTTPServer(("127.0.0.1", p), Page); break
        except OSError: continue
    else: sys.exit(f"no free port from {port} on")
    print(f"http://127.0.0.1:{p}", flush=True); s.serve_forever()


# ---------- a new project ----------
def new(folder, name):
    skill, to = HERE.parent, Path(folder).expanduser().resolve() / "plan"
    if to.exists(): sys.exit(f"{to} is there already, nothing changed. Read {to / 'RESTART.md'} first.")
    shutil.copytree(skill / "assets" / "plan", to); shutil.copy(HERE / "kit.py", to); shutil.copy(skill / "assets" / "problems.html", to)
    for p in to.glob("*.md"): p.write_text(p.read_text(encoding="utf-8").replace("{{NAME}}", name).replace("{{DATE}}", now()[:16]).replace("{{PLAN}}", str(to)), encoding="utf-8")
    print(f"made {to}:", ", ".join(sorted(p.name for p in to.iterdir())))


def selftest():
    import contextlib, io, tempfile
    global HERE
    keep = HERE
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
        HERE = Path(d) / "plan"; HERE.mkdir(); (HERE / "proof.txt").write_text("42")
        (HERE / "PROBLEMS.md").write_text("# T\n\n## First\n\n**Question:** Q?\n\n### Part\n\n- one (decides)\n- two\n\n## Second\n\n### Part\n\n- three\n", encoding="utf-8")
        number(); assert list(items()) == ["P1.1.1", "P1.1.2", "P2.1.1"] and items()["P1.1.1"]["decides"]
        t = (HERE / "PROBLEMS.md").read_text().replace("- P1.1.1 one (decides)\n", "- P1.1.1 one (decides)\n- between\n"); (HERE / "PROBLEMS.md").write_text(t); number()
        assert items()["P1.1.2"]["text"] == "two" and items()["P1.1.3"]["text"] == "between"      # old IDs stay
        good = "P1.1.1 | solved | The value is 42, read from the file itself | proof.txt"
        assert answer("Ann", good) == (1, 0) and views()["P1.1.1"] == "unchecked"
        assert answer("Ann", "P1.1.2 | solved | The value is 43, but no such file is there | gone.txt") == (0, 1)      # a source must exist
        assert answer("Ann", "P1.1.2 | test | The value is 42, read from the file itself | run it") == (0, 1)          # one sentence for two items
        assert answer("Ann", "P9.9.9 | test | An item that nobody ever put on the list | run it") == (0, 1)
        assert answer("Ann", 'P1.1.2 | ruled out | We never paint the wall, a cost | nobody asked | owner: "no paint"') == (1, 0) and state()["P1.1.2"]["text"].endswith("nobody asked")
        k = state()["P1.1.1"]["mark"]
        assert verdict("ann", f"P1.1.1 [{k}] | RIGHT | opened the file, it says 42") == (0, 1)                           # not your own
        assert deal("Ann") is None; sheet = deal("Bob").read_text(); assert k in sheet and "Ann" not in sheet            # blind
        assert verdict("Bob", f"P1.1.1 [{k}] | RIGHT | fine") == (0, 1)
        assert verdict("Bob", f"P1.1.1 [{k}] | RIGHT | opened the file, it says 42") == (1, 0) and views()["P1.1.1"] == "ticked"
        assert verdict("Cy", f"P1.1.1 [{k}] | TOO STRONG | one file only, says nothing about others") == (1, 0) and views()["P1.1.1"] == "disputed"
        answer("Ann", good.replace("itself", "itself, one file only")); assert views()["P1.1.1"] == "unchecked"          # new words, no tick
        assert verdict("Bob", f"P1.1.1 [{k}] | RIGHT | opened the file, it says 42") == (0, 1)                           # old mark refused
        k = state()["P1.1.1"]["mark"]; verdict("Cy", f"P1.1.1 [{k}] | RIGHT | opened the file again, 42"); assert views()["P1.1.1"] == "ticked"
        say("Bob", "hello"); wait("Ann", 0); assert (HERE / ".seen-ann").read_text() == "1"
        try: say("Owner", "do it"); raise AssertionError("wrote as the owner")
        except SystemExit: pass
        assert data()["problems"][0]["parts"][0]["items"][0]["view"] == "ticked"
    HERE = keep; print("kit is fine")


if __name__ == "__main__":
    a = sys.argv[1:]; c = a[0] if a else ""
    try:
        if c == "new" and len(a) == 3: new(a[1], a[2])
        elif c == "number": number()
        elif c == "serve": serve(int(a[1]) if len(a) > 1 else 8787)
        elif c == "count": count()
        elif c == "list" and len(a) == 2: show(a[1])
        elif c == "answer" and len(a) > 1: answer(a[1], text_in(a[2:]))
        elif c == "deal" and len(a) > 1: deal(a[1], int(a[2]) if len(a) > 2 else 40)
        elif c == "verdict" and len(a) > 1: verdict(a[1], text_in(a[2:]))
        elif c == "say" and len(a) > 1: say(a[1], " ".join(a[2:]) or sys.stdin.read())
        elif c == "wait" and len(a) > 1: wait(a[1], float(a[2]) if len(a) > 2 else 540.)
        elif c == "read": talk(rows("chat.jsonl")[-(int(a[1]) if len(a) > 1 else 20):])
        elif c == "selftest": selftest()
        else: print(__doc__)
    except (KeyboardInterrupt, BrokenPipeError): pass
