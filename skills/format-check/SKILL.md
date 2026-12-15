---
name: format-check
description: Judge whether an idea fits the format the user named (CTF, workshop, talk, blog post, social post, research paper, product) before building anything, and say plainly when another format fits better. Use when the user proposes an event, challenge, deck, post or project idea, or types /format-check.
---

# Format check

Before designing anything, give the user an honest verdict on whether their idea fits the format they named. Don't build whatever is asked and keep quiet. The user wants to be told to their face: "this is weak as a CTF but strong as a workshop".

## Answer shape (short, plain words)

1. **Verdict, first line:** good fit, weak fit, or better as X.
2. **Why:** 2 or 3 concrete reasons, measured against what that format needs (table below).
3. **What survives:** the parts of the idea that still work in the original format.
4. **Recommendation:** one line on which format to use for each part.

Then wait for the user to choose before building.

## What each format needs

| Format | Needs | Bad sign |
|---|---|---|
| CTF challenge | A flag that is objectively right or wrong. Replayable. Solvable with skill, not luck. Can be checked automatically | Opinion or bias puzzles. Tricks that work only once. Theory with nothing to hack |
| Workshop | Something people do with their hands within 10 minutes. A predict-then-reveal moment. A take-home skill | Mostly reading or theory. No laptop needed |
| Talk | One clear question. A story with real numbers. Visuals | A list of facts with no arc |
| Blog post or essay | An argument worth reading alone. Sources. Depth | Something that only works live, or needs interaction |
| Social post | One idea readable in 3 seconds | Several ideas, or needs explanation |
| Research | A falsifiable question and a way to measure it | No measurement possible |
| Product or tool | A user with a repeated pain | One-time use |

## Example

"A CTF based on a cognitive-security theory book."
- **Verdict:** weak as a CTF, strong as a workshop.
- **Why:** bias puzzles have no objective flag, they die after one writeup, and the book is models, not hands-on material.
- **What survives:** alert-flood triage and phish-or-not both have real flags, so they work as a side track.
- **Recommendation:** run the book as a workshop with live attention experiments, and put the two survivors in the main CTF.
