#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scan.py — Arabic meter (العروض) and rhyme (القافية) checker.

Feed it FULLY VOCALIZED verse (تشكيل كامل, including sukun). One verse per
line, hemistichs separated by " / " (also accepted: "***", "|", tab).
If a line has no separator, every word boundary is tried as the split.

    python3 scan.py poem.txt
    python3 scan.py -t "قِفَا نَبْكِ مِنْ ذِكْرَى حَبِيبٍ وَمَنْزِلِ / بِسِقْطِ اللِّوَى بَيْنَ الدَّخُولِ فَحَوْمَلِ"
    python3 scan.py poem.txt --meter mutaqarib      # force a meter
    python3 scan.py poem.txt --brief                # one line per verse
    cat poem.txt | python3 scan.py -

Notation: 1 / "/" = متحرك (consonant + short vowel), 0 / "o" = ساكن.
Exit code 0 = every verse scans in one meter and the rhyme is consistent.
"""
import sys, re, unicodedata, argparse, itertools

# ---------------------------------------------------------------- characters
FATHA, DAMMA, KASRA = 'َ', 'ُ', 'ِ'
SUKUN, SHADDA = 'ْ', 'ّ'
FATHATAN, DAMMATAN, KASRATAN = 'ً', 'ٌ', 'ٍ'
DAGGER, MADDA = 'ٰ', 'ٓ'
VOWEL = {FATHA: 'a', DAMMA: 'u', KASRA: 'i'}
TANWIN = {FATHATAN: 'a', DAMMATAN: 'u', KASRATAN: 'i'}
MARK_FOR = {'a': FATHA, 'u': DAMMA, 'i': KASRA}
MADD_FOR = {'a': 'ا', 'u': 'و', 'i': 'ي'}
LETTERS = set('ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهوىي') | {'ٱ'}
SUN = set('تثدذرزسشصضطظلن')
PREFIX = set('وفبكلسأ')
NORM = str.maketrans({'ی': 'ي', 'ک': 'ك', 'ە': 'ه', 'ۀ': 'ة', '‌': None,
                      '‍': None, 'ـ': None})
QAT = {'انا', 'ان', 'اذا', 'اذ', 'الى', 'او', 'اي', 'ام', 'اما', 'ايها', 'ايا',
       'انت', 'انتم', 'اين', 'الا', 'اذن', 'اني', 'انه', 'انها', 'انك', 'انهم',
       'اول', 'اخ', 'اب', 'ام'}


class Let:
    __slots__ = ('b', 'v', 'suk', 'sh', 'tan', 'dag', 'silent', 'wasl', 'ins', 'opt', 'soft')

    def __init__(s, b):
        s.b = b; s.v = None; s.suk = False; s.sh = False; s.tan = None
        s.dag = False; s.silent = False; s.wasl = False; s.ins = False; s.opt = False; s.soft = False

    def vow(s):
        return s.v is not None or s.tan is not None


class U:
    """One prosodic unit: a letter that is either متحرك (m=1) or ساكن (m=0)."""
    __slots__ = ('c', 'm', 'k', 'v', 'w', 'opt', 'ha', 'mim', 'pshad', 'unk')

    def __init__(s, c, m, k, v=None, opt=False):
        s.c = c; s.m = m; s.k = k; s.v = v; s.w = -1; s.opt = opt
        s.ha = False; s.mim = False; s.pshad = False; s.unk = False

    def render(s):
        if s.k in ('C', 'W'):
            return s.c + MARK_FOR.get(s.v, '')
        if s.k == 'S':
            return s.c + SUKUN
        if s.k == 'N':
            return 'ن' + SUKUN
        if s.k == 'M':
            return 'ا' if s.c in 'اى' else s.c
        return MADD_FOR.get(s.v, 'ا')  # E / H : إشباع


# ---------------------------------------------------------------- parsing
def parse_word(w):
    w = unicodedata.normalize('NFC', w.translate(NORM))
    out = []
    for ch in w:
        if ch == 'آ':
            a = Let('أ'); a.v = 'a'; out.append(a); out.append(Let('ا')); continue
        if ch == 'ٱ':
            a = Let('ا'); a.wasl = True; out.append(a); continue
        if ch in LETTERS:
            out.append(Let(ch)); continue
        if not out:
            continue
        L = out[-1]
        if ch in VOWEL: L.v = VOWEL[ch]
        elif ch in TANWIN: L.tan = TANWIN[ch]
        elif ch == SUKUN: L.suk = True
        elif ch == SHADDA: L.sh = True
        elif ch == DAGGER: L.dag = True
    return out


def skel(L):
    return ''.join(l.b for l in L if not l.ins).translate(str.maketrans('أإ', 'اا'))


def _ins(L, idx, ch='ا'):
    n = Let(ch); n.ins = True; L.insert(idx + 1, n)


def apply_specials(L):
    """Letters pronounced but not written (هذا = هاذا ...) and written but silent."""
    s = skel(L)
    m = re.match(r'^([وفبكل]{0,2}?)(ال|ل)(ذي|تي|ذين)$', s)   # الَّذِي / الَّتِي / الَّذِينَ: the ل is doubled
    if m:
        i = len(m.group(1)) + len(m.group(2)) - 1
        if L[i].b == 'ل' and not L[i].suk:
            L[i].sh = True; L[i].v = L[i].v or 'a'
        return
    m = re.match(r'^([وف]?)الا$', s)       # unvocalized إلا is إلَّا
    if m and L[len(m.group(1))].b == 'إ' and not L[len(m.group(1)) + 1].vow():
        L[len(m.group(1)) + 1].sh = True; L[len(m.group(1)) + 1].v = 'a'
        return
    m = re.match(r'^([وفكبلا]{0,2})ه(ذا|ذه|ذي|ذى|ذان|ذين|ؤلاء|كذا)$', s)
    if m:
        i = len(m.group(1))
        if not L[i].dag and L[i + 1].b != 'ا':
            _ins(L, i)
        return
    m = re.match(r'^([وفكبلا]{0,3})ذ(لك|لكم|لكما)$', s)
    if m:
        i = len(m.group(1))
        if not L[i].dag and not L[i + 1].sh:
            _ins(L, i)
        return
    m = re.match(r'^([وف]?)لكن(ه|ها|هم|هما|هن|ي|ني|نني|نا|ننا|ك|كم|كما|ما|نه|نها|نهم)?$', s)
    if m:
        i = len(m.group(1))
        if L[i + 1].v in (None, 'i') and L[i].v in (None, 'a') and not L[i].suk and not L[i].dag:
            _ins(L, i)
        return
    m = re.match(r'^([وفبتا]{0,2})(ال|ل)له(م|ما)?$', s)
    if m:
        i = len(m.group(1)) + len(m.group(2))          # the ل before ه
        if not L[i].dag:
            _ins(L, i)
        return
    m = re.match(r'^([وفبلك]?)(ال)?اله(ي|ك|نا|كم|هم|ه|ها|ين|ان|ا)?$', s)
    if m:
        i = len(m.group(1)) + len(m.group(2) or '') + 1
        if L[i].b == 'ل' and not L[i].suk and L[i].v in (None, 'a') and not L[i].dag:
            _ins(L, i)
        return
    m = re.match(r'^([وفبل]?)(ال|ل)?رحمن$', s)
    if m:
        i = len(s) - 2
        if not L[i].dag:
            _ins(L, i)
        return
    m = re.match(r'^([وفبل]?)داود$', s)
    if m:
        _ins(L, len(m.group(1)) + 2, 'و'); return
    m = re.match(r'^([وف]?)اول(ئك|ئكم|ئكما|و|ي|ات|اء)$', s)
    if m:
        i = len(m.group(1))
        if L[i].v != 'a':
            L[i + 1].silent = True
        return
    if re.match(r'^([وفبل]?)عمرو$', s) and not L[-1].vow():
        L[-1].silent = True; return
    m = re.match(r'^([وفبل]?)(ال)?مائ(ة|تين|تان|تي|ه|تا)$', s)
    if m:
        L[len(m.group(1)) + len(m.group(2) or '') + 1].silent = True; return
    if re.match(r'^([وف]?)انا$', s) and L[-1].b == 'ا':
        L[-1].opt = True


def alef_role(L, i, s):
    l = L[i]; n = len(L)
    nx = L[i + 1] if i + 1 < n else None
    pv = L[i - 1] if i > 0 else None
    if l.ins:
        return 'madd'
    if l.wasl:
        return 'wasl'
    if i == 0:
        if s in QAT or nx is None:
            return 'qat'
        if l.suk:
            return 'wasl'
        if nx.b == 'ل' and not nx.sh:
            return 'qat' if nx.vow() else 'wasl'
        if nx.suk or nx.sh:
            return 'wasl'
        if nx.vow():
            return 'qat'
        return 'wasl'
    if l.tan == 'a':
        return 'silent_tan'
    if pv.tan == 'a':
        return 'silent'
    if i <= 3 and nx is not None and all(x.b in PREFIX for x in L[:i]):
        if nx.b == 'ل' and not nx.sh and not nx.vow():
            return 'wasl'
        if nx.suk:
            return 'wasl'
        if nx.sh and nx.b in 'تطدثذزصض':
            return 'wasl'
    if pv.b == 'و' and i == n - 1 and not pv.vow():
        return 'silent'
    return 'madd'


def word_units(L, warns):
    s = skel(L)
    apply_specials(L)
    n = len(L)
    roles = [None] * n
    for i, l in enumerate(L):
        if l.silent:
            roles[i] = 'silent'
        elif l.b == 'ا':
            roles[i] = alef_role(L, i, s)
    # article lam
    for i in range(n - 1):
        art = False
        if roles[i] == 'wasl' and L[i + 1].b == 'ل' and not L[i + 1].sh and not L[i + 1].vow():
            art = True; j = i + 1
        if (L[i].b == 'ل' and L[i + 1].b == 'ل' and L[i].v in (None, 'i') and i <= 2
                and not L[i + 1].sh and not L[i + 1].vow()
                and all(x.b in PREFIX for x in L[:i])):
            art = True; j = i + 1
        if art:
            nn = L[j + 1] if j + 1 < n else None
            if nn is None:
                continue
            if nn.sh:
                roles[j] = 'silent'
            elif L[j].suk:
                pass
            elif nn.b in SUN:
                roles[j] = 'silent'; nn.sh = True
            else:
                L[j].suk = True

    def infer(i):
        nx = L[i + 1] if i + 1 < n else None
        if nx is None:
            return None
        if nx.b in 'اى' and roles[i + 1] in ('madd', None) and not nx.vow():
            return 'a'
        if nx.b in 'وي' and not nx.vow() and not nx.sh and not nx.suk:
            if not (i + 2 < n and L[i + 2].b in 'اى' and roles[i + 2] == 'madd'):
                nx.soft = True        # guessed long vowel; the scanner may read it as a consonant
                return 'u' if nx.b == 'و' else 'i'
        return None

    units = []

    def last_v():
        for u in reversed(units):
            if u.k == 'C':
                return u.v
            return None
        return None

    def push_cons(l, i):
        v = l.v or l.tan
        if v is None:
            v = infer(i)
            if v is None:
                v = '?'
                warns.add(s)
        u = U(l.b, 1, 'C', v)
        # an unvocalized letter may be متحرك or ساكن; the scanner tries both,
        # except right after a ساكن (Arabic never stacks two ساكن mid-line)
        u.unk = (v == '?') and i != 0 and not (units and units[-1].m == 0 and not units[-1].unk)
        units.append(u)
        if l.tan:
            units.append(U('ن', 0, 'N', l.tan))

    for i, l in enumerate(L):
        r = roles[i]
        if r == 'silent':
            continue
        if r == 'silent_tan':
            if units and units[-1].k == 'C':
                units[-1].v = 'a'
            units.append(U('ن', 0, 'N', 'a')); continue
        if r == 'wasl':
            if i == 0:
                units.append(U('ا', 1, 'W', 'i'))
            continue   # after a prefix (وَال، فَاسْ، بِال) the wasl alef is simply not pronounced
        if r == 'qat':
            units.append(U('أ', 1, 'C', l.v or 'a')); continue
        if r == 'madd':
            if units and units[-1].k == 'C' and units[-1].unk:
                units[-1].v = 'a'; units[-1].unk = False
            units.append(U('ا', 0, 'M', 'a', opt=l.opt)); continue
        if l.b == 'ى':
            if l.tan == 'a':
                units.append(U('ن', 0, 'N', 'a')); continue
            if i > 0 and L[i - 1].tan == 'a':
                continue
            if l.v:   # rare: ى written for ي with a vowel
                units.append(U('ي', 1, 'C', l.v)); continue
            units.append(U('ى', 0, 'M', 'a')); continue
        if l.b in 'وي' and not l.sh and not l.vow():
            nx = L[i + 1] if i + 1 < n else None
            if i == 0 or (nx is not None and nx.b in 'اى' and roles[i + 1] == 'madd'):
                if not l.suk:
                    push_cons(l, i); continue
            if l.suk:
                pv = last_v()
                kind = 'M' if (l.b == 'و' and pv == 'u') or (l.b == 'ي' and pv == 'i') else 'S'
                units.append(U(l.b, 0, kind, pv)); continue
            # unvocalized و / ي
            if units and units[-1].m == 0 and not units[-1].unk:   # after a ساكن it must be a consonant
                push_cons(l, i); continue
            pv = last_v()
            if pv == '?':                            # e.g. فيها / ويرجع: guess madd, allow consonant
                units[-1].v = 'u' if l.b == 'و' else 'i'
                u = U(l.b, 0, 'M', units[-1].v); u.unk = True; units.append(u); warns.add(s); continue
            if (l.b == 'و' and pv == 'u') or (l.b == 'ي' and pv == 'i'):
                u = U(l.b, 0, 'M', pv); u.unk = l.soft; units.append(u); continue
            if (l.b == 'و' and pv == 'i') or (l.b == 'ي' and pv == 'u'):
                push_cons(l, i); continue
            u = U(l.b, 0, 'S', pv); u.unk = True; units.append(u); warns.add(s); continue
        # ordinary consonant (incl. و/ي with vowel or shadda)
        if l.sh:
            units.append(U(l.b, 0, 'S'))
            v = l.v or l.tan
            if v is None and (l.suk or i == n - 1):
                u = U(l.b, 1, 'C', '?'); u.pshad = True; units.append(u)
            else:
                u = U(l.b, 1, 'C', v or infer(i) or 'a'); units.append(u)
                if l.tan:
                    units.append(U('ن', 0, 'N', l.tan))
        elif l.vow():
            push_cons(l, i)
        elif l.suk:
            units.append(U(l.b, 0, 'S'))
        else:
            push_cons(l, i)
        if l.dag:
            units.append(U('ا', 0, 'M', 'a'))

    # pronoun ha after a متحرك → candidate for إشباع; ميم الجمع with damma
    if n >= 2 and L[-1].b == 'ه' and L[-1].v in ('u', 'i') and not L[-1].tan and not L[-1].sh:
        if len(units) >= 2 and units[-1].k == 'C' and units[-2].m == 1:
            units[-1].ha = True
    if (n >= 2 and L[-1].b == 'م' and L[-1].v == 'u' and not L[-1].tan
            and L[-2].b in 'هكت' and units and units[-1].k == 'C'):
        units[-1].mim = True
    return units


# ---------------------------------------------------------------- hemistich
PUNCT = re.compile(r'[^ء-ْٰٱیکـ\s]')


def hemi_units(text, warns):
    words = PUNCT.sub(' ', text).split()
    out = []
    for wi, w in enumerate(words):
        L = parse_word(w)
        if not L:
            continue
        u = word_units(L, warns)
        for x in u:
            x.w = wi
        if u and u[0].k == 'W':
            if not out:
                u[0].m = 1; u[0].k = 'C'
            else:
                u = u[1:]
                p = out[-1]
                if p.k in ('M',):
                    out.pop()
                elif p.m == 0:
                    p.m = 1; p.k = 'C'
                    pw = words[p.w] if p.w >= 0 else ''
                    p.v = 'a' if re.sub(r'[ً-ْ]', '', pw) in ('من', 'ومن', 'فمن') else ('u' if p.c == 'م' else 'i')
        out.extend(u)
    # إشباع of pronoun ha / ميم الجمع before a متحرك
    res = []
    for i, x in enumerate(out):
        res.append(x)
        nxt = out[i + 1] if i + 1 < len(out) else None
        if nxt is not None and nxt.m == 1:
            if x.ha:
                h = U('و' if x.v == 'u' else 'ي', 0, 'H', x.v, opt=True); h.w = x.w; res.append(h)
            elif x.mim:
                h = U('و', 0, 'H', 'u'); h.w = x.w; res.append(h)
    out = res
    if not out:
        return out, words
    # pause at hemistich end
    if out[-1].pshad:
        out.pop()
    last = out[-1]
    if last.k == 'N':
        last.k = 'E'; last.c = MADD_FOR.get(last.v, 'ا')
    elif last.m == 1:
        e = U(MADD_FOR.get(last.v, 'ا'), 0, 'E', last.v); e.w = last.w; out.append(e)
    return out, words


def _flip(u):
    c = U(u.c, 1 - u.m, u.k, u.v, u.opt)
    c.w = u.w; c.unk = True
    if c.m == 0 and c.k == 'C':
        c.k = 'S'
    elif c.m == 1 and c.k in ('S', 'M'):
        c.k = 'C'; c.v = '?'
    return c


def variants(units, limit_opt=3, limit_unk=8):
    """Yield (binary, units, dropped_optional, flipped_unknown).
    Optional units (pronoun-ha إشباع, the alef of أنا) may be dropped;
    unvocalized letters may be read متحرك or ساكن. Default reading first."""
    opt_idx = [i for i, u in enumerate(units) if u.opt][:limit_opt]
    unk_idx = [i for i, u in enumerate(units) if u.unk][:limit_unk]
    for r in range(len(opt_idx) + 1):
        for drop in itertools.combinations(opt_idx, r):
            for f in range(len(unk_idx) + 1):
                for flip in itertools.combinations(unk_idx, f):
                    us = [(_flip(u) if i in flip else u) for i, u in enumerate(units) if i not in drop]
                    yield ''.join(str(u.m) for u in us), us, r, f


# ---------------------------------------------------------------- feet
def V(p, name, cost=0, z='', g='A'):
    return (p, name, cost, z, g)


FAU = [V('11010', 'فَعُولُنْ'), V('1101', 'فَعُولُ', 1, 'قبض')]
MAF = [V('1101010', 'مَفَاعِيلُنْ'), V('110110', 'مَفَاعِلُنْ', 1, 'قبض'), V('110101', 'مَفَاعِيلُ', 2, 'كف')]
FAI = [V('10110', 'فَاعِلُنْ'), V('1110', 'فَعِلُنْ', 1, 'خبن')]
MUS = [V('1010110', 'مُسْتَفْعِلُنْ'), V('110110', 'مُتَفْعِلُنْ', 1, 'خبن'),
       V('101110', 'مُسْتَعِلُنْ', 1, 'طي'), V('11110', 'مُتَعِلُنْ', 2, 'خبل')]
MUSK = [V('1010110', 'مُسْتَفْعِ لُنْ'), V('110110', 'مُتَفْعِ لُنْ', 1, 'خبن'),
        V('101011', 'مُسْتَفْعِ لُ', 3, 'كف'), V('11011', 'مُتَفْعِ لُ', 3, 'شكل')]
FAT = [V('1011010', 'فَاعِلَاتُنْ'), V('111010', 'فَعِلَاتُنْ', 1, 'خبن'),
       V('101101', 'فَاعِلَاتُ', 2, 'كف'), V('11101', 'فَعِلَاتُ', 3, 'شكل')]
MUF = [V('1101110', 'مُفَاعَلَتُنْ'), V('1101010', 'مُفَاعَلْتُنْ', 1, 'عصب'), V('110110', 'مُفَاعَتُنْ', 3, 'عقل')]
MUT = [V('1110110', 'مُتَفَاعِلُنْ'), V('1010110', 'مُتْفَاعِلُنْ', 1, 'إضمار'),
       V('110110', 'مُفَاعِلُنْ', 3, 'وقص'), V('101110', 'مُتْفَعِلُنْ', 3, 'خزل')]
MFL = [V('101101', 'مَفْعُلَاتُ', 0, 'طي'), V('1010101', 'مَفْعُولَاتُ', 1), V('110101', 'مَعُولَاتُ', 2, 'خبن')]
FAD = [V('10110', 'فَاعِلُنْ'), V('1110', 'فَعِلُنْ', 0, 'خبن'), V('1010', 'فَعْلُنْ', 0, 'تشعيث')]


def E(*opts):
    return [V(*o) for o in opts]


# (meter, form, key, sadr positions, ajz positions, extra cost)
METERS = [
    ('الطويل', 'تام', 'tawil',
     [FAU, MAF, FAU, E(('110110', 'مَفَاعِلُنْ', 0, 'عروض مقبوضة', 'A'))],
     [FAU, MAF, FAU, E(('1101010', 'مَفَاعِيلُنْ', 0, 'ضرب صحيح', 'A'), ('110110', 'مَفَاعِلُنْ', 0, 'ضرب مقبوض', 'B'),
                       ('11010', 'فَعُولُنْ', 0, 'ضرب محذوف', 'C'))], 0),
    ('المديد', 'مجزوء', 'madid',
     [FAT, FAI, E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'), ('111010', 'فَعِلَاتُنْ', 1, '', 'A'),
                  ('10110', 'فَاعِلُنْ', 0, 'محذوفة', 'B'), ('1110', 'فَعِلُنْ', 0, 'محذوفة مخبونة', 'C'))],
     [FAT, FAI, E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'), ('111010', 'فَعِلَاتُنْ', 1, '', 'A'),
                  ('101100', 'فَاعِلَانْ', 0, 'مقصور', 'D'), ('10110', 'فَاعِلُنْ', 0, 'محذوف', 'B'),
                  ('1110', 'فَعِلُنْ', 0, 'محذوف مخبون', 'C'), ('1010', 'فَعْلُنْ', 0, 'أبتر', 'E'))], 2),
    ('البسيط', 'تام', 'basit',
     [MUS, FAI, MUS, E(('1110', 'فَعِلُنْ', 0, 'عروض مخبونة', 'A'), ('10110', 'فَاعِلُنْ', 2, 'عروض صحيحة (نادرة)', 'A'))],
     [MUS, FAI, MUS, E(('1110', 'فَعِلُنْ', 0, 'ضرب مخبون', 'A'), ('1010', 'فَعْلُنْ', 0, 'ضرب مقطوع', 'B'),
                       ('10110', 'فَاعِلُنْ', 2, 'ضرب صحيح (نادر)', 'A'))], 0),
    ('البسيط', 'مجزوء', 'basit',
     [MUS, FAI, E(('1010110', 'مُسْتَفْعِلُنْ', 0, '', 'A'), ('110110', 'مُتَفْعِلُنْ', 1, '', 'A'))],
     [MUS, FAI, E(('1010110', 'مُسْتَفْعِلُنْ', 0, '', 'A'), ('110110', 'مُتَفْعِلُنْ', 1, '', 'A'),
                  ('10101100', 'مُسْتَفْعِلَانْ', 0, 'مذيّل', 'B'), ('101010', 'مَفْعُولُنْ', 0, 'مقطوع', 'C'))], 1),
    ('مخلّع البسيط', 'مجزوء', 'basit',
     [MUS, FAI, E(('11010', 'فَعُولُنْ', 0, '', 'A'))],
     [MUS, FAI, E(('11010', 'فَعُولُنْ', 0, '', 'A'))], 0),
    ('الوافر', 'تام', 'wafir',
     [MUF, MUF, E(('11010', 'فَعُولُنْ', 0, 'مقطوفة', 'A'))],
     [MUF, MUF, E(('11010', 'فَعُولُنْ', 0, 'مقطوف', 'A'))], 0),
    ('الوافر', 'مجزوء', 'wafir',
     [MUF, E(('1101110', 'مُفَاعَلَتُنْ', 0, '', 'A'), ('1101010', 'مُفَاعَلْتُنْ', 1, '', 'A'))],
     [MUF, E(('1101110', 'مُفَاعَلَتُنْ', 0, '', 'A'), ('1101010', 'مُفَاعَلْتُنْ', 1, '', 'A'))], 1),
    ('الكامل', 'تام', 'kamil',
     [MUT, MUT, E(('1110110', 'مُتَفَاعِلُنْ', 0, '', 'A'), ('1010110', 'مُتْفَاعِلُنْ', 1, '', 'A'),
                  ('1110', 'فَعِلُنْ', 0, 'حذّاء', 'B'), ('1010', 'فَعْلُنْ', 1, 'حذّاء مضمرة', 'B'))],
     [MUT, MUT, E(('1110110', 'مُتَفَاعِلُنْ', 0, 'ضرب صحيح', 'A'), ('1010110', 'مُتْفَاعِلُنْ', 1, 'ضرب صحيح', 'A'),
                  ('111010', 'فَعِلَاتُنْ', 0, 'ضرب مقطوع', 'C'), ('101010', 'مَفْعُولُنْ', 1, 'ضرب مقطوع', 'C'),
                  ('1110', 'فَعِلُنْ', 0, 'ضرب أحذّ', 'B'), ('1010', 'فَعْلُنْ', 1, 'ضرب أحذّ مضمر', 'B'))], 0),
    ('الكامل', 'مجزوء', 'kamil',
     [MUT, E(('1110110', 'مُتَفَاعِلُنْ', 0, '', 'A'), ('1010110', 'مُتْفَاعِلُنْ', 1, '', 'A'))],
     [MUT, E(('1110110', 'مُتَفَاعِلُنْ', 0, '', 'A'), ('1010110', 'مُتْفَاعِلُنْ', 1, '', 'A'),
             ('11101100', 'مُتَفَاعِلَانْ', 0, 'مذيّل', 'B'), ('10101100', 'مُتْفَاعِلَانْ', 1, 'مذيّل', 'B'),
             ('111011010', 'مُتَفَاعِلَاتُنْ', 0, 'مرفّل', 'C'), ('101011010', 'مُتْفَاعِلَاتُنْ', 1, 'مرفّل', 'C'),
             ('111010', 'فَعِلَاتُنْ', 0, 'مقطوع', 'D'), ('101010', 'مَفْعُولُنْ', 1, 'مقطوع', 'D'))], 1),
    ('الهزج', 'مجزوء', 'hazaj',
     [MAF, E(('1101010', 'مَفَاعِيلُنْ', 0, '', 'A'), ('110110', 'مَفَاعِلُنْ', 2, '', 'A'))],
     [MAF, E(('1101010', 'مَفَاعِيلُنْ', 0, '', 'A'), ('11010', 'فَعُولُنْ', 0, 'محذوف', 'B'))], 0),
    ('الرجز', 'تام', 'rajaz',
     [MUS, MUS, [(p, n, c, z, 'A') for p, n, c, z, _ in MUS]],
     [MUS, MUS, [(p, n, c, z, 'A') for p, n, c, z, _ in MUS] +
      E(('101010', 'مَفْعُولُنْ', 0, 'مقطوع', 'B'), ('11010', 'فَعُولُنْ', 1, 'مقطوع مخبون', 'B'))], 0),
    ('الرجز', 'مجزوء', 'rajaz',
     [MUS, [(p, n, c, z, 'A') for p, n, c, z, _ in MUS]],
     [MUS, [(p, n, c, z, 'A') for p, n, c, z, _ in MUS] +
      E(('101010', 'مَفْعُولُنْ', 0, 'مقطوع', 'B'))], 1),
    ('الرمل', 'تام', 'ramal',
     [FAT, FAT, E(('10110', 'فَاعِلُنْ', 0, 'محذوفة', 'A'), ('1110', 'فَعِلُنْ', 0, 'محذوفة مخبونة', 'A'))],
     [FAT, FAT, E(('10110', 'فَاعِلُنْ', 0, 'ضرب محذوف', 'A'), ('1110', 'فَعِلُنْ', 0, 'ضرب محذوف', 'A'),
                  ('1011010', 'فَاعِلَاتُنْ', 0, 'ضرب صحيح', 'B'), ('111010', 'فَعِلَاتُنْ', 0, 'ضرب صحيح', 'B'),
                  ('101100', 'فَاعِلَانْ', 0, 'ضرب مقصور', 'C'), ('11100', 'فَعِلَانْ', 0, 'ضرب مقصور', 'C'))], 0),
    ('الرمل', 'مجزوء', 'ramal',
     [FAT, E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'), ('111010', 'فَعِلَاتُنْ', 0, '', 'A'))],
     [FAT, E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'), ('111010', 'فَعِلَاتُنْ', 0, '', 'A'),
             ('10110100', 'فَاعِلَاتَانْ', 0, 'مسبّغ', 'B'), ('1110100', 'فَعِلَاتَانْ', 0, 'مسبّغ', 'B'),
             ('10110', 'فَاعِلُنْ', 0, 'محذوف', 'C'), ('1110', 'فَعِلُنْ', 0, 'محذوف', 'C'))], 1),
    ('السريع', 'تام', 'sari',
     [MUS, MUS, E(('10110', 'فَاعِلُنْ', 0, 'مطوية مكشوفة', 'A'), ('1110', 'فَعِلُنْ', 1, 'مخبولة مكشوفة', 'A'))],
     [MUS, MUS, E(('10110', 'فَاعِلُنْ', 0, '', 'A'), ('1110', 'فَعِلُنْ', 1, '', 'A'),
                  ('101100', 'فَاعِلَانْ', 0, 'موقوف', 'B'), ('1010', 'فَعْلُنْ', 0, 'أصلم', 'C'))], 0),
    ('المنسرح', 'تام', 'munsarih',
     [MUS, MFL, E(('101110', 'مُسْتَعِلُنْ', 0, 'مطوية', 'A'), ('1010110', 'مُسْتَفْعِلُنْ', 1, '', 'A'),
                  ('110110', 'مُتَفْعِلُنْ', 1, '', 'A'))],
     [MUS, MFL, E(('101110', 'مُسْتَعِلُنْ', 0, 'مطوي', 'A'), ('1010110', 'مُسْتَفْعِلُنْ', 1, '', 'A'),
                  ('110110', 'مُتَفْعِلُنْ', 1, '', 'A'), ('101010', 'مَفْعُولُنْ', 1, 'مقطوع', 'B'))], 0),
    ('الخفيف', 'تام', 'khafif',
     [FAT, MUSK, E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'), ('111010', 'فَعِلَاتُنْ', 0, '', 'A'),
                   ('101010', 'فَالَاتُنْ', 1, 'مشعّثة', 'A'),
                   ('10110', 'فَاعِلُنْ', 0, 'محذوفة', 'B'), ('1110', 'فَعِلُنْ', 0, 'محذوفة', 'B'))],
     [FAT, MUSK, E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'), ('111010', 'فَعِلَاتُنْ', 0, '', 'A'),
                   ('101010', 'فَالَاتُنْ', 0, 'مشعّث', 'A'),
                   ('10110', 'فَاعِلُنْ', 0, 'محذوف', 'B'), ('1110', 'فَعِلُنْ', 0, 'محذوف', 'B'))], 0),
    ('الخفيف', 'مجزوء', 'khafif',
     [FAT, E(('1010110', 'مُسْتَفْعِ لُنْ', 0, '', 'A'), ('110110', 'مُتَفْعِ لُنْ', 0, '', 'A'))],
     [FAT, E(('1010110', 'مُسْتَفْعِ لُنْ', 0, '', 'A'), ('110110', 'مُتَفْعِ لُنْ', 0, '', 'A'),
             ('11010', 'فَعُولُنْ', 0, 'مخبون مقصور', 'B'))], 1),
    ('المضارع', 'مجزوء', 'mudari',
     [E(('110101', 'مَفَاعِيلُ', 0, 'كف'), ('110110', 'مَفَاعِلُنْ', 0, 'قبض')), E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'))],
     [E(('110101', 'مَفَاعِيلُ', 0, 'كف'), ('110110', 'مَفَاعِلُنْ', 0, 'قبض')), E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'))], 3),
    ('المقتضب', 'مجزوء', 'muqtadab',
     [E(('101101', 'مَفْعُلَاتُ', 0, 'طي'), ('110101', 'مَعُولَاتُ', 0, 'خبن')), E(('101110', 'مُسْتَعِلُنْ', 0, '', 'A'))],
     [E(('101101', 'مَفْعُلَاتُ', 0, 'طي'), ('110101', 'مَعُولَاتُ', 0, 'خبن')), E(('101110', 'مُسْتَعِلُنْ', 0, '', 'A'))], 3),
    ('المجتث', 'مجزوء', 'mujtath',
     [MUSK, E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'), ('111010', 'فَعِلَاتُنْ', 0, '', 'A'))],
     [MUSK, E(('1011010', 'فَاعِلَاتُنْ', 0, '', 'A'), ('111010', 'فَعِلَاتُنْ', 0, '', 'A'),
              ('101010', 'فَالَاتُنْ', 1, 'مشعّث', 'A'))], 0),
    ('المتقارب', 'تام', 'mutaqarib',
     [FAU, FAU, FAU, E(('11010', 'فَعُولُنْ', 0, 'عروض صحيحة', 'A'), ('110', 'فَعُو', 0, 'عروض محذوفة', 'A'))],
     [FAU, FAU, FAU, E(('11010', 'فَعُولُنْ', 0, 'ضرب صحيح', 'A'), ('1100', 'فَعُولْ', 0, 'ضرب مقصور', 'B'),
                       ('110', 'فَعُو', 0, 'ضرب محذوف', 'C'), ('10', 'فَعْ', 0, 'ضرب أبتر', 'D'))], 0),
    ('المتقارب', 'مجزوء', 'mutaqarib',
     [FAU, FAU, E(('11010', 'فَعُولُنْ', 0, '', 'A'), ('110', 'فَعُو', 0, 'محذوفة', 'A'))],
     [FAU, FAU, E(('11010', 'فَعُولُنْ', 0, '', 'A'), ('1100', 'فَعُولْ', 0, 'مقصور', 'B'),
                  ('110', 'فَعُو', 0, 'محذوف', 'C'))], 1),
    ('المتدارك (الخبب)', 'تام', 'mutadarik',
     [FAD, FAD, FAD, [(p, n, c, z, 'A') for p, n, c, z, _ in FAD]],
     [FAD, FAD, FAD, [(p, n, c, z, 'A') for p, n, c, z, _ in FAD] +
      E(('101100', 'فَاعِلَانْ', 0, 'مذيّل', 'B'), ('11100', 'فَعِلَانْ', 0, 'مذيّل', 'B'))], 0),
    ('المتدارك (الخبب)', 'مجزوء', 'mutadarik',
     [FAD, FAD, [(p, n, c, z, 'A') for p, n, c, z, _ in FAD]],
     [FAD, FAD, [(p, n, c, z, 'A') for p, n, c, z, _ in FAD] +
      E(('101100', 'فَاعِلَانْ', 0, 'مذيّل', 'B'))], 1),
]
# single-hemistich forms (مشطور / منهوك), tried only on lines without a separator
SINGLE = [
    ('الرجز', 'مشطور', 'rajaz', [MUS, MUS, MUS + E(('101010', 'مَفْعُولُنْ', 0, 'مقطوع', 'B'))], 0),
    ('الرجز', 'منهوك', 'rajaz', [MUS, MUS + E(('101010', 'مَفْعُولُنْ', 0, 'مقطوع', 'B'))], 1),
]


def match(b, positions):
    best = [None]

    def dfs(pi, idx, cost, path):
        if best[0] is not None and cost >= best[0][0]:
            return
        if pi == len(positions):
            if idx == len(b):
                best[0] = (cost, list(path))
            return
        for var in positions[pi]:
            p = var[0]
            if b.startswith(p, idx):
                path.append((idx, idx + len(p), var))
                dfs(pi + 1, idx + len(p), cost + var[2], path)
                path.pop()
    dfs(0, 0, 0, [])
    return best[0]


def longest_prefix(b, positions):
    best = [(-1, -1, [])]

    def dfs(pi, idx, path):
        if (pi, idx) > best[0][:2]:
            best[0] = (pi, idx, list(path))
        if pi == len(positions):
            return
        for var in positions[pi]:
            if b.startswith(var[0], idx):
                path.append((idx, idx + len(var[0]), var))
                dfs(pi + 1, idx + len(var[0]), path)
                path.pop()
    dfs(0, 0, [])
    return best[0]


# ---------------------------------------------------------------- verse
SEP = re.compile(r'\s*(?:/|\*{2,}|\||\t|…|\.{3,})\s*')


class Hemi:
    def __init__(s, text):
        s.text = text.strip()
        s.warns = set()
        s.units, s.words = hemi_units(s.text, s.warns)
        s.vars = list(variants(s.units))


_RX = {}


def _rx(positions):
    key = tuple(tuple(sorted({v[0] for v in pos}, key=len, reverse=True)) for pos in positions)
    if key not in _RX:
        _RX[key] = re.compile(''.join('(?:' + '|'.join(alts) + ')' for alts in key))
    return _RX[key]


def match_hemi(h, positions):
    """Best (cost, path, binary, units, dropped, flipped) over the reading variants."""
    rx = _rx(positions)
    best = None
    for b, us, dropped, flipped in h.vars:
        pen = dropped * 2 + flipped * 0.3
        if best is not None and pen >= best[0]:
            continue
        if not rx.fullmatch(b):
            continue
        r = match(b, positions)
        if r:
            cost = r[0] + pen
            if best is None or cost < best[0]:
                best = (cost, r[1], b, us, dropped, flipped)
    return best


def match_verse(sadr, ajz, form):
    meter, kind, key, sp, ap, extra = form
    ra = match_hemi(ajz, ap)
    if not ra:
        return None
    rs = match_hemi(sadr, sp)
    tasri = False
    rs2 = match_hemi(sadr, sp[:-1] + [ap[-1]])
    if rs2 and (not rs or rs2[0] + 1 < rs[0]):
        rs, tasri = (rs2[0] + 1,) + rs2[1:], True
    if not rs:
        return None
    return {'cost': rs[0] + ra[0] + extra, 'sadr': rs, 'ajz': ra, 'tasri': tasri, 'form': form}


def split_points(text):
    words = text.split()
    for k in range(1, len(words)):
        yield ' '.join(words[:k]), ' '.join(words[k:])


class Verse:
    def __init__(s, line, no):
        s.no = no; s.line = line.strip()
        parts = [p for p in SEP.split(s.line) if p.strip()]
        s.single = None
        if len(parts) >= 2:
            s.splits = [(Hemi(parts[0]), Hemi(' '.join(parts[1:])))]
            s.has_sep = True
        else:
            s.splits = [(Hemi(a), Hemi(b)) for a, b in split_points(s.line)]
            s.single = Hemi(s.line)
            s.has_sep = False

    def best_for(s, form):
        best = None
        for sadr, ajz in s.splits:
            r = match_verse(sadr, ajz, form)
            if r and (best is None or r['cost'] < best['cost']):
                r['hemis'] = (sadr, ajz); best = r
        return best

    def best_single(s, form):
        if not s.single:
            return None
        r = match_hemi(s.single, form[3])
        if r:
            return {'cost': r[0] + form[4], 'ajz': r, 'sadr': None, 'single': True, 'form': form,
                    'hemis': (None, s.single), 'tasri': False}
        return None


# ---------------------------------------------------------------- rhyme
def rhyme_info(units):
    us = [u for u in units if u.k not in ('H',)]
    if not us:
        return None
    b = ''.join(str(u.m) for u in us)
    i = len(us) - 1
    while i >= 0 and us[i].k in ('E', 'M', 'N'):
        i -= 1
    if i < 0:
        return None
    wasl = None
    if us[i].c in 'هة' and i > 0 and us[i - 1].m == 1 and us[i - 1].k == 'C':
        wasl = 'ه'; i -= 1
    r = us[i]
    rawi = r.c.translate(str.maketrans('أإؤئة', 'ءءءءت'))
    majra = r.v if r.k == 'C' else 'sukun'
    if r.k == 'C' and i == len(us) - 1:
        majra = r.v
    ridf = None
    if i >= 1 and us[i - 1].k == 'M':
        ridf = 'ا' if us[i - 1].c in 'اى' else 'وي'
    tasis = bool(i >= 2 and us[i - 1].k == 'C' and us[i - 2].k == 'M' and us[i - 2].c == 'ا')
    tawjih = us[i - 1].v if (majra == 'sukun' and i >= 1 and us[i - 1].k == 'C') else None
    z = [k for k, ch in enumerate(b) if ch == '0']
    kind = None
    if len(z) >= 2:
        gap = z[-1] - z[-2] - 1
        kind = {0: 'مترادفة', 1: 'متواترة', 2: 'متداركة', 3: 'متراكبة', 4: 'متكاوسة'}.get(gap)
    return {'rawi': rawi, 'majra': majra, 'ridf': ridf, 'tasis': tasis, 'wasl': wasl,
            'tawjih': tawjih, 'kind': kind, 'word': None}


VNAME = {'a': 'فتحة', 'u': 'ضمة', 'i': 'كسرة', 'sukun': 'سكون', None: '?', '?': '?'}


# ---------------------------------------------------------------- report
def bits(b):
    return b.replace('1', '/').replace('0', 'o')


def feet_lines(res, units):
    cost, path, b, us, dropped, flipped = res
    pats, names, texts, zs = [], [], [], []
    for st, en, var in path:
        pats.append(bits(b[st:en]))
        names.append(var[1])
        texts.append(''.join(u.render() for u in us[st:en]))
        if var[3]:
            zs.append(var[3])
    return pats, names, texts, zs


def diagnose(h, positions):
    b, us = h.vars[0][0], h.vars[0][1]
    pi, idx, path = longest_prefix(b, positions)
    if idx < 0:
        idx = 0
    if idx >= len(us):
        return 'زيادة/نقص في آخر الشطر (the hemistich ends too early or too late)'
    w = us[idx].w
    word = h.words[w] if 0 <= w < len(h.words) else '?'
    exp = ' أو '.join(bits(v[0]) + ' ' + v[1] for v in positions[min(pi, len(positions) - 1)][:4]) if pi < len(positions) else '— (extra syllables)'
    got = bits(b[idx:idx + 8])
    return f'breaks at foot {pi + 1}, word «{word}»: got {got}… expected {exp}'


def main():
    ap = argparse.ArgumentParser(description='Arabic meter and rhyme checker (fully vocalized input).')
    ap.add_argument('file', nargs='?', help='poem file, or - for stdin')
    ap.add_argument('-t', '--text', help='verse text directly (use \\n for several lines)')
    ap.add_argument('--meter', help='force meter key: tawil madid basit wafir kamil hazaj rajaz ramal sari munsarih khafif mudari muqtadab mujtath mutaqarib mutadarik')
    ap.add_argument('--brief', action='store_true', help='one line per verse')
    a = ap.parse_args()
    if a.text:
        raw = a.text.replace('\\n', '\n')
    elif a.file == '-' or (a.file is None and not sys.stdin.isatty()):
        raw = sys.stdin.read()
    elif a.file:
        raw = open(a.file, encoding='utf-8').read()
    else:
        ap.print_help(); sys.exit(2)
    lines = [l for l in raw.splitlines() if l.strip() and not l.strip().startswith('#')]
    verses = [Verse(l, i + 1) for i, l in enumerate(lines)]
    forms = METERS if not a.meter else [f for f in METERS if f[2] == a.meter]
    singles = SINGLE if not a.meter else [f for f in SINGLE if f[2] == a.meter]
    if not forms and not singles:
        print('unknown meter key'); sys.exit(2)

    # choose the form that fits the most verses, then the lowest total cost
    table = []
    for f in forms:
        rs = [v.best_for(f) for v in verses]
        n = sum(1 for r in rs if r)
        c = sum(r['cost'] for r in rs if r)
        table.append((n, -c, f, rs))
    for f in singles:
        rs = [v.best_single(f) if not v.has_sep else None for v in verses]
        n = sum(1 for r in rs if r)
        c = sum(r['cost'] for r in rs if r)
        table.append((n, -c - 0.5, f, rs))
    table.sort(key=lambda t: (t[0], t[1]), reverse=True)
    n_ok, _, form, results = table[0]
    alts = [f'{t[2][0]} {t[2][1]} ({t[0]}/{len(verses)})' for t in table[1:4] if t[0] > 0]
    is_single = len(form) == 5
    name = f'{form[0]} {form[1]}'
    ok_all = n_ok == len(verses)
    print(f'البحر: {name} — {n_ok}/{len(verses)} verses scan' + ('' if not alts else f'   (next best: {"; ".join(alts)})'))
    print()

    rhymes = []
    unsure = []
    darb_groups, arud_groups = {}, {}
    for v, r in zip(verses, results):
        if r:
            sadr, ajz = r['hemis']
            guessed = any(x and (x[5] or h.warns) for x, h in ((r['sadr'], sadr), (r['ajz'], ajz)) if h is not None)
            mark = '≈' if guessed else '✓'
            if guessed:
                unsure.append(v.no)
            if a.brief:
                tail = r['ajz'][1][-1][2]
                print(f'{mark} {v.no:>2}  {tail[3] or tail[1]}' + ('  [تصريع]' if r['tasri'] else ''))
            else:
                print(f'{mark} [{v.no}] {v.line}')
                for lab, res, h in (('صدر', r['sadr'], sadr), ('عجز', r['ajz'], ajz)):
                    if res is None:
                        continue
                    pats, names, texts, zs = feet_lines(res, h.units)
                    print(f'  {lab}: ' + ' | '.join(texts))
                    print(f'       ' + ' | '.join(pats))
                    print(f'       ' + ' | '.join(names) + (f'   زحافات: {"، ".join(zs)}' if zs else ''))
                    if res[4]:
                        print('       note: scanned with a pronoun-ha/أنا alef SHORTENED (ضرورة) — prefer rewording')
                    if h.warns:
                        print('       warning: unvocalized letters guessed in: ' + '، '.join(sorted(h.warns)))
                if r['tasri']:
                    print('       (العروض تتبع الضرب: تصريع)')
                print()
            darb_groups.setdefault(r['ajz'][1][-1][2][4], []).append(v.no)
            if r.get('sadr') and not r['tasri']:
                arud_groups.setdefault(r['sadr'][1][-1][2][4], []).append(v.no)
            ri = rhyme_info(r['ajz'][3])
            if ri:
                ri['word'] = re.sub(r'[ً-ْٰ]', '', ajz.words[-1]) if ajz.words else ''
                ri['no'] = v.no
                rhymes.append(ri)
        else:
            if is_single:
                h = v.single
                why = diagnose(h, form[3]) if h else 'no hemistich'
                print(f'✗ {v.no:>2}  {v.line}\n      {why}\n')
                continue
            # diagnose against the chosen form using the given split (or the middle split)
            sadr, ajz = v.splits[len(v.splits) // 2] if not v.has_sep else v.splits[0]
            ra = match_hemi(ajz, form[4])
            rs = match_hemi(sadr, form[3]) or match_hemi(sadr, form[3][:-1] + [form[4][-1]])
            print(f'✗ {v.no:>2}  {v.line}')
            if not v.has_sep:
                print('      (no " / " separator — add one so the break can be located)')
            for lab, h, res, pos in (('صدر', sadr, rs, form[3]), ('عجز', ajz, ra, form[4])):
                b = h.vars[0][0] if h.vars else ''
                if res:
                    print(f'      {lab}: OK')
                else:
                    print(f'      {lab}: {"".join(u.render() for u in h.units)}')
                    print(f'            {bits(b)}')
                    print(f'            {diagnose(h, pos)}')
                    if h.warns:
                        print('            warning: unvocalized letters guessed in: ' + '، '.join(sorted(h.warns)))
            print()

    problems = []
    if len(darb_groups) > 1:
        problems.append('الضرب غير موحّد (the last foot of the second hemistich changes form): ' +
                        '; '.join(f'{g}: verses {vs}' for g, vs in darb_groups.items()))
    if len(arud_groups) > 1 and form[2] != 'mutaqarib':
        problems.append('العروض غير موحّدة (last foot of the first hemistich changes form): ' +
                        '; '.join(f'{g}: verses {vs}' for g, vs in arud_groups.items()))
    if rhymes:
        def maj(key):
            vals = [r[key] for r in rhymes]
            return max(set(vals), key=vals.count)
        rawi, majra = maj('rawi'), maj('majra')
        ridf, tasis = maj('ridf'), maj('tasis')
        print(f'القافية: الروي «{rawi}»، المجرى {VNAME.get(majra)}' +
              (f'، ردف {ridf}' if ridf else '') + ('، تأسيس' if tasis else '') +
              (f'، نوعها {maj("kind")}' if maj('kind') else '') +
              ('، مقيدة' if majra == 'sukun' else '، مطلقة'))
        for r in rhymes:
            if r['rawi'] != rawi:
                problems.append(f'verse {r["no"]}: الروي «{r["rawi"]}» ≠ «{rawi}» (wrong rhyme letter)')
            if r['majra'] != majra:
                if 'sukun' in (r['majra'], majra):
                    problems.append(f'verse {r["no"]}: mixes مقيدة and مطلقة rhyme')
                elif 'a' in (r['majra'], majra):
                    problems.append(f'verse {r["no"]}: إصراف — rhyme vowel {VNAME.get(r["majra"])} ≠ {VNAME.get(majra)}')
                else:
                    problems.append(f'verse {r["no"]}: إقواء — rhyme vowel {VNAME.get(r["majra"])} ≠ {VNAME.get(majra)}')
            if r['ridf'] != ridf:
                problems.append(f'verse {r["no"]}: سناد الردف — long vowel before the rhyme letter is {r["ridf"] or "absent"}, others {ridf or "absent"}')
            if r['tasis'] != tasis:
                problems.append(f'verse {r["no"]}: سناد التأسيس')
        tw = [r['tawjih'] for r in rhymes if r['tawjih']]
        if tw and len(set(tw)) > 1 and 'a' in tw:
            problems.append('سناد التوجيه: the vowel before a still rhyme letter mixes فتحة with ضمة/كسرة')
        seen = {}
        for r in rhymes:
            seen.setdefault(r['word'], []).append(r['no'])
        for w, ns in seen.items():
            if len(ns) > 1 and w:
                problems.append(f'إيطاء: rhyme word «{w}» repeats in verses {ns} (fine only if the meaning differs)')
    if problems:
        print('\nproblems:')
        for p in problems:
            print('  - ' + p)
    if unsure:
        print(f'\nverses {unsure} scan only by GUESSING unvocalized letters — vocalize them fully and re-run.')
    print()
    if ok_all and not problems and not unsure:
        print('RESULT: PASS'); sys.exit(0)
    if ok_all and not problems:
        print('RESULT: UNSURE (add full تشكيل)'); sys.exit(3)
    print('RESULT: FAIL'); sys.exit(1)


if __name__ == '__main__':
    main()
