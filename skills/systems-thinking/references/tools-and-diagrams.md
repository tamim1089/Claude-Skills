# Tools & Diagrams

The concrete mechanics of system dynamics modeling. Remember the framing from the SKILL: these
tools serve a *mode of thinking*; the field is not the diagrams.

Contents:
1. Modeling is a spiral, and reference modes
2. Causal links and polarity
3. Ambiguous polarity means missing structure
4. Causal, not merely correlational
5. Building a causal loop
6. Reinforcing loops
7. Balancing loops (and goal-seeking)
8. How to tell which kind of loop you have
9. Stocks and flows
10. The hydraulic (bathtub) metaphor
11. Telling stocks from flows (with the interest-rate trick)

---

## 1. Modeling is a spiral, and reference modes

System modeling is **iterative** — a spiral, not a pipeline. There is no right answer at the
start, only an answer good enough to address the problem you care about. Building a model is
itself an attempt to *close the loop*.

Work against **reference modes.** A reference mode is an observed pattern of behavior you can pin
down: *this actor, given these inputs, made this decision and produced this output.* The loop:

1. Pick one reference mode. Build a model that reproduces it.
2. Add a second reference mode. Does the existing structure produce it too?
3. If not, add structure. New structure may feed back and force you to rework from the start.

When you interview real people you may get "six different stories describing three different
outcomes across two possible modes of behavior." Don't try to absorb all of it at once. **Pick
one, model it; pick another, model it; then see how they overlap** and unify them. All the while
you run sensitivity analysis, test, and **update your own assumptions and mental models** about
what the problem even was.

## 2. Causal links and polarity

A **causal link** says: if one thing changes, another thing changes. Mark each with a sign.

- **+** the two move in the *same* direction (more of A → more of B).
- **−** they move in *opposite* directions (more of A → less of B).

Worked links from the lecture:

- Production **+→** Inventory (more production, more inventory). Shipments **−→** Inventory (more
  shipments, less inventory).
- Salesforce **+→** Orders booked (more salespeople, more orders). Price **−→** Orders booked
  (higher price, fewer orders).
- Births **+→** Population. Deaths **−→** Population.

## 3. Ambiguous polarity means missing structure

Sometimes the sign won't sit still. Take salesforce → orders: maybe *more* salespeople is good,
but hire too many and they conflict, overlap, and annoy customers with too many calls, so orders
*fall*. The moment a single link could be **+ or −**, that is a signal: **something sits in the
middle.** The link as drawn doesn't really exist — there is hidden structure you must add and
make explicit. (This is the modeling-side twin of the causality standard in section 4.)

## 4. Causal, not merely correlational

The word *causal* is doing real work — the link must be causal, not just corollary.

Classic trap: **ice cream sales and the murder rate rise together.** That does not mean opening a
Baskin-Robbins raises the murder rate. A missing variable — **average temperature** — drives
both: warmer weather → people go outside and interact more → more incidents *and* more ice cream.
When you find a correlation, look for the in-between mechanism before you draw a causal arrow.
(The lecture recommends the *Spurious Correlations* website for fun instances of this.)

What "causal" means here, honestly stated for social systems: if you push one thing in a
direction, the other moves the same way **consistently, every time, all else equal.** The moment
you can't say "consistently, every time," causality has broken down and there's a mechanism in
between. See the full causality Q&A in `ideologies-and-qa.md`.

## 5. Building a causal loop

A **causal loop** starts at one variable and, following the arrows, works all the way back to
that same variable. Worked example — a service/skill loop:

- Employee skill **+→** Customer satisfaction
- Customer satisfaction **−→** Complaints
- Complaints **+→** Manager time spent resolving customer issues
- Manager time resolving issues **−→** Manager time spent coaching employees
  *(more firefighting leaves less time to coach)*
- Manager time coaching **+→** Employee skill  … and you're back to the start.

## 6. Reinforcing loops

Trace a nudge around the service loop. Suppose you *exogenously* hand managers extra coaching
time:

coaching time ↑ → employee skill ↑ → customer satisfaction ↑ → complaints ↓ → manager time spent
resolving issues ↓ (i.e. freed up) → coaching time available ↑ → **and around again, amplified.**

You went around and came back with a **positive gain**. That is a **reinforcing loop** (positive
gain loop): nudge a variable a little and the loop's own action drives it *further* in that
direction — it runs away. (Anyone from control theory will recognize positive feedback.) The same
loop runs the other way too: a small *drop* cascades into a bigger drop.

## 7. Balancing loops (and goal-seeking)

The counterpart. Example:

market attractiveness ↑ → number of competitors ↑ → product price ↓ (competitive pressure) →
profits ↓ …

A **balancing loop** resists change: poke a variable up or down and the loop acts to **return it
toward where it started.** A very common special case is the **goal-seeking loop**: there is some
*desired performance* out in the world, and the system acts to **close the gap** between the
current state and that goal.

## 8. How to tell which kind of loop you have

Two ways:

- **Trace it.** Pick a variable, kick it up or down, follow the signs all the way around, and see
  whether it comes back amplified (reinforcing) or damped/returned (balancing).
- **Count the minus signs.** **Zero or an even number of "−" links → reinforcing. An odd number →
  balancing.** This is a shortcut and it only works if you labeled every link's polarity
  correctly; a single mislabeled sign flips the answer, so sanity-check by tracing.

## 9. Stocks and flows

A **stock** is anything with **memory** — its value depends on the *accumulation* of change from
its inflows and outflows over time. It doesn't change instantaneously in one tick of time; it
persists. Drawn as a **bucket with pipes**: an inflow pipe filling it, an accumulation in the
middle, an outflow pipe draining it. Stocks are what give a system memory: people employed, units
in inventory, gas in the atmosphere — sticky quantities that don't vanish in an instant.

A **flow** is the *rate* that fills or drains a stock.

## 10. The hydraulic (bathtub) metaphor

Picture a bathtub: water in through one pipe, out through another. **You cannot change the amount
of water in the middle except by changing the inflow or the outflow.** That's the whole logic of a
stock.

Canonical application — **greenhouse gases in the atmosphere.** The atmospheric stock only has two
levers: **increase net removal** or **decrease net emissions.** There is no third option. This
framing cuts through a lot of confused debate by forcing attention onto the two flows.

## 11. Telling stocks from flows (with the interest-rate trick)

It often depends on how you define the variable, so be careful. Rough guide:

- **Stocks** (accumulations, sticky): the balance sheet; wealth.
- **Flows** (rates per unit time): the cash-flow statement; income and expenditures; CO₂
  emissions; vehicle production.

The trick question: **is an interest rate a stock or a flow?** The word *rate* screams "flow" —
which is exactly why it's the trap. An interest rate is a **price on money** (give me X dollars
and I'll give back X dollars over some elapsed time); a price is a sticky quantity, so an interest
rate is a **stock.** The word "rate" is misleading. Whenever a name tempts you, define the
variable carefully rather than trusting its label.
