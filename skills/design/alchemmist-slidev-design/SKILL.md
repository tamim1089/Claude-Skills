---
name: alchemmist-slidev-design
description: Editorial, academic slide design system for Slidev decks in the style of the Alchemmist theme, covering stable grid, strong neutral typography, section-color identity, top pagination with an enlarged active number, stable footer logos, asymmetry, functional abstraction, slide archetypes, density control and deck-level quality gates. Use when creating, restyling or reviewing a Slidev deck, especially a research or technical talk that should look like a designed publication rather than a SaaS template.
---

# Skill: Alchemmist Editorial Slide Design in Slidev

## Purpose

Use this skill when creating or revising a Slidev deck that should feel
like the **Alchemmist slide deck reference**: editorial, academic,
restrained, highly structured, colorful without becoming decorative,
abstract without becoming vague, and visually coherent across many
different kinds of slides.

The target is **not** "minimal PowerPoint." The target is a small visual
language: a stable grid, strong typography, sparse but meaningful color,
persistent navigation chrome, deliberate asymmetry, and a few recurring
visual primitives that can be recombined without making every slide look
identical.

The reference implementation is `slidev-theme-alchemmist`. Its
documented features include clean typography, custom components,
built-in pagination, an automatic footer, colorful section markers, and
a table-style table of contents. The theme also exposes `Callout`,
`SectionMarker`, `Card`, `Quote`, `Image`, `AlchemmistFooter`,
split-image layouts, configurable pagination, and custom footer support.

------------------------------------------------------------------------

# 1. The visual thesis

The deck should feel like a **designed technical publication being
presented**, not a website stretched to 16:9.

Think:

-   Swiss / International Typographic Style
-   contemporary editorial design
-   research-lab presentation graphics
-   architecture-school critique boards
-   technical documentation with personality
-   restrained wayfinding systems
-   modernist posters, but with practical information density

Do **not** think:

-   SaaS landing page
-   dashboard
-   pitch-deck template
-   bento grid
-   glassmorphism
-   generic "AI presentation"
-   a collection of cards
-   centered title + subtitle + icon on every slide
-   gradient blobs and decorative 3D objects
-   "make everything visually interesting"

The design succeeds because the system is quiet enough that a single
abnormal object can become powerful.

------------------------------------------------------------------------

# 2. What is special about the reference image

The reference image establishes several unusually strong deck-wide
behaviors.

## 2.1 Pagination is part of the composition

The page numbers are not a tiny afterthought in a footer. They are
**wayfinding**.

The navigation sits near the top edge. Neighboring page/section numbers
remain small and quiet while the current number becomes visibly larger.
This creates a rhythm such as:

`01  02  03  04  05`

where `03` can become much larger, heavier, darker, or otherwise
optically dominant.

This does three jobs simultaneously:

1.  tells the audience where they are;
2.  creates a repeated graphic motif;
3.  gives the slide a visual anchor without adding decoration.

Treat the active number as a typographic object, not metadata.

### Rule

Inactive navigation should be visually subordinate. The active state
should usually differ through **scale first**, then weight/color if
needed.

Do not make every number equally loud.

------------------------------------------------------------------------

## 2.2 The footer behaves like institutional furniture

The logos at the bottom are stable and intentionally peripheral. They
are not content competing with the slide.

A logo lockup should:

-   occupy a predictable baseline;
-   remain optically small;
-   use consistent height rather than arbitrary width;
-   preserve original logo proportions;
-   have generous clear space;
-   avoid pills, cards, shadows, and containers unless the identity
    explicitly requires one;
-   remain in the same place across ordinary slides.

The audience should learn to stop consciously noticing the footer.

That is good.

Persistent elements should create **continuity**, not demand attention.

------------------------------------------------------------------------

## 2.3 The deck is colorful without being multicolored

The reference does not use color as confetti.

Color behaves more like **section identity**.

A section can own one strong hue. Neutral typography and backgrounds
then allow that hue to become memorable.

Good model:

-   neutral background
-   near-black primary text
-   quiet gray secondary text
-   one section accent
-   occasional tint derived from that accent

Bad model:

-   heading blue
-   diagram purple
-   callout orange
-   footer green
-   icon cyan
-   unrelated gradient

A slide should usually have one chromatic argument.

------------------------------------------------------------------------

## 2.4 Minimalism is achieved by hierarchy, not deletion

Do not interpret the reference as "use very little content."

It can support technical material because the hierarchy is extremely
explicit.

One element dominates. A few elements explain. Everything else recedes.

A useful mental ordering is:

**dominant idea → evidence → annotation → deck chrome**

Never let deck chrome compete with evidence.

------------------------------------------------------------------------

## 2.5 Abstraction remains functional

The abstract shapes, markers, large numerals, color blocks, crops, and
spatial gaps are not filler.

Every abstract element should perform at least one job:

-   grouping;
-   sequence;
-   emphasis;
-   comparison;
-   section identity;
-   direction;
-   scale;
-   boundary;
-   continuity;
-   conceptual metaphor.

If an object has no informational or compositional job, remove it.

------------------------------------------------------------------------

# 3. Core design grammar

## 3.1 Stable frame, variable interior

Keep a stable outer system:

-   margins;
-   pagination zone;
-   footer zone;
-   logo baseline;
-   title alignment anchors;
-   section color behavior.

Inside that frame, allow slides to vary radically.

One slide may be 80% image. Another may be one enormous sentence.
Another may be a technical diagram. Another may be a table. Another may
be nearly empty.

Consistency comes from the frame, not from repeating the same content
card.

------------------------------------------------------------------------

## 3.2 Asymmetry over automatic centering

Centering is reserved for moments that deserve ceremony:

-   opening title;
-   section break;
-   a single quotation;
-   a final statement.

Ordinary explanatory slides should usually use asymmetric alignment.

Prefer:

-   title upper-left + evidence lower-right;
-   narrow text column + large visual field;
-   oversized numeral on one side + explanation on the other;
-   diagram occupying an off-center region;
-   intentionally empty quadrant.

Asymmetry creates direction.

------------------------------------------------------------------------

## 3.3 Negative space is structural

Whitespace is not leftover area.

Before adding another element, ask whether the empty region is currently
doing useful work by:

-   separating concepts;
-   increasing emphasis;
-   creating tension;
-   balancing a large visual;
-   making the reading path obvious.

Do not "fill" an empty region merely because it exists.

------------------------------------------------------------------------

## 3.4 Use optical balance, not mathematical symmetry

A large dark title can balance a much larger pale illustration.

A tiny saturated marker can balance a medium neutral text block.

A logo may need more visual clear space than its bounding box suggests.

Judge visual weight, not only CSS dimensions.

------------------------------------------------------------------------

# 4. Typography

## 4.1 Typeface character

The reference belongs to the neo-grotesk / modern grotesk family of
thinking.

Suitable families include:

-   Helvetica / Helvetica Neue
-   Neue Haas Grotesk
-   Univers
-   Suisse
-   Akkurat
-   Graphik
-   Inter when a broadly available fallback is needed

The exact font matters less than these properties:

-   neutral construction;
-   strong regular and medium weights;
-   excellent numerals;
-   readable lowercase;
-   no ornamental personality;
-   clean punctuation;
-   good performance at both tiny navigation scale and huge display
    scale.

Avoid:

-   script fonts;
-   pseudo-handwriting for normal text;
-   futuristic "tech" fonts;
-   excessive monospace;
-   condensed display fonts for paragraphs;
-   all-caps everywhere.

Use monospace only when the semantics are actually code, terminal
output, addresses, identifiers, or another genuinely monospaced
artifact.

------------------------------------------------------------------------

## 4.2 Type hierarchy

Use a small number of roles.

### Display

For section numbers, huge statements, or title moments.

Approximately 2.5--6× body size depending on the composition.

### Slide title

Large enough to establish the reading entry point immediately.

Prefer one or two lines.

### Body

Readable from presentation distance.

Never shrink body text merely to preserve a layout.

### Annotation

For labels, references, captions, axis notes, and peripheral metadata.

Use carefully. "Minimal" does not mean "tiny."

### Chrome

Pagination, footer metadata, and other persistent navigation.

Small but still legible.

------------------------------------------------------------------------

## 4.3 Scale contrast

The system becomes expressive through **large jumps**, not ten subtly
different sizes.

Prefer something like:

-   80--110 px display
-   38--52 px slide heading
-   24--30 px supporting heading
-   18--24 px body
-   13--16 px annotation/chrome

Exact values depend on Slidev canvas dimensions and font metrics.

Do not use 24, 22, 20, 18, 17, 16, 15 as seven separate hierarchy
levels.

------------------------------------------------------------------------

## 4.4 Weight discipline

Use regular as the default.

Use medium or semibold for emphasis.

Reserve bold for moments that genuinely require it.

Do not compensate for weak hierarchy by bolding everything.

------------------------------------------------------------------------

## 4.5 Sentence case

Prefer sentence case.

Avoid all-caps headings unless a tiny navigational label genuinely
benefits from it.

The deck should feel literate, not branded by shouting.

------------------------------------------------------------------------

## 4.6 Line length

Body copy should usually remain within roughly 45--75 characters per
line.

A wide slide does not justify a wide paragraph.

Create a text column.

------------------------------------------------------------------------

## 4.7 Line breaks are design decisions

Do not allow important titles to wrap accidentally.

Write and break titles deliberately.

A two-line title should have semantic rhythm.

Bad:

`Understanding the architecture of` `modern operating systems`

Better when conceptually appropriate:

`Understanding modern` `operating systems`

------------------------------------------------------------------------

# 5. Color system

## 5.1 Base palette

Start with:

-   warm white or restrained light neutral background;
-   near-black primary text;
-   medium neutral secondary text;
-   faint rule/divider neutral;
-   one active accent.

Pure `#000` on pure `#fff` is allowed but often feels harsher than the
reference. Slightly softened neutrals can feel more editorial.

------------------------------------------------------------------------

## 5.2 Section colors

Assign a controlled accent to a section or conceptual family.

Example logic:

-   foundations → blue
-   systems → red
-   experiments → yellow
-   synthesis → green

The specific mapping is less important than consistency.

Once a color means something, do not casually reuse it for unrelated
decoration.

------------------------------------------------------------------------

## 5.3 Saturation budget

Strong color becomes powerful because most of the slide is neutral.

As a rough compositional heuristic, a normal content slide may devote
only 5--20% of visible area to strong chromatic color.

Section dividers can intentionally violate this.

------------------------------------------------------------------------

## 5.4 Tints

When a large area needs color, use a tint rather than the fully
saturated accent.

Use the saturated form for:

-   markers;
-   numbers;
-   tiny rules;
-   diagram focus nodes;
-   active navigation;
-   one critical word.

Use tints for:

-   large backgrounds;
-   comparison regions;
-   diagram territories;
-   quiet callouts.

------------------------------------------------------------------------

## 5.5 No decorative gradients by default

A gradient must encode something real: continuous magnitude, transition,
uncertainty, field strength, time, etc.

Never use a gradient merely because a flat region feels "empty."

------------------------------------------------------------------------

# 6. Grid and geometry

## 6.1 Use a real grid

Build the deck around a reusable grid rather than positioning each slide
independently.

A practical Slidev system can use:

-   12 columns;
-   fixed outer margins;
-   consistent column gaps;
-   dedicated top chrome zone;
-   dedicated bottom footer zone;
-   content region between them.

The exact number of columns is less important than reusing alignment
lines.

------------------------------------------------------------------------

## 6.2 Alignment anchors

Define a few invisible vertical anchors and reuse them relentlessly.

Examples:

-   primary left edge;
-   secondary text-column edge;
-   image boundary;
-   right annotation edge;
-   footer logo edge.

When unrelated elements share an edge across slides, the deck starts
feeling intentional.

------------------------------------------------------------------------

## 6.3 Baseline rhythm

Text blocks should feel vertically related.

Use a spacing scale rather than arbitrary margins.

Example conceptual scale:

`4 / 8 / 12 / 16 / 24 / 32 / 48 / 64`

Do not mechanically use every step. Use the scale to prevent random
spacing.

------------------------------------------------------------------------

## 6.4 Hard geometry

Default visual geometry:

-   rectangles;
-   lines;
-   columns;
-   circles when semantically useful;
-   flat fields;
-   sharp crops.

Rounded corners should be rare and modest.

Do not turn every piece of information into a rounded card.

------------------------------------------------------------------------

# 7. Persistent slide chrome

## 7.1 Top pagination

The theme supports built-in pagination and configurable positioning.

Use it as part of the visual language, not just a counter.

Recommended behavior:

-   place near top-right or along a deliberate top rail;
-   use small inactive numbers;
-   enlarge current number;
-   maintain generous gaps;
-   allow section accent to influence the active state;
-   hide pagination on cover slides or edge-to-edge image slides when it
    harms composition.

The Alchemmist theme supports deck-level pagination configuration and
per-slide disabling.

------------------------------------------------------------------------

## 7.2 Footer

The theme renders a footer automatically and permits per-slide
disabling.

Use a custom `ProjectFooter.vue` when the deck needs:

-   university logo;
-   laboratory logo;
-   conference identity;
-   project mark;
-   author/course metadata.

The footer should have a fixed optical height.

The theme exposes `--alchemmist-footer-height`; use it when custom
layouts need to reserve exactly the correct vertical space.

------------------------------------------------------------------------

## 7.3 When to hide chrome

Hide pagination/footer intentionally for:

-   cover;
-   cinematic full-bleed image;
-   section divider;
-   special diagram that truly requires edge-to-edge space;
-   final slide when identity is already explicit.

Do not hide it randomly because content overflowed.

Overflow means redesign the slide.

------------------------------------------------------------------------

# 8. Slide archetypes

Do not build one universal component. Build a vocabulary.

## 8.1 Cover

Minimal.

Usually:

-   title;
-   optional subtitle;
-   small author/context;
-   one abstract or conceptual visual;
-   no unnecessary chrome.

The cover establishes typography and color, not the entire information
architecture.

------------------------------------------------------------------------

## 8.2 Section divider

Use:

-   giant numeral or section marker;
-   one strong accent;
-   very short section title;
-   substantial empty space.

This is where scale can become dramatic.

------------------------------------------------------------------------

## 8.3 Thesis slide

One sentence or claim dominates.

Supporting evidence is secondary.

Good for:

-   definitions;
-   conclusions;
-   conceptual transitions;
-   "the important thing is..." moments.

------------------------------------------------------------------------

## 8.4 Text + visual

Do not automatically split 50/50.

Choose proportion from content.

Possible ratios:

-   35/65
-   40/60
-   60/40
-   25/75

The theme's `image-left` and `image-right` layouts support adjustable
`image-width`, and split images preserve aspect ratio while fitting
slide height.

Use this when a screenshot or photograph is truly central.

------------------------------------------------------------------------

## 8.5 Diagram slide

A diagram is the slide.

Do not put a diagram inside a card inside a grid inside a content
column.

Give it space.

Keep labels close to the things they label.

Use one accent to identify the focal path/node/state.

Remove diagram elements that do not contribute to the spoken argument.

------------------------------------------------------------------------

## 8.6 Evidence slide

For charts, tables, screenshots, measurements, or experimental results:

-   evidence gets the largest region;
-   title states the question or finding;
-   annotation points to the important part;
-   explanation remains short.

Do not duplicate every visible data value in prose.

------------------------------------------------------------------------

## 8.7 Comparison slide

Prefer spatial opposition over card duplication.

Examples:

`A | B`

or

large left field versus large right field.

Use common baselines so differences can be scanned.

Do not create two rounded cards merely because there are two things.

------------------------------------------------------------------------

## 8.8 Quote slide

Use quotation typography and whitespace.

Avoid giant decorative quotation marks unless they genuinely improve the
composition.

Attribution is quiet.

The quote itself should be the object.

------------------------------------------------------------------------

## 8.9 Table-of-contents slide

Treat the TOC as navigation, not a bullet list.

Use:

-   numbered rows;
-   section colors/markers;
-   aligned titles;
-   strong current/upcoming distinction.

The Alchemmist theme explicitly supports table-style contents and
colorful section markers.

------------------------------------------------------------------------

## 8.10 Code slide

Code should look like code, not a fake IDE screenshot unless the IDE
itself matters.

Show only the relevant region.

Use syntax highlighting quietly.

Do not make the code font tiny.

Highlight the important lines through restrained emphasis.

------------------------------------------------------------------------

## 8.11 Full-bleed visual

Use rarely.

A full-bleed visual becomes strong because most slides respect margins.

When using one:

-   crop intentionally;
-   remove normal chrome if necessary;
-   place text only where contrast is excellent;
-   do not cover the focal subject.

------------------------------------------------------------------------

# 9. Functional abstraction

The reference style is especially good at turning concepts into simple
visual structures.

Use these primitives before reaching for an illustration library:

## Sequence

Repeated marks moving along an axis.

## Hierarchy

Scale + vertical ordering.

## Boundary

A rule, field, or color change.

## Transformation

Before/after states connected by a minimal arrow or transition.

## Accumulation

Repeated objects becoming denser or larger.

## Selection

One colored object among neutral peers.

## Conflict

Two fields or directional systems opposing one another.

## Recursion

Repeated nested forms.

## Network

Sparse nodes and edges, not a giant decorative graph.

## Layering

Overlapping transparent or bounded regions only when layers are
conceptually real.

## Progress

Pagination, stepped marks, or a growing sequence.

Always start from the relationship you need to explain, then choose
geometry.

Never start with "what cool shape can I add?"

------------------------------------------------------------------------

# 10. Images and screenshots

## 10.1 Crop with intent

Screenshots should show the relevant interface region.

Do not shrink an entire desktop screenshot until nobody can read it.

Crop first.

Then enlarge.

------------------------------------------------------------------------

## 10.2 Preserve aspect ratio

Never distort screenshots or photographs.

The theme's split-image layouts explicitly preserve aspect ratio.

------------------------------------------------------------------------

## 10.3 Edge behavior

Images can:

-   align to the grid;
-   bleed to one edge;
-   occupy an entire side;
-   intentionally cross an internal grid line.

Do not place every image inside a floating card.

------------------------------------------------------------------------

## 10.4 Captions

Captions are quiet and aligned to the image edge.

They should not look like another body paragraph.

------------------------------------------------------------------------

# 11. Logos

The bottom logos in the reference are a major part of its professional
character.

Rules:

1.  normalize by **optical height**, not bounding-box width;
2.  keep generous clear space;
3.  never stretch;
4.  prefer SVG;
5.  avoid recoloring official marks unless brand rules permit it;
6.  keep the lockup position stable;
7.  use one visual baseline;
8.  separate identity from slide content;
9.  never enlarge a sponsor/institution logo just to fill empty space;
10. disable the footer only when the slide composition genuinely
    requires it.

------------------------------------------------------------------------

# 12. Slidev implementation strategy

## 12.1 Start with the theme

Deck frontmatter:

``` yaml
---
theme: alchemmist
themeConfig:
  pagination: true
  paginationPosition: top-right
  footer: true
  footerLogo: /assets/logo.svg
  footerLogoAlt: Project name
---
```

Use the theme as a **foundation**, not as permission to accept every
default unchanged.

------------------------------------------------------------------------

## 12.2 Create project-level design tokens

Define a small set of CSS variables for:

-   canvas background;
-   primary text;
-   secondary text;
-   rule color;
-   accent colors;
-   outer margin;
-   grid gap;
-   footer height;
-   display size;
-   heading size;
-   body size;
-   annotation size.

Do not scatter raw colors and spacing values throughout individual
slides.

------------------------------------------------------------------------

## 12.3 Build semantic classes

Prefer classes representing visual roles:

-   `.slide-kicker`
-   `.slide-title`
-   `.display-number`
-   `.annotation`
-   `.section-accent`
-   `.evidence`
-   `.quiet-rule`
-   `.logo-lockup`

Avoid a deck full of one-off classes such as `.move-this-left-17px`.

------------------------------------------------------------------------

## 12.4 Use Vue components only for repeated semantics

Good reusable components:

-   pagination treatment;
-   footer/logo lockup;
-   section marker;
-   quote;
-   callout;
-   figure caption;
-   comparison axis;
-   source note.

Bad reusable component:

`UniversalContentCard.vue`

Do not force heterogeneous information into the same container.

------------------------------------------------------------------------

## 12.5 Prefer CSS Grid for composition

Grid is ideal for:

-   asymmetric columns;
-   aligned evidence;
-   controlled gutters;
-   deliberate empty cells;
-   reusable slide geometry.

Flex is useful for small one-dimensional arrangements.

Absolute positioning should be reserved for intentional overlays or
poster-like moments, not used as the default layout engine.

------------------------------------------------------------------------

## 12.6 Use theme components selectively

The theme exposes `Callout`, `SectionMarker`, `Card`, `Quote`, `Image`,
and `AlchemmistFooter`.

Do not use a component because it exists.

Use it only when its semantic role matches the content.

Especially: **do not turn the deck into Card soup.**

------------------------------------------------------------------------

## 12.7 Split-image layouts

Example:

``` md
---
layout: image-right
image: /assets/screenshot.png
image-width: 60%
---

# The interface exposes the state directly

Short explanation here.
```

The theme hides ordinary pagination/footer for these edge-to-edge split
layouts. Respect that behavior unless there is a strong reason to
override it.

------------------------------------------------------------------------

## 12.8 Per-slide chrome control

Use:

``` yaml
---
pagination: false
footer: false
---
```

for exceptional slides.

Exceptions should remain exceptions.

------------------------------------------------------------------------

# 13. Information-design thinking

Before designing a slide, write its job in one sentence.

Examples:

-   "Show that latency rises sharply after queue saturation."
-   "Explain the three states of this protocol."
-   "Introduce the second section."
-   "Make the audience notice that these two architectures share the
    same bottleneck."

Then identify the **one visual relationship** that best expresses that
job.

Possible relationships:

-   bigger/smaller;
-   before/after;
-   inside/outside;
-   one/many;
-   same/different;
-   cause/effect;
-   sequence;
-   hierarchy;
-   convergence;
-   divergence;
-   distribution;
-   exception;
-   boundary.

Design the slide around that relationship.

------------------------------------------------------------------------

# 14. Density control

Do not solve overflow by shrinking.

Use this order:

1.  remove duplication;
2.  shorten prose;
3.  move detail into speaker notes;
4.  split the idea into two slides;
5.  convert prose into a visual relationship;
6.  crop evidence;
7.  only then make small typographic adjustments.

A deck is temporal. You are allowed to use the next slide.

------------------------------------------------------------------------

# 15. Rhythm across the deck

A beautiful deck cannot have every slide at maximum visual intensity.

Use rhythm:

**quiet → dense → quiet → visual → dense → section break**

Vary:

-   text density;
-   image scale;
-   accent area;
-   number of objects;
-   degree of asymmetry.

Keep stable:

-   typography;
-   margins;
-   palette logic;
-   navigation;
-   footer;
-   alignment system.

This combination creates coherence without monotony.

------------------------------------------------------------------------

# 16. Progressive disclosure

Slidev supports staged reveals.

Use them when sequence matters.

Good:

-   reveal steps of an algorithm;
-   introduce nodes in causal order;
-   expose a contradiction after the audience sees the baseline;
-   reveal the answer after a question.

Bad:

-   animate every bullet because animation exists;
-   fly elements in from random directions;
-   make the audience wait for decorative motion.

Motion should encode time, causality, or attention.

------------------------------------------------------------------------

# 17. Transitions

Default to subtle transitions.

A strong transition is justified when the conceptual relationship
benefits from continuity.

Examples:

-   same diagram changes state;
-   one object expands into the next slide;
-   section color takes over the canvas.

Avoid transitions that make the deck feel like a product demo.

------------------------------------------------------------------------

# 18. Anti-patterns

Never default to:

-   bento grids;
-   four identical cards;
-   giant rounded rectangles;
-   gradients for atmosphere;
-   purple/blue "AI" palettes by habit;
-   tiny body text;
-   all-caps headings;
-   random icon boxes;
-   decorative icons beside every heading;
-   emojis as bullets;
-   fake browser chrome;
-   unnecessary shadows;
-   floating 3D shapes;
-   excessive pills;
-   glass effects;
-   centered everything;
-   equal visual weight everywhere;
-   excessive border radius;
-   one template repeated on every slide;
-   text squeezed around visuals;
-   meaningless abstract blobs;
-   rainbow diagrams;
-   arbitrary font changes;
-   huge logos;
-   diagrams with dozens of tiny labels;
-   "visual interest" added after the information architecture.

------------------------------------------------------------------------

# 19. Quality gates

Before accepting a slide, ask:

### Meaning

Can I state the slide's job in one sentence?

### Entry point

Is it obvious where the eye should look first?

### Hierarchy

Is there one dominant object or idea?

### Reading path

Can the eye move through the slide without guessing?

### Grid

Do important edges align with established anchors?

### Typography

Are size and weight differences doing real work?

### Legibility

Can body text be read at presentation distance?

### Color

Does every non-neutral color have a reason?

### Abstraction

Does every shape encode meaning or composition?

### Whitespace

Is empty space intentional?

### Chrome

Are pagination and footer present or absent for a reason?

### Consistency

Does the slide belong to the same deck without looking copied from the
previous slide?

### Reduction

Can anything be removed without losing meaning?

If yes, remove it.

------------------------------------------------------------------------

# 20. Deck-level quality gates

Before shipping:

-   inspect the deck as thumbnails;
-   check whether every slide has the same composition;
-   check whether some slides are accidentally much denser;
-   verify section colors remain semantically consistent;
-   verify logos do not jump position;
-   verify pagination does not collide with content;
-   verify footer height remains stable;
-   verify all screenshots remain readable;
-   verify no slide solved overflow by tiny type;
-   verify title sizes are consistent by role;
-   verify edge-to-edge slides intentionally break the frame;
-   verify section breaks create rhythm;
-   verify diagrams use the same visual vocabulary;
-   verify colors remain accessible;
-   verify exported PDF preserves fonts and SVGs.

Thumbnail inspection is crucial: hierarchy problems that are difficult
to notice while editing become obvious immediately.

------------------------------------------------------------------------

# 21. Recommended workflow for an AI/agent creating the deck

## Phase 1: Understand

Read all source material.

Do not design yet.

Extract:

-   narrative;
-   sections;
-   claims;
-   evidence;
-   diagrams needed;
-   screenshots needed;
-   logos/identity;
-   citations.

## Phase 2: Compress

For each slide, define:

`purpose → dominant object → supporting evidence → annotation`

If a slide has two unrelated purposes, split it.

## Phase 3: Assign archetypes

Choose an archetype for each slide.

Do not choose the same archetype repeatedly unless the content truly
requires it.

## Phase 4: Establish visual system

Lock:

-   font;
-   type scale;
-   neutral palette;
-   section accents;
-   grid;
-   margins;
-   pagination;
-   footer;
-   logo lockup.

Do this before polishing individual slides.

## Phase 5: Compose

Design from largest visual mass to smallest.

Order:

1.  dominant field/object;
2.  title;
3.  evidence;
4.  labels;
5.  annotation;
6.  chrome.

Do not begin by styling tiny details.

## Phase 6: Reduce

Remove anything that does not improve:

-   meaning;
-   navigation;
-   grouping;
-   emphasis;
-   identity.

## Phase 7: Inspect as a sequence

A slide is not an isolated poster.

Check the slide before and after it.

Ask whether the transition in density, color, and scale feels
intentional.

## Phase 8: Render and inspect

Render the actual Slidev deck.

Never trust code alone.

Check:

-   clipping;
-   line wrapping;
-   font loading;
-   image crop;
-   footer collisions;
-   pagination;
-   contrast;
-   alignment;
-   export.

------------------------------------------------------------------------

# 22. The key mindset

The deepest rule of this design language is:

> **Do not decorate information. Give information a spatial form.**

The deck should feel intelligent because the visual structure reveals
the structure of the idea.

A giant number is not there because giant numbers look cool. It is there
because the audience is entering section 03.

A red field is not there because the slide needs color. It is there
because red identifies a conceptual territory.

A huge empty region is not unfinished. It may be what makes the
important object legible.

A footer logo is not an ornament. It is persistent identity.

A cropped screenshot is not incomplete. It is an editorial decision
about what the audience needs to see.

This is the difference between **minimalism as emptiness** and
**minimalism as precision**.

------------------------------------------------------------------------

# 23. Reference-specific implementation notes

The Alchemmist theme is especially suitable because its existing
architecture already treats several of these ideas as first-class
presentation primitives:

-   clean typography;
-   automatic pagination;
-   automatic footer;
-   per-slide disabling of pagination/footer;
-   configurable top-right pagination;
-   custom footer component;
-   footer logo support;
-   colorful section markers;
-   table-style table of contents;
-   `Callout` and `SectionMarker`;
-   `Card`, `Quote`, `Image`, and `AlchemmistFooter`;
-   `image-left` and `image-right` layouts;
-   configurable `image-width`;
-   preserved split-image aspect ratios;
-   edge-to-edge split-image behavior;
-   a dynamic footer-height CSS variable.

Use those capabilities instead of rebuilding basic chrome independently.

But do not confuse **theme features** with **design decisions**. The
theme supplies primitives. The deck author still decides hierarchy,
rhythm, cropping, density, abstraction, and narrative.

------------------------------------------------------------------------

# 24. Final compact rule set

When uncertain, follow these rules:

1.  One slide, one intellectual job.
2.  One dominant visual hierarchy.
3.  Stable outer frame, variable interior.
4.  Use a real grid.
5.  Prefer asymmetry.
6.  Keep typography neutral and large enough.
7.  Use large scale jumps.
8.  Use sentence case.
9.  Restrict color.
10. Give sections color identities.
11. Make active pagination visibly active.
12. Keep logos peripheral and stable.
13. Treat whitespace as structure.
14. Let evidence dominate evidence slides.
15. Crop screenshots aggressively but honestly.
16. Preserve image aspect ratios.
17. Do not use cards by default.
18. Do not use rounded containers by default.
19. Do not use gradients without semantic reason.
20. Do not use icons without semantic reason.
21. Do not make every slide visually loud.
22. Use abstraction to encode relationships.
23. Split overloaded slides instead of shrinking text.
24. Use motion only to explain sequence or attention.
25. Render and visually inspect the real output.
26. Inspect the entire deck as thumbnails.
27. Keep repeated chrome exact.
28. Break the grid only deliberately.
29. Remove anything that exists merely to "make it prettier."
30. Make the idea itself produce the composition.

------------------------------------------------------------------------

## Source basis

This skill was built from the supplied Alchemmist theme material and the
shared deck reference. The source documentation describes the theme as a
modern customizable Slidev theme with polished typography, color tokens,
layout components, built-in pagination, automatic footer behavior,
colorful section markers, and table-style contents. It also documents
custom footer configuration, top-right pagination, split-image layouts,
reusable components, and per-slide chrome controls.

The strongest visual observations from the shared reference are
preserved here as explicit rules: **top pagination with an enlarged
active number, stable bottom logo lockups, restricted but vivid color,
editorial whitespace, asymmetric composition, modern grotesk typography,
and abstract visual elements that remain practical rather than
decorative.**
