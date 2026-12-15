# AI-writing signs, layer by layer, with fixes

Compiled 2026-10-25 from published research and Wikipedia's editor guide (sources at the end).

Evidence labels:
- **[study]**: a peer-reviewed or preprint measurement;
- **[guide]**: Wikipedia's "Signs of AI writing", built from editors' experience;
- **[practice]**: practitioner write-ups, with no measurement found.

**How to use this list.** One sign proves nothing. Clusters of different signs in one paragraph or section are what matter. The fix is always to rewrite the thought: find what the sentence should actually say, and say that.

The code in the "Lint" column is the feature ID that `scripts/tells_lint.py` reports. A dash means the linter cannot detect it and it has to be checked by reading.

## 1. Typography and formatting

| Sign | Lint | Fix |
|---|---|---|
| Bold label plus colon at the start of list items ("**Key point:** …") [guide] | `T-boldcolon` | Write a sentence, or make the label a real heading |
| Title Case Headings [guide] | `T-titlecase` | Sentence-case headings |
| Too much bold [guide] | `T-bold` | Bold only terms at their definition |
| Emoji as bullets or heading markers [guide] | `T-emoji` | Remove |
| Small, sparse tables where a sentence would do [guide] | – | Use prose unless the comparison really has two dimensions |
| Leftover artifacts: `oaicite`, `utm_source=openai`, "2025-XX-XX" placeholders [guide] | `T-artifact` | Remove; check what else was pasted |
| Markdown structure kept when asked for prose. Em dashes survive even when other markdown is removed (Freeburg 2026) [study, preprint] | `T-emdash` | See §2 |

## 2. Punctuation

| Sign | Lint | Fix |
|---|---|---|
| Em dashes, often with spaces, where a comma, colon or parentheses belongs [guide] | `P-emdash` | Use the punctuation the grammar needs, or split the sentence |
| Over-correction: no dashes, but comma splices and choppy full stops [guide] | `P-splice` (weak) | Join related clauses properly |
| Fewer commas, semicolons and parentheses than humans; heavy use of "and"; long sentences [study, via the Economist; original not seen] | `P-andchain` | Subordinate clauses; use a semicolon where two clauses balance |
| Colon reveals ("The answer: X.") [practice] | `P-colonreveal` | State it directly |

## 3. Words

| Sign | Lint | Fix |
|---|---|---|
| Excess "AI vocabulary": delve, crucial, pivotal, tapestry, underscore, showcase, testament, intricate, notably, meticulous, foster, seamless, robust, leverage, multifaceted, nuanced, holistic, paramount, realm, landscape, navigate (figurative), embark, elevate, harness, unlock. Measured in 15M+ biomedical abstracts (Kobak et al. 2025) and 7.3M articles (Siler 2026). Linked to human-feedback training (Juzek & Ward 2025) [study] | `W-aivocab` | Use the plain word, or the specific fact the word gestures at |
| "Additionally", "Moreover", "Furthermore" opening sentences [guide] | `W-additive` | Usually delete; let the order show the relation |
| Promotional words: vibrant, nestled, boasts, "in the heart of", rich heritage, groundbreaking, transformative, cutting-edge [guide] | `W-promo` | Give the measured property instead |
| Abstract placeholder nouns as actors or settings: the landscape, the realm, the journey, the intersection, the fabric, the heart of, valuable insights, **the gap** (when not a defined term) [guide / practice] | `W-placeholder` | Name the actual thing, such as "the unchecked condition" or "the states the check accepts but the invariant forbids" |
| Prestige vocabulary: Latin- and French-origin words, nominalisations, polysyllables ("significant developments", "methodologies") (Ming et al. 2026; Clark et al. 2026) [study] | `W-nominal` (density) | Verbs instead of nouns: "we measured", not "a measurement was performed" |
| Elegant variation: a new synonym for the same thing each time [guide] | – | Repeat the exact term. Consistency is clarity |
| Fiction: stock names (Elara, Elias, Mara) and settings (lighthouse, clockmaker) at 1,000× human rates (Paech et al. 2025; Hamilton & Mimno 2026) [study] | `W-fiction` | Choose names from the story's world |

## 4. Word combinations

| Sign | Lint | Fix |
|---|---|---|
| Over-represented stock phrases ("plays a crucial role", "in today's world", "a wide range of") (Antislop 2025) [study] | `C-stock` | Delete, or replace with the specific claim |
| Fewer but more rigid phrases, mostly nouns and prepositions ("in the context of", "the role of") (Jiang & Hyland 2025) [study] | `C-nounprep` | Say who does what |
| Recurring part-of-speech templates of 4–8 words; 76% of model templates come from pre-training data, against 35% for human text (Shaib et al. 2024) [study] | – | Read paragraphs side by side; break any shape that repeats |

## 5. Sentence structure

| Sign | Lint | Fix |
|---|---|---|
| Avoiding "is": "serves as", "stands as", "acts as", "functions as", "boasts", "features" [guide] | `S-copula` | Use "is" or "has" |
| Present-participle tails: "…, highlighting / underscoring / reflecting / ensuring …" [guide] | `S-ingtail` | Delete, or make it its own claim with evidence |
| Negative parallelism: "not just X but Y", "it's not X, it's Y", "no X, no Y, just Z", "Y rather than X" [guide] | `S-notxbuty` | State Y. Mention X only if the reader really believes X |
| Rule of three: lists of three for rhythm [guide] | `S-triad` (density) | Keep the items that are true and needed, however many that is |
| Inanimate subjects with human verbs ("the data tells us", "the protocol decides", "the table wants") (Clark et al. 2026) [study] | `S-animate` | Name the real actor: the code, the programmer, the attacker |
| Dense noun-heavy grammar: stacked nouns, long dependencies, reduced relative clauses (Clark et al. 2026; Reinhart et al. 2025) [study] | `S-longsent` | Break it up; one claim per sentence where the claim is new |
| Even sentence lengths ("low burstiness"). This is detector theory and weakly supported; simple human prose also trips it [practice] | `S-uniform` | Let content set the length. Never vary length for its own sake |
| Avoiding constructions humans use: "there is a", "tends to", "as a result of" [guide] | – | Use them when they are the plainest form |

## 6. Meaning

| Sign | Lint | Fix |
|---|---|---|
| Inflated significance: "stands as a testament", "a pivotal moment", "cannot be overstated", "marks a turning point" [guide] | `M-significance` | Show the consequence with a number or a case |
| Vague relations: "in connection with", "associated with", "related to" with no relation stated [guide] | `M-vaguelink` | State the relation: causes, contains, precedes, requires |
| Unnamed authorities: "experts argue", "studies show", "research suggests", "it is widely believed" [guide] | `M-weasel` | Cite the study, or drop the claim |
| Surface analysis: importance asserted instead of mechanism [guide] | – | Go back to Stage 1 of the pipeline |

## 7. Paragraph and section structure

| Sign | Lint | Fix |
|---|---|---|
| Summary or conclusion openers: "In summary", "In conclusion", "Overall", "Ultimately", "To sum up" [guide] | `D-summary` | Delete the restatement; end on the last new information |
| Signposting: "In this section we will", "Let's dive in", "Now let us", "Let's take a look" [practice] | `D-signpost` | Start with the content |
| Boilerplate "challenges and future outlook" endings [guide] | `D-outlook` | Only real, specific open problems |
| Every paragraph built the same way, ending on a short quotable line [practice; organic-composition] | `D-punchline` | End on the last necessary fact |
| Performative one-liners: aphorisms, "X, not Y.", "X becomes Y." [practice; CLAUDE.md] | `D-aphorism` | Delete, or turn into a literal claim with its cause |
| Flat temporal development (Temporal Flattening 2026, preprint) [study] | – | Follow real order: before, during, after, and what changed |

## 8. Rhetoric and argument

| Sign | Lint | Fix |
|---|---|---|
| Few hedges, boosters and attitude markers, so the tone is impersonal (Jiang & Hyland 2025) [study] | `R-stance` (density, inverse) | Say how sure you are and why; mark your own judgment as yours |
| Few questions, asides or direct address to the reader [study] | `R-questions` (density, inverse) | Ask the reader a real question at a decision point |
| Little authorial presence [study] | – | First-person reasoning where the author actually did or decided something. Never invented |
| Stacked hedges ("may potentially", "could possibly") [practice] | `R-hedgestack` | One hedge, tied to the actual uncertainty |
| Informational and dense even when the genre is conversational (Reinhart et al., PNAS 2025) [study] | – | Match the register of good human writing in the same genre |

## 9. Register and fit to the reader

| Sign | Lint | Fix |
|---|---|---|
| Style that doesn't adapt to genre or reader; larger in instruction-tuned models (Reinhart et al. 2025) [study] | – | Write for the specific reader state from Stage 2 |
| Talking to the user inside the text: "Certainly!", "I hope this helps", "Would you like…", "Great question" [guide] | `G-chat` | Delete |
| Lecturing disclaimers: "It's important to note", "It is crucial to…", "Keep in mind" [guide] | `G-didactic` | State the fact. If it matters, show why |
| Corrective framings: "should be treated as", "does not establish", "should not be confused with" [guide, newer models] | `G-corrective` | Say what the thing *is* and give the case that separates it |
| Hedging that information is limited: "While specific details are limited" [guide] | `G-limited` | Either find the details or don't write the section |
| Sycophancy and praise of the question or the reader [guide] | `G-chat` | Delete |

## 10. Narrative (fiction and case stories)

- Themes explained outright; tidy single-track plots; little moral ambiguity; simple time structure (StoryScope 2026) [study].
- Per-model habits: Claude has flat escalation, GPT overuses dream sequences, Gemini describes characters from outside [study].
- Exaggerated "literary" style when imitating an author (Kirilloff 2025) [study].
- **For case stories in a technical book:** keep the real timeline, the real people's actual words (verified), and the parts that were messy.

## 11. Evidence

| Sign | Lint | Fix |
|---|---|---|
| Dead links, invalid DOIs or ISBNs, DOIs pointing to the wrong paper, book citations with no page number [guide] | `E-cite` (missing locator, weak) | Open every link; record the date and locator |
| Invented details, invented names for policies or rules [guide] | – | Stage 1 gate |

## 12. Across a whole book

- **Homogenisation.** Text co-written with a feedback-tuned model converges toward the same content (Padmakumar & He, ICLR 2024) [study]. Compare chapters with one another. If they open, develop and end the same way, the template has come back.
- **Tells change over time.** "Delve" faded; em dashes were suppressed and replaced by other signs. Re-run the baseline comparison against current human text rather than trusting an old word list.

## What does *not* indicate AI writing

These are not evidence on their own (Wikipedia guide):
- perfect grammar;
- formal or academic style in general;
- mixed registers;
- "bland" prose;
- transition words alone;
- unsourced content.

Detectors produce false positives, especially on simple or second-language prose. Never judge authorship from these signs. Use them only to revise.

## Sources

- Wikipedia: Signs of AI writing. https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Kobak et al., excess vocabulary, *Science Advances* 2025. https://arxiv.org/abs/2406.07016
- Reinhart et al., "Do LLMs write like humans?", *PNAS* 122(8) 2025. https://arxiv.org/abs/2410.16107
- Juzek & Ward, "Why does ChatGPT 'delve' so much?", COLING 2025. https://arxiv.org/abs/2412.11385
- Shaib et al., syntactic templates, EMNLP 2024. https://aclanthology.org/2024.emnlp-main.368
- Paech et al., Antislop, ICLR 2026. https://arxiv.org/abs/2510.15061
- Padmakumar & He, content diversity, ICLR 2024. https://arxiv.org/abs/2309.05196
- Freeburg, "The Last Fingerprint", 2026 preprint. https://arxiv.org/abs/2603.27006
- Reading list summarising Jiang & Hyland, Mizumoto, Goulart, Clark, Ming, Siler, Kirilloff, Hamilton & Mimno, Milička, StoryScope. https://www.refsmmat.com/notebooks/llm-style.html
- The Economist's 2025 analysis, via secondhand reports only. https://theoutpost.ai/news-story/ai-writing-s-biggest-giveaway-has-changed-the-economist-report-reveals-new-detection-patterns-29372/
