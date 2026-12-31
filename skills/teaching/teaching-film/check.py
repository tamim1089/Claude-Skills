#!/usr/bin/env python3
"""Checks the beat table of a teaching film. Usage: check.py beats.md"""
import re, sys
BEATS = 'mystery guess reveal clash build name apply limit elsewhere recall answer new-case'.split()
JOBS, LABELS = 'orient reveal explain compare demonstrate prove'.split(), 'fact model analogy open'.split()
MEDIA = {'film': 'real footage', 'software': 'video-maker kit/screen.py', 'original': 'page or figure from the source', 'draw': 'motion library blocks or Remotion', 'write': 'hand.js', 'sim': 'computed in code', 'chart': 'computed in code', 'formula': 'Manim', '3d': 'no tool installed', 'map': 'computed in code'}
WPM, FIRST, PAUSE, QUIET, LONG, LINE = 190, 20, 3, 90, 360, 60   # voice speed; our own limits in seconds; words in one sentence

STOCK = r"here's the thing|let's dive|buckle up|game.?changer|what if i told|changes everything|gets interesting|power of|unlock|rapidly evolving|paradigm|revolutionary|imagine a world|isn't (just|merely)|not just|it's not about|but here's|and that's (where|why it matters)|the truth is|mind.?blowing|fascinating|important to note"

def speech(rows):
    """Does the text suit a voice? Looks at the whole script, since the listener hears it as one piece."""
    out, run = [], []; S = [s for r in rows for s in re.split(r'(?<=[.!?])\s+', re.sub(r'\s*\[[^\]]*\]', '', r['says']).strip()) if s]; n = [len(s.split()) for s in S]
    if S and sum(n) / len(n) < 13: out.append(f'choppy: {sum(n) / len(n):.0f} words in the average sentence, and the voice stops at each one. Join thoughts that belong together')
    for s, k in list(zip(S, n)) + [('', 99)]:
        if k < 9: run.append(s)
        else:
            if len(run) > 2: out.append(f'{len(run)} short sentences in a row: "{" ".join(run)[:90]}"')
            run = []
    for s in S:
        if re.search(STOCK, s, re.I): out.append(f'stock phrase: "{s[:70]}"')
        if re.search(r'\d|[%°²³×=<>/()*_#–—;]', s): out.append(f'write it the way it is said, with no digits or symbols: "{s[:70]}"')
    return out

def read(text):
    rows = []
    for l in text.splitlines():
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if l.strip().startswith('|') and len(c) == 5 and c[0].lower() != 'beat' and not set(c[0]) <= set('-: '):
            rows.append({'beat': c[0].lower().replace(' ', '-'), 'says': c[1], 'shows': c[2], 'job': c[3].lower(), 'label': c[4].lower()})
    return rows

def medium(r): return r['shows'].split(':')[0].strip().lower() if ':' in r['shows'] else ''

def check(rows):
    bad, t, asked, seen = [], 0.0, 0.0, []
    if not rows: return ['no beat table with 5 columns found'], 0
    for n, r in enumerate(rows, 1):
        b, say = r['beat'], lambda m: bad.append(f'beat {n} ({r["beat"]}): {m}')
        if b not in BEATS: say('unknown beat. Use ' + ', '.join(BEATS))
        pause = sum(float(p) for p in re.findall(r'\[pause (\d+(?:\.\d+)?)\]', r['says'])); words = re.sub(r'\[[^\]]*\]', '', r['says'])
        if b == 'mystery' and 'mystery' not in seen and t > FIRST: say(f'the mystery starts at {t:.0f} s, after the first {FIRST} s')
        if b in ('reveal', 'clash', 'name') and 'guess' not in seen: say('comes before the viewer has made a guess')
        if b in ('guess', 'recall') and pause < PAUSE: say(f'needs [pause {PAUSE}] or longer')
        if b == 'guess' and not re.search(r'\?|guess|think', words): say('asks nothing')
        if not r['shows'] or re.fullmatch(r'(title|text|b-?roll|stock.*|logo|none|-)', r['shows'].lower()): say('nothing to look at that explains')
        m = medium(r)
        if m not in MEDIA: say('say what draws it, as in "sim: ...". Use ' + ', '.join(MEDIA))
        if m in ('film', 'original') and not re.search(r'\((source|to find):[^)]+\)', r['shows']): say('needs (source: link, licence) or (to find: what)')
        if r['label'] == 'fact' and m == 'sim' and r['job'] == 'prove': say('a simulation cannot prove a fact. Use film, original, software or chart')
        if r['job'] not in JOBS: say('the picture has no job. Use ' + ', '.join(JOBS))
        if r['label'] not in LABELS: say('no label. Use ' + ', '.join(LABELS))
        for s in re.split(r'(?<=[.!?])\s+', words):
            if len(s.split()) > LINE: say(f'a sentence of {len(s.split())} words: "{s[:40]}..."')
        t += len(words.split()) / WPM * 60 + pause
        if b in ('guess', 'recall', 'new-case'): asked = t
        elif t - asked > QUIET: say(f'{t - asked:.0f} s since the viewer last had to think'); asked = t
        seen.append(b)
    for b in ('guess', 'build', 'answer'):
        if b not in seen: bad.append(f'no "{b}" beat')
    if 'recall' in seen and 'build' in seen and max(i for i, b in enumerate(seen) if b == 'recall') < seen.index('build'): bad.append('recall comes before anything was built')
    if t > LONG: bad.append(f'{t / 60:.1f} min is over {LONG // 60} min. Split it, or give it chapters')
    return bad + speech(rows), t

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    rows = read(open(sys.argv[1], encoding='utf-8').read()); bad, t = check(rows)
    print(f'{len(rows)} beats, about {int(t // 60)} min {int(t % 60)} s of voice and pauses')
    print('What to make:')
    for m in MEDIA:
        n = [str(i) for i, r in enumerate(rows, 1) if medium(r) == m]
        if n: print(f'  {m} ({MEDIA[m]}): beats {", ".join(n)}')
    for i, r in enumerate(rows, 1):
        for f in re.findall(r'\(to find: ([^)]+)\)', r['shows']): print(f'  STILL TO FIND, beat {i}: {f}')
    print('\n'.join('- ' + b for b in bad) if bad else 'Structure passes. Truth and quality still need a person.'); sys.exit(bool(bad))
