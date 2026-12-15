<!-- slide-guard: off -->
# Strict rules against AI writing (from Wikipedia: Signs of AI writing, read in full 13 Nov 2026)

Source: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing (WikiProject AI Cleanup). The page is descriptive: it lists observed signs and says each is a symptom of a deeper problem. Hiding a symptom only makes detection harder and leaves the problem. So every rule below targets the problem first, then names the surface sign as a tripwire.

## The root (rule 0)

LLM text "regresses to the mean": the rare, specific fact is replaced by a common, generic, important-sounding one ("inventor of the first train-coupling device" becomes "a revolutionary titan of industry"). The subject gets less specific and more exaggerated at the same time.

**Rule 0. Every sentence carries a specific, checkable fact about this subject that would be false for a neighbouring subject.** Test: swap the subject for a similar one. If the sentence still fits, delete it or replace it with the specific fact.

## Content

1. **No significance padding.** Don't say what something "represents", "marks", "reflects", "symbolizes", "contributes to", "sets the stage for", or how it "shaped" a broader trend, debate or legacy, unless a cited source says exactly that. Banned phrases: stands/serves as, is a testament/reminder, pivotal/key/crucial moment or role, underscores/highlights its importance, reflects broader, enduring/lasting legacy, evolving landscape, indelible mark, deeply rooted, generated debate, prompted broader reflection.
2. **No notability-by-coverage.** Don't list where a subject was "featured", "profiled", "covered" or "documented". Say what the source found. One source's view is not "experts argue" or "observers note".
3. **No tacked-on "-ing" analysis.** A sentence ending in ", highlighting/underscoring/emphasizing/reflecting/ensuring/fostering/contributing to..." is an unsourced opinion stapled to a fact. Cut the tail, or make it its own sentence with its cause and its source (participial clauses run 5.3x in GPT-4o text, Reinhart et al. 2025).
4. **No vague association.** Replace "associated with", "in connection with", "connected to" with the actual relation: "was the CEO of", "taught science at", "caused", "measured".
5. **No weasel attributions or inflated counts.** Banned: "researchers", "scholars", "industry reports", "critics", "several sources" when one is cited; "such as" before a list the sources present as complete.
6. **No formula endings.** No "Challenges and Future Prospects" section, no "Despite its X, it faces challenges", no hopeful closing line, no closing summary ("In summary", "In conclusion", "Overall"). End on the last real fact, case or open question.
7. **No source-availability disclaimers.** Banned: "not widely documented", "limited in available sources", "based on available information", "maintains a low profile". If you couldn't find it, say nothing in the content and tell the owner what you couldn't verify.
8. **No corrective-framing disclaimers (the mid-2026 sign).** Banned: "should be treated as X rather than Y", "does not by itself establish", "should not be confused with", and an editorial line about why a nuance matters. State the evidence and its grade once, at the claim.
9. **No invented specifics to fill a gap.** No "likely", no inferred motifs, no guessed reasons. A gap stays a gap.

## Language and grammar

10. **Use "is", "are", "has".** Banned replacements: serves as, stands as, functions as, operates as, represents, marks, boasts, features, offers, maintains (for "has"), refers to (for "is"). "Is/has" sentences are a measured sign of human writing.
11. **Use the plain verb.** wrote (not authored), moved (relocated), used (utilized), tried (attempted), died (passed away), has (boasts).
12. **No AI vocabulary.** 2023-24: additionally (sentence-initial), boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate, interplay, key, landscape (abstract), meticulous, pivotal, underscore, tapestry, testament, valuable, vibrant. 2024-25: align with, enhance, fostering, highlighting, showcasing. 2026: challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally. One may be chance; several in one piece is one of the strongest tells. Rebuild the sentence; a synonym is not a fix.
13. **No negative parallelism in any form.** "Not just X, but also Y", "It's not X, it's Y", "no X, no Y, just Z", "Y rather than X", and the cross-sentence version ("X. Y, however, ..."). State Y with its evidence.
14. **No reflex triads.** "fast, secure, and scalable", "short phrase, short phrase, and short phrase". Name the one property that matters, with its number.
15. **No elegant variation.** Call one thing by one name every time; don't rotate synonyms to avoid repetition.
16. **No uniform clipped rhythm.** Mid-2026 models write short sentences in a strict 8-20 word band with heavy period and comma use. Vary length: short for a claim, longer for a reason with its "because".
17. **Keep human signs.** Superlatives and definite statements when a source backs them ("was the first", "is the only"). Natural qualifiers where true ("tends to", "perhaps", "very"). A wordy phrase now and then is human; don't scrub every one.

## Structure and format

18. **No Markdown or bold-label lists in prose.** No inline-header vertical lists ("**Speed:** fast"), no bold scattered through sentences, no emoji on headings or list items, no title case in headings, no wrong heading levels, no curly quotes where the house style uses straight ones.
19. **No "X and Y" headings by reflex** ("Awards and recognition", "Challenges and Legacy"). A heading names its finding.
20. **No leaked conversation.** Banned in content: "Here is a...", "I hope this helps", "Certainly!", "Of course!", "You're absolutely right", "Would you like...", "let me know", "In this section, we will discuss", "before publishing, check...". Also no reasoning text leaking into output.
21. **No placeholders.** Search before shipping for [brackets], "INSERT_", "example.com", "20XX-xx-xx", "(Add ... here)".

## Citations and facts

22. **Every citation is opened before it is used.** Check: the URL resolves, the DOI resolves to this paper, the ISBN checksum is valid, the book citation has a page, and the page says the claim.
23. **No tracking parameters or chat-tool artifacts in links.** Strip utm_source=chatgpt.com, utm_source=openai, utm_source=copilot.com, referrer=grok.com; remove ↩ footnote marks, contentReference/oaicite strings, and references declared but never used.
24. **No attributing your own analysis to a source.** If a named source didn't say it, it doesn't go in its mouth.

## Notes, summaries and messages to the owner

25. **No canned assurances.** Banned: "ensured compliance", "refined", "enhanced", "streamlined", "improved clarity and flow", "preserved", "retained", "avoided", "while preserving...". Say what changed, concretely: "cut the 'bell' line; Pavlov's lab used a metronome (Lecture II, p. 22)".
26. **No customer-service register.** No apologising for "any inconvenience", no "carefully reviewed", no "if there are specific issues, please point them out".

## What not to use as evidence of AI (from the page's "ineffective indicators")

Perfect grammar, mixed casual and formal register, "bland" prose, formal or academic words in general, isolated transition words, unsourced content, and correct markup do not by themselves show AI use. Don't accuse people of AI writing on these; don't "fix" them in your own writing at the cost of clarity.

## Self-check before anything ships

1. Run rule 0 on every sentence (swap the subject).
2. Search the text for the banned phrases in rules 1, 3, 4, 7, 8, 10, 12, 13, 20, 21, 25.
3. Check sentence lengths: a long run of 8-20 word sentences means rewrite.
4. Open every citation (rule 22).
5. Read it aloud as the subject's own expert would. Anything that sounds like a brochure, a press release or a customer-service email gets rewritten from the fact up.
