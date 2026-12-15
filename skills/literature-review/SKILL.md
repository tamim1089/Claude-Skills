---
name: literature-review
description: Runs a reproducible literature review and novelty check for a research idea - protocol, multi-source search with a written log, screening with reasons, an extraction table, thematic synthesis with confidence levels, verified citations, and a final "has this been done?" verdict. Use when the user asks for a literature review, related work, state of the art, "has anyone done this", whether a paper idea is new, or before committing months to a research direction. Merges the K-Dense, ECC, ByteDance DeerFlow and Imbad0202 review skills (GitHub, read 7 Oct 2026) with PRISMA 2020 and a novelty gate built to avoid exact-match novelty claims.
---

# Literature review with a novelty gate

The sources this skill merges (read 7 Oct 2026):
- K-Dense-AI `scientific-agent-skills/literature-review`
- affaan-m `ECC/scientific-thinking-literature-review`
- bytedance `deer-flow/systematic-literature-review`
- Imbad0202 `academic-research-skills/deep-research`
- PRISMA 2020

It adds a novelty gate, because the costliest research mistake is building on an idea someone has already published.

## 1. Write the protocol first

- **Question.** State it in the technical form: domain, method or intervention, comparison, metric.
- **Novelty claim.** Write the exact sentence you would put in the abstract, then the weaker claims it could be cut down to.
- **Scope and rules.** Fix the date range, languages, publication types, and the inclusion and exclusion criteria before searching.
- **Search strings.** Write down the exact strings you will run.

## 2. Search wide

- **Sources:**
  - arXiv;
  - Semantic Scholar or alphaXiv;
  - Google Scholar-style web search;
  - publisher sites (IEEE, ACM, MDPI, Springer, Frontiers);
  - PubMed when the topic touches the body;
  - patents (Google Patents, including CN, EP and US);
  - company product pages.
- **Languages.** Run at least one search in Chinese. Add Japanese and Korean when the field is strong there, which radar and wireless sensing are.
- **Search by the claim, not only by the method name.** Use synonyms, and neighbouring fields that hit the same question with different words. Vision gait, for example, studied "what identifies a walker" long before radar did.
- **Snowball** from the 3–5 closest papers: their references (backward) and the papers that cite them (forward).
- **Log every search:** source, date, query, hits, and what was relevant. A review that can't repeat its own search isn't systematic.

## 3. Screen and record reasons

- Screen title → abstract → full text.
- Record why each near-miss is excluded or only partially overlaps.
- Keep the records-to-reports-to-studies counts for a PRISMA-style flow.
- Never treat a search snippet as evidence. Open the abstract at least, and the full text for anything a verdict rests on.

## 4. Extract

Use one table row per paper with these columns:
- study and year;
- sensor or modality;
- subjects and sessions;
- what changed between training and testing;
- what was measured;
- main result;
- the limit that matters for our question;
- overlap with our claim: none, partial or full.

## 5. Synthesize

- **Group by theme, not paper by paper.** For each theme, state what is settled, what is contested, and what is missing.
- **Confidence on every statement:**
  - high: replicated and strong;
  - medium: plausible but limited;
  - low: single-source or early.
- **Separate** primary evidence, reviews, preprints, patents and vendor claims.

## 6. The novelty gate

1. **Find the 3–5 closest works and quote what each one actually did.**
2. **Line up our claim against them, component by component.** List what is already done, what is partly done, and what is missing.
3. **Apply the integration test.** If the "new" part is only combining known pieces, say so plainly. Then ask: does the combination answer a question none of the pieces can answer? If not, it isn't a paper.
4. **Pick a verdict:**
   - **done:** stop or pivot;
   - **partly done:** narrow the claim to the true gap;
   - **open:** go, with the closest works named as the baseline.
5. **Write down what the search could not cover** (paywalls, languages, unindexed venues). Never write "nobody has done this". Write "not found in [sources] as of [date]".

## 7. Verify before saving

- Check every citation: title, authors, year, venue and identifier.
- Never cite a paper for a claim it doesn't make.
- Mark preprints as preprints.

## Output

**File name:** `literature-review-<topic>-<YYYYMMDD>.md`

**Sections:**
1. question and protocol;
2. search log;
3. flow counts;
4. extraction table;
5. thematic synthesis;
6. novelty gate and verdict;
7. what the review could not cover;
8. references.

Plain language throughout.
