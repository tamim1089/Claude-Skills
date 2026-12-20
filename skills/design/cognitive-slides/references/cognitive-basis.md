# Why these rules exist

Read this once before your first deck. It is the difference between following 300 rules
and understanding the six or seven facts that generate them — which matters because you
will hit cases the rules do not cover, and you need to be able to derive the answer.

## The load-bearing findings

**Working memory holds about four chunks, not seven.** Miller's 1956 "seven plus or
minus two" is the number everyone quotes; Cowan's 2001 reconsideration showed that when
you control for rehearsal and chunking, the real limit of the focus of attention averages
about four, with a normal range of three to five. Seven is what you get when people are
allowed to compress items into larger chunks first. This is why the layout budget in this
skill is four cognitive units per slide rather than seven — and why "chunk" is defined by
the learner's prior knowledge, not by your slide. A matrix with sixteen cells is one chunk
to someone who has seen matrices and sixteen to someone who has not.

**Split attention is the main tax on technical slides.** Cognitive load theory splits load
into intrinsic (the material's own difficulty), extraneous (the presentation's fault), and
germane (the useful work of schema building). Extraneous load is the only kind you control
at design time. The largest source of it in slides is making the eye shuttle between a
label and the thing it labels, or between a diagram and a paragraph elsewhere. Every
adjacency rule in this skill is that one finding.

**Duplicated channels hurt rather than help.** The redundancy effect: presenting the same
content simultaneously as on-screen text and spoken narration is worse than either alone,
because the learner spends capacity reconciling the two streams. This is the research
basis for "never read your slides" and for banning text that mirrors your speech.

**Sentence headlines beat topic phrases, measurably.** Alley's assertion-evidence structure
replaces a topic-phrase headline and a bullet list with a single sentence stating the
slide's claim, supported by visual evidence. Garner and Alley (2013) put 110 engineering
students through the same spoken talk with two different slide sets; the assertion-evidence
group showed better comprehension, fewer misconceptions, lower perceived cognitive load,
and stronger delayed recall. It also improves what the *presenter* understands, because
you cannot write a claim headline for a slide whose point you have not worked out. This is
the single highest-leverage rule in the whole set.

**Spatial memory is ancient and free.** The method of loci works because location is
encoded almost involuntarily. Consequences for slides: keep recurring elements in fixed
screen positions across a deck, map real spatial relationships onto real screen distances,
and let a diagram's layout carry structure that would otherwise need words.

**Retrieval beats review.** The forgetting curve is steep and immediate. A slide the
learner reads decays; a question they answer does not. This is why blank recovery slides
and checkpoint slides are in the kit — they are not filler, they are the part that sticks.

## The seven patterns behind the 300 rules

Every rule in `rules.md` is one of these seven ideas applied to a different surface.

1. **One claim per canvas.** A slide is a claim plus its evidence. If you cannot state the
   claim in a sentence, the slide has no point and should be cut or split.
2. **Adjacency.** Anything that must be understood together must be seen together, in one
   fixation if possible. Labels touch their targets, annotations sit on the line they
   annotate, definitions sit under their equation.
3. **One critical path.** Exactly one thing per slide is marked as active — one accent
   colour, one highlighted cell, one bold pointer. A second highlight means neither is one.
4. **Subtract until it breaks.** Every element must earn its ink by doing work. Delete
   anything decorative, then check whether comprehension dropped; usually it did not.
5. **Ground abstraction in execution.** Formula next to the code line that computes it,
   complexity next to the loop that costs it, protocol next to the bytes on the wire.
6. **Pace for recovery.** Consolidation happens in the gaps. Build the gaps in deliberately
   rather than filling every second.
7. **Speak with conviction, write with compression.** The slide carries the skeleton; the
   voice carries the elaboration. Neither repeats the other.

## Where the rules are wrong, and when to break them

A rule set that admits nothing is a rule set you will quietly abandon the first time it
misfires. These are the honest edges.

**Extreme minimalism is not unambiguously supported.** Tufte's data-ink ratio is a good
default and a bad absolute. Bateman et al. (CHI 2010) compared Nigel Holmes' heavily
embellished charts against plain versions: interpretation accuracy was no worse, and recall
after two to three weeks was significantly better. The study has been criticised — Few
argued the "plain" charts were poorly made and not really Tufte-compliant — so treat this
as a caution rather than a licence. The workable position: delete ink that encodes nothing,
but keep ink that aids reading (axis labels, direct labels, generous type). Erasing the
baseline of a bar chart is minimalism as an aesthetic, not as a cognitive aid.

**Guidance that helps novices hurts experts.** The expertise reversal effect: worked
examples, integrated labels, and dual-channel explanation all beat unguided problem-solving
for beginners, and the advantage shrinks and then inverts as the learner builds schemas.
For an audience that already knows the domain, the redundant scaffolding this skill
prescribes becomes extraneous load. Practically: for a Phase-0 audience, follow the rules
as written; for a senior audience, cut the step-by-step traces and hand them the problem.

**24pt body text is a lecture-room rule.** It comes from legibility at the back wall, and
it is right for projection. A deck built to be read alone at a laptop — which is what most
course decks actually become — cannot carry a real explanation at 24pt without ballooning
to triple the slide count. Decide which artefact you are making. If it is a handout deck,
drop to a 17pt floor and run the auditor with `--handout`. What you must not do is build a
projection deck at 12pt and hope.

**"Maximum seven words per headline" fights the assertion rule.** A claim usually needs a
subject and a verb, and seven words is often not enough ("The chain rule is
backpropagation" is five; "Rows meet columns, one dot product per cell" is eight). The kit
warns above nine words and hard-caps at two lines. If you want the stricter reading, set
`headMaxWords: 7` when you construct the deck.

**Two font families is the floor, not one.** The rule against mixing families is aimed at
decorative mismatch. Code and symbols need a monospace face for functional reasons —
alignment, character disambiguation, matching the editor the student will use. One sans
for prose plus one mono for code is two families doing two jobs, and that is correct.

## Sources worth reading if you want the primary material

- Garner & Alley, *How the design of presentation slides affects audience comprehension*,
  Int. J. Engineering Education 29(6), 2013 — the assertion-evidence experiment.
- Cowan, *The magical number 4 in short-term memory*, Behavioral and Brain Sciences 24(1),
  2001 — the capacity revision.
- Sweller, Ayres, Kalyuga & Chandler on the expertise reversal effect, 2003.
- Bateman et al., *Useful Junk?*, ACM CHI 2010 — the chartjunk counter-evidence.
- Tufte, *The Visual Display of Quantitative Information* — data-ink, still the baseline.
