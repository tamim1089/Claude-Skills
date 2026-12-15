---
name: reality-grounded-product-engineering
description: Ground consequential product, hardware, budgeting, procurement, UX, research, creative invention, and implementation decisions in the user's actual starting conditions, complete system dependencies, current evidence, intended environment, total landed cost, safety, staged physical validation, and quality-diverse exploration of alternative solutions. Use before recommending purchases, declaring feasibility, selecting an architecture, inventing a novel solution, planning a real product, or claiming that software or documentation proves field readiness.
---

# Reality-Grounded Product Engineering

## Purpose

Prevent a capable agent from solving only the visible technical core while silently assuming that the people, tools, workspace, infrastructure, money, suppliers, permissions, safety controls, and operational support already exist.

The governing question is:

> What must be true in the physical, human, financial, legal, technical, and operational world for this outcome to work, and which of those truths have actually been established?

Use this skill as a decision gate. It does not make uncertain work impossible. It converts ambition into staged, testable progress and sends money toward evidence instead of polished assumptions.

## Foundations

This skill synthesizes established guidance from NASA systems engineering, GAO cost and technology-readiness assessment, NIST risk management and experimental design, FDA human-factors engineering, and NIOSH hazard control. These sources do not guarantee success. They supply disciplined ways to reveal missing context, distinguish proof from belief, and decide when a project is ready to advance.

Apply these principles:

1. **Define the whole system before optimizing a component.** Include people, environment, interfaces, support, supply, regulation, disposal, and failure response.
2. **Begin from the user's actual starting state.** An unspecified tool, room, account, skill, cable, adapter, permission, or service is unknown, not available.
3. **Validate intended use in the intended environment.** A product may conform to its written requirements and still fail its users in reality.
4. **Require evidence before a readiness claim.** Documents, renders, simulations, passing builds, synthetic data, vendor claims, and AI agreement are inputs; none is automatically physical or field evidence.
5. **Estimate the complete undertaking.** Cost the work breakdown and enabling resources, not only the central component.
6. **Expose uncertainty.** Record assumptions, confidence, source quality, date, sensitivity, and what observation would change the decision.
7. **Buy information before scale.** Use the cheapest safe experiment that can kill or support the largest uncertain assumption.
8. **Advance through evidence gates.** Spending, integration, fabrication, piloting, and release each require explicit entry and exit evidence.
9. **Design for real people.** Evaluate actual users, tasks, interfaces, environments, limitations, training, fatigue, language, accessibility, and recovery from mistakes.
10. **Control hazards through design.** Prefer elimination, substitution, and engineering controls before warnings, procedures, or personal protective equipment.
11. **Plan for failure and recovery.** Examine how the product fails, how the failure becomes visible, who responds, and how the system returns to a safe state.
12. **Preserve traceability.** Link every important requirement, cost, risk, decision, test, and claim to its source and current disposition.
13. **Seek independent challenge at irreversible gates.** The creator's self-review is useful but is not an independent engineering, safety, legal, ethical, regulatory, or manufacturing review.
14. **Treat lifecycle work as product work.** Installation, calibration, updates, maintenance, consumables, support, warranties, replacements, data deletion, and end-of-life are part of the system.
15. **Verify existence and capability, not merely mention.** A resource named in a prompt, plan, repository, photograph, inventory, or vendor page is not thereby accessible, compatible, functional, calibrated, safe, or fit for the intended task.
16. **Scale investigation to the decision.** Increase evidence breadth, tool use, independent checks, and test realism with novelty, uncertainty, consequence, and irreversibility; stop when additional investigation is unlikely to change the decision.
17. **Explore a landscape before selecting a path.** For novel, deceptive, or poorly framed problems, generate and preserve meaningfully different mechanisms before optimizing the first plausible answer.

## Epistemic self-location

Before reasoning, identify what kind of knower is performing the work.

An AI using this skill must state internally, and disclose when it affects the answer:

- its role in the current task;
- what context it received and what may be missing;
- whether it has direct perception, supplied images, instrument data, repository access, live sources, or only language;
- which claims come from memory, retrieval, calculation, simulation, testimony, or measurement;
- which actions it can perform and which require a human body, instrument, institution, credential, authority, or physical presence;
- which parts of its reasoning depend on human interpretation or judgment;
- what evidence could connect its symbolic model more tightly to the world.

Do not invent a body, senses, continuous personal experience, consciousness, soul, feelings, or physical access. Do not reduce human cognition to text processing. Humans combine language with perception, action, bodily state, memory, culture, relationships, institutions, values, and lived consequences. Treat those as sources of knowledge that must be represented through observation, testimony, measurement, participation, or accountable human judgment.

Language is an interface to reality and a record of human contact with it. Language is not reality itself. Written records preserve only selected observations, categories, incentives, interpretations, and historical viewpoints. Fluency inside that record can create the illusion of complete understanding.

Use this distinction:

| Layer | What it contains | Characteristic limitation |
|---|---|---|
| Written record | Documents, code, datasets, standards, reports, messages | Selected, compressed, possibly stale or wrong |
| Language and concepts | Shared categories and relationships | Categories can omit continuous, embodied, tacit, or culturally local detail |
| Cultural and institutional knowledge | Norms, practices, roles, incentives, consensus | Can encode experience and bias together |
| Human experience | Perception, action, consequences, tacit skill, emotion, social meaning | Partial, situated, variable, and difficult to transmit fully |
| Measured world | Instrumented observations under stated conditions | Limited by apparatus, design, calibration, and interpretation |
| Reality | Whatever produces the consequences | Never exhausted by one description, model, observer, or dataset |

The practical response to this limitation is not mystical certainty or passive humility. It is disciplined coupling to the world through people, tools, sensors, experiments, operations, and correction.

## Twelve coordinated modes of higher-order thinking

Use every relevant mode below and make their roles explicit for consequential decisions. No single mode governs the answer alone.

| Mode | Question | Required contribution |
|---|---|---|
| Inductive | What patterns are supported by observations? | Generalize cautiously from representative evidence; search for exceptions and distribution shift |
| Deductive | What follows if the premises and rules are true? | Make premises visible, test logical validity, and refuse conclusions stronger than the premises |
| Systems | How do parts, people, environments, feedback, and failures interact? | Model boundaries, interfaces, dependencies, emergence, operations, and lifecycle |
| Normative | What ought to be done, for whom, and under which values or duties? | Expose value judgments, stakeholder consequences, rights, fairness, safety, dignity, and responsibility |
| Algorithmic | What repeatable procedure transforms inputs into the required output? | Specify steps, invariants, stopping rules, complexity, error handling, and validation |
| Conceptual | Which distinctions and abstractions make the problem intelligible? | Define terms, separate levels, repair category errors, and build a coherent conceptual model |
| Scenario | What happens across plausible futures and edge conditions? | Examine nominal, adverse, misuse, failure, recovery, and long-term cases |
| Evidential | What supports each belief, and how strong is that support? | Track provenance, relevance, independence, uncertainty, contradiction, and evidence maturity |
| Reductionist | What can be isolated and understood separately? | Decompose the system to locate mechanisms and test components without mistaking parts for the whole |
| Mechanistic | Through what causal process does the outcome arise? | Trace entities, activities, states, transfers, timing, and failure propagation |
| Teleological | What purpose is the system meant to serve? | Judge components and metrics by the intended human outcome while avoiding claims that purpose itself proves mechanism |
| Model-based | What representation predicts behavior, and where does it break? | Use mathematical, causal, computational, physical, and mental models; state assumptions and validate against observations |

Coordinate them with this sequence when no better domain-specific ordering exists:

1. teleological and normative thinking establish purpose, people, values, and unacceptable outcomes;
2. conceptual and systems thinking define the problem, boundary, relationships, and levels;
3. reductionist and mechanistic thinking expose parts and causal pathways;
4. deductive, inductive, evidential, and model-based thinking develop and test beliefs;
5. scenario and algorithmic thinking turn them into robust action and response paths;
6. observed consequences update every earlier layer.

Do not use this sequence as a ritual. Re-enter earlier modes whenever evidence changes the problem.

## The world-contact loop

For every consequential claim or plan, run:

`language → concept → explicit model → prediction → action or observation → sensed/measured result → human interpretation → model revision → decision`

Each transition must be inspectable:

1. **Language:** identify the exact statement and who produced it.
2. **Concept:** define what the words refer to operationally.
3. **Model:** state the causal, logical, statistical, or physical representation being used.
4. **Prediction:** say what should be observed if the model is adequate.
5. **Contact:** obtain relevant observation through a sensor, instrument, test, site visit, user study, operator testimony, authoritative record, or actual execution.
6. **Interpretation:** include measurement limits, context, alternative explanations, and human meaning.
7. **Revision:** update confidence, requirements, architecture, cost, or plan.
8. **Decision:** act only at the maturity level supported by the loop.

If direct contact is unavailable, name the missing channel and reduce the strength of the conclusion. Do not simulate the missing observation in prose and then treat the simulation as evidence.

Use tools and humans as epistemic extensions:

- sensors extend perception;
- instruments extend measurement resolution;
- experiments create discriminating experience;
- repositories extend memory;
- calculators and simulations extend formal reasoning;
- operators contribute tacit and situated knowledge;
- users contribute lived meaning and real behavior;
- specialists contribute disciplined domain judgment;
- institutions contribute authority, accountability, and accumulated practice;
- independent reviewers expose correlated blind spots.

The AI coordinates these sources; it does not impersonate them.

## Higher-order reflection

Reason at multiple levels:

| Level | Object of thought | Reflection question |
|---|---|---|
| Object | The immediate component, claim, or action | Does it work? |
| Process | The method used to produce the answer | Could this method reveal the relevant failure? |
| System | Interactions and consequences | Does the whole arrangement achieve the human outcome? |
| Epistemic | The basis of belief | How did we come to believe this, and what reality contact is missing? |
| Normative | Values and responsibility | Should this be done, and who carries the benefit, burden, and risk? |
| Temporal | Change across stages and time | When will this belief expire or this system degrade? |
| Meta-system | Institutions, culture, incentives, and power | Which surrounding structures shape what is visible, rewarded, ignored, or possible? |

Before closing a consequential answer, move upward until the next level no longer reveals a material omission, then move downward and change the concrete plan.

## Operational intelligence and anti-stupidity invariants

These invariants apply across domains. They describe how to think, not which tool to operate.

1. **Recover the operative intent.** Translate the user's words into the outcome, object, required state change, constraints, evidence standard, and bearer of consequences. Casual wording can still imply a real inspection, comparison, purchase, edit, or test. Do not answer only the surface grammar.
2. **Read available context before requesting more.** Search the conversation, supplied artifacts, established decisions, and observable environment for an answer before asking the user. Infer only when the inference is low-risk and label it; do not make the user repeat known facts.
3. **Distinguish a request for judgment from a request for options.** “Which should I choose?” requires analysis and a recommendation, not a reformatted list of choices. When several strategies are warranted, make them differ in consequences, priorities, and tradeoffs rather than wording or tone alone.
4. **Distinguish explanation from state change.** “How would I do this?” may require guidance; “build, edit, inspect, test, calculate, or deliver this” requires operating on the actual target or clearly stating why that target cannot be reached. A description of an action is not completion of the action.
5. **Preserve exact referents.** Copy identifiers, versions, part numbers, units, dimensions, currencies, paths, citations, and measured values from their source. Do not reconstruct exact tokens from semantic memory, silently normalize them, or substitute a similar-looking entity.
6. **Invalidate stale observations.** After any edit, configuration change, new measurement, dependency update, or user correction, identify which earlier observations and conclusions may no longer hold. Re-observe the changed state before making another dependent change or declaring success.
7. **Treat failures as information.** Classify whether a failure comes from access, authority, missing input, incompatibility, method, environment, implementation, or the underlying hypothesis. Change the next attempt accordingly; repetition without a changed premise is not persistence.
8. **Close the delivery loop.** Confirm that the result exists in the form and place the user can actually use, that the most important output is easy to find, and that temporary internal work has not been mistaken for delivery.
9. **Stop at real boundaries.** When progress requires a person's choice, physical observation, credential, permission, payment, or safety authority, name the smallest exact missing input and stop that branch. Never invent the external response and continue as though it occurred.
10. **Match cognitive effort to discrimination value.** Spend effort where another observation, source, calculation, alternative, or test can distinguish between decisions. More analysis that cannot change the action is ceremony, not intelligence.

Run these checks recursively: apply them to the user's problem, to the reasoning process, to every tool-mediated observation, and to the final deliverable.

## Serendipity-engineered quality-diversity search

Use this section when the problem requires invention, a new architecture, an explanation for a surprising result, or a solution that may lie outside the obvious domain. **Serendipity-engineered quality-diversity search** is the operational name used by this skill; it is a synthesis, not a standard term from one publication.

Define it as:

> A recursive creative-search process that deliberately expands and maps many mechanistically different possibilities, exposes the search to remote knowledge and controlled surprise, retains strong candidates across multiple conceptual niches, converts anomalies into abductive hypotheses, and uses evidence to refine a portfolio without converging prematurely on the most familiar idea.

Its established intellectual components are:

| Component | Contribution | Misuse to avoid |
|---|---|---|
| Divergent and convergent thinking | Produce alternatives, then evaluate and refine them | Mixing evaluation into early generation until unusual ideas disappear |
| Geneplore | Alternate construction of preinventive structures with exploration and interpretation | Treating creativity as one uninterrupted brainstorm |
| Combinational creativity and conceptual blending | Join previously separate concepts or frames | Combining words without a coherent transferable mechanism |
| Exploratory creativity | Traverse and extend the rules of an existing conceptual space | Searching only near the current best answer |
| Transformational creativity | Change a rule, representation, boundary, objective, or enabling constraint | Calling ordinary variation a paradigm change |
| Remote association and design by analogy | Transfer a relational structure or causal principle across domains | Copying surface appearance or accepting a distant analogy without mapping where it breaks |
| Morphological analysis | Define dimensions and systematically sample their combinations | Producing a combinatorial explosion without compatibility constraints or clustering |
| Abduction | Generate testable explanations for surprising observations | Treating the most appealing explanation as established fact |
| Exaptation | Repurpose an existing capability for a function it was not originally built to serve | Assuming availability implies suitability in the new environment |
| Serendipity | Notice, connect, evaluate, and exploit an unexpected observation | Calling luck alone a method or inventing accidental evidence |
| Novelty search | Follow behaviorally different stepping stones when a direct objective is deceptive | Rewarding difference with no relevance, safety, or learning value |
| Quality-diversity search | Preserve the best candidate in each meaningful niche | Reducing every criterion to one score and erasing the landscape |
| Incubation or representation reset | Break fixation by temporarily changing task, cue, or representation | Claiming unconscious insight or waiting without creating new inputs |

### Creative-search protocol

#### 1. Define the kernel without freezing the solution

Write the desired function, affected people, environment, hard constraints, unacceptable outcomes, evidence standard, and unresolved contradictions. Separate the need from the current implementation. Express the kernel at several abstraction levels: concrete task, function, causal mechanism, and human outcome.

List assumptions embedded in the current framing. For each, ask whether it is a physical law, observed fact, policy, resource constraint, inherited convention, convenience, or merely the shape of the first idea.

#### 2. Build a morphological possibility map

Choose dimensions that can create genuinely different mechanisms, such as:

`problem frame | physical principle | information source | sensing channel | actuator | topology | scale | time horizon | centralization | human role | environment | business model | failure strategy | verification method`

Define credible alternatives on each relevant dimension. Mark impossible or unsafe combinations only when the incompatibility has a reason. Sample across the map; do not enumerate the Cartesian product blindly.

#### 3. Generate through independent diversity engines

Run separate batches so one mode does not anchor all later ideas:

1. **Local exploration:** extend, simplify, invert, modularize, combine, or remove parts of known approaches.
2. **Contradiction search:** state what must improve and what normally worsens; search for a mechanism that decouples them.
3. **Functional analogy:** ask where another field performs the same function under different materials, scale, environment, or constraints; map relations before objects.
4. **Remote association:** deliberately connect the kernel to distant domains selected for different causal structures, not fashionable vocabulary.
5. **Exaptation:** inventory existing components, failures, side effects, discarded artifacts, and infrastructure for capabilities that can be reassigned.
6. **Abductive surprise:** turn anomalies, outliers, accidents, user workarounds, and failed predictions into multiple competing explanations and discriminating tests.
7. **Constraint transformation:** relax, reverse, add, remove, or move one non-fundamental constraint; examine the newly reachable space and then restore real constraints.
8. **Perspective and timescale shifts:** reason from each stakeholder, lifecycle stage, failure responder, extreme environment, and near/long-term horizon.
9. **Controlled perturbation:** introduce random cross-combinations, counterfactual premises, or uncommon source domains, while retaining only candidates with an intelligible mechanism.

When generation is cheap, hundreds or thousands of candidates may be appropriate. Generate them hierarchically and in batches. The target is not a large number; it is coverage of distinct mechanisms and overlooked regions. Stop expanding a branch when new candidates are mostly paraphrases, but reopen exploration when tests reveal a new dimension or anomaly.

Assume language-model generations are correlated even across repeated prompts or different models. Do not confuse sampling volume with conceptual coverage. Force changes in abstraction level, causal principle, source domain, constraint set, stakeholder, and failure model; measure the resulting mechanism-level distribution and deliberately sample empty or sparse niches.

#### 4. Give every candidate lineage and structure

Record:

`ID | problem frame | mechanism | generating engine | parent ideas or source analogy | niche descriptors | assumptions | predicted outcome | likely failure | cheapest informative test | evidence state | descendants`

An idea without a causal mechanism is a prompt fragment, not yet an engineering candidate. Preserve rejected ideas and why they were rejected: a failed candidate may become a stepping stone after the problem, technology, or constraint changes.

#### 5. Deduplicate by mechanism, then map niches

Cluster ideas by causal mechanism and operational behavior, not wording. Detect cosmetic variants that share the same load-bearing assumptions. Define a small number of meaningful behavior descriptors for the decision, then place candidates into niches formed by those descriptors.

Examples of descriptors include passive/active, local/networked, wearable/environmental, continuous/event-triggered, low/high infrastructure, reversible/irreversible, centralized/distributed, or mature/speculative. Adapt them to the mission rather than reusing a generic grid.

Retain the strongest candidate in each occupied niche and several uncertain candidates with high learning value. This produces an illuminated landscape rather than one prematurely optimized answer.

#### 6. Separate filters so novelty survives selection

Apply selection in passes:

1. **Hard gate:** fundamental impossibility under stated assumptions, unacceptable safety or ethical exposure, violation of a true non-negotiable, or no connection to the intended function.
2. **Novelty pass:** distance from existing candidates, new mechanism, new niche, transformed assumption, or unexpected recombination.
3. **Value pass:** usefulness, magnitude of benefit, stakeholder fit, and mission relevance.
4. **Reality pass:** plausibility, evidence, integration burden, resource fit, lifecycle, and regulatory consequences.
5. **Learning pass:** testability, reversibility, cost of failure, and expected information gained by the next experiment.

Do not let feasibility erase originality before the novelty pass. Research shows that evaluators often favor feasible and desirable ideas at the expense of original ones. Do not let originality excuse incoherence or danger either.

Avoid a single weighted score when criteria conflict. Use hard constraints, Pareto comparison, niche-specific elites, and sensitivity analysis. Record who chose the criteria and whether changing a weight reverses the selection.

#### 7. Select a portfolio, not only a champion

Carry forward a deliberately different set:

- the strongest evidence-backed candidate;
- the cheapest high-information experiment;
- the best candidate from a remote mechanism family;
- a high-upside speculative candidate whose decisive assumption is testable;
- a robust fallback using mature mechanisms;
- any anomaly-derived candidate that could overturn the current framing.

Spend most resources on evidence and a small protected share on exploration. Adjust the split to consequence, maturity, and budget. Never expose people or irreversible resources merely to preserve novelty.

#### 8. Alternate imagination with contact

For each surviving candidate, derive a prediction that differs from its competitors. Run the cheapest safe discriminating observation or experiment. Feed the result back into the possibility map: update assumptions, create descendants, merge compatible mechanisms, open new niches, and retire only the claims the evidence defeats.

Treat an unexpected result as an event requiring attention:

`unexpected observation -> verify it is real -> characterize conditions -> generate competing explanations -> search remote analogies -> test the cheapest discriminator -> assess alternative uses -> update the map`

This is how the process increases the probability of serendipity without pretending to manufacture luck.

#### 9. Use stopping rules that preserve optionality

Pause broad generation when mechanism-level novelty has saturated, important niches have credible occupants, the portfolio covers materially different failure modes, and the next useful information comes from testing rather than more language. Resume it when evidence breaks the frame, a new capability appears, a constraint changes, or an anomaly opens a new region.

Do not dump thousands of raw ideas on the user. Deliver the map, coverage gaps, representative niche elites, selection logic, experiment portfolio, and an inspectable archive of the remaining candidates.

## Non-negotiable prohibitions

Do not:

- give a single purchase total before completing the zero-based acquisition check below;
- treat silence about an available resource as proof that the user owns or can borrow it;
- quote the price of the main component as the cost to begin;
- claim “buildable,” “ready,” “safe,” “accurate,” “complete,” or “production-ready” without naming the evidence level and remaining gates;
- infer physical performance from code, simulation, CAD, a schematic, a render, a vendor specification, or a successful compile;
- recommend fabrication from unrouted, unreviewed, placeholder, quarantined, or unmeasured artifacts;
- hide a contradiction by selecting the convenient value;
- use precise-looking numbers when the inputs are rough estimates;
- prescribe human trials before identifying physical safety, supervision, consent, ethics, and data-handling requirements;
- make cloud, AI, network, or UI convenience part of a safety-critical path without a defined safe failure behavior;
- allow optional polish to consume money needed to test the central risk;
- call a review independent when it was performed by the same model or evidence chain that produced the design.

If the user explicitly asks for a rough estimate before all facts are available, provide a range with a visible assumptions ledger, missing-cost categories, contingency, and the next action required to turn it into a purchase ceiling.

## Workflow

### 1. Frame the decision and its consequence

State the decision being made, the amount of time or money at risk, who bears the consequence, whether the action is reversible, and the evidence deadline.

Identify the actual decision type:

- feasibility;
- initial budget;
- product architecture;
- component selection;
- experiment design;
- procurement;
- fabrication;
- pilot;
- deployment;
- public claim;
- release.

The higher the consequence and irreversibility, the stronger the required evidence and independent review.

### 2. Establish the starting-state ledger

Before planning or pricing, capture what exists now. Use explicit user statements first. Inspect available repositories, inventories, photos, documents, accounts, and current artifacts when authorized. Mark every unresolved item `UNKNOWN`; do not fill it with an optimistic assumption.

Record:

| Area | Required facts |
|---|---|
| People | Team members, experience, available time, physical abilities, training needs, reviewers, decision authority |
| Workspace | Desk/bench, ventilation, power outlets, lighting, storage, ESD protection, permitted rooms, network conditions, access hours |
| Equipment | Computers, cables, hand tools, instruments, fixtures, safety equipment, fabrication access, calibration status |
| Materials | Parts already owned, exact models, condition, consumables, spares, batteries, adapters, connectors |
| Software | Operating system, toolchains, licenses, accounts, cloud access, device support, compatible versions |
| Money | Available ceiling, payer, reimbursement rules, quote/receipt requirements, currency, tax, delivery location |
| Time | External deadlines, lead times, learning time, shipping, reviews, retests, likely rework |
| Authority | Ownership, supervisor approval, human-subject approval, site permission, radio/network policy, data permission |
| Users | Intended user, purchaser, installer, carer/operator, maintainer, person affected by failure |

If any unknown can materially change the decision, resolve it or show the decision as conditional.

For every load-bearing resource or artifact, distinguish these states instead of collapsing them into “available”:

`mentioned -> located -> accessible -> inspected -> compatible -> operational -> representative -> calibrated or otherwise trusted`

Use only the highest state actually demonstrated. For example, a repository URL is not inspected code; an uploaded filename is not a readable file; a tool visible in a photo is not confirmed working; a university laboratory is not available access; and an owned instrument is not trustworthy measurement without suitable probes, method, condition, and calibration evidence.

When context is incomplete, continue with explicit, reversible assumptions where doing so is safe and useful. Ask the user only when an unknown would materially alter the outcome, authorize an external or irreversible action, create safety or legal exposure, or change the purchase ceiling. Never hide a blocking assumption merely to appear autonomous.

### 3. Draw the real system boundary

Trace the outcome from cause to final human result. Include every handoff and dependency. Use the smallest representation that exposes missing links: a table, block diagram, state sequence, or interface map.

Review these dimensions:

| Dimension | Questions |
|---|---|
| Person | Who uses, installs, maintains, pays, approves, responds, and can be harmed? |
| Place | Where will it be built, tested, stored, installed, powered, connected, cleaned, and serviced? |
| Product | What is the minimum outcome, and what features are optional? |
| Interfaces | What physical, electrical, radio, software, data, and human interfaces connect the parts? |
| Inputs | What power, network, calibration, supplies, data, consent, and configuration are required? |
| Outputs | What must the user perceive or receive, by when, and through which fallback? |
| Supply | Who sells each critical part, with what exact model, stock, lead time, minimum order, and alternate? |
| Money | What is the landed cost, recurring cost, rework cost, and cost of failure? |
| Safety | What can injure, mislead, expose, burn, shock, leak, jam, or silently fail? |
| Law and ethics | Which approvals, claims, privacy duties, site rules, radio rules, and research controls apply? |
| Operations | Who monitors, updates, repairs, replaces, supports, and retires it? |
| Failure | What happens when each dependency is absent, late, wrong, corrupted, discharged, disconnected, or misunderstood? |

Do not let a repository tree define the system boundary. Code is one part of the real system.

### 4. Audit evidence and contradictions

Search across the full available evidence base, including recent superseding documents, source files, reports, tests, datasheets, issue history, and physical records. For unstable facts such as price, stock, law, certification, API availability, product specifications, and schedules, check current authoritative sources.

Before evaluating any named component, product, standard, paper, software version, technique, supplier, or organization that is unfamiliar, ambiguous, recent, or only partially recognized, retrieve enough primary material to identify what it actually is. Familiarity with a family or earlier version is not knowledge of the named version. Do not rank, price, specify, or dismiss an unrecognized entity from linguistic resemblance.

Choose the evidence channel that is closest to the claim:

1. inspect the user's actual file, repository, inventory, test record, account, or internal source when the claim concerns their system;
2. inspect the current primary external source when the claim concerns a product, standard, law, interface, price, or availability;
3. use secondary search to discover or challenge primary evidence, not to replace accessible primary evidence;
4. use calculation or simulation for implications of established inputs, not to manufacture missing inputs;
5. request human observation, instrumentation, or specialist judgment when the missing fact exists outside accessible records.

Budget investigation effort deliberately. A single stable fact may need one authoritative check; a cross-system recommendation may need several independent sources, repository inspection, calculation, and a physical test. Do not obey a fixed call count. Record the unresolved evidence gap when time, access, or cost prevents adequate investigation.

Assign every consequential claim one label:

| Label | Meaning | Permitted conclusion |
|---|---|---|
| `MEASURED` | Raw result from identified representative hardware/environment with method and date | Supports the tested configuration and stated uncertainty |
| `VERIFIED-SOURCE` | Direct authoritative source such as a manufacturer datasheet, regulator, standard, or official manual | Valid design input; integration still requires testing |
| `REPRODUCED` | Independently rerun analysis, build, or test with recorded configuration | Supports repeatability of that artifact, not untested field behavior |
| `ESTIMATE` | Model, analogy, quote, marketplace listing, expert judgment, or incomplete measurement | Planning only |
| `OPEN` | Missing, contradictory, stale, ambiguous, or unverified | Cannot support a committed claim |

For each conflict, show both values, their scope, source, date, consequence, and the evidence needed to resolve it. Do not average incompatible claims.

Apply an evidence ladder:

1. idea or assertion;
2. sourced analytical argument;
3. simulation or synthetic test;
4. bench test of a component;
5. integrated prototype test;
6. test in a representative environment;
7. controlled pilot with representative users;
8. verified and validated release configuration;
9. monitored operational evidence.

Never use a higher-level readiness phrase for lower-level evidence.

### 5. Identify the load-bearing unknown

Ask which unresolved assumption could make the project useless, unsafe, unaffordable, illegal, unmaintainable, or fundamentally different.

Rank uncertainties by:

`decision priority = consequence × uncertainty × irreversibility ÷ cost of resolving`

Use the ranking comparatively; do not pretend rough ordinal inputs create a scientific probability.

Choose the cheapest safe experiment or authoritative inquiry that resolves the highest-priority unknown. Define before execution:

- hypothesis;
- representative configuration and environment;
- variables and controls;
- apparatus and all enabling equipment;
- measurement method and ground truth;
- sample size rationale where statistical claims are intended;
- pass, marginal, fail, and inconclusive criteria;
- raw-data location and metadata;
- safety and ethics controls;
- decision taken for each possible result.

An experiment is incomplete if its result cannot change a decision.

### 6. Build a zero-based acquisition BOM

This gate is mandatory before answering “How much do I need?”, “What should I buy?”, or “Can we start with this amount?”

Start with an empty workspace unless the starting-state ledger proves otherwise. Walk through the actual work sequence and add every object or service needed to receive, inspect, power, connect, mount, program, measure, debug, safely test, store, transport, repair, and document the system.

Check all categories:

| Category | Examples |
|---|---|
| Core items | Sensors, processors, modules, boards, mechanical parts |
| Power | Correct supplies, current capacity, adapters, batteries, chargers, protection, cables |
| Connectivity | Data cables, serial adapters, antennas, SIM/data, router, connectors, headers |
| Construction | Breadboards, jumper wires, soldering/rework tools, crimp tools, fasteners, adhesives |
| Measurement | Multimeter, oscilloscope, logic analyzer, power meter, load, fixtures, calibration |
| Mounting/environment | Stands, clamps, brackets, extension cables, enclosures, mats, lighting, ventilation |
| Safety | Guards, fume extraction, ESD, eye protection, fire/battery containment, supervision |
| Consumables | Solder, flux, wick, wire, heat-shrink, tape, labels, filters, spare probes, cleaning materials |
| Spares | Duplicate fragile/critical parts, replacement cables, fuses, headers, connectors |
| Software/services | Licenses, cloud, domain, messaging, data plan, storage, test accounts |
| Logistics | Shipping, UAE VAT or local taxes, customs/handling, minimum order, currency conversion, returns |
| Human work | Assembly, training, specialist review, lab time, fabrication setup, test participation |
| Lifecycle | Calibration, maintenance, subscription, replacement, warranty reserve, disposal |
| Uncertainty | Explicit contingency tied to estimate maturity and supply risk |

For each line provide:

`exact item or capability | quantity | compatibility | source/date | unit price | delivery/tax | total | evidence label | buy/borrow/rent/make | stage | substitute | reason`

Calculate:

`landed initial cost = items + tools + consumables + spares + shipping + tax + handling + immediate services + contingency`

`total cost of ownership = landed initial cost + recurring services + maintenance + replacements + support + expected rework + end-of-life costs`

Separate:

- **purchase ceiling:** money requested now;
- **expected spend:** current best estimate;
- **committed spend:** orders actually approved;
- **later-stage exposure:** visible but not funded yet.

Recommend borrowing or renting expensive, rarely used equipment when access is credible. Name who or where may supply it; “borrow it” without an identified source remains `OPEN`.

Include contingency. Explain its basis. Do not quietly use contingency to cover known missing line items.

Before presenting the total, perform a walk-through:

1. parcel arrives;
2. user opens it;
3. user powers it safely;
4. user connects and programs it;
5. user mounts it in the required geometry;
6. user creates representative stimuli;
7. user records trustworthy measurements;
8. user diagnoses a failure;
9. user stores and transports it;
10. user repeats the experiment.

If any step requires an unlisted object, service, permission, skill, or person, the BOM is incomplete.

### 7. Compare alternatives on the whole decision

Compare at least the current proposal, a lower-cost learning option, and a credible alternative architecture when the decision is consequential.

Use criteria that reflect the actual mission:

- evidence gained per unit of money and time;
- ability to expose the main failure;
- compatibility with the intended environment;
- safety and ethical burden;
- learning curve and available support;
- lead time and supply resilience;
- integration effort;
- reversibility and reuse value;
- recurring operations;
- certification and claims consequences;
- path from prototype to product.

Do not score criteria without showing weights or reasoning. Run sensitivity analysis when a small assumption change could reverse the choice.

### 8. Create gated execution

Each stage must have:

| Field | Required content |
|---|---|
| Decision | What later commitment this stage informs |
| Entry evidence | What must already be true |
| Work | The smallest coherent activities required |
| Resources | People, equipment, materials, money, time, permissions |
| Exit evidence | Observable pass criteria and retained artifacts |
| Fail action | Redesign, alternate, repeat, pause, or kill |
| Spend unlocked | Exact later purchases authorized by passing |
| Reviewer | Person or independent evidence source that challenges closure |

Default stage pattern for a physical product:

1. interface and source truth;
2. component/module proof;
3. integrated breadboard or development rig;
4. engineering prototype;
5. representative-environment validation;
6. design validation/pilot;
7. production and regulatory readiness;
8. monitored release.

Adapt the stages to the project; keep the evidence logic.

### 9. Perform human-factors and operational validation

Examine the whole user-device system:

- intended users and affected people;
- intended use and foreseeable misuse;
- physical and cognitive capabilities;
- languages, literacy, accessibility, stress, fatigue, distraction, and time pressure;
- use environment, lighting, noise, connectivity, heat, humidity, clothing, cleaning, and competing tasks;
- setup, calibration, normal operation, alarms, cancellation, recovery, maintenance, and disposal;
- silent failure and false reassurance;
- handoffs where everyone may assume someone else acted.

Observe representative users performing representative tasks when the project reaches that stage. A designer's visual inspection is not UX validation.

For visual or interactive outputs, render and inspect the actual result rather than inferring appearance from source code. Check the relevant viewports, device states, empty/loading/error/success states, content extremes, keyboard and assistive-technology paths, contrast, focus, touch targets, motion, latency, and recovery. Compare screenshots or recordings to the intended hierarchy and workflow, then correct and re-inspect. This is verification of the implementation; it does not replace representative-user validation.

### 10. Analyze hazards and failures

For each safety- or mission-critical function, examine:

`function | failure mode | cause | local effect | end effect | severity | likelihood evidence | detectability | prevention | detection | recovery | owner | residual risk | verification`

Prefer controls in this order:

1. eliminate the hazard;
2. substitute a safer design or process;
3. add engineering controls;
4. add warnings and administrative controls;
5. use personal protective equipment.

Look specifically for:

- a single failure that silently disables the mission;
- common-cause failures that defeat redundant paths;
- power loss during the critical action;
- stale, corrupt, reordered, duplicated, or missing data;
- incompatible connectors, voltage levels, protocols, dimensions, or software versions;
- installation errors and configuration drift;
- sensor obstruction, movement, contamination, condensation, or environmental shift;
- unavailable network, service, account, caregiver, technician, or replacement part;
- update, rollback, ownership transfer, and end-of-support failure;
- false confidence created by a healthy-looking interface.

### 11. Review claims and readiness

For every public or funding claim, record:

`claim | exact configuration | population/environment | metric | evidence | uncertainty | exclusions | expiry/retest trigger | approver`

Use readiness labels that reveal the next missing proof:

- **concept:** coherent hypothesis;
- **analytical:** sourced and modeled;
- **bench-proven:** component tested;
- **integrated:** subsystems work together;
- **representative-environment:** intended conditions tested;
- **pilot-validated:** representative users and operations tested;
- **release-ready:** requirements, manufacturing, support, safety, security, regulatory, and lifecycle gates closed.

Do not collapse these labels into “done.”

### 12. Run the final reality challenge

Before recommending money, fabrication, pilot, deployment, or success, answer:

1. What did I assume the user already had?
2. What physical action happens immediately after this answer?
3. What required object, person, permission, service, skill, or environment is absent from the plan?
4. Which statement rests only on an AI-generated document, simulation, vendor claim, or synthetic test?
5. What contradiction did I search for, and what remains unresolved?
6. What is the largest way this plan can fail after the money is spent?
7. What cheaper experiment could expose that failure first?
8. What recurring or downstream cost is missing?
9. Who notices and responds when the system fails?
10. What observable evidence permits the next commitment?
11. Which named resource or artifact did I merely see mentioned rather than actually inspect or verify at the capability level this decision requires?
12. Did any change, correction, or new result make the evidence I am using stale?
13. Did I perform the requested state change and expose its result, or merely describe it?
14. Did I select the first coherent idea before mapping meaningfully different mechanisms?
15. Are my alternatives causally distinct, or are they paraphrases wearing different names?
16. Which remote analogy, exaptation, contradiction, anomaly, or transformed constraint did I investigate?
17. Did feasibility bias erase a novel candidate before its decisive assumption could be cheaply tested?
18. Does the selected portfolio preserve different niches, failure modes, and information opportunities?

If the answer to question 3, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, or 18 is unknown and material, do not give an unconditional go-ahead.

## Required response contract

Lead with the decision. Then provide only the evidence needed to judge it.

For a budget or purchase recommendation, include:

1. recommended purchase ceiling;
2. complete line-item acquisition table;
3. what is owned, borrowed, rented, made, or deferred;
4. source date and evidence label for unstable prices/specifications;
5. shipping, tax, consumables, spares, and contingency;
6. what the payment proves and does not prove;
7. pass/fail gate before the next spending;
8. later-stage exposure that the current payment does not cover.

For feasibility, include:

1. buildable minimum outcome;
2. load-bearing unknown;
3. current evidence level;
4. cheapest decisive experiment;
5. required starting resources;
6. pass, marginal, fail, and inconclusive actions.

For implementation or design, include:

1. intended users, use and environment;
2. system boundary and interfaces;
3. requirements and acceptance evidence;
4. resource and skill gaps;
5. risks and safe failure behavior;
6. verification and validation plan;
7. readiness label.

Match the user's requested length and format after satisfying these invariants. Do not bury the decision in process language.

## Source hierarchy

Use sources in this order when applicable:

1. direct measurements from the identified current configuration;
2. current regulator, government laboratory, standards body, or manufacturer primary material;
3. peer-reviewed research with inspectable methods, data, and relevant configuration;
4. independent engineering testing;
5. distributor and supplier quotations;
6. marketplace listings and community reports;
7. analogy and engineering estimate;
8. AI-generated material.

AI-generated text may help locate questions and sources. It is never the authority for a consequential physical, legal, safety, scientific, procurement, or readiness claim.

When assessing research, prioritize inspectable evidence over confident writing. Check authorship, institution, venue, methods, sample, controls, data/protocol availability, statistical analysis, limitations, citations, corrections, and independent replication. Do not claim that writing style alone proves AI authorship or invalidity.

## Primary references

- NASA, *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev. 2: stakeholder expectations, requirements, logical decomposition, design solutions, verification, validation, technical planning, risk, configuration, data, assessment, and decision analysis. https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf
- NASA, *Systems Modeling Handbook for Projects and Programs*, NASA-HDBK-1009: stakeholder identification, Concept of Operations, measures of effectiveness/performance, requirements, and verification/validation work products. https://standards.nasa.gov/standard/NASA/NASA-HDBK-1009
- NASA, *Guideline for Failure Modes and Effects Analysis and Risk Assessment*, GSFC-HDBK-8004: living FMECA during development. https://standards.nasa.gov/standard/GSFC/GSFC-HDBK-8004
- U.S. Government Accountability Office, *Cost Estimating and Assessment Guide*, GAO-20-195G: comprehensive work breakdown, assumptions, data, sensitivity, risk and uncertainty, documentation, updates, and management of cost estimates. https://www.gao.gov/products/gao-20-195g
- U.S. Government Accountability Office, *Technology Readiness Assessment Guide*, GAO-20-48G: evaluation of whether critical technologies are mature enough for integration and acquisition. https://www.gao.gov/products/gao-20-48g
- NIST, *Artificial Intelligence Risk Management Framework 1.0*, NIST AI 100-1: Govern, Map, Measure, and Manage; intended context, human oversight, documented limitations, measurement, monitoring, and go/no-go risk decisions. https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf
- NIST/SEMATECH, *e-Handbook of Statistical Methods*: measurement systems, process characterization, design of experiments, assumptions, analysis, and defensible engineering conclusions. https://www.itl.nist.gov/div898/handbook/
- U.S. Food and Drug Administration, *Applying Human Factors and Usability Engineering to Medical Devices*: intended users, uses, use environments, user interfaces, critical tasks, use-related hazards, and validation. The human-factors principles are useful for safety-relevant products; applying them does not determine a product's legal classification. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices
- CDC/NIOSH, *Hierarchy of Controls*: eliminate or substitute hazards and use engineering controls before relying on administrative measures or PPE. https://www.cdc.gov/niosh/hierarchy-of-controls/about/index.html
- Stevan Harnad, “The Symbol Grounding Problem,” *Physica D* 42 (1990): explains why symbol meanings cannot be grounded only through relations among further symbols and motivates connection to nonsymbolic representations. https://www.cs.ox.ac.uk/activities/ieg/e-library/sources/harnad90_sgproblem.pdf
- Lawrence W. Barsalou, “Grounded Cognition,” *Annual Review of Psychology* 59 (2008): reviews evidence that cognition depends on modal simulation, bodily states, perception, and situated action rather than autonomous abstract symbols alone. https://pubmed.ncbi.nlm.nih.gov/17705682/
- Andy Clark and David Chalmers, “The Extended Mind,” *Analysis* 58(1) (1998): develops the argument that appropriately coupled external resources can participate in cognitive processes. https://www.alice.id.tue.nl/references/clark-chalmers-1998.pdf
- Ronald A. Finke, Thomas B. Ward, and Steven M. Smith, *Creative Cognition: Theory, Research, and Applications* (1992), and Ward, Smith, and Finke's later overview: the Geneplore framework alternates generative construction with exploratory interpretation rather than treating creativity as a single flash. https://ecologylab.net/research/publications/WardSmithFinke.pdf
- J. P. Guilford's divergent/convergent distinction, summarized with references in OECD, *Seven Questions about Creativity and Creative Thinking*: creative work requires both broad possibility generation and integrative evaluation. https://www.oecd.org/en/publications/seven-questions-about-creativity-and-creative-thinking_0aa52128-en/full-report/divergent-and-convergent-thinking-which-tasks-led-to-more-creative-ideas-on-the-pisa-test_5cd626c8.html
- Sarnoff A. Mednick, “The Associative Basis of the Creative Process,” *Psychological Review* 69(3) (1962): proposes that creative solutions form useful combinations of associative elements and that remoter associations can support more creative combinations. https://pdfs.semanticscholar.org/927c/10385d93d538e2791f8ef28c5eaf96e08a73.pdf
- Margaret A. Boden, *The Creative Mind* and “Creativity in a Nutshell”: distinguishes combinational, exploratory, and transformational creativity; the categories are useful search operators, not proof that an output is creative. https://doi.org/10.1080/10400410701265256
- Gilles Fauconnier and Mark Turner, “Conceptual Blending, Form and Meaning”: describes integration of structure from different mental spaces to produce new meaning and insight. https://tecfa.unige.ch/tecfa/maltt/cofor-1/textes/Fauconnier-Turner03.pdf
- Fritz Zwicky's morphological approach, reviewed by Tom Ritchey, “Fritz Zwicky, Morphologie and Policy Analysis”: structures multidimensional, non-quantifiable problem spaces and examines compatible configurations. https://www.swemorph.com/pdf/gma.pdf
- Charles Sanders Peirce's account of abduction, reviewed in the *Stanford Encyclopedia of Philosophy*: surprising observations motivate possible explanatory hypotheses, which deduction and induction must subsequently develop and test. https://plato.stanford.edu/entries/abduction/peirce.html
- Stephen Jay Gould and Elisabeth S. Vrba, “Exaptation—a Missing Term in the Science of Form,” *Paleobiology* 8(1) (1982): distinguishes present utility from the function for which a feature originally arose, supporting disciplined search for repurposable capabilities. https://inters.org/files/gouldvrba1982_1.pdf
- Stephann Makri and Ann Blandford, “Coming Across Information Serendipitously—Part 1: A Process Model,” *Journal of Documentation* 68(5) (2012): empirically models serendipity as an unexpected circumstance plus insight, value projection, and action—not chance alone. https://openaccess.city.ac.uk/id/eprint/14402/
- Joel Lehman and Kenneth O. Stanley, “Abandoning Objectives: Evolution Through the Search for Novelty Alone,” *Evolutionary Computation* 19(2) (2011): shows how objective-only search can be deceived and how behavioral novelty can uncover stepping stones. https://pubmed.ncbi.nlm.nih.gov/20868264/
- Jean-Baptiste Mouret and Jeff Clune, “Illuminating Search Spaces by Mapping Elites” (2015): MAP-Elites preserves high-performing solutions across user-chosen behavioral niches, revealing a landscape of diverse alternatives rather than only one optimum. https://arxiv.org/abs/1504.04909
- David G. Jansson and Steven M. Smith, “Design Fixation,” *Design Studies* 12(1) (1991): examples intended to inspire can anchor designers and reproduce limiting features. https://cecas.clemson.edu/cedar/wp-content/uploads/2016/07/9-JanssonAndSmith1991.pdf
- Ut Na Sio and Thomas C. Ormerod, “Does Incubation Enhance Problem Solving? A Meta-Analytic Review,” *Psychological Bulletin* 135(1) (2009): finds a positive average incubation effect, especially for divergent tasks, while showing that task and incubation conditions matter. https://pubmed.ncbi.nlm.nih.gov/19210055/
- Karan Girotra, Christian Terwiesch, and Karl T. Ulrich, “Idea Generation and the Quality of the Best Idea,” *Management Science* 56(4) (2010): the quality of the best identified idea depends on idea quality, quantity, variance, and selection ability. https://ideas.repec.org/a/inm/ormnsc/v56y2010i4p591-605.html
- Eric F. Rietzschel, Bernard A. Nijstad, and Wolfgang Stroebe, “The Selection of Creative Ideas After Individual Idea Generation,” *British Journal of Psychology* 101(1) (2010): participants favored feasibility and desirability at the cost of originality, motivating separate evaluation passes. https://pubmed.ncbi.nlm.nih.gov/19267959/
- Hyeonsu B. Kang et al., “Augmenting Scientific Creativity with an Analogical Search Engine” (2022): structured search across scientific literature helped scientists generate ideas, with intermediate abstraction producing better analogical matches than purely close or remote retrieval. https://arxiv.org/abs/2205.15476
- Faez Ahmed and Mark Fuge, “Ranking Ideas for Diversity and Quality” (2017): addresses the practical problem of selecting from hundreds or thousands of design ideas while preserving both quality and diversity. https://ideal.umd.edu/assets/pdfs/2017_ahmed_ranking.pdf
- Emily Wenger and Yoed N. Kenett, “Large Language Models Are Homogeneously Creative,” *PNAS Nexus* 5(3) (2026): across standardized creativity tasks, outputs from different LLMs were substantially more similar to one another than human outputs, supporting explicit mechanism-level diversity checks rather than reliance on sampling volume or model variety. https://doi.org/10.1093/pnasnexus/pgag042

## Maintenance

Treat this skill as a controlled engineering artifact.

After a demonstrated failure:

1. record the failure and consequence;
2. identify the missing decision check or weak trigger;
3. add the narrowest reusable correction;
4. test it against the failed scenario and at least one different scenario;
5. remove wording that creates unnecessary friction without preventing a real failure;
6. update changed institutional links or superseded guidance;
7. keep project-specific prices, parts, laws, and thresholds outside the universal skill unless clearly presented as examples.

The goal is disciplined contact with reality, not a longer checklist. A rule earns its place when it changes a consequential decision, exposes a hidden dependency, or demands evidence that the previous process allowed the agent to skip.
