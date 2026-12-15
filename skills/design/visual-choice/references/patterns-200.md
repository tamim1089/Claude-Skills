# 200 patterns to eliminate

From the user's brief "Design educational engineering visuals from first principles" (2026-11-15). Use it as a diagnostic list: scan the groups that fit the figure, apply the fixes the reader's task calls for. Each line is the failure, then the fix.

## A. Purpose and placement
1. Illustrating a topic, not a lesson. Name one thing the reader should explain or predict.
2. Drawing because the page looks empty. A figure earns space by explanation, evidence, navigation or a briefed expressive job.
3. Diagramming a one-line fact. Write the sentence.
4. Charting exact lookup. Use a table.
5. Right visual too early. Introduce the terms needed to read it first.
6. Right visual too late. Place it beside the first paragraph that depends on it.
7. Taking attention from a question. Give a prediction moment before the reveal when the lesson needs one.
8. Starting from the tool. Choose the representation before Mermaid, matplotlib or code.
9. Drawing the implementation inventory. Include code entities by their part in the explanation.
10. Every figure a reference manual. Scope an explanatory figure to the mechanism taught.
11. An incomplete reference. A real reference figure carries every label, boundary and case needed for lookup.
12. One figure, several unrelated lessons. One primary question; split the rest.
13. Assuming the reader's expertise. Find the prerequisite that decides what needs explaining.
14. Conclusion with no route to it. Show the steps or evidence the reader can rebuild it from.
15. Recognition taken for understanding. Ask why, a new case, or where a fix changes behaviour.
16. Decorative metaphor as mechanism. Use a depiction whose parts map to the engineering idea.
17. Caption jumps to read a mark. Put local guidance at the feature; the caption gives context.
18. A tangent at equal scale. Subordinate it, move it, or drop it.
19. Lecture figure in print (or the reverse). Set density for reading time and zoom.
20. Treating every visual as instructional. Evidence, identification, atmosphere and navigation are separate jobs.

## B. Cognition and engineering reasoning
21. Novices must run the whole algorithm in their head. Draw the state changes they must track.
22. Abstractions before any concrete case. Start with one object, input or event to follow.
23. Example with no rule. Name what transfers beyond the numbers.
24. Rule with no boundary case. Pick an input at, below or above the threshold.
25. Labels with no reading order. Arrange first, next, last.
26. Familiar term taken as a model. Define the term by its role in the pictured event.
27. Split attention. Put words, equations and marks that must combine next to each other.
28. Matching repeated items from memory. Carry identity by position, label, shape or a trace.
29. A missing intermediate state. Show the state that changes the conclusion.
30. Worked steps forever. Fade guidance as the reader gains skill.
31. Novice walkthrough reused for expert lookup. Reset density for the reader.
32. Continuous event as arbitrary snapshots. Pick frames at meaningful changes, or show motion.
33. Animating states that need side-by-side inspection. Persistent frames or step controls.
34. Every cue at the same strength. Signal the feature needed now.
35. Fascinating irrelevant detail. Keep detail that reduces uncertainty.
36. Success path as the only path. Show the condition, the other outcome, the exception.
37. Diagnosis from outcome alone. Tie the symptom to a state, transition or operation.
38. A snapshot implying history. Show the transition or say what the observation establishes.
39. Example, model and measurement blended. Say which is which where it matters.
40. A figure the learner can only paraphrase. Test with a new input, limit, route or counterfactual.

## C. Choosing the form
41. Nodes and arrows for everything. Use part-whole, spatial, quantitative, temporal or pictorial forms.
42. Location as a table of names. Show geography when position is the information.
43. Geography to rank regions. Use aligned values.
44. Process diagram for a fixed structure. Draw layers, boundaries, containment.
45. Architecture diagram for one execution. Trace one request through named participants.
46. Sequence diagram for all possible behaviour. Use a state model or decision tree.
47. Timeline implying cause. Mark cause separately, with evidence.
48. Network hairball for pairwise lookup. Use a matrix.
49. Flat list for nested relations. Containment, indentation or a tree.
50. Exterior when the interior matters. Cutaway, section, layered view.
51. Exploded parts with no joins. Keep orientation, interfaces, order.
52. Render in place of fabrication data. Dimensioned views and tolerances.
53. Schematic presented as literal. Flag distortions of scale or spacing.
54. Interface drawn from memory. Capture the real state and version.
55. Photo when the mechanism is invisible. Pair it with a callout, section or diagram.
56. Invented scene documenting a real one. Use verified material; label reconstructions.
57. Collage where differences need alignment. Matched views, common baselines, small multiples.
58. Quantities as arbitrary object sizes. Countable repeated marks or a calibrated scale.
59. Interaction as decoration. Use it when changing an input advances learning.
60. One panel where the comparison needs two. Overview and detail, concrete and abstract, before and after.

## D. Scientific and engineering semantics
61. Invariant, check and precondition treated as one thing. Name each and show what it constrains.
62. Every theoretical value called reachable. Show how the system reaches it under stated inputs and stop conditions.
63. State index confused with storage index. Separate the counter before and after from the address written.
64. Colouring the bad final state, hiding the first bad operation. Put the signal on the transition or write that causes it.
65. Before and after without the changed bytes. Mark the same cell in both, with old and new contents.
66. Memory adjacency from a cartoon. Verify layout on the measured build or label the view schematic.
67. A reproducible crash as a universal outcome. State language, implementation, input, conditions.
68. Acceptance by the program confused with one check passing. Say which check passes and where the consequence lands.
69. An input field shown, the ignored field hidden. Separate what the check reads from what it ignores.
70. Equal outputs without the equivalence behind them. Show the shared hash, mask or result.
71. Direction by habit. Arrows follow the real flow or dependency.
72. One arrow style for unrelated relations. Label verbs or use clear conventions.
73. Hidden loop bounds and stop conditions. Show what permits the next step and what ends it.
74. Special case with no baseline. Pair it with an ordinary case under the same conditions.
75. More than one variable changed across a comparison. Hold the rest fixed.
76. Model output shown as observation. Mark computed, measured, expected, hypothetical.
77. Source comments as proof. Check the executable logic and the run output.
78. Causal label on a correlation. Show the association; qualify the claim.
79. Bases, units and notation mixed casually. Mark decimal, hex, offsets, units at the mark.
80. Invented numbers to finish the composition. Reuse verified values or label a placeholder.

## E. Typography as a system
81. Renderer default typeface. Use the book's fonts in set roles.
82. Matching a font name, missing its behaviour. Check weight, x-height, numerals at final size.
83. Guessing fonts from a raster. Use source or metadata; document approximations.
84. All roles one size. Separate figure headings, labels, code, annotations, captions.
85. Emphasis by enlarging everything. Few roles get weight.
86. Scaling a whole figure to fit. Reflow at target width; reset type, strokes, gaps.
87. Small text to save a crowded layout. Change the layout, crop, or split.
88. Monospace for all technical writing. Only code, addresses, literal tokens.
89. Program syntax set as prose. Keep identifiers, operators, indices exact.
90. Inconsistent maths notation. Follow the book's conventions.
91. Proportional figures for aligned numbers. Tabular numerals or decimal alignment.
92. Look-alike Unicode changing meaning. Minus in prose maths, ASCII hyphen-minus in code.
93. Font substitution changing the design. Embed fonts; check glyph coverage.
94. One optical size for titles and fine type. Use optical sizes where the face has them.
95. Bold, blue and a box on every item. A small set of emphasis roles.
96. Labels left to arbitrary wraps. Break by phrase; keep value and unit together.
97. Centering by default. Align for the task, especially repeated rows.
98. Grid alignment without optical correction. Correct for how glyphs look.
99. Captions like footnotes. Readable caption role, measure and leading.
100. Approving type up close. Read the export at normal distance and size.

## F. Layout, art direction, identity
101. Each figure its own identity. Share type, spacing, colour, caption rules.
102. Every figure identical. Keep roles; let the subject set the composition.
103. Renderer output dropped in untouched. Align to the measure and page rhythm.
104. A slab behind every visual. A background only when it groups.
105. Panels as interchangeable cards. Width and position serve the reading task.
106. Equal area for unequal ideas. Enlarge the feature the lesson turns on; shrink setup.
107. Diagram centred in a big empty rectangle. Empty space needs a job.
108. Uniform spacing. Tight local groups, wider breaks between levels.
109. Caption connection left to chance. Caption adjacent, stable alignment.
110. Wide composition forced narrow. Recompose for the width.
111. Ornamental dividers everywhere. Alignment and space first.
112. Long text dictating column widths. Size columns by role; edit labels.
113. A claim in an unconnected corner. Put it where the marks support it.
114. Centred geometry taken for balance. Weigh type, lines, shapes, dark areas.
115. Arbitrary viewing angle. Pick the view that shows scale, motion, clearance.
116. Removing all observation to look minimal. Keep the identifying feature.
117. Stock illustration as mood. Imagery from the setting or editorial intent.
118. Copying a reference's surface. Take its compositional decision.
119. Print, web and dashboard looks mixed by accident. The publication sets the vocabulary.
120. Judging panels in isolation. Proof the spread and the whole figure set.

## G. Marks, colour, construction
121. Every idea a rounded rectangle. Shape only for a real class, boundary, state, material.
122. A box round every label. Containers only where grouping or selection warrants.
123. Arrows for plain alignment. A row, column, brace or proximity does it.
124. Crossings through the main path. Reroute, reorder, simplify.
125. Arrowheads touching text or objects ambiguously. Clear attachment and room for direction.
126. Unused space between related elements. Tighten; give the freed space to the key comparison.
127. One stroke weight. Roles for structure, active flow, annotation, reference.
128. Rules dominating the subject. Cut scaffolding until the evidence is strongest.
129. Colouring every category. Only those the task needs.
130. The accent with several meanings. Assign colour roles.
131. Hue alone carrying a vital distinction. Add label, symbol, stroke or position.
132. Saturation as importance everywhere. Strongest contrast for the primary task only.
133. Grey and highlights with low contrast. Check small type on the real background.
134. Greyscale as an afterthought. Proof monochrome when it is part of the medium.
135. Heavy ink fills for membership. Thin bands, light marks, aligned intervals.
136. Coordinates repeated in every cell. One shared header.
137. A large empty frame round a small active region. Crop, keep orientation.
138. Symmetry fixing a wrong reading order. Order by meaning, then tidy.
139. Default gradients, shadows, rounded shapes. Effects only for material, layering, motion, mood.
140. Outcome highlighted, cause unmarked. Carry the same signal through the causal evidence.

## H. Quantitative graphics
141. Plotting available columns before choosing the comparison. Metric, view and scale from the question.
142. A series looks like zero because another dominates the scale. Label values or add a detail view.
143. An exact total shown by shading a curve. Discrete bars, steps or a counting construction for sums of events.
144. Per-insert values plotted while claiming totals. Label the quantity; add a cumulative view if growth is the point.
145. Theory plotted as measurement. Distinguish measured, predicted, fitted, guide.
146. Connected discrete observations implying interpolation. Points or steps.
147. Magnitude bars from an arbitrary baseline. Zero, or another encoding.
148. Software-default axis limits. Set limits, ticks and label space deliberately.
149. Log scale unexplained. Label it; handle zeros.
150. Panels with mismatched scales compared. Common scales or a prominent note.
151. Category positions suggesting numeric distance. Categorical axis or true spacing.
152. 3D perspective for large differences. Position or length.
153. Missing denominators. State exposure, sample size, population.
154. Zero, missing and below-detection as one mark. Keep them distinct.
155. An average with no window or weighting. State the interval or calculation.
156. One axis for different measures. Separate aligned panels or labelled reference lines.
157. All ticks equally loud. Meaningful ticks, quiet grid.
158. Method dumped in axis labels. Quantity and unit on the axis; method in the caption.
159. The two main series in a distant legend. Label at the data.
160. Precision the evidence cannot support. Match precision; show uncertainty.

## I. Media, assets, accessibility
161. Image generation for exact axes, interfaces, wiring, glyphs. Captures, plots, precise tools.
162. An asset chosen by resemblance. Verify subject, provenance, version.
163. Tracing a visual without checking reuse terms. Check rights and credit.
164. A crop that removes context changing the conclusion. Keep or disclose it.
165. A full desktop screenshot to point at one control. Crop with orientation cues.
166. Low-resolution raster labels. Text or vector; proof at final size.
167. Texture interfering with reading. Control contrast and frequency near text.
168. Essential facts only on hover. Give touch, keyboard and print routes.
169. A legend only by colour. Pair colour with label, mark, position.
170. Alt text listing marks. Say the purpose and the relationship.
171. A complex figure in one alt sentence. Add a long description or data.
172. A decorative image described as content. Use the decorative convention.
173. Phone view as a shrunken desktop. Reflow; give a detail view.
174. Prose or code embedded in images. Live text unless the rendering is the subject.
175. Animation at an uncontrollable pace. Replay, pause, frame sequence.
176. Colour assumed to survive export. Inspect the PDF, print proof or device.
177. Localising by swapping strings. Recheck glyphs, units, widths, direction.
178. Unlabelled unfamiliar icons. Write the action or state.
179. Unmaintainable source files. Editable text, groups, data, reproducible build.
180. Variants with conflicting claims. Same meaning in print, slide, mobile, interactive.

## J. Review, verification, redesign
181. Auditing the source code only. Inspect what rendered.
182. Passing a figure because nothing overlaps. Check comprehension, hierarchy, rhythm, page fit.
183. Testing at a convenient zoom. Review in final placement at reading distance.
184. A caption repairing an unclear figure. Redraw the relationship; caption adds context.
185. Asking only "does it look professional?". Ask a reader to make the inference.
186. Labels as a substitute for comparison. Alignment, size, grouping, sequence.
187. Colour rescuing a weak composition. Check the main sequence in greyscale.
188. Unproofed line starts, endpoints, directions. Trace every consequential transition against the source.
189. Unproofed plotted values. Recompute pivotal examples, totals, endpoints, denominators.
190. Missed off-by-one, unit or threshold errors. Spot-check first, boundary and last cases.
191. Fake precision in a schematic. Say what is to scale and what is abstracted.
192. Revision "done" after recolouring. Fix form, hierarchy, structure.
193. A template kept because it is reusable. Reuse styles; judge each composition.
194. Captions, labels and text with competing terms. Harmonise against the source.
195. Original evidence lost in cleanup. Keep a traceable source.
196. Reporting a review that was not done. State what was checked.
197. Silent changes to book typography. Record and justify deviations.
198. Stopping at the first plausible output. Iterate on the render until problems are fixed or documented.
199. A rule sheet in place of the visual. Apply the rules and export the result.
200. No transfer check. Can the learner apply the reasoning to a new case?
