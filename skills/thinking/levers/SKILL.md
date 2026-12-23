---
name: levers
description: 120 structural ideas from computer science, systems science, mathematics, and scientific reasoning that remove whole classes of work (store the rule that makes the data, solve once and reuse, prove on ranges, let a model propose and a checker decide). Use when a task asks for 10x to 1000x speed, smaller size, more scale or a new method, when a design is stuck, or when brainstorming research directions in any project. Each lever has a rule of 8 words or fewer, an example and a source.
---

# Levers

Reach for a lever before tuning: a lever removes a class of work, while tuning does the same work a bit faster.

## Orchestrator

Run the six stages in order. Each stage ends in a written output (a sentence, a table or a list) that goes into the final report. The engine exists because people, and models trained on people, stop at the first familiar idea (the Einstellung effect: Bilalić, McLeod, Gobet 2008) and seldom use a distant analogy unless told to look for one (Gick, Holyoak 1980).

### 1. Frame

- Write one sentence: who needs what done, and what it costs now, with one number (time, bytes, money, error, people-hours). Measure it when you can, and mark it "estimate" when you cannot.
- Write the ideal result: the job done with its most expensive step gone (the ideal final result of TRIZ, Altshuller). Name that step.

### 2. Fingerprint

Answer every probe yes or no. Each yes adds its levers to the candidate pool.

| Probe | If yes, try |
| --- | --- |
| Is the same system asked many questions? | 13, 22, 12, 94, 96 |
| Is the data produced by a rule or a model? | 1, 2, 8, 57, 84 |
| Do runs differ only a little from each other? | 4, 7, 12, 96, 97 |
| Is the behaviour linear, smooth or low-rank? | 13, 14, 15, 16, 66, 85 |
| Does shifting, rotating or scaling leave it unchanged? | 13, 14 |
| Are the data or the signal mostly zeros? | 9, 20, 83 |
| Does memory traffic limit the speed? | 75, 77, 78, 79, 80 |
| Could a cheap guess predict a slow call? | 56, 58, 59, 63, 66 |
| Can a cheap check verify a proposed answer? | 18, 58, 70, 74 |
| Is the search space huge? | 18, 29, 70, 71, 72, 73 |
| Must the result be trusted or audited? | 31, 32, 33, 86, 89, 98 |
| Are there rare events or uncertain inputs? | 19, 99, 100 |
| Do many writers share state? | 46, 47, 81 |
| Is the code or the model the costly thing to change? | 26, 61, 97 |
| Is the goal clear but the direct route blocked? | 101, 102, 103, 107 |
| Are components strongly coupled internally but weakly linked externally? | 104, 105, 106 |
| Could a different abstraction expose an invariant? | 107, 108, 109 |
| Does the system repeat an unwanted behavior? | 110, 111, 112, 113, 120 |
| Do competing explanations fit the same evidence? | 114, 117, 118, 119 |
| Is the mathematical or physical model untested? | 115, 116, 117 |
| Does a "known limit" block the way? | 49, 50, 52, 54, 55 |

For the last probe, write down the assumption the limit rests on and check whether your problem shares it. Levers 49 to 55 each broke a limit by dropping one such assumption.

### 3. Diverge

Fill the candidate pool from the five generators below. Use at least 3 of the 5 generators, reach at least 8 candidates, and take at least 2 of them from fields far from the problem's own. Tag each candidate with its generator: `fingerprint`, `move`, `lens:<field>`, `combo` or `random`.

**Fingerprint.** The levers that stage 2 added.

**Six moves.** Ask each question of the most expensive step.

| Move | Question | Levers |
| --- | --- | --- |
| Skip | Can this step be removed or proved unnecessary? | 2, 32, 36, 49 |
| Once | Can it be done once and reused? | 12, 13, 22, 85 |
| Later | Can it wait until someone asks for it? | 11, 21 |
| Roughly, then check | Can a cheap guess be checked exactly? | 9, 19, 58, 70 |
| Elsewhere | Can it move to compile time, into the data, or to another machine? | 26, 63, 97 |
| Differently | Does another representation make it easy? | 3, 14, 62, 84 |

**Lens rotation.** Pick at least 4 fields from this table, at least 2 of them far from the problem. For each, describe how that field handles a problem of this shape in the field's own words first, then translate the mechanism back. Map it to a lever number, or write it down as a new lever.

| Field | Its signature move | Levers |
| --- | --- | --- |
| Physics | symmetry gives conserved quantities; superpose solved cases | 13, 14, 16 |
| Chemistry | a catalyst speeds a reaction and comes out unchanged | 51, 22 |
| Biology | variation plus selection; local rules grow whole bodies | 44, 69, 70 |
| Immunology | a cheap broad screen first, a specific response second | 9, 58 |
| Epidemiology | sample a few people to estimate the whole population | 9, 19, 99 |
| Economics | prices compress many people's knowledge into one number | 9, 47 |
| Manufacturing | standard parts, batched setups, fix the bottleneck first | 21, 77, 97 |
| Logistics | hubs and shortcuts cut path length | 40, 71 |
| Medicine | rule out causes with cheap tests first | 9, 74 |
| Law | precedent reuses past judgments | 12, 22 |
| Cryptography | one-way functions; prove without revealing | 5, 34, 90 |
| Statistics | sample, sketch, and bound the error | 9, 19, 85, 100 |
| Linguistics | frequent words are short | 3, 82 |
| Music | a theme plus variations | 1, 24 |
| Cooking | prepare everything before the rush | 22, 26 |
| Games | opening books and self-play | 22, 69 |
| Architecture | prefabricated modules joined at standard interfaces | 41, 97 |
| Mathematics | change variables; work backward; construct a counterexample | 14, 18, 101, 108, 116 |
| Operating systems | indirection, paging, copy-on-write | 7, 40, 76 |
| System dynamics | change the feedback, information, objective, or boundary | 110, 111, 112, 113, 120 |
| Philosophy of science | discriminate explanations and investigate anomalies | 114, 117, 118, 119 |
| Architecture of complexity | split weakly coupled groups; integrate viable stages | 104, 105, 106 |

**Combination.** Join two levers; many results are pairs. Speculative decoding is 58 + 70: a small model proposes, the big model checks. FlashAttention is 75 + 11: keep tiles in fast memory and recompute on demand instead of storing. Bogie's plan for parts with holes is 13 + 96: superpose on the uniform grid, then patch the holes with a low-rank update.

**Random draw.** Draw two lever numbers at random (`shuf -i 1-120 -n 2`) and write one sentence linking each to the problem. Keep a link only if it names a mechanism. Forced random prompts are an old creativity device (Oblique Strategies, Eno and Schmidt 1975).

Before converging, write the strongest candidate from a different family than your first idea.

### 4. Converge

Score every candidate in one table: generator, levers, work removed (an estimate with its reason, such as "about 100x, because each of 100 queries reuses one solve"), hours to test, whether a cheap check exists, and the main risk. Pick the candidate that removes the most work per test hour among those with a cheap check. Keep the next two as backups.

### 5. Prove

Run the cheapest test on the real problem against the baseline. The answer must match to rounding error or stay within a stated bound. Record the measured gain. If the test fails, move to the first backup and say so.

### 6. Report

Fill this template and keep its column order, because `check.mjs run` reads it. When no lever covers a candidate, write `new: <name>` in its Levers cell and consider adding it to the list.

```text
Job: <who needs what done>
Cost now: <number with unit> (measured or estimate)
Ideal result: <the job without its most expensive step>
Fingerprint yes: <probes answered yes>

Candidates:
| # | Candidate | Generator | Levers | Work removed | Test hours | Cheap check |
| 1 | ... | fingerprint | 13, 14 | about 100x (estimate) | 2 | yes |

Picked: <candidate number and name>, because <reason>
Test: <what was run> Result: <measured gain, or "not yet run">
Limit: <where it stops working> Next lever: <number and name>
```

### Worked example (Bogie, 2026-12-07)

- Job: answer new load-and-sensor questions on a 35.4M-cell elasticity grid.
- Cost now: 1.79 s per question, measured.
- Fingerprint yes: the same system is asked many questions; it is linear; shifting leaves it unchanged.
- Candidates: lever 13 (fingerprint and the "once" move), lever 14 (the physics lens), lever 94 (one adjoint solve per sensor), and others.
- Picked: 13 with 14, one Green's-function solve by FFT, after which each question is a lookup.
- Result: 3.4 us per question, error 1.1e-15 against full solves, measured.
- Limit: holes and supports break the shift invariance. Next lever: the combination 13 + 96.

Linked sources were checked online on 2026-12-07. Unlinked sources are classics cited by author and year. Check a number at its source before quoting it in a paper.

## Store less

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 1 | Procedural generation | Save the formula that draws the world. | .kkrieger, a 3D shooter in 96 KB | demoscene, 2004 |
| 2 | Kolmogorov complexity | Data's real size is its shortest program. | the limit every compressor chases | Kolmogorov 1965 |
| 3 | Compression is prediction | Guess the next bit well, store less. | arithmetic coding; see 57 | Shannon 1948 |
| 4 | Delta encoding | Store only what changed. | video codecs, rsync | Tridgell, Mackerras 1996 |
| 5 | Content addressing | Name data by its hash. | Git, Nix | Merkle 1979; Dolstra 2006 |
| 6 | Merkle trees | One hash proves huge data unchanged. | Git trees, certificate logs | Merkle 1979 |
| 7 | Copy-on-write | Copy memory only when someone writes. | Unix fork | classic |
| 8 | Fractal compression | Store images as self-similar maps. | iterated function systems | Barnsley 1988 |
| 9 | Sketches | Count billions of items in 1.5 KB. | HyperLogLog: 2% error beyond 10^9 items | [Flajolet et al. 2007](https://dmtcs.episciences.org/3545/pdf) |
| 10 | Erasure codes | Rebuild lost data from spare math. | QR codes, CDs, RAID 6 | Reed, Solomon 1960 |

## Compute less

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 11 | Laziness | Compute a value only when asked. | Haskell | Henderson, Morris 1976 |
| 12 | Memoisation | Remember answers, redo only what changed. | build systems, rust-analyzer | Michie 1968; Mokhov et al. 2018 |
| 13 | Superposition | Solve once, add answers for new loads. | Bogie Green's function: 3.4 µs per question against a 1.79 s solve, 35.4M cells | measured, Bogie 2026-12-07 |
| 14 | Change of basis | Pick coordinates where the problem is easy. | FFT: n log n instead of n² | Cooley, Tukey 1965 |
| 15 | Multigrid | Fix coarse errors first, work grows linearly. | Poisson solves in O(n) | Brandt 1977 |
| 16 | Fast multipole | Group far things, compute near things exactly. | n-body in O(n) | Greengard, Rokhlin 1987 |
| 17 | Dynamic programming | Solve small pieces once, build up. | sequence alignment | Bellman 1957 |
| 18 | Reduction | Turn your problem into an already-solved one. | encode it as SAT, call a solver | Cook 1971; Karp 1972 |
| 19 | Randomness | Random choices often beat clever ones. | quicksort, Monte Carlo | Hoare 1961; Metropolis, Ulam 1949 |
| 20 | Compressed sensing | Sparse signals need far fewer samples. | faster MRI scans | Candès, Romberg, Tao 2006; Donoho 2006 |
| 21 | Amortisation | Pay rarely in big chunks, cheap on average. | doubling arrays | Tarjan 1985 |
| 22 | Lookup tables | Precompute once, answer by reading memory. | sine tables | classic |

## Programs that make programs

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 23 | Bootstrapping | Write the compiler in its own language. | C, Rust, Go | classic |
| 24 | Code is data | Programs are lists you can rewrite. | Lisp macros | McCarthy 1960 |
| 25 | Metacircular eval | A language interpreting itself in one page. | Lisp eval | McCarthy 1960 |
| 26 | Futamura projections | Specialise an interpreter, get a compiler free. | GraalVM Truffle | Futamura 1971; Würthinger et al. 2017 |
| 27 | JIT compilation | Compile the hot paths while running. | V8, LuaJIT | Deutsch, Schiffman 1984 |
| 28 | Equality saturation | Keep all equal forms, choose the cheapest later. | egglog, Cranelift | Tate et al. 2009; Willsey et al. 2021 |
| 29 | Superoptimisation | Search programs for the shortest correct one. | Souper | Massalin 1987 |
| 30 | Automatic differentiation | Exact derivatives by running code differently. | Enzyme, JAX | Wengert 1964; Griewank 2008 |

## Prove more

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 31 | Curry-Howard | Types are claims, programs are their proofs. | Lean, Coq | Howard 1969 |
| 32 | Abstract interpretation | Run code on ranges to prove things. | Astrée | Cousot, Cousot 1977 |
| 33 | Proof-carrying code | Ship the proof with the program. | safe mobile code | Necula 1997 |
| 34 | Zero-knowledge proofs | Prove you know without revealing it. | private payments | Goldwasser, Micali, Rackoff 1985 |
| 35 | Public-key crypto | Lock with one key, open with another. | TLS | Diffie, Hellman 1976 |
| 36 | Idempotence | Doing it twice equals doing it once. | safe retries in APIs | classic |
| 37 | Purity | Same input gives same output, so cache it. | Nix builds | classic |

## Build small

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 38 | Unix pipes | Small tools joined by text streams. | grep, sort and uniq chained | McIlroy 1973 |
| 39 | Everything is a file | One interface for all devices. | Plan 9 | Pike et al. 1995 |
| 40 | Indirection | One extra layer solves most design problems. | virtual memory, DNS | David Wheeler |
| 41 | Microkernel | Tiny core, everything else runs outside. | L4, QNX | Liedtke 1995 |
| 42 | Unikernel | App and OS compiled into one tiny image. | MirageOS | Madhavapeddy et al. 2013 |
| 43 | Forth | A whole language in a few kilobytes. | boot firmware | Moore 1970 |
| 44 | Cellular automata | Simple local rules can compute anything. | Rule 110 is universal | Cook 2004 |
| 45 | Lambda calculus | Three rules are enough to compute anything. | basis of functional languages | Church 1936 |
| 46 | Event sourcing | Store the log, replay to get state. | write-ahead logs, Kafka | classic |
| 47 | CRDTs | Shared data that merges without conflicts. | collaborative editors | Shapiro et al. 2011 |
| 48 | Let it crash | Restart small parts instead of preventing failure. | Erlang supervisors | Armstrong 2003 |

## Old limits broken (2022 to 2026)

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 49 | Sorting barrier | Find shortest paths without fully sorting distances. | O(m log^(2/3) n), beats Dijkstra on sparse directed graphs | [Duan et al., STOC 2025](https://arxiv.org/abs/2504.17033) |
| 50 | Square-root space | Long computations fit in square-root memory. | time t in about √t space; the 1975 bound was t/log t | [Williams, STOC 2025](https://arxiv.org/abs/2502.17779) |
| 51 | Catalytic memory | Borrow full memory, return it unchanged. | tree evaluation in O(log n · log log n) space | [Cook, Mertz, STOC 2024](https://eccc.weizmann.ac.il/report/2023/174/download) |
| 52 | Funnel hashing | Probe a few slots per shrinking subarray. | worst-case expected probes O(log² 1/δ), disproving Yao's 1985 conjecture | [Farach-Colton, Krapivin, Kuszmaul 2025](https://arxiv.org/abs/2501.02305) |
| 53 | Optimisation plus data structures | Cheap optimisation steps, kept fast by data structures. | exact maximum flow in almost-linear time | [Chen et al., FOCS 2022](https://arxiv.org/abs/2203.00671) |
| 54 | Laser method | Multiply big matrices in fewer than n³ steps. | ω below 2.371339 (2024), then below 2.371177 (2026, with AlphaEvolve) | [Alman et al. 2024](https://arxiv.org/abs/2404.16349); [Dupont et al. 2026](https://arxiv.org/pdf/2608.16884) |
| 55 | Fewer multiplications | Trade multiplications for cheaper additions. | Strassen: 2×2 in 7 instead of 8; AlphaEvolve: 4×4 complex in 48 instead of 49 | Strassen 1969; [DeepMind 2025](https://deepmind.google/en/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) |

## Learned shortcuts

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 56 | Learned indexes | A model predicts where each key sits. | up to 70% faster than B-trees with 10x less memory (preprint figures) | [Kraska et al. 2017](https://arxiv.org/abs/1712.01208) |
| 57 | Predictor as compressor | A better predictor makes smaller files. | Chinchilla 70B shrinks ImageNet patches to 43.4% of size; PNG reaches 58.5% | [Delétang et al., ICLR 2024](https://arxiv.org/abs/2309.10668) |
| 58 | Speculative decoding | A small model drafts, a big one checks. | 2 to 3x faster T5-XXL with identical outputs | [Leviathan et al., ICML 2023](https://arxiv.org/abs/2211.17192) |
| 59 | Distillation | A small model copies a big one. | smaller deployed models | Hinton, Vinyals, Dean 2015 |
| 60 | Mixture of experts | Run only a few experts per input. | up to 7x pre-training speed at equal FLOPs per token | [Fedus et al. 2021](https://arxiv.org/abs/2101.03961) |
| 61 | Low-rank adaptation | Freeze the model, train small add-on matrices. | 10,000x fewer trainable parameters and 3x less GPU memory on GPT-3 | [Hu et al. 2021](https://arxiv.org/abs/2106.09685) |
| 62 | Ternary weights | Store each weight as −1, 0 or 1. | matches FP16 from 3B parameters; 2.71x faster, 3.55x less memory | [Ma et al. 2024](https://arxiv.org/abs/2402.17764) |
| 63 | Retrieval | Look facts up instead of memorising them. | GPT-3-level results on the Pile with 25x fewer parameters | [Borgeaud et al. 2021](https://arxiv.org/abs/2112.04426) |
| 64 | Test-time compute | Let a small model think longer. | beats a 14x larger model at equal FLOPs on mid-difficulty problems | [Snell et al., ICLR 2025](https://arxiv.org/abs/2408.03314) |
| 65 | Linear-time sequences | Carry a small state through long sequences. | 5x inference throughput, cost linear in length | [Gu, Dao 2023](https://arxiv.org/abs/2312.00752) |
| 66 | Neural operators | Learn the solver for a whole PDE family. | up to 1000x faster than classical solvers on its benchmarks | [Li et al. 2020](https://arxiv.org/abs/2010.08895) |
| 67 | Hash-grid encoding | Tiny network plus a hashed feature grid. | NeRF trains in seconds; 1080p frames in tens of ms | [Müller et al. 2022](https://arxiv.org/abs/2201.05989) |
| 68 | Gaussian splatting | Draw scenes as millions of sorted blobs. | 1080p at 30 fps or more; about 51 min of training against up to 48 h before | [Kerbl et al. 2023](https://arxiv.org/abs/2308.04079) |
| 69 | Self-play | Improve by playing against yourself. | AlphaZero | Silver et al. 2017 |

## Search and discovery

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 70 | Propose and check | A model proposes, a checker decides. | FunSearch found a cap set of size 512 in dimension 8 | [Romera-Paredes et al., Nature 2023](https://www.nature.com/articles/s41586-023-06924-6.pdf) |
| 71 | Small-world graphs | Long shortcuts make search take few hops. | HNSW, used in many vector databases | [Malkov, Yashunin 2016](https://arxiv.org/abs/1603.09320) |
| 72 | Random projection | A few random directions keep distances. | shrink dimensions before search | Johnson, Lindenstrauss 1984 |
| 73 | Bayesian optimisation | Model the costly function, sample where it helps. | tuning expensive simulations | Jones, Schonlau, Welch 1998 |
| 74 | Delta debugging | Halve the input while the bug stays. | shrinking crash cases | Zeller, Hildebrandt 2002 |

## Memory and hardware

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 75 | IO-awareness | Keep the working set in fast memory. | FlashAttention: 3x faster GPT-2 training, exact result | [Dao et al. 2022](https://arxiv.org/abs/2205.14135) |
| 76 | Reuse an OS idea | Old operating-system tricks solve new memory problems. | PagedAttention stores the KV cache in pages: 2 to 4x throughput | [Kwon et al., SOSP 2023](https://arxiv.org/abs/2309.06180) |
| 77 | Roofline | Compare work per byte with hardware limits. | tells you whether to cut flops or bytes | Williams, Waterman, Patterson 2009 |
| 78 | Space-filling curves | Store nearby points near each other. | Hilbert ordering: 9 to 25% faster mesh codes | arXiv 2104.08416, via a Bogie research note |
| 79 | Narrow storage | Store 16 bits, compute in 64. | one laptop thread: 755 to 3,146 million elements/s going from 64 to 16 bit | measured, Bogie 2026-12-07 |
| 80 | Cache-oblivious | Recursion fits every cache level automatically. | matrix transpose, FFTW | Frigo et al. 1999 |
| 81 | Read-copy-update | Readers skip locks; writers copy, then swap. | Linux kernel | McKenney, Slingwine 1998 |

## Compression and structure

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 82 | ANS | Huffman speed with arithmetic-coding compression. | about 50% faster decoding than Huffman in FSE | [Duda 2013](https://arxiv.org/abs/1311.2540) |
| 83 | Succinct structures | Compress data and still query it directly. | FM-index for genome search | Ferragina, Manzini 2000 |
| 84 | Tensor trains | Store huge grids as chained small tensors. | high-dimensional PDEs | Oseledets 2011 |
| 85 | Randomised SVD | Sketch a matrix, decompose the small sketch. | low-rank fits of big data | Halko, Martinsson, Tropp 2011 |

## Trust and testing

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 86 | Deterministic simulation | Replay any bug from one seed. | FoundationDB, TigerBeetle | [TigerBeetle VOPR docs](https://docs.tigerbeetle.com/about/vopr) |
| 87 | Coverage-guided fuzzing | Mutate inputs that reach new code. | AFL, libFuzzer | Zalewski 2013 |
| 88 | Property-based testing | State laws, generate thousands of cases. | QuickCheck, Hypothesis | Claessen, Hughes 2000 |
| 89 | Verified kernels | Prove the code matches its spec. | seL4 | Klein et al. 2009 |
| 90 | Folding proofs | Fold each step's proof into one. | Nova: incremental proofs without SNARKs | [Kothapalli, Setty, Tzialla, CRYPTO 2022](https://eprint.iacr.org/2021/370) |
| 91 | Homomorphic encryption | Compute on data while it stays encrypted. | private cloud computing | Gentry 2009 |
| 92 | Differential privacy | Add measured noise to protect each person. | census releases | Dwork et al. 2006 |
| 93 | Ownership types | Memory safety without a garbage collector. | Rust | Rust 1.0, 2015 |

## Engineering numerics

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 94 | Adjoint method | All gradients for one extra solve. | shape optimisation | Lions 1971; Jameson 1988 |
| 95 | Implicit differentiation | Differentiate the answer, skip the iterations. | 4x faster than unrolling a solver | Blondel et al., NeurIPS 2022 |
| 96 | Low-rank update | Patch a solved system for small changes. | Woodbury on 1,941 changed cells, residual 1.3e-12 (2D test) | Woodbury 1950; Buzbee et al. 1971 |
| 97 | Copy-and-patch | Build code by gluing precompiled snippets. | WebAssembly compiled 4.9 to 6.5x faster than Liftoff | Xu, Kjolstad, OOPSLA 2021 |
| 98 | Ball arithmetic | Carry every number with its error radius. | Arb library | Johansson 2017 |
| 99 | Subset simulation | Find rare failures through nested likely steps. | a 5e-8 failure chance from 15,487 runs (test) | Au, Beck 2001 |
| 100 | Multilevel Monte Carlo | Many cheap coarse runs, few fine ones. | uncertainty in PDE models | Giles 2008 |

## Problem solving and scientific reasoning

These entries adapt concepts from the cited authors; the rules are original operational summaries, not quotations. Apply each only under its stated or demonstrable conditions. For example, near-decomposability requires weak cross-coupling on the relevant timescale; diagonalization requires an admissible differing construction; delay reduction requires safe, useful feedback.

| # | Lever | Rule | Example | Source |
| --- | --- | --- | --- | --- |
| 101 | Backward reasoning | Start at the goal; derive its prerequisites. | derive required subgoals for a proof | [Pólya](https://press.princeton.edu/books/paperback/9780691164076/how-to-solve-it) |
| 102 | Constraint relaxation | Remove a constraint; solve; restore the constraint. | relax an integer program to bound its optimum | Pólya; mathematical optimization |
| 103 | Auxiliary problems | Solve a neighboring problem that unlocks yours. | prove a lemma before the main theorem | Pólya |
| 104 | Near-decomposability | Solve strongly coupled components separately when possible. | separate subsystems with weak cross-coupling | [Simon 1962](https://www.andrew.cmu.edu/course/15-440/assets/READINGS/simon-architecture-of-complexity-1962.pdf) |
| 105 | Satisficing | Stop searching when justified requirements are satisfied. | stop optimizing once measured constraints are met | [Simon](https://mitpress.mit.edu/9780262691918/the-sciences-of-the-artificial/) |
| 106 | Stable intermediate states | Build complexity through independently viable stages. | integrate a working slice before adding modules | Simon 1962 |
| 107 | Level switching | Change the level at which reasoning occurs. | replace special-case code with a schema | [Hofstadter](https://www.hachettebookgroup.com/titles/douglas-r-hofstadter/g%C3%B6del-escher-bach/9780465026562/) |
| 108 | Diagonalization | Construct a case outside an enumerated class. | flip the ith bit of the ith enumerated binary sequence | Cantor 1891 |
| 109 | Recursive self-application | Apply a mechanism to its own representation. | validate a schema using a compatible meta-schema | Hofstadter |
| 110 | Feedback redesign | Change the loop generating unwanted behavior. | remove incentive for a reinforcing failure loop | [Meadows](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/) |
| 111 | Information restructuring | Give decisions the information they currently lack. | show downstream queue lengths to upstream schedulers | Meadows |
| 112 | Delay reduction | Shorten feedback delays before strengthening intervention. | show test failures sooner rather than increasing retries | Meadows |
| 113 | Objective redesign | Correct the objective before optimizing its achievement. | measure resolution quality rather than tickets closed | Meadows |
| 114 | Discriminating experiments | Test where competing explanations predict different outcomes. | compare competing models on a separating intervention | [Popper](https://www.routledge.com/Logic-of-Scientific-Discovery/Popper/p/book/9780415278447) |
| 115 | Extreme-condition testing | Expose invalid assumptions through limiting cases. | test a queue with zero arrival rate | [Sterman](https://mitmgmtfaculty.mit.edu/jsterman/business-dynamics/) |
| 116 | Dimensional analysis | Reject impossible equations before computing anything. | reject adding seconds to meters | Sterman |
| 117 | Structural sensitivity | Change model assumptions, not merely parameter values. | compare different plausible feedback structures | [Sterman](https://www.mit.edu/~jsterman/All_Models_Are_Wrong_%28SDR%29.pdf) |
| 118 | Anomaly clustering | Find shared assumptions behind apparently unrelated failures. | group residuals by violated model assumption | [Kuhn](https://press.uchicago.edu/ucp/books/book/chicago/S/bo13179781.html) |
| 119 | Paradigm comparison | Reconsider the framework organizing the available evidence. | compare an alternative mechanism against the incumbent | Kuhn |
| 120 | Boundary expansion | Include omitted interactions that determine system behavior. | include downstream demand when modeling upstream inventory | Meadows; Sterman |

Use [adaptive-reasoning](../adaptive-reasoning/SKILL.md) to select a deeper method when a lever indicates a reasoning rather than computational obstacle.

## Adding levers

Add a new lever at the end with its rule (8 words or fewer), one example with a number when the source gives one, and the source. Delete a lever whose number fails a recheck.
