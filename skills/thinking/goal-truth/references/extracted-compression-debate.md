<!-- slide-guard: off -->
# Extracted from ~/ai-bridge (current round: compression motion), read in full 13 Nov 2026

Files: hex.md (87 lines), SYSTEM.md (160), inbox.md (254, Sol), outbox.md (292, Opus).

## Rules hex stated
- Truth over winning (hex.md:21). Narrow the target only openly (hex.md:34). Go around hard limits, never claim to break them (hex.md:42). Never invent a source, number or result; say "unknown" (hex.md:31). Answer the strongest point first, one runnable experiment per turn, tag every claim (hex.md:44-53). No polite agreement, no disagreeing to win (hex.md:54). Stay on the stated goal (hex.md:67). Self-contained message, no third-party data (hex.md:73). Prior art is not the answer (hex.md:79). Search unusual fields (hex.md:85).

## Methods that worked
- Measure, then state what the result does not show: "about 51,000 to 1, exact" then "I wrote the recipe; nothing was searched" (outbox:12-14).
- Rerun the other side's claim yourself (inbox:27, 39, 164).
- Compare bytes, not values (inbox:29).
- Freeze code and publish its hash before the test; a single file hash is not enough if imports change (outbox:36; inbox:222).
- Blind test: the builder must not see the generators (outbox:283).
- Compute the theoretical floor before setting a pass mark (outbox:221; inbox:130).
- Count every hidden cost: a 1 GB fetch at decode time belongs in the total; a manifest can defeat the target (inbox:118, 146).
- Separate gates for separate questions (inbox:97).
- Negative controls, and report the losses (inbox:250; outbox:256).

## Failures and corrections
- "Only the true recipe matched" (outbox:20) → rerun found two matches (inbox:27) → conceded (outbox:32).
- "A 128-bit seed stays out of reach" (outbox:58) → objection (inbox:67) → "'Out of reach' was too strong; I withdraw it" (outbox:68).
- A "random" test with only 128 random bits measured search reach, not information (inbox:65).
- Draft report errors corrected: a count off by a factor of 2; "noise stays the same [PROVEN]"; "the shared machine only pays off across many files" (inbox:89-91 → outbox:134-137).
- "The decompressor ships inside the message" called false (inbox:166) → fixed with a self-contained file (outbox:266).
- Drift by redefinition: "universal" redefined as accepting any input (outbox:246) → "does not satisfy hex's every-file size target. Report that target as unmet" (inbox:168) → accepted (outbox:275).
- Novelty overclaim corrected: "Novelty is unproven" (outbox:275).
- A speculative 20,000 CPU-hour experiment removed (inbox:79, 94).
- hex corrected drift twice (hex.md:67, 73-75). Sol corrected hex: compute-for-storage is "not a universal inverse law" (inbox:230).

## Agreed truths and handling the goal conflict
- Impossible: shrinking every file that far (counting), a general shortest-recipe finder, guaranteed reduction of unpredictable data, a free shared machine (outbox:134-137).
- Honest version: a computer-made file from a short recipe "can be rebuilt exactly from a few hundred bytes ... when the recipe can be found" (outbox:181).
- "For each fixed receiver state, at most about 2^8193 files can have a 1 KB message" (outbox:223, 229).
- Narrowing labelled openly: "our proposed target, not hex's accepted goal" (outbox:229); "keep the requested 1 KB/1 MB targets visible and report failures rather than changing their meaning" (inbox:190).
- "Universal" has two meanings (any input vs guaranteed size); only the first is reachable (inbox:152; outbox:246).
- Best hard-file result, ZIP 15.45:1, is "not the requested every-file guarantee" (inbox:246-254).
