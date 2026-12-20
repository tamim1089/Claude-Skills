# The 300 rules

Thirty clusters of ten. Each cluster opens with the reason it exists — read the reason, and
the ten rules become obvious rather than arbitrary. IDs are stable; the auditor and the kit
cite them.

Severity convention: **[hard]** rules are checked mechanically and should never ship
violated. **[soft]** rules need judgement; violating one should be a decision, not an
accident.

---

## A. Spatial and visual geometry

### A1 · Canvas allocation and whitespace (SPACE-01..10)
*Empty space is not waste; it is what makes the occupied space parseable. A crowded canvas
forces serial scanning where a sparse one allows a single fixation.*

1. **[hard]** Leave at least 45% of the canvas empty.
2. **[soft]** Put the focal point in the upper-left quadrant; that is where eyes land first.
3. **[hard]** Snap every frame to one invisible grid. Ad-hoc placement reads as amateur.
4. **[hard]** Keep shared elements at identical coordinates across consecutive slides, so
   stepping forward changes only what actually changed.
5. **[hard]** Never exceed three parallel columns.
6. **[hard]** Keep the background one flat colour. Gradients and textures compete with content.
7. **[hard]** No rule, line, or bar under the title. This is the single clearest tell of a
   generated deck.
8. **[hard]** Place each label adjacent to its target — touching or within ~0.15in.
9. **[hard]** Arrowheads terminate on the block border, not floating near it.
10. **[soft]** Group parallel parameters into desaturated cards; asymmetric widths are fine
    and look considered, uniform thirds look templated.

### A2 · Visual hierarchy and graphic function (HIER-01..10)
*A graphic that does not model a property is decoration wearing a diagram's clothes.*

1. **[hard]** Every graphic must model a real property — a transformation, a flow, a bound.
2. **[hard]** Delete any shape whose only job is filling space.
3. **[soft]** Prefer high-contrast line vectors to multi-coloured block diagrams.
4. **[hard]** Red (the accent) marks the active pointer or path. Nothing else is red.
5. **[soft]** Draw networks as isolated node chains, not tangled meshes.
6. **[hard]** Timelines run left to right.
7. **[hard]** No vertical timeline stacks; they fight reading order.
8. **[soft]** Draw security perimeters as explicit low-saturation solid boundaries.
9. **[soft]** Split protocol payload variants into separate blocks, not one annotated blob.
10. **[hard]** Stack memory bytes vertically to preserve the hardware analogy.

### A3 · Attention signalling (SIG-01..10)
*Attention is directed, not requested. "Look here" is a design act, not a sentence.*

1. **[soft]** Flash a temporary border on the element under discussion.
2. **[soft]** Dim already-covered content when a new step appears.
3. **[hard]** Never use neon fills to highlight ordinary text.
4. **[hard]** Keep background elements stationary during a reveal — motion steals attention
    from the thing that changed.
5. **[hard]** Synchronise the visual change with the spoken term naming it.
6. **[hard]** Use instant reveals. Transition animation is dead time.
7. **[hard]** One new vector per reveal step.
8. **[soft]** Citations go small, in the bottom margin.
9. **[soft]** Mirror real spatial distance when mapping physical systems.
10. **[hard]** One dominant visual anchor per slide.

### A4 · Image control and interface realism (IMG-01..10)
*Stock imagery signals that the author had nothing specific to show.*

1. **[hard]** No clip art.
2. **[hard]** No stock photos of people at laptops.
3. **[hard]** No institutional logos on content slides.
4. **[hard]** No embedded video that opens an external window mid-talk.
5. **[hard]** No watermarks in container corners.
6. **[hard]** Replace the padlock icon with the actual protocol block diagram.
7. **[hard]** No thick black divider rules between content regions.
8. **[hard]** Do not mix hand-drawn assets with a modern sans face; pick a register and hold it.
9. **[hard]** No low-resolution screenshots of documentation. Retype the relevant lines.
10. **[soft]** Use standard icon sets for generic network hardware, so recognition is instant.

### A5 · Chart and metric hygiene (CHART-01..10)
*A chart is an argument about numbers. Everything that is not the argument is noise —
within reason; see the chartjunk caveat in cognitive-basis.md.*

1. **[hard]** Delete non-functional gridlines and tick debris.
2. **[hard]** Axis labels at 16pt minimum.
3. **[hard]** Draw coordinate transformations on an explicit Cartesian grid.
4. **[hard]** Label limits, intersections and asymptotes on the curve, not in a legend.
5. **[soft]** Shade the integrated region under a curve with a soft fill.
6. **[hard]** No table with more than twelve live cells.
7. **[soft]** Centre abstract matrix blocks in a single container.
8. **[hard]** No unlabelled multi-coloured bars.
9. **[hard]** Show the slide index, never "12 of 96" — a total invites clock-watching.
10. **[soft]** Keep legends inside the plot frame, or better, drop the legend and label
    the series directly.

### A6 · Multi-sensory alignment (SENSE-01..10)
*Two channels are an advantage only when they carry different content.*

1. **[hard]** Never print a sentence you are about to say verbatim.
2. **[hard]** Stay silent while the room reads a new code block.
3. **[hard]** Say the same word that is on screen. Synonyms force a translation step.
4. **[hard]** No sound effects on transitions.
5. **[soft]** Photograph hardware on a clean white field with nothing else in frame.
6. **[hard]** Pair each flowchart with the code that executes it.
7. **[hard]** Keep a dynamic attack sequence on one fixed canvas.
8. **[hard]** Never split an incremental hardware workflow across slides — the comparison
    dies at the slide boundary.
9. **[soft]** Use physical models for wiring topology.
10. **[hard]** One visual key for the whole deck.

---

## B. Text, syntax and typography

### B1 · Banned headline forms (TITLE-01..10)
*A topic phrase names a subject. A headline should state a claim, because a claim is what
the learner can remember, agree with, or test. See banned-language.md for rewrites.*

Banned outright: 1. "Introduction to X" · 2. "Overview of X" · 3. "Advanced X" ·
4. "X Background" · 5. "Summary of Findings" · 6. "Next Steps" · 7. "Conclusion" ·
8. "Case Study" · 9. "Discussion" · 10. "Theory and Practice". **[hard]**

### B2 · Meta-commentary (META-01..10)
*Narrating the slide costs a sentence and adds nothing. The slide is visible.*

Banned: 1. "As you can see..." · 2. "This slide shows..." · 3. "I will now talk about..." ·
4. "Please pay attention to..." · 5. "This is important for the exam" ·
6. "Moving on to..." · 7. "Let me explain what this means" · 8. "Here is a definition of..." ·
9. "This chart represents..." · 10. "We will dive deeper soon". **[hard]**

### B3 · Generated-prose tells (FLUFF-01..10)
*These constructions are the fingerprint of text produced to fill a slot.*

Banned: 1. "It is essential to understand that..." · 2. "In today's fast-paced digital
landscape..." · 3. "Crucial factors to keep in mind..." · 4. "A deeper look reveals unique
insights..." · 5. "Let's explore how this impacts..." · 6. "Furthermore, it is worth noting..." ·
7. "...plays a pivotal role in..." · 8. "An array of complex elements..." · 9. "To better
appreciate this concept..." · 10. "Harness the power of...". **[hard]**

### B4 · Passive textbook explanation (PASS-01..10)
*Each of these states what a thing *is* instead of showing what it *does*. Replace the
sentence with a figure and a claim headline.*

Ten canonical offenders (prime loop, crash-safe design, encryption for privacy, hash
functions, packet routing, the derivative, SQL injection, buffer overflow, the fundamental
theorem, phishing) are listed with rewrites in banned-language.md. **[hard]**

### B5 · Definitional crutches (DEF-01..10)
*A definition paragraph is the lowest-value object a technical slide can contain. The
definition belongs in the notes; the slide gets the mechanism.*

Ten canonical offenders (pointer, public-key crypto, firewall, matrix, malware, algorithm,
risk assessment, zero-day, linear regression, big-O) with rewrites in
banned-language.md. **[hard]**

### B6 · Typography (TYPE-01..10)
*Type size is a legibility constraint, not a style choice.*

1. **[hard]** Body text at 24pt minimum for projection (17pt for a declared handout deck).
2. **[hard]** Sans-serif for prose.
3. **[hard]** Monospace for every inline variable, identifier and literal.
4. **[soft]** Headlines target seven words; hard cap two lines. See the tension note in
   cognitive-basis.md.
5. **[hard]** Headlines never exceed two display lines.
6. **[hard]** No paragraph blocks in the slide body.
7. **[hard]** Bold only on execution keywords.
8. **[hard]** No script or decorative faces.
9. **[hard]** No raw URLs in body text.
10. **[hard]** Near-black on white, or the inverse. Nothing in between.

---

## C. Technical scoping (maths, CS, security)

### C1 · Code block isolation (CODE-01..10)
*A screen of code is a screen of unread code. Ten lines is roughly one chunk once the
learner knows the language.*

1. **[hard]** Ten lines of live code maximum.
2. **[hard]** Strip imports, argument parsing, logging and setup.
3. **[hard]** Fixed-width face inside code containers.
4. **[hard]** Colour on keywords only.
5. **[hard]** Line numbers on every block, so you can say "line 4" instead of pointing.
6. **[soft]** Structural commentary goes in labels beside the block, not inside it.
7. **[hard]** Pair the snippet with the memory or state trace it produces.
8. **[hard]** One functional scope per block.
9. **[hard]** No horizontal scroll; refactor the line instead.
10. **[soft]** Show diffs side by side, old against new.

### C2 · Mathematical notation (MATH-01..10)
*Students freeze at notation, not at ideas. Notation rendered badly makes it worse.*

1. **[hard]** Render maths as real LaTeX (use `scripts/render_math.py`), never as
   improvised Unicode strings.
2. **[hard]** Equation variables must match the code variables character for character.
3. **[hard]** Align multi-line equations on the equals signs.
4. **[hard]** Variable definitions sit directly under the equation, never on another slide.
5. **[soft]** Write congruences in formal notation: `a ≡ b (mod n)`.
6. **[hard]** No long proof chains on one slide.
7. **[hard]** Mark the transforming variable in the accent colour across steps.
8. **[hard]** Show the operational core, not the fully general form with every subscript.
9. **[soft]** Centre complex matrices in one container; draw them as cells, not as text.
10. **[hard]** Every formula gets an adjacent executable line.

### C3 · Security architecture and threat mapping (SEC-01..10)
*An exploit is a path through a structure. Draw the structure, then draw the path.*

1. **[hard]** Minimal block layouts for network architecture.
2. **[hard]** Directional lines for packet flow.
3. **[hard]** Map the exploit step by step onto named system layers.
4. **[soft]** Isolate ciphertext in a dedicated block.
5. **[hard]** Number handshake steps uniformly.
6. **[hard]** Compromised nodes change colour; that colour change is the accent budget.
7. **[hard]** Host memory as a vertical byte column.
8. **[hard]** Plaintext and ciphertext side by side, same layout.
9. **[soft]** Firewall filters as explicit solid boundaries.
10. **[soft]** Show single-bit header changes as a marked bit, not as prose.

### C4 · Execution realism (REAL-01..10)
*The gap between a slide and a machine is where student confidence dies.*

1. **[hard]** No `foo`, `bar`, `baz`. Use names from the domain.
2. **[hard]** No pseudo-code that hides real cost.
3. **[hard]** Real numeric outputs in comments.
4. **[soft]** Prefer runnable built-ins to invented helpers.
5. **[hard]** Align trace pointers with the loop variable they track.
6. **[hard]** Put the complexity bound next to the loop that incurs it.
7. **[soft]** Tie algorithmic claims to OS-level constraints (page size, cache line, syscall).
8. **[hard]** Every snippet must compile or run as written.
9. **[soft]** Ground performance examples in measured hardware numbers.
10. **[hard]** Show low-level memory with explicit hex addresses.

### C5 · CS schema layouts (SCHEMA-01..10)
*Standard structures have standard pictures. Inventing your own costs recognition.*

1. **[hard]** Trees as circle nodes and thin links.
2. **[soft]** Schemas as minimal two-column relational maps.
3. **[hard]** Pointers as directional arrows terminating on the target.
4. **[hard]** Stack and heap growing toward each other.
5. **[hard]** Inheritance top to bottom.
6. **[hard]** Threads on separate column tracks.
7. **[hard]** Buffers as consecutive boxes, so an overflow is visible as a box too far.
8. **[soft]** Scheduling loops on a circular path.
9. **[hard]** Logic gates adjacent to their truth table.
10. **[soft]** Register updates line by line on one execution track.

---

## D. Cognitive friction and pacing

### D1 · Working memory budget (WM-01..10)
*Four chunks. The budget is the design constraint, not a guideline.*

1. **[hard]** Four cognitive units per slide.
2. **[hard]** Never nest bullets more than one level.
3. **[hard]** One abstract definition per slide.
4. **[hard]** Reveal procedures incrementally.
5. **[hard]** No list longer than three technical points.
6. **[soft]** Separate major conceptual shifts with a dark divider.
7. **[hard]** No administrative opening slides; start on content.
8. **[hard]** No animated or moving text.
9. **[hard]** Every content block needs a header assertion or it gets deleted.
10. **[hard]** Consistent alignment across slides so the eye stops re-searching.

### D2 · Pacing (PACE-01..10)
*Comprehension is rate-limited by consolidation, not by delivery.*

1. **[soft]** Roughly two minutes per slide.
2. **[hard]** Insert explicit checkpoint slides that ask, not tell.
3. **[hard]** First content slide states the measurable target of the session.
4. **[hard]** Keep the formula on screen while the exercise runs.
5. **[soft]** Short high-conviction headlines; they are read in one saccade.
6. **[hard]** No wrap-up sentence restating the slide.
7. **[soft]** Compress a syllabus into one timeline, never a list of lists.
8. **[soft]** Flag optional depth with a transparent card, so skipping is legitimate.
9. **[soft]** Black screen between heavy sections.
10. **[hard]** Stay on the immediate operational step; defer the tangent.

### D3 · Filtering (FILT-01..10)
*Every unfiltered element competes with the one that matters.*

1. **[hard]** One highlighted critical path per slide.
2. **[hard]** No background grid tints or texture.
3. **[soft]** Put the operative variable in a high-contrast frame.
4. **[hard]** Definitions physically adjacent to their diagram.
5. **[hard]** Never make the eye cross the slide to connect two things.
6. **[soft]** Drop the header entirely on a pure proof slide; the derivation is the claim.
7. **[soft]** Secondary context in small muted type.
8. **[hard]** Annotations beside the exact code line.
9. **[hard]** Keys anchored at a fixed screen position deck-wide.
10. **[hard]** No decorative geometry on data cards.

### D4 · Redundancy control (RED-01..10)
*Two copies of one message cost more than one copy.*

1. **[hard]** Never read the screen aloud.
2. **[soft]** Express system properties graphically rather than in prose.
3. **[hard]** Delete written summaries of what you will say.
4. **[hard]** Voice elaborates; slide carries the skeleton.
5. **[hard]** No textbook paragraphs on canvas.
6. **[soft]** One dedicated variable-key card, referenced, not repeated.
7. **[hard]** Never overlap text windows on code.
8. **[hard]** No file paths in footers.
9. **[soft]** Keep constraints visually separate from the worked example.
10. **[hard]** Establish structure before launching a lab sequence.

### D5 · Practice and consolidation (PRAC-01..10)
*The parts they perform are the parts they keep.*

1. **[hard]** Insert blank dark slides to force recall.
2. **[hard]** A task milestone follows every core formula.
3. **[hard]** Keep validation metrics visible during debugging.
4. **[hard]** Identical syntax conventions in lecture and lab.
5. **[soft]** Group edge cases on one card.
6. **[hard]** Never show a finished design without its construction sequence.
7. **[soft]** Alternate proof slides with execution slides.
8. **[hard]** Provide minimal templates for live coding.
9. **[hard]** Strip syntax variants when introducing a baseline concept.
10. **[hard]** Optimise for the student's mental model, not for coverage.

---

## E. Delivery, voice and verification

### E1 · Pragmatic headline voice (VOICE-01..10)
*Worked examples of the register this skill is aiming at.*

1. Blunt summary headers: "Counting on a clock".
2. Imperatives: "Touch every concept in NumPy".
3. Architecture claims: "Why matrix multiply runs on hardware".
4. Reality checks: "Nobody is checking."
5. Absolute rules: "Print the shape of everything, always."
6. Reframes: "Think wrap-around, not division."
7. Scope statements: "Discrete maths: optional now, needed later."
8. Performance mandates: "Never write your own array loops."
9. Resource limits: "Phase 1 doesn't need this."
10. Production truths: "Code next to formulas makes it real."

### E2 · Anti-template (TMPL-01..10)
*The default corporate skeleton is optimised for looking finished, not for being understood.*

1. **[hard]** No stock layout skeletons.
2. **[hard]** Two font families total, doing two jobs.
3. **[hard]** No title underline.
4. **[hard]** No watermarks.
5. **[hard]** No accent borders on code containers.
6. **[hard]** No multi-coloured bullets.
7. **[hard]** No empty filler blocks.
8. **[hard]** No floating text breaking the grid.
9. **[hard]** No gradients.
10. **[hard]** No agenda slide before technical content.

### E3 · Authoritative delivery (VOICE2-01..10)
*Hedging transfers your uncertainty to the learner.*

1. **[soft]** Make definitive claims and defend them.
2. **[hard]** Speak to expand the visual, not to read it.
3. **[hard]** Cut "generally", "typically", "arguably".
4. **[hard]** Never apologise for a topic's difficulty.
5. **[soft]** Frame threats around concrete entry vectors.
6. **[hard]** Spoken vocabulary identical to on-screen labels.
7. **[hard]** Every slide advances an executable step.
8. **[soft]** Skip the history preamble; open on mechanics.
9. **[soft]** State engineering trade-offs as trade-offs, with a position.
10. **[hard]** Replace passive academic phrasing with active operating rules.

### E4 · Document hygiene (HYG-01..10)
*Small defects cost credibility disproportionately.*

1. **[hard]** Test legibility from the back wall.
2. **[hard]** Meet WCAG AA contrast.
3. **[hard]** Uniform corner radii deck-wide.
4. **[soft]** Page index in the lower margin, no total.
5. **[hard]** Matrix dimensions must agree across equation and code.
6. **[hard]** Every code block compiles before it ships.
7. **[hard]** Comments desaturated.
8. **[hard]** Left-align all body text.
9. **[hard]** No long URLs in lecture material.
10. **[hard]** Every element serves the slide's claim.

### E5 · Grounding (GROUND-01..10)
*Abstraction sticks when it is anchored to something the student can run.*

1. **[hard]** Match theory to immediate execution.
2. **[hard]** Never force parallel text channels.
3. **[soft]** Map crypto constructions onto concrete data tracks.
4. **[hard]** Transformations step by step on one stationary frame.
5. **[hard]** Strip interface chrome from demos.
6. **[hard]** Identical definitions across every surface.
7. **[soft]** Frame derivations as transformations of vector spaces.
8. **[soft]** Pair distributions with real sampled arrays.
9. **[hard]** Execution traces beside the syntax.
10. **[soft]** Tie deep-dive tracks to hardware limits.

### E6 · Structural shorthand (SHORT-01..10)
*Recurring structures deserve one canonical picture each, reused everywhere.*

1. **[soft]** Statuses on a horizontal timeline.
2. **[hard]** Pointers as accent-coloured directional arrows.
3. **[soft]** Register updates on a single track.
4. **[hard]** Memory as stacked monochrome byte boxes.
5. **[hard]** Logs adjacent to the protocol sequence diagram.
6. **[hard]** Asymptotic bounds beside the loop.
7. **[soft]** Routing on an interface map.
8. **[soft]** Distributed clusters as spatial block diagrams.
9. **[soft]** Socket transitions stepping down the canvas.
10. **[hard]** Minimise every visualisation layer.

### E7 · Verification (AUDIT-01..10)
*Run these mechanically. `scripts/audit_deck.py` implements most of them.*

1. **[hard]** Confirm no text-heavy definition slides survive.
2. **[hard]** Every headline makes a testable claim.
3. **[hard]** Delete graphics that add no function.
4. **[hard]** Variable formatting matches the code standard.
5. **[hard]** Labels adjacent to targets.
6. **[hard]** Long scripts decomposed into functional units.
7. **[soft]** Timing rehearsed with recovery windows intact.
8. **[hard]** No introductory filler.
9. **[hard]** Maths renders correctly in the exported file.
10. **[hard]** The generator runs clean and the file opens in PowerPoint.

### E8 · Final constraints (FIN-01..10)
*If you forget everything else, these eight lines reconstruct the system.*

1. **[hard]** Maths slides follow variable transformation paths.
2. **[hard]** CS slides ground in runtime memory behaviour.
3. **[hard]** Security slides follow exploit paths and defences.
4. **[hard]** No template decoration.
5. **[hard]** Respect the attention budget.
6. **[hard]** Maximise signal-to-noise on every field.
7. **[hard]** Prefer architectural maps to text explanation.
8. **[hard]** Keep the student on the path to running code.
9. **[hard]** Reject generated filler structures.
10. **[hard]** Build every canvas as a learning engine, not a document page.
