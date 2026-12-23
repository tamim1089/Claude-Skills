---
name: systems-thinking
description: >-
  Apply systems thinking and system dynamics (the MIT / Jay Forrester tradition, as taught by
  John Sterman's group) to reason about complex, dynamic problems — especially ones involving
  people, organizations, markets, policy, supply chains, ecosystems, or any behavior that
  changes over time and loops back on itself. Use this whenever a user is diagnosing why a
  system behaves the way it does, why a fix isn't working or is backfiring, why something
  oscillates / booms-and-busts / overshoots-and-collapses, or wants to map feedback loops,
  causal loop diagrams, stocks and flows, delays, leverage points, or unintended consequences
  — even if they never say the words "system dynamics." Reach for it especially when someone is
  tempted to blame an individual for a systemic problem, when someone treats correlation as
  causation, when someone wants a point prediction from a messy social system, or when someone
  asks for a systems-level model, a causal/stock-and-flow analysis, or where to intervene.
---

# Systems Thinking & System Dynamics

This skill encodes an MIT IAP overview lecture on system dynamics by James Paine (System
Dynamics Group, MIT Sloan). It gives you a way of *thinking* about dynamic problems, plus the
concrete diagramming tools the field uses. The detailed material — every example, every side
note, the full Q&A, the ideologies, the history, and the resources — lives in `references/`.
Read the relevant reference file when a task calls for that depth; the body below is enough to
work from.

## The one distinction to hold onto

**Systems thinking** is the concept and the field. **System dynamics** is a specific method set
(causal loop diagrams, stock-and-flow / compartmental models, simulation) that grew out of it.
They overlap and bleed into each other but are subtly different. A one-sentence gloss from the
lecture: *system dynamics is control theory applied to social systems* — i.e. **applied systems
thinking**. Do not confuse the field with its most famous tool: system dynamics is a **mode of
thinking**, not "stock-and-flow diagrams." (`references/history-and-resources.md`,
`references/ideologies-and-qa.md`.)

## When to reach for this

- A problem is dynamic (changes over time) and the parts affect each other.
- A well-intentioned fix produced side effects, backfired, or wore off.
- Behavior oscillates, cycles, booms and busts, or overshoots and collapses.
- Someone is blaming a person when the *structure* they operate in may be the real driver.
- Someone is treating a correlation as if it were causal.
- Someone wants leverage points, a policy analysis, or a model of "why this keeps happening."
- Someone wants a precise point prediction from a social system (help them reframe — see Limits).

## Non-negotiable principles (the ideologies)

These are the load-bearing beliefs of the field. Apply them as lenses, not slogans. Fuller
treatment and the stories behind each are in `references/core-concepts.md` and
`references/ideologies-and-qa.md`.

1. **Structure generates behavior.** People's actions are possible, feasible, and *rational*
   given the system they sit in. "Structure" is not only physical plumbing — it includes the
   structure inside people's heads (how they turn an input into a decision). If you want
   different behavior, change the structure, not the person.
2. **There are no side effects — only effects you haven't thought about yet.** No decision or
   process exists in isolation; the only thing that varies is where you draw the system
   boundary.
3. **Resist the fundamental attribution error.** The first human instinct is to blame the
   people and not the system. Assume the opposite first. (Highway example in the references.)
4. **The basic assumption about people.** Assume everyone is intelligent, capable, cares about
   doing their best, acts with integrity, and wants to learn. Once you accept that, the thing to
   change is the system they're in, not them.
5. **A model's job is to be useful, not right.** "Being right is not the same as being useful."
   "All models are wrong, but some models are useful." Aim at the high-leverage structure that
   moves the outcome you care about, not at matching reality point-for-point.
6. **Predict modes of behavior, not points.** System dynamics is a poor precise predictor of the
   future. It is good at identifying *modes* (oscillation, overshoot, boom/bust) and the pieces
   of structure that shift those modes. Push point predictions far enough out and they become as
   wrong as possible.
7. **Causal, not merely correlational.** A link earns an arrow only if moving one thing moves the
   other *consistently, every time, all else equal.* If the sign can flip depending on
   circumstances, that's the signal a hidden mechanism sits in the middle and the link must be
   split into more structure. (In social systems, "causal enough for my purpose" is the honest
   standard — see the causality Q&A.)

## How to actually apply it

When a user brings a dynamic problem, work it roughly like this. It is a **spiral, iterative**
process, not a pipeline — expect to loop back and revise as new structure appears. The
diagramming mechanics (polarity rules, loop types, stock/flow tests) are in
`references/tools-and-diagrams.md`.

1. **Name the variable you care about.** Literally the whiteboard move: put the thing of
   interest (CO₂ in the atmosphere, staff quitting, inventory swings, price) in the middle.
2. **Ask what pushes it up or down.** Add each driver, draw an arrow to the variable, and label
   the arrow **+** (moves the same direction) or **−** (moves the opposite direction).
3. **Close the loops.** Keep following the arrows outward and *back around*. The whole point of
   systems thinking is to close the open loop — trace how downstream choices feed back to the
   starting point. Watch for the actor's own decisions, other actors reacting, and shifting
   goals, all feeding back.
4. **Classify each loop.** A loop is either **reinforcing** (self-amplifying; runs away) or
   **balancing** (self-correcting; returns toward a target — e.g. a goal-seeking loop closing a
   gap to desired performance). Determine it by tracing a nudge around the loop, or quickly by
   counting minus signs: **even/zero → reinforcing, odd → balancing** (only reliable if you
   labeled every link correctly).
5. **Separate stocks from flows.** A **stock** is anything with *memory* — it accumulates and
   can't change instantaneously (people employed, units in inventory, gas in the atmosphere). A
   **flow** is the rate that fills or drains it. Use the bathtub test: you can only change what's
   in the tub by changing an inflow or an outflow. (An interest rate is a rate or parameter, not a stock; accumulated interest or a balance may be a stock.)
6. **Put delays where they belong.** Nothing happens instantaneously. Delays between a decision
   and its feedback are a primary source of oscillation, overshoot, and people "learning the
   wrong lesson." Limited information + time delays is why smart, rational actors still produce
   bad system behavior — expecting otherwise is expecting omniscience.
7. **Find the leverage, not the forecast.** Identify the few pieces of structure or policy that
   actually shift the mode of behavior. That is the deliverable — not a number for next quarter.
8. **Iterate against reference modes.** A *reference mode* is an observed pattern ("given these
   inputs, this actor made this decision and produced this output"). Reproduce one, then add
   another; when a new one won't fit, add structure and rework. Don't try to swallow every story
   at once — model one, then the next, then unify. Simulation (mental or software) is how you
   check whether your structure actually produces the behavior you're claiming.

Throughout, **elicit mental models**: assume the actor is rational, and reconstruct *why* their
choices make sense given their information and their structure, before judging the outcome.

## Meadows-inspired intervention ladder and system traps

Map an observed problem to candidate interventions. The ordering below is a heuristic from relatively shallow to potentially deeper influence, not a guarantee that the deepest intervention is feasible or appropriate.

| Intervention | Diagnostic question |
| --- | --- |
| Parameters | Which threshold, capacity, or rate is wrong? |
| Buffers | Is the stock too small to absorb variability? |
| Stock-and-flow structure | Do physical pathways or capacities create constraints? |
| Delays | Does feedback arrive too late for stable decisions? |
| Balancing loops | Is corrective capacity sufficient for disturbances? |
| Reinforcing loops | What amplifies success or failure? |
| Information flows | Who needs information that is missing? |
| Rules | What permissions, incentives, or constraints shape behavior? |
| Self-organization | Can actors alter the structure safely? |
| Goals | What does the system actually optimize? |
| Paradigms | Which assumptions define the system's goals and rules? |
| Transcending paradigms | Can alternative frames be evaluated rather than treated as absolute? |

Diagnose recurring traps: policy resistance (opposing loops), tragedy of the commons (individual incentives deplete shared stock), drift to low performance (eroding standards), escalation (reinforcing competition), success to the successful (resource concentration), shifting the burden (symptom treatment weakens root capacity), rule beating (gaming metrics), and seeking the wrong goal (proxy displaces purpose).

**Procedure:** identify the problematic behavior over time; draw bounded causal hypotheses, including stakeholders and delays; locate the loop and its trap; propose one shallow and one structural intervention. Predict intended and unintended responses, estimate cost, risk and time to feedback, and compare to a baseline. Pilot the reversible option where feasible. Monitor outcome and side effects, not merely activity. Causal arrows are hypotheses until supported; signs can depend on operating conditions. Don't assume every actor shares a goal or behaves honestly. Never infer that a deeper intervention must be better.

Source: Donella Meadows, [Thinking in Systems](https://www.chelseagreen.com/product/thinking-in-systems/) and [Leverage Points](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/). For structural validity use [model-stress-testing](../model-stress-testing/SKILL.md); for mechanisms use levers 110–113 and 120.

## What this skill is *not* for

Precise point prediction of a social system. If a user wants "what will the price be on
March 3rd," steer them toward the mode of behavior and the leverage instead, and be honest about
the limits — this is exactly the lesson the field drew from *The Limits to Growth* being
misread as a set of dated forecasts.

## Reference map

Read the file that matches the depth the task needs:

- **`references/core-concepts.md`** — open-loop vs closed-loop thinking, what a system is and
  where its boundary goes, structure-generates-behavior in full, the fundamental attribution
  error, the basic assumption, the iceberg (events → patterns → structure), why mental models
  resist change, and the philosophy of simulation.
- **`references/tools-and-diagrams.md`** — causal links and polarity, causal-vs-correlational,
  reinforcing and balancing loops (with the worked examples and the count-the-minuses rule),
  stocks and flows, the hydraulic/bathtub metaphor, and the spiral modeling process with
  reference modes.
- **`references/examples.md`** — a catalogue of every example in the lecture (GE hiring cycle,
  oil prices, the highway, ice cream & murder, the employee-skill loop, market attractiveness,
  greenhouse gases, interest rate, the Beer Game, Fishbanks, the Vasa, En-ROADS, and Paine's own
  research), each tagged with the point it makes.
- **`references/ideologies-and-qa.md`** — the field's refrains and the full audience Q&A,
  including the causality debate, the physics-student exchange on whether causality even exists,
  the correlation-vs-causation-in-social-systems discussion, the "when is a problem too complex
  for this" answer, and the Fishbanks / Beer Game "was information withheld" exchange.
- **`references/history-and-resources.md`** — Jay Forrester and the origins in control theory,
  the founding cases, the MIT group and its people, the MIT courses (15.871/872/873), and the
  full list of books, articles, websites, and software (Vensim, Stella, NetLogo, En-ROADS).
