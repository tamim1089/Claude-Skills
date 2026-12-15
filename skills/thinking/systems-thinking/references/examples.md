# Examples Catalogue

Every worked example, case, and illustration from the lecture, each tagged with the concept it
teaches. Use these when a user would benefit from a concrete analogy, or to check whether a claim
you're making matches how the field actually uses these cases.

---

## GE appliance plant — the three-year hiring cycle
**Illustrates:** structure generates behavior; one of the first system dynamics models.
A General Electric appliance plant showed a roughly **three-year boom-and-bust cycle in
employment** — mass hiring and onboarding, then mass quits, repeating. Rather than blame workers
or managers, Jay Forrester hand-coded one of the first SD models and found the *structure* of the
system produced the cycle. A founding demonstration that endogenous structure, not bad actors,
drives recurring behavior.

## WORLD2 and *The Limits to Growth*
**Illustrates:** modes of behavior vs point predictions; overshoot and collapse; the danger of
being misread.
Forrester's WORLD2 simulation (via the Club of Rome) modeled global resource dynamics and led to
the book *The Limits to Growth*. It applied **overshoot and collapse** to the whole earth and
argued we must manage shared resources more carefully. It is foundational **and** controversial —
because specific dates in it were later held up as failed forecasts. The correct reading: it was
never a point prediction of the future; it describes a **mode of behavior** and the **structure**
(finite resource renewal/regeneration) that can drive overshoot and collapse in shared resources.
Use it as the cautionary tale for anyone demanding precise forecasts from a systems model.

## Oil prices
**Illustrates:** the iceberg (events → patterns → structure).
Headlines ("drunk trader caused a spike," "OPEC rumors pull prices higher," "prices after tanker
attack") are **events**. Zoom out and a **boom-and-bust pattern** appears over years. Underneath
sits the **structure**: physical structure, information availability, and the mental models of the
actors. (Aside: the noise around the up-down pattern appears to grow over time.) Don't extrapolate
a single headline; get to the structure.

## The highway cut-off
**Illustrates:** the fundamental attribution error.
Someone cuts you off → *"screw that guy."* But when **you** cut someone off, it's because your kid
is throwing up at preschool and you have ten minutes — there's a rationality behind it. Same act,
opposite attribution. First instinct blames the person; discipline yourself to look for the
structural/rational explanation first.

## Ice cream and the murder rate
**Illustrates:** causal vs merely correlational.
Ice cream sales and murders rise together — but the driver is **average temperature** (warm
weather → more outdoor interaction → more incidents *and* more ice cream). A correlation with a
hidden common cause, not a causal link. Look for the in-between mechanism.

## The employee-skill service loop
**Illustrates:** a causal loop; reinforcing (positive-gain) feedback.
Employee skill → customer satisfaction → complaints → manager time resolving issues → manager time
coaching → back to employee skill. Nudge coaching time up and it comes back around *amplified* — a
reinforcing loop that runs away (in either direction). Full trace in `tools-and-diagrams.md`.

## Market attractiveness and competitors
**Illustrates:** a balancing loop.
Market attractiveness ↑ → competitors ↑ → product price ↓ → profits ↓. The loop pushes back
toward equilibrium. A cousin of the goal-seeking loop (system closes a gap to desired
performance).

## Greenhouse gases in the atmosphere
**Illustrates:** stocks and flows; the bathtub metaphor.
The atmospheric stock has exactly two levers: **increase net removal** or **decrease net
emissions.** No third option. The bathtub framing forces the debate onto the two flows.

## Interest rate
**Illustrates:** telling stocks from flows; don't trust a variable's name.
"Rate" suggests a flow; but an interest rate is a **price on money** — a sticky quantity — so it's
a **stock.** The label is misleading; define the variable, don't trust the word.

## The Beer Game
**Illustrates:** structure yields behavior; information alone doesn't rescue you.
A classic multi-echelon supply-chain simulation. The punchline: even people who have played
before — even professors who *teach* it, and even when given extra information at an MIT "beer
game championship" — still produce the same oscillating outcome. Because the underlying
**structure** is unchanged, behavior patterns are extremely hard to break. Paine's own research
extends the Beer Game toward algorithmic control of supply chains with delays (see below).

## Fishbanks
**Illustrates:** tragedy of the commons; imperfect but present information; a management flight
simulator.
An interactive simulation (originally a board game) where each participant runs a small deep-sea
and coastal fishing operation, aiming to catch fish and make money from a shared stock. It elicits
overexploitation of a common resource firsthand. In the Q&A, a team's fleet collapsed "too fast"
because they didn't grasp the underlying model — information is **imperfect but present**, and
some information beats none. Even players who know the dynamics in advance tend to reproduce the
outcome, because the structure persists. (See the Fishbanks exchange in `ideologies-and-qa.md`.)

## The Vasa
**Illustrates:** unintended consequences; "no side effects, only effects you didn't plan for."
A magnificent seventeenth-century warship built by the best designers of its day. Late in the
build, impressive-sounding additions were bolted on — a larger captain's lodge, more sails, more
cannons. The ship became **hydrodynamically unstable, tipped over on launch, and sank.** A vivid
lesson that local "improvements" ripple through the whole system; used in MIT's 15.872/15.873.

## En-ROADS
**Illustrates:** system dynamics for policy, not point prediction; eliciting shared mental models.
A climate policy simulator with a full climate model running underneath. Its purpose is **policy**
— letting people try levers and see the mode of temperature change — not precise forecasting. It's
used in conversations with government to **elicit mental models** and get people onto the same page
about climate action. (Paine's aside: he's "really bad at this one," i.e. fixing the climate is
genuinely hard.)

## Tom Fiddaman's UFO-sightings model
**Illustrates:** hypothesizing structure from observed behavior; playful modeling.
On the MetaSD site, a model of the **self-reinforcing nature of UFO sightings** — start from an
observed behavior and ask what structure could generate it, then build it. A good template for the
"structure generates behavior" reflex applied to any curious pattern.

## Paine's nonprofit performance-landscape research
**Illustrates:** structure can make certain goals *impossible*, not merely hard.
A stock-and-flow / compartmental model of nonprofit decision-making shows that nonprofits face
unique pressures for-profits don't. The striking result: under certain conditions it is not just
harder to be a nonprofit — it can be **structurally impossible** to hit certain kinds of goals.
Explains why nonprofit managers struggle under particular circumstances.

## Paine's multi-echelon supply-chain / inventory-oscillation research
**Illustrates:** system dynamics as a *mode of thinking*, using non-traditional tools.
Building on the Beer Game, this work pursues **algorithmic control mechanisms** for supply chains
with delays. Notably it uses **TensorFlow, Python, and optimization** rather than classic SD
diagramming tools — a demonstration that the field is defined by systems thinking, not by any
particular software.
