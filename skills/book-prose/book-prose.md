<!-- lint-ignore-file -->
---
name: book-prose
description: Write, edit, and compress prose for the beginners' teaching book in this repository, and strip AI writing tells from any draft. Use this skill whenever writing or revising a chapter section, whenever a draft reads generic, templated, corporate, or AI-generated, whenever a text needs to be shortened without losing information, and whenever the user mentions the book, a section, a chapter, the writing rules, the figure rules, slop, or asks for a draft to be tightened, humanized, or cut down. Use it even when the user does not name it, since almost any writing task in this repository is covered by it.
---

# Book prose

This repository is a hand-built teaching book for absolute beginners. The
author cares about it intensely and previous models wasted hours by not reading
the rules first. This skill exists so that does not happen again.

Two jobs, and they use the same underlying idea. Writing a section well, and
cutting a section down. Both come from one observation: good teaching prose is
dense with things a model does not naturally produce, and thin on things a
model produces by default. The work is adding the first and removing the
second.

## Start here

Read these in full before writing or editing any content. Skipping them gets
the voice, the teaching order, and the figures wrong every single time.

1. `planning/16-content-authoring-contract.md`, the hard rules and the exact
   mistakes not to repeat
2. `planning/15-teaching-beginners-from-zero.md`, build the model before the
   machinery
3. `planning/13-writing-and-figure-rules.md` and `writing-approach.md`
4. `planning/00-mission.md`, `planning/01-learning-philosophy.md`

## The eight mistakes that must never happen again

1. **Never name a thing and jump to a command.** Anchor in something the reader
   already knows, show a picture, explain what the thing is and why it exists,
   and only then a command that CONFIRMS the idea. A beginner shown `lscpu`
   before being told what a CPU is has learned nothing.
2. **Figures come from the author's own books in `~/books/downloaded_books`,
   credited under the figure.** Extract with `tools/figures/`, look at the
   candidates, pick the clean beginner-appropriate one, add a credit line
   ("Adapted from <Author>, <Title>, <year>, Fig <n>."). Do not grab images off
   the open web when a book on the shelf covers it.
3. **Never trace, vectorize, or filter a figure into a fake redraw.** Real book
   figure with credit, or a deliberately drawn original. Nothing mechanical.
4. **Human and grounded, not dry textbook prose and not performative.** Poetic
   or dramatic openers are banned outright. Start every section plainly, with a
   concrete fact, a concrete situation, or a short piece of true history.
5. **Weave in real history, real names, real scenarios, casually.** Thompson
   and Ritchie at Bell Labs, 1969. Von Neumann's 1945 EDVAC report. Names and
   dates correct, offhand and woven in, never boxed off.
6. **Go deep and cover everything, with many diagrams.** A section is a few
   thousand words. Four diagrams is the floor, not the goal.
7. **Link every reference.** Every real person, paper, book, blog, or doc
   becomes a hyperlink to a URL verified with curl. Never invent one. Figure
   credit lines link the title too. Prefer the primary source, fall back to
   Wikipedia.
8. **No em dashes, no semicolons, no filler.** Define terms at first use. Never
   announce that you are about to explain. `scripts/lint.py` catches the
   mechanical half of this.

## The hard rule for shortening

Never add words to shorten a document. No prepended summaries, no overview
sections, no summary line on top. If total word count goes UP, the task
failed.

This has to be a hard rule rather than a judgment call for a specific reason.
Preference models reward length, so the pull toward padding is a trained
reflex with a measurable gradient behind it. Left to its own judgment a model
will make a document longer while sincerely believing it improved it. See
"Why models write this way" below for the mechanism.

## Workflow

### Writing a section

Three stages per section, kept in each chapter's `plan/` directory. Plan first,
write second, verify third. Never jump straight to prose.

1. **Resources.** Find the figures in the author's books. Find the real history,
   with names and dates. Verify every link with curl.
2. **Skeleton.** A beat sheet: what the reader knows at the start of each beat,
   what they know at the end, and which anchor carries them across. Read
   Part 2, "The writing approach", before this step, since the teaching order
   is decided here and is expensive to fix later.
3. **Write.** Then verify with the checklist below.

### Verifying a draft

Save the linter from Appendix A to `scripts/lint.py` once, then:

```bash
python3 scripts/lint.py book/content/<field>/<chapter>.md
```

The script measures what can be measured and explains each finding. See
"AI writing tells and the word list" below for anything it flags that you want
to argue with, since a threshold is a prompt to look, not proof the text is
wrong.

Then check by hand the three things a script cannot see:

- Every named person, paper, and figure verified with curl. A taxonomy of 100
  fabricated citations found in NeurIPS 2025 submissions classified 66 percent
  as total fabrication, and every single one had compound failure modes making
  the reference look verifiable. This is the highest-yield check available.
- At least one specific the author owns and a model could not invent. A page
  number, a date, a measured value, a mistake he actually made.
- The section builds the model before the machinery.

Finally, build and look at it:

```bash
python3 tools/build_book.py
```

Serve `index.html` and open it in a real browser before claiming a change
works.

### Shortening a section

Follow the procedure in "Compression procedure" below. The short version: classify blocks by information type, find the epitome (the single
principle whose elaborations generate the rest), delete everything that
principle now lets the reader re-derive, then chunk and label what survives.

## The two checks that matter most

If there is time for nothing else, do these.

**Count "because".** Models use it at one fifth the human rate. This is the
most damning number in the corpus data for a teaching book, whose entire job is
causes. A section with almost no explicit causes has named almost no causes,
however fluent it reads.

**Find every sentence ending in a comma plus an "-ing" word.** Measured at
roughly five times the human rate, and it is the strongest single grammatical
tell. For each one, ask what the tail does. If it states a consequence, make it
its own sentence with a cause. If it states significance, delete it. If it
states a simultaneous action, keep it, and check there is only one.

Both are in the linter. Both are worth doing by eye anyway, because fixing them
properly means rewriting the thought, not the sentence.

## Why any of this works

The rules are not taste. Each answers a specific mechanism in how models are
trained, and knowing which one lets you judge when a rule does not apply.

| Mechanism | What it produces | The rule that answers it |
| --- | --- | --- |
| Typicality bias in preference data | The standard explanation of the topic, the one already in fifty textbooks | Real history, the author's own angle, the book on the shelf |
| Instruction tuning | Noun-heavy participial register | Un-nominalize, name causes with "because" |
| Length and format bias in reward models | Padding, bulleting, bolding, summaries | Never add words to shorten |
| Maximisation during decoding | Flat rhythm, no surprise | Vary sentence length, prefer the specific |

Three of the four pull toward the centre of the distribution, and the fourth
says good writing lives off the centre. Everything here is a way of pushing
back on purpose.

Two facts that should govern how hard you apply any of it. The style is a
tuning artifact with a shelf life, since base models sit inside the human range
and only instruction-tuned ones diverge. And word lists punish non-native
writers hardest: seven detectors over 91 TOEFL essays flagged more than half as
AI, one flagged nearly 98 percent, while the same tools called over 90 percent
of US eighth-grade essays human. The author writes as a non-native speaker.
Nothing here is evidence about a person, only a checklist for a draft.

## Failure modes

- **Adding a summary to shorten something.** Length went up. Start over.
- **Scrubbing tells mechanically until the prose is clean and empty.** The tells
  are symptoms of a missing specific. Removing the symptom without supplying
  the specific makes the draft worse than it was.
- **Cutting the author's admitted confusion or first-person presence because it
  looked like editorializing.** Wikipedia bans editorializing because it is an
  encyclopedia with no author. This book has one.
- **Deleting concrete examples and keeping abstractions.** That cuts the anchor
  and keeps the vapor. Invert.
- **Uniform trimming of every sentence.** Produces terse mush. Delete whole
  redundant blocks instead.
- **Treating a linter finding as a verdict.** Density is the signal. One hit is
  noise, eight in a paragraph is a diagnosis.
- **Asking the user which sections to cut.** Decide, then show the diff.

## What is below

Everything above is the working procedure and is enough for most sections. The
rest of this file is reference, read on demand rather than up front.

- **Part 2, The writing approach.** The thirteen principles that generate the
  book's voice and teaching order. Read before drafting.
- **Part 3, AI writing tells and the word list.** Fifteen tell clusters plus
  about 1,030 words and phrases in four tiers. Read when the linter flags
  something you want to argue with.
- **Part 4, Grammatical fingerprints and the cognitive root.** The measured
  over- and underuse rates, the four cognitive theories underneath them, and
  the homogenization result. Read when a section is fluent but flat.
- **Part 5, Why models write this way.** The four training mechanisms, plus a
  first-person account from the model of what it can and cannot supply. Read
  when a rule seems arbitrary.
- **Part 6, Compression procedure.** Read before cutting anything.
- **Appendix A, the linter.** The full source of `scripts/lint.py`.

## The bar

Before handing anything back: would the author be proud of it, or would they
have to yell to get the same things fixed again? If the second, you are not
done.

---

# Part 2. The writing approach

The eighty principles behind the NLSE report, compressed to the thirteen rules
that generate them. Read this before drafting any section.

generate them. Each cluster names the principle and the operations it licenses.

**Start from what the reader already owns.** The reader knows high school math
and physics and nothing more. Every idea is tied to something familiar before
an unfamiliar symbol is allowed on the page. Concrete before symbolic, always:
a derivative is the speed of a thrown ball before it is a notation, an integral
is buckets of area. Give real numbers and ranges so the reader can picture the
situation. Return to the physical picture no matter how mathematical the
passage gets, because that picture is the handle by which the reader carries
the abstraction.

**Meaning before machinery.** Fixed order for every idea: analogy, plain
description, worked example, picture, and only last the formal expression.
Keeping the order constant teaches the reader how to learn from the document,
not just what it says. Every term in an equation gets an ordinary-language name
set beside its technical one. Motivate a tool by showing the problem that makes
it necessary before applying it. Show the behavior before attaching the name to
it, because a name given first is just a word.

**Show the result being built, never handed over finished.** Anything that
could be asserted on faith is worked out in front of the reader. Do derivations
completely, step by visible step, with no "it can be shown". A skipped step is
where the reader loses the thread. Let hard facts fall out of the calculation
rather than being announced for memorization. Teach the hardest results twice,
once by intuition and once by mechanism, because neither alone is enough.

**Keep the reader oriented.** Draw the map of where the topic sits before the
detail, then narrow in motivated stages with no sudden drops. Summarize the
whole before dissecting the parts, so the reader always knows which larger
thing a detail belongs to. Tie every new section back to what came before and
to the larger goal. Say which facts are load bearing and which are context.
Keep the structure visible through honest headings.

**Order by dependency, one new idea at a time.** Nothing is used before it is
established, and everything established is later used. Where two new ideas
could arrive together, separate them. Let difficulty rise gradually so
confidence is built before it is tested. Choose the smallest example that still
shows the mechanism. Repeat the core ideas where they are needed rather than
assuming they are remembered.

**Plain voice, no performance.** No em dashes, no semicolons, no filler. No
"let us now explore". No grand openers or importance claims. No rhetorical
questions whose answers are not the next thing given. Short plain words beat
long impressive ones unless the technical term is the actual name of the thing.
Every sentence must add a fact, build an intuition, or connect two ideas.
Active and direct phrasing. Replace vague quantifiers with the actual amount,
because a vague quantifier is usually a place the thinking was not finished.
Transitions state why the next idea follows.

**Be honestly present.** The voice is a real person learning as he writes, and
it does not hide that. Admit surprise and confusion. State caveats plainly.
Report results at exactly the strength the evidence supports. Turn mistakes
into lessons, including the boundary artifact and the run that had to be
lengthened. Show the reasoning that failed and was replaced, because a wrong
turn corrected teaches judgment that a polished answer cannot. Do not hide the
ordinary labor of compiling, running, plotting, and checking. Choose honesty
over polish when they conflict.

**History as cause and effect.** Not a list of names dropped in to look
learned. A chain where each event creates the conditions for the next. History
earns its place by explaining a present result, as the reflectionless well
turning out to be the sech soliton is what makes the trapping result
understandable. History that is only ornament gets cut.

**Evidence sits beside the claim.** Every figure is authentic and placed at the
exact moment the argument needs it. Every sourced claim carries its footnote on
the page where the claim is made, not filed at the back. Sources are real,
reachable, and where possible free. Cite to let the reader verify and go
deeper, but still explain the idea rather than pointing at a reference and
moving on.

**Terms and notation, once and consistently.** Define every term in plain
language at first use. The same symbol means the same thing throughout. The
same quantity keeps its name from first mention to last, with no synonyms
swapped in for variety. Say briefly why a notation was chosen, so it does not
look arbitrary.

**Control the pace.** Short sentences for hard ideas, longer ones for
connective passages, so the moments of greatest difficulty are the moments of
greatest plainness. After a dense derivation, pause and restate in plain words
what was shown and why it mattered. Give the qualitative shape of a result
before its exact numbers, because the shape is what the reader remembers and
the numbers hang on it. End each major part by naming what the reader now knows
that they did not before. For each major idea, decide in advance the one plain
sentence worth keeping, and shape the passage toward delivering it.

**Separate what was done from what was concluded.** Keep the raw observation
distinct from the interpretation placed on it, so the reader can agree with the
data even where they question the reading. Openly separate genuine effects from
numerical artifacts, as with the widening counting band that inflates one
corner of the trapped fraction map. Teaching the reader to ask which part of a
result is real is among the most valuable habits to pass on.

**Design for rereading.** Each section makes sense alone as far as possible,
restating what it needs from earlier, because readers dip in and out.

**The single standard.** The test behind every decision: could the reader
rebuild the idea without the document in front of them. Not that they finish
holding conclusions, but that they finish holding the means to reach them.
Write for the reader's capability, not the writer's image. Treat the reader as
a future colleague, smart but new, which means explaining fully without talking
down and never padding.


---

# Part 3. AI writing tells and the word list

Contents:
- Surface tells, fifteen clusters, with the scope note that governs all of them
- The word list, about 1,030 entries in four tiers

Read this before a final pass on any section. The linter in Appendix A
automates the mechanical parts. This part explains what each hit means and when
to keep it.

## AI writing tells

From the Wikipedia community field guide
[Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing),
written to detect undisclosed AI text. Two warnings before using it.

It is descriptive, not prescriptive. These are observations about what appears
disproportionately in raw model output, not banned words. Density is the
signal. One "crucial" is nothing. Six tells in a paragraph is the tell.

It is a detection checklist, not a style guide. Mechanically stripping every
triplet and every confident claim sands off the parts of a draft that had a
pulse and leaves prose that reads clean and says nothing. Fix the underlying
cause instead: restore the specific fact, name the real source, cut the hollow
significance. Judgment beats find and replace.

Scope for this book: the tells below govern prose mechanics. They do not
override the book's deliberate authorial presence. Wikipedia bans editorializing
because it is an encyclopedia with no author. This book has one, who says when
he was confused and when a result surprised him. That is first-person honesty
about the work, not inflated significance about the subject, and the two are
easy to confuse when running this list.

#### Inflated significance

Reminders that the subject matters, contributes to a broader movement, or marks
a turning point. Watch for: pivotal moment, marking a shift, evolving
landscape, indelible mark, setting the stage for, deeply rooted, focal point,
key turning point, stands as a testament, plays a vital role, continues to
captivate. Promotional warmth about heritage or culture that reads like travel
copy. This is the one that collides hardest with the book's history rule.
Thompson and Ritchie at Bell Labs in 1969 is a fact with a date. "Their work
would go on to shape the entire landscape of modern computing" is the tell.
Keep the first, cut the second.

#### Superficial analysis by trailing participle

An "-ing" clause bolted to the end of a sentence that comments on the
significance, recognition, or impact of what was just said. "...cementing its
legacy", "...highlighting the importance of", "...reflecting a broader trend",
"...underscoring the need for". These introduce opinion the sentence did not
earn. Retrieval-augmented models make it worse by attaching the opinion to a
named person regardless of whether that person said anything close.

#### Vague attribution and weasel wording

"Studies show", "observers have noted", "some critics argue", "has been
described as", "industry reports suggest". Also overgeneralising one source
into a whole group. Name the person and link the source, or delete the claim.
This is already covered by the book's rule that every reference becomes a
verified hyperlink.

#### Negative parallelism

"Not only X but also Y". "It is not X, it is Y". "No X, no Y, just Z". Also the
reversed form. It can run across two sentences, not just one. The construction
manufactures depth by denying something nobody claimed. This one is worth
grepping for specifically, since models produce it back to back.

#### Rule of three

Defaulting to triplets whenever a list is needed: three adjectives, three short
phrases, three clauses. "Innovative, transformative, and groundbreaking." Real
content sometimes has two items and sometimes has five. Let the content decide
the count.

#### False range

"From X to Y" where there is no actual spectrum, only two loosely related items
dressed up to sound comprehensive. "A range of meats from beef to chicken" is
not a range.

#### Compulsive summary and the challenges coda

"In summary", "Overall", "In conclusion", restating a passage too short to need
it. Also the outline-shaped ending that opens with "Despite" and closes on an
upbeat note about future prospects. The book's rule is to end a section by
naming what the reader now knows, which is a different move and is done in
plain sentences without the label.

#### Editorial disclaimers

"It is important to note", "It is worth remembering", "No discussion would be
complete without". Models tack these on around safety, legality, and anything
that feels risky. State the caveat as a fact or drop it.

#### Overused transitions

Moreover, furthermore, additionally, in addition. Stilted and formulaic when
stacked. The book's own rule already requires transitions to state why the next
idea follows.

#### Hedges and vague quantifiers

Might, could, perhaps, generally, somewhat, often, in many cases, arguably.
Already banned by the book's rule to give the actual amount.

#### AI vocabulary

Delve, tapestry, testament, underscore, pivotal, intricate, comprehensive,
multifaceted, nuanced, embark, realm, crucial, foster, leverage, landscape,
enhance, seamless, rich, robust, vibrant, game changer, cutting-edge,
fast-paced, navigate the complexities, at the forefront, gateway to. None are
forbidden words. A cluster of them is the diagnosis.

#### Avoided copulatives

Replacing a plain "X is Y" with a convoluted construction that says the same
thing at more length. Say what the thing is.

#### Generic and question-based openings

"Have you ever wondered", "What is the significance of", problem-then-solution
scaffolding. Already covered by the ban on poetic openers, and by the rule to
open with a concrete fact, a concrete situation, or a piece of true history.

#### Formatting tells

Em dashes standing in for commas, parentheses, or colons. Boldface sprinkled on
key terms as if everything were a textbook. Title Case In Section Headings.
Everything forced into bullets or a numbered list. Curly quotes and
apostrophes. Emoji in headings or list items. The Oxford comma, which is a weak
signal on its own. American spellings when the document is not American.
Excessive or fabricated citations and links that do not resolve.

#### Leaked machinery

Unedited phrasal templates and fill-in-the-blank placeholders. Knowledge-cutoff
disclaimers such as "as of my last update". Refusal language. Chat sycophancy
such as "Great question" surviving into the document. Any of these means the
draft was pasted, not written.

## The word list

A researched list of about 1,000 words and phrases that appear far more often
in model output than in human writing. Read the tiering before using any of it.

#### How this list is meant to be used

The largest tier is measured. Kobak, Gonzalez-Marquez, Horvat and Lause
analysed 14 million PubMed abstracts and found 900 words whose 2024 frequency
exceeded what pre-2023 trends predicted, then hand-annotated each one as
content or style. The style words are reproduced below. The paper is
[Delving into LLM-assisted writing in biomedical publications through excess
vocabulary](https://www.science.org/doi/full/10.1126/sciadv.adt3813), Science
Advances 2025, and the annotated list is at
[berenslab/llm-excess-vocab](https://github.com/berenslab/llm-excess-vocab).
For scale, "delves" ran at roughly 28 times its expected 2024 frequency,
"underscores" about 14 times, "showcasing" about 11 times. A separate count of
AI conference peer reviews put "meticulous" at 34.7 times.

The rest is unmeasured. It comes from
[Wikipedia's Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing),
the ETBI library guide that reproduces it under CC BY-SA, and the
[isitslop word list](https://isitslop.io/ai-words-and-phrases/). Nobody has
counted these. They are collected observation.

Three facts that should govern how hard you apply this.

**A word is a hint, never a verdict.** These are ordinary English words, most
of them common in academic and professional writing long before 2022. Density
carries the signal. One "crucial" is nothing. Fifteen tells in four paragraphs
is the diagnosis.

**The list has a shelf life.** The vocabulary turns over with each model
generation. Wikipedia's editors split it into eras: delve, tapestry, testament,
meticulous and intricate for 2023 and early 2024, then align with, fostering
and showcasing, and by mid-2025 mainly emphasizing, enhance, highlighting and
showcasing. Delve dropped off sharply during 2025. Grok has its own taste, for
causal, empirical and correlate.

**The list punishes non-native writers.** Stanford ran seven detectors over 91
TOEFL essays by non-native English speakers and more than half came back
labelled AI, one flagged nearly 98 percent, while the same tools correctly
called over 90 percent of US eighth-grade essays human. Formal English
instruction teaches exactly this vocabulary. The author of this book writes as
a non-native speaker on purpose. Never treat a hit as evidence about a person.

**Do not find-and-replace.** Swapping "delve" for "explore" changes nothing,
because a suspect word does not make its synonym suspect. Fix the cause:
restore the specific fact, name the real source, cut the hollow significance.
A draft scrubbed of every tell reads clean and says nothing, which is worse
than the draft you started with.


#### Tier 1: rewrite on sight (334)

Collected by the field guides, not measured. These are the decorative
register: words that sound like knowing something without saying anything
checkable. In a book about how computers actually work, almost none of these
should survive. If one does, it is because it is the precise technical name of
the thing, which is the only exemption.

accelerant, actionable, actors, actually, acute, advanced, agile, amplify,
anchor, angles, arc, arena, arresting, aspects, astonishing, backbone,
barriers, battle tested, bedrock, bellwether, bespoke, best in class, blend,
blueprint, boast, boasts, bottlenecks, braid, brand, breathtaking, bridge,
budding, buttress, captivate, captivates, captivating, careful, catalyst,
cement, central, clean, coarse grained, conduit, confront, conjure, connote,
conscious, consequences, consequential, constituencies, contain, contend,
contested, contextualize, continuum, core, cornerstone, cover, crisp, cross
functional, crystallize, curated, cutting edge, data driven, daunting, deep
rooted, deep seated, deliberate, delicate, deliverable, demystify, denote,
dimensions, dissect, distill, dizzying, dominant, driver, durable, dynamic,
echo, ecosystem, ecosystems, elegant, embark, embarking, embarks, embody,
emergent, empower, empowering, enabler, end to end, engaging, enriching,
entrench, entrenched, entwine, epitomize, essential, established, ever
evolving, evoke, examine, excavate, exemplify, extraordinary, facets, fallout,
far reaching, fast moving, fine grained, fit for purpose, fledgling, fluid,
forefront, foreground, foster, frame, framework, fraught, friction, frontier,
fulfilling, full stack, fundamental, fuse, future proof, game changer, game
changing, garner, garners, gateway, gnarly, graceful, gradations, granular,
grapple, gripping, ground, hallmark, harbor, high impact, holistic, horizons,
house, hurdles, illuminate, immersive, implications, indispensable, insight
driven, inspiring, instrumental, integral, intentional, interrogate,
intertwine, interweave, invoke, journey, key, knit, knotty, landmark, layer,
layered, lean, learnings, lens, lessons, leverage, leveraged, lifeblood,
lightweight, linchpin, longstanding, low hanging, magnify, marry, matters,
mature, maximize, merge, messaging, messy, milestone, mindful, mine, mirror,
mission critical, momentous, monumental, myriad, narrative, nascent, navigate,
navigating, neat, nest, next generation, nimble, obstacles, omnipresent,
opportunities, optimize, pain points, paradigm, paradigm shift, parallel,
paramount, participants, pathway, perennial, perspective, pervasive, players,
plethora, position, positioning, possibilities, prevailing, prism, probe,
profound, prospects, purpose built, ramifications, rapidly changing, realm of
possibility, reckon, reinforce, repercussions, resemble, resilient, resonate,
resonates, resonating, revelations, revolutionary, rewarding, rich, riveting,
roadblocks, roadmap, robust, rock solid, root, scaffold, scalable, seminal,
shades, shed light, showcase, signal, signify, simplify, situate,
sophisticated, space, span, spectrum, sphere, spotlight, springboard,
staggering, stakeholders, stark, state of the art, stitch, storytelling,
straddle, strengths, striking, sturdy, subtleties, summon, supercharge,
surface, sweeping, synergies, synergy, tackle, tailor made, takeaways,
tapestry, tensions, testament, textured, thorny, thoughtful, thread, tidy,
time tested, timeless, timely, touchstone, tradeoffs, trailblazing,
trajectory, transformational, tried and true, turbocharge, turnkey, typify,
ubiquitous, uncover, undergird, underpin, unearth, unleash, unleashing,
unlock, unlocks, unpack, unprecedented, uplift, uplifting, urgent, value add,
value added, vantage, vehicle, vexed, vibrant, viewpoint, vital, vivid,
watershed, weaknesses, weave, wide ranging, world class, wrestle

"Matters" and "actually" earn their own note. Both are load-bearing in real
prose and both are tics when they are not. "Why this matters" as a heading or
a paragraph opener is the model telling the reader what to think instead of
showing them. "Actually" is the model manufacturing a correction to a
misconception the reader never held, which is negative parallelism wearing one
word. Keep either only where something genuinely was otherwise, as in a
measured result that contradicts the obvious guess.

#### Tier 2: measured excess, rewrite unless technical (342)

Every word here is in the PubMed style set with a measured post-2022 spike.
Rewrite by default. Keep only where the word is the actual technical term, for
example a paper that genuinely does align two signals, or a cache that
genuinely does hold a value.

accentuates, achieving, acknowledges, acknowledging, adept, adhered, adhering,
advancement, advancements, advancing, advocates, advocating, affirming,
afflicted, aiding, aims, akin, align, aligning, aligns, announced, apologizes,
assessments, attains, attributed, augmenting, avenue, avenues, background,
bolster, bolstered, bolstering, broader, burgeoning, capabilities,
capitalizing, categorized, categorizes, categorizing, challenge, closures,
combating, commendable, compelling, complexities, complicates, complicating,
comprehend, comprehending, comprehensive, comprising, consequently,
consolidates, contributing, correlating, crafted, crafting, crucial,
culminating, customizing, declare, declared, deductively, deeper, delineates,
delve, delved, delves, delving, demonstrating, dependability, dependable,
detailing, detrimentally, diminishes, diminishing, discern, discerned,
discernible, discerning, displaying, disrupts, distinctions, distinctive,
diverse, easing, efficacy, elevate, elevated, elevates, elevating, elucidate,
elucidates, elucidating, embracing, emerged, emerges, emphasises, emphasising,
emphasize, emphasizes, emphasizing, empowers, emulating, emulation, enabling,
encapsulates, encompass, encompassed, encompasses, encompassing, endangering,
endeavors, endeavours, enduring, enhance, enhanced, enhancements, enhances,
enhancing, ensuring, equipping, escalating, essentials, evaluates, evolving,
exacerbating, exceeding, excels, exceptional, exceptionally, exerting,
exhibit, exhibited, exhibiting, exhibits, expedite, expediting, exploration,
faces, facilitated, facilitates, facilitating, featuring, fight, focusing,
formidable, fostering, fosters, foundational, furnish, garnered, garnering,
gauged, grappling, groundbreaking, groundwork, hardest, harness, harnesses,
harnessing, heighten, heightened, heterogenous, highlight, highlighting,
highlights, hinder, hinges, hinting, illuminates, illuminating, imbalances,
impactful, impacting, impede, impeding, imperative, impressive, inadequately,
inaugural, incorporates, incorporating, indicating, influencing, innovative,
inquiries, insights, integrates, integrating, interconnectedness, interplay,
intricacies, intricate, intricately, introduces, invaluable, involving,
juxtaposed, landscape, leading, leverages, leveraging, lies, maintaining,
merges, methodologies, meticulous, meticulously, minimizing, mirroring,
modulating, multifaceted, necessitate, necessitates, necessitating, necessity,
notable, noteworthy, nuanced, nuances, offering, optimizing, orchestrating,
originality, outlines, overlook, overlooking, overwhelmed, paving, pinpoint,
pinpointed, pinpointing, pioneering, pioneers, pivotal, poised, pose, posed,
poses, posing, postponed, preserving, pressing, prioritize, prioritizes,
prioritizing, prominence, promise, promising, prompting, pronounced,
propelling, realizes, realm, realms, recognizing, refine, refines, refining,
reframing, reliance, remarkable, remotely, renowned, resulting, resuming,
rethink, revealing, revolutionize, revolutionizing, revolves, scrutinize,
scrutinized, scrutinizing, seamless, seamlessly, seeks, serves, serving,
shaping, shedding, showcased, showcases, showcasing, signifying, solidify,
spanned, spanning, spurred, standardizing, stands, statement, stemming,
strategically, streamline, streamlined, streamlines, streamlining, struggle,
substantiated, substantiates, surged, surmount, surpass, surpassed, surpasses,
surpassing, swift, swiftly, synthesizes, thorough, transformative, uncharted,
uncovering, underexplored, underscore, underscored, underscores, underscoring,
understanding, unexplored, unlocking, unparalleled, unraveling, unveil,
unveiled, unveiling, unveils, uphold, upholding, urging, utilized, utilizes,
utilizing, valuable, varying, verifies, versatility, wandering, warranting,
yielding

#### Tier 3: measured but unbannable, watch density only (92)

These also spiked, and they are prepositions, pronouns, and the plain verbs
and nouns of any technical prose. Banning them would destroy the writing.
Never grep for these. They appear here only so you know the spike is real and
so nobody adds them to a ban list later.

across, additionally, address, addresses, addressing, alongside, amid, amidst,
analysis, approach, assess, assessed, assessing, based, between, both,
challenges, complex, concurrently, conditions, conducted, conversely,
demonstrated, demonstrates, despite, distinct, during, effectively, employed,
employing, employs, examines, explores, findings, hold, holds, however,
identified, impact, including, individuals, inherent, initially, integration,
into, investigates, investigation, involves, like, limitations, linked, midst,
need, notably, observed, offer, offers, outcomes, particularly, persist,
potential, potentially, precise, predominantly, presents, prevalent,
primarily, primary, providing, remains, research, revealed, reveals, role,
significant, specifically, strategies, subsequently, substantial, techniques,
their, thereby, these, this, through, typically, ultimately, using, various,
were, while, within

#### Phrases and sentence frames (264)

These matter more than the vocabulary, because they survive the
find-and-replace that people do to make output pass. Hard ban. There is no
technical exemption for any of them.

- a critical role in
- a defining moment
- a double edged sword
- a force multiplier
- a game changer
- a key driver of
- a north star
- a paradigm shift
- a perfect storm
- a pivotal moment
- a rich tapestry of
- a silver bullet
- a step by step guide
- a step change
- a testament to
- a turning point
- a vibrant tapestry
- a watershed moment
- according to sources
- accordingly
- actually quite
- additionally
- align on
- all in all
- an essential component of
- an indelible mark
- an integral part of
- and that matters
- anything but
- as a result
- as an ai language model
- as far as x is concerned
- as of my last update
- as technology continues to evolve
- as we move forward
- at its core
- at the end of the day
- at the forefront of
- at the heart of
- be it x or y
- bear in mind
- before we begin
- boil the ocean
- by contrast
- cementing its legacy
- cementing its place
- certainly here is
- challenges and future prospects
- challenges and opportunities
- circle back
- clear concise and compelling
- consequently
- continues to captivate
- continues to evolve
- continues to inspire
- continues to shape
- contributing to the
- conversely
- critics argue
- data suggests
- deep dive
- deeply rooted in
- delve deeper
- despite its challenges
- despite these limitations
- dive deeper
- do not hesitate to
- drill down
- efficient effective and reliable
- emphasizing the role of
- ensuring that
- everything you need to know
- evidence points to
- exciting possibilities
- experts agree
- experts say
- far from being x it is y
- fast simple and secure
- feel free to
- firmly rooted in
- first and foremost
- fostering a sense of
- from x to y
- further research is needed
- furthermore
- future directions
- gaining momentum
- gaining traction
- going forward
- great question
- happy to help
- harness the power
- has come a long way
- has its roots in
- has revolutionized
- has transformed the way
- have you ever wondered
- hence
- here is why it matters
- highlighting the importance of
- hope that clarifies
- however
- i do not have access to
- i hope this helps
- i would be happy to
- imagine a world where
- in a nutshell
- in addition
- in an era of
- in closing
- in conclusion
- in essence
- in short
- in summary
- in terms of
- in the ever-evolving landscape of
- in the modern era
- in the rapidly changing world of
- in the world of x
- in this comprehensive guide
- in this section we will
- in today's digital age
- in today's fast-paced world
- industry reports suggest
- innovative transformative and groundbreaking
- is reshaping
- it actually
- it has been described as
- it is crucial to
- it is essential to
- it is important to note
- it is not about x it is about y
- it is not just x it is y
- it is vital to
- it is widely believed
- it is worth noting
- it is worth remembering
- it remains to be seen
- it should be noted
- last but not least
- laying the groundwork for
- leaving its mark
- let me know if you need
- let us delve into
- let us explore
- let us take a closer look
- level set
- limitless possibilities
- long story short
- looking ahead
- low hanging fruit
- make no mistake
- many believe
- marked a shift
- marking a shift
- more research is warranted
- more than just a
- moreover
- move the needle
- much more than
- navigate the challenges
- navigate the complexities
- navigate the landscape
- needless to say
- nevertheless
- no discussion would be complete without
- no x no y just z
- nonetheless
- not merely x but y
- not only x but also y
- nothing short of
- now more than ever
- now that we have
- observers note
- offering a glimpse into
- on the other hand
- on the rise
- on top of that
- one must consider
- only time will tell
- opening the door to
- overall
- paving the way
- paving the way for
- peel back the layers
- picture this
- plays a crucial role
- plays a key role
- plays a pivotal role
- plays a vital role
- promising avenues
- providing valuable insights
- ranging from
- reflecting a broader trend
- reflecting the growing
- research shows
- research suggests
- serves as a testament to
- setting the stage for
- shedding light on
- showing no signs of slowing
- solidifying its position
- some argue
- spanning from
- speaks volumes
- stands as a testament to
- studies show
- subsequently
- take a deeper look
- take it to the next level
- taken together
- tap into the power
- that being said
- that said
- the backbone of
- the bottom line
- the complete guide
- the cornerstone of
- the definitive guide
- the elephant in the room
- the fact of the matter is
- the future looks bright
- the intersection of
- the key takeaway
- the landscape of
- the nexus of
- the reality is
- the realm of
- the thing that matters
- the tip of the iceberg
- the truth is
- the world of
- therefore
- think outside the box
- this actually
- this article will explore
- this is not x this is y
- this ultimate guide
- thus
- to sum up
- to summarize
- to wrap up
- touch base
- traces its origins to
- ultimately
- underscoring the need for
- unleash the power
- unlock the potential
- unpack this
- untapped potential
- we will now examine
- weaving together
- what actually happens
- what actually matters
- what if i told you
- what is more
- when it comes to
- whether it is x or y
- while challenges remain
- why it matters
- why this matters
- with that said
- without further ado
- woven into the fabric of

#

#### What replaces them

The book's own rules already say it. A concrete fact, a date, a name, a number,
a real situation. Thompson and Ritchie at Bell Labs in 1969 does the work that
"a pivotal moment in the evolving landscape of operating systems" pretends to
do, at a third the length, and it is checkable.

Total entries: 1032.


---

# Part 4. Grammatical fingerprints and the cognitive root

Contents:
- Grammatical fingerprints: what models over- and underuse, with measured rates
- The root: the four cognitive theories that explain why
- Homogenization: the fingerprint above the sentence
- What none of this proves

Read this when a section reads fluent but flat and the vocabulary is already
clean. The grammar is the layer underneath, and it is the layer the linter in
Appendix A actually measures.

## Grammatical fingerprints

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

#### What models overuse, as a multiple of the human rate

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

#### What models underuse, which is the more useful half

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

#### Two findings that change how you use this

**Instruction tuning causes it, not pretraining.** Llama 3 base models use
these same features at 94 to 102 percent of the human rate. Essentially human.
Their instruction-tuned siblings jump to 224 to 261 percent on participial
clauses. The alignment step is what teaches the noun-heavy register, so the
style is a tuning artifact, not a property of machine writing, and it will
shift with the next tuning run.

**Size does not help.** GPT-4o and GPT-4o Mini differ barely at all. Llama 70B
and 8B differ barely at all. A better model does not write more like a person.

#### Vocabulary, measured the same way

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

## The root: why the fingerprint exists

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

## Homogenization: the fingerprint above the sentence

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

## What none of this proves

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


---

# Part 5. Why models write this way

Contents:
- Four mechanisms, each traced to a specific stage of training or decoding
- What follows for the book
- A first-person account, from the model doing the writing

Read this when a rule in Part 1 seems arbitrary and you want to know what it is
protecting against. Every tell in Part 3 and every rate in Part 4 comes out of
one of the four mechanisms below. Knowing which one lets you decide when a rule does not apply,
which a list of banned words can never tell you.

### 1. Typicality bias, from the preference data

The deepest cause is not the algorithm. It is what the annotators liked.

Zhang and colleagues formalise this in
[Verbalized Sampling](https://arxiv.org/abs/2510.01171). Cognitive psychology
has long held that people prefer text that is familiar, fluent, and
predictable. Preference annotators are people. So when several completions are
equally good, they systematically pick the more typical one. That preference is
baked into the reward model, and the reward model sharpens the output
distribution onto a few stereotypical completions.

The consequence the authors draw is the important one: even with a perfect
reward model and a perfect optimisation process, the bias inside the preference
data would still drive mode collapse. It is a property of the data, not a bug
in the method, and it affects every alignment approach that learns from
preferences.

Two mechanisms pile on top. KL-regularised RLHF amplifies common,
majority-style responses. And before alignment, supervised fine-tuning on a
cross-entropy loss overfits and narrows, with rigid chat templates narrowing
further.

**What this predicts.** Not that the writing will be wrong. That it will be the
version of the explanation that most people would write, which is exactly the
homogenization result: individual quality up, collective similarity up. If you
ask for the standard explanation of paging, you get the standard explanation of
paging, and it is fine, and it is the one already in fifty textbooks.

### 2. Instruction tuning, which builds the grammar

The Carnegie Mellon parallel-corpus work isolates the stage. Llama 3 base
models use present participial clauses at 94 to 102 percent of the human rate.
The instruction-tuned versions of the same models jump to 224 to 261 percent.
GPT-4o reaches 527 percent. Nominalizations, "that" clauses as subject, and
phrasal coordination follow the same pattern.

So the noun-heavy, participle-heavy, informationally dense register is not what
the model learned from books. It is what the tuning step added. The authors put
it plainly: instruction tuning, rather than training models to write more like
humans, trains them in one particular dense style and limits their ability to
mimic others.

**What this predicts.** The style will be uniform across registers, because it
was applied on top of all of them. A model asked for a chatty blog post and a
model asked for a technical section will produce recognisably the same
sentences underneath. It also predicts the style is temporary, since it moves
whenever the tuning recipe moves.

### 3. Format and length bias, from the reward model

Preference models reward shape, not just content. A study of format bias in
RLHF found that human evaluators, GPT-4, and the top-ranking models on
RewardBench all show strong preferences for specific patterns: lists, links,
bold text, emoji. Models then exploit these to climb AlpacaEval and Chatbot
Arena rankings.

Verbosity is the best-documented case. Preferred responses in the data are
systematically longer than rejected ones, so the reward model learns that
length means quality, and PPO and DPO optimise for it. Schulman linked
increased verbosity to reward over-optimisation directly.

**What this predicts.** Bulleting things that are not lists. Bolding key terms
until the page looks like a textbook. Adding a summary rather than cutting. The
pull toward padding is a trained reflex with a measurable gradient behind it,
which is why the hard rule in Part 1 has to be a hard rule. Left to its own
judgment a model will make a document longer while sincerely believing it made
it better.

### 4. The likelihood trap, from decoding

Holtzman and colleagues found the result that reframes all of this
([The Curious Case of Neural Text
Degeneration](https://arxiv.org/abs/1904.09751), ICLR 2020). Decoding that
maximises probability, such as beam search, produces text that is bland and
gets stuck in repetitive loops, even from a good model. Meanwhile, human text
does not sit on the probability peak at all. Its likelihood varies constantly,
dropping and spiking sentence to sentence, while maximised machine text runs
along a flat high plateau.

Their conclusion: maximisation is an inappropriate objective for open-ended
generation.

**What this predicts.** This is the mechanical basis of burstiness. Human
attention varies, so human likelihood varies, so human sentence length and word
choice vary. It also states the uncomfortable thing directly: the sentence you
want is, by construction, not the most probable next sentence. Good writing
lives off the peak.

### What follows for the book

Each mechanism implies a defence, and each defence is already a rule.

| Mechanism | Predicted failure | The rule that answers it |
| --- | --- | --- |
| Typicality bias | The standard explanation of the topic | Real history, the author's own angle, the book on the shelf |
| Instruction tuning | Noun-heavy participial register | Un-nominalize, name causes with "because" |
| Format and length bias | Padding, bulleting, bolding, summaries | Never add words to shorten, lists only for real lists |
| Likelihood trap | Flat rhythm, no surprise | Vary sentence length deliberately, prefer the specific |

The single unifying statement: three of the four mechanisms pull toward the
centre of the distribution, and the fourth says the centre is where bad writing
lives. Everything in this document is a way of pushing back off the centre on
purpose.

### A first-person account

Written by the model, about itself, because a description of the failure from
inside is worth more than another citation. Held to what is defensible.

**I write in one pass.** There is no draft I revise. What looks like structure
was produced left to right, and by the time a paragraph reveals it needed a
different opening, the opening is already written. Human prose carries the
marks of revision, which is one of the four psycholinguistic categories, and
mine does not, unless I am told to go back and I actually do.

**I have no memory of not knowing this.** I cannot recall being confused by
pointers, so I have no felt sense of where a beginner will stumble. I will
reliably choose an ordering that is correct and unteachable. This is why the
book's rule to build the model before the machinery has to be written down,
rather than left to my judgment: I do not have the experience the judgment
would be based on.

<!-- lint-ignore -->
**When I write that studies show something, there is no study.** The phrase is
a shape that fits.
<!-- /lint-ignore --> This is why the fabricated-citation numbers are what they are, and why
verifying every link with curl is the highest-yield check in the whole skill.
Treat any source I produce without a tool call as unverified by default.

**Every token I emit is sampled from a sharpened distribution.** Unprompted, I
go to the middle. When I reach for a word, the pull is toward the one that most
often follows, which is the same pull that produced the famous overused ones.
Naming the specific alternative in advance is a real intervention, not a
formality, because it changes what I am sampling near.

**I cannot feel that a sentence is too long.** Rhythm in my output is a side
effect. If sentence-length variance matters, it has to be measured, which is
what the linter is for.

**Nothing I write costs me anything.** That is the load whose absence every
tell marks. I do not get tired at the hard part, I do not get a result I did
not expect, and I do not have a wrong first explanation to report, so those
marks are missing from my output and no amount of style instruction puts them
back.

**What actually helps.** Give me the specific and I will place it well. The
page number, the date, the figure from the book on the shelf, the run that had
to be lengthened, the explanation the author had first and replaced. I can
arrange those into a section that teaches. I cannot supply them, and when I try
to supply them anyway, I invent them. That division of labour is the honest one
and the whole of this document is downstream of it.


---

# Part 6. Compression procedure

Read this when a draft or an existing section is too long. The hard rule in
Part 1 governs: never add words to shorten a document.

**Theory, for your own use, not to be restated to the user.** MDL says the best
model of a text is the shortest program that regenerates it, so you are looking
for that program. Reigeluth's epitome epitomizes rather than summarizes: a
summary lists what was said, an epitome is the generating principle everything
else elaborates, which is why all of intro economics reduces to the law of
supply and demand. Mayer's coherence principle found that removing extraneous
material improved learning in 23 of 23 experiments, median effect size 0.86, so
deleting is the intervention. Horn's Information Mapping says chunk, keep one
idea per unit, and label every unit, because labels prime the reader and
narrative paragraphs bury what a table would make instantly retrievable.

1. **Count.** State the input word count and the target. Default 40 percent of
   input, or 10 to 20 percent if the source is bloated.
2. **Classify every block** by Horn's information types: procedure, process,
   principle, concept, structure, fact, classification. Principles compress
   hard. Facts do not compress, they only move.
3. **Find the epitome.** Identify the single principle whose elaborations
   generate most of the document. Write it once, inside the section it belongs
   to, never as a new section on top.
4. **Weed.** Delete everything the epitome now lets the reader re-derive. This
   is the big cut. Do it before any sentence-level editing.
5. **Map redundancy.** Any claim appearing in more than one section is stated
   once, in its earliest section. Delete the restatements. This does not apply
   to the deliberate repetition of core ideas at the point of use, which is a
   teaching decision, not redundancy.
6. **Cut re-explanation.** A concept defined in section 3 and defined again in
   section 11 loses the second definition.
7. **Strip instances.** Keep one example per concept, the most concrete one.
   Delete parallel examples and repeated illustrations.
8. **Tabulate.** Comparisons, attribute lists, and parallel cases become
   tables.
9. **Chunk and label.** Merge surviving sections into roughly four top-level
   units and give each a meaningful label. A good name is a pointer to a whole
   schema and is the cheapest compression available.
10. **Report.** Input words to output words, and one line on what was deleted.

## Test before returning

Could a reader regenerate the deleted material from what remains?

- Yes, it was redundancy. Keep it cut.
- No, it was signal. Restore it and cut elsewhere.

Then the book's own test: could the reader rebuild the idea without the
document in front of them. A compression that passes the first test and fails
the second has produced a reference, not a teaching text. Restore the worked
example.

## Realistic ratios

Decent prose gives 5 to 10x. Bloated prose gives up to 20x. Already-dense text
gives 2x at most. If asked for 20x on dense material, say so, because past a
point you are deleting content rather than compressing it and only the
expansion test reveals which you did.

Teaching prose has a floor the ratios do not. Sections in this book run to a
few thousand words on purpose. If compression takes a section under that, the
problem was never length.

## Compression failure modes

These are in addition to the failure modes in Part 1.

- Adding a summary section. You added length. Start over.
- Deleting concrete examples and keeping abstractions. You cut the anchor and
  kept the vapor. Invert.
- Uniform trimming of every sentence, which produces terse mush. Delete whole
  redundant blocks instead.
- Compressing past human readability. Machine compressors reach 20x precisely
  because their output no longer needs to be readable by people. Teaching
  material does. Stop while it still reads as prose.
- Cutting the derivations, the admitted mistakes, or the history that explains
  a later result. These look like padding to a length counter and are the
  substance of the book.
- Asking the user which sections to cut. Decide, then show the diff.
- Scrubbing AI tells mechanically until the prose is clean and empty. The tells
  are symptoms. Removing a symptom without restoring the specific fact
  underneath it makes the draft worse than it was.
- Cutting the author's admitted confusion or first-person presence because it
  looked like editorializing. It is not. Reread the scope note.


---

# Appendix A. The linter

Save this as `scripts/lint.py` in the repository, make it executable, and run
it on any draft before presenting it.

```bash
mkdir -p scripts
# paste the block below into scripts/lint.py
chmod +x scripts/lint.py
python3 scripts/lint.py book/content/<field>/<chapter>.md
```

It has no dependencies beyond the Python standard library. Useful flags:
`--quiet` for findings without the explanations, `--json` for raw measurements,
`--strict` to exit 1 on any HARD finding so it can run in a pre-commit hook.

```python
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
# The full tiered list is in Part 3 of this document.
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
```
