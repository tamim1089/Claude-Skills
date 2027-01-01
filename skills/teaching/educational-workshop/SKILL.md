---
name: educational-workshop
description: Build a genuinely educational workshop or talk that teaches the universal recipe behind a topic — distilling a lot of information into one organizing principle, carrying the learner from intuition through to the real math, with substantive slides (visuals, diagrams, worked examples, equations) and never bulletpoint dumps or product-pitch labels. Use when the goal is understanding and transferable skill, not a quick demo or a marketing-style deck.
---

# Educational workshop

The job: make the learner able to *rebuild* the idea themselves, not just recognise it. A workshop
is finished when someone who attended could re-derive the core result on a blank page. Practical
hands-on parts serve that understanding; they are not the point by themselves.

This skill is a controller. It routes to skills you already have and adds the depth ladder. Load
the named skill when the step calls for it.

## The one rule

**Teaching is compression.** Find the single organizing principle — the "universal recipe" — that
generates all the specific cases, and teach *that*. A list of cases is what you give when you
haven't found the principle yet. If you can't state the recipe in one sentence, you don't yet
understand the topic well enough to teach it; go back and compress. (Load `conceptual-compression`.)

**Order of the explanation.** Chain the sentences with `thematic-progression`: start each one from what the reader just got, add one new thing, and start the next from that.

## Build order

1. **Find the recipe.** State, in one plain sentence, the general principle the whole workshop
   exists to install. Everything else hangs off it. (`conceptual-compression`)
2. **Map what's true.** List the load-bearing facts and the mechanism, each with a status
   (measured / derived / from a source / to-verify). No slide is built on an unverified "known".
   (`writing-approach`, `writing-pipeline`)
3. **Climb the depth ladder — teach the SAME idea three times, each deeper:**
   - **Intuition:** an anchor the learner already owns (a picture, a physical feeling, one real
     number). They should *feel* why the result is true before any symbol appears.
   - **Course-level:** the real mechanism — states, inputs, steps, outputs, the worked example in
     full. This is the body of the session.
   - **Rigor / math:** the actual equation or proof idea, each term named in plain words, derived
     in front of them, not asserted. This is what separates a real workshop from a talk.
   Do not skip the math because it's "too much" — skip the padding instead.
4. **Choose what goes on each slide.** One idea per slide. One real object: a diagram built from
   real data, a worked example, an equation, a screenshot of a real run — never a bulleted list of
   claims, never a performative label. If a slide could exist for any topic, it's slop; cut it.
   (`teaching-and-slides`, and `taste` to judge each slide by eye)
5. **Draft the narration as a developing argument,** where each part makes the next necessary —
   not a sequence of headings. (`organic-composition`)
6. **Add the practical as a confirmation, not the headline.** A hands-on step where the learner
   *predicts first*, then does it and sees the principle hold. It earns its place only by proving
   the recipe, not by being fun on its own.
7. **Test understanding.** End with one task the learner can only do if they got the recipe —
   a changed case they must reason through, not repeat.

## Bans (these make a deck look like a pitch, not a lesson)
- Bulletpoint dumps standing in for an explanation.
- Marketing/pitch labels ("powerful", "next-level", "game-changer", catchy session names that
  mean nothing). Load `humanizer`; say the real thing plainly.
- A number without its unit and status. A figure that isn't computed from real data.
- Skipping the derivation with "it can be shown".
- A slide that would fit any topic.

## Definition of done
The recipe is stated in one sentence; the idea is taught at all three depths; every slide carries
one real object; the joins read as one argument; and there is a task that proves transfer. Judge
the slides by eye (`taste` / project `slide-guard`), not just by checklist.
