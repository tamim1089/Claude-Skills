#!/usr/bin/env python3
"""Keeps ~/.claude/skills and this repository the same, in both directions, updates the README tables, and pushes.

  python3 sync.py                                      fetches from GitHub, shows what is new or changed, copies nothing
  python3 sync.py --push [name=category ...]           copies both ways, checks, commits and pushes; a new skill needs its category once
  python3 sync.py --push --skip name,name              leaves these out

It stops before the commit if a file holds something that looks like a key, a password, an e-mail address or a phone number.
What was edited on GitHub since the last sync goes to the laptop. A file edited on both sides stops the sync, so no work is lost. Nothing is ever deleted.
`.sync-keep` names what stays out or keeps its public wording: skill or skill/file, then the reason."""
import filecmp, re, shutil, subprocess, sys
from pathlib import Path

HERE, FROM = Path(__file__).resolve().parent, Path.home() / ".claude/skills"
JUNK = {"__pycache__", "node_modules", ".git", ".DS_Store"}
SECRET = {"key": r"\b(gh[pousr]_\w{30,}|github_pat_\w{30,}|sk-[A-Za-z0-9][\w-]{31,}|AKIA[0-9A-Z]{16}|AIza[\w-]{34,}|xox[baprs]-[\w-]{10,})|BEGIN [A-Z ]*PRIVATE KEY",
          "password": r"(?i)\bpass(word|wd)?\s*[=:]\s*['\"][^'\"\s<{$]{6,}['\"]",
          "e-mail": r"\b[\w.+-]+@(?!example\.|\w*\.?example\b)[\w-]+\.(com|net|org|edu|io|ae|ac)\b",
          "phone": r"\+\d{1,3}[ -]?\d{2}[ -]?\d{3}[ -]?\d{4}\b"}
git = lambda *a: subprocess.run(["git", "-C", str(HERE), *a], capture_output=True, text=True)


def files(d):
    return {p.relative_to(d) for p in d.rglob("*") if p.is_file() and not JUNK & set(p.relative_to(d).parts)}

def ignored(paths):
    """what .gitignore keeps out"""
    r = subprocess.run(["git", "-C", str(HERE), "check-ignore", "--stdin"], input="\n".join(map(str, paths)), capture_output=True, text=True)
    return set(r.stdout.splitlines())

def side(rel, mine):
    """who has the newer version of a file: 'laptop', 'github', or 'both' when it was edited on both sides since the last sync"""
    at = lambda ref: git("rev-parse", "-q", "--verify", f"{ref}:{rel}").stdout.strip()
    me, last = git("hash-object", str(mine)).stdout.strip(), at("refs/sync/last")
    if not git("rev-parse", "-q", "--verify", "refs/sync/last").stdout:          # first sync on this computer: an old version of the file means GitHub is newer
        return "github" if me in git("log", "--follow", "--raw", "--no-abbrev", "--format=", "--", rel).stdout else "laptop"
    return "github" if me == last else "laptop" if at("HEAD") == last else "both"

def compare():
    keep = {l.split()[0] for l in (HERE / '.sync-keep').read_text().splitlines() if l.strip()} if (HERE / '.sync-keep').exists() else set()
    there = {p.parent.name: p.parent for p in HERE.glob("skills/*/*/SKILL.md")}
    here = {p.parent.name: p.parent for p in FROM.glob("*/SKILL.md")}
    new, changed, get, both = {}, {}, [], []
    for n, d in sorted(here.items()):
        if n in keep: continue
        to = there.get(n, HERE / "skills/_" / n); F = files(d); out = ignored([to / f for f in F])
        F = [f for f in sorted(F) if str(to / f) not in out and f'{n}/{f}' not in keep and not ((to / f).is_file() and filecmp.cmp(d / f, to / f, shallow=False))]
        if n not in there: new[n] = F; continue
        who = {f: side(str((to / f).relative_to(HERE)), d / f) if (to / f).is_file() else "laptop" for f in F}
        get += [(to / f, d / f) for f in F if who[f] == "github"] + [(to / f, d / f) for f in sorted(files(to)) if not (d / f).exists()]
        both += [f"{n}/{f}" for f in F if who[f] == "both"]
        if F := [f for f in F if who[f] == "laptop"]: changed[n] = F
    get += [(d / f, FROM / n / f) for n, d in sorted(there.items()) if n not in here and n not in keep for f in sorted(files(d))]
    return new, changed, get, both, there

def summary(skill):
    """first sentence of the description, 160 characters at most, the way the README shows it"""
    head = (skill / "SKILL.md").read_text(encoding="utf-8").split("\n---", 1)[0]
    m = re.search(r"^description:[ \t]*(?:[>|][+-]?[ \t]*\n)?(.*(?:\n[ \t]+.*)*)", head, re.M)
    t = " ".join(m[1].split()).strip("'\"") if m else ""
    t = re.split(r"(?<=[.!?])\s+(?=[A-Z])", t)[0].replace("|", "/")
    return t if len(t) <= 160 else t[:158].rsplit(" ", 1)[0].rstrip(",;:") + "\u2026"

def readme(where):
    """one table row for each new or changed skill, tables sorted by name, counts made fresh"""
    p = HERE / "README.md"; t = p.read_text(encoding="utf-8")
    for n, cat in where.items():
        row = f"| [`{n}`](skills/{cat}/{n}/SKILL.md) | {summary(HERE / 'skills' / cat / n)} |"
        old = re.search(rf"^\| \[`{re.escape(n)}`\]\(.*$", t, re.M)
        if old: t = t.replace(old[0], row); continue
        S = re.split(r"(?m)^(?=## )", t)
        k = next((i for i, s in enumerate(S) if re.search(rf"^\| \[`.*\]\(skills/{cat}/", s, re.M) or f"<!-- {cat} -->" in s), None)
        if k is None: sys.exit(f"README has no table for '{cat}'. Add a heading with an empty table and <!-- {cat} --> under it.")
        L = S[k].rstrip("\n").split("\n"); rows = sorted([l for l in L if l.startswith("| [`")] + [row], key=str.lower)
        S[k] = "\n".join([l for l in L if not l.startswith("| [`")] + rows) + "\n\n"; t = "".join(S)
    S = re.split(r"(?m)^(?=## )", t)
    for i, s in enumerate(S):
        c = len(re.findall(r"^\| \[`", s, re.M)); S[i] = re.sub(r"\A(## .*)\(\d+\)", rf"\g<1>({c})", s) if c else s
    t = re.sub(r"A collection of \d+ ", f"A collection of {len(list(HERE.glob('skills/*/*/SKILL.md')))} ", "".join(S))
    p.write_text(t.rstrip("\n") + "\n", encoding="utf-8")

def private(paths):
    hits = []
    for p in paths:
        b = p.read_bytes()
        if b"\0" in b[:4000]: continue
        for k, l in enumerate(b.decode("utf-8", "replace").splitlines(), 1):
            hits += [f"  {p.relative_to(HERE)}:{k}  looks like a {what}" for what, pat in SECRET.items() if re.search(pat, l)]
    return hits


def main(a):
    push = "--push" in a; skip = set(a[a.index("--skip") + 1].split(",")) if "--skip" in a else set(); cats = dict(x.split("=", 1) for x in a if "=" in x)
    if git("status", "--porcelain", "skills").stdout: sys.exit("skills/ holds changes that were never committed. Look at them first: git status")
    r = git("pull", "--ff-only", "-q")
    if r.returncode: sys.exit("could not fetch the newest version: " + r.stderr.strip()[-300:])
    new, changed, get, both, there = compare(); new = {n: F for n, F in new.items() if n not in skip}; changed = {n: F for n, F in changed.items() if n not in skip}
    for n, F in new.items(): print(f"new      {n}, {len(F)} files{', category ' + cats[n] if n in cats else ', needs a category'}")
    for n, F in changed.items(): print(f"changed  {n}: {', '.join(map(str, F[:4]))}{' and more' if len(F) > 4 else ''}")
    for n in sorted({b.relative_to(FROM).parts[0] for a, b in get}): print(f"from GitHub  {n}: {', '.join(str(b.relative_to(FROM / n)) for a, b in get if b.is_relative_to(FROM / n))[:200]}")
    if both: sys.exit("STOPPED, edited on both sides since the last sync. Merge these by hand first: " + ", ".join(both))
    if not new and not changed and not get: print("laptop and GitHub are the same"); return
    if not push: return
    if miss := [n for n in new if n not in cats]: sys.exit(f"say where these belong, for example {miss[0]}=thinking. Categories: {', '.join(sorted(p.name for p in (HERE / 'skills').iterdir()))}")
    for a, b in get: b.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(a, b)
    if get: print(f"{len(get)} files copied to the laptop")
    if not new and not changed: git("update-ref", "refs/sync/last", "HEAD"); return
    where = {n: cats[n] for n in new} | {n: there[n].parent.name for n in changed}; put = []
    for n, cat in where.items():
        for f in {**new, **changed}[n]:
            to = HERE / "skills" / cat / n / f; to.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(FROM / n / f, to); put.append(to)
    if hits := private(put): print("STOPPED, nothing committed. Look at these lines, then run again:"); print("\n".join(hits)); git("checkout", "--", "skills"); [p.unlink() for p in put if git("ls-files", "--error-unmatch", str(p)).returncode]; sys.exit(1)
    readme(where); git("add", "-A")
    text = ". ".join(x for x in (("Add " + ", ".join(new)) if new else "", ("Update " + ", ".join(changed)) if changed else "") if x)
    r = git("commit", "-q", "-m", text)
    if r.returncode: sys.exit(r.stdout + r.stderr)
    r = git("push", "-q"); print(r.stderr.strip()[-300:])
    local, remote = git("rev-parse", "HEAD").stdout[:7], git("ls-remote", "origin", "HEAD").stdout[:7]
    if local == remote: git("update-ref", "refs/sync/last", "HEAD")
    print(f"pushed {local}: {text}" if local == remote else f"NOT pushed: here {local}, on GitHub {remote}")

if __name__ == "__main__":
    main(sys.argv[1:]) if not {"-h", "--help"} & set(sys.argv) else print(__doc__)
