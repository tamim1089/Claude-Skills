---
name: article-outline
description: Takes an article from a rough idea to a final outline in eight steps, from one sentence, to short topics, expert wording, a wider frame, proofs in place of a "Limits" section, notes on every source, and a chained outline with a source for each topic. Use before drafting any article, blog post, essay or long explainer, when an outline feels thin, narrow or scattered, when the user says "outline", "what would the article be", "make it deeper", "make it universal" or "go further", and when rewriting an old post.
---

# Article outline

An outline gets good in versions, and each version fixes one thing. So make a short one fast, show it, fix the next thing, and keep every version in a file.

This comes from one article, a post about backdoors in AI models, outlined on 1 January 2027. It went from one sentence to 16 topics, then 47, 49 and 55. It is one case, so change a step when your article needs something else.

## The eight steps

| Step | What you do | Move on when |
|---|---|---|
| 1. One sentence | Say the whole article in one sentence, joined with *and*, *but*, *so* and *because* | each part follows from the part before it |
| 2. Short topics | Cut the sentence into a list, 5 words or fewer each, in everyday words | somebody outside the field can follow the list |
| 3. Expert wording | Keep the order and use the field's own terms. Test each topic as a claim while you do it | nothing is stronger than its source |
| 4. Wider frame | Collect all the cases you can find, and ask what every one of them needs. Build the outline again around that | every case has a place, and the old story is now one example |
| 5. Past the limits | For each limit, look for a proof or a method that goes further | each limit is now a topic with its conditions, or a proved fact in the part it belongs to |
| 6. Read and note | Read each source and write one note for it. Add the topics you find | each note says how much was read |
| 7. Chain and source | Give each topic what it starts from, the one thing it adds, what to show, and its source | no row starts from something the reader never got |
| 8. Compare | Check the new outline against the older ones | every old topic is kept, moved on purpose or dropped on purpose |

Small article: steps 1, 2, 3 and 7. Steps 4 to 6 are for work that should be complete or new.

## The same topic in each version

| Version | Topic |
|---|---|
| Everyday | You download a stranger's files |
| Expert | Downloaded models are untrusted input |
| Wider frame | What a downloaded model contains, and later: Who published these bytes |
| Final | starts from "a file somebody else wrote", adds "the name on the page does not prove who that is", shows one measured number, links one paper |

## Step 4, the one that changes most

The first outline follows the example you happen to have. Ours had four places inside one language model, because that was the model on the desk. Then we read a list of known attacks, which also had images, sound, radio and robots in it, and four places were too narrow.

So we asked what every attack needs. It needs a place, a way past the checks, a trigger and an effect. Those four became the parts of the article, and the first model became the example that shows all four.

To find the frame:

1. List the cases, one line each. Include the ones far from your example.
2. For each, write what had to be true for it to happen.
3. Cross out what only some of them share.
4. What is left is the frame. Three to five parts is easy to remember.
5. Try to break it with the strangest case. If you didn't check all of them, say that in the outline.

## Step 5, in place of a "Limits" section

A limits section at the end gives up. So take each limit and ask three things:

- **Has somebody proved a way past it?** Then it is a topic, and its conditions go beside it.
- **Has somebody proved it can't be passed?** That is also a result. Put it in the part where the reader needs it.
- **Does nobody know?** Then it is an open question with a first step.

Write what each proof needs. A proof without its conditions is a false promise.

## Step 6, the note for one source

```markdown
# Short name (authors, year)
- Paper and link, version, date
- Read: which pages, and what was skipped
- Kind: proof, experiment, built system or design

## What it says in one line
## The idea in everyday words
## The maths, with every symbol explained
## Pipeline, step by step
## Numbers, with model, data and unit
## What it assumes
## Use in the article: which topic, the chain, what to show
```

- Save each note right after reading. Long work gets cut off, and only files survive.
- Read an equation from the page image when the copied text looks broken.
- Search every number and quote in the source text before you trust the note.
- Open each link. Check that the paper is about what you cite it for.
- If a proof can run in a few lines of code, run it. A number you measured is the best example.
- An abstract is enough to choose a source. Read the paper before you use its number.

## Step 7, the final outline

One table for each part:

| # | Topic | Starts from | Adds | Show | Source |
|---|---|---|---|---|---|

Read down "Adds" and you should hear the whole argument. Then put these at the end: the rules for the draft, the claims that stay out, and what has to be read before writing.

## Check it

```sh
python3 ~/.claude/skills/article-outline/scripts/check_outline.py new.md --old old.md
```

It reads the tables, or the numbered lists when there is no table. It reports topics over 5 words, gaps in the numbering, dashes, links to files that don't exist, and old topics with no close match in the new outline. The last list is a guess from shared words, so read it yourself.

## What went wrong the first time

| Mistake | Do this |
|---|---|
| The user asked for a list and got paragraphs after it | Send the list. Everything else goes in the file |
| A section called "Limits" | Step 5 |
| "Some of these can't be found" was stronger than the proof | Write who can't find it, with what access, and under which assumption |
| A topic disappeared between two versions, and we noticed only after the final outline | Step 8, every time |
| Only the chat had the old versions | Save `outline-v1.md`, `outline-v2.md` and so on |
| A link in our own collection led to a paper about something else | Open every link in step 6 |
| The rewrite changed the title | The title is the author's. Ask first |

## After the outline

Work in a new file and leave the original alone. Ask before you write the full article. Then `thematic-progression` chains the sentences, `writing-pipeline` checks long teaching text, `visual-choice` picks the figures, and `ultimate-humanizer` reads the result. For a journal or conference paper use `paper-plan`.
