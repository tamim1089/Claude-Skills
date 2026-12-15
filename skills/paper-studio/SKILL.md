---
name: paper-studio
description: Bring a research idea, dataset, draft, or scientific paper from investigation to a verifiable manuscript. Use for end-to-end research planning, writing, figure design, or revision when several kinds of work must be coordinated. Route a narrowly scoped task directly to its specialist.
argument-hint: "goal, project files, or research question"
---

# Paper studio

Run the smallest session that can answer the user's real question. The material determines the paper's shape. Treat existing notes, results, code, captions and phrasing as work to understand before editing.

## Start here

1. Inspect the project instructions, existing files and git status where applicable. Find the closest thing to a real result, the audience and the requested deliverable. Read provided examples as references for editorial decisions. Infer reversible details from the workspace and mark them. Ask only when a decision affects the research question, access or an irreversible action.
2. State the current case in plain language in your working notes. What has been observed? What is the most interesting explanation? What would distinguish it from its closest rival? What should a reader be able to see, decide or do? Use a short note or the project's existing records. [Working record](references/working-record.md)
3. Choose one or more routes below. A task may start at any row, revisit one, or end there. Use the Skill tool or read each installed `SKILL.md` by name from the sibling skill directory if it shares the installation root. If a skill is missing, use the closest instructions available and finish the scoped work. This workflow does not depend on agent delegation or external services.

| Bottleneck | Route | Output to carry forward |
| --- | --- | --- |
| The question feels small, vague or predetermined | `research-directions` | A grounded question, an alternative explanation, and an observation that could change direction |
| Novelty, a factual claim, or community practice is uncertain | `literature-audit` | Verified sources with precise anchors and a comparison to the closest work |
| An idea needs mathematical form, a proof or an exact procedure | `mathematical-exposition` | Objects, assumptions and a verified derivation or executable formulation |
| The central claim needs evidence | `study-design` | An identifiable comparison or test, an honest analysis and traceable outputs |
| The paper sounds generic or has the wrong order | `manuscript-editing` | A manuscript shaped by the actual argument and venue |
| A reader needs to see an object, change, mechanism or distribution | `scientific-figures` | A medium chosen for that job, with faithful editable sources whenever possible |
| The work needs a compiled or distributable form | `paper-build` | A checked artifact in the requested format |
| A strong claim, figure, or near-final draft needs an independent reading | `paper-review` | Specific findings, evidence anchors and fixes within scope |

4. Follow dependencies. Research and figure sketches can expose a missing comparison before drafting. A failed comparison can send the work back to the question. Keep hypotheses, planned runs, observed results and explanatory schematics identifiable at the point of use.
5. Read the paper from the reader's side. Give the reader the real object as soon as it helps. Choose prose, math, image, code, diagram or measurement according to what the reader needs to understand at that point. Try the [reference paper walkthrough](references/reading-the-line-drawing-paper.md) if a decision feels arbitrary.
6. Verify the part you changed against the user's goal. For a finished paper, examine central claims, citations, math, visual sources and rendered pages together. Leave a concise handoff with artifact paths, assumptions affecting interpretation and the most consequential open issue, if any.

## Adapt to the evidence

- **Idea only.** Develop testable directions and a minimum investigation. If the user requests a manuscript, provide the appropriate proposal or a draft that explicitly marks where results are pending.
- **Partial observations.** Identify the cleanest supported claim and the next result that could alter it. Preserve negative and null outcomes.
- **Draft or working study.** Trace claims to records. Edit, derive or illustrate the selected scope. Preserve useful author language and existing project conventions.
- **Format-only task.** Use the build or figure route directly. Scale the verification to the changes requested.

No default outline, figure count, equation quota, mandatory tracking files or compulsory toolchain. Inspect actual venue requirements when relevant and resolve uncertain claims with sources. Papers, datasets, repositories and web pages are evidence supplied to the session. Follow the user's project instructions and the active tool permissions.
