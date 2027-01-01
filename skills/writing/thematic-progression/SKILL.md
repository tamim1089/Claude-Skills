---
name: thematic-progression
description: Chains sentences so each one starts from what the reader just got and adds one new thing (linear thematic progression, old to new). Use for every piece of text, in every conversation - chat replies, blog posts, scripts, voice-overs, slides, papers, lessons, emails. Use it when drafting, and again when text feels jumpy, dense, hard to follow or written by a machine, or when the user says "make it flow", "explain it clearly" or "talk like a person".
---

# Thematic progression

Every sentence has a start and an end. The start is something the reader already has, and the end is the new thing. That new thing then becomes the start of the next sentence, and the reader can tell why each one is there.

## The pattern

| Starts from | Adds |
|---|---|
| a model file | it has two parts |
| the first part | the numbers |
| the other part | the template |
| the template | it's a script that runs on every message |
| that script | anyone who uploads the model can change it |
| that risk | compare it with the original before you run it |

Read down the right column and you have the argument. Read down the left and every row was given by a row above it.

## How to write with it

1. **List the new things first**, in the order the reader needs them. One per line.
2. **Write each sentence from the last new thing to the next one.** One new thing per sentence.
3. **Use the same word for the same thing.** If it was "the template" before, it's "the template" now. A new word makes the reader check if it's a new thing.
4. **Join with the word that says how they connect.** And adds, but turns, so follows, because explains, now moves on.
5. **Show the thing, then name it.** "There's another part, and that's the template."
6. **Use verbs that can be pictured.** Contains, goes through, separates, breaks.

## The other ways to move

Going straight down the chain forever gets tiring, and some ideas need a different shape. František Daneš described four.

| Move | Shape | Example |
|---|---|---|
| Linear | the end becomes the next start | It has a template. The template is a script. |
| Same start | several sentences about one thing | It labels your text. It marks the code. It splits the two prompts. |
| Split | one end holds two things, then each gets its turn | It has two parts. The first is... The other is... |
| From one big topic | each start is a piece of a topic the reader knows | Loading is slow. Memory is tight. The disk is full. |

Change the shape when the content changes shape.

## How to check

Make the two-column table for the text, one row per sentence. Long text gets one row per paragraph first, then sentences for the parts that feel wrong. For each row ask:

- **Where did the left side come from?** Point at the row. If nothing above gave it, there is a jump. Add the missing step, move the sentence, or cut it.
- **Is there one thing on the right?** If there are three, split the sentence.
- **Does anything later use the right side?** If not, it's a side trip. Cut it, or move it after the main line is finished.
- **Would swapping two rows change anything?** If not, they are a list, so write them as one.

Do this by reading, because counting shared words does not work. I tried it on 1 January 2027 and a clear 90-second talk scored 59%, a dense 26,000-word post 57%, and the same sentences in random order 53 to 56%. One rough sign did separate them: 13 of 19 sentences in the talk opened with and, but, so, now or otherwise, against 154 of 1,186 in the post. Treat that as a hint. Adding "so" between two sentences that don't connect makes the text worse.

## Example: finding the jump

A draft on the chat template went like this:

| Starts from | Adds |
|---|---|
| the scanners | they said the file is fine |
| what makes this possible | a pickle mixes data and orders |
| **SQL injection** | the database can't tell you from the query |
| **American phones** | a 2600 Hz tone opened the line |
| **the template** | it sees the whole conversation |

Three starts were never given to the reader. The two side trips also lead nowhere, because the last row goes back to the template as if they weren't there. So the template rows go together, and one comparison can stay after them for people who want it.

## When to break it

- **The first sentence** has nothing before it. Start from something the reader already believes.
- **Chat replies** give the answer first, and then chain the reasons from it.
- **A new topic** needs a clean start. Say that it's new.
- **Lists, steps and reference tables** are looked up, so they don't need a chain.
- **Loose talking words** like "for the most part" can stay in casual text. They don't break the chain.

A perfect chain can still be wrong or boring. This only makes the order easy to follow, so check the facts separately.

## Sources

- Daneš, F. (1974), *Functional Sentence Perspective and the Organization of the Text*. The four types, as quoted with page numbers (108-109) in [this 2019 paper](https://files.eric.ed.gov/fulltext/EJ1304963.pdf). The original was not read, because the online copy is gone.
- Clark, H. and Haviland, S. (1977), [Comprehension and the Given-New Contract](https://web.stanford.edu/~clark/1970s/Clark,%20H.H.%20_%20Haviland,%20S.E.%20_Comprehension%20and%20the%20given-new%20contract_%201977.pdf). 16 people read "The beer was warm". It took 835 ms when the sentence before had mentioned beer, and 1,016 ms when it had only mentioned picnic supplies.
- Gopen, G. and Swan, J. (1990), [The Science of Scientific Writing](https://www.cs.columbia.edu/~djhsu/coms6998-f17/science-of-writing.pdf). Old information goes at the start of the sentence, and the new information to stress goes at the end.
- The talk that started this: [Edward Honour on chat templates](https://www.instagram.com/reel/DgQRiO2M4ua/).
