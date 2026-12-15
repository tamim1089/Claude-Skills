# Engineering and scientific slide decks
## A design, teaching, research, and Slidev manual

Use this guide to build a lecture, lab walkthrough, research talk, design review, field briefing, or technical defense. Start with what someone should understand, inspect, or decide. Then choose what to put in front of them and where it belongs on screen.

**Three decisions per slide**

1. **Role.** What job does the slide do in the deck? A title slide identifies the talk. A prediction slide asks people to think. A thank-you slide ends the talk and can stay on screen during questions.
2. **Evidence.** What does the audience need to see? That could be a photograph of the damaged part, a schematic of the signal path, a physical sample at two magnifications, a derivation, a transcript, a real measurement, or a combination.
3. **Placement.** Where should the headline, evidence, explanation, labels, credit, and any persistent marks go? Let the relationship between the elements determine the layout.

The last part of this manual carries over all 216 engineering applications from the original reference. The new families cover what a complete deck needs around and between those slides. Placements and ranges in this guide are design starting points. Use the display, the audience, the source material, and any institutional requirements to decide where to adjust.

## Contents

- [Start with the audience and the question](#start-with-the-audience-and-the-question)
- [How to teach without sounding like a pitch](#how-to-teach-without-sounding-like-a-pitch)
- [Choose the visual the audience actually needs](#choose-the-visual-the-audience-actually-needs)
- [Build the deck’s repeating frame](#build-the-decks-repeating-frame)
- [Slide families and layout recipes](#slide-families-and-layout-recipes)
- [Fit the system to the field](#fit-the-system-to-the-field)
- [Research-to-deck workflow](#research-to-deck-workflow)
- [Build and check the deck in Slidev](#build-and-check-the-deck-in-slidev)
- [A worked sequence from real engineering](#a-worked-sequence-from-real-engineering)
- [Teaching, design, and implementation sources](#teaching-design-and-implementation-sources)
- [Engineering applications from the original catalog](#engineering-applications-from-the-original-catalog)

## Start with the audience and the question

Write a brief before making slides. Use these fields and fill gaps from the assignment or the audience. State any assumptions that could change the deck.

| Field | What to write |
|---|---|
| Audience | What they already know, what they can read at projection size, and which terms need explaining |
| Occasion | Class, capstone, lab, design review, research seminar, poster defense, onboarding, or another use |
| Main question | One sentence in the language the audience would use |
| Desired outcome | What someone can explain, calculate, recognize, or decide afterward |
| Evidence | Which claims need measurements, examples, primary sources, figures, or live inspection |
| Viewing conditions | Time, room or screen, accessibility needs, display ratio, live or self-paced |
| Deliverable | Editable Slidev project, source list, notes, and any other formats requested |

| Deck purpose | A useful order |
|---|---|
| Teach a mechanism | Familiar case → prediction → mechanism in parts → worked example → new case → recap |
| Explain an experiment | Question → setup → what changed → what was measured → result → uncertainty → follow-up |
| Defend a design | Decision → constraints → alternatives → chosen architecture → verification → open issues → requested approval |
| Teach a procedure | Expected result → tools and starting state → demonstration → guided attempt → common error → self-check |
| Present a paper | Research question → prior result and gap → method → strongest result → counterexample or limit → conclusion |
| Reconstruct an incident | Observed impact → first evidence → timeline → competing causes → correction → retest |
| Brief a field team | Site and scope → relevant equipment or conditions → sequence → checkpoints and stop conditions → handover |

Arrange the deck around dependencies. If slide 9 uses a concept from slide 4, introduce it on slide 4 only as far as the audience needs it there. Repeat the same object, symbol, scale, orientation, or color when it helps people see the connection. Put the reason for the next slide in the last line of the speaker notes. For a self-paced deck, make necessary transitions visible.

## How to teach without sounding like a pitch

| Failure you can hear or see | Repair |
|---|---|
| A grand opening about the future | Open with an object, observation, surprising result, or real question the talk can answer. |
| A title that sounds impressive and says little | Name the object and what happened. “The output voltage dips when the load steps up” gives the audience something to look for. |
| A claim appears before the audience knows the objects | Name the parts in a photo or schematic, show the movement or relationship, then state the claim. |
| A term is defined using harder terms | Show one instance, give a plain definition, then give the precise term and its scope. |
| Bullets deliver a lecture in miniature | Keep visible what someone must inspect, compare, or remember. Put explanations, handoffs, and optional detail in notes. |
| An analogy starts driving the explanation | Say exactly which parts correspond and where the analogy stops. Return to the real mechanism. |
| The deck jumps from a formula to a polished chart | Show one worked substitution with units, then tie the resulting quantity to an axis or physical feature. |
| A table reports a win without a fair comparison | Name the baseline, operating condition, units, and the quantity measured. Expose different conditions or missing cases. |
| An example merely repeats a definition | Ask people to predict what changes when one condition changes. Reveal the answer and the reason after a pause. |
| The ending restates all the section titles | Return to the opening question, give the answer in its tested scope, and show the limit or next decision. |
| Every slide says “key,” “critical,” “revolutionary,” or “robust” | Cut the adjective or replace it with the observation that earns it. Specify what “robust” survived. |
| A speaker reads every line on the screen | Use visible text for labels, exact wording, steps people need to follow, captions, units, or concise claims. Keep live narration in notes. |

### Turn learning research into a decision

- **Signal the feature that matters.** Put a thin highlight around the valve that closes or mark the exact sampling edge. Keep labels next to their referents. In experiments, these choices are related to signaling and spatial or temporal contiguity. The evidence is about learning tasks and audiences, with effects that vary by design and context. [Noetel et al., 2022](https://doi.org/10.3102/00346543211052329) · [Mayer and Fiorella](https://doi.org/10.1017/9781108894333.019)
- **Give result slides a claim the evidence can support.** Use a question for a prediction, a name for a reference sheet, and a plain sentence for a conclusion. Garner and Alley compared two slide sets with 110 engineering students. Their assertion–evidence set combined several design changes, so the study supports the combined approach in that setting. [Garner and Alley, 2013](https://pure.psu.edu/en/publications/how-the-design-of-presentation-slides-affects-audience-comprehens/)
- **Show one worked example and then remove some help.** First show the given values, decision, intermediate steps and result. Then offer a partly worked example or a different case. With experienced audiences, move faster through familiar steps. [Atkinson et al., 2000](https://doi.org/10.3102/00346543070002181) · [How People Learn II](https://www.nationalacademies.org/read/24783/chapter/7)
- **Make participation do intellectual work.** Ask for a prediction, an interpretation of a trace, a check of an assumption, or a choice between explanations. Give corrective feedback with the reason. The undergraduate STEM meta-analysis concerns active-learning instruction across courses. Treat this as evidence about course instruction. Evaluate the effect of an individual slide in its own setting. [Freeman et al., 2014](https://pubmed.ncbi.nlm.nih.gov/24821756/) · [Roediger and Karpicke, 2006](https://doi.org/10.1111/j.1467-9280.2006.01693.x)
- **Use motion when time or movement matters.** Use a trace, slowed clip, sequence of frames, or deliberate reveal when it lets people follow a change. Freeze the decisive frame and give people time to compare it. Provide a still or short transcript for static exports and accessibility. Experiments comparing narrated animations and annotated stills illustrate why format and task have to be considered together. [Mayer et al., 2005](https://pubmed.ncbi.nlm.nih.gov/16393035/)
- **Write for how the deck will be read.** In a room, explain the drawing while people look at it. For independent study, provide enough written context and descriptions to use it without the talk. Keep captions, access alternatives, and exact notation available where they are needed. [MIT MechE Communication Lab](https://mitcommlab.mit.edu/meche/commkit/technical-presentation/) · [W3C complex images](https://www.w3.org/WAI/tutorials/images/complex/)

### Write the title after you know the point

| Situation | Example |
|---|---|
| Introduce the object | “Inside a centrifugal pump” |
| Ask for a prediction | “What happens to flow when we partly close the valve?” |
| Explain the mechanism | “The valve raises the head the system needs at a given flow” |
| State a bounded result | “At this pump speed, added restriction moves the operating point to lower flow” |
| Close the explanation | “Read the operating point where the two curves meet” |

Write notes in ordinary spoken sentences. Read the opening, every transition, and the ending aloud. Cut sentences that say only that the topic is important or that you are about to explain it. Use precise technical terms where they carry meaning. If a sentence could be pasted into a presentation about any other subject, give it a concrete job or remove it.

## Choose the visual the audience actually needs

| Audience needs to see | Choose | Preserve |
|---|---|---|
| What a real object, site, or failure looks like | Real photo or video frame | Provenance, orientation, physical scale when relevant, and enough surrounding context |
| Where a detail lives on an object | Overview photo with crop or callout | Connection between the two views, location cue, and scale on the detail |
| What is hidden behind a surface | Section drawing, authorized cutaway photo, or volumetric slice | Section plane and view direction. Identify illustrative reconstruction as such. |
| Which components connect and how | Schematic, block diagram, topology, or piping and instrumentation diagram | Connection semantics, signal or material direction, and boundary |
| What moves in what order | Storyboard, time-aligned frames, sequence diagram, or video | Common orientation, timestamps or order, and the reference frame |
| What a model predicts | Simulation field, mesh, or derived figure | Variable, units, scale, boundary conditions when relevant, and simulation label |
| What a sensor measured | Photograph of setup plus a trace, instrument capture, or plotted data | Channel, units, calibration or conditions, and exact point in the setup |
| How an idea is expressed mathematically | Equation with a physical example or marked diagram | Symbol definitions, units, assumptions, and the interpretation of the result |
| What the software or document said | Cropped screen capture, terminal output, code, or document excerpt | Exact text, version and context. Redact sensitive fields and mark changes. |
| Which region or routes matter | Map or plan with meaningful layers | View, units or scale, source, uncertainty or coverage, and accessible encoding |
| How two conditions differ | Matched panels, common axes, or carefully registered overlay | Same scale, viewpoint, time reference, and preprocessing when they need to match |
| How often an outcome occurs | Distribution, interval plot, or chart with individual points | Denominator, sample, uncertainty and data exclusions that affect interpretation |

**Image workflow.** Prefer the actual subject. Search by instrument, model number, part, program, paper, test site, failure mode or repository. Open the original figure page, check the creator and reuse terms, and record credit and any crop or redraw. A picture of a similar object can teach geometry if its identity and differences are clear. A reconstruction can teach a mechanism if it is visibly labeled as a reconstruction. Use real site photos, observed artifacts and measured traces as evidence of the real event.

**Photo placement.** Full bleed works when the subject needs the canvas and a quiet area can carry the title. Use a separate text block when the photo has important detail everywhere. If a crop would remove scale, an inlet, or an orientation cue, use `contain` or pair the crop with an overview. On comparison slides, match viewpoint and size when the evidence supports it. A full-width photo with one well-placed annotation can do more than a grid of photographs that all say the same thing.

**Diagrams and charts.** Reuse the physical geometry from the previous slide when moving from a photo to a schematic. Give each arrow a meaning. Use the same axes for like-for-like comparisons and name intentional scale differences. Keep units on axes and color bars. Carry source conditions into captions. If a scale bar is unknown, use qualitative labels and explain the limitation. Plan the digital contrast, add labels or line styles alongside color, and inspect the projected or reduced-size version. [Rougier et al., 2014](https://doi.org/10.1371/journal.pcbi.1003833) · [W3C text contrast](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html) · [W3C graphical contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

**Alt text and credits.** Give informative images a short description of their function in the slide. Put detailed scales, values, and relationships in nearby text or a linked description where needed. Use empty alt text for a purely decorative mark when its name is already present. For each asset, record the original URL, creator, figure or page, license or use basis, date accessed, changes, local path, and intended slide. Keep a discreet credit by the asset when required and a fuller citation in notes or references. Check logo permissions separately from image permissions. [W3C images tutorial](https://www.w3.org/WAI/tutorials/images/) · [NASA image and media guidance](https://www.nasa.gov/nasa-brand-center/images-and-media/)

## Build the deck’s repeating frame

Pick a deck-wide arrangement for the recurring elements. Reserve space before placing content. Treat cover, section opener, full-bleed exhibit, closing and appendix as deliberate variants of the same system.

| Mode | Top-left | Top-right | Bottom-left | Bottom-right |
|---|---|---|---|---|
| Header bar | Approved institution or event marks with clear space | Page count or short section title | Local source credit if needed | Available for another local credit or figure label |
| Transparent footer | Slide headline in content area | Free for content | Approved logos directly on the slide background, with no bar | Page count |
| Transparent footer, top count | Headline inside its own content grid | Page count in a reserved corner | Approved logos directly on slide background | Local credit if the visual is on the right |
| Content-first | Headline and section text if useful | Small count | Figure credit as needed | Optional approved wordmark |
| Cover and close | Main title or closing line in the layout | Usually clear | Host or sponsor marks when needed | Page count can be hidden if it adds nothing |
| Full-bleed exhibit | Caption and approved logo in a clear region, if needed | Count only if legible and unobtrusive | Image credit with sufficient contrast | Available for a small caption or other required credit |

Use the same page-number corner on regular slides. If a full-bleed slide needs an exception, use a dedicated layout with a defined exception. Count actual slides as `current / total` for navigation by default, including hidden-count covers in the total. Use a separate appendix numbering scheme only when someone needs to reference it that way, and verify the labels in live and exported views. Keep section numbers distinct from page numbers.

### Fit and alignment

- Start with a 16:9 canvas. On a 980-pixel Slidev canvas, try a 44-pixel side gutter, 48–54 pixels of reserved space for a header bar, and 38–44 pixels for footer marks. For a 2-column slide, start with a 24–36-pixel gap. Increase these values if marks, captions or venue conditions need it.
- As a projection starting point at 980 pixels, try 38–46 pixels for cover titles, 29–36 for body-slide titles, 19–23 for body text, 14–17 for figure labels, and 11–13 for secondary credits and page numbers. Inspect the smallest labels at actual screen size. Use a larger size for anyone who needs to read an axis or a code snippet from the room.
- Set headline, main content, credit, and repeated marks on a shared grid. Leave minimum clear space around logos, follow brand rules, and keep their relative visual weight consistent. Use the supplied monochrome asset on a suitable surface when the brand supports it.
- Let logos sit directly on the slide when using a transparent footer. Match the footer to the slide background. Keep a dense figure from entering that reserved band. In the bar mode, use a single calm surface and a divider only if needed.
- Use icons for recognizable functions such as hazard, time, and measurement. Pair unfamiliar icons with words. Place icons where the associated information lives. A repeated icon belongs in the frame only when it communicates persistent navigation or status.
- Use a cover with real context, keep body slides quiet, and let the media carry visual variation. Engineering drawings, archival photographs, code, and microscopy can share a grid and typography while retaining their own visual conventions.

Check a full-screen slide from the farthest plausible seat. Check a thumbnail for hierarchy, and a 100% render for label legibility. On each slide, identify where the eye lands first. If it lands on a logo or on the wrong part of a figure, adjust the relative size, contrast, and placement.

## Slide families and layout recipes

Each row specifies a usable composition. Combine a role, a visual and a frame mode. Reuse the composition when the underlying relationship repeats.

### Opening and orientation

| Slide type | Where the elements go | When to use it |
|---|---|---|
| Plain title slide | Large left-aligned title at the vertical center, subtitle below, author and venue along the lower edge. | Use when the question, paper, or event title carries the opening. |
| Title with a real photograph | Title and authors on the left third, real subject on the right two thirds, credit below the photo. | Use when the audience should immediately recognize an apparatus, site, or event. |
| Full-bleed title photograph | Photo fills the slide, title in a clear area or on a local solid scrim, credit in a corner. | Use when the setting itself matters and text stays legible. |
| Title with a technical drawing | Title on the left, one drawing or schematic on the right, minimal annotation. | Use when the system is best introduced through its geometry or connections. |
| Archival opening | Archival image at large scale, date and place next to it, talk title in the remaining space. | Use when the historical setting explains a design choice or question. |
| Question opening | One concrete question centered high, single example or observation below. | Use when the audience can see the problem before knowing the technical terms. |
| Observation opening | Photo, trace or excerpt centered, short factual caption immediately below. | Use when a real observation motivates the whole talk. |
| Two-object opening | Two matched objects or images side by side, short labels on a shared baseline. | Use when explaining why similar-looking cases behave differently. |
| Problem and stakes | Evidence on the left, consequence and affected people or system on the right. | Use when the consequence is specific and documented. |
| Deck roadmap | Three to five stages across one line, current stage visually marked. | Use when the audience will benefit from knowing the route through a long deck. |
| Outcome slide | One sentence at the top, short list of tasks the audience will be able to do below. | Use in instruction when outcomes can be demonstrated. |
| Audience baseline | Prompt at the top, familiar example or diagnostic task in the center. | Use to gauge what can be assumed in a live session. |

### Transitions, participation and teaching

| Slide type | Where the elements go | When to use it |
|---|---|---|
| Section divider | Section title in a stable position, one short question or image tied to that section. | Use for a real change of topic, scale or task. |
| Return to the same object | Repeat the prior image at the same size and location, then change which part is highlighted. | Use to move to a new component while preserving orientation. |
| Scale ladder | Overview, component and detail shown left to right, each connected by a crop or leader. | Use when the audience must connect a small feature to a larger system. |
| Preview before detail | Small system map on the left, selected component enlarged on the right. | Use to explain a subsystem without losing its context. |
| Define by example | Real example large on the left, term and short definition on the right. | Use when a term becomes easier to understand after seeing an instance. |
| Example and non-example | Two matching panels and the discriminating feature called out on each. | Use when people confuse neighboring categories or boundary cases. |
| Label the parts | One clear figure with local labels and a short title that names the task. | Use before asking the audience to follow a mechanism. |
| Explain a causal chain | Cause, intermediate change and effect arranged in order with labeled arrows. | Use when leaving out the middle step would create a false explanation. |
| Predict before revealing | Prompt above a setup, possible outcomes below, answer revealed in place or on the next slide. | Use when learners can reason from a relationship they already know. |
| Choose and explain | Two or three plausible options under a shared prompt, with room for a vote. | Use when the reasoning behind the choice matters. |
| Worked example | Given values and figure on the left, reasoning and result on the right. | Use for one complete solution that a learner can follow with units. |
| Partly worked example | Keep the same layout as the worked example and leave a meaningful step for the learner. | Use to move from following a procedure to doing part of it. |
| Find the mistake | Show an authentic-looking calculation, diagram or measurement with one meaningful mistake, then reveal the correction. | Use to expose a predictable misconception and explain the consequence. |
| Change one condition | Keep the setup and controls stable. Place the changed input and its effect in the same positions as before. | Use to teach how a mechanism generalizes. |
| Retrieval check | One short prompt over clear space, answer and reason revealed after a pause. | Use to check recall or reasoning from an earlier part of the deck. |
| Transfer case | New object or setting on the left, familiar relationship to apply on the right. | Use to see whether the learner can apply the idea outside the first example. |
| Recap with the original image | Opening image returns with two or three meaningful annotations and the answer beside it. | Use to close the loop without reciting the agenda. |

### Photographs, field evidence and physical artifacts

| Slide type | Where the elements go | When to use it |
|---|---|---|
| Single evidence photo | Large photo centered, observation as headline, concise caption and credit underneath. | Use when a real photo alone supports the point. |
| Photo plus explanation | Photo occupies roughly two thirds of the slide, short explanation sits beside it. | Use when the image needs context or a label key. |
| Full-bleed field photo | One field photo fills the frame, credit and observation placed in a safe edge region. | Use to show a site, scale, or actual use context. |
| Photo with local labels | Large photo in the body, labels outside busy regions with short leader lines. | Use to teach part names or locate an observed condition. |
| Overview and detail crop | Whole object on the left, outlined crop region linked to a larger detail on the right. | Use when the detail would be disorienting alone. |
| Measured detail | Close-up centered, ruler or calibration scale adjacent, actual dimension called out. | Use when size is the point of the photograph. |
| Before and after photos | Same subject, viewpoint, scale and crop across two panels, with condition labels. | Use when the physical change is directly observable. |
| Same object from two angles | Two views aligned along a common edge, orientation arrows or names above. | Use when a feature is hidden from one direction. |
| Assembly photo sequence | Three or four successive photos on a shared baseline, the action named beneath each. | Use to teach a process in which hand position or orientation matters. |
| Three photo conditions | Equal panels at matched scale, condition labels above each photo. | Use to compare three stages, specimens or settings. |
| Field photo and map | Photo on the left, site map with camera direction and location on the right. | Use when location helps explain the observation. |
| Prototype in use | Photo of the device and operator or site at center, operating context in a small inset. | Use when installation, handling or environmental constraints matter. |
| Failure macro and micro | Whole failed part on the left, detailed surface or microscopy on the right, scale on both views where known. | Use to relate a material signature to its location on the part. |
| Photo and source excerpt | Object or event photo on one side, original label or log excerpt on the other. | Use when the audience needs to connect physical and documentary evidence. |
| Real instrument screen | Enlarged screen area in the center with adjacent annotations for channel, timing and trigger. | Use to explain the actual reading or operator interface. |
| Photo and traced outline | Real image with a switchable or companion outline that follows its features. | Use when the geometry is hard to see in the raw photo. |
| Still with motion strip | One large decisive frame and a small strip of three time-stamped frames below. | Use when a video needs a static equivalent. |
| Negative evidence photo | Overview and detail of the place inspected, with a short note on the resolution and coverage. | Use to document what was observable during an inspection. |

### Drawings, diagrams, models and math

| Slide type | Where the elements go | When to use it |
|---|---|---|
| Photo to schematic | Real photograph left and schematic right, corresponding components use the same labels. | Use to show what the schematic abstracts. |
| Schematic alone | One readable schematic centered, only relevant path or node highlighted. | Use when connections and their meaning are the question. |
| Block diagram with mapping | Blocks in the body, with a compact legend or physical mapping at the edge. | Use when functional stages need to be tied to physical parts. |
| Layered schematic reveal | Fixed diagram remains in place while inputs, path, and output are introduced in order. | Use when teaching one mechanism through a large system. |
| Topology with one path | Topology centered, route highlighted from origin to destination, other nodes subdued. | Use when the routing choice or dependency matters. |
| System boundary with external actors | Boundary at center, actors outside it, labeled arrows crossing it. | Use when ownership, trust, or exchange matters. |
| Flow path over actual geometry | Drawing or photo in the body, flow arrows overlaid only on the route being explained. | Use when the shape or physical position affects flow. |
| Section with plane locator | Small locator view beside a large cross-section, cutting direction visible. | Use to explain internal structures without confusing view direction. |
| Exploded physical assembly | Components arranged along the assembly axis, item labels near each component. | Use to explain how parts fit or are removed. |
| Dimensions on a drawing | Dominant drawing with dimension lines, units, datum, and relevant tolerance. | Use when fit or physical interface is the subject. |
| Schematic and timing trace | Small schematic or trigger route above, aligned signal traces below. | Use when an electrical or software event must be tied to a component or state. |
| Mechanism in three states | Equal panels for before, during, and after, fixed viewpoints and clear state labels. | Use when motion or contact changes the mechanism. |
| Code and execution trace | Short code on the left, state or output on the right, corresponding steps highlighted. | Use when learners need to understand what a specific line does. |
| Equation and physical object | Equation and variable key on one side, corresponding forces or geometry on the other. | Use when a symbol is easier to remember through its referent. |
| Derivation in stages | Start relation at the top, assumptions or operations near the changed terms, final form below. | Use when the audience needs to see where the result came from. |
| Dimensional check | Expression on the left, unit cancellation and resulting dimension on the right. | Use when units can catch a common calculation error. |
| Physical analog with limits | Real system and analog side by side with corresponding parts labeled. State the limit beneath. | Use when the analogy illuminates one relationship. |
| Annotated model field | Simulation field centered with color bar next to it, boundary condition and quantity identified. | Use to show the location and meaning of a modeled phenomenon. |

### Measurements, excerpts and research evidence

| Slide type | Where the elements go | When to use it |
|---|---|---|
| Claim with single chart | Bounded result as the headline, one chart in the body and conditions below. | Use when one figure can directly support the result. |
| Chart with mechanism inset | Large chart plus a small photo, schematic or state showing why a feature occurs. | Use when the shape in the data needs a physical explanation. |
| Measured against predicted | Shared axes or matched panels, measured and predicted explicitly distinguished. | Use to judge agreement under comparable conditions. |
| Detail and context plot | Full-range plot alongside a marked zoom. Keep the zoom boundaries visible on the original. | Use when both the overall regime and a local feature matter. |
| Raw and processed views | Aligned raw signal and processed signal with transformation or filter named. | Use when preprocessing could change what people infer. |
| Common event across traces | Two or more traces on a common time base with one event marker. | Use to infer order and compare response delays. |
| Distribution and representative case | Distribution on one side, representative or labeled example on the other. | Use to connect the population to an instance without generalizing from that instance. |
| Map with measured points | Spatial field and actual observations together, separate symbol key for samples. | Use to show where the result is supported by measurements. |
| Uncertainty and scope | Estimate or trend centered with uncertainty encoding, limits visible beside it. | Use when the uncertainty changes the conclusion. |
| Counterexample slide | Original evidence large, expectation and mismatch in a short sidebar. | Use to show where a broad claim fails. |
| Methods at a glance | Question above a row of preparation, intervention, measurement and analysis. | Use to orient the audience before showing technical details. |
| One changed variable | Side-by-side test conditions with the changed variable highlighted and shared controls below. | Use to explain the comparison that identifies an effect. |
| Exact quote or standard clause | Short cited excerpt center-left, emphasis on decisive words, source and edition directly below. | Use when precise wording is relevant to the reasoning. |
| Data and provenance | Table or figure at center, dataset or instrument provenance directly beneath. | Use when how the evidence was produced determines how it may be interpreted. |
| Competing explanations | Two mechanisms and their predictions side by side, discriminating observation on a common bottom row. | Use when the evidence could plausibly support several accounts. |
| Research gap | Prior result on the left, unresolved condition on the right, exact question beneath. | Use when the open question follows from specific prior work. |
| Evidence with a linked source | Large evidence on the left, small citation key with figure, page or section on the right. | Use when reviewers may need to find the original quickly. |

### Closing, questions and backup

| Slide type | Where the elements go | When to use it |
|---|---|---|
| Answer to the opening question | Repeat the opening question in a small line, put the answer large with a supporting visual below. | Use when the deck built toward one answer. |
| Summary with scope | Two or three claims with the relevant condition or limit beside each. | Use when an audience needs a concise record of the findings. |
| Approval request | Decision line at the top, evidence to the left, open condition or requested action to the right. | Use when reviewers have a concrete choice to make. |
| Next experiment | Remaining uncertainty on the left, proposed discriminating test on the right. | Use when the work ends with a specific unanswered question. |
| Thank-you slide | “Thank you” in a stable central or left position, project title or contact nearby, approved marks along the edge. | Use when a simple closing slide should remain on screen. |
| Thank you with a real photo | Closing line at the side, one authentic project image taking the remaining space, credit below. | Use when the project image makes the closing recognizable. |
| Questions slide | “Questions?” and the project’s main image or one bounded finding, with enough blank space for calm reading. | Use when discussion follows and the audience needs an anchor. |
| Contact and materials | Name, readable URL or contact, optional tested QR code, resources labeled in plain words. | Use when people need to continue the work after the talk. |
| Acknowledgments | Group by contribution or institution, use names or approved marks with balanced weight. | Use when crediting real contributions and partners. |
| References | Short citations organized by claim or section, DOI or URL and exact source locator where useful. | Use when evidence needs to be retrievable after the talk. |
| Appendix divider | Clear section marker and links or list for recurring backup questions. | Use for a long technical defense or review. |
| Backup derivation | Exact assumptions, equations and boundary conditions in a comfortable reading layout. | Use when someone asks to inspect the mathematical basis. |
| Backup data table | Readable columns, units in headings, run or specimen IDs and metadata where needed. | Use when reviewers need individual values behind a result. |
| Backup test setup | Rig photo or schematic with sensor placements, calibration references and run identifiers. | Use when a result may be challenged on measurement details. |
| Backup source comparison | Conflicting claims side by side, then difference in version, conditions or methodology. | Use when sources disagree and the difference affects the conclusion. |

## Fit the system to the field

Choose one or two authentic artifacts for the field. Then make the rest of the deck help the audience read those artifacts. The same subject may need several views. Keep enough visual continuity to make the relationship visible.

| Field | Start with something real | Follow with what explains it | Preserve |
|---|---|---|---|
| Mechanical and structural | Failed part, loaded test rig, physical assembly | Free-body diagram → load path → measured or modeled response | Orientation, loads, units, datum, scale |
| Aerospace | Airframe or wind-tunnel setup | Flow image → matched simulation → tested regime | Mach number, geometry, coordinates, visual registration |
| Electrical and electronic | Board, connector, bench instrument | Schematic → clock or switching trace → margin | Channel, reference point, probes, sampling conditions |
| Civil and geotechnical | Site photo, inspection image, borehole sample | Map → section → measurements by station or depth | Location, elevation, time, units, viewpoint |
| Chemical, thermal and process | Plant or rig photo | Process flow → local P&ID → operating window | Stream identity, composition, state, units, boundary |
| Manufacturing and materials | Part, tooling, or fracture surface | Process route → micrograph or CT slice → defect evidence | Lot, process state, magnification, orientation, sample prep |
| Environmental and energy | Field photo or asset installation | Site map → sampling network → normalized observations | Coverage, date, reference conditions, uncertainty |
| Robotics and controls | Real robot performing a task | Coordinate frames → control loop → trajectory and errors | Frame, timing, control target, actuator limits |
| Software and networking | Request trace, packet capture, or actual incident log | Topology → sequence → latency or queue behavior | Version, time basis, sampling and load |
| Cybersecurity | Redacted event trace, packet capture, or configuration | Trust boundary → plausible path → control and evidence | Exact evidence, test scope, chronology, privacy |
| Biomedical engineering | Actual instrument or appropriately cleared specimen | Mechanism → protocol → representative measurement → group data | Consent or approval where applicable, calibration, scale, sample |
| Engineering mathematics | Geometry, machine behavior, or computed instance | Variables on the object → derivation → worked example → limit | Domains, hypotheses, units where applicable, meaning of result |
| Computational science | Reproducible numerical or physical example | Domain → discretization → convergence → comparison against reference | Configuration, solver and version, convergence measure, validation scope |
| Human factors | Approved task photo, interface capture or observation | Workflow → failure point → evaluation | Task conditions, sampling, privacy, denominator |

## Research-to-deck workflow

### 1. Decompose the question

List the terms learners need, the mechanisms that explain the question, the claims the deck must support, and what might disprove each consequential claim. Build queries around those needs. A useful set includes the full term and synonyms, how it is measured, one method or apparatus, an opposing result, a real example, and field terminology used by the people doing the work.

### 2. Discover broadly and log what you search

Search scholarly indexes for records, field repositories for primary work, library catalogs for books and standards, and official report or dataset repositories for figures and measurement evidence. Use reference lists and citing works to find origins, revisions, replications, and disagreements. For current documentation, check the relevant release and official docs. Record date, index, full query, filters, relevant hits, and access limitations. This makes the work repeatable and helps identify blind spots. [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) · [OpenAlex search](https://help.openalex.org/api/searching/) · [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z)

| Source type | Best use | What to verify |
|---|---|---|
| Textbook or authoritative handbook | Definitions, prerequisites, accepted mechanisms | Edition, section, notation, scope |
| Original paper or technical report | Method, measured result, observed failure, primary figure | Version, figure, apparatus, conditions, units |
| Review or meta-analysis | Range of findings and prior work | Coverage, inclusion criteria, setting, heterogeneity |
| Standard or official procedure | Required wording, method or threshold | Applicable edition, clause, scope and date |
| Dataset, code, or lab record | Reproducible or inspectable evidence | Release, provenance, access, processing and denominator |
| Manufacturer or operator publication | Actual equipment, applications and technical context | Exact model and configuration, limits, how evidence was produced |
| Photo archive or project repository | Authentic object, site, image sequence or document | Identity, date, source, license, credit and modifications |

### 3. Acquire the full texts that the question warrants

For an explicitly deep topic, build a broad candidate set and work toward hundreds of relevant records or full texts when the literature, access and requested breadth support it. Search until the important claims have real coverage, including contrary evidence. Count discovered, screened, downloaded, fully read, and cited items separately. Use relevance and evidence needs to set the size of each pass.

Deduplicate using DOI, repository identifiers, and normalized title plus year. Keep the relationship between preprint and published versions. Prefer public full text from a publisher or repository. Use OpenAlex access locations or Unpaywall to locate copies, and verify access on the source page. Keep abstract-only or access-restricted records visible with their status. Save only material you may access and reuse within the requested scope. Downloading a source and having permission to redistribute it are separate decisions. [OpenAlex access locations](https://help.openalex.org/data/works/open-access/) · [Unpaywall](https://unpaywall.org/api)

The companion skill includes Crossref metadata search, OpenAlex full-text leads, and a reviewed PDF download command. The download command takes a reviewed list of direct PDF URLs and writes a manifest of saved files, skips, and failures. Use public web search and the other relevant indexes for the rest of the discovery. For an accessible article or book chapter in HTML, record the canonical page and the exact section. For a permitted book or report in another format, use its source’s download method. Keep source files out of the shared deck by default and include the citations, figure credits, and permitted assets.

### 4. Read the part that actually supports the slide

Read the full text or inspect the figure, table, standard clause, dataset, or documented apparatus that bears on the claim. Record page, figure number, section, units, conditions, sample size, and whether the item is primary. Read the method and limitations when the finding depends on them. Compare sources where the result is consequential, disputed, or likely to change with the setup. If a distinction cannot be resolved, say what the sources disagree about and under what conditions.

For a long deck, keep one row per important claim.

| Claim | Source and locator | What it supports | Conditions and uncertainty | Slide |
|---|---|---|---|---|
| At fixed pump speed, a more restrictive system curve generally moves this centrifugal pump’s operating point to lower flow | U.S. DOE pump sourcebook, Figure 3 and surrounding explanation | The operating point is the intersection of pump and system curves | Demonstrate for the selected stable curve region and unchanged pump speed | Operating-point overlay |

Keep citations attached to the statements they support. Give the closest primary source for a photo, number, or figure. Separate the original result, your calculation, and your interpretation. For a redrawn figure, preserve meaning, axes and conditions and credit the original. Save source notes so someone else can check the reasoning.

### 5. Build the lesson around the evidence

Make a one-line storyboard for each slide. Use this format and keep the answers short.

```text
Slide role | Audience question | Visible evidence | Exact takeaway or prompt
Source + locator | Visual placement | Narration or transition | Accessibility fallback
```

Then check the sequence without styling. Every teaching transition should have a reason. If a photograph is followed by an equation, name the object, map the variables to it, and show the physical observation the equation explains. If an experiment leads to a recommendation, make the uncertainty and scope visible before the decision.

## Build and check the deck in Slidev

### Project structure

| File or directory | Purpose |
|---|---|
| `slides.md` | Headmatter, slide Markdown, per-slide settings, and speaker notes |
| `layouts/` | Reusable structural arrangements with default and named content slots |
| `components/` | Shared frame and repeated visual patterns |
| `slide-top.vue` | A layer per slide for live and exported repeated frame elements |
| `style.css` | Color, typography, safe areas, spacing, and layout styles |
| `public/` | Local figures, approved logos, and any permitted project media |
| `sources.md` | Source locators, visual credits, and reuse or modification notes |

Use headmatter for project settings and individual frontmatter for layout and frame variations. The starter in the ZIP implements `frame: bar`, `frame: footer`, `frame: footer-top-count`, `frame: count`, and `frame: none`, with `hidePageNumber` as an optional override. These are project fields. `$page` identifies the slide instance, and `$nav.total` supplies the slide count. A per-slide layer keeps the displayed number tied to the slide instance. Slidev’s docs say navigation-dependent global layers need `--per-slide` in supported export modes, or can use a per-slide layer instead. [Slidev global layers](https://sli.dev/features/global-layers) · [Slidev context](https://sli.dev/guide/global-context)

```md
---
layout: technical-split
frame: footer-top-count
---

# What changes when the valve is partly closed?

Show the observed behavior or ask for a prediction here.

::visual::

<figure>
  <img src="/figures/pump-rig.jpg" alt="Pump rig with a valve on the discharge line">
  <figcaption>Test rig and discharge valve. Source and conditions in the notes.</figcaption>
</figure>

<!--
Point out the discharge line first. Ask the audience to predict the direction of the change before opening the curve comparison.
-->
```

Use actual Markdown, Vue layout slots, SVG, KaTeX, native images, and browser-compatible video as the evidence requires. Use progressive reveal for reasoning or movement. Keep finished explanations legible when shown as static slides. For offline delivery, use local media and fonts or a declared system fallback. Use only assets cleared for the intended distribution. [Slidev layouts](https://sli.dev/guide/write-layout) · [Slidev canvas size](https://sli.dev/features/canvas-size.html) · [Slidev exporting](https://sli.dev/guide/exporting)

### Build and review

1. Review factual claims and media first. Check figures, math, units, landmarks, conditions, rights, and notes.
2. Build with the local project’s package scripts. Run the presentation in a browser at its intended aspect ratio. Verify title, an ordinary slide, full-bleed, appendix and closing frames.
3. Inspect every slide at presentation size and thumbnail size. Check text, axis labels, repeated logos, page numbers, figure credits, and clips. Confirm that none collide. Test keyboard navigation and static fallbacks.
4. Inspect reveals and animations in order. Check whether a static export shows the state the reader needs. For the starter, use `npm ci`, `npm run dev`, `npm run build`, or `npm run export:png` with Chromium installed for Playwright.
5. Confirm the requested files open. Deliver editable Markdown, components, style, and permitted assets with the deck. Include the source list and speaker notes.

## A worked sequence from real engineering

**Question.** What happens to flow when a discharge valve is partly closed on a centrifugal pump running at fixed speed?

| Slide | What goes on screen | What you say or ask |
|---|---|---|
| 1. Title | “Where does a pump actually operate?” on the left, actual pump or identified rig photo on the right | Start with the valve and where it sits. |
| 2. Inspect the rig | Same photo enlarged, arrows and labels on the pump, valve and flowmeter | Have the audience trace the flow path. |
| 3. Predict | Schematic of the same rig. Ask whether flow rises, falls, or stays the same | Pause and ask what changes in the piping when the valve is closed. |
| 4. Explain the system curve | Same geometry, with a small plot of head required versus flow | Explain what the system demands at any proposed flow and why restriction raises that demand. |
| 5. Show the operating point | Pump curve and two illustrative system curves on the same axes, each intersection marked | Follow the new intersection toward lower flow. Keep fixed speed visible. |
| 6. Check transfer | Show a different rig or hypothetical added filter and ask how the system curve shifts | Let learners justify the shift and state the assumption about pump speed. |
| 7. Close | Keep the curves visible with one conclusion, or use a thank-you slide for a formal close | Answer the opening question and give the scope. |

Figure 3 of the DOE sourcebook shows how to read the intersection. When drawing a second curve for teaching, label the example as illustrative unless you have measurements for the exact apparatus. This same pattern works with a real board photo → circuit schematic → measured voltage trace, and with a field site photo → sampling map → plume estimate. [U.S. DOE, *Improving Pumping System Performance*](https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf)

## Teaching, design, and implementation sources

| Source | What it informed |
|---|---|
| [Garner and Alley, 2013](https://pure.psu.edu/en/publications/how-the-design-of-presentation-slides-affects-audience-comprehens/) | Engineering-slide comprehension and the scope of the comparison |
| [Noetel et al., 2022](https://doi.org/10.3102/00346543211052329) and [Mayer and Fiorella](https://doi.org/10.1017/9781108894333.019) | Multimedia design, signaling and placement of labels and explanations |
| [National Academies, *How People Learn II*](https://www.nationalacademies.org/read/24783/chapter/7) | Prior knowledge, context and transfer |
| [Atkinson et al., 2000](https://doi.org/10.3102/00346543070002181) | Worked examples and self-explanation |
| [Freeman et al., 2014](https://pubmed.ncbi.nlm.nih.gov/24821756/) and [Roediger and Karpicke, 2006](https://doi.org/10.1111/j.1467-9280.2006.01693.x) | Active learning and retrieval practice |
| [Mayer et al., 2005](https://pubmed.ncbi.nlm.nih.gov/16393035/) | When annotated stills can support learning |
| [MIT Mechanical Engineering Communication Lab](https://mitcommlab.mit.edu/meche/commkit/technical-presentation/) | Technical presentation structure, audience and figure choices |
| [Rougier, Droettboom and Bourne, 2014](https://doi.org/10.1371/journal.pcbi.1003833) | Scientific figure design |
| [W3C image tutorial](https://www.w3.org/WAI/tutorials/images/) and [graphical contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) | Digital accessibility, complex image descriptions and contrast |
| [NASA image and media guidance](https://www.nasa.gov/nasa-brand-center/images-and-media/) | Checking third-party attribution and logo use separately |
| [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z), [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/), [OpenAlex](https://help.openalex.org/api/searching/), and [Unpaywall](https://unpaywall.org/api) | Search logs, scholarly metadata and finding open full text |
| [Slidev built-in layouts](https://sli.dev/builtin/layouts), [custom layouts](https://sli.dev/guide/write-layout), [layers](https://sli.dev/features/global-layers), [context](https://sli.dev/guide/global-context), and [export](https://sli.dev/guide/exporting) | Framework behavior and implementation |

## Engineering applications from the original catalog

These are the 216 entries from the original reference in editable text and in their original order. Each row preserves its original title, element labels, and use. The placement column translates the illustrated arrangement into directions you can implement. Source keys under each topic point to the reference list at the end.

### Project framing and operating context

Source examples include [NASA](#nasa-reference), [CERN](#cern-reference), [MIT](#mit-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 001 | System in its setting | System in use / Scope | Give “System in use” the canvas. Place “Scope” in a quiet region or separate caption. | Anchor the deck in one image of where the system operates. |
| 002 | Problem evidence and target | Observed problem / Target condition | Give “Observed problem” and “Target condition” equal space in side-by-side panels. | Compare the real baseline and the desired condition using the same metric. |
| 003 | Mission phases | Startup / Run / Shutdown | Arrange “Startup”, “Run” and “Shutdown” along one time line with labels or dwell durations. | Show how the mission unfolds and where the critical phase falls. |
| 004 | Concept of operations storyboard | Deploy / Operate / Recover | Show “Deploy”, “Operate” and “Recover” in three consecutive frames with a shared viewpoint when possible. | Show what the operator and system do at each stage. |
| 005 | System boundary | System / External actors / Exchanges | Place “System” inside the main boundary. Put “External actors” outside and draw “Exchanges” at the crossings. | Draw what the team owns and what crosses that boundary. |
| 006 | Operating envelope | Allowed conditions / Design point | Use shared axes for “Allowed conditions” and mark “Design point” inside or alongside the relevant region. | Place the expected operating point inside or outside the allowed region. |
| 007 | Reference baseline | Current setup / Revision / Duty cycle | Give “Current setup” the left two thirds. Stack “Revision” and “Duty cycle” in the right column. | Pin later comparisons to the same configuration and conditions. |
| 008 | Field workflow by role | Operator / Equipment / Support | Assign “Operator”, “Equipment”, and “Support” to separate horizontal lanes. Align handoffs or dependencies across them. | Expose the handoffs that shape what the design has to do. |
| 009 | Deployment footprint | Sites and routes / Coverage key | Use “Sites and routes” as the main view and put “Coverage key” to the side. | Show the physical extent and affected locations. |
| 010 | Stakeholder to outcome | Users / Outcomes | Use “Users” as row headings and “Outcomes” as column headings. Encode each intersection with a label or symbol. | Connect each group to a measurable outcome it cares about. |
| 011 | Assumptions to verify | Assumption / Check / Owner | Use a full-width register with columns for “Assumption”, “Check” and “Owner”. | Expose the assumptions that could change the design if they fail. |
| 012 | Decision at a glance | Proposed decision / Supporting evidence / Open issue | Lead with “Proposed decision” across the top. Put “Supporting evidence” below left and “Open issue” below right. | Put the approval being requested next to the evidence needed to make it. |

### Requirements and design limits

Source examples include [NASA](#nasa-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 013 | Requirements at a glance | ID / Target / Rationale | Use a full-width table with columns for “ID”, “Target” and “Rationale”. | Give each requirement an ID, measurable threshold and reason. |
| 014 | Requirement flowdown | System target / Allocated limits / Subsystems | Put “System target” at the root. Branch to “Allocated limits” and show “Subsystems” below. | Show how one system target becomes several subsystem requirements. |
| 015 | Requirements traceability | Parent IDs / Design IDs | Use “Parent IDs” as row headings and “Design IDs” as column headings. Encode each intersection with a label or symbol. | Expose orphan design features and unallocated requirements. |
| 016 | Verification matrix | Requirement / Method / Evidence | Use a full-width table with columns for “Requirement”, “Method” and “Evidence”. | Show how each requirement will be verified and where its evidence lives. |
| 017 | Acceptance band | Tolerance band / Measured values | Plot “Tolerance band” on the main axes. Mark “Measured values” directly on the chart. | Show which readings meet a specification under stated conditions. |
| 018 | Operating states by requirement | States / Applicable limits | Use “States” as row headings and “Applicable limits” as column headings. Encode each intersection with a label or symbol. | Identify limits that apply only during startup, operation or shutdown. |
| 019 | Hard constraints and preferences | Must meet / Prefer | Give “Must meet” and “Prefer” equal space in side-by-side panels. | Give mandatory limits and preferences separate space so reviewers can screen options. |
| 020 | Shared budget allocation | Subsystem allocations / Total limit | Stack “Subsystem allocations” across the center and mark the total or limit separately at the right. | Show how subsystem allowances add up against a mass, power or cost limit. |
| 021 | Worst-case margin | Load cases / Available margin | Put “Load cases” on the row labels and encode “Available margin” with horizontal bars. | Find the smallest remaining margin across the cases that govern the design. |
| 022 | Interface control drawing | Mating view / Interface detail | Use a large view of “Mating view” on the left. Connect the selected area to “Interface detail” on the right. | Locate the datums, mating dimensions and connection details. |
| 023 | Requirement revision comparison | Prior wording / New wording / Impact | Put “Prior wording” left and “New wording” right. Align comparable features and put “Impact” underneath. | Let reviewers see the exact change and the downstream effect in one scan. |
| 024 | Deviation request | Requested deviation / Evidence and exposure / Controls | Lead with “Requested deviation” across the top. Put “Evidence and exposure” below left and “Controls” below right. | Give the approving authority the limit, the exception and its proposed controls. |

### Architecture, flows and interfaces

Source examples include [NASA](#nasa-reference), [X59](#x59-reference), [NSDI](#nsdi-reference), [CERN](#cern-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 025 | Functional block diagram | Input / Function / Output | Lay out “Input”, “Function”, and “Output” in sequence across the slide. Label the transfers where needed. | Show what the system does and how functions transform inputs. |
| 026 | Physical subsystem architecture | Enclosure / Assemblies / Connections | Put “Enclosure” around its “Assemblies”. Draw “Connections” at their actual interfaces. | Show which parts live together and how assemblies connect. |
| 027 | Interface dependency matrix | Providing systems / Receiving systems | Use “Providing systems” as row headings and “Receiving systems” as column headings. Encode each intersection with a label or symbol. | Find cross-team dependencies that need an interface agreement. |
| 028 | End-to-end signal chain | Sensor / Conditioning / Controller / Actuator | Lay out “Sensor”, “Conditioning”, “Controller”, and “Actuator” in sequence across the slide. Label the transfers where needed. | Follow a signal and label changes in form or units along the path. |
| 029 | Control and monitoring paths | Control path / Feedback path | Run “Control path” across the top and return “Feedback path” below it. | Follow commands in one direction and telemetry in the other. |
| 030 | State machine | Standby / Active / Fault | Arrange “Standby”, “Active” and “Fault” around the center. Put transition triggers along the arrows. | Show the triggers and guard conditions that change operating modes. |
| 031 | Command sequence | Operator / Controller / Device | Set “Operator”, “Controller”, and “Device” across the top. Show events and messages in descending time order. | Show which participant sends each message and in what order. |
| 032 | Single-point dependency | Upstream / Shared element / Downstream | Arrange “Upstream”, “Shared element” and “Downstream” in order. Emphasize the middle element. | Make a dependency that can take down several functions easy to spot. |
| 033 | Redundant paths | Common input / Path A / Path B | Start with “Common input” at left. Put “Path A” and “Path B” on separate branches and show their relationship to the output. | Show what is duplicated and which inputs or outputs both paths share. |
| 034 | Software to hardware deployment | Services / Compute nodes / Physical interfaces | Stack “Services”, “Compute nodes” and “Physical interfaces”. Draw links through the layers where elements correspond. | Connect software responsibilities to their physical hosts and interfaces. |
| 035 | Energy balance by subsystem | Energy in / Useful output / Losses | Place “Energy in” at left and route “Useful output” and “Losses” to the right. Scale widths to quantity. | Show where input power goes with branch widths scaled to power. |
| 036 | Interface transaction detail | Connection diagram / Signal units / Update rate | Give “Connection diagram” the left two thirds. Stack “Signal units” and “Update rate” in the right column. | Pair the physical or logical connection with the terms of the exchange. |

### Concept selection and trade studies

Source examples include [NASA](#nasa-reference), [CERN](#cern-reference), [NREL2](#nrel2-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 037 | Concept thumbnails | Concept A / Concept B / Concept C | Give “Concept A”, “Concept B” and “Concept C” equal panels in a single row. | Show concepts at matched scale and viewpoint so differences are visible. |
| 038 | Morphological chart | Functions / Possible mechanisms | Use “Functions” as row headings and “Possible mechanisms” as column headings. Encode each intersection with a label or symbol. | Show available solutions per function and trace one feasible combination. |
| 039 | Feasibility screen | Candidate designs / Hard constraints | Use “Candidate designs” as row headings and “Hard constraints” as column headings. Encode each intersection with a label or symbol. | Remove options that fail a hard requirement before scoring preferences. |
| 040 | Weighted decision matrix | Candidate / Weighted criteria / Total | Use a full-width table with columns for “Candidate”, “Weighted criteria” and “Total”. | Expose the weights and scores behind a design recommendation. |
| 041 | Trade-off frontier | Feasible options / Pareto frontier | Use shared axes for “Feasible options” and mark “Pareto frontier” inside or alongside the relevant region. | Show which options improve one objective only by giving up another. |
| 042 | Switch point | Option A / Option B / Crossover | Put “Option A” and “Option B” on the same axes and mark “Crossover” at their intersection. | Show where a change in price, load or another assumption changes the choice. |
| 043 | Ranking sensitivity | Input assumptions / Score change | List “Input assumptions” down the side. Center bars for “Score change” around the baseline. | Show which assumptions could move an option out of first place. |
| 044 | Trade study with uncertainty | Candidates / Estimate and range | List “Candidates” down the left and show “Estimate and range” along a shared horizontal axis. | Show when apparent differences are smaller than the uncertainty. |
| 045 | Objective by operating case | Candidate / Duty scenarios | Use “Candidate” as row headings and “Duty scenarios” as column headings. Encode each intersection with a label or symbol. | Show which design wins under each actual use case. |
| 046 | Prototype evidence board | Concept / Build / Test / Outcome | Use a 2 × 2 grid with “Concept”, “Build”, “Test” and “Outcome” in reading order. | Link a concept to the prototype built to test it and its outcome. |
| 047 | Life-cycle cost breakdown | Acquire / Operate / Maintain / Retire | Use a shared horizontal scale and divide the bar into segments for “Acquire”, “Operate”, “Maintain”, and “Retire”. | Reveal options whose lifetime cost differs from their purchase price. |
| 048 | Discriminating experiment | Common rig / A and B / Decision criterion | Place “Common rig” on the left. Put “A and B” on the upper right and “Decision criterion” below. | Show the test that can actually settle a close design choice. |

### Mechanical and structural design

Source examples include [X59](#x59-reference), [XTUN](#xtun-reference), [MODAL](#modal-reference), [NREL2](#nrel2-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 049 | Exploded assembly | Part order / Fasteners / Assembly axis | Space “Part order” along “Assembly axis”. Put “Fasteners” by the joints they belong to. | Expose how parts fit together and the order they go in. |
| 050 | Orthographic drawing | Front / Top / Side / Isometric | Use a 2 × 2 grid with “Front”, “Top”, “Side” and “Isometric” in reading order. | Give the views needed to read features that one angle hides. |
| 051 | Section with detail bubble | Cutaway / Section detail | Use a large view of “Cutaway” on the left. Connect the selected area to “Section detail” on the right. | Expose hidden features and magnify the joint or clearance under review. |
| 052 | Free-body diagram | Isolated body / Applied loads / Reactions | Center “Isolated body”. Place “Applied loads” and “Reactions” beside their physical points of application or reference. | Show the forces and moments that enter the equilibrium equations. |
| 053 | Load path | Applied load / Critical joint / Support | Arrange “Applied load”, “Critical joint” and “Support” in order. Emphasize the middle element. | Trace how an applied load reaches the supporting structure. |
| 054 | Stress contour and governing point | Stress field / Color scale / Peak location | Give “Stress field” most of the slide. Place “Color scale” alongside it and mark “Peak location” on the field. | Show where the stress peaks and state the load case and stress measure. |
| 055 | Deflection and clearance | Undeformed shape / Deformed shape / Clearance | Register “Undeformed shape” and “Deformed shape” to the same frame. Call out “Clearance” where it matters. | Show how far the loaded part moves toward a physical obstruction. |
| 056 | Buckling mode comparison | Mode 1 / Mode 2 / Mode 3 | Give “Mode 1”, “Mode 2” and “Mode 3” equal panels in a single row. | Compare mode shapes and their critical load factors. |
| 057 | Test and model mode shapes | Measured mode / Predicted mode / Match metric | Put “Measured mode” left and “Predicted mode” right. Align comparable features and put “Match metric” underneath. | Compare the same mode with matching view, normalization and frequency. |
| 058 | Fatigue curve and duty point | Stress–life curve / Duty point | Use shared axes for “Stress–life curve” and mark “Duty point” inside or alongside the relevant region. | Locate the expected cyclic loading on a fatigue-life plot. |
| 059 | Tolerance stack-up | Datum chain / Contributors / Resulting gap | Lay out “Datum chain” and “Contributors” along the same dimension line. Mark “Resulting gap” at the resulting fit or offset. | Show which dimensions accumulate at the fit or alignment that matters. |
| 060 | Motion envelope | Position extremes / Swept region / Keep-out | Register “Position extremes” and “Swept region” to the same frame. Call out “Keep-out” where it matters. | Check the moving assembly against adjacent hardware through its travel. |

### Electronics, power and signals

Source examples include [TI](#ti-reference), [ADI](#adi-reference), [CERN](#cern-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 061 | Schematic with active region | Supply / Stage under review / Load | Arrange “Supply”, “Stage under review” and “Load” in order. Emphasize the middle element. | Highlight the circuit section that explains the behavior being discussed. |
| 062 | PCB placement and routing | Board layout / Critical route | Use a large view of “Board layout” on the left. Connect the selected area to “Critical route” on the right. | Locate return paths and the traces or parts that set performance. |
| 063 | Pinout and connector orientation | Connector view / Pin map / Mating side | Give “Connector view” the left two thirds. Stack “Pin map” and “Mating side” in the right column. | Put pin names next to the view that defines their orientation. |
| 064 | Digital timing and setup margin | Clock / Data / Sampling edge | Put “Clock” above “Data”. Align the traces and mark “Sampling edge” and its time margins. | Align waveforms and mark setup and hold around the sampling edge. |
| 065 | Eye diagram and compliance mask | Overlaid traces / Mask / Opening | Overlay “Overlaid traces” on shared axes. Put “Mask” in the opening and mark “Opening” on the plot. | Show where traces approach the mask and how much opening remains. |
| 066 | Bode magnitude and phase | Gain and crossover / Phase and margin | Put “Gain and crossover” above “Phase and margin”. Share the relevant horizontal coordinate. | Use the same frequency axis to read gain and phase margins. |
| 067 | Load-step transient | Load step / Output voltage | Put “Load step” on the upper plot and “Output voltage” directly below on a shared time axis. | Align the applied step with overshoot, undershoot and settling. |
| 068 | Noise spectrum and spur map | Noise floor / Spurs / Frequency band | Show “Noise floor” and “Spurs” on shared axes. Mark “Frequency band” in place. | Show which frequencies dominate and where the noise floor sits. |
| 069 | EMC scan against limit | Emission trace / Limit line | Plot “Emission trace” on the main axes. Mark “Limit line” directly on the chart. | Mark frequency bands with the smallest compliance margin. |
| 070 | Efficiency versus load | Efficiency by load / Voltage conditions | Place “Efficiency by load” in a large plot and label “Voltage conditions” directly beside the relevant data. | Compare how efficiency changes across actual load and input conditions. |
| 071 | Rail sequencing | Rail A / Rail B / Power-good | Align “Rail A” and “Rail B” across the body and mark “Power-good” in place. | Expose startup order, delays and interlock timing. |
| 072 | Thermal image with electrical conditions | Board thermogram / Load and airflow / Peak | Give “Board thermogram” the left two thirds. Stack “Load and airflow” and “Peak” in the right column. | Locate a hotspot and report the operating conditions that produced it. |

### Fluid, thermal and process engineering

Source examples include [PUMP](#pump-reference), [OSHA](#osha-reference), [X59](#x59-reference), [NREL1](#nrel1-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 073 | Process flow diagram | Feed / Unit operations / Product and waste | Lay out “Feed”, “Unit operations”, and “Product and waste” in sequence across the slide. Label the transfers where needed. | Show the major operations and the streams entering and leaving. |
| 074 | Piping and instrumentation detail | Piping and tags / Control loop | Use a large view of “Piping and tags” on the left. Connect the selected area to “Control loop” on the right. | Locate the instruments, valves and interlocks around one process node. |
| 075 | Pump and system curves | Pump curve / System curve / Operating point | Put “Pump curve” and “System curve” on the same axes and mark “Operating point” at their intersection. | Read the flow and head where the pump and system curves intersect. |
| 076 | Efficiency map | Speed and flow / Efficiency scale / Duty points | Give “Speed and flow” most of the slide. Place “Efficiency scale” alongside it and mark “Duty points” on the field. | Place typical operation on a compressor, turbine or pump efficiency map. |
| 077 | Thermal resistance network | Heat source / Thermal resistances / Ambient | Lay out “Heat source”, “Thermal resistances”, and “Ambient” in sequence across the slide. Label the transfers where needed. | Trace the dominant resistance from heat source to sink. |
| 078 | Temperature field and section | Temperature contour / Section profile | Use a large view of “Temperature contour” on the left. Connect the selected area to “Section profile” on the right. | Show both where the gradient occurs and how steep it is. |
| 079 | Flow visualization and pressure trace | Flow image / Pressure profile / Tap positions | Give “Flow image” the left two thirds. Stack “Pressure profile” and “Tap positions” in the right column. | Link a flow feature to what pressure sensors measured at that location. |
| 080 | Velocity profiles by station | Upstream profile / Downstream profile | Put “Upstream profile” above “Downstream profile”. Share the relevant horizontal coordinate. | Compare the profile shape at successive measurement stations. |
| 081 | Heat-up and cool-down response | Temperature history / Set point / Time constants | Plot “Temperature history” across the body and draw “Set point” through it. Mark “Time constants” on the response. | Show how quickly the system reaches or leaves its operating range. |
| 082 | Heat exchanger temperature profiles | Hot and cold streams / Minimum approach | Place “Hot and cold streams” in a large plot and label “Minimum approach” directly beside the relevant data. | Show where the temperature difference is smallest along the exchanger. |
| 083 | Mass balance closure | Feed / Products / Unaccounted mass | Place “Feed” at left and route “Products” and “Unaccounted mass” to the right. Scale widths to quantity. | Show measured flows and quantify the balance residual. |
| 084 | Process operating window | Safe bounds / Normal operation | Use shared axes for “Safe bounds” and mark “Normal operation” inside or alongside the relevant region. | Mark where pressure, temperature or composition enters a constrained region. |

### Civil, field and environmental engineering

Source examples include [FHWA](#fhwa-reference), [USGS](#usgs-reference), [NREL1](#nrel1-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 085 | Site constraints plan | Site plan / Exclusion zones | Use “Site plan” as the main view and put “Exclusion zones” to the side. | Show where boundaries, access or existing infrastructure constrain the work. |
| 086 | Alignment plan and profile | Plan view by station / Elevation profile | Put “Plan view by station” above “Elevation profile”. Share the relevant horizontal coordinate. | Align the route and vertical profile by distance along the project. |
| 087 | Borehole log | Soil layers / Sample depth / Test values | Put “Soil layers” in a vertical column. Align “Sample depth” and “Test values” in adjacent columns by depth. | Connect material changes and test results to their depth. |
| 088 | Geotechnical cross-section | Strata and boreholes / Material key / Water table | Place “Strata and boreholes” in a large section and “Material key” on the right. Draw “Water table” across the section. | Show where layers and groundwater may affect foundations or excavation. |
| 089 | Instrumentation layout | Sensor locations / Instrument key | Use “Sensor locations” as the main view and put “Instrument key” to the side. | Tie field readings to exact places on the asset or site. |
| 090 | Settlement monitoring | Settlement by time / Action level | Place “Settlement by time” in a large plot and label “Action level” directly beside the relevant data. | Show which points are moving and whether movement is approaching a trigger. |
| 091 | Plume extent and sampling network | Concentration contours / Wells and legend | Use “Concentration contours” as the main view and put “Wells and legend” to the side. | Relate inferred plume boundaries to the actual sampling locations. |
| 092 | Water-quality exceedances | Monitoring sites / Sampling periods | Use “Monitoring sites” as row headings and “Sampling periods” as column headings. Encode each intersection with a label or symbol. | Show where and when observations crossed the applicable threshold. |
| 093 | Flood extent and section | Inundation map / Water level / Asset elevation | Give “Inundation map” the left two thirds. Stack “Water level” and “Asset elevation” in the right column. | Connect the area affected to the vertical clearance at an asset. |
| 094 | Drainage paths and bottleneck | Catchment / Capacity bottleneck / Outfall | Arrange “Catchment”, “Capacity bottleneck” and “Outfall” in order. Emphasize the middle element. | Trace the route water takes and isolate the limiting structure. |
| 095 | Site-normalized performance | Site conditions / Normalized performance / Reference basis | Put “Site conditions” left and “Normalized performance” right. Align comparable features and put “Reference basis” underneath. | Show the reference conditions used to compare field performance fairly. |
| 096 | Inspection and defect map | Asset elevation / Defect detail | Use a large view of “Asset elevation” on the left. Connect the selected area to “Defect detail” on the right. | Locate repeatable inspection observations and show their physical scale. |

### Materials, manufacturing and quality

Source examples include [NIST](#nist-reference), [AM](#am-reference), [CERN](#cern-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 097 | Material property envelope | Candidate materials / Constraint boundary | Use shared axes for “Candidate materials” and mark “Constraint boundary” inside or alongside the relevant region. | Screen materials against two properties and the limits that matter. |
| 098 | Stress–strain comparison | Stress–strain curves / Test conditions | Place “Stress–strain curves” in a large plot and label “Test conditions” directly beside the relevant data. | Compare stiffness, yield or failure strain under stated test conditions. |
| 099 | Microstructure and feature detail | Micrograph / Feature zoom | Use a large view of “Micrograph” on the left. Connect the selected area to “Feature zoom” on the right. | Show the feature of interest and retain scale at both magnifications. |
| 100 | CT slice series | Slice 1 / Slice 2 / Slice 3 | Give “Slice 1”, “Slice 2” and “Slice 3” equal panels in a single row. | Track a pore or inclusion across depth with consistent orientation and scale. |
| 101 | Process parameter window | Parameter settings / Accepted region | Use shared axes for “Parameter settings” and mark “Accepted region” inside or alongside the relevant region. | Show where parameter combinations give acceptable material or part quality. |
| 102 | Manufacturing route and inspection gates | Form / Machine / Inspect / Release | Lay out “Form”, “Machine”, “Inspect”, and “Release” in sequence across the slide. Label the transfers where needed. | Show the process sequence and mark where acceptance is checked. |
| 103 | Fixture and datum scheme | Fixture view / Datum contacts | Use a large view of “Fixture view” on the left. Connect the selected area to “Datum contacts” on the right. | Show where the part is located, constrained and held. |
| 104 | Control chart | Measurements by run / Control limits | Plot “Measurements by run” on the main axes. Mark “Control limits” directly on the chart. | Show whether process behavior is stable over the observation period. |
| 105 | Process capability distribution | Process distribution / Specification limits | Plot “Process distribution” as a distribution and draw “Specification limits” over the same horizontal scale. | Show process spread relative to engineering specifications. |
| 106 | Gauge repeatability and reproducibility | Operators and repeats / Measurement spread | List “Operators and repeats” down the left and show “Measurement spread” along a shared horizontal axis. | Show how much measured variation comes from the measurement system. |
| 107 | Defect Pareto chart | Defect counts / Cumulative share | Order bars by “Defect counts”. Overlay “Cumulative share” on a labeled cumulative scale. | Show which defect types account for most of the observed problems. |
| 108 | Lot traceability | Finished serial / Build lot / Material batches | Put “Finished serial” at the root. Branch to “Build lot” and show “Material batches” below. | Trace suspect material or process history into affected parts. |

### Test planning and laboratory setup

Source examples include [NASA](#nasa-reference), [SANDIA](#sandia-reference), [XTUN](#xtun-reference), [TI](#ti-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 109 | Test objective and limits | Question to answer / Measured criterion / Stop condition | Lead with “Question to answer” across the top. Put “Measured criterion” below left and “Stop condition” below right. | Put the success and stop criteria next to the test objective. |
| 110 | Instrumented rig photograph | Rig photo / Measurement location | Use a large view of “Rig photo” on the left. Connect the selected area to “Measurement location” on the right. | Show where the input and response are physically applied and measured. |
| 111 | Test article versus final configuration | Test configuration / Final configuration / Relevant differences | Put “Test configuration” left and “Final configuration” right. Align comparable features and put “Relevant differences” underneath. | Expose differences that affect how well the test represents the final system. |
| 112 | Test case coverage matrix | Test cases / Operating conditions | Use “Test cases” as row headings and “Operating conditions” as column headings. Encode each intersection with a label or symbol. | Find untested corners across load, temperature, mode or failure combinations. |
| 113 | Test schedule with dwell times | Ramp / Dwell / Recover | Arrange “Ramp”, “Dwell” and “Recover” along one time line with labels or dwell durations. | Place inputs and hold periods on the sequence that the rig follows. |
| 114 | Stimulus waveform definition | Command waveform / Tolerance / Trigger | Align “Command waveform” and “Tolerance” across the body and mark “Trigger” in place. | Specify what gets injected and where the measurement window begins. |
| 115 | Instrumentation and acquisition chain | Transducer / Conditioning / Acquisition / Storage | Lay out “Transducer”, “Conditioning”, “Acquisition”, and “Storage” in sequence across the slide. Label the transfers where needed. | Show where signal scaling, sampling or filtering occurs. |
| 116 | Sensor placement by axis | Specimen / Sensor axes / Load directions | Center “Specimen”. Place “Sensor axes” and “Load directions” beside their physical points of application or reference. | Make polarity, measurement direction and coordinate frames unambiguous. |
| 117 | Calibration curve and residuals | Reference versus reading / Residuals | Put “Reference versus reading” above “Residuals”, aligning their input axes and marking zero on the residual plot. | Show how calibration is applied and where it starts to drift. |
| 118 | Test repeat plan | Specimens / Run order and blocks | Use “Specimens” as row headings and “Run order and blocks” as column headings. Encode each intersection with a label or symbol. | Show repeats, randomization and blocks before data collection. |
| 119 | Qualification versus acceptance | Qualification conditions / Unit acceptance conditions | Give “Qualification conditions” and “Unit acceptance conditions” equal space in side-by-side panels. | Compare test severity, purpose and sampling in the two campaigns. |
| 120 | Test readiness and abort logic | Readiness checks / Proceed gate / Abort path | Put “Readiness checks” on the left and “Proceed gate” in the center. Branch to the normal path and “Abort path”. | Show who can start or stop a test and what conditions trigger each choice. |

### Simulation, uncertainty and validation

Source examples include [SANDIA](#sandia-reference), [X59](#x59-reference), [XTUN](#xtun-reference), [MODAL](#modal-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 121 | Domain and boundary conditions | Computational domain / Boundary inputs / Axes | Center “Computational domain”. Place “Boundary inputs” and “Axes” beside their physical points of application or reference. | Show which boundaries are fixed, loaded, prescribed or open. |
| 122 | Mesh and local refinement | Full mesh / Refinement zone | Use a large view of “Full mesh” on the left. Connect the selected area to “Refinement zone” on the right. | Reveal where resolution is concentrated and the feature driving refinement. |
| 123 | Mesh convergence plot | Quantity versus resolution / Reference estimate | Place “Quantity versus resolution” in a large plot and label “Reference estimate” directly beside the relevant data. | Show whether the result settles as spatial resolution increases. |
| 124 | Time-step sensitivity | Responses by time step / Difference from reference | Put “Responses by time step” above “Difference from reference”. Share the relevant horizontal coordinate. | Reveal time-step effects on the transient and the quantity of interest. |
| 125 | Solver residual and monitored response | Residual by iteration / Physical response | Put “Residual by iteration” above “Physical response”. Share the relevant horizontal coordinate. | Show whether the mathematical residual and the result of interest have settled. |
| 126 | Analytical benchmark comparison | Analytical reference / Numerical result / Error metric | Put “Analytical reference” left and “Numerical result” right. Align comparable features and put “Error metric” underneath. | Check the solver against a problem with a known answer. |
| 127 | Simulation versus experiment images | Simulated field / Measured image / Match basis | Put “Simulated field” left and “Measured image” right. Align comparable features and put “Match basis” underneath. | Use matched landmarks and viewpoints to compare a predicted and observed feature. |
| 128 | Prediction versus measurement | Measured and predicted / Uncertainty bands | Place “Measured and predicted” in a large plot and label “Uncertainty bands” directly beside the relevant data. | Show the size and direction of any difference across the test range. |
| 129 | Residual structure | Fit and measurements / Residual versus input | Put “Fit and measurements” above “Residual versus input”, aligning their input axes and marking zero on the residual plot. | Reveal systematic error that a close-looking fit can hide. |
| 130 | Uncertainty budget | Uncertainty sources / Contribution | Put “Uncertainty sources” on the row labels and encode “Contribution” with horizontal bars. | Identify the measurement or model inputs that drive result uncertainty. |
| 131 | Model applicability map | Validated test points / Intended domain | Use shared axes for “Validated test points” and mark “Intended domain” inside or alongside the relevant region. | Show where planned use lies relative to validation evidence. |
| 132 | Validation hierarchy | System test / Subsystem tests / Component tests | Put “System test” at the top, “Subsystem tests” in the middle and “Component tests” at the base. | Show which evidence supports each level of the model. |

### Measured results and data interpretation

Source examples include [NIST](#nist-reference), [NREL1](#nrel1-reference), [NSDI](#nsdi-reference), [TI](#ti-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 133 | Result against a requirement | Measured response / Requirement limit | Plot “Measured response” on the main axes. Mark “Requirement limit” directly on the chart. | Show where the response crosses the limit and under what conditions. |
| 134 | Raw measurements and binned result | Raw observations / Binned summary | Plot “Raw observations” as points and overlay “Binned summary” with a clearly different mark. | Reveal scatter and sparse regions behind the reported curve. |
| 135 | Paired before and after | Baseline / After change / Matched units | Put “Baseline” left and “After change” right. Connect “Matched units” directly across the two positions. | Show individual improvements and regressions for matched units. |
| 136 | Performance by operating regime | Low load / Nominal / Peak / Transient | Use a 2 × 2 grid with “Low load”, “Nominal”, “Peak” and “Transient” in reading order. | Compare regimes with common scales when the variables and units match. |
| 137 | Distribution and tail percentiles | Cumulative distribution / P50 and P99 | Put “Cumulative distribution” on shared axes and mark “P50 and P99” where they intersect the curve. | Expose extreme outcomes hidden by the median. |
| 138 | Repeatability across specimens | Specimens / Estimate and spread | List “Specimens” down the left and show “Estimate and spread” along a shared horizontal axis. | Make within-specimen variation visible alongside between-specimen differences. |
| 139 | Event-aligned time series | Signal A / Signal B / Event marker | Align “Signal A” and “Signal B” across the body and mark “Event marker” in place. | Line up signals to show what changed first around the same event. |
| 140 | Spatial result and sampling support | Interpolated result / Sample locations | Use “Interpolated result” as the main view and put “Sample locations” to the side. | Show where the field was measured and where values were inferred. |
| 141 | Missing data and run exclusions | Runs / Included channels | Use “Runs” as row headings and “Included channels” as column headings. Encode each intersection with a label or symbol. | Expose data gaps and their effect on the reported sample. |
| 142 | Counterexample with original evidence | Original trace or image / Expected outcome / Mismatch | Give “Original trace or image” the left two thirds. Stack “Expected outcome” and “Mismatch” in the right column. | Show the actual case that breaks a broad performance claim. |
| 143 | Measurement saturation | Input / Sensor output / Clipping level | Align “Input” and “Sensor output” across the body and mark “Clipping level” in place. | Show where the measurement system stopped resolving the input. |
| 144 | Estimated effect by subgroup | Conditions or groups / Effect and interval | List “Conditions or groups” down the left and show “Effect and interval” along a shared horizontal axis. | Show where the effect varies and how precisely each estimate is known. |

### Software, networking and security

Source examples include [NSDI](#nsdi-reference), [OSDI](#osdi-reference), [SRE](#sre-reference), [OWASP](#owasp-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 145 | Request path and latency budget | Client / Edge / Service / Storage | Lay out “Client”, “Edge”, “Service”, and “Storage” in sequence across the slide. Label the transfers where needed. | Locate latency contributions along the actual request path. |
| 146 | Data flow with trust boundaries | Trust boundary / External actor / Data flow | Place “Trust boundary” inside the main boundary. Put “External actor” outside and draw “Data flow” at the crossings. | Identify where data crosses a trust boundary and needs a control. |
| 147 | Network topology and bottleneck | Nodes and links / Capacity key | Use “Nodes and links” as the main view and put “Capacity key” to the side. | Show which links carry traffic and where capacity is exhausted. |
| 148 | Packet exchange with timeout | Client / Server / Timer | Set “Client”, “Server”, and “Timer” across the top. Show events and messages in descending time order. | Explain message order, retries and timeout behavior. |
| 149 | Protocol header layout | Header fields / Bit positions / Payload | Put “Bit positions” above a horizontal strip of “Header fields”, then put “Payload” at the right. | Show field widths and how bytes are laid out on the wire. |
| 150 | Queue buildup and tail latency | Queue depth / Tail latency | Put “Queue depth” above “Tail latency”. Share the relevant horizontal coordinate. | Align load periods with queue growth and slow requests. |
| 151 | Throughput versus concurrency | Throughput by clients / Saturation point | Place “Throughput by clients” in a large plot and label “Saturation point” directly beside the relevant data. | Show when adding clients stops improving throughput. |
| 152 | Latency and error rate during rollout | Latency percentiles / Error rate and cutover | Stack “Latency percentiles” above “Error rate and cutover” on a common time axis. Align both to a vertical cutover marker. | Align both signals with rollout events and rollback points. |
| 153 | Attack tree and blocked branch | Attacker goal / Attack paths / Control | Put “Attacker goal” at the root and “Attack paths” on branches. Mark “Control” where it blocks a path. | Show the prerequisites for a plausible attack and where a control breaks a path. |
| 154 | Threat-to-control coverage | Threat scenarios / Controls | Use “Threat scenarios” as row headings and “Controls” as column headings. Encode each intersection with a label or symbol. | Reveal credible threats with incomplete detection or mitigation coverage. |
| 155 | Packet capture or log walkthrough | Trace excerpt / Fields to inspect / Interpretation | Place “Trace excerpt” on the left, highlight “Fields to inspect”, and put “Interpretation” in the right column. | Show the original evidence and point to the exact fields that support the finding. |
| 156 | Cost per request breakdown | Compute / Network / Storage / Logging | Use a shared horizontal scale and divide the bar into segments for “Compute”, “Network”, “Storage”, and “Logging”. | Identify which resource accounts for the incremental cost under stated load. |

### Control, robotics and autonomous systems

Source examples include [ROBOT](#robot-reference), [ADI](#adi-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 157 | Feedback loop | Setpoint / Controller / Plant / Sensor | Put “Setpoint”, “Controller” and “Plant” across the top. Return “Sensor” below on the feedback path. | Show the feedback signal, disturbance entry and controller output. |
| 158 | Step response and settling band | Response / Target band | Plot “Response” on the main axes. Mark “Target band” directly on the chart. | Mark rise time, overshoot and where the response stays within tolerance. |
| 159 | Trajectory and tracking error | Reference and actual path / Tracking error | Put “Reference and actual path” above “Tracking error”. Share the relevant horizontal coordinate. | Connect where the system went to where tracking degraded. |
| 160 | Phase portrait | State trajectories / Equilibria | Use shared axes for “State trajectories” and mark “Equilibria” inside or alongside the relevant region. | Show how different starting states move around the equilibria. |
| 161 | Gain schedule | Operating regimes / Gain boundaries | Use shared axes for “Operating regimes” and mark “Gain boundaries” inside or alongside the relevant region. | Show which controller gains apply at different operating points. |
| 162 | Actuator saturation | Requested and applied command / Tracking error | Put “Requested and applied command” above “Tracking error”. Share the relevant horizontal coordinate. | Connect actuator limits with their effect on closed-loop performance. |
| 163 | Robot coordinate frames | Robot view / Frames / End effector | Center “Robot view”. Place “Frames” and “End effector” beside their physical points of application or reference. | Show how sensor and tool measurements relate to the base frame. |
| 164 | Workspace and forbidden regions | Reachable space / Keep-out zones | Use shared axes for “Reachable space” and mark “Keep-out zones” inside or alongside the relevant region. | Show which target poses are feasible around obstacles. |
| 165 | Contact sequence | Approach / Contact / Release | Show “Approach”, “Contact” and “Release” in three consecutive frames with a shared viewpoint when possible. | Show how motion, contact or constraint changes through the task. |
| 166 | Contact force aligned with motion | Pose or displacement / Contact force | Put “Pose or displacement” above “Contact force”. Share the relevant horizontal coordinate. | Identify loads that occur at a specific phase of movement. |
| 167 | Planner alternatives and chosen path | Candidate trajectories / Obstacle and cost key | Use “Candidate trajectories” as the main view and put “Obstacle and cost key” to the side. | Show why the selected route was feasible among the generated paths. |
| 168 | Controller recovery sequence | Fault trigger / Recovery check / Safe state | Put “Fault trigger” on the left and “Recovery check” in the center. Branch to the normal path and “Safe state”. | Show which checks restore control and which conditions force a safe state. |

### Failure analysis, reliability and safety

Source examples include [FTA](#fta-reference), [OSHA](#osha-reference), [SRE](#sre-reference), [AM](#am-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 169 | Failure modes and effects table | Failure mode / Effect / Detection or action | Use a full-width table with columns for “Failure mode”, “Effect” and “Detection or action”. | Connect what can fail to the consequence and the planned response. |
| 170 | Fault tree | Top event / Logic gates / Basic events | Put “Top event” at the root. Branch to “Logic gates” and show “Basic events” below. | Trace how individual or combined causes can produce the top event. |
| 171 | Event tree | Initiating event / Barrier outcomes / End states | Place “Initiating event” at left. Branch through “Barrier outcomes” to separate “End states” at the right. | Follow possible outcomes as successive protections succeed or fail. |
| 172 | Bow-tie barrier diagram | Threats / Top event / Consequences | Place “Top event” in the center, “Threats” on the left and “Consequences” on the right. Mark barriers on the links. | Put prevention before the event and mitigation after it. |
| 173 | Reliability block diagram | Input / Parallel channels / Output | Start with “Input” at left. Put “Parallel channels” and “Output” on separate branches and show their relationship to the output. | Show which combinations of component failures break the function. |
| 174 | Risk matrix with case movement | Likelihood and severity / Before and after | Use shared axes for “Likelihood and severity” and mark “Before and after” inside or alongside the relevant region. | Show where a named risk moves after a proposed control. |
| 175 | Survival curve by operating group | Reliability by time / Censored observations | Place “Reliability by time” in a large plot and label “Censored observations” directly beside the relevant data. | Compare failure behavior over time and show censored observations. |
| 176 | Failure origin and propagation | Failed part / Origin and direction | Use a large view of “Failed part” on the left. Connect the selected area to “Origin and direction” on the right. | Locate where damage started and show the evidence for how it spread. |
| 177 | Incident reconstruction | Precursor / Detection / Recovery | Arrange “Precursor”, “Detection” and “Recovery” along one time line with labels or dwell durations. | Place evidence-backed observations in order with a common time basis. |
| 178 | Competing root-cause hypotheses | Hypothesis / Evidence for / Evidence against | Use a full-width table with columns for “Hypothesis”, “Evidence for” and “Evidence against”. | Make it easy to see which observations discriminate between explanations. |
| 179 | Corrective action and retest | Failure evidence / Corrected test / Closure criterion | Put “Failure evidence” left and “Corrected test” right. Align comparable features and put “Closure criterion” underneath. | Pair the original failure with the test evidence that closes the issue. |
| 180 | Safety case evidence chain | Safety claim / Supporting arguments / Evidence | Put “Safety claim” at the root. Branch to “Supporting arguments” and show “Evidence” below. | Link a safety claim to the arguments and evidence that support it. |

### Integration, commissioning and operations

Source examples include [NASA](#nasa-reference), [CERN](#cern-reference), [SRE](#sre-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 181 | Integration build-up | Module / Subsystem / Integrated unit | Show “Module”, “Subsystem” and “Integrated unit” in three consecutive frames with a shared viewpoint when possible. | Show which parts and interfaces enter service at each build step. |
| 182 | Interface checkout board | Connected interfaces / Checkout results | Use “Connected interfaces” as row headings and “Checkout results” as column headings. Encode each intersection with a label or symbol. | Reveal which interfaces have been checked in the integrated configuration. |
| 183 | Commissioning plan by team | Mechanical / Controls / Operations | Assign “Mechanical”, “Controls”, and “Operations” to separate horizontal lanes. Align handoffs or dependencies across them. | Show handoffs and dependencies between teams during commissioning. |
| 184 | Bring-up checklist with evidence | Check / Evidence / Sign-off | Use a full-width register with columns for “Check”, “Evidence” and “Sign-off”. | Tie each completed check to an observation or record. |
| 185 | Cutover and rollback decision | Cutover step / Health check / Rollback path | Put “Cutover step” on the left and “Health check” in the center. Branch to the normal path and “Rollback path”. | Make the point of no return and rollback trigger visible. |
| 186 | Operational readiness evidence | Capability / Readiness evidence / Gap | Use a full-width table with columns for “Capability”, “Readiness evidence” and “Gap”. | Show whether staffing, monitoring and recovery are ready for service. |
| 187 | Operating limits dashboard | Key operating signals / Alarm thresholds / Response | Give “Key operating signals” the left two thirds. Stack “Alarm thresholds” and “Response” in the right column. | Put current condition and action boundaries on the same view. |
| 188 | Maintenance access cutaway | Installed equipment / Service clearance | Use a large view of “Installed equipment” on the left. Connect the selected area to “Service clearance” on the right. | Show how a part can be reached and removed in the installed system. |
| 189 | Troubleshooting decision path | Symptom / Diagnostic check / Next action | Put “Symptom” on the left and “Diagnostic check” in the center. Branch to the normal path and “Next action”. | Turn the fastest discriminating check into a branching decision. |
| 190 | Maintenance interval evidence | Condition indicator / Intervention threshold | Place “Condition indicator” in a large plot and label “Intervention threshold” directly beside the relevant data. | Show how degradation data informs when work is due. |
| 191 | Spares coverage and lead time | Critical part / Stock and lead time / Exposure | Use a full-width table with columns for “Critical part”, “Stock and lead time” and “Exposure”. | Show which supply gaps could prolong an outage. |
| 192 | Service handover | Project team / Operations / Support | Assign “Project team”, “Operations”, and “Support” to separate horizontal lanes. Align handoffs or dependencies across them. | Clarify who accepts the system, owns alarms and handles escalation. |

### Research talks and engineering papers

Source examples include [MIT](#mit-reference), [PSU](#psu-reference), [OSDI](#osdi-reference), [SANDIA](#sandia-reference), [X59](#x59-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 193 | Open question and prior evidence | What is established / Open question | Give “What is established” and “Open question” equal space in side-by-side panels. | Show exactly where the available evidence stops answering the problem. |
| 194 | Competing mechanisms | Mechanism A / Mechanism B / Distinguishing prediction | Put “Mechanism A” left and “Mechanism B” right. Align comparable features and put “Distinguishing prediction” underneath. | Show what each explanation predicts under the same intervention. |
| 195 | Study protocol | Sampling / Intervention / Measurement / Analysis | Lay out “Sampling”, “Intervention”, “Measurement”, and “Analysis” in sequence across the slide. Label the transfers where needed. | Follow a unit of evidence from selection through analysis. |
| 196 | Governing equation with physical diagram | Physical domain / Equation / Variable key | Give “Physical domain” the left two thirds. Stack “Equation” and “Variable key” in the right column. | Anchor terms in a real geometry, force or flux. |
| 197 | Derivation with decision points | Starting relation / Assumption / Usable result | Stack “Starting relation”, “Assumption” and “Usable result” vertically in reading order. | Mark the assumptions that turn a general relation into the result used. |
| 198 | Dataset construction and exclusions | Raw cases / Exclusions / Final splits | Lay out “Raw cases”, “Exclusions”, and “Final splits” in sequence across the slide. Label the transfers where needed. | Show which cases were removed, why, and how the evaluation set was formed. |
| 199 | Baseline and ablation comparison | Full method and removals / Common metric | Put “Full method and removals” on the row labels and encode “Common metric” with horizontal bars. | Show what changes when one component is removed under the same setup. |
| 200 | Sensitivity surface | Two varied inputs / Response scale / Baseline | Give “Two varied inputs” most of the slide. Place “Response scale” alongside it and mark “Baseline” on the field. | Reveal where the outcome is sensitive to combinations of assumptions. |
| 201 | Qualitative mechanism evidence | Control observation / Intervention observation / Shared scale | Put “Control observation” left and “Intervention observation” right. Align comparable features and put “Shared scale” underneath. | Compare the same feature and highlight what changed after intervention. |
| 202 | Failure boundary of a method | Tested cases / Success and failure regions | Use shared axes for “Tested cases” and mark “Success and failure regions” inside or alongside the relevant region. | Show where an approach breaks and which regions remain untested. |
| 203 | Replication across conditions | Setting A / Setting B / Setting C / Setting D | Use a 2 × 2 grid with “Setting A”, “Setting B”, “Setting C” and “Setting D” in reading order. | Show where an effect reproduces under the same analytical definition. |
| 204 | Claim and evidence summary | Claim / Supporting figure / Scope | Use a full-width table with columns for “Claim”, “Supporting figure” and “Scope”. | Tie each conclusion to its evidence and the conditions it covers. |

### Review decisions, changes and release

Source examples include [NASA](#nasa-reference), [CERN](#cern-reference), [SRE](#sre-reference).

| ID | Application | Original elements | Where the elements go | Use |
|---|---|---|---|---|
| 205 | Design-review gate decision | Approval requested / Review evidence / Conditions | Lead with “Approval requested” across the top. Put “Review evidence” below left and “Conditions” below right. | Show the stage decision and which conditions must be met to proceed. |
| 206 | Change order impact map | Proposed change / Affected areas / Follow-up work | Put “Proposed change” at the root. Branch to “Affected areas” and show “Follow-up work” below. | Trace a change into drawings, tests, interfaces and supply. |
| 207 | Configuration delta | Released version / Proposed version / Impact note | Put “Released version” left and “Proposed version” right. Align comparable features and put “Impact note” underneath. | Make version differences visible at the same scale and viewpoint. |
| 208 | Requirement closure progress | Verified / Open / Deferred / Total scope | Stack “Verified”, “Open”, and “Deferred” across the center. Mark “Total scope” at the right. | Show how many requirements remain open and define the scope counted. |
| 209 | Decision and action register | Decision or action / Owner / Due date | Use a full-width register with columns for “Decision or action”, “Owner” and “Due date”. | Record what was agreed and who owns each follow-up. |
| 210 | Open issue aging | Issue age / Target closure time | Put “Issue age” on the row labels and encode “Target closure time” with horizontal bars. | Reveal issues that have stayed open longer than their assigned window. |
| 211 | Critical path | Workstreams / Dependencies / Gate date | Put “Workstreams” in horizontal lanes. Connect “Dependencies” and mark “Gate date” with a vertical line. | Show the dependency that controls the earliest possible gate date. |
| 212 | Cost or mass estimate bridge | Prior estimate / Changes / Current estimate | Start with “Prior estimate”, step through “Changes”, and end with “Current estimate”. | Explain what increased or decreased the estimate since the last review. |
| 213 | Rework disposition | Nonconformance / Disposition evidence / Verification | Lead with “Nonconformance” across the top. Put “Disposition evidence” below left and “Verification” below right. | Show how a nonconformance was handled and how the result is checked. |
| 214 | Engineering release baseline | Artifact ID / Revision / Approval state | Use a full-width table with columns for “Artifact ID”, “Revision” and “Approval state”. | Pin the drawings, software and records that define the released baseline. |
| 215 | Evidence index | Review question / Artifact and location / Revision | Use a full-width register with columns for “Review question”, “Artifact and location” and “Revision”. | Give reviewers a way to find the trace, drawing or result they need. |
| 216 | Closeout and remaining limits | Delivered and verified / Remaining limits | Give “Delivered and verified” and “Remaining limits” equal space in side-by-side panels. | Show what the team can claim at handover and which operating limits apply. |

### References from the original catalog

#### NASA reference

Requirements verification matrix, interface definition, review and test documentation. [NASA • Systems Engineering Handbook, Appendix](https://www.nasa.gov/reference/system-engineering-handbook-appendix/)

#### X59 reference

Slide 5 gives the simulation workflow. Slide 16 pairs CFD with experimental schlieren. [NASA • Advancing NASA Software for Sonic Boom Prediction](https://ntrs.nasa.gov/api/citations/20220017101/downloads/SC22_X59_Presentation_Duensing_v2.pdf?attachment=true)

#### XTUN reference

Tunnel model, instrumentation, measurements and schlieren comparisons. [NASA • X-59 Wind-Tunnel Test, AIAA paper](https://ntrs.nasa.gov/api/citations/20220015668/downloads/AIAA%20Paper%2C%20X-59%208x6%20SB%20Test%20221018%20DD.pdf)

#### MODAL reference

Structural model updating with experimental and analytical modal properties. [NASA • Structural Model Tuning Tool](https://ntrs.nasa.gov/citations/20220016410)

#### CERN reference

Public talks on cryogenics, configuration, interfaces, optimization and project risks. [CERN • Accelerator Technology Sector Workshop](https://indico.cern.ch/event/1407783/timetable/?view=nicecompact)

#### SANDIA reference

Phenomena ranking table, validation hierarchy and comparison uncertainty. [Sandia • Model Validation Framework for Wind Plant Physics](https://www.osti.gov/servlets/purl/1504335)

#### NREL1 reference

Figures 4–7 show met tower instrumentation, normalized power curves and scatter statistics. [NREL • Wind Turbine Power Performance Test Report](https://docs.nrel.gov/docs/fy15osti/63684.pdf)

#### NREL2 reference

Engineering design drivers including design load cases, fatigue, deflection and stability. [NREL-hosted workshop • Wind Turbine Design](https://www.nrel.gov/docs/libraries/wind-docs/systems-engineering-workshop-2019-wind-turbine-design.pdf?sfvrsn=a8838d08_1)

#### PUMP reference

Figure 3 overlays the pump and system curves to locate the operating point. [U.S. DOE • Improving Pumping System Performance](https://www.energy.gov/sites/prod/files/2014/05/f16/pump.pdf)

#### TI reference

Figures 4–14 show the signal-quality test setup and eye pattern examples. [Texas Instruments • USB Eye Diagram Trimming](https://www.ti.com.cn/cn/lit/an/swca092/swca092.pdf)

#### ADI reference

Control block diagrams, frequency response and transient examples. [Analog Devices • AN-149, Switching Power Supply Loop Compensation](https://www.analog.com/en/resources/app-notes/an-149.html)

#### FHWA reference

Subsurface exploration, boring records, groundwater and test locations. [FHWA • Geotechnical Aspects of Pavements](https://highways.dot.gov/sites/fhwa.dot.gov/files/FHWA-NHI-05-037.pdf)

#### USGS reference

Site maps, groundwater observations and contaminant transport figures. [USGS • Potential Effects of Roadside Dry Wells on Groundwater Quality](https://pubs.usgs.gov/sir/2011/5072/sir2011-5072.pdf)

#### NIST reference

Statistical diagnostics, measurement characterization, process monitoring and experimental design. [NIST/SEMATECH • Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/toolaids/dtoc.htm)

#### AM reference

Defect mechanisms and ways to detect and characterize them. [NIST • Literature Review of Metal Additive Manufacturing Defects](https://nvlpubs.nist.gov/nistpubs/ams/NIST.AMS.100-16.pdf)

#### FTA reference

Fault-tree logic and worked system failure examples. [NASA • Fault Tree Handbook with Aerospace Applications](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Fault%20Tree%20Handbook_NASA.pdf)

#### OSHA reference

Process information, piping and instrumentation diagrams, and hazard analysis practices. [OSHA • Process Safety Management Guidance](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.64AppC)

#### ROBOT reference

Examples of state-space dynamics, planning, contact and feedback control. [MIT • Underactuated Robotics](https://underactuated.csail.mit.edu/)

#### NSDI reference

Public talk with request probes, selection logic, and latency percentiles around a YouTube cutover. [USENIX NSDI • Prequal: Load Balancing](https://www.usenix.org/system/files/nsdi24_slides-wydrowski.pdf)

#### OSDI reference

Published systems research figures tying mechanisms to measurable performance. [USENIX OSDI • Disentangling the Dual Role of NIC Receive Rings](https://www.usenix.org/system/files/osdi25-pismenny.pdf)

#### OWASP reference

Threat models built around system flows, trust boundaries and mitigations. [OWASP • Threat Modeling](https://owasp.github.io/DevSecOpsGuideline/2-Process/2-1-Design/2-1-1-Threat-modeling/)

#### SRE reference

Operational response, recovery and incident postmortems. [Google SRE • Incident Management Guide](https://sre.google/resources/practices-and-processes/incident-management-guide/)

#### MIT reference

Technical presentation structure, explanatory figures and speaking to the audience. [MIT Mechanical Engineering Communication Lab • Technical Presentation](https://mitcommlab.mit.edu/meche/commkit/technical-presentation/)

#### PSU reference

Study of two slide-design approaches with 110 engineering students. [Garner & Alley • How Slide Design Affects Audience Comprehension](https://pure.psu.edu/en/publications/how-the-design-of-presentation-slides-affects-audience-comprehens/)
