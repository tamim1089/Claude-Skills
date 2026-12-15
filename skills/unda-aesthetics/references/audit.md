# Unda audit

Run this audit on every artefact before showing it to the user.

**Grading:**
- **Hard gates** are pass or fail. One failure means the artefact is not Unda.
- **Craft checks** are graded 0–2, with notes.
- Report both, together with the rule numbers from SKILL.md.

## A. Hard gates (each must pass)

1. **Instant-rejection list (§1):** none of the listed items is present.
2. **Mark (§2):**
   - the profile is unmodified;
   - it isn't rotated, mirrored, cropped, outlined, shadowed, filled with anything, or animated with a wave;
   - only an allowed colour version is used;
   - clear space and minimum size are respected.
3. **Oxide (§3.2):**
   - ΔE2000 from `#C6613F` and from `#D97757` is at least 10, re-measured, not assumed;
   - if the current `#CC603B` logo appears, the report says "colour non-compliant".
4. **Contrast:**
   - body text at least 4.5:1;
   - large text and marks at least 3:1;
   - oxide is never used for body text on graphite.
5. **Evidence (§7):**
   - every number has a status (SOURCE, MEASURED, MODELLED, SIMULATED or HYPOTHESIS);
   - every SOURCE has a citation;
   - SIMULATED is never presented as measured.
6. **Type A figures (§7.4):**
   - built from code;
   - the house style file is used;
   - text is set by LaTeX;
   - no gradients, shadows or decoration;
   - colour appears only where it encodes meaning;
   - the figure survives a greyscale print.
7. **Maths (§7.5):** real typesetting, automatic numbering, no screenshots.
8. **Copy (§6):**
   - zero banned words;
   - captions are factual;
   - no "Our Technology / Mission / Solutions".
9. **Products (§2.4, §10):** no product-specific logos and no colour-coding of products.
10. **Survival (§5.13):** the artefact is still recognisably Unda in black and white, without photographs, and at 16 px where relevant.

## B. Craft checks (0 = absent, 1 = partial, 2 = clear)

1. **Hierarchy by scale.** Regular weights are used at large sizes; there is a deliberate jump from huge to tiny.
2. **Asymmetry inside the grid.** Content is left-aligned, columns are left empty on purpose, and centring is rare.
3. **Rules used instead of boxes.** Cards appear only for modular objects.
4. **One proprietary disturbance per artefact,** no more.
5. **Process is visible and real.** Scans are real scans and prototypes keep their provenance; no fake texture.
6. **Density follows content,** and some pages are sparse while others are dense.
7. **Form reveals structure.** N items are shown as N visible units.
8. **Terse mono metadata paired with considered prose.**
9. **Medium law followed (§13).** Report, web, slides, packaging, hardware, GitHub or social, as applicable.
10. **Arabic** (if present) is set as typography, not ornament.

## C. Kill tests (run them for logos, marks and icons)

1. **Silhouette:** fill the mark solid black. Is the outline still distinct from 20 competitors' outlines?
2. **Blur:** blur until detail disappears. Is the distribution of mass still distinct?
3. **Brutal sizes:** check at 16, 32, 64, 180 and 1024 px, and on signage. Does the swollen corner survive at every size?
4. **Redraw:** show it for 5 seconds, wait 1 minute, ask a person to sketch it. Do they preserve the swollen corner?
5. **Confusion:** place it among 20 category icons, flash the sheet, then ask "which did you see?". Measure recall, not liking.
6. **No name, no colour:** is it still convincing?
7. **Mock-ups (§14):** PCB, ceiling sensor, box, paper cover, web, GitHub figure, sign, notebook, shipping label, favicon.

## D. The final question

> "Is this precise because precision matters, imperfect because a person touched it, or merely styled to look like one of those?"

If "merely styled": delete it and redo it.

## E. How to report the result

Report in this order, in plain language:
1. the hard-gate result, including every failure and its rule number;
2. the craft scores and their total out of 20;
3. every PROVISIONAL value that was used;
4. items that are knowingly non-compliant;
5. the single change that would most improve the artefact.

Never round a failure up to a pass.
