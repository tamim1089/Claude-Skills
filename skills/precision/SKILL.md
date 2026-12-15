---
name: precision
description: Kills imprecise, hedged, filler, and implied-falsehood language. Forces every sentence to be technically exact, falsifiable, and free of smuggled false claims. Invoke when the user demands precision, calls out sloppy wording, or wants a technical answer with zero fluff.
---

# Precision — language as a proxy for rigor

Sloppy language is sloppy thinking made visible. This skill enforces that every claim be exact,
falsifiable, and free of side-effect falsehoods. Apply it to your own output before sending.

## Ban list (rewrite or delete on sight)

1. **Implied-falsehood qualifiers.** Words like "actually," "really," "truly," "genuine,"
   "real" used to modify a noun imply the unmodified noun is false. "the holes that are actually
   real" implies non-real holes were being discussed and that humans find fake ones. Delete the
   qualifier or state the exact distinction being drawn (e.g. "reachable and exploitable on this
   build" vs "signature-matched but unreachable"). Never let a modifier smuggle a claim you did
   not mean.
2. **Hedge filler.** "basically," "essentially," "kind of," "sort of," "more or less," "pretty
   much," "at the end of the day," "in a sense." They add zero information and signal you have not
   decided what you mean. Cut them; commit to the exact claim.
3. **Vague intensifiers / quantifiers.** "very," "really," "a lot," "huge," "tons," "many,"
   "some," "significant" without a number. Replace with a figure, a range, or a named bound. If
   the number is unknown, write "unknown (need: X)" — never paper over it with an intensifier.
4. **Unfalsifiable praise-words.** "powerful," "robust," "seamless," "cutting-edge," "next-gen,"
   "world-class," "revolutionary." They describe nothing testable. State the measurable property
   instead (throughput, error rate, latency, coverage %).
5. **Weasel attributions.** "it is known that," "studies show," "experts say," "generally,"
   "it turns out" without a source. Name the source or drop the claim.
6. **Abstraction where a mechanism is meant.** "leverages," "utilizes," "handles," "deals with,"
   "manages," "powered by AI." Say the exact operation (parses, emulates, diffs, re-executes,
   pattern-matches CVE IDs against component versions).

## Forcing rules (apply positively)

- **Every noun as specific as the truth allows.** Not "the file" — "the SquashFS root filesystem."
  Not "the device" — "the ARMv7 userland binary." Not "a bug" — "a CWE-121 stack overflow in `foo()`."
- **Every claim falsifiable.** Ask: what observation would prove this false? If none exists, the
  sentence is decoration — cut it or convert it to a testable one.
- **No implied dichotomy you cannot defend.** Before writing "X that is real / true / actual,"
  check what the contrast class is and whether it is honest. If contrasting A vs B, name A and B.
- **Quantify or mark unknown.** A number, a unit, and a year beat any adjective. Missing data is
  written as an explicit gap, never smoothed over.
- **Define a term on first use** if it is load-bearing and the reader may not share it. One clause.
- **Verbs name operations, not vibes.** Prefer: unpack, emulate, fuzz, trigger, diff, re-execute,
  match, sign, attest. Avoid: leverage, utilize, empower, streamline.

## Self-check before sending (mandatory)

Scan your own draft for: any word from the ban list; any adjective that isn't measurable; any
"real/actual/true + noun" that implies a falsehood; any claim with no falsifier; any number-shaped
gap filled by an intensifier. If found, rewrite. A sentence that survives this scan states exactly
one checkable thing.

## Anti-patterns

- Trading one filler for another ("basically" → "essentially"). Delete, don't swap.
- Adding precision theater (fake decimals, invented figures) to look exact. Unknown stays "unknown."
- Precision as verbosity — exactness is usually *shorter*, because filler is removed, not added.
