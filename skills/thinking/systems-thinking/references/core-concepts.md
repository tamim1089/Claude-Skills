# Core Concepts

Contents:
1. Open-loop vs closed-loop thinking
2. What is a system? (and where the boundary goes)
3. Structure generates behavior
4. The fundamental attribution error
5. The basic assumption about people
6. The iceberg: events → patterns → structure
7. Why mental models are so hard to change
8. The philosophy of simulation
9. System dynamics as *applied* systems thinking

---

## 1. Open-loop vs closed-loop thinking

The familiar problem-solving picture is a straight line: **identify the problem → gather data →
evaluate alternatives → select a solution → implement it.** (It's a simplified cousin of Lean
Six Sigma's DMAIC.) Stated abstractly: you have a *goal*, you make a *decision*, the decision
*changes the state of your system*, done. This open-loop story is comfortable and incomplete.

Every one of those steps is embedded in a larger system that bites back:

- When you change the state of the system, **your own future decisions change** — you now manage
  the process differently day to day.
- Your **goals change** — having hit the old target, you set a new one.
- You produce **"side effects"** — you were tuning one process but you touched others.
- **Other actors change their decisions** — a supplier, an order stream, a teammate now responds
  to the new state of the system.
- And none of this is instantaneous. There are **delays after delays after delays**, so a choice
  you make today loops all the way back around and affects the very input you started from.

That returning arrow — from the consequences back to the original decision — is the whole game.
**No decision you make exists in isolation; no process you affect exists in isolation. The only
thing that differs is where you draw the boundary of your system.** Hence the field's blunt
reframe: **there are no such things as side effects, only effects you have not thought about
yet.** Systems thinking is the discipline of *closing that loop* on purpose.

## 2. What is a system? (and where the boundary goes)

**A system is any set of interdependent parts with a common purpose.** "Common purpose" is a
deliberate caveat: apply interdependence with no limit and your "system" becomes every atom in
the universe, which is useless. So you must **draw a boundary** — first define a purpose, and
then the system is all the parts that matter *for that purpose.*

Social and economic systems, in particular, are:

- highly complex,
- dynamic,
- **tightly coupled** (move one thing and you can trace an effect somewhere else),
- **governed by feedback** (a decision affects something that later affects that same decision),
- non-linear,
- run on **limited information**, and
- shot through with **ambiguity**.

And they are typically *more* complex than the physical systems humans design — which is exactly
why people underestimate them.

## 3. Structure generates behavior

If you spend five minutes in any room of system dynamics people, someone will say **"structure
generates behavior."** It is the field's core claim. It means: the actions people take are
possible, feasible, and rational *because of the universe they exist in*. Behavior is downstream
of structure.

Crucially, **"structure" is not just physical structure.** It includes the structure inside
people's heads — the rule by which a person takes an input and produces an output. A control-
theory analogy from the lecture: imagine tiny PID controllers floating around, each taking
inputs and emitting outputs. The catch is that figuring out *what* those inputs and outputs are,
and *how* a given person converts information into a decision, is genuinely hard and **must not
be casually assumed away.**

The practical upshot pairs with principle #1 in the SKILL: when behavior is bad, the leverage is
almost never in exhorting the individual to behave differently inside an unchanged structure. It
is in changing the structure.

## 4. The fundamental attribution error

Our first instinct is to **blame the people, not the system.** The lecture's example: on the
highway, someone cuts you off — instant reaction, *"screw that guy, what is wrong with that
person."* But when *you* cut someone off, it's because you just got a call that your kid is
throwing up at preschool and you have ten minutes to get there — so you do it apologetically and
zoom off. Same act; when it's you, there's an underlying rationality; when it's them, you assume
a character defect. (Maybe they really are just bad at driving — but assume the rational
explanation first.)

This is a decision-making fallacy the field actively works to overcome, and it loops straight
back to *structure generates behavior*: the structure of the system matters more than the
apparent character of the actor.

## 5. The basic assumption about people

Written on the whiteboard of the MIT group, and one of the first things Paine saw when he joined:

> **"We believe that everyone in this community is intelligent and capable, cares about doing
> their best, and acts with integrity, and wants to learn."**

Treat it as an operating assumption about *every* person you sit down with, not a nicety. Once
you genuinely assume the people are rational, caring, and doing what they think is best with the
information they have, the conclusion is forced: **it is not the person you need to change, it is
the system they are operating in.**

## 6. The iceberg: events → patterns → structure

Three layers, from most to least visible:

- **Events** — the most visible. Individual data points and headlines.
- **Patterns of behavior** — the same kind of event recurring; a shape over time.
- **Structure** — the system underneath that *generates* the pattern.

Worked example — **oil prices.** The headlines are events: "Drunk trader caused a spike in oil
prices," "Oil prices keep falling — this is why," "OPEC rumors pull oil prices higher," "tumbling
oil prices," "oil prices after tanker attack." Don't extrapolate a single event into a line.
Step back and the *pattern* appears: a stereotypical **boom-and-bust** — up, down, up, down, over
years. (Paine's aside: the *noise* around that up-down pattern looks like it grows over time,
which is itself interesting.) And beneath the pattern is the *structure*: the physical structure,
the information available to actors, and the **actual mental models of the actors** in the
process. Always try to get down to the structure layer — that's where the leverage is.

## 7. Why mental models are so hard to change

A tempting shortcut: just *tell* people to consider feedback and to incorporate the information
around them, and their behavior will fix itself. It won't. **It is incredibly difficult to learn
and change in a dynamically complex environment.**

The single biggest reason called out in the lecture is **limited information and time delays.**
People can only make the decisions that their information and their structure allow. To expect a
person to act as if they could see the whole system and all its delayed consequences is to expect
them to be **omniscient**, which no actor inside a large system can be. This is why simulation and
model-building — not lecturing — are the tools of choice for changing mental models.

## 8. The philosophy of simulation

Simulation is bread-and-butter for the field, for three reasons:

- **It's cheaper and faster than reality.** Simulating a social process — and its tweaks,
  impacts, and effects — beats running the experiment on real people, which takes forever and
  tends to make people grumpy.
- **It improves mental models** by confronting people with the consequences of their own
  assumptions.
- **It's a teaching tool** — a self-contained model can show a person that their mental model is
  perfectly rational *and* that, placed in a larger context, it produces feedback they didn't
  anticipate.

The essential caveat, worth burning in: **the purpose of a simulation is not to be right.**
*Being right is not the same as being useful.* It is easy to sink endless hours making a model
match a reference data series as closely as possible; the goal instead is to **identify the
high-leverage policy choices** — the parts of the multi-loop structure that actually move the
outcome you care about — not to reproduce the physical universe point-for-point. Companion
refrain: **"all models are wrong, but some models are useful."**

## 9. System dynamics as *applied* systems thinking

Tying it together: the MIT System Dynamics Group is best understood as **applied systems
thinking.** System dynamics is not fundamentally a single method or a single model type. It is
the practice of taking the concepts of systems thinking and applying them — with whatever tools
fit — to produce outputs that improve some real social system. The compartmental (stock-and-flow)
model is the field's most famous tool and its historical first choice, but it is a tool, not the
field.
