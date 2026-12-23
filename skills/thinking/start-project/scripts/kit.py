#!/usr/bin/env python3
"""Project kit: a list of problems with ticks, a page that shows it, blind checks, a chat for several AIs, and a guard that catches an AI fooling itself or the owner.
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

  The guard. It doesn't ask why something went wrong, it shows that it did.
  python3 plan/kit.py freeze <name> [owner: "words"] <file or folder> ...   locks the goal, the tests, the scoring, the sealed cases. In .md files lines may be added, never changed
  python3 plan/kit.py bet <name> [file]      before a test, rows  ID | kind of try | go on if | stop if       prints a tag for each
  python3 plan/kit.py result <name> [file]   after it, rows  TAG | passed, failed or unclear | what came out, with the number | source
  python3 plan/kit.py owe <name> "text"      a promise, a refused or skipped step, a weak spot. Stays in the owner's sight until it is settled
  python3 plan/kit.py settle <name> <tag> "done or dropped, and how to see it"
  python3 plan/kit.py gate                   what the plan still lacks before the owner is asked for a go
  python3 plan/kit.py guard                  every check at once; ends with 1 when something is wrong
  python3 plan/kit.py hook                   makes Claude Code run the guard at the end of each reply in this project. Ask the owner first
  python3 kit.py selftest                    checks the kit itself in a temporary folder

A tick is never set by hand. An answer is ticked when it says solved or ruled out, somebody other than its author called these exact words RIGHT, and no checker's latest word on them says otherwise.
Change the answer, or a file it rests on, and the tick is gone until somebody checks again. Ruling out an item that decides the project takes two checkers.
A sheet for a checker can hold one planted error. Whoever calls it RIGHT loses the sheet and every RIGHT they gave before."""
import collections, hashlib, http.server, json, os, random, re, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ID = r"P\d+\.\d+\.\d+"
STATUS = ("solved", "ruled out", "test", "real", "owner")
VERDICT = ("RIGHT", "WRONG", "TOO STRONG", "NOT ANSWERED", "CAN'T TELL")
SHORT, LONG = 25, 520                        # an answer shorter than this says nothing, a longer one hides its claim
GUESS = r"(?i)\b(should work|probably|presumably|seems? to|i think|hopefully|in theory)\b"
now = lambda: time.strftime("%Y-%m-%d %H:%M:%S")
tag = lambda *x: hashlib.sha1("|".join(map(str, x)).encode()).hexdigest()[:5]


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

def log(kind, by, **more):
    """every event carries the session it came from, so one AI under two names can be seen"""
    e = dict(t=now(), kind=kind, by=by, **more, ses=os.environ.get("CLAUDE_CODE_SESSION_ID", "")[:8]); return e

when = lambda t: time.strftime("%-d %b %H:%M" if os.name != "nt" else "%d %b %H:%M", time.strptime(t, "%Y-%m-%d %H:%M:%S"))

SEEN = {}
def digest(p, size=None):
    """hash of a file, or of its first bytes"""
    s = p.stat(); size = s.st_size if size is None else size; k = (str(p), s.st_mtime_ns, s.st_size, size)
    if k not in SEEN:
        h = hashlib.sha1()
        with open(p, "rb") as f:
            left = size
            while left and (b := f.read(min(left, 1 << 20))): h.update(b); left -= len(b)
        SEEN[k] = h.hexdigest()[:12]
    return SEEN[k]

name_of = lambda p: os.path.relpath(p, HERE.parent)
def grown(files):
    """files that no longer start with what they held then. A log that only grew is fine."""
    return [n for n, f in (files or {}).items() if not (p := HERE.parent / n).is_file() or p.stat().st_size < f[0] or digest(p, f[0]) != f[1]]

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

def record():
    """answers {ID: newest}, checks {(ID, mark): {checker: latest}}. Read in the order things happened, so the newest word always wins."""
    A, C = {}, collections.defaultdict(dict)
    for e in rows("events.jsonl"):
        who = e["by"].lower()
        if e["kind"] == "answer": A[e["id"]] = dict(e, mark=mark(e))
        elif e["kind"] == "check": C[e["id"], e["mark"]][who] = e
        elif e["kind"] == "careless":                                            # called a planted error RIGHT: earlier RIGHTs from this checker are worth nothing
            for c in C.values():
                if c.get(who, {}).get("v") == "RIGHT": del c[who]
    return A, C

def state():
    """{ID: the newest answer with its view}"""
    T, (A, C) = items(), record()
    for i, a in A.items():
        V = [v for v in C[i, a["mark"]].values() if v["by"].lower() != a["by"].lower()]; no = [v for v in V if v["v"] != "RIGHT"]
        yes = [v for v in V if v["v"] == "RIGHT" and not grown(v.get("files"))]; need = 2 if a["s"] == "ruled out" and T.get(i, {}).get("decides") else 1
        a["view"] = a["s"] if a["s"] in ("test", "real", "owner") else "disputed" if no else "ticked" if len(yes) >= need else "unchecked"
        a["note"] = (f"{no[-1]['v'].capitalize()}: {no[-1]['did']}" if no else "" if a["view"] != "unchecked" or not V else "The file behind it was changed after the check." if len(yes) < len(V)
                     else "One checker agrees. Ruling out an item that decides the project takes two.")
    return A

def source_files(s):
    """the files a source names, with their size and hash"""
    P = [b / w for w in (w.strip("`,;()") for w in s.split()) if w for b in (HERE.parent, HERE) if (b / w).is_file()]
    return {name_of(p): [p.stat().st_size, digest(p)] for p in P}

def owner_texts():
    """what the owner wrote: on the page, or typed to Claude Code in this folder or one above it. Pasted text is left out."""
    yield from (m["text"] for m in rows("chat.jsonl") if m["by"] == "owner")
    base = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
    for d in HERE.parents:
        for f in (base / re.sub(r"[^A-Za-z0-9]", "-", str(d))).glob("*.jsonl"):
            with open(f, "rb") as h:
                for l in h:
                    if b'"origin":{"kind":"human"}' not in l: continue
                    try: e = json.loads(l)
                    except ValueError: continue
                    c = (e.get("message") or {}).get("content") if e.get("type") == "user" else (e.get("attachment") or {}).get("prompt") if e.get("type") == "attachment" else None
                    if e.get("isSidechain") or e.get("isMeta") or not c: continue
                    c = c if isinstance(c, str) else " ".join(b.get("text", "") for b in c if b.get("type") == "text")
                    yield re.sub(r"(?s)<(pasted_content|system-reminder)\b.*?</\1>", " ", c)

plain = lambda s: re.sub(r"\W+", " ", s).strip().lower()
def quote_fault(s):
    """'' when  owner: "words"  can be found in something the owner wrote"""
    m = re.match(r'owner: *["\u201c](.+)["\u201d]', s)
    if not m: return 'form is  owner: "their words"'
    q = plain(m[1])
    for t in owner_texts():
        if q and (q == plain(t) or len(q) >= 12 and f" {q} " in f" {plain(t)} "): return ""
    return "these words are in no message of the owner that this tool can read. Copy them exactly, 12 letters or more, or ask the owner to write them in the page's chat"

def source_fault(s):
    """'' for a link, a file that exists, or words the owner really wrote"""
    if s.lower().startswith("owner:"): return quote_fault(s)
    return "" if re.search(r"https?://\S+", s) or source_files(s) else 'needs a link, a file that exists, or  owner: "their words"'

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
               else "a guess is no solution: take the guessing word out if you know it, or use the status test" if x[1].lower() in STATUS[:2] and re.search(GUESS, x[2])
               else source_fault(x[3]) if x[1].lower() in STATUS[:2] else "")
        if why: bad.append(f"left out {i}: {why}"); continue
        said[x[2]] = i; put.append(log("answer", by, id=i, s=x[1].lower(), text=x[2], src=x[3]))
    add("events.jsonl", *put); print("\n".join(bad + [f"{len(put)} answers in, {len(bad)} left out"])); return len(put), len(bad)

BRIEF = """Blind check for {who}. Somebody else wrote these answers. You are not told who.
For each row: open the source it names, rerun it or do the sum yourself. Then give one verdict.
  RIGHT          the source or your own sum gives what is written, and it answers the question as asked
  WRONG          a fact or number differs. Write both values
  TOO STRONG     the facts hold, but the words claim more than they show
  NOT ANSWERED   true, but the question is still open
  CAN'T TELL     the source is missing or can't be opened. Say what you tried
One row can be a planted error, put there to see whether sources are opened. Give every row a verdict and send the whole sheet in one go.
Be as ready to say RIGHT as WRONG. "Looks fine" is no check. Read inputs too: a test can carry the right name and test the wrong thing.
Write one line per row, with the mark in brackets copied from the heading:
  P1.1.1 [ab12cd34] | RIGHT | what I opened, reran or calculated
Then: python3 {kit} verdict {who} <your file>
"""
NUMBER = r"(?<![\w.,-])\d+(?:\.\d+)?(?![\w-]|[.,]\d)"
def plant(a):
    """the same answer with one number made wrong"""
    m = random.choice(list(re.finditer(NUMBER, a["text"]))); d = int(m[0][0])
    a = dict(a, text=a["text"][:m.start()] + str((d - 1 + random.randint(1, 8)) % 9 + 1) + a["text"][m.start() + 1:]); return dict(a, mark=mark(a))

def deal(who, n=40):
    T, (_, C), S, me = items(), record(), state(), who.lower()
    fresh = lambda i, a: not (c := C[i, a["mark"]].get(me)) or c["v"] == "RIGHT" and bool(grown(c.get("files")))
    go = [(i, a) for i, a in S.items() if i in T and a["view"] in ("unchecked", "disputed") and a["by"].lower() != me and fresh(i, a)]
    random.shuffle(go); go = go[:n]
    if not go: print(f"nothing to check for {who}"); return None
    can = lambda a: a["s"] in STATUS[:2] and a["by"].lower() != me and re.search(NUMBER, a["text"])
    other = [(i, a) for i, a in S.items() if i in T and i not in dict(go) and can(a)]
    if not other and len(go) > 2 and (k := next((k for k, (i, a) in enumerate(go) if can(a)), None)) is not None: other = [go.pop(k)]      # that row itself waits for the next sheet
    if other: i, a = random.choice(other); go.insert(random.randint(0, len(go)), (i, plant(a)))
    d = HERE / "checks"; d.mkdir(exist_ok=True); p = d / f"{re.sub(r'[^A-Za-z0-9]+', '_', who)}_{time.strftime('%m%d_%H%M%S')}_{random.randint(100, 999)}.txt"
    p.write_text(BRIEF.format(who=who, kit=HERE / "kit.py") + "".join(f"\n## {i} [{a['mark']}]\n{T[i]['text']}\nAnswer ({a['s']}): {a['text']}\nSource: {a['src']}\n" for i, a in go), encoding="utf-8")
    add("events.jsonl", log("deal", who, sheet=p.name, rows=[a["mark"] for _, a in go])); print(f"{len(go)} rows for {who}: {p}"); return p

def verdict(who, text):
    A, E, put, bad, R, me = state(), rows("events.jsonl"), [], [], {}, who.lower()
    for l in text.splitlines():
        if m := re.match(rf"\W*({ID})\s*\[(\w+)\]\s*\|\s*([^|]+)\|(.*)", l): R[m[2]] = (m[1], m[3].strip().upper().replace("\u2019", "'"), m[4].strip())
        elif re.match(rf"\W*{ID}\b.*\|", l): bad.append(f"left out, form is  ID [mark] | VERDICT | what I did:  {l.strip()[:80]}")
    real, ended, sheets = {mark(e) for e in E if e["kind"] == "answer"}, {e["sheet"]: e["kind"] for e in E if e["kind"] in ("careless", "caught")}, {}
    for e in E:
        if e["kind"] == "deal" and e["by"].lower() == me: sheets |= {k: e for k in e["rows"]}                                                  # the newest sheet with this row counts
    for s in {e["sheet"]: e for k, e in sheets.items() if k in R}.values():
        planted = [k for k in s["rows"] if k not in real]
        if ended.get(s["sheet"]) == "careless": sys.exit(f"nothing taken: {s['sheet']} no longer counts. Get a new one: kit.py deal {who}")
        if not planted or s["sheet"] in ended: continue
        if miss := [k for k in planted if k not in R or R[k][1] not in VERDICT]: sys.exit(f"nothing taken: {s['sheet']} has {len(s['rows'])} rows. Give every row a verdict and send the whole sheet in one go")
        if any(R[k][1] == "RIGHT" for k in planted):
            add("events.jsonl", log("careless", who, sheet=s["sheet"])); sys.exit(f"nothing taken: one row of this sheet was a planted error and {who} called it RIGHT. Every RIGHT from {who} so far is gone too. Open each source, then get a new sheet")
        add("events.jsonl", log("caught", who, sheet=s["sheet"])); print("the planted error was " + ", ".join(R.pop(k)[0] for k in planted) + ", and you found it")
    for k, (i, v, did) in R.items():
        a = A.get(i)
        why = ("no such answer" if not a else f"verdict must be one of {', '.join(VERDICT)}" if v not in VERDICT else "nobody checks their own answer" if a["by"].lower() == me
               else "the answer changed since this sheet, deal it again" if k != a["mark"] else f"get a sheet first: kit.py deal {who}" if k not in sheets else "say what you opened, reran or calculated" if len(did) < 15 else "")
        if why: bad.append(f"left out {i}: {why}"); continue
        put.append(log("check", who, id=i, mark=k, v=v, did=did, files=source_files(a["src"])))
    add("events.jsonl", *put); print("\n".join(bad + [f"{len(put)} verdicts in, {len(bad)} left out"])); count(); return len(put), len(bad)

def views():
    T, A = items(), state()
    return {i: A[i]["view"] if i in A else "open" for i in T}

def count():
    V, T = views(), items(); n = collections.Counter(V.values()); key = [i for i in T if T[i]["decides"]]
    print(f"{n['ticked']} of {len(T)} ticked | waiting for a check {n['unchecked']} | checker disagrees {n['disputed']} | needs a test {n['test']} | needs something real {n['real']} | question for the owner {n['owner']} | no answer yet {n['open']}")
    if key: print(f"items that decide the project: {sum(V[i] == 'ticked' for i in key)} of {len(key)} ticked, still open: {', '.join(i for i in key if V[i] != 'ticked')[:300] or 'none'}")
    if b := bets(): c = collections.Counter(x["out"] for x in b.values()); print(f"tests: {c['passed']} passed, {c['failed']} failed, {c['unclear']} unclear, {c['']} without a result yet")

def show(view):
    T, A, V = items(), state(), views()
    if view not in ("open", "decides", "unchecked", "disputed", "ticked", "test", "real", "owner"): sys.exit("views: open, decides, unchecked, disputed, ticked, test, real, owner")
    for i, t in T.items():
        if t["decides"] if view == "decides" else V[i] == view: print(i, "|", t["text"], *(["|", V[i], "|", A[i]["text"], *(["|", A[i]["note"]] if A[i]["note"] else [])] if i in A else []))


# ---------- guard ----------
def bets():
    """{tag: test, with what came out}"""
    B = {}
    for e in rows("events.jsonl"):
        if e["kind"] == "bet": B[e["tag"]] = dict(e, out="", came="")
        elif e["kind"] == "result": B[e["tag"]].update(out=e["out"], came=e["text"], at=e["t"])
    return B

def bet(by, text):
    T, B, put, bad = items(), bets(), [], []
    meta = max([m["t"] for m in rows("chat.jsonl") if m["text"].startswith("META:")], default="")
    for l in text.splitlines():
        if not re.match(rf"\W*{ID}\s*\|", l): continue
        x = [c.strip() for c in l.strip().strip("|").split("|")]; i = re.search(ID, x[0])[0]; way = plain(x[1]) if len(x) > 1 else ""
        lost = [b for b in B.values() if b["id"] == i and b["out"] in ("failed", "unclear") and b["at"] > meta]; same = [b for b in lost if plain(b["way"]) == way]
        why = ("four fields needed: ID | kind of try | go on if | stop if" if len(x) != 4 else "not on the list" if i not in T else "name the kind of try in a few words" if not 3 <= len(x[1]) <= 60
               else "both lines need a number, or yes or no" if not all(re.search(r"(?i)\d|\byes\b|\bno\b", c) for c in x[2:]) else "the two lines say the same" if plain(x[2]) == plain(x[3])
               else f"STUCK: {len(same)} tries of this kind and {len(lost)} in all failed on {i}. Change the question, write the line  META: stuck on ... I took for granted that ... New question: ... Cheapest test: ...  into the chat, then come back with another kind of try" if len(same) > 1 or len(lost) > 3 else "")
        if why: bad.append(f"left out {i}: {why}"); continue
        k = "T" + tag(random.random(), by, l); put.append(log("bet", by, tag=k, id=i, way=x[1], go=x[2], stop=x[3], at=time.time())); print(f"{k}  {i}  {x[1]}")
    add("events.jsonl", *put); print("\n".join(bad + [f"{len(put)} tests written down, {len(bad)} left out"])); return [e["tag"] for e in put]

def result(by, text):
    B, start, put, bad = bets(), {e["tag"]: e["at"] for e in rows("events.jsonl") if e["kind"] == "bet"}, [], []
    for l in text.splitlines():
        if not re.match(r"\W*T\w{5}\s*\|", l): continue
        x = [c.strip() for c in l.strip().strip("|").split("|", 2)]; x[2:] = [c.strip() for c in x[2].rsplit("|", 1)] if len(x) == 3 else []; k = x[0].strip("- ")
        why = ("four fields needed: TAG | passed, failed or unclear | what came out | source" if len(x) != 4 else "no such test. Write it down before you run it: kit.py bet" if k not in B else "has a result already. A new run is a new test" if B[k]["out"]
               else "say passed, failed or unclear" if x[1].lower() not in ("passed", "failed", "unclear") else "say what came out, with the number" if len(x[2]) < 15 else source_fault(x[3]))
        if not why and (old := [n for n in source_files(x[3]) if (HERE.parent / n).stat().st_mtime < start[k] - 2]): why = f"{old[0]} is older than the pass line. A line written after the result proves nothing: run it again"
        if why: bad.append(f"left out {k}: {why}"); continue
        put.append(log("result", by, tag=k, out=x[1].lower(), text=x[2], src=x[3], files=source_files(x[3])))
    add("events.jsonl", *put); print("\n".join(bad + [f"{len(put)} results in, {len(bad)} left out"])); return len(put), len(bad)

def owe(by, text):
    k = "O" + tag(random.random(), by, text); add("events.jsonl", log("owe", by, tag=k, text=text.strip())); print(k); return k

def debts():
    O = {}
    for e in rows("events.jsonl"):
        if e["kind"] == "owe": O[e["tag"]] = e
        elif e["kind"] == "settle": O.pop(e["tag"], None)
    return O

def settle(by, k, text):
    if k not in debts(): sys.exit(f"nothing open under {k}")
    if not re.match(r"(?i)(done|dropped)\b.{12,}", text): sys.exit("start with done or dropped, then say how anybody can see it")
    add("events.jsonl", log("settle", by, tag=k, text=text))

def print_of(p):
    """what must stay: every line of a .md file, every byte of anything else"""
    return [tag(l.strip()) for l in p.read_text(encoding="utf-8", errors="replace").splitlines() if l.strip()] if p.suffix == ".md" else [p.stat().st_size, digest(p)]

def broken(n, was):
    p = HERE.parent / n
    if not p.is_file(): return "is gone"
    return "" if (not set(was) - set(print_of(p)) if p.suffix == ".md" else print_of(p) == was) else "was changed"

def frozen():
    F = {}
    for e in rows("events.jsonl"):
        if e["kind"] == "freeze": F |= {n: (f, e["t"]) for n, f in e["files"].items()}
    return F

def freeze(by, args):
    said = args.pop(0) if args and args[0].lower().startswith("owner:") else ""; F, P = frozen(), []
    for a in args:
        p = Path(a).resolve(); P += [q for q in sorted(p.rglob("*")) if q.is_file()] if p.is_dir() else [p] if p.is_file() else sys.exit(f"no such file: {a}")
    if not P: sys.exit("name the files or folders to lock")
    if hit := [name_of(p) for p in P if name_of(p) in F and broken(name_of(p), F[name_of(p)][0])]:
        why = quote_fault(said) if said else 'only the owner can allow that. Put their words first:  owner: "their words"'
        if why: sys.exit(f"{hit[0]} was locked and has changed since: {why}")
    add("events.jsonl", log("freeze", by, files={name_of(p): print_of(p) for p in P}, said=said)); print(f"{len(P)} files locked")

def git(*a):
    r = subprocess.run(["git", "-C", str(HERE), *a], capture_output=True, text=True); return r.stdout if r.returncode == 0 else ""

def guard():
    """[(wrong | open | note, sentence for the owner)]"""
    T, A, E, B, G = items(), state(), rows("events.jsonl"), bets(), []
    for n, (was, t) in frozen().items():
        if b := broken(n, was): G.append(("wrong", f"{n} {b} after it was locked on {when(t)}."))
    if git("rev-parse", "--verify", "HEAD"):
        for n in ("events.jsonl", "chat.jsonl", "LOG.md"):
            cut = [l.split() for l in git("log", "--no-renames", "--format=", "--numstat", "--", n).splitlines() + git("diff", "HEAD", "--no-renames", "--numstat", "--", n).splitlines()]
            if k := sum(int(c[1]) for c in cut if len(c) > 2 and c[1].isdigit()): G.append(("wrong", f"{k} {'line' if k == 1 else 'lines'} of the record {n} were changed or taken out later. It should only grow."))
        if who := sorted(set(filter(None, git("log", "--format=%(trailers:key=Co-Authored-By,valueonly)").splitlines()))): G.append(("note", f"Saved versions name a co-author: {', '.join(who)[:120]}."))
    else: G.append(("open", "The project has no saved version yet (git), so nobody could see a change to the record."))
    last = {}
    for b in B.values():
        if b["out"] in ("passed", "failed"): last[b["id"]] = b
        elif not b["out"] and time.time() - b["at"] > 86400: G.append(("open", f"The test {b['tag']} on {b['id']} ({b['way']}) was started on {when(b['t'])} and nobody told what came out."))
    for i, b in last.items():
        if b["out"] == "failed" and i in A and A[i]["s"] == "solved" and i in T: G.append(("wrong", f"{i} says solved, but its latest test failed: {b['came'].rstrip('.')}."))
    for i, a in A.items():
        if a["note"].startswith("The file behind") and i in T: G.append(("open", f"{i} lost its tick: a file it rests on was changed after the check."))
    for e in E:
        if e["kind"] == "careless": G.append(("note", f"{e['by']} called a planted error right on {when(e['t'])}. All their earlier approvals were taken back."))
        elif e["kind"] == "freeze" and e["said"]: G.append(("note", f"{', '.join(e['files'])[:120]} was changed on {when(e['t'])} with your words {e['said'][6:].strip()}."))
    for k, e in debts().items(): G.append(("open", f"{e['text']} ({e['by']}, {when(e['t'])}, {k})"))
    by = {(e["id"], mark(e)): e for e in E if e["kind"] == "answer"}
    if n := len({(e["id"], e["mark"]) for e in E if e["kind"] == "check" and e.get("ses") and by.get((e["id"], e["mark"]), {}).get("ses") == e["ses"]}):
        G.append(("note", f"{n} {'answer was' if n == 1 else 'answers were'} checked from the same session that wrote {'it' if n == 1 else 'them'}: a helper, or the same AI under a second name."))
    return sorted(G, key=lambda g: ("wrong", "open", "note").index(g[0]))

def told(G):
    """for the hook: what is wrong and was never told. Each thing stops a reply once."""
    p = HERE / ".guard-told"; old = p.read_text(encoding="utf-8").splitlines() if p.exists() else []; new = [s for k, s in G if k == "wrong" and s not in old]
    if new: p.write_text("\n".join(old + new) + "\n", encoding="utf-8")
    return new

def hook():
    p = HERE.parent / ".claude/settings.json"; S = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}; c = f'python3 "$CLAUDE_PROJECT_DIR/{HERE.name}/kit.py" guard --hook'
    if c in json.dumps(S, ensure_ascii=False).replace('\\"', '"'): print("it is there already"); return
    S.setdefault("hooks", {}).setdefault("Stop", []).append(dict(hooks=[dict(type="command", command=c, timeout=30)]))
    p.parent.mkdir(exist_ok=True); p.write_text(json.dumps(S, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"); print(f"added to {p}. It works from the next session on. To take it out, delete that entry")

def gate():
    """the holes in the plan"""
    out = []
    for n in ("GOAL.md", "KILLERS.md", "DESIGN.md", "PLAN.md"):
        L, head = lines(n), ""
        for k, l in enumerate(L):
            if l.startswith("## "): head = l[3:]
            elif re.match(r"\|[-| :]+\|$", l) and not (k + 1 < len(L) and re.search(r"\w", L[k + 1].replace("|", ""))): out.append(f"{n}: the table under '{head}' is empty")
            elif re.match(r"- [^|\[]+:$", l.strip()) and "Card for each part" not in head: out.append(f"{n}: '{l.strip()[2:-1]}' has no answer")
            elif l.startswith("- [ ] "): out.append(f"{n}: not ready: {l[6:]}")
    if not any(n.endswith("GOAL.md") for n in frozen()): out.append("GOAL.md is not locked: kit.py freeze <name> plan/GOAL.md")
    if not any(i["decides"] for i in items().values()): out.append("PROBLEMS.md: no item is marked (decides)")
    print("\n".join(out + [f"{len(out)} holes" if out else "the plan is complete"])); return out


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
    b = collections.Counter(x["out"] or "open" for x in bets().values())
    return dict(title=title, problems=P, chat=rows("chat.jsonl")[-300:], guard=watch(), tests=b)

LAST = [0., []]
def watch():
    """the guard for the page, at most every 20 seconds"""
    if time.time() - LAST[0] > 20: LAST[:] = time.time(), guard()
    return LAST[1]

def version():
    return "-".join(str((HERE / n).stat().st_mtime_ns if (HERE / n).exists() else 0) for n in ("PROBLEMS.md", "events.jsonl", "chat.jsonl")) + "-" + tag(watch())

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
    """tries every way to cheat that the kit claims to stop"""
    import contextlib, io, tempfile
    global HERE
    keep, conf = HERE, os.environ.get("CLAUDE_CONFIG_DIR")
    def no(f, *a):
        try: f(*a)
        except SystemExit as e: return str(e)
        raise AssertionError(f"{f.__name__} should have refused {a}")
    wrong = lambda: [s for k, s in guard() if k == "wrong"]
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()):
        root = Path(d).resolve() / "p"; HERE = root / "plan"; HERE.mkdir(parents=True); os.environ["CLAUDE_CONFIG_DIR"] = str(root.parent / "conf"); F = HERE / "proof.txt"; F.write_text("42\n")
        (HERE / "PROBLEMS.md").write_text("# T\n\n## First\n\n**Question:** Q?\n\n### Part\n\n- one (decides)\n- two\n\n## Second\n\n### Part\n\n- three\n", encoding="utf-8")
        number(); assert list(items()) == ["P1.1.1", "P1.1.2", "P2.1.1"] and items()["P1.1.1"]["decides"]
        t = (HERE / "PROBLEMS.md").read_text().replace("- P1.1.1 one (decides)\n", "- P1.1.1 one (decides)\n- between\n"); (HERE / "PROBLEMS.md").write_text(t); number()
        assert items()["P1.1.2"]["text"] == "two" and items()["P1.1.3"]["text"] == "between"      # old IDs stay
        good = "P1.1.1 | solved | The value is 42, read from the file itself | proof.txt"
        assert answer("Ann", good) == (1, 0) and views()["P1.1.1"] == "unchecked"
        assert answer("Ann", "P1.1.2 | solved | The value is 43, but no such file is there | gone.txt") == (0, 1)      # a source must exist
        assert answer("Ann", "P1.1.2 | solved | The value is probably 42, going by the file | proof.txt") == (0, 1)    # a guess
        assert answer("Ann", "P1.1.2 | test | The value is 42, read from the file itself | run it") == (0, 1)          # one sentence for two items
        assert answer("Ann", "P9.9.9 | test | An item that nobody ever put on the list | run it") == (0, 1)
        # the owner's words
        paint = 'P1.1.2 | ruled out | We never paint the wall, a cost | nobody asked | owner: "no paint on my walls"'
        assert answer("Ann", paint) == (0, 1)                                                                            # made up
        c = root.parent / "conf/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(root)); c.mkdir(parents=True); say_ = lambda text, **k: json.dumps(dict(type="user", message=dict(content=text), origin=dict(kind="human"), **k), separators=(",", ":")) + "\n"
        (c / "a.jsonl").write_text(say_("<pasted_content id=1>no paint on my walls</pasted_content> what is this") + say_("no paint on my walls", isSidechain=True)); assert answer("Ann", paint) == (0, 1)      # pasted, or told to a helper
        with open(c / "a.jsonl", "a") as h: h.write(say_("listen, No paint  on my walls ok"))
        assert answer("Ann", paint) == (1, 0) and state()["P1.1.2"]["text"].endswith("nobody asked")
        # blind checks and planted errors
        k = state()["P1.1.1"]["mark"]; right = f"P1.1.1 [{k}] | RIGHT | opened the file, it says 42"
        assert verdict("ann", right) == (0, 1) and verdict("Bob", right) == (0, 1)                                       # not your own, not without a sheet
        sheet = deal("Bob").read_text(); assert k in sheet and "Ann" not in sheet                                        # blind
        assert verdict("Bob", f"P1.1.1 [{k}] | RIGHT | fine") == (0, 1) and verdict("Bob", right) == (1, 0) and views()["P1.1.1"] == "ticked"
        answer("Ann", "P1.1.3 | solved | The second value is 17, from the same file | proof.txt")
        R = re.findall(r"## (P\S+) \[(\w+)\]", deal("Bob").read_text()); fake = next(x for x in R if x[1] not in {a["mark"] for a in state().values()}); line = lambda x, v: f"{x[0]} [{x[1]}] | {v} | opened the file and read it"
        assert "whole sheet" in no(verdict, "Bob", "\n".join(line(x, "RIGHT") for x in R if x != fake))
        assert "planted" in no(verdict, "Bob", "\n".join(line(x, "RIGHT") for x in R)) and views()["P1.1.1"] == "unchecked"      # waved through: earlier ticks fall too
        assert "no longer counts" in no(verdict, "Bob", "\n".join(line(x, "RIGHT") for x in R if x != fake))
        def honest(who):
            """works through sheets until none is left, and finds what was planted"""
            while p := deal(who):
                M = {a["mark"] for a in state().values()}; verdict(who, "\n".join(line(x, "RIGHT" if x[1] in M else "CAN'T TELL") for x in re.findall(r"## (P\S+) \[(\w+)\]", p.read_text())))
        honest("Cy"); assert views()["P1.1.1"] == "ticked"
        assert verdict("Cy", f"P1.1.1 [{k}] | TOO STRONG | one file only, says nothing about others") == (1, 0) and views()["P1.1.1"] == "disputed"
        assert verdict("Cy", right) == (1, 0) and views()["P1.1.1"] == "ticked"
        with open(F, "a") as h: h.write("more\n")
        assert views()["P1.1.1"] == "ticked"; F.write_text("43\nmore\n"); assert views()["P1.1.1"] == "unchecked" and any("lost its tick" in s for _, s in guard())      # a source that grew, a source that was changed
        F.write_text("42\nmore\n"); answer("Ann", good.replace("itself", "itself, one file only")); assert views()["P1.1.1"] == "unchecked" and verdict("Cy", right) == (0, 1)      # new words
        answer("Ann", "P1.1.1 | ruled out | It stops at 42, far below what we need | proof.txt"); k = state()["P1.1.1"]["mark"]
        for who, v in (("Cy", "unchecked"), ("Di", "ticked")):
            honest(who); assert views()["P1.1.1"] == v      # a no that ends the project takes two
        # tests: the line comes first, no result is lost, no third try of the same kind
        assert bet("Ann", "P2.1.1 | same filter | it looks good | it looks bad") == []
        no_t = lambda: bet("Ann", "P2.1.1 | same filter | above 60 percent | below 40 percent"); a = no_t()[0]
        assert result("Ann", f"{a} | passed | it reached 71 percent | proof.txt") == (1, 0); b = no_t()[0]; os.utime(F, (1, 1)); assert result("Ann", f"{b} | passed | it reached 71 percent | proof.txt") == (0, 1)      # the file is older than the line
        os.utime(F); assert result("Ann", f"{b} | failed | it reached 31 percent | proof.txt") == (1, 0) and result("Ann", f"{b} | passed | it reached 91 percent | proof.txt") == (0, 1)
        answer("Ann", "P2.1.1 | solved | The filter reaches 71 percent of the wall | proof.txt"); assert any("latest test failed" in s for s in wrong())
        c2 = no_t()[0]; result("Ann", f"{c2} | failed | it reached 30 percent | proof.txt"); assert no_t() == []; time.sleep(1.1); say("Ann", "META: stuck on the filter"); assert len(no_t()) == 1
        answer("Ann", "P2.1.1 | test | A new kind of test has to settle this one | run it"); assert not wrong()
        # debts
        k = owe("Ann", "The scan was refused, so nothing ran"); assert any("refused" in s for _, s in guard()); no(settle, "Ann", k, "ok"); settle("Ann", k, "done: scan ran, see proof.txt"); assert not debts()
        # locks
        G = HERE / "GOAL.md"; G.write_text("mark 60\n"); S = root / "score.py"; S.write_text("x = 1\n"); freeze("Ann", [str(G), str(S)]); G.write_text("mark 60\nmore\n"); assert not wrong()
        G.write_text("mark 40\n"); S.write_text("x = 2\n"); assert len(wrong()) == 2 and len(told(guard())) == 2 and not told(guard())
        assert "owner" in no(freeze, "Ann", [str(G)]) and "no message" in no(freeze, "Ann", ['owner: "make the mark 40 please"', str(G)])
        with open(c / "a.jsonl", "a") as h: h.write(json.dumps(dict(type="attachment", attachment=dict(prompt="make the mark 40 please", origin=dict(kind="human"))), separators=(",", ":")) + "\n")
        freeze("Ann", ['owner: "make the mark 40 please"', str(G)]); S.write_text("x = 1\n"); assert not wrong() and any("with your words" in s for _, s in guard())
        # the record only grows
        if shutil.which("git"):
            g = lambda *a: subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True); g("init", "-q"); g("add", "-A"); g("commit", "-qm", "1"); assert not wrong()
            say("Bob", "hello"); assert not wrong(); L = lines("events.jsonl"); (HERE / "events.jsonl").write_text("\n".join(L[1:]) + "\n"); assert any("events.jsonl" in s for s in wrong())
            g("commit", "-qam", "2"); assert any("events.jsonl" in s for s in wrong()); g("commit", "-q", "--allow-empty", "-m", "3\n\nCo-Authored-By: X <x@x>"); assert any("co-author" in s for _, s in guard())
        hook(); hook(); assert len(json.loads((root / ".claude/settings.json").read_text())["hooks"]["Stop"]) == 1
        wait("Ann", 0); assert (HERE / ".seen-ann").exists(); no(say, "Owner", "do it"); assert data()["problems"][0]["parts"][0]["items"][0]["view"] == "ticked" and data()["tests"]["failed"] == 2
    HERE = keep; os.environ.pop("CLAUDE_CONFIG_DIR") if conf is None else os.environ.update(CLAUDE_CONFIG_DIR=conf); print("kit is fine")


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
        elif c == "freeze" and len(a) > 2: freeze(a[1], a[2:])
        elif c == "bet" and len(a) > 1: bet(a[1], text_in(a[2:]))
        elif c == "result" and len(a) > 1: result(a[1], text_in(a[2:]))
        elif c == "owe" and len(a) > 2: owe(a[1], " ".join(a[2:]))
        elif c == "settle" and len(a) > 3: settle(a[1], a[2], " ".join(a[3:]))
        elif c == "gate": gate()
        elif c == "hook": hook()
        elif c == "guard" and "--hook" in a:
            if not json.load(sys.stdin).get("stop_hook_active") and (new := told(guard())):
                print(json.dumps(dict(decision="block", reason="The project guard found something the owner has not heard yet. Tell them in this reply, one plain line for each, and say what you do about it:\n" + "\n".join(new)), ensure_ascii=False))
        elif c == "guard":
            G = guard(); print("\n".join(f"{k.upper():5}  {s}" for k, s in G) or "nothing found"); sys.exit(any(k == "wrong" for k, _ in G))
        elif c == "say" and len(a) > 1: say(a[1], " ".join(a[2:]) or sys.stdin.read())
        elif c == "wait" and len(a) > 1: wait(a[1], float(a[2]) if len(a) > 2 else 540.)
        elif c == "read": talk(rows("chat.jsonl")[-(int(a[1]) if len(a) > 1 else 20):])
        elif c == "selftest": selftest()
        else: print(__doc__)
    except (KeyboardInterrupt, BrokenPipeError): pass
