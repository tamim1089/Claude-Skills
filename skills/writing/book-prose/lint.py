#!/usr/bin/env python3
"""Lint a draft section against the book's prose rules.

Usage:
    python3 scripts/lint.py book/content/systems/memory.md
    python3 scripts/lint.py book/content/**/*.md --json
    python3 scripts/lint.py draft.md --quiet     # findings only, no explanations

Put <!-- lint-ignore --> ... <!-- /lint-ignore --> around a span that quotes
the tells rather than committing them, or <!-- lint-ignore-file --> at the top
of a whole such file.

Why this exists. Vocabulary is the shallow layer and any writer can scrub it by
hand. The measurable layer underneath is grammar, and the rates below come from
a 33-million-word human/model parallel corpus (Reinhart et al. 2024,
arXiv:2410.16107), which separated human from model text at 93 to 98 percent
accuracy using grammatical counts alone. This script measures the same things
so you can see where a draft sits.

Nothing here is a verdict. Every check reports a rate and a threshold, and a
threshold is a prompt to look, not a rule that the text broke. The two checks
worth caring about most are causal density and participial tails.

Exit code is 0 unless --strict is passed, in which case any HARD finding
exits 1 so this can run in a pre-commit hook.
"""

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

# ---------------------------------------------------------------- vocabulary

# Tier 1 and the high-multiple measured words. Not the full 1,030-entry list:
# these are the ones with either a measured spike or a phrase-level shape.
# The full tiered list lives in references/ai-writing-tells.md.
WORDS_HARD = """
delve delves delving underscore underscores underscoring tapestry testament
intricate intricacies meticulous meticulously commendable realm realms
showcase showcases showcasing pivotal palpable camaraderie cacophony solace
amidst fleeting unravel unraveling seamless seamlessly vibrant multifaceted
nuanced foster fostering leverage leveraging harness harnessing garner
elevate elevating boast boasts myriad plethora bespoke holistic synergy
groundbreaking transformative revolutionize unprecedented unlock unleash
empower empowering navigate navigating captivate captivating compelling
cornerstone backbone bedrock forefront trailblazing paradigm ecosystem
crucial vital indispensable paramount invaluable
""".split()

WORDS_SOFT = """
comprehensive robust significant essential key core fundamental notable
noteworthy remarkable profound striking innovative advanced sophisticated
insights takeaways implications landscape avenues prospects opportunities
matters actually
""".split()

PHRASES = [
    r"\bnot only\b.{0,60}?\bbut\b",
    r"\bit(?:'s| is) not\b.{0,50}?\bit(?:'s| is)\b",
    r"\bnot just\b.{0,50}?\bbut\b",
    r"\b(?:it is|it's) (?:important|worth) (?:to note|noting|remembering)\b",
    r"\bin (?:summary|conclusion)\b",
    r"\bto (?:sum up|summarize)\b",
    r"^\s*(?:overall|moreover|furthermore|additionally)\b",
    r"\bat the end of the day\b",
    r"\bin (?:today's|the modern) (?:fast-paced |digital |ever-\w+ )?(?:world|age|era|landscape)\b",
    r"\bhave you ever wondered\b",
    r"\bwhy (?:this|it) matters\b",
    r"\bfrom \w+ to \w+\b",
    r"\bstands? as a testament\b",
    r"\bpaving the way\b",
    r"\bplays? a (?:vital|crucial|key|pivotal) role\b",
    r"\b(?:studies|research) (?:show|suggest)\b",
    r"\bexperts (?:agree|say)\b",
    r"\bsome (?:critics |)argue\b",
    r"\bhas been described as\b",
    r"\bdespite (?:its|these) (?:challenges|limitations)\b",
    r"\bfurther research is needed\b",
    r"\bas of my last update\b",
    r"\bgreat question\b",
]

# Nominalizing suffixes. -ment/-tion/-ance are the productive ones; the corpus
# measured nominalizations at roughly 2.1x the human rate in GPT output.
NOMINAL = re.compile(
    r"\b\w{4,}(?:tion|sion|ment|ance|ence|ity|ness|ization|isation)s?\b", re.I
)

# A trailing participial clause: comma, then an -ing word, before end of
# sentence. Measured at roughly 5x the human rate. The single most reliable
# grammatical tell.
TRAILING_ING = re.compile(r",\s+(\w+ing)\b(?=[^.!?]*[.!?])")
LEADING_ING = re.compile(r"(?:^|[.!?]\s+)(\w+ing)\b[^.!?]{0,80}?,")

CAUSAL = re.compile(r"\b(?:because|since|so that|which is why|that is why)\b", re.I)
CONTRACTION = re.compile(r"\b\w+['\u2019](?:t|s|re|ve|ll|d|m)\b", re.I)

# "The drop": a short declarative sentence set after a long one for percussive
# emphasis. Parataxis in craft terms, degraded into "broetry" in its mass form.
# Gary Provost taught that sentence length should track what the sentence is
# doing; the formula that followed drops a short sentence wherever emphasis is
# wanted, whether the content earns it or not. It matters here for a specific
# reason: this script scores rhythm as sentence-length variation, so a drumroll
# short sentence RAISES the score. That is Goodhart's law running inside the
# tool. The honest test is not "no short sentences" but "a short sentence must
# carry a fact the long one could not hold", so this check flags a short
# sentence that introduces no new content word over the sentence before it.
# Words that do not count as carrying a new fact: function words, pronouns,
# demonstratives, auxiliaries, and the bare copula.
DROP_STOP = set("""
a an the this that these those it its they them their there here what which who
whom whose is are was were be been being am do does did has have had will would
can could may might must shall should and or but so then thus for nor yet not no
of to in on at by with from as into onto over under out up down off about if when
while whether i you he she we me my your our his her one only just also very too
much more most less least same another other each every all any some no none what
that's it's there's here's how why now still yet again only very simply merely
""".split())

def _content_words(sentence):
    out = set()
    for w in re.findall(r"[A-Za-z][A-Za-z'\u2019-]*", sentence.lower()):
        if len(w) >= 3 and w not in DROP_STOP:
            out.add(w)
    return out

def empty_drops(sents, max_words=8):
    """Short declarative sentences that add no new content word over the prior
    sentence. Each is a candidate drumroll: rhythm without a new fact."""
    hits = []
    for i in range(1, len(sents)):
        s = sents[i].strip()
        words = s.split()
        if len(words) > max_words or not s.endswith("."):
            continue
        if len(sents[i - 1].split()) < 14:   # only a drop AFTER a long sentence
            continue
        if not (_content_words(s) - _content_words(sents[i - 1])):
            hits.append(s)
    return hits

EM_DASH = re.compile(r"[\u2014\u2013]")
SEMICOLON = re.compile(r";")
CURLY = re.compile(r"[\u2018\u2019\u201c\u201d]")
TITLE_CASE_HEAD = re.compile(r"^#{1,6}\s+(?:[A-Z]\w+\s+){2,}[A-Z]\w+\s*$", re.M)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
BOLD = re.compile(r"\*\*[^*\n]+\*\*")

SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"'\u201c])")

# Thresholds, per 1,000 words unless noted. Derived from the human rates in the
# parallel corpus, with slack: these flag a draft that is well outside the
# human band, not one that merely touches it.
THRESH = {
    "trailing_ing_per_1k": 4.0,   # human ~1.7 for all participial clauses
    "nominal_pct": 7.0,           # share of words that are nominalizations
    "causal_per_1k": 1.0,         # human ~1.5 for "because" alone; models ~0.3
    "sentence_len_cv": 0.35,      # coefficient of variation; low means flat
    "bold_per_1k": 6.0,
}


IGNORE_BLOCK = re.compile(
    r"<!--\s*lint-ignore\s*-->.*?<!--\s*/lint-ignore\s*-->", re.S)
IGNORE_FILE = re.compile(r"<!--\s*lint-ignore-file\s*-->")


def strip_markdown(text):
    """Remove code blocks, inline code, URLs, link targets, and ignored spans.

    The lint-ignore markers matter for any document that quotes the tells
    rather than committing them, such as this skill's own reference files.
    Without them a list of banned words scores as a pile of banned words.
    """
    text = IGNORE_BLOCK.sub(" ", text)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`\n]+`", " ", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"https?://\S+", " ", text)
    return text


def sentences(prose):
    out = []
    for line in prose.split("\n"):
        line = line.strip()
        if not line or line.startswith("#") or line.startswith(">"):
            continue
        line = re.sub(r"^[-*+]\s+|^\d+\.\s+", "", line)
        out.extend(s for s in SENT_SPLIT.split(line) if len(s.split()) > 1)
    return out


def analyse(path):
    raw = Path(path).read_text(encoding="utf-8", errors="replace")
    if IGNORE_FILE.search(raw):
        return None
    prose = strip_markdown(raw)
    words = re.findall(r"[A-Za-z][A-Za-z'\u2019-]*", prose)
    n = len(words) or 1
    per1k = lambda c: round(c * 1000 / n, 2)
    lower = [w.lower() for w in words]

    sents = sentences(prose)
    lens = [len(s.split()) for s in sents] or [0]
    mean_len = statistics.mean(lens)
    cv = (statistics.pstdev(lens) / mean_len) if mean_len else 0.0

    hard_hits, soft_hits = {}, {}
    for w in WORDS_HARD:
        c = lower.count(w)
        if c:
            hard_hits[w] = c
    for w in WORDS_SOFT:
        c = lower.count(w)
        if c:
            soft_hits[w] = c

    phrase_hits = []
    for pat in PHRASES:
        for m in re.finditer(pat, prose, re.I | re.M):
            phrase_hits.append(m.group(0).strip()[:70])

    drops = empty_drops(sents)
    trailing = [m.group(1) for m in TRAILING_ING.finditer(prose)]
    leading = [m.group(1) for m in LEADING_ING.finditer(prose)]
    nominals = NOMINAL.findall(prose)
    causal = CAUSAL.findall(prose)
    because_only = len(re.findall(r"\bbecause\b", prose, re.I))

    return {
        "file": str(path),
        "words": n,
        "sentences": len(sents),
        "punctuation": {
            "em_dash": len(EM_DASH.findall(raw)),
            "semicolon": len(SEMICOLON.findall(prose)),
            "curly_quotes": len(CURLY.findall(raw)),
            "title_case_headings": len(TITLE_CASE_HEAD.findall(raw)),
            "emoji": len(EMOJI.findall(raw)),
            "bold_per_1k": per1k(len(BOLD.findall(raw))),
        },
        "grammar": {
            "trailing_ing_per_1k": per1k(len(trailing)),
            "trailing_ing_examples": trailing[:8],
            "leading_ing_per_1k": per1k(len(leading)),
            "nominal_pct": round(len(nominals) * 100 / n, 2),
            "nominal_examples": sorted(set(x.lower() for x in nominals))[:12],
            "causal_per_1k": per1k(len(causal)),
            "because_count": because_only,
            "contractions_per_1k": per1k(len(CONTRACTION.findall(prose))),
            "empty_drops": len(drops),
            "empty_drop_examples": drops[:6],
        },
        "rhythm": {
            "mean_sentence_len": round(mean_len, 1),
            "sentence_len_cv": round(cv, 3),
            "longest": max(lens),
            "shortest": min(lens),
        },
        "vocabulary": {
            "tier1_hits": hard_hits,
            "soft_hits": soft_hits,
            "phrase_hits": phrase_hits,
        },
    }


def findings(r):
    """Turn measurements into ordered, explained findings."""
    out = []
    g, p, rh, v = r["grammar"], r["punctuation"], r["rhythm"], r["vocabulary"]

    if g["causal_per_1k"] < THRESH["causal_per_1k"]:
        out.append((
            "HARD", "causal density",
            f'{g["because_count"]} uses of "because", {g["causal_per_1k"]}/1k causal markers',
            "Models use \"because\" at one fifth the human rate. A teaching section "
            "with almost no explicit causes has named almost no causes. Go through "
            "the claims and ask which one has a reason you could state.",
        ))
    if g["trailing_ing_per_1k"] > THRESH["trailing_ing_per_1k"]:
        out.append((
            "HARD", "participial tails",
            f'{g["trailing_ing_per_1k"]}/1k (human band is near 1.7 for all '
            f'participial clauses): {", ".join(g["trailing_ing_examples"][:5])}',
            "The strongest grammatical tell, measured at roughly 5x human rate. "
            "For each one ask what the tail does. Consequence: make it its own "
            "sentence with a cause. Significance: delete it. Simultaneous action: "
            "keep, but only one per sentence.",
        ))
    if g["empty_drops"] >= 2:
        out.append((
            "SOFT", "the drop",
            f'{g["empty_drops"]} short sentences add no new content word over the '
            f'one before: {" / ".join(g["empty_drop_examples"][:4])}',
            "A short declarative sentence dropped after a long one for percussive "
            "emphasis (parataxis, in its mass form broetry). It games this very "
            "script, since rhythm is scored as sentence-length variation, so a "
            "drumroll raises the score. Keep a short sentence only when it carries "
            "a fact the long one could not hold. If it just restates or adds "
            "weight, fold it back in or cut it.",
        ))
    if g["nominal_pct"] > THRESH["nominal_pct"]:
        out.append((
            "SOFT", "nominalization",
            f'{g["nominal_pct"]}% of words: {", ".join(g["nominal_examples"][:8])}',
            "Roughly 2.1x human rate in model output. Turn the noun back into the "
            "verb it was built from. \"The implementation of the scheduler\" is "
            "\"the scheduler runs\".",
        ))
    if rh["sentence_len_cv"] < THRESH["sentence_len_cv"] and r["sentences"] > 8:
        out.append((
            "SOFT", "flat rhythm",
            f'CV {rh["sentence_len_cv"]}, mean {rh["mean_sentence_len"]} words, '
            f'range {rh["shortest"]}-{rh["longest"]}',
            "Burstiness is attention varying. Uniform sentence length is the "
            "signature of text written without effort spikes. Shorten at the hard "
            "part, let the connective passages run.",
        ))
    if p["em_dash"] or p["semicolon"]:
        out.append((
            "HARD", "banned punctuation",
            f'{p["em_dash"]} em dashes, {p["semicolon"]} semicolons',
            "The book bans both outright. Rewrite the sentence rather than "
            "swapping in a comma, since the dash usually marks a clause that "
            "wanted to be its own sentence.",
        ))
    for k, label in [("curly_quotes", "curly quotes"),
                     ("title_case_headings", "Title Case headings"),
                     ("emoji", "emoji")]:
        if p[k]:
            out.append(("SOFT", label, str(p[k]),
                        "Formatting tell from the Wikipedia field guide."))
    if p["bold_per_1k"] > THRESH["bold_per_1k"]:
        out.append((
            "SOFT", "boldface density", f'{p["bold_per_1k"]}/1k',
            "Preference models reward bold text, so models overuse it. Bold the "
            "term at first definition and nowhere else.",
        ))
    if v["phrase_hits"]:
        out.append((
            "HARD", "banned frames",
            "; ".join(sorted(set(v["phrase_hits"]))[:8]),
            "These survive find-and-replace, which is why they matter more than "
            "vocabulary. There is no technical exemption for any of them.",
        ))
    if v["tier1_hits"]:
        items = ", ".join(f"{k} x{c}" for k, c in
                          sorted(v["tier1_hits"].items(), key=lambda x: -x[1])[:12])
        out.append((
            "SOFT", "tier 1 vocabulary", items,
            "Rewrite unless the word is the actual technical name of the thing. "
            "Density is the signal, so one hit is noise and eight is a diagnosis.",
        ))
    if len(v["soft_hits"]) >= 6:
        out.append((
            "INFO", "soft vocabulary cluster",
            ", ".join(sorted(v["soft_hits"])),
            "Individually fine. Appearing together suggests the section is "
            "describing importance rather than stating facts.",
        ))
    order = {"HARD": 0, "SOFT": 1, "INFO": 2}
    return sorted(out, key=lambda f: order[f[0]])


def report(r, quiet=False):
    fs = findings(r)
    hard = sum(1 for f in fs if f[0] == "HARD")
    print(f'\n{r["file"]}  {r["words"]} words, {r["sentences"]} sentences')
    print("-" * 72)
    if not fs:
        print("No findings. Check the grounding items by hand: verified links, "
              "and at least one specific only the author could supply.")
        return hard
    for level, name, detail, why in fs:
        print(f"[{level}] {name}: {detail}")
        if not quiet:
            for line in _wrap(why, 68):
                print(f"       {line}")
            print()
    print("-" * 72)
    print("Not checkable here, check by hand:")
    print("  - every named person, paper, and figure verified with curl")
    print("  - at least one specific the author owns and a model could not invent")
    print("  - the section teaches the model before the machinery")
    return hard


def _wrap(text, width):
    words, line, out = text.split(), "", []
    for w in words:
        if len(line) + len(w) + 1 > width:
            out.append(line)
            line = w
        else:
            line = f"{line} {w}".strip()
    if line:
        out.append(line)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json", action="store_true", help="raw measurements")
    ap.add_argument("--quiet", action="store_true", help="findings without explanations")
    ap.add_argument("--strict", action="store_true", help="exit 1 on any HARD finding")
    a = ap.parse_args()

    results = [r for r in (analyse(p) for p in a.paths if Path(p).is_file())
               if r is not None]
    if not results:
        print("No readable files.", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(results, indent=2))
        return 0
    total_hard = sum(report(r, a.quiet) for r in results)
    return 1 if (a.strict and total_hard) else 0


if __name__ == "__main__":
    sys.exit(main())
