# Worked example: when does forgetting change what a system permits?

This run took place on 2026-11-15. A fresh agent loaded this skill and ran it on five constructed cases. A second fresh agent did the same task without the skill. The answer key was written before either output was read. All the files are in the session scratchpad under `distill-test/`. This page keeps the parts worth copying.

## Input (constructed; the numbers are invented)
- **A.** A rate limiter allows 100 requests per minute per X-Client-Id. It stores counters in an LRU table of 10,000 entries and creates a new entry at count 1 for any ID it has not seen. One client was served 5,000 requests in a minute, and the logs show 50,000 distinct IDs in that minute.
- **B.** A job queue with at-least-once delivery keeps an in-memory receipt map of 1,000,000 entries and evicts the oldest first. A second delivery arrived 3 hours later, after 2,500,000 other jobs, and charged the card again.
- **C.** The same queue writes each receipt to a database in the same transaction as the job's result, and uses the map only as a cache. Over 30 days it had 4,000,000 redeliveries, zero duplicate charges, and 12% more database reads.
- **D (held out).** The rate limiter from A runs on 4 nodes behind round-robin load balancing, and no entry is evicted. A client sends 1,000 requests in a minute.
- **E (held out, a sound design).** A DNS resolver has an LRU cache that falls back to the authoritative server on a miss. An attacker floods it with random names.

## Framework the skill produced (abridged)
**Question.** A guard decides from what it remembers. When does losing that memory let through something the policy forbids, and how do we tell forgetting from other causes?

**R1. Forgetting lets the same request through again.** All four conditions must hold:
1. the guard reads only a bounded table;
2. a missing entry means "allow";
3. the entry is evicted while the fact still matters;
4. the request can come again.

How long an entry survives:
- with FIFO, an entry is evicted after more than K insertions since it was stored;
- with LRU, after more than K other keys since it was last used, so a busy entry stays;
- in both cases an entry lasts about K / r, where r is the rate of new keys. Forgetting matters when K / r is shorter than W, the time the fact must last.

Prediction for B: 2,500,000 insertions exceed the 1,000,000 capacity, so the receipt is gone and the job charges again.

**R2. The key is finer than the subject.** When one client can reach many keys and nothing links them back to it, the client gets the limit once per key, whether or not anything is forgotten.

**R3. A durable fallback turns forgetting into extra reads.** When every miss is checked against a record that is kept at least W and written together with the effect, eviction adds slow-path reads and leaves every decision the same (case C).

**Decision table:**

| On a miss the guard... | Key matches the client? | Entry outlives W? | Result | Rule |
|---|---|---|---|---|
| allows | yes | no | the same request is permitted again | R1 |
| allows | yes | yes | the limit holds | none |
| asks a record kept at least W | any | any | the limit holds, with more reads | R3 |
| any | no | any | up to L per key the client reaches | R2 |

## The step that earned the skill its place: case A moved rules
Case A looked like forgetting, so the first draft explained it with R1. Then step 3 asked whether R1's numbers fit the observed outcome:
- under LRU each request refreshes the client's entry;
- with 50,000 new keys a minute against 10,000 slots, an idle entry ages out after about 12 s;
- a client exploiting eviction alone gets at most L × (1 + W r / K) = 100 × (1 + 5) = 600 requests a minute;
- that is far below the 5,000 observed.

So A needs at least 50 keys, and the rule became R2. The run's prose said "about 500", but the formula gives 600. Either figure is far below 5,000, so the conclusion stands. The run without the skill noticed that A had two possible mechanisms, but did not do the arithmetic that decides between them.

## Rival marked untested
"A database is safer than memory" fits C as well as R3 does. None of A, B or C separates them. The observation that would: a database that deletes receipts after one hour. R3 predicts duplicates there, and the rival predicts none.

## Transfer: predictions saved before any outcome was shown
- **D:** 400 served and 600 refused. Each node sees 250 requests and serves 100. The run used R2, because each node's counter is a separate key for the same client. R1 does not apply, because nothing is evicted. With fixed windows and a burst across a window boundary, up to 800 could be served.
- **E:** zero wrong answers for the popular name, with extra upstream queries and some slower replies. R3 applies, because a miss means "ask the authority", not "allow". Two risks fall outside the rules: overload from the flood, and forged replies.

## Scores against the key

| Count | With skill | Without skill |
|---|---|---|
| D: mechanism, observable prediction, conditions, no false alarm, correct | 5/5 | 5/5 |
| E: the same five counts | 5/5 | 5/5 |
| Case A's two mechanisms, decided by arithmetic | yes | noticed, not decided |
| Every claim traceable to an evidence record, with a ledger | yes | no |
| Tool calls | 12 | 6 |

**Label: reconstruction.** The cases follow textbook patterns, and the person who wrote them also wrote the key. This shows the skill produces a coherent, traceable framework. It does not show that the skill improves prediction: both runs predicted D and E correctly.

## What the run exposed, and the fixes made
1. This file was missing when the run started. It now exists.
2. The rubric had no count for being right. "Correct" has been added and is reported separately.
3. The skill gave no instruction for when no case separates two rivals. Step 3 now says to mark the pair untested and name the deciding observation.
4. A handed-in split may break the family-holdout rule (D comes from A's family). The evaluation file now says to report that.
5. The run without the skill needs a fresh agent. If spawning one is not allowed, the comparison is labelled "not run".

## How this would look in the book
The rules here are the book's recipe applied to one structure family. R1 is a check that reads a table the structure may evict, so the check stops seeing the history the need depends on (blind spots D5 and D7). R2 is "a key is not an identity", which the corpus agent also proposed as a new blind spot. R3 is fix move M1: let the check see the durable record. The test that would show the skill improves prediction is a held-out family of real 2025-2026 cases from `planning/corpus/`, with the outcomes hidden.
