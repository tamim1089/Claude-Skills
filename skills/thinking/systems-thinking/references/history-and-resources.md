# History, People & Resources

Contents:
1. The presenter — James Paine
2. The origins — Jay Forrester and control theory
3. The two founding cases
4. The MIT System Dynamics Group
5. MIT courses (15.871 / 15.872 / 15.873)
6. Books
7. Articles
8. Websites and communities
9. Software

---

## 1. The presenter — James Paine

Delivered as a three-hour IAP overview, "Systems Thinking and Modeling for a Complex World," by
**James Paine**, then a second-year PhD student in the MIT System Dynamics Group (MIT Sloan). His
path was deliberately varied: ~10 years across industry as a **chemical engineer at GE-Hitachi
nuclear energy**, an **industrial engineer / Lean Six Sigma specialist at Inmar** (reverse
logistics), and a **product manager at HanesBrands** (Maidenform and Playtex 18 Hour brands). He
found the group because it was one of the few places where "I've worked on everything from nuclear
reactors to bras" drew the reply, "that makes sense" — the common thread being a systematic
approach that must itself exist inside a system. Research area: **behavioral operations management**
("the presence of people is not a bug, it's a feature").

## 2. The origins — Jay Forrester and control theory

System dynamics is an **MIT-founded field**, created by **Jay Forrester**, with roots in **control
theory**. Forrester's background was computing and electronics: he **invented RAM** (an original
hand-woven core-memory module sits in the Jay Forrester Conference Room, room 450, 4th floor, along
with photos and memorabilia) and worked on **WHIRLWIND I**, MIT's first multipurpose digital
computer. He came to Sloan asking how to apply his engineering background to **business systems**,
having seen that purely engineering solutions eventually **hit social, bureaucratic, and structural
walls** inside the organizations meant to implement them — walls that must become part of the
solution. The seminal formalization was **_Industrial Dynamics_ (1958)** ("A Major Breakthrough for
Decision Makers").

One-sentence gloss of the whole field (Paine's engineering-and-operations view, offered as his
own): **system dynamics is control theory applied to social systems.**

## 3. The two founding cases

- **GE appliance plant.** A ~three-year boom-and-bust employment cycle; Forrester hand-coded one of
  the first SD models to explain it structurally.
- **Club of Rome → WORLD2 → _The Limits to Growth_.** Forrester was invited to apply the approach
  to global systems; the WORLD2 simulation led to the book. Foundational and controversial —
  semi-misconstrued as making concrete predictions when it was really commenting on social
  structure and the limits of resource renewal and regeneration.

(Both cases are expanded in `examples.md`.)

## 4. The MIT System Dynamics Group

- **Faculty:** John Sterman, Nelson Repenning, Hazhir Rahmandad, David Keith.
- **John Sterman** authored **_Business Dynamics_**, the de facto textbook of the field.
- The current PhD cohort comes from strikingly varied backgrounds — engineering, aeronautics,
  electrical, biology, geophysics, applied mathematics — reflecting the field's claim that a
  systematic approach in any domain eventually meets systems thinking.

## 5. MIT courses

- **15.871 — Introduction to System Dynamics.** Primarily about getting the *systems-thinking*
  mindset into your head: lots of chalkboard time, drawing causal loop diagrams, asking "what
  happens if we snip this loop?" — moving from linear to looping thinking.
- **15.872.** Applies those thought processes to more realistic scenarios and gets you comfortable
  with modeling tools; "takes the training wheels off." No right or wrong answer as long as you can
  build a good self-contained simulation that reaches an interesting conclusion. (Home of the Vasa
  example.)
- **15.873** *(relatively new)*. Sits between 871 and 872 with more emphasis on **business and
  policy.**

Both 871 and 872 use system dynamics software (see below).

## 6. Books

- **_Business Dynamics_ — John Sterman.** The "bible" of the field. The first couple of chapters
  cover the overview material in this skill; later chapters get specific about choosing modes of
  feedback and behavior and about building (mostly compartmental) models. *(Available in the Dewey
  Library; recommended starting point: grab a copy and read the first two chapters.)*
- **_The Fifth Discipline_ Fieldbook.** Not the whole book unless that's your thing, but **part two,
  "Systems Thinking,"** summarizes this material well. *(Also in Dewey.)*
- **_The Limits to Growth_.** Strong SD history and a controversial one. Applied **overshoot and
  collapse** to the earth; its specific dates were later used as the go-to illustration of why
  point prediction is hard in SD. Read it as a description of a **mode of behavior** and the
  **structure** that can drive overshoot and collapse in shared resources — not as a forecast.

## 7. Articles

*(Free and accessible on the MIT network.)*

- **"System Dynamics at Sixty: The Path Forward."** A personal favorite; asks where the field is
  *now* rather than 20–40 years ago. Essentially the article for the thesis that **system dynamics
  is not compartmental models — it's a mode of thinking**; choose the software and communication
  methods you need.
- **"Making the Numbers."** Applies the classic operations-management idea of a **capability trap**
  to the **valuation of stocks** — a neat bridge between OM and SD. (The lecture also references
  **compatibility/capability traps** and operational failure as recurring OM themes.)

## 8. Websites and communities

- **Creative Learning Exchange.** K–12-education-focused, with approachable animations (and iOS /
  Android apps) that make the diagrams less cold and abstract.
- **Tom Fiddaman's MetaSD.** He'll model anything interesting — e.g. the self-reinforcing nature of
  UFO sightings — a good place to browse worked examples when you're staring at blank software.
- **The System Dynamics self-study site.** Dense but thorough; walks through the fundamentals from
  open concept to detailed modeling, systematically, and is free and open.
- **Spurious Correlations.** For fun instances of correlation masquerading as causation (see the
  ice-cream/murder example).
- **Journal Club** (4th floor, a seminar series once the semester starts) and the **System Dynamics
  Society** (the field's professional society).

## 9. Software

The group uses many tools — the point is the thinking, not the software. Whatever gets the job
done is fine (you can build a causal diagram in **Excel** if sufficiently motivated, and the
**whiteboard** genuinely gets the job done — start by writing the variable you care about in the
middle and asking what pushes it up or down).

- **Vensim.** Free academic license; with an MIT email you can get essentially the full commercial
  ("Vensim professional") version for free. The gap between the personal learning edition and the
  commercial one is minimal until you hit it — then you'll want the commercial version.
- **Stella Architect.** Less used in this group but widely used generally; strong **storytelling
  mode** for building models up progressively without scaring people off, plus nice visuals.
- **NetLogo.** Agent-based modeling — useful when you can picture what a *single* agent would do but
  not the whole system: model one agent, then put many in a room and watch what emerges. Comparable
  to agent-based modeling in MATLAB/R with a friendlier wrapper.
- **En-ROADS.** A climate **policy** simulator with a full climate model underneath; built to elicit
  shared mental models and drive policy conversation, not to make point predictions. (See
  `examples.md`.)
