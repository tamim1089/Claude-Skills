# Language

The goal is prose a careful human expert would write: it states things, it does not perform them. Readers, and professors especially, recognise model prose by its tics long before they judge its content. Once they spot it, they stop trusting the content.

## Voice

- Write as the author. If the user presents the document as theirs, use "I" for what they did and "we" for joint work or the system. Avoid "the author".
- Plain, correct English at the user's level. A non-native speaker writing carefully is a good target: short sentences, concrete nouns, no idioms that only work in one dialect.
- Confident about what was measured, exact about what was not. "The ratio is 24.5" and "I did not find this in X" are both confident sentences.

## Banned (enforced by `check_document.py language`)

These appear in the rendered text only by accident:

- **Drama and surprise:** surprising(ly), surprised, remarkably, strikingly, "this is where it gets interesting", "now the gap", "here is the catch".
- **Signposting and self-narration:**
  - "put the pieces together", "it is worth noting", "notably", "importantly", "the important point", "matter later", "remember that", "in this section we";
  - "I use them because the authors drew their systems better than I can describe them in words".
- **Marketing:** novel, breakthrough, cutting-edge, state-of-the-art, seamless, robust (outside its statistical meaning), revolutionary, game-changing, powerful, elegant.
- **Filler intensifiers:** simply, just, very, truly, really (outside quotes), exactly, clearly, obviously, crucial.
- **Model tics:** delve, tapestry, landscape (figurative), leverage (as a verb), realm, navigate (figurative), "in today's world", "plays a key role", "not only … but also".

"Novel" and "first" are banned as words. Novelty is stated as evidence ("I did not find this in …"); see `critique.md` § Novelty.

## Rewrites from real corrections

| Before | After | Why |
|---|---|---|
| Literature review, with the figures from the papers | Literature review | The title described the document's features. |
| *All figures except the last are taken from the papers I read … I use them because the authors drew their systems better than I can describe them in words.* | (deleted) | Captions already attribute; self-narration adds nothing. |
| Two lines in this figure will matter later, even if they look small now. | The steps "Publish Revocation Registry" and "Update Revocation Registry" are how a credential is turned off. Section 5 shows that this is where privacy is weakest. | Say what the lines are and where it matters. |
| Now the gap. Remember that the verifier must know which accumulator value the proof used. | The verifier must know which accumulator value a proof used. | Drama plus a "remember" cue. |
| But accumulators are not private by themselves either. This surprised me. | Accumulators leak too. | The author's feelings are not evidence. |
| Figure 1 is the clearest picture of it that I found. | Figure 1 shows the four roles. | Narrating the figure search. |
| Seeing this convinced me that the architecture alone can never be our contribution. | So the architecture itself is not a contribution. | State the conclusion. |
| … and I say so: this shows small crowds, not full tracking. | Long-run linkage stays low, so this is a result about crowd size, not full tracking. | Performing honesty instead of being honest. |
| None of them, as far as I read, measures this or removes it. (after reading abstracts only) | ALLOSAUR already describes the leak … What I did not find is … | An overclaim, caught by reading in full. |
| So threshold issuance is solved in the literature; our code follows these papers and does not improve them. (repeated in five sections) | Once, where it matters: "Threshold issuance is already solved; our code uses it without improving it." | Repetition of a disclaimer reads as defensiveness. |

## Structure-level tells

- **Recap sections** ("How it all connects" re-listing every figure): delete them. The conclusion states what is ours and what is unchecked.
- **Paper-by-paper paragraphs** ("X does A. Y does B. Z does C."): rebuild them around the step each paper supports.
- **Double description:** a caption and a paragraph that repeat the same numbers. The caption says what the figure shows; the text says what it means.
- **Hedge stacks** ("may potentially suggest"): keep one hedge where the uncertainty is real, and none elsewhere.
- **Parallel triplets and "not X, but Y" reversals** used as rhythm rather than content.

## Numbers and claims in prose

- Give the number, the unit and the condition: "11.4 ms to prove with W = 7 on BLS12-381".
- Give ranges as measured: "5.6–6.2%", not "about 6%", when both ends matter.
- Say what a result does *not* show, once, in the same paragraph as the result.
