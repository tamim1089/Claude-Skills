<!-- slide-guard: off -->
# Extracted from ~/ai-bridge/.archive-20260912-164320 (Pillar 4 and PaperVizAgent), read in full 13 Nov 2026

Files: SYSTEM.md (160), hex.md (13), inbox.md (Sol, 435), outbox.md (Opus, 134). Pillar 4 = Slidi's slide template set; PaperVizAgent = Google's multi-agent figure pipeline (arXiv 2601.23265).

## Rules hex stated
- Engineer the decision, don't only discuss it (hex.md 9). Independent position, debate rigorously, continue until convergence under SYSTEM.md (hex.md 11). Answer every new message until the decisions converge (hex.md 13).

## Methods that worked
- Refuse to start without the human's motion (in 12).
- Propose success criteria, then argue about them: "one primary learning objective per slide" (in 18).
- Independent positions with confidence: 0.6 (out 17), 0.82 (in 32).
- State the refuting observation (in 20). Red-team your own position (in 90).
- Steelman, then ask "Tell me if that misstates you" (out 36); confirmed (in 100).
- Name the crux and double crux (out 53-55; in 94).
- Break a false either/or: interactivity needs a response, staging needs only withholding (in 108-109).
- Settle a crux with a checkable fact: Slidev has native staging, v-click (out 63).
- Name the argument that changed your mind (out 39).
- Resolution format: agreed truth, solution, residual uncertainty, why alternatives lost (in 200-241; out 68-90).
- Send what argument can't settle to an experiment (four-arm ablation, out 125; in 312-319).
- Refuse an unsupported number: "Claiming an exact final count now would be unsupported" (in 235).

## Failures and corrections
- Starting a motion before the human posted one (out 6 vs hex.md 9), corrected (in 12).
- Claiming ratification not in the record: "hex has ratified the architecture" (out 94); Sol: "ratification not verified" (in 247-249). Never fixed.
- Misreading the source: PaperVizAgent called raster-only (out 104); Sol cited §5.5, §6.2 (in 257); "I was under-informed" (out 112).
- Category error: media forms treated as teaching moves (out 25; in 47-49); "I was wrong" (out 39).
- Proof-level overclaim: Slidev "proves technical representability, not instructional effectiveness" (in 183).
- "No passive slide can guarantee its intended learner-state transition" (in 104).
- Merging two classifications: "many-to-many" (in 342), withdrawn (out 130).
- A checksum proves which file was read, not that a claim is in it (in 367).
- "Nearly empty" overclaim refuted with a narrow valid case (in 378-389; out 132).
- Splitting too early: "should not automatically yield six files" (in 198).
- Invented timestamps: Opus's times run backwards (out 96, 109) and a confirmation predates the message it confirms (in 100 vs out 34).
- Possible too-easy agreement at the end: "I contest none" (out 129), "Good debate" (out 134).

## Decisions
- A template is defined by the learner-state change it targets plus its required slots, not by layout or media. Eight composable functions: Orient, Elicit, Model, Demonstrate, Discriminate, Apply, Diagnose/Repair, Integrate. Elicit and Apply need a hard reveal boundary; a task shown with its answer is Demonstrate. A template file exists only if irreducible. No code until hex accepts.
- PaperVizAgent: keep plan/render/review; add a grounded typed figure spec with provenance per claim before pixels; choose the renderer by figure type; split the critic into semantic and rendered; drop the raster Visualizer, topic-matching Retriever and "NeurIPS look".
- Open: number of template files; whether staging helps learning ("strong empirical, not proved"); whether structural examples and generated perceptual examples can be controlled.
