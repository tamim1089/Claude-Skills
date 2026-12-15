#!/usr/bin/env python3
"""Flag clusters of AI-writing signs in Markdown prose, layer by layer.

The output is a revision aid, not an authorship verdict. Single hits are weak
evidence; paragraphs and sections that combine several different signs are
worth rereading. Feature IDs match references/ai-tells-by-layer.md.

Usage:
  tells_lint.py FILE.md [FILE.md ...]          report per file
  tells_lint.py --baseline DIR FILE.md ...     also report density ratio vs human text in DIR
  tells_lint.py --self-test                    run positive and negative fixtures
  tells_lint.py --max-clusters N FILE.md       exit 1 if more than N flagged paragraphs
"""

import argparse
import re
import statistics
import sys
from pathlib import Path

# ---------------------------------------------------------------- word lists

AI_VOCAB = r"""delve|delves|delving|crucial|pivotal|tapestry|underscore|underscores|underscored|underscoring|
showcase|showcases|showcasing|testament|intricate|intricacies|notably|meticulous|meticulously|foster|fosters|
fostering|seamless|seamlessly|robust|leverage|leverages|leveraging|multifaceted|nuanced|holistic|paramount|
realm|realms|embark|embarks|elevate|elevates|harness|harnesses|harnessing|unlock|unlocks|unlocking|bustling|
commendable|noteworthy|invaluable|ever-evolving|game-changer|game-changing|synergy|synergies"""
PROMO = r"""vibrant|nestled|boasts|boasting|in the heart of|rich heritage|groundbreaking|transformative|cutting-edge|
state-of-the-art|world-class|breathtaking|stunning|renowned|unparalleled|unrivaled|unwavering"""
PLACEHOLDER = r"""the landscape|the realm|the journey|the intersection|the fabric|the heart of|valuable insights|
the gap(?! between)|the broader context|the bigger picture"""
STOCK = r"""plays? an? (?:crucial|pivotal|vital|key|significant|important|central) role|in today's (?:world|landscape)|
a wide (?:range|array|variety) of|a myriad of|a plethora of|at the end of the day|when it comes to|
it goes without saying|paving the way|a deep dive|shed(?:s|ding)? light on|stands? the test of time"""
NOUNPREP = r"""in the context of|the role of|in terms of|with respect to|with regard to|in the realm of|on the basis of"""
FICTION = r"""\bElara\b|\bElias\b|lighthouse keeper|clockmaker|shivers? (?:ran|run|running) down"""
ANIMATE_SUBJ = r"""data|code|protocol|system|framework|model|structure|table|function|compiler|kernel|chapter|book|section|
invariant|check|algorithm|universe|machine|network|hash"""
ANIMATE_VERB = r"""tells|decides|wants|knows|believes|promises|borrows|pays|hides|dreams|refuses|trusts|remembers|
forgets|whispers|demands|insists|craves|fears"""
STANCE = r"""\bI think\b|\bwe think\b|\bprobably\b|\blikely\b|\bunlikely\b|\bseems?\b|\bsuspect\b|\bin my view\b|
\bsurprising(?:ly)?\b|\bI was wrong\b|\bwe do not know\b|\bunclear\b"""


def rx(words, flags=re.I):
    return re.compile(r"\b(?:" + re.sub(r"\s*\n\s*", "", words) + r")\b", flags)


# ---------------------------------------------------------------- features
# (id, layer, description, compiled regex applied to cleaned paragraph text)
TEXT_FEATURES = [
    ("P-emdash", "punctuation", "em dash", re.compile("—")),
    ("P-colonreveal", "punctuation", "colon reveal at sentence end",
     re.compile(r"(?:^|[.!?]\s)[A-Z][A-Za-z'-]*(?: [^\s.:!?]+){1,6}:\s+[A-Za-z][^.:!?]{1,40}[.!]")),
    ("P-splice", "punctuation", "possible comma splice",
     re.compile(r", (?:it|this|that|they|these|we) (?:is|are|was|were)\b")),
    ("W-aivocab", "words", "excess 'AI vocabulary'", rx(AI_VOCAB)),
    ("W-additive", "words", "sentence-initial Additionally/Moreover/Furthermore",
     re.compile(r"(?:^|[.!?]\s+)(?:Additionally|Moreover|Furthermore|Notably|Importantly),")),
    ("W-promo", "words", "promotional word", rx(PROMO)),
    ("W-placeholder", "words", "abstract placeholder noun", rx(PLACEHOLDER)),
    ("W-fiction", "words", "stock fiction name or setting", re.compile(FICTION, re.I)),
    ("C-stock", "combinations", "stock phrase", rx(STOCK)),
    ("C-nounprep", "combinations", "noun-preposition bundle", rx(NOUNPREP)),
    ("S-copula", "sentence", "copula avoidance (serves as / stands as)",
     re.compile(r"\b(?:serves?|stands?|acts?|functions?) as (?:a|an|the)\b", re.I)),
    ("S-ingtail", "sentence", "participle tail (…, highlighting …)",
     re.compile(r", (?:highlighting|underscoring|emphasizing|emphasising|showcasing|reflecting|demonstrating|"
                r"illustrating|ensuring|cementing|solidifying|marking|signaling|signalling|paving)\b", re.I)),
    ("S-notxbuty", "sentence", "negative parallelism (not X but Y / it's not X, it's Y)",
     re.compile(r"\bnot (?:just|only|merely|simply)\b[^.!?]{0,80}\bbut\b|\bit'?s not\b[^.!?]{0,80}[,;:—-]\s*it'?s\b|"
                r"\bisn'?t (?:about|just)\b[^.!?]{0,60}[.;]\s*It'?s\b|\bno \w+, no \w+, (?:just|only)\b", re.I)),
    ("S-rather", "sentence", "Y rather than X", re.compile(r"\brather than\b", re.I)),
    ("S-triad", "sentence", "list of exactly three",
     re.compile(r"\b\w+(?: \w+)?, \w+(?: \w+)?,? and \w+(?: \w+)?\b")),
    ("S-animate", "sentence", "inanimate subject with human verb",
     re.compile(r"\bthe (?:" + re.sub(r"\s*\n\s*", "", ANIMATE_SUBJ) + r") (?:" +
                re.sub(r"\s*\n\s*", "", ANIMATE_VERB) + r")\b", re.I)),
    ("M-significance", "meaning", "inflated significance",
     re.compile(r"\b(?:is|stands as|serves as|remains) a testament\b|\bcannot be overstated\b|\bmarks? a (?:turning point|"
                r"milestone|new era|pivotal)\b|\ba pivotal moment\b|\bindelible mark\b|\benduring legacy\b|"
                r"\bkey turning point\b", re.I)),
    ("M-vaguelink", "meaning", "vague relation", re.compile(r"\bin connection with\b|\bis associated with\b|"
                                                            r"\bis linked to\b", re.I)),
    ("M-weasel", "meaning", "unnamed authority",
     re.compile(r"\b(?:experts|observers|critics|scholars|analysts) (?:say|argue|agree|note|believe|suggest)\b|"
                r"\bstudies (?:show|suggest|have shown)\b|\bresearch (?:shows|suggests)\b|\bit is widely (?:believed|"
                r"accepted|known)\b|\bmany (?:believe|argue)\b", re.I)),
    ("D-summary", "discourse", "summary opener",
     re.compile(r"(?:^|[.!?]\s+)(?:In summary|In conclusion|Overall|Ultimately|To sum up|In short|All in all),", re.I)),
    ("D-signpost", "discourse", "signposting",
     re.compile(r"\blet'?s (?:dive|delve|explore|take a (?:closer )?look|break (?:it|this) down|unpack)\b|"
                r"\bin this (?:section|chapter|article|post),? (?:we|I) (?:will|'ll)\b|\bnow let us\b|"
                r"\bwithout further ado\b", re.I)),
    ("D-outlook", "discourse", "boilerplate challenges/outlook",
     re.compile(r"\bdespite (?:its|these|their) [^.]{0,60}\bfaces? (?:several|many|numerous) challenges\b|"
                r"\bfuture (?:outlook|prospects|directions)\b", re.I)),
    ("D-aphorism", "discourse", "performative one-liner (X, not Y. / X becomes Y.)",
     re.compile(r"(?:^|[.!?]\s+)[A-Z][^.,!?]{1,40}, not [^.,!?]{1,40}\.|(?:^|[.!?]\s+)[A-Z][^.,!?]{1,30} becomes "
                r"[^.,!?]{1,30}\.")),
    ("R-hedgestack", "rhetoric", "stacked hedge",
     re.compile(r"\b(?:may|might|could) (?:potentially|possibly|perhaps|arguably)\b|\bpotentially could\b", re.I)),
    ("G-chat", "register", "chat-to-user phrase",
     re.compile(r"\bCertainly!|\bI hope this helps\b|\bWould you like (?:me|to)\b|\bGreat question\b|"
                r"\bLet me know if\b|\bHappy to help\b|\bAbsolutely!", re.I)),
    ("G-didactic", "register", "didactic disclaimer",
     re.compile(r"\bit(?:'s| is) (?:important|crucial|worth|essential|vital) to (?:note|remember|mention|understand|"
                r"recognize|recognise|keep in mind)\b|\bkeep in mind that\b|\bit should be noted\b", re.I)),
    ("G-corrective", "register", "corrective framing",
     re.compile(r"\bshould be (?:treated|read|understood|viewed) as\b|\bdoes not establish\b|"
                r"\bshould not be confused with\b|\bis not to be confused\b", re.I)),
    ("G-limited", "register", "limited-information hedge",
     re.compile(r"\bwhile specific details are limited\b|\bnot widely documented\b|\blimited information\b", re.I)),
]

DENSITY_ONLY = {"S-triad", "S-rather", "C-nounprep", "P-splice"}  # common in good prose; report density only

LINE_FEATURES = [  # applied to raw lines before cleaning
    ("T-boldcolon", "typography", "bold label + colon list item",
     re.compile(r"^\s*(?:[-*+]|\d+\.)\s+\*\*[^*]{1,40}:?\*\*:?\s")),
    ("T-emoji", "typography", "emoji used as marker",
     re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅]")),
    ("T-artifact", "typography", "chatbot artifact",
     re.compile(r"oaicite|contentReference|utm_source=(?:openai|chatgpt)|referrer=grok|\d{4}-XX-XX", re.I)),
]

SMALL = {"a", "an", "the", "and", "or", "of", "in", "on", "to", "for", "with", "by", "at", "vs", "as", "from"}


# ---------------------------------------------------------------- parsing

def clean_markdown(text):
    """Return list of blocks: (kind, start_line, raw, cleaned)."""
    text = re.sub(r"\A---\n.*?\n---\n", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    lines = text.split("\n")
    blocks, buf, start, in_fence = [], [], 0, False
    for i, line in enumerate(lines, 1):
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            if buf:
                blocks.append(("para", start, buf)); buf = []
            continue
        if in_fence:
            continue
        if line.startswith("#"):
            if buf:
                blocks.append(("para", start, buf)); buf = []
            blocks.append(("heading", i, [line]))
            continue
        is_item = re.match(r"^\s*(?:[-*+]|\d+\.)\s", line) or line.lstrip().startswith("|")
        if not line.strip() or (is_item and buf):
            if buf:
                blocks.append(("para", start, buf)); buf = []
            if not line.strip():
                continue
        if not buf:
            start = i
        buf.append(line)
    if buf:
        blocks.append(("para", start, buf))
    out = []
    for kind, ln, raw in blocks:
        joined = " ".join(raw)
        c = re.sub(r"<!--.*?-->", " ", joined)
        c = re.sub(r"`[^`]*`", " CODE ", c)
        c = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", c)
        c = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", c)
        c = re.sub(r"https?://\S+", " URL ", c)
        c = re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", c)
        c = c.replace("|", " ")
        bold = len(re.findall(r"\*\*[^*]+\*\*", c))
        c = re.sub(r"[*_]{1,3}", "", c)
        # Quoted spans are mentions, not the author's own voice: "in this section we will" as an example.
        c = re.sub(r'"[^"\n]{1,160}"|\u201c[^\u201d]{1,160}\u201d', " QUOTE ", c)
        c = re.sub(r"\s+", " ", c).strip()
        out.append((kind, ln, raw, c, bold))
    return out


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", text)
    return [p for p in parts if len(p.split()) >= 2]


def title_case(heading):
    words = re.sub(r"^#+\s*", "", heading).split()
    words = [w for w in words if re.match(r"[A-Za-z]", w)]
    content = [w for w in words[1:] if w.lower() not in SMALL]
    return len(content) >= 2 and all(w[0].isupper() for w in content)


# ---------------------------------------------------------------- analysis

def analyse(text):
    blocks = clean_markdown(text)
    hits = {}            # feature -> list of (line, snippet)
    para_feats = []      # (line, set(features), snippet)
    section_feats = {}   # heading -> set
    section_sents = {}   # heading -> list of sentence lengths
    words_total, stance, questions, longsent, andchain = 0, 0, 0, 0, 0
    heading = "(top)"

    def add(fid, line, snippet):
        hits.setdefault(fid, []).append((line, snippet[:90]))

    for kind, ln, raw, c, bold in blocks:
        if kind == "heading":
            heading = raw[0].strip()
            if title_case(heading):
                add("T-titlecase", ln, heading)
            section_feats.setdefault(heading, set())
            continue
        for fid, _, _, pat in LINE_FEATURES:
            for j, rl in enumerate(raw):
                if pat.search(rl):
                    add(fid, ln + j, rl.strip())
        n = len(c.split())
        words_total += n
        feats = set()
        for fid, _, _, pat in TEXT_FEATURES:
            for m in pat.finditer(c):
                add(fid, ln, c[max(0, m.start() - 30): m.end() + 30])
                if fid not in DENSITY_ONLY:
                    feats.add(fid)
        if bold >= 3 and n < 120:
            add("T-bold", ln, c[:80]); feats.add("T-bold")
        sents = sentences(c)
        stance += len(re.findall(re.sub(r"\s*\n\s*", "", STANCE), c, re.I))
        questions += sum(1 for s in sents if s.rstrip().endswith("?"))
        for s in sents:
            w = len(s.split())
            if w > 40:
                longsent += 1; add("S-longsent", ln, s[:80]); feats.add("S-longsent")
            if w > 30 and len(re.findall(r"\band\b", s)) >= 3:
                andchain += 1; add("P-andchain", ln, s[:80]); feats.add("P-andchain")
        if len(sents) >= 3 and len(sents[-1].split()) <= 6 and not sents[-1].rstrip().endswith("?"):
            add("D-punchline", ln, sents[-1]); feats.add("D-punchline")
        nominal = len(re.findall(r"\b\w{4,}(?:tion|tions|ment|ments|ness|ity|ities|ance|ence)\b", c))
        if n >= 40 and nominal / n > 0.09:
            add("W-nominal", ln, f"{nominal}/{n} nominalisations"); feats.add("W-nominal")
        section_sents.setdefault(heading, []).extend(len(s.split()) for s in sents)
        section_feats.setdefault(heading, set()).update(feats)
        if feats:
            para_feats.append((ln, feats, c[:100]))

    for h, lens in section_sents.items():
        if len(lens) >= 8:
            mean = statistics.mean(lens)
            cv = statistics.pstdev(lens) / mean if mean else 0
            if cv < 0.35:
                add("S-uniform", 0, f"{h}: sentence-length CV {cv:.2f} over {len(lens)} sentences")
                section_feats[h].add("S-uniform")
    return {"words": words_total, "hits": hits, "paras": para_feats, "sections": section_feats,
            "stance": stance, "questions": questions}


def densities(result):
    w = max(result["words"], 1)
    d = {fid: 1000 * len(v) / w for fid, v in result["hits"].items()}
    d["R-stance"] = 1000 * result["stance"] / w
    d["R-questions"] = 1000 * result["questions"] / w
    return d


def baseline_densities(directory):
    texts = [p.read_text(encoding="utf-8", errors="replace") for p in sorted(Path(directory).rglob("*"))
             if p.is_file() and p.suffix in {".md", ".txt"}]
    if not texts:
        raise SystemExit(f"No .md or .txt files in baseline {directory}")
    return densities(analyse("\n\n".join(texts)))


def report(path, result, base=None, cluster_min=3, show=8):
    d = densities(result)
    print(f"\n== {path}  ({result['words']} words of prose)")
    print(f"{'feature':16} {'count':>5} {'per1k':>7}" + (f" {'human':>7} {'ratio':>6}" if base else ""))
    for fid in sorted(set(d) | (set(base) if base else set())):
        count = len(result["hits"].get(fid, [])) if fid not in ("R-stance", "R-questions") else \
            (result["stance"] if fid == "R-stance" else result["questions"])
        line = f"{fid:16} {count:5d} {d.get(fid, 0):7.2f}"
        if base:
            b = base.get(fid, 0)
            ratio = (d.get(fid, 0) + 0.05) / (b + 0.05)
            line += f" {b:7.2f} {ratio:6.1f}" + ("  <-- excess" if ratio >= 3 and d.get(fid, 0) >= 0.5 else "")
        if count or base:
            print(line)
    clusters = [p for p in result["paras"] if len(p[1]) >= cluster_min]
    print(f"\nFlagged paragraphs (>= {cluster_min} different signs): {len(clusters)}")
    for ln, feats, snip in sorted(clusters, key=lambda p: -len(p[1]))[:show]:
        print(f"  line {ln}: {', '.join(sorted(feats))}\n      {snip}")
    hot = [(h, f) for h, f in result["sections"].items() if len(f) >= 5]
    if hot:
        print("Sections with >= 5 different signs:")
        for h, f in hot:
            print(f"  {h[:60]}: {', '.join(sorted(f))}")
    print("Note: signs are revision prompts, not proof of authorship. Fix by rewriting the thought.")
    return len(clusters)


# ---------------------------------------------------------------- self-test

POSITIVE = """# The Key Insights Of Modern Hashing

- **Key point:** this is a list item 🚀
- **Another:** more

Additionally, it's important to note that hashing plays a crucial role in the landscape of systems — it serves as a
testament to careful design, highlighting the intricate interplay of speed, safety, and simplicity. It's not just a
data structure, it's a philosophy. Experts argue that this cannot be overstated. The table decides what to keep.

In this section, we will delve into the realm of collisions. Let's dive in. The answer: randomness. Speed, not luck.
This may potentially matter in the context of attacks. Certainly! I hope this helps. Overall, the result should be
treated as a heuristic. While specific details are limited, the approach is vibrant and groundbreaking. Despite its
strengths, the design faces several challenges. Elara watched the lighthouse. See utm_source=openai for details.
The rate of the operation and the cost of the allocation and the size of the table and the speed of the machine all
grow together when the attacker sends many keys at once to the server under a heavy and sustained load today now.
"""

NEGATIVE = """# How chaining degrades

A chained hash table keeps one linked list per bucket. When two keys hash to the same bucket, the second key is
appended to that bucket's list. A lookup walks the list until it finds the key or reaches the end.

If an attacker can choose keys that all land in bucket 3, every insertion walks the whole list first. The first key
costs one comparison, the second costs two, and the n-th costs n. So n insertions cost about n squared over two
comparisons in total. With n = 10,000 keys that is roughly fifty million comparisons, against about ten thousand
when the keys spread evenly. We measured 4.1 seconds against 2 milliseconds on our test machine.

Why did the defense in Java 8 help? It converts a long chain into a balanced tree once the chain reaches eight
entries, so the worst case per lookup drops from linear to logarithmic.
"""

STRICT_NEGATIVE = {"W-aivocab", "W-promo", "W-placeholder", "S-copula", "S-ingtail", "S-notxbuty", "M-significance",
                   "M-weasel", "D-summary", "D-signpost", "G-chat", "G-didactic", "G-corrective", "G-limited",
                   "T-boldcolon", "T-emoji", "T-artifact", "T-titlecase", "P-emdash", "C-stock", "D-aphorism",
                   "W-additive", "R-hedgestack", "S-animate", "D-outlook", "W-fiction", "P-andchain"}


def self_test():
    pos = analyse(POSITIVE)
    expected = {f[0] for f in TEXT_FEATURES if f[0] not in DENSITY_ONLY | {"M-vaguelink", "P-colonreveal"}} | \
        {"T-boldcolon", "T-emoji", "T-artifact", "T-titlecase", "P-andchain", "P-colonreveal"}
    missing = sorted(f for f in expected if f not in pos["hits"])
    if missing:
        raise SystemExit(f"SELF-TEST FAILED: positive fixture missed {missing}")
    neg = analyse(NEGATIVE)
    false_pos = sorted(f for f in neg["hits"] if f in STRICT_NEGATIVE)
    if false_pos:
        raise SystemExit(f"SELF-TEST FAILED: negative fixture triggered {false_pos}: "
                         f"{[neg['hits'][f] for f in false_pos]}")
    if not [p for p in pos["paras"] if len(p[1]) >= 3]:
        raise SystemExit("SELF-TEST FAILED: positive fixture produced no cluster")
    if [p for p in neg["paras"] if len(p[1]) >= 3]:
        raise SystemExit("SELF-TEST FAILED: negative fixture produced a cluster")
    print(f"tells_lint self-test passed: {len(expected)} features fire on the positive fixture; "
          f"{len(STRICT_NEGATIVE)} strict features silent on the negative fixture; clusters behave")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*")
    ap.add_argument("--baseline", help="directory of human-written .md/.txt in the same genre")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--cluster-min", type=int, default=3)
    ap.add_argument("--max-clusters", type=int, default=None)
    ap.add_argument("--show", type=int, default=8)
    ap.add_argument("--hits", help="comma-separated feature IDs: list every match with its line")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        if not a.files:
            return 0
    if not a.files:
        ap.error("give files or --self-test")
    base = baseline_densities(a.baseline) if a.baseline else None
    total = 0
    for f in a.files:
        res = analyse(Path(f).read_text(encoding="utf-8", errors="replace"))
        total += report(f, res, base, a.cluster_min, a.show)
        for fid in (a.hits.split(",") if a.hits else []):
            for line, snip in res["hits"].get(fid.strip(), []):
                print(f"  [{fid.strip()}] line {line}: {snip}")
    if a.max_clusters is not None and total > a.max_clusters:
        print(f"\nFAIL: {total} flagged paragraphs > allowed {a.max_clusters}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
