# Grammatical fingerprints and the cognitive root
<!-- lint-ignore-file -->

Contents:
- Grammatical fingerprints: what models over- and underuse, with measured rates
- The root: the four cognitive theories that explain why
- Homogenization: the fingerprint above the sentence
- What none of this proves

Read this when a section reads fluent but flat and the vocabulary is already
clean. The grammar is the layer underneath.

# Grammatical fingerprints

Vocabulary is the shallowest layer. It survives find-and-replace, which means
anyone can scrub it and the text still reads as machine output. The layer
underneath is grammar, and it is measured.

Reinhart, Brown, Markey, Laudenbach, Pantusen, Yurko and Weinberg at Carnegie
Mellon built two parallel corpora for this
([Do LLMs write like humans? Variation in grammatical and rhetorical
styles](https://arxiv.org/abs/2410.16107)). They took 12,000 human texts across
academic writing, news, fiction, podcast transcripts, blogs and screenplays,
split each into two 500-word chunks, gave six models the first chunk and asked
each to continue in the same style, then compared the machine continuation
against the real one. Roughly 33 million words. They then counted Douglas
Biber's 66 lexical, grammatical and rhetorical features in each.

The result that matters: a random forest using only these grammatical counts,
with no vocabulary at all, separated human from a specific model at 93 to 98
percent accuracy. Only 4.2 percent of model texts passed as human. Grammar is
the fingerprint.

### What models overuse, as a multiple of the human rate

Figures are GPT-4o and GPT-4o Mini against the human continuation, per 1,000
words.

- Present participial clauses, roughly 5x. "Leaning on his agility, he dances
  around the ring, evading the heavy blows." Two in one sentence.
- Past participial clauses, roughly 3x. "Built in a single week, the house
  would stand for fifty years."
- Present participial postnominal clauses, 2.4 to 2.9x. "The event causing this
  decline."
- Past participial postnominal clauses, 2.4 to 2.6x. "The solution produced by
  this process."
- "That" clauses in subject position, 2.6 to 3.3x.
- Nominalizations, roughly 2.1x. Nouns built out of verbs and adjectives:
  justification, development, robustness, implementation, utilization.
- Phrasal coordination, 1.4 to 1.9x. Pairs of nouns or adjectives joined by
  "and" inside a single clause.
- Attributive adjectives, 1.4 to 1.5x. Adjectives stacked in front of nouns.
- Gerunds, roughly 1.5x. Mean word length, 1.15x. Prepositional phrases, 1.2x.

Read together these describe one style: informationally dense, noun-heavy,
built out of stacked modifiers rather than clauses. Every action becomes a
noun, every noun collects adjectives in front of it, and every second sentence
grows a participial tail.

### What models underuse, which is the more useful half

- "Because", 0.19 to 0.20x. Models state five times fewer explicit causes than
  humans do. This is the single most damning number in the table for a teaching
  book, whose entire job is causes.
- The pro-verb "do", 0.25x. Synthetic negation ("no answer is good enough"),
  0.36 to 0.51x. Analytic negation, 0.61 to 0.73x.
- Amplifiers (absolutely, extremely), 0.46 to 0.63x. Emphatics (a lot, really,
  for sure), 0.68 to 0.75x. Hedges (at about, something like, almost), 0.50 to
  0.63x. Contractions, 0.60 to 0.63x. Discourse particles (sentence-initial
  well, now, anyway), 0.60x.
- Clausal coordination, 0.59 to 0.63x. Models do not join two full clauses with
  "and" or "but" the way people do, because they prefer to fold the second
  clause into a participle.
- First-person pronouns, 0.62 to 0.81x. Second-person, 0.52 to 0.63x.
  Existential "there", 0.59 to 0.71x. Adverbs, 0.82 to 0.86x. Demonstrative
  pronouns, 0.50 to 0.55x. "Wh-" relatives in object position, 0.13 to 0.20x.
- Agentless passives, 0.51 to 0.53x. Worth noting because it inverts the usual
  advice: GPT uses the passive at half the human rate, so hunting passives is
  not an AI test.

### Two findings that change how you use this

**Instruction tuning causes it, not pretraining.** Llama 3 base models use
these same features at 94 to 102 percent of the human rate. Essentially human.
Their instruction-tuned siblings jump to 224 to 261 percent on participial
clauses. The alignment step is what teaches the noun-heavy register, so the
style is a tuning artifact, not a property of machine writing, and it will
shift with the next tuning run.

**Size does not help.** GPT-4o and GPT-4o Mini differ barely at all. Llama 70B
and 8B differ barely at all. A better model does not write more like a person.

### Vocabulary, measured the same way

Same paper, comparing word rates against the human continuation: GPT-4o and
Mini use *camaraderie* at 162 to 171 times the human rate, *tapestry* at 147 to
155, *palpable* at 95 to 145, *intricate* at 119 to 129, *underscore* at 107,
*amidst* at 90 to 100, *solace* at 95, *cacophony* at 89, *fleeting* at 84 to
124, *unravel* at 83. The authors note most of these connote some complex
relation between things, and that together with *vibrant* and *solace* they
signal a preference for grandiose but hollow summative sentences.

The underrepresented list is more interesting. Models use obscenities more than
100 times less often than humans, and also underuse *i.e.*, *ok*, *obviously*,
*extremely*, *yep*, *anyways*, *y'all*, *blah*, *and/or*, *spokesman*,
*unhappy*, *horrible*. The pattern is register: models avoid the casual, the
blunt, the abbreviated, and the negative. In a book with a real author, those
are exactly the registers that prove a person wrote it.

# The root: why the fingerprint exists

The user-facing question is not which words to ban. It is why the pattern
exists at all, because that tells you what to put back.

Opara maps 31 stylometric features onto four cognitive theories in
[Distinguishing AI-Generated and Human-Written Text Through Psycholinguistic
Analysis](https://arxiv.org/abs/2505.01800). The argument is that human writing
carries the fingerprints of a mind under load, and machine writing does not,
because there is no load.

**Cognitive load.** Sweller's Cognitive Load Theory says working memory is
limited, so a writer holding idea generation, sentence construction and
argument organisation at once will show strain: pauses, simplifications,
dropped detail, stylistic fluctuation. Those irregularities are the residue of
thinking. Models generate fluent text without pausing or planning, so the
output is polished and consistent and missing that residue. This is exactly why
burstiness works as a signal. Human sentence length varies because human
attention varies.

**Metacognition and self-monitoring.** Flavell's account of reflecting on and
regulating your own thinking shows up in writing as revision: abrupt stylistic
changes, corrections, adjustments once the writer notices the reader will not
follow. Model refinements are statistical, not intentional. Hallucination is
the clearest evidence, since confident and wrong is what you get when nothing
is checking.

**Lexical access and retrieval.** Human word choice draws on semantics,
grammar, memory and personal experience at once, which produces occasional
retrieval failures, unintended repetition, and words that are odd but exactly
right. Models select on probability from training data. They can imitate
diversity but not the lived source of it.

**Discourse planning and cohesion.** Human writers build hierarchically, broad
idea down to sentence, and under load that plan visibly falters into abrupt
transitions. Models emulate coherence statistically, which looks structured up
front and produces contradictions and repetitiveness at length.

Two corroborating measurements. Herbold and colleagues found in
[a large-scale comparison of human and ChatGPT
essays](https://www.nature.com/articles/s41598-023-45644-9) that models use
more nominalizations and greater lexical diversity but fewer discourse markers
and fewer epistemic markers, with GPT-4 using significantly fewer discourse
markers than GPT-3. And in a parallel corpus of second-language learner essays,
the human essays contained four times more surface errors while the machine
essays were longer, denser, and had deeper parse trees. Fluency without
friction is the signature.

# Homogenization: the fingerprint above the sentence

The largest effect is not inside any one document. Doshi and Hauser gave 293
writers either no AI, one AI story idea, or five, then had 600 evaluators rate
the results
([Generative AI enhances individual creativity but reduces the collective
diversity of novel content](https://www.science.org/doi/10.1126/sciadv.adn5290),
Science Advances 2024). Individual stories got better: 8.1 percent more novel,
9 percent more useful, with the largest gains among the least creative writers.
Collectively the AI-assisted stories were 10.7 percent more similar to each
other.

Dell'Acqua and colleagues found the same shape among BCG consultants. Average
quality rose, the bottom half improved 43 percent and the top half 17 percent,
and the variability of ideas fell. The distribution compressed. A follow-up
analysis of 2,200 college admissions essays found each additional human essay
contributed more new ideas than each additional GPT-4 essay, and the gap widened
as more essays were added, surviving both prompt and temperature changes.

What this means for the book. The risk is not that a section reads as
machine-written. It is that it reads like every other explanation of that topic
in existence, because the model is trained to sit at the center of the
distribution. Explaining virtual memory the way virtual memory is usually
explained is the failure, even with perfect vocabulary. The author's own
angle, the specific book on the shelf, the mistake he actually made, are the
only defenses, and they are also what the book's rules already require.

# What none of this proves

Detection and drafting are different jobs and this whole section is built from
detection research, which is used here backwards. Three limits.

The features generalize badly. The same random forests that hit 93 to 98
percent on their own corpora dropped to 51 to 71 percent on arXiv abstracts
from a different generator. A signature learned on one register and one model
is not a universal test.

The signature is a moving target. Because instruction tuning creates it, it
moves whenever tuning changes, and the base models already sit inside the human
range.

The people wrongly caught are the ones who learned English formally. Seven
detectors over 91 TOEFL essays flagged more than half as AI, one flagged nearly
98 percent, while the same tools called over 90 percent of US eighth-grade
essays human. This author writes as a non-native speaker. Nothing in this
section is evidence about a person, only a checklist for a draft.

# The drop, and gaming the rhythm metric

One tell descends not from a training artifact but from craft advice that curdled
into a formula. The move is a short declarative sentence dropped after a long one
for percussive emphasis. Syntactically it is [parataxis](https://en.wikipedia.org/wiki/Parataxis).
In craft terms it is the beat, or the drop. In its degraded mass-market form it
is the thing LinkedIn critics named broetry.

It descends from [Gary Provost](https://en.wikipedia.org/wiki/Gary_Provost)'s
famous passage in *100 Ways to Improve Your Writing* ("This sentence has five
words. Here are five more words... I vary the sentence length, and I create
music"), which taught a generation of copywriters that rhythm is variance. Once
everyone learned the demonstration, the demonstration became the formula, and
the formula lost the thing it was demonstrating. Provost's point was that length
should track what the sentence is doing. The modern version drops a short
sentence wherever emphasis is wanted, whether the content earns it or not.
"Changing what it computed took days." and "That is the problem the
stored-program idea solves." are both that, manufactured weight, the same
false-drama family as negative parallelism, which invents a contrast nobody
needed.

Here is the part worth flagging against this repository's own tooling.
`lint.py` measures rhythm as sentence-length coefficient of variation, so this
move raises the score. A metric for burstiness, and the cheapest possible way to
inflate it is to write drumroll sentences. That is [Goodhart's law](https://en.wikipedia.org/wiki/Goodhart%27s_law)
running inside the linter: when a measure becomes a target, it stops being a good
measure.

The honest fix is not "no short sentences". A short sentence has to carry a fact
the long one could not hold, not a drumroll. The linter now has a check for it:
`empty_drops` flags a short declarative sentence, set after a long one, that
introduces no new content word over the sentence before it. That catches the
lexically empty case cleanly and with almost no false positives, since a pure
"That is what it does." recombines only words already present.

It cannot catch the harder case, where the short sentence smuggles in a new token
but still no new fact ("took days" after "was slow and error-prone"). That one is
semantic redundancy, and no regex sees it. It stays a by-hand check: for every
short sentence after a long one, name the new noun it adds. If you cannot, fold
it back in or cut it.
