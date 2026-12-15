# Rules 201-240: what the other writing skills add to the 200

Each rule is taken from a skill or instruction file and is not covered by rules 001-200. The source is in brackets.

## The user's own rules
201 AVOID "honest", "honestly", "to be honest" and "frankly". [humanizer]
202 SHOULD write number ranges with a hyphen ("2015-2019"), because the prose-guard hook blocks en dashes as well as em dashes. [humanizer; prose-guard]
203 AVOID dramatic repeated verb patterns such as "watch it break, watch it recover". [humanizer]
204 SHOULD attach a unit and a status (measured, modelled, simulated, or from a source) to every number in technical text. [CLAUDE.md]
205 AVOID objects that "want", "borrow", "pay", "decide" or "trust". Give the real actor and a literal verb. [CLAUDE.md]
206 AVOID "X becomes Y", "turns X into Y" and similar transformation framings. [CLAUDE.md]
207 AVOID aphorisms, morals and closing lines written to be quoted. [CLAUDE.md; writing-pipeline]
208 SHOULD keep chat replies short and plain, with the answer in the first sentence. [CLAUDE.md]
209 SHOULD re-check any sentence copied from an earlier draft or document, because old tells spread that way. [CLAUDE.md]
210 AVOID overcorrecting into blunt or contrarian wording. The goal is a true sentence, which can be warm. [CLAUDE.md; tell-to-truth]

## Fixing a tell
211 SHOULD treat a tell as a sign that the thought aimed to sound good: isolate the claim, test whether it is true, and rebuild the sentence from the claim. [tell-to-truth]
212 SHOULD fix or cut the claim under a flagged word, because deleting only the word leaves the empty claim standing. [humanizer]
213 SHOULD rescan the whole passage after each fix, because removing one pattern tends to produce the next: em dashes turn into comma splices, and "not X but Y" turns into "rather than". [writing-pipeline]
214 AVOID fake typos, forced slang and forced jokes meant to look human. [humanizer]
215 AVOID treating perfect grammar, formal words or a mixed register as AI signs. Changing them makes the text worse. [humanizer]

## Precision
216 AVOID qualifiers that imply the unqualified noun is false, such as "actually real" or "genuine results". State the exact distinction. [precision]
217 AVOID hedge filler: "essentially", "kind of", "sort of", "more or less", "pretty much", "at the end of the day", "in a sense". [precision]
218 SHOULD replace "many", "some", "a lot", "huge" and "significant" with a number, a range or a named bound, or write "unknown (need: X)". [precision]
219 AVOID "robust", "seamless", "next-gen", "world-class" and "revolutionary". State the measured property. [precision]
220 AVOID "it is known that", "it turns out" and "generally" without a source. [precision]
221 AVOID "leverages", "utilizes", "handles", "deals with", "manages" and "powered by AI" where the exact operation can be named. [precision]

## AI-writing patterns from the research (writing-pipeline/references/ai-tells-by-layer.md)
222 AVOID "rather than" contrasts written for rhythm. [writing-pipeline]
223 AVOID colon reveals such as "The result: chaos." and "Here's the thing:". [writing-pipeline]
224 AVOID lists of three chosen for rhythm. Use the number of items the content has. [writing-pipeline]
225 AVOID bold labels followed by colons as the default way to write a list in prose. [writing-pipeline]
226 AVOID abstract placeholder nouns doing the work of a mechanism ("the gap", "the landscape", "the intersection", "the space"). Name the thing, or define the term once and use it only in that sense. [writing-pipeline]
227 AVOID "serves as", "stands as", "boasts" and "features" where "is" or "has" is true. [writing-pipeline; humanizer]
228 AVOID trailing "-ing" clauses that claim significance, such as ", highlighting its importance" or ", underscoring the need". [writing-pipeline]
229 AVOID default fiction names and stock characters (Elara, Kael, "Sarah Chen") in examples. [writing-pipeline]
230 AVOID a question answered in the very next line. Ask a question only when the reader should stop and think first. [education; writing-pipeline]
231 SHOULD include stance where you have one: say what you think and how sure you are. Models leave out hedges, asides and opinions, and the text reads as impersonal. [writing-pipeline]
232 AVOID varying sentence length on purpose for rhythm. Let the thought set the length (rule 050). [writing-pipeline]
233 SHOULD run `tells_lint.py FILE --baseline DIR` on long prose and read the flagged clusters. Single hits are weak evidence. [writing-pipeline]

## Teaching and book prose
234 AVOID naming a thing and jumping straight to a command or formula. Anchor it in what the reader knows, say what it is and why it exists, then show the command that confirms it. [book-prose]
235 AVOID poetic or dramatic openers. Start with a concrete fact, a situation, or a true piece of history. [book-prose]
236 AVOID announcing what you are about to explain, as in "In this section we will" or "Let's dive in". [book-prose]
237 SHOULD link every real person, paper and document to a URL you opened, and never invent one. [book-prose]
238 SHOULD make every sentence carry a specific fact that would be false for a neighbouring subject (rule 184 is the test). [education]
239 SHOULD keep each claim's condition attached to the claim, as in "when the attacker chooses the keys". [education]
240 AVOID invitations to imagine ("Imagine a world where"). [education; humanizer]
