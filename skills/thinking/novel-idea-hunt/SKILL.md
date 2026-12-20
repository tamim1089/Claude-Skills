---
name: "novel-idea-hunt"
description: "Find project ideas that are non-obvious, widely useful and not already built: generate with named creative methods, then check prior art in several languages before showing any."
---

# Novel Idea Hunt

Adapted from Nous Research's creative-ideation skill (hermes-agent repo, MIT license: github.com/nousresearch/hermes-agent/tree/HEAD/optional-skills/creative/creative-ideation). Rewritten, with a prior-art check and a stricter bar added.

## When to use

The user asks for a project idea that is new or barely done, powerful, useful in many places, or understood by ordinary people. Also use it when the user says earlier ideas were obvious, already done, or generic.

## The bar every idea must pass

1. One plain sentence a stranger understands.
2. Many uses: the same core works for at least three different fields or groups of people.
3. International: the problem exists in many countries, not one market.
4. Not already done: the prior-art check (step 4) finds nothing doing the same core thing, or only research demos with no product.
5. Buildable: a small student team can make a first working demo in weeks, and there is a real first step.
6. A specific mechanism: say what is sensed, computed or changed, and how. "An app for X" fails this.

## Steps

1. Read the ask. Note the domain (software, hardware, research, product), the constraints, and everything the user rejected before. Treat "AI ideas" and "startup ideas" as ground where the obvious answer is almost always taken.
2. Write down the first 5 ideas that come to mind and drop them. In the answer, name them in one line as refused.
3. Generate with ONE named method, picked to fit the situation. Name the method and who it comes from.
   - First principles (physics tradition): list what the system must do at the base level, delete the parts that exist only from habit, rebuild from what is left.
   - TRIZ (Genrich Altshuller): state the contradiction ("we want X better, but Y gets worse") and apply an inventive principle such as splitting, doing it in reverse, doing it in advance, using a resource already present, or changing the medium.
   - Analogy and blending (Dedre Gentner; Fauconnier and Turner): take a mechanism that works in one field and move it to a distant field where nobody uses it.
   - Lateral provocation (Edward de Bono's "Po"): state an impossible or reversed premise, for example "Po: the phone has no screen", then pull a workable idea out of it.
   - Resource inventory: list sensors, signals or data already inside billions of devices that sit unused for some purpose, and ask what they could reveal.
   - Jobs to be done (Clayton Christensen): find a job people all over the world already do with a clumsy tool, and serve it directly.
   Generate 8 to 12 candidates with this one method.
4. Prior-art check, for every candidate, before showing anything:
   - Search the web in English plus at least two other major languages that matter for the field (for example Chinese, Arabic, Japanese, Spanish, Russian).
   - Search papers (arXiv, Google Scholar, ACM, IEEE), products and app stores, GitHub, patents, and hackathon showcases such as Devpost.
   - Label each one: Not found, Research only (papers or demos, no product), Early (a few small products), or Crowded (well-funded products exist).
   - Drop Crowded ones. Rank Not found and Research only first.
   - Never claim "never done". Say "not found in these searches" and list where you looked.
5. Self-critique each survivor: write the strongest reason it fails (physics, data, law, cost, or a big company could ship it next month). If that reason is fatal, drop the idea.
6. If fewer than 2 ideas survive, go back to step 3 with a different method.

## Output

Short and plain. No hype words, no slogans, no em dashes.

- One line: the method used. One line: the obvious ideas refused.
- 1 to 3 ideas. For each: the one-sentence pitch, the mechanism, three uses in different fields, the prior-art label with the closest existing work and a link, the main way it could fail, and a first step for this week.
- Mark one as the grounded pick.
- When the user picks one, stop generating. Help build it, and leave the key design decisions to the user.