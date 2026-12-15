# Why models write this way

Contents:
- Four mechanisms, each traced to a specific stage of training or decoding
- What follows for the book
- A first-person account, from the model doing the writing

Read this when a rule in SKILL.md seems arbitrary and you want to know what it
is protecting against. Every tell in `references/ai-writing-tells.md` and every
rate in `references/grammatical-fingerprints.md` comes out of one of the four
mechanisms below. Knowing which one lets you decide when a rule does not apply,
which a list of banned words can never tell you.

## 1. Typicality bias, from the preference data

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

## 2. Instruction tuning, which builds the grammar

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

## 3. Format and length bias, from the reward model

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
which is why the hard rule in SKILL.md has to be a hard rule. Left to its own
judgment a model will make a document longer while sincerely believing it made
it better.

## 4. The likelihood trap, from decoding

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

## What follows for the book

Each mechanism implies a defence, and each defence is already a rule.

| Mechanism | Predicted failure | The rule that answers it |
| --- | --- | --- |
| Typicality bias | The standard explanation of the topic | Real history, the author's own angle, the book on the shelf |
| Instruction tuning | Noun-heavy participial register | Un-nominalize, name causes with "because" |
| Format and length bias | Padding, bulleting, bolding, summaries | Never add words to shorten, lists only for real lists |
| Likelihood trap | Flat rhythm, no surprise | Vary sentence length deliberately, prefer the specific |

The single unifying statement: three of the four mechanisms pull toward the
centre of the distribution, and the fourth says the centre is where bad writing
lives. Everything in this skill is a way of pushing back off the centre on
purpose.

## A first-person account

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
why `scripts/lint.py` measures it.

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
and the whole skill is downstream of it.
