---
name: organic-composition
description: Adaptive controller for writing or revising technical lessons in my-notes. Use at chapter planning, section drafting, section-to-section joins, and substantive revision. Choose explanatory moves from the actual mechanism, evidence, and reader state instead of following a fixed prose template. Coordinate chapter-pipeline, capability-building, conceptual-compression, associative-scholarly-teaching, intellectual-connection, narrative-attention, book-prose, and compress-in-place.
---

# Organic composition

A writing controller, not a prose style and not an additional mandatory outline.

**Job:** Make the subject determine the form of the explanation. The reader must be able to construct, correct, and use a model of the subject. Writing changes the author's understanding of what must be explained, so content research, arrangement, drafting, and revision can send work back to one another. Never confuse fluent explanation with demonstrated understanding.

This skill operates **inside** the repo's established chapter pipeline, authoring contract, and source/figure rules. It selects intellectual moves; it never overrides evidence standards, safety, attribution, the beginner prerequisite, the figure workflow, or the mechanical lint. It does not pretend that a named writing theory is a validated AI algorithm. See `research.md` for source boundaries.

## The two live problems

While composing, manage two interacting questions.

**Subject problem:** What exactly happens? Under what assumptions? What evidence supports it? Which states, mechanisms, inputs, outputs, alternatives, edge cases, and scales are involved? What remains genuinely unknown?

**Reader problem:** What can this reader currently explain, predict, distinguish, calculate, or test? Which earlier example and terms are already available? What must be stated, shown, derived, or demonstrated? What can be inferred with reasonable effort? What false model is likely to arise?

A reader difficulty may reveal a subject gap. Investigating a subject gap may change the order of the explanation. Restructuring may expose a missing prerequisite. Follow that loop as required; do not publish the loops as a performative account of how thoughtfully the author worked.

There is no compulsory sequence of "hook, analogy, definition, history, example, takeaway." Every one of these may be useful, and any may be inappropriate. An excellent section may begin with a verified historical event, a real program state, a derivation, an exception, or a piece of evidence. The choice must have a reason in the material.

## Activation and repository context

- For a chapter or section: follow `chapter-pipeline`'s required authoring stages, but regard the pre-plan and skeleton as **revisable working hypotheses**. The source gathering, figure decisions, verified links, build, and definition of done remain obligatory. Read the authoring contract and prerequisite teaching documents as directed there.
- For a revision: fetch the **actual** previous section's ending, target section, and next section's beginning from `book/content/`, not merely the target file. Check `book/outline.md` and the chapter's current state. If the previous section does not exist, do not hallucinate it. Mark the join as pending.
- For a subsection: inspect at least the preceding two paragraphs and the material after it; headings must not be used as excuses to reset the explanation.
- For a conceptual or factual change: verify against relevant primary sources and implementations. Any derived example must be consistent with the underlying mechanism. Do not treat a polished rewrite as a verification.
- Keep any working notes short and disposable. Use `plan/` when the chapter pipeline requires an artifact. Do not turn an internal worksheet into reader-facing prose.

## The working method: adaptive, revisable decisions

### Find the real hinge

From actual evidence and the current model, locate what makes the next idea necessary. Examples of legitimate hinges:

- A path exists, but the device cannot yet know that path: discovery and route maintenance become necessary.
- An outcome contradicts a learner's current prediction: inspect the mechanism that produced it.
- A simple model succeeds until a specified failure condition: extend the model at exactly that boundary.
- Two algorithms optimize different functions: specify the functions and construct a discriminating example.
- A formula predicts a value, but it is unclear where one term comes from: derive that term.
- Two things appear analogous: inspect the shared structure **and where the analogy breaks**.
- A known mechanism is revisited in a new environment: show the new consequence, not a recycled definition.

If no hinge is justified, do not invent suspense. A direct, factual transition is better than a fictional gap. Sometimes the correct move is to stop, reorder, or remove a topic.

### Maintain a reader-state hypothesis

Before and during composition, know the **concrete** working model available to the reader: named entities, the currently pictured system, notation, assumptions, past observations, and capabilities already established. These are hypotheses about a representative reader, not proof that every reader understood.

For each new technical demand, make a local judgment:

- **Already established:** use it without re-teaching or ceremonially reminding.
- **Derivable now:** give enough context for the reader to infer it; check that the inferential jump is fair.
- **New and necessary:** provide the needed observation, distinction, example, figure, derivation, or definition.
- **Not necessary now:** defer it without teasing or diluting the current claim.
- **Unsupported:** research or qualify it; do not fill the gap with plausible prose.

Do not always choose "more explanation." Redundant explanation costs attention and can hurt readers whose knowledge is already sufficient. Do not always choose less either. A compressed derivation that hides the causal step is a failure.

### Choose the next move from the material

Ask what single move would most improve the reader's model **here**, not what section a generic course template expects next. Possible moves include computing an actual value, following a packet or state transition, introducing a figure at the correct abstraction, recovering a historical reason for a design choice, checking a contrary case, distinguishing near-neighbor concepts, returning to an earlier concrete object with a new interpretation, or giving the reader a meaningful thing to predict.

Use existing skills *selectively*:

- `capability-building`: when the reader's target capability or prerequisite is unclear.
- `conceptual-compression`: when the material has no organizing principle or includes irrelevant branches.
- `associative-scholarly-teaching`: when a verified historical, technical, empirical, or cross-domain detour explains the central subject better.
- `intellectual-connection`: when a design decision expresses a real and verifiable tradeoff, not an invented philosophical revelation.
- `narrative-attention`: when real evidence can create a productive question and its explanation can follow naturally, never as manufactured suspense.
- `book-prose`: for natural voice, clarity, source/figure rules, and measurable writing tells.
- `compress-in-place`: when a finished passage repeats or pads; retain any information on which later comprehension depends.

These are tools, not quotas. Do not require one detour, one callback, one historical aside, or one "surprise" in every section.

### Let explanation change the outline

If the draft exposes an incorrect assumption, missing edge case, unsourced claim, bad dependency, or an example that does not support the intended generalization, return to research or the skeleton. It is valid to split, merge, or reorder subsections and relocate figures. The outline is a coverage constraint, not a script for prose.

A local change that improves one paragraph but breaks the chapter's concept progression is not an improvement. Read both seams again after restructuring.

## Section boundaries: carry the intellectual state across

A heading is for navigation. It does not reset the reader's memory or authorize a generic introduction.

**Before writing the first paragraph after a heading:**

1. Locate the final claim, calculation, observation, or unresolved technical problem in the preceding section.
2. Identify what the reader now **knows**, including actual variable names, mechanisms, and assumptions.
3. Decide what the new section contributes that could not already be explained.
4. Write the opening so that contribution grows from the preceding material. The exact phrasing may be direct, implicit, interrogative where genuinely necessary, or example-driven; never force a transition formula.
5. Temporarily hide the heading and read the two passages continuously. If the join fails, repair the **conceptual dependency or ordering**, not merely the conjunction.

Reject semantic resets of the form "A shortest-path calculation gives a router a possible way to reach a destination" when the previous passage already calculated paths. A better continuation begins with an actual unresolved constraint of that calculation, such as how an individual router acquires a current view of the graph. But **verify the chosen protocol**: OSPF-style link state, distance vector, and BGP do not all share the same knowledge or route-selection model. Do not create a fake continuity by attaching the previous example to a technically wrong claim.

No generic opener, explanatory throat-clearing, "now let us", self-announced importance, stock contrast, or one-sentence performance of significance. Do not ban normal short sentences or ordinary definitions when they genuinely perform work.

## Directness and indirection

Decide based on the *inferential cost* of the step, not a writing rule:

- **Say directly:** facts that define the model; safety-critical limitations; assumptions; surprising but consequential differences; calculations whose missing intermediate step would confuse; uncertainty and conflicting evidence.
- **Let the reader infer:** straightforward implications of the just-demonstrated mechanism; why an actually useful example matters; emotional emphasis; conclusions the reader can derive without new background.
- **Demonstrate rather than declare:** a mechanism with observable states; a claim about capacity, failure, or optimization; a misconception that a concrete counterexample can dissolve.
- **Return without restating:** when the same object, graph, command, or equation is being used under a new constraint.

Neither explicitness nor implicitness is inherently more intelligent. The criterion is accurate mental-model construction at an appropriate effort.

## Review loops, not cosmetic polishing

Use three independent questions and go back to the earliest defective layer:

**Truth:** Is each load-bearing claim evidenced or correctly derived? Have scale, conditions, direction, temporal state, and counterexamples been handled? Are sources and captions real? Is a protocol-specific fact being sold as a general rule? Fix the mechanism or source before the wording.

**Learning:** Can a reader predict or explain a changed case without parroting the passage? Are prerequisites present at the point of need? Did the example actually distinguish competing models? If not, change the example, exposition, and possibly ordering.

**Composition:** Does the section move as one developing idea? Do paragraphs carry given information into genuinely new information without repetitive summaries? Would the structure survive hiding headings? Are detours earned? Are short, dramatic drops, formulaic contrast, arbitrary three-part lists, repeated conclusions, and self-commentating pedagogy removed? If not, restructure before line-editing.

**Voice (after the three above):** Read the passage aloud, then ask what still sounds machine-made, list it, and fix it. Check paragraph and section shape, not only words:
- Every paragraph built the same way, or ending on a quotable line.
- References stacked back to back, each opening with a name and a date.
- An image or analogy followed by a sentence explaining it.
- Analogies that match surface attributes instead of relations (see `intellectual-connection`).
- Systems doing human actions to hide the actor ("the data tells us", "the protocol decides").
- Atmosphere standing in for an event ("the terminal went quiet").
- "Not X, but Y" contrasts, lists of three chosen for rhythm, short dramatic openers, colon reveals.

After any style fix, re-scan the whole section for the pattern the fix may have created. Replacing one tic with another is the most common failure of revision.

When a review exposes uncertainty, make a **decision**: verify, derive, demonstrate, move, cut, or qualify. Repeatedly stating that a revision is "deeper" is not revision.

### Truth about people

Never invent the author's experiences, memories, or opinions to make a passage feel personal, and never attribute a quote, date, or claim to a real person without checking it. A first-person scene must have happened. A historical line must be verified or paraphrased. An invented intimacy cannot do the work that one real detail does.

Do not claim to have run a build, checked all links, viewed a figure, or tested reader comprehension without doing so.

## Small practical example

Prior text has compared R1–R3 directly against R1–R2–R3 and assigned costs to both paths. The next subject is routing information.

**Rejected:** "A shortest-path calculation gives a router a possible way to reach a destination." This repeats the previous material and restarts at the textbook title.

**Candidate continuation:** "The costs in that calculation were available because we supplied the whole triangle. R1 cannot choose a route using links it has not learned about, and the graph it knows may also be out of date after a failure. A link-state protocol such as OSPF distributes link information so participating routers can calculate paths from their topology databases. The next-hop decision belongs to a later step: a calculated path must be translated into an installed route and used by forwarding."

This is an *illustration*, not a universal transition template; protocols, topology, metrics, and learning stage determine the real opening.

## What to leave behind

Deliver the actual lesson, evidence, verified figures, and tested changes. Do not expose this controller as extra headings in the reader's book. In working artifacts keep only the evidence decisions, conceptual join, unresolved gaps, significant alternatives rejected, and checks actually performed.

To learn this craft rather than merely imitate its vocabulary, review `casebook.md` (cases A to H on development, I to P on composition tells). To distinguish scholarship from our engineering adaptation, read `research.md`. For a fair evaluation instead of self-praise, use `planning/21-organic-composition-pilot.md`.

**Success means the reader can understand and use the mechanism, while the prose moves naturally because the material itself supplies the connections.**
