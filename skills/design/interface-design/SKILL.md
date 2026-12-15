---
name: interface-design
description: Design and critique user interfaces, visual systems, and interaction flows with research-backed rules. Use whenever building, reviewing, or redesigning any UI, website, app, dashboard, component, design system, or data visualisation, whenever choosing typography, colour, spacing, motion, or layout, whenever a design looks templated, generic, cheap, or AI-generated, and whenever accessibility, readability, contrast, or usability comes up. Use it even when not named, since almost any visual or interaction decision is covered here.
---
<!-- lint-ignore-file -->

# Interface design

1,268 rules across 48 chapters, each chapter carrying the cognitive reason the
rules under it exist.

It was aimed at a round thousand and came in at 1,268, which is the honest
number rather than the tidy one. Rules are numbered continuously so they can be
cited: "rule 412" is unambiguous.

## How to read this

**The principle explains, the rules apply.** Every chapter opens with why the
human visual and cognitive system behaves the way it does. The numbered rules
under it are terse on purpose, because a rule you can hold in your head while
working is worth more than a paragraph you have to re-read. When a rule seems
wrong for your case, go up to the principle and check whether the reason still
holds. It often does not, and then the rule does not either.

**Rules are ordered by leverage inside each chapter, not by importance
overall.** A rule near the top of a chapter changes more pixels than one near
the bottom.

**Nothing here is a law.** Design research is mostly small-sample, mostly
WEIRD-sample, mostly on desktop, and mostly a decade or more old. Where a
finding is genuinely measured, the number and the source are given. Where a
rule is craft consensus rather than evidence, it says so. Treat the
distinction as load-bearing, because a lot of published UX advice launders
one person's taste into "studies show".

**Constraints beat rules.** A rule tells you what usually works. A constraint
tells you what your particular product cannot do. When they conflict, the
constraint wins and you write down why.

### Contents

1. Part I, Foundations. The cognitive machinery every later rule appeals to.
2. Part II, Type. Including the full all-caps case, which is more interesting
  than either side of the usual argument.
3. Part III, Colour. Including why the contrast standard everyone cites is
  known to be wrong, and what to do about it.
4. Part IV, Space, grid, and form. Including scaling, which is where most
  amateur interfaces break.
5. Part V, Components. The patterns, one chapter each.
6. Part VI, Motion.
7. Part VII, Accessibility.
8. Part VIII, Data visualisation.
9. Part IX, Systems, process, and escaping the generated look.

---

# Part I. Foundations

## 1. What you are actually designing for

An interface is not seen. It is reconstructed. Light hits a retina with a
high-acuity centre about the width of your thumbnail at arm's length and a
periphery that is nearly blind to detail but exquisitely sensitive to motion
and luminance change. Roughly three times a second the eye jumps, and during
each jump vision is suppressed entirely. What arrives in consciousness is a
stitched, predicted, heavily edited model, assembled from a handful of
fixations and a great deal of guessing.

Every rule in this document is downstream of that. Hierarchy works because the
periphery can only resolve size and contrast, so those are the only channels
that can guide a saccade. Consistency works because prediction is cheaper than
perception. Motion is dangerous because the periphery cannot ignore it.
Contrast requirements exist because the reconstruction fails first at low
luminance differences. If you remember one thing from this chapter, make it
this: you are not showing a person a screen, you are supplying evidence to a
prediction engine, and good design makes the prediction cheap and correct.

10. Design for the fovea plus periphery split: detail where the eye lands, size and contrast everywhere else.
11. Assume the first fixation lands near the optical centre or the largest high-contrast element, not the top-left.
12. Anything that must be noticed without being looked for has to differ in size, luminance, or motion, since the periphery resolves nothing else.
13. Never encode a critical distinction only in hue, saturation, or fine shape.
14. Treat every screen as scanned before it is read, and design the scan path first.
15. Give the eye a single obvious entry point, because a screen with three equal candidates gets read in a random order.
16. Expect people to see what they expect to see, and make the unexpected physically louder than the expected.
17. Change blindness is real: a change that happens off-fixation or across a transition is often not seen at all, so announce important changes.
18. Design for the moving reader, not the studying reader, because most sessions are short and interrupted.
19. Assume roughly forty percent of mobile sessions are under fifteen seconds and design the glanceable layer for them.
20. Never rely on a person noticing something in the periphery that does not move or change luminance.
21. Put the thing the user came for above everything you want them to see.
22. Assume the screen is being read in bright sun, on a cracked panel, at an angle, one-handed, at 3am.
23. Test at fifty percent brightness before claiming a colour choice works.
24. Squint at every screen you design: what survives the squint is your real hierarchy.
25. Blur the screen to about 8px and check the layout still communicates its structure.
26. Grayscale every design once and see whether it still works, because that is the colour-blind and the low-light case at once.
27. Never assume the user has seen the previous screen, since deep links, back buttons, and refreshes break every assumed sequence.
28. Assume interruption at every step and make every state resumable.
29. Design the second visit, not the first, because the first visit happens once and the second happens forever.

## 2. Gestalt: how the eye groups before you have a say

Wertheimer, Köhler, and Koffka established in the 1920s that grouping happens
pre-attentively, below the level where you can choose. By the time a person is
consciously deciding what to look at, the visual system has already partitioned
the screen into objects. You do not get to overrule this with a label or a
heading. You can only work with it.

This is why spacing is the most powerful tool in interface design and the most
commonly wasted. Proximity dominates almost every other grouping cue, so
whitespace decides what belongs to what, regardless of what your markup says.
Every misgrouped interface is a proximity failure first, and adding a border to
fix it is treating the symptom.

30. Proximity beats every other grouping cue: space decides relationships before colour, border, or label.
31. Put more space between groups than within them, and check the ratio is at least 2:1.
32. A label belongs closer to its field than to the field above it, and this single fix repairs most broken forms.
33. Never use a border to fix a grouping problem that spacing caused.
34. Similarity groups: same size, colour, or shape reads as same kind, whether or not you meant it.
35. If two things look alike they will be treated alike, so make different things look different.
36. Common region: a shared background or container groups more strongly than proximity, which is why cards are overused.
37. Use a container only when the grouping is real and permanent, since a card promises the contents belong together.
38. Continuity: the eye follows the smoothest path, so aligned elements read as a sequence.
39. Break alignment deliberately to break a sequence, never accidentally.
40. Closure: people complete implied shapes, so an implied grid works as well as a drawn one and is quieter.
41. Common fate: things that move together are one thing, which is why staggered animation fragments a group.
42. Figure and ground must be unambiguous, or the eye will flip between readings and tire.
43. Smaller, enclosed, convex, and higher-contrast regions read as figure. Use that to promote, invert it to demote.
44. Symmetry reads as stable and finished, asymmetry as dynamic and unresolved: pick on purpose.
45. Prägnanz: the simplest available interpretation wins, so ambiguity resolves against you by default.
46. Uniform connectedness, an actual line or bar joining elements, overrides proximity and similarity when you truly need it.
47. Never fight a grouping cue with a label, because the grouping already happened.
48. Count the number of visual groups on a screen. If it exceeds about five, the layout has no structure.
49. Use whitespace as a component with a name and a token, not as leftover.
50. Increase spacing around anything important before increasing its size.
51. Remove a border, a rule, or a shadow before adding one, and see whether anything was lost.
52. Do not nest more than three levels of visual container, since each nesting costs a grouping judgement.
53. Alignment to a shared edge is the cheapest way to say "these belong together".
54. Give every element exactly one grouping story, and delete cues that tell a second one.
55. When two grouping cues conflict, remove one rather than strengthening the other.
56. The eye reads enclosure as protection, so a boxed element reads as separate, guarded, or special.
57. A grid is a promise of relationship: things in the same column are read as comparable.
58. Group by task, not by data type, since users arrive with a goal and not with a schema.
59. Whitespace is not wasted space, but empty space with no grouping job is.

## 3. Attention, working memory, and load

Working memory is the bottleneck. Miller's 1956 paper is universally cited for
"seven plus or minus two", and it is universally misquoted: Miller was writing
about the number of *chunks* in immediate recall of unstructured lists, not the
number of menu items a person can handle. Cowan's later work puts the true
capacity closer to four chunks for material that cannot be rehearsed. Either
way the practical consequence is the same and it is severe. Anything a person
has to hold in their head while doing something else is expensive, and an
interface that shows the information costs nothing to hold.

Sweller's Cognitive Load Theory splits the cost three ways: intrinsic load,
which is the difficulty of the task itself, extraneous load, which is the
difficulty your interface adds, and germane load, which is the effort that
builds understanding. Your entire job on the load axis is to drive extraneous
load toward zero, because it is the only one of the three you fully control and
every unit of it is stolen from the other two.

60. Recognition beats recall: show the options rather than requiring the user to remember them.
61. Never require a person to carry information from one screen to the next, since the screen can carry it.
62. Show the value the user just entered wherever it is next needed.
63. Chunk long strings: phone numbers, card numbers, and codes in groups of three to five.
64. Assume roughly four chunks of usable working memory under real conditions, not seven.
65. Reduce the number of simultaneous decisions before reducing the number of screens.
66. Never make a person compare two things that cannot be seen at the same time.
67. Put the comparison on one screen or the comparison will not happen.
68. Progressive disclosure: show the common path, keep the rest one click away, never two.
69. Defaults are the strongest design tool you have, because most people never change them.
70. Choose defaults for the majority case and make changing them cheap and reversible.
71. A field with a good default is not a decision, and a field without one always is.
72. Every optional field is a decision you are charging the user for.
73. Remove a question before shortening it.
74. Split long forms by meaning, not by length, so each step is one mental context.
75. Never reset scroll position, focus, or entered data on an error.
76. Autosave anything that took more than about ten seconds to produce.
77. Show progress through multi-step flows, because unknown length is itself a load.
78. Do not use a modal for anything that requires information from the page behind it.
79. Preserve context across navigation: where I was, what I filtered, what I selected.
80. Label with the user's word, not the system's, since translation is load.
81. Never make the user do arithmetic the system can do.
82. Never make the user convert units, formats, or timezones.
83. Show the computed consequence of a choice next to the choice.
84. Put the help where the confusion is, not in a help centre.
85. Write for scanning: front-load the noun that identifies the item.
86. One primary action per screen, since two primaries is a decision you failed to make.
87. Group settings by when they are changed together, not by which subsystem owns them.
88. Prefer showing state over describing state.
89. Kill any interface element that requires a legend to interpret, unless the legend is always visible.

## 4. Decision and action: the movement laws

Two quantitative laws govern the mechanics of using a pointer. Fitts's law,
from 1954, says the time to hit a target is a function of how far away it is
and how big it is, specifically the log of distance over width. Hick's law,
from 1952, says decision time grows with the log of the number of alternatives.
Both are genuinely predictive, and both are routinely over-applied.

The important corollaries are the counter-intuitive ones. Because distance is
measured from the current pointer position, the edge of the screen is
effectively infinitely deep, which is why macOS's menu bar and Windows's corner
targets are fast. Because Hick's law is logarithmic rather than linear, one
menu of sixteen well-labelled items usually beats four menus of four, which is
the opposite of what "reduce choice" advice implies. And because Hick's law
assumes the person must consider every option, it stops applying the moment
options are grouped, sorted, or scannable, which is most of the time.

90. Make targets bigger before you make them closer, since width is the cheaper term.
91. Put frequent actions near where the pointer already is, not near where the layout wants them.
92. Screen edges and corners are effectively infinite targets, so use them for high-frequency actions.
93. Never put a destructive action adjacent to a frequent one.
94. Separate destructive actions by distance, not by a confirmation dialog.
95. Extend hit areas beyond the visible element, so the tap target and the drawn shape are different rectangles.
96. A 24×24 CSS pixel target is the WCAG 2.2 AA minimum, and 44×44 is the AAA and the sane default.
97. Give adjacent small targets enough spacing that a miss lands on nothing, not on the neighbour.
98. Do not shrink a target on hover, since it moves the goalposts mid-gesture.
99. Make the whole row or card clickable when the whole row is the object.
100. Give menus a diagonal-tolerant hover path, or submenus will close as the pointer travels.
101. One menu of sixteen labelled items usually beats four menus of four, because Hick is logarithmic.
102. Hick's law stops applying when options are grouped, sorted, or scanned, which is most real interfaces.
103. Group options into named categories, which converts a long list into a short list of chunks.
104. Order options by frequency, then by convention, never by internal ID.
105. Do not offer a choice the system can make correctly.
106. Kill any option whose two branches lead to the same place.
107. Sort destructive and constructive options into visually different classes.
108. Put the most likely option first in a list, and last in a set of buttons read right to left.
109. Never reorder a menu dynamically based on usage, since it destroys spatial memory.
110. Spatial memory is faster than reading, so keep things where they were.
111. Confirm with an undo, not with a dialog, wherever the action is reversible.
112. Reserve confirmation dialogs for the genuinely irreversible, or they will be dismissed reflexively.
113. Make the reversible path obvious and the irreversible path deliberate.
114. Design for the thumb on mobile: the bottom third of the screen is the comfortable zone, the top corners are not.

## 5. Time, latency, and flow

Response time is a design material. Miller established the perceptual
thresholds in 1968 and Nielsen popularised the three that matter: about 0.1
second is the limit for something to feel like direct manipulation, about 1
second is the limit for a person's train of thought to survive uninterrupted,
and about 10 seconds is the limit of held attention. Below 0.1s a click and its
result feel like one event. Above 1s they feel like a request and a reply.

Doherty and Thadani's 1982 IBM paper pushed harder, arguing that system
response under 400ms produced a step change in productivity, because below that
threshold neither party waits for the other and the interaction becomes
continuous. The number worth internalising is that perceived speed is mostly
about *acknowledgement latency*, not completion latency. A button that
responds in 50ms and finishes in 3 seconds feels fast. A button that responds
in 800ms and finishes in 900ms feels broken.

115. Acknowledge every input within 100ms, whatever the operation actually costs.
116. Target under 400ms for anything the user does repeatedly, per Doherty.
117. Under 100ms feels instantaneous, so no spinner is needed or wanted.
118. Between 100ms and 1s, show a state change but not a spinner.
119. Between 1s and 10s, show determinate progress if you can compute it.
120. Over 10s, let the user leave and notify them, since attention is gone.
121. Never show a spinner for under about 300ms, because the flash is worse than the wait.
122. Delay showing any loading indicator by roughly 200 to 400ms, so fast responses never flash one.
123. Once a loading indicator appears, keep it up for a minimum duration to avoid a flicker.
124. Prefer skeletons to spinners when the shape of the result is known.
125. Prefer a spinner to a skeleton when the shape is unknown, since a wrong skeleton is a lie.
126. Use optimistic updates for actions that almost always succeed, and design the rollback carefully.
127. Never use an optimistic update for anything involving money, deletion, or another person.
128. Show the first useful thing before the last thing, and stream the rest.
129. Preserve layout across loading states, since a shifting layout costs more than a slow one.
130. Never let content reflow after the user has started reading or reaching.
131. Reserve space for images, ads, and late-loading elements before they arrive.
132. Preload the next likely destination on hover or on intent, not on click.
133. Debounce input-driven queries at around 150 to 300ms, and cancel in-flight requests.
134. Make the search feel instant by showing local results while remote ones load.
135. Progress bars make waits feel shorter even when inaccurate, but a stalled bar is worse than none.
136. Never let a progress bar go backwards, and never let it sit at 99 percent.
137. Break a long wait into labelled phases, because a named phase feels like progress.
138. Occupied time feels shorter than unoccupied time, so give the wait content, not decoration.
139. Uncertain waits feel longer than known waits, so give an estimate even a rough one.
140. A wait that is explained is tolerated far longer than one that is not.
141. Do not add artificial delay to make work feel valuable unless you have measured that it helps.
142. Measure the interaction latency your users experience, not your local machine's.
143. Budget performance as a design constraint with a number, not as an engineering aspiration.
144. Treat Interaction to Next Paint as a design metric, since it measures the acknowledgement latency above.

## 6. Emotion, trust, and the aesthetic-usability effect

Kurosu and Kashimura at Hitachi found in 1995 that users' ratings of an ATM
interface's *ease of use* correlated more strongly with its perceived
attractiveness than with its actual usability. Tractinsky replicated it in
Israel in 1997 expecting the effect to vanish under a different culture, and
found it stronger. The finding is one of the most robust in the field and one
of the most abused.

What it actually says is that beauty buys tolerance. Attractive interfaces are
perceived as easier, are forgiven more failures, and are used for longer before
abandonment. What it does not say is that beauty substitutes for usability.
The effect masks small problems and inflates satisfaction scores, which means a
beautiful interface will test *better* than it works, and you will find real
problems later and at higher cost. Use beauty as a buffer, never as a fix, and
be suspicious of your own usability results on a pretty prototype.

145. Attractive interfaces are rated as more usable, so your beautiful prototype will test better than it works.
146. Beauty buys tolerance for minor friction, not for broken flows.
147. First impressions form in well under a second and anchor everything after, so the first screen carries disproportionate weight.
148. Trust is built by specificity: real numbers, real names, real dates, real photographs.
149. Trust is destroyed by one visible inconsistency faster than it is built by ten consistent screens.
150. Polish the details that are seen most, not the ones that are hardest.
151. The peak-end rule means people remember the most intense moment and the last moment, so design both deliberately.
152. End every flow on a resolved, confirming note rather than on a dead end.
153. Design the failure states as carefully as the success states, since failures are the peaks people remember.
154. Never let an error message blame the user.
155. An interface that admits what it does not know is trusted more than one that guesses confidently.
156. Show the system's state honestly, including when it is degraded.
157. Zeigarnik: unfinished tasks stay in mind, so a visible incomplete step pulls people back.
158. Use progress and completion meters sparingly, because manufactured incompleteness is manipulation.
159. Delight is a bonus applied after correctness, never a substitute for it.
160. One moment of personality per product beats personality on every screen.
161. Never put personality in an error, a legal notice, or anything involving money.
162. Humour ages badly and translates worse, so keep it out of durable UI.
163. Match the emotional register to the stakes: a banking transfer is not a place for confetti.
164. Anthropomorphising the system raises expectations you cannot meet.
165. Consistency with the rest of the world beats internal consistency, since users spend most of their time elsewhere.
166. Jakob's law: people expect your site to work like the other sites they know.
167. Break a convention only when the gain is large and the break is obvious.
168. An unfamiliar pattern must teach itself within one interaction or it will not be learned.
169. Aesthetic risk belongs in the parts that are looked at, not in the parts that are operated.

---

# Part II. Type

## 7. The all-caps case, in full

This deserves its own chapter because almost everything commonly said about it
is wrong, including the part that reaches the right conclusion.

The popular explanation is the word-shape or *bouma* model: lowercase words
have distinctive silhouettes made by ascenders and descenders, capitals turn
every word into the same rectangle, so caps are slower. That model is dead.
Kevin Larson's review for Microsoft's typography group concluded that word
shape is no longer viable and that skilled readers recognise words through
parallel letter recognition, identifying component letters simultaneously and
using context on top. Anyone still citing word silhouettes is citing 1970s
psychology.

The measured effect is nevertheless real. Tinker's mid-century work found
all-capital text read roughly 10 to 20 percent slower, and a 2019 study of
elementary students found lowercase read more than 13 percent faster across
every grade level tested. But the *cause* is exposure, not geometry. Readers
are enormously practised at lowercase and barely practised at caps, and with
training the gap narrows. Caps are not inherently harder. They are unfamiliar,
and unfamiliarity costs the same as difficulty.

And there is a genuine inversion. Arditi and Cho, in *Vision Research* 2007,
found that at small visual sizes and for low-vision readers, capitals were read
*faster*, because the absence of small x-height detail and the larger effective
stroke size survives acuity loss better. The advantage disappears at larger
sizes and for normally-sighted readers. NN/g's glanceable-typography work
reaches the compatible conclusion: for a few words read at a glance, bigger is
better and uppercase can help, while for anything of length there remains a
readability deficit.

So the honest rule is not "never use caps". It is that caps cost fluency and
buy salience and small-size robustness, that the cost scales with length and
the benefit does not, and that in most interfaces the thing people reach for
caps to do, which is to make a small label feel designed, is exactly the case
where the cost is paid for no benefit at all. A tracked-out all-caps eyebrow
above a heading is the single most reliable tell of a templated page, and it is
the first thing to delete.

170. Never set body text, paragraphs, or anything over roughly three words in all caps.
171. Delete the tracked-out all-caps eyebrow label above headings, which is the commonest generated-page tell.
172. Do not use all caps as the default treatment for small labels, table headers, tabs, or buttons.
173. Use sentence case for buttons, labels, menus, and headings, since it is faster and less shouty.
174. Reserve caps for genuine acronyms, and even then consider small caps or a slightly reduced size.
175. If you must use caps, keep it to one or two words and add letter-spacing, since caps are drawn for tighter default fitting.
176. Add roughly 0.05em to 0.1em of tracking to caps, and more at small sizes.
177. Never letter-space lowercase body text to imitate the caps look.
178. Use real small caps from the font, not `font-variant: small-caps` synthesised from full caps, which produces mismatched stroke weights.
179. Prefer small caps to full caps when you want the texture without the shouting.
180. Caps can genuinely help for a very short label at very small size or for low-vision readers, per Arditi and Cho.
181. Do not justify caps with the word-shape argument, which is superseded science.
182. Do not claim caps are "unreadable", since the measured penalty is about 10 to 20 percent and exposure-driven.
183. Caps read as shouting to a large number of users regardless of legibility data, which is a usability fact on its own.
184. Never set an error message, a warning, or a legal notice in caps, since the register is already tense.
185. Never use caps for a long button label, which is where the length penalty and the target-size problem compound.
186. Title Case in headings is the sibling tell: use sentence case unless the brand voice genuinely demands otherwise.
187. Do not mix Title Case and sentence case across a product, since inconsistency is more visible than either choice.
188. Avoid `text-transform: uppercase` on user-generated content, since it destroys acronyms, names, and other scripts.
189. Uppercase transforms break in Turkish, German, and Greek, so never transform text you did not write.
190. Screen readers may spell out short all-caps strings letter by letter, so use CSS transforms rather than typing caps.
191. If the design needs shouting, use size, weight, or colour, all of which cost nothing in fluency.
192. A label that needs caps to feel important is usually a label that should not be there.
193. When you remove the caps and the design collapses, the hierarchy was doing nothing and the caps were doing all of it.
194. Check every caps usage against one question: is this two words or fewer, and is it a label rather than prose.

## 8. Type scale, and the scaling problem

Most bad interface typography is a scaling failure, not a typeface failure.
The classic move is to pick a ratio, usually 1.25 or the golden 1.618, multiply
a base size repeatedly, and ship the results. This produces two failures at
once. At the small end, the steps are so close that h4, h5, and body are within
a pixel or two and no hierarchy is communicated. At the large end, they explode
so far that a display heading is unusable on a phone. A pure geometric scale is
the wrong tool because perception of size is not geometric across the whole
range, and because your content does not have equally-spaced levels of
importance.

The second failure is responsive scaling. Naïvely scaling all type by viewport
width, whether by `vw` units or by a linear `clamp()`, means the ratio between
display and body stays constant. But hierarchy does not need to be as loud on a
phone as on a 27-inch monitor, because the phone's viewing distance is shorter
and the field of view narrower. Good responsive type *compresses the scale* as
the viewport shrinks: the display size drops a lot, the body size drops barely
at all or not at all.

195. Never scale body text below 16px on the web, since that is the browser default and the readable floor.
196. Do not scale body text with the viewport at all in most products, because 16px is 16px on every device.
197. Compress the scale on small screens: shrink the display sizes hard and the body size barely.
198. Use `clamp()` with a considered minimum and maximum, not with a raw `vw` middle term that never stops growing.
199. Never use bare `vw` units for font size, since they break zoom and produce absurd sizes at extremes.
200. Ensure text still reflows and reads at 200 percent zoom, which is a WCAG requirement, not a nicety.
201. Set sizes in `rem` so user font-size preferences are respected.
202. Do not use `px` for font sizes in a product that must respect OS text-size settings.
203. Build a scale of five to seven steps, not twelve, because a step nobody can distinguish is not a step.
204. Ensure adjacent steps differ by enough to be visible: roughly 20 percent minimum at small sizes.
205. Use a larger ratio at the display end and a smaller one at the text end, rather than one ratio throughout.
206. Pick ratios from the content's real hierarchy, then round to values that fit your spacing grid.
207. Round every computed size to a whole pixel or a half pixel, since fractional sizes render inconsistently.
208. Never generate a scale and ship every step: ship only the steps you actually use.
209. Name scale steps semantically (body, caption, title) rather than numerically, so usage is legible.
210. Give each step a fixed line-height paired with it, since size without leading is half a decision.
211. Two type sizes and two weights can carry an entire product, and four sizes is usually enough.
212. Prefer changing weight or colour over changing size for secondary hierarchy.
213. Never create hierarchy with size alone when weight, colour, and spacing are available and cheaper.
214. Do not use more than three weights of one family in a single interface.
215. Set optical sizing on when the family supports it, since a display cut at body size looks spindly.
216. Do not use a display or headline cut for body copy, since the tighter spacing and thinner hairlines are drawn for size.
217. Do not use a text cut at 72px, since the loose spacing and sturdy hairlines look clumsy.
218. Variable fonts let you tune weight per size, so use a slightly heavier weight at small sizes.
219. Increase weight rather than size when text sits on a busy or low-contrast background.
220. Never scale text with a CSS transform, since it blurs rendering and breaks selection.
221. Never rely on browser zoom as your responsive strategy.
222. Check the whole scale on a 320px viewport before shipping, since that is where display sizes break.
223. Check the whole scale at 200 percent zoom on a 1280px viewport, which is the accessibility case.
224. Set a maximum width on text containers so line length does not scale with the window.

## 9. Legibility mechanics

Legibility is the property of the letterforms, readability is the property of
the setting, and most interface problems are readability problems dressed as
font choices. The mechanics that actually matter are letter differentiation,
x-height relative to cap height, stroke contrast, aperture, and spacing.

The failures cluster. Uppercase I, lowercase l, and the digit 1 collapse into
each other in humanist sans faces. Zero and capital O collapse without a slash
or a dot. `rn` reads as `m` at small sizes. Mirrored pairs like b/d and p/q are
distinguished by shape memory alone in geometric sans faces, which is exactly
the pair dyslexic readers report most trouble with. None of this shows up in a
specimen sheet and all of it shows up in a form field with a serial number in
it.

225. Check I, l, and 1 in any face used for codes, IDs, or passwords.
226. Check 0 versus O, and prefer a face with a slashed or dotted zero for data.
227. Check rn against m at your smallest size.
228. Prefer faces with distinct, non-mirrored b, d, p, q for long-form and for dyslexic readers.
229. Prefer higher x-height for small sizes, since it survives acuity loss.
230. Avoid high stroke contrast (thick-thin) at small sizes, since the thins disappear first.
231. Avoid very low aperture (closed counters) at small sizes, since c, e, s, and a fill in.
232. Never set body text below 16px, and never set fine print below 12px.
233. Never use font-weight below 400 for body text, and be careful with 300 anywhere.
234. Thin and light weights fail first on low-quality displays and in bright light.
235. Increase weight rather than size for light text on dark backgrounds, since it optically thins.
236. Reduce weight slightly for light-on-dark display text, since it optically thickens.
237. Do not use `-webkit-font-smoothing: antialiased` reflexively, since it thins text and hurts light-on-dark most.
238. Test every font at the actual rendering stack, since hinting differs across Windows, macOS, and Android.
239. Avoid faux bold and faux italic, which the browser synthesises when the real cut is missing.
240. Load the real weights you use and only the weights you use.
241. Set `font-display: swap` or `optional` so text is never invisible while a font loads.
242. Match the fallback font's metrics with `size-adjust` and the override descriptors, so the swap does not shift layout.
243. Never let a webfont failure make text unreadable, so pick a real fallback stack rather than `sans-serif`.
244. Prefer system font stacks for dense UI, since they are hinted for the platform and cost nothing to load.
245. Do not use a decorative or display face for anything a person must read to operate.
246. Do not use more than two families, and make the two obviously different if you use two.
247. Monospace for code, IDs, hashes, and anything meant to be compared character by character.
248. Do not use monospace for small data labels as a stylistic tic, which is a generated-page tell.
249. Use tabular figures for any column of numbers so digits align vertically.
250. Use proportional figures in running prose, since tabular figures look gappy in text.
251. Use old-style figures only in text-heavy editorial contexts, never in tables.
252. Turn on ligatures for text, off for code, since `fi` in an identifier is a bug.
253. Disable ligatures in inputs where the user may be checking characters.
254. Never letterspace a script that does not support it, including Arabic, which breaks joining.
255. Never apply `text-transform` to Arabic, Hebrew, or CJK, where case does not exist.
256. Reserve italic for genuine emphasis and citation, since faux italic on a sans is ugly and synthetic italic worse.
257. Underline links in body text, since colour alone fails for colour-blind readers and is a WCAG issue.
258. Do not underline anything that is not a link.
259. Use `text-underline-offset` and `text-decoration-thickness` so underlines clear descenders.

## 10. Setting text: measure, leading, rhythm

Line length, or measure, is the variable that most changes reading comfort and
the one most often left to the container. Bringhurst's guidance is 45 to 75
characters for single-column text, with 66 as the classic ideal. Too long and
the return sweep fails, because the eye loses which line it came from. Too
short and the sweep happens so often that rhythm never establishes.

Leading interacts with measure and with x-height, which is why a single
line-height number applied to every size is always wrong. Longer measures need
more leading to support the return sweep. Larger sizes need proportionally
less, because the ratio that reads as comfortable at 16px reads as loose at
48px. This is the single most common typographic error in interfaces built from
a token system: one `--line-height` for everything.

260. Keep measure between 45 and 75 characters for body text, and near 66 if you can.
261. Use `max-width` in `ch` units, since that is the measure directly.
262. Keep measure between about 35 and 50 characters in a narrow column or sidebar.
263. Never let a paragraph run the full width of a wide screen.
264. Increase leading as measure increases, since the return sweep needs help.
265. Use roughly 1.5 line-height for body text, which is also the WCAG AAA guidance.
266. Use roughly 1.1 to 1.25 for display sizes, since large text needs proportionally less.
267. Never apply one line-height across the whole scale.
268. Give serif body text slightly more leading than sans at the same size.
269. Set paragraph spacing to at least 1.5 times the line-height, or the paragraphs will not separate.
270. Space between paragraphs OR indent the first line, never both.
271. Do not indent the first paragraph after a heading.
272. Set space above a heading larger than space below it, so the heading binds to what follows.
273. Never leave a heading orphaned at the bottom of a column or screen.
274. Avoid widows and orphans in display text with `text-wrap: balance` on headings.
275. Use `text-wrap: pretty` for body copy where supported, which fixes the last-line orphan.
276. Never justify text on the web without hyphenation, since the rivers are worse than the ragged edge.
277. Prefer left-aligned ragged-right for almost all interface text.
278. Never centre more than about three lines of text.
279. Never centre body copy, lists, or form labels.
280. Centred text has no consistent left edge, so the eye must re-find the start of every line.
281. Right-align numbers in tables, left-align text, and never centre either.
282. Set `hanging-punctuation` where supported so quotes do not break the left edge.
283. Use real typographic quotes and apostrophes in prose, and straight quotes in code.
284. Use an en dash for ranges, a proper minus sign for negatives, and a hyphen for hyphens.
285. Use non-breaking spaces between a number and its unit, and inside names that must not break.
286. Prevent line breaks inside short critical strings with `white-space: nowrap` plus an overflow plan.
287. Set `hyphens: auto` with a language attribute for narrow columns, and off for wide ones.
288. Always set the `lang` attribute, since hyphenation, quotes, and speech synthesis all depend on it.
289. Use `overflow-wrap: anywhere` on user-generated content so long URLs cannot break the layout.

## 11. Numerals, data, and dense type

Numbers are read differently from words. They are compared rather than parsed,
so alignment matters more than fluency, and a number that shifts horizontally
between rows costs a comparison. The corollary is that most of the typographic
advice for prose inverts for data: tight leading, tabular figures, right
alignment, and monospace all become correct.

290. Use tabular (lining, monospaced) figures in every table, list, and metric.
291. Right-align integers and decimals so the decimal point and place values line up.
292. Align on the decimal separator when the number of decimal places varies.
293. Show a consistent number of decimal places within a column.
294. Never show more precision than the measurement has.
295. Round for display and keep full precision for computation, and say which is shown.
296. Use thousands separators in long numbers, respecting locale.
297. Never use a comma as a decimal separator without knowing the locale.
298. Put units in the column header, not repeated in every cell.
299. Keep the currency symbol with the first and last value, or in the header, not on every row.
300. Abbreviate large numbers consistently (1.2M, not 1,200,000 in one row and 1.2M in the next).
301. Show the exact value on hover or focus when you abbreviate.
302. Never abbreviate a number the user must transcribe or verify.
303. Chunk long identifiers into groups so they can be checked and read aloud.
304. Use monospace for anything compared character by character, including hashes, keys, and diffs.
305. Colour negative numbers, or mark them with a minus, but do not rely on red alone.
306. Use a consistent zero representation: zero, dash, or empty, and never two of them in one table.
307. Distinguish "zero" from "no data" visually and in the legend.
308. Show trend direction with a shape as well as a colour.
309. Never truncate a number without an indication that it was truncated.

## 12. Microcopy

Words in an interface are not content, they are controls. They are the part of
the design people read most carefully and the part most often written last, by
whoever is least equipped. The measurable consequence is that most usability
failures attributed to layout are actually label failures: the user could see
the control and did not know what it would do.

The governing rule is that a label should name the outcome, not the mechanism.
"Submit" names a mechanism. "Send invitation" names an outcome. The second is
longer and better, because reading two more words is cheaper than guessing.

310. Name the outcome, not the mechanism: "Send invitation", not "Submit".
311. Use the same verb throughout a flow: a "Publish" button produces a "Published" toast.
312. Use the user's vocabulary, not the database's.
313. Write labels in sentence case.
314. Start button labels with a verb.
315. Never label a button "OK" when a specific verb is available.
316. Never label two buttons in one dialog with words that are both affirmative.
317. Make the destructive option say what it destroys: "Delete 3 files", not "Delete".
318. Put the count into the label so the user can check it before committing.
319. Never use "Yes" and "No" for a question the user has to re-read to answer.
320. Write error messages that say what happened, why, and what to do next.
321. Never write an error that only a developer can act on.
322. Never show a raw error code without a human sentence beside it.
323. Do not apologise in errors, and never blame the user.
324. Say "Enter a valid email address" rather than "Invalid input".
325. Put validation guidance before the field, not only after failure.
326. State requirements up front: password rules belong next to the field, before typing.
327. Use placeholder text for an example, never for a label, since it vanishes on focus.
328. Never put essential information in a placeholder.
329. Write empty states as an invitation with an action, not as a statement of absence.
330. Write loading text that says what is loading when the wait may be long.
331. Avoid "please", "just", "simply", and "easy", which all imply the user should have found it obvious.
332. Avoid exclamation marks outside genuine celebration.
333. Keep tone flat where stakes are high and warm where stakes are low.
334. Write dates in an unambiguous format, since 03/09 means two different days on two continents.
335. Show relative time for recent events and absolute time for old ones, with the absolute on hover.
336. Always show the timezone when a time matters.
337. Never truncate a label that changes meaning when truncated.
338. Test every label at three times its English length, since German and Finnish will get there.
339. Read every string aloud, since anything that sounds wrong spoken reads wrong too.

---

# Part III. Colour

## 13. Colour spaces, and why HSL lies

HSL and HSB feel intuitive and are perceptually dishonest. In HSL, `hsl(60 100% 50%)`
and `hsl(240 100% 50%)` claim the same lightness. One is pure yellow and one is
pure blue, and the yellow is roughly ten times more luminous. Every palette
built by holding L constant and rotating H produces a set of colours with wildly
different perceived brightness, which is why hand-built HSL palettes always have
one swatch that "pops" and one that "disappears" and nobody can say why.

The fix is a perceptually uniform space. OKLCH, now supported across browsers,
separates perceptual lightness (L), chroma (C), and hue (H) such that equal
numeric steps look like equal perceptual steps. Two colours at the same OKLCH
lightness genuinely look equally light. This makes systematic palettes,
accessible pairings, and predictable dark-mode inversions tractable in a way
they never were in HSL.

340. Build palettes in OKLCH or a similar perceptual space, not HSL or HSB.
341. Never assume two colours with the same HSL lightness look equally light, because they do not.
342. Hold OKLCH lightness constant to produce a set of colours that read as one tonal family.
343. Vary chroma, not lightness, to make a colour feel more or less prominent within a tier.
344. Remember that maximum available chroma varies enormously by hue, so a "vivid" ramp will clip unevenly.
345. Clamp to the display gamut deliberately rather than letting the browser do it silently.
346. Use `color-mix()` and relative colour syntax to derive variants instead of hand-picking hexes.
347. Define a colour once and derive every state (hover, active, disabled) from it.
348. Never hand-tune more than a handful of base colours, since the rest should be computed.
349. Generate ramps with even perceptual steps, then hand-correct only where the eye disagrees.
350. Build ramps of 9 to 12 steps and use the same step index for the same job across hues.
351. Keep hue slightly shifted across a ramp, since a pure single-hue ramp looks dead at the ends.
352. Warm the light end and cool the dark end, or the reverse, but do it consistently.
353. Never use pure `#000000` or `#ffffff` for large surfaces, since maximum contrast fatigues.
354. Do not use a tinted near-black like `#0B0B0B` reflexively, since that is itself a generated-page tell.
355. Give every colour a semantic name (`surface`, `danger`) and never a literal one (`blue-500`) at the point of use.
356. Keep the literal ramp as a private layer and the semantic tokens as the public one.
357. Never reference a raw hex value in a component.
358. Limit the palette: one brand hue, one or two neutrals, and a small set of semantic states.
359. Neutrals carry the interface, and the accent is punctuation, not paragraph text.
360. Tint neutrals slightly toward the brand hue so greys do not look accidental.
361. Use saturated colour sparingly, since saturation is the loudest channel you have.
362. Never let two saturated colours of similar lightness touch, since they vibrate.
363. Avoid pure complementary pairs at full saturation on adjacent edges.
364. Test every palette in grayscale, since that is the low-light and low-vision case.

## 14. Contrast: what the standard says and where it is wrong

WCAG 2.x specifies a contrast ratio computed from relative luminance, requiring
4.5:1 for body text and 3:1 for large text at Level AA. It is the number in the
law, the number in procurement, and the number your auditor will check. It is
also known to be a poor predictor of readability, and the people who work on
the next version say so openly.

Three failures. First, the pass/fail cliff is arbitrary: `#777777` on white
scores 4.48:1 and fails, `#767676` scores 4.54:1 and passes, and no human can
distinguish them. Second, the formula systematically overstates contrast when
both colours are dark, to the point that the APCA documentation states a 4.5:1
ratio can be functionally unreadable near black, which means WCAG 2 cannot give
reliable guidance for dark mode at all. Third, it ignores font size and weight
entirely, treating 300-weight and 700-weight text as identical if the colours
match, when thin strokes plainly need more contrast.

APCA, the candidate method in the WCAG 3 draft, addresses all three. It reports
a polarity-aware lightness contrast value (Lc) that is perceptually uniform,
and pairs it with a lookup table of minimum font size and weight. Roughly, Lc 60
corresponds to 3:1, Lc 75 to 4.5:1, and Lc 90 to 7:1 in light mode. The
practical position is to comply with WCAG 2 because that is what is enforceable,
and to check with APCA because that is what predicts what people can read. The
scale of the problem justifies the effort: the WebAIM Million found WCAG 2
contrast failures on 83.9 percent of the top million home pages, up from 79.1
percent the year before, averaging 34 low-contrast instances per page.

365. Meet WCAG 2 AA as the floor: 4.5:1 for body text, 3:1 for large text and UI components.
366. Large text means 18.66px bold or 24px regular, so check the definition before claiming the 3:1 exemption.
367. Meet 3:1 for icons, form borders, focus rings, and any graphic conveying information.
368. Check with APCA in addition, especially for dark mode, where WCAG 2 gives unreliable guidance.
369. Do not design to the edge of a threshold, since a 4.51:1 pass is a rounding error from failure.
370. Aim for headroom: target 7:1 for body text where the design allows it.
371. Increase font weight rather than darkening colour when a pairing is marginal.
372. Never place text on an image without a scrim, overlay, or solid plate behind it.
373. Test text-on-image against the lightest and darkest regions of the image, not the average.
374. Never rely on a gradient overlay alone, since the text may sit at either end of it.
375. Placeholder text must meet contrast too, and grey-on-grey placeholders routinely do not.
376. Disabled controls are exempt from contrast requirements but still need to be identifiable.
377. Never make disabled state the only signal, since low-contrast grey reads as decoration.
378. Focus indicators need 3:1 against both the focused element and the adjacent background.
379. Check contrast of white text on your brand colour, which is where most brands fail.
380. Most saturated brand colours fail 4.5:1 with white text, so darken the colour for text use.
381. Keep a separate "brand colour for text" token from "brand colour for fill".
382. Test contrast for every state: default, hover, active, focus, disabled, and selected.
383. Test contrast in dark mode independently, since inverting a passing pair does not preserve the pass.
384. Bright saturated colours can pass numerically and still vibrate or feel unfocused, especially orange on white.
385. Never encode meaning in a colour difference smaller than 3:1.
386. Do not use colour as the only indicator of state, error, or category.
387. Add an icon, a label, a pattern, or a position to every colour-coded distinction.
388. Check every palette against protanopia, deuteranopia, and tritanopia simulations.
389. Red and green are the most common failure pair, so never oppose them alone.
390. Blue and orange survive most colour vision deficiencies, so prefer that axis for binary distinctions.
391. Do not rely on saturation differences for colour-blind users, since saturation collapses too.
392. Never use a rainbow ramp for ordered data, since it is not perceptually ordered.
393. Use a single-hue or two-hue ramp with monotonic lightness for sequential data.
394. Use a diverging ramp with a meaningful midpoint only when the data actually has one.
395. Check contrast between adjacent categorical colours, not just against the background.
396. Provide a high-contrast mode or respect `prefers-contrast: more`.
397. Respect `forced-colors` mode and test in it, since Windows High Contrast overrides your palette.
398. Never remove focus outlines in forced-colors mode.
399. Automated contrast checking catches perhaps a third of real problems, so look at the screen.

## 15. Dark mode

Dark mode is not an inversion. Inverting a light theme produces the two most
common failures at once: pure white text on pure black, which causes halation
where the light bleeds into the dark and makes text appear to vibrate, and
shadows that no longer work because elevation in a dark environment reads
through *lightness*, not through cast shadow.

The physiological reason is that the pupil dilates in a dark environment,
which reduces depth of field and increases the effect of optical blur. Thin
light strokes on dark backgrounds bloom. This is why the same font weight that
reads well in light mode reads too heavy in dark mode, and why maximum contrast
is actively wrong here even though the contrast checker approves.

400. Never use pure black backgrounds with pure white text, since halation makes the text vibrate.
401. Use a dark grey near `#121212` rather than black, and an off-white near `#e6e6e6` rather than white.
402. Reduce font weight slightly in dark mode, since light-on-dark optically thickens.
403. Reduce saturation of accent colours in dark mode, since saturated colours glow on dark.
404. Desaturate and lighten brand colours for dark mode rather than reusing them.
405. Express elevation with lighter surfaces, not with darker shadows.
406. Build a ladder of surface lightness levels and map elevation onto it.
407. Do not use shadows as the only elevation cue in dark mode, since they barely read.
408. Check contrast independently in dark mode, using APCA, since WCAG 2 misjudges dark pairs.
409. Never derive dark mode by CSS filter inversion, which destroys images, logos, and semantics.
410. Provide a separate set of images or use `prefers-color-scheme` media queries in `picture`.
411. Invert or swap logos and illustrations deliberately, never automatically.
412. Keep semantic colour meanings stable across modes: danger stays red-ish in both.
413. Respect `prefers-color-scheme` on first load and let the user override it.
414. Persist the user's override, and offer a third "system" option.
415. Set `color-scheme` so form controls, scrollbars, and the browser chrome match.
416. Avoid large areas of pure white in dark mode, including images and empty states.
417. Dim, do not invert, code blocks and syntax themes.
418. Test dark mode in a dark room, which is the only place it is used.
419. Do not launch dark mode until every state, including errors and empty states, has been checked in it.

## 16. Colour meaning and semantics

420. Reserve one colour for the primary action and never use it decoratively.
421. If everything is the accent colour, nothing is.
422. Use red only for destruction and error, never for a brand accent in a product with destructive actions.
423. Green for success, amber for warning, red for error, blue for information: break this only with reason.
424. Cultural colour meanings vary, so do not encode meaning in colour alone for a global product.
425. Give every semantic colour a full ramp: background, border, text, and emphasis variants.
426. Never put semantic-coloured text on a semantic-coloured background without checking the pair.
427. Use a tinted background plus a coloured border plus an icon for alerts, not colour alone.
428. Keep the number of categorical colours to about eight, since more become indistinguishable.
429. Order categorical colours consistently across every chart in a product.
430. Assign the same colour to the same entity everywhere it appears.
431. Do not reuse the brand colour as a data colour, since it will be read as "ours" rather than as a category.
432. Selected and hovered states need to be distinguishable from each other and from focused.
433. Never use the same treatment for hover and for selected.
434. Keep a colour reserved for "current location" in navigation and use it nowhere else.

---

# Part IV. Space, grid, and form

## 17. Spacing systems

Spacing is the highest-leverage variable in interface design because grouping
is decided by proximity, and grouping is decided before anything conscious
happens. It is also the variable most often left to arbitrary values, which is
why interfaces built without a spacing scale look subtly wrong in a way nobody
can locate.

The reason a scale works is that the eye is good at detecting inconsistency and
bad at measuring magnitude. It cannot tell 14px from 16px, but it can
immediately tell that this gap is not the same as that one. A restricted scale
makes accidental near-misses impossible, which removes the entire class of
error at the cost of a little flexibility.

435. Use a spacing scale with a small number of steps and never a value outside it.
436. A 4px base with a 4, 8, 12, 16, 24, 32, 48, 64 progression covers almost everything.
437. Never use an arbitrary spacing value to fix an alignment problem.
438. Prefer spacing tokens over hard-coded margins in components.
439. Space inside a component from its own scale, space between components from the layout's.
440. Give elements a single source of spacing: use `gap` on the parent rather than margins on children.
441. Never mix top and bottom margins on siblings, since collapsing rules make the result unpredictable.
442. Use `gap` for flex and grid layouts rather than child margins.
443. Use owl selectors or `flow` utilities so vertical rhythm is one rule rather than many.
444. Space above a heading exceeds space below it, always.
445. Padding on a container should be at least as large as the largest internal gap.
446. Increase padding as an element grows, since a large card with small padding looks cramped.
447. Keep horizontal and vertical padding in a deliberate ratio, usually with more horizontal for text.
448. Give buttons more horizontal than vertical padding, since the label is wider than it is tall.
449. Optically centre text in a button, which usually means slightly less bottom padding than top.
450. Scale spacing down on small screens, but not proportionally: cut the large gaps, keep the small ones.
451. Never let horizontal page padding drop below about 16px on mobile.
452. Use consistent page gutters across every screen in a product.
453. Whitespace at the edge of the screen is not wasted, since it prevents accidental edge gestures.
454. Increase line spacing in lists where each item is a target, since the gap is also the miss zone.
455. Never let two interactive elements touch, since a miss should land on nothing.
456. Do not compensate for a spacing problem with a divider line.
457. Remove dividers where spacing already separates, since both is redundant.
458. Set a maximum content width and centre it, rather than letting content span 2560px.
459. Check every layout at 320px, 768px, 1280px, and 2560px before shipping.

## 18. Grid and layout

460. Choose a column count that divides usefully: 12 divides by 2, 3, 4, and 6.
461. Use CSS Grid for two-dimensional layout and Flexbox for one-dimensional flow.
462. Prefer intrinsic sizing (`minmax`, `auto-fit`, `fit-content`) over breakpoint-driven column counts.
463. Let the content decide the breakpoint, not the device, since device widths change and content does not.
464. Name breakpoints after the layout change, not after a phone model.
465. Use container queries so a component adapts to its slot rather than to the viewport.
466. Align to a baseline grid for editorial layouts and to a spacing grid for application UI.
467. Establish a clear left edge and keep as much as possible on it.
468. Limit the number of distinct alignment edges on a screen to two or three.
469. Never centre-align a column of mixed-length items, since the left edge disappears.
470. Use asymmetry deliberately for emphasis, and symmetry for calm.
471. Give the layout an obvious primary region and an obvious secondary one.
472. Do not divide a screen into two equal halves unless the two things are genuinely equal.
473. Put the most important content in the top-left quadrant for LTR reading, mirrored for RTL.
474. Do not assume an F-pattern or a Z-pattern, since both depend entirely on content structure.
475. Keep the vertical rhythm consistent so sections feel related rather than assembled.
476. Avoid full-bleed sections alternating with contained ones as a default rhythm, which reads as templated.
477. Never use a carousel for primary content, since almost nobody sees slide two.
478. Prefer a grid of visible items to a carousel of hidden ones.
479. Sticky headers cost vertical space on every screen, so justify the cost.
480. Keep sticky elements under about 10 percent of viewport height on mobile.
481. Ensure focused elements are never hidden behind sticky chrome, per WCAG 2.2 SC 2.4.11.
482. Use `scroll-margin-top` on anchor targets so sticky headers do not cover them.
483. Do not hijack scrolling, and never implement scroll-jacking on a content page.
484. Preserve scroll position on back navigation.

## 19. Alignment and optical correction

Mathematical alignment and optical alignment differ, because the eye aligns
perceived mass rather than bounding boxes. A circle set flush with a square
looks smaller and higher. A triangle centred in a circle looks left of centre,
because its visual mass sits toward the base. Text centred in a button looks
low, because descenders extend the box below the perceived baseline.

These corrections are small, usually one or two pixels, and they are the
difference between an interface that feels made and one that feels generated.
They are also the reason design tools and CSS cannot do it for you: the
correction depends on the shape, and only an eye can judge it.

485. Optically centre, do not mathematically centre, any non-rectangular shape.
486. Nudge a play triangle right of centre inside a circular button, since its mass sits left.
487. Make circles slightly larger than squares of nominal equal size, since circles read smaller.
488. Overshoot round shapes past the alignment line, the way typefaces overshoot o against x.
489. Centre text on its cap height and x-height, not on its line box.
490. Use `leading-trim` or half-leading compensation where available to remove line-box padding.
491. Reduce bottom padding slightly on buttons so the label sits optically centred.
492. Align icons to the text baseline or to the optical centre of the text, never to the line box top.
493. Match icon optical weight to text weight, since a 1px icon stroke beside 600-weight text looks thin.
494. Size icons to the cap height of adjacent text, not to the font size.
495. Align punctuation outside the text block (hanging punctuation) at large sizes.
496. Optically align quotation marks and bullets so the text edge stays straight.
497. Nudge left-aligned text with a leading round letter or quote slightly left.
498. Align labels to the same edge as the fields they describe.
499. Align numeric columns on the decimal, text columns on the left, headers with their data.
500. Check alignment by tilting your head or flipping the design horizontally, which reveals imbalance.
501. Never rely on a container's default alignment. State it.
502. Keep consistent optical spacing around icons in a set, even if their bounding boxes differ.
503. Draw an icon set on one grid with one stroke weight and one corner radius.
504. Never mix filled and outlined icons in one set without a semantic reason such as selected state.
505. Trim whitespace from uploaded logos and align optically rather than by bounding box.
506. Check that a row of logos looks evenly weighted rather than evenly spaced.
507. Balance visual weight, not element count, across a layout.
508. Give dark elements more surrounding space than light ones of the same size.
509. When something looks wrong and measures right, trust the eye and change the number.

## 20. Corners, borders, elevation

Nested rounded corners follow a formula, and getting it wrong is the single
most common thing that makes an interface feel cheap. For two concentric
rounded rectangles, the inner radius equals the outer radius minus the gap
between them, or equivalently the outer equals the inner plus the padding.
Matching radii on nested elements, which is what a naive token system produces,
makes the corners non-concentric and the negative space in the corners uneven.
Most people cannot name the problem and everyone can see it.

Beyond the formula, Apple's shapes are not circular arcs but superellipses,
which remove the visible curvature discontinuity where a straight edge meets a
circular corner. CSS is gaining `corner-shape: superellipse()` for this. Until
it lands everywhere, the practical move is to accept the kink and get the
concentricity right, which matters more.

510. Inner radius equals outer radius minus padding, and never equals it.
511. Set radii with `calc()` from a token so nesting stays concentric automatically.
512. When padding exceeds the outer radius, set the inner radius to zero or a small value, not a negative one.
513. Use one radius scale across the product, with three or four steps.
514. Group elements by their shortest side when assigning radius, so small chips are not over-rounded.
515. Do not apply the same radius to a 24px chip and a 480px modal.
516. A fully rounded (pill) shape says "toggle" or "tag", so do not use it for a card.
517. Sharp corners read as serious and dense, round corners as friendly and soft: choose per product, not per component.
518. Never mix radius styles arbitrarily within one component.
519. Clip images inside rounded containers with `overflow: hidden` plus matching radius, or the corners will square off.
520. Use `corner-shape: superellipse()` progressively where supported for smoother corners.
521. Prefer a 1px border to a shadow when the job is separation rather than elevation.
522. Use borders for definition and shadows for depth, and be clear which job you are doing.
523. Never use both a heavy border and a heavy shadow on the same element.
524. Make borders slightly transparent so they adapt to the surface beneath.
525. Use an inner border (`inset` shadow) on images so light images do not bleed into light backgrounds.
526. Build a shadow from at least two layers: a tight dark one for contact and a wide soft one for ambient light.
527. Keep a single light source across the whole product, conventionally above.
528. Increase blur and vertical offset together as elevation increases, and reduce opacity.
529. Never use a pure black shadow, since it greys the colour underneath, so tint it toward the surface hue.
530. Do not put a shadow under everything, since universal elevation is no elevation.
531. Elevation should map to interaction meaning: modal above dropdown above card above page.
532. Define a small, ordered elevation scale and never use an off-scale shadow.
533. In dark mode, express the same scale with surface lightness rather than shadow.
534. Do not animate shadow directly, since it is expensive, and animate an overlaid pseudo-element's opacity.
535. Never scale an element on hover as a default card treatment, which is a generated-page tell.
536. If you scale on hover, keep it under about 1.02 and pair it with a real state change.
537. Never scale text on hover, since the reflow and re-render are visible.
538. Prefer a change in elevation, border, or background to a scale transform for hover feedback.
539. Ensure a hover transform does not cause the element to overlap or obscure its neighbours.

## 21. Density

540. Choose a density deliberately and apply it consistently, rather than letting components disagree.
541. Offer a density setting for data-heavy products, since power users and new users want different things.
542. Default to comfortable, not compact, since new users outnumber power users on day one.
543. Never make density a global setting that also changes font size, since those are separate needs.
544. Increase density by reducing padding first, then leading, and only then font size.
545. Do not reduce touch targets when increasing density, since the finger does not shrink.
546. Keep at least 8px between adjacent interactive elements at any density.
547. A dense table needs more row separation cues, not fewer, so use zebra striping or hairlines.
548. Never use both zebra striping and row borders.
549. Increase density where scanning dominates and reduce it where reading dominates.
550. Match density to the input device: mouse permits dense, touch does not.
551. Detect input type with `pointer: coarse` rather than by screen width.

---

# Part V. Components

## 22. Buttons and actions

A button's job is to be identifiable as a button, to say what it does, and to
be hit. Almost every button failure is a failure of the first of those, because
flat design removed the affordance cues (bevel, gradient, shadow) that made a
control look pressable and replaced them with convention. Convention works, but
only inside the conventions people already know, which is Jakob's law again.

The hierarchy problem is separate and more common. A screen with three
equally-weighted buttons has no primary action, which means the user must read
all three and decide. A screen with one filled button, one outlined, and one
plain text link has already answered the question before it was asked.

552. Exactly one primary button per view, and often zero.
553. Give buttons three tiers: primary (filled), secondary (outlined or tonal), tertiary (text).
554. Never place two primary buttons side by side.
555. Destructive actions get their own visual treatment, distinct from primary.
556. Never make the destructive action the visually dominant one in a dialog.
557. Put the confirming action where the platform puts it, since users have muscle memory.
558. Label buttons with the outcome verb, never with "OK", "Yes", or "Submit".
559. Keep button labels to one to three words where possible.
560. Never truncate a button label.
561. Size buttons to their content plus padding, not to a fixed width, except in aligned groups.
562. Give buttons a minimum width so a one-word label does not produce a tiny target.
563. Meet 44×44 for touch targets, extending the hit area beyond the visible bounds if needed.
564. Provide five visual states: default, hover, active, focus-visible, disabled.
565. Add a distinct loading state that preserves button width so the layout does not shift.
566. Disable the button during submission and show progress in place.
567. Never disable a submit button because the form is invalid, since the user then cannot discover why.
568. Prefer letting the user submit and showing errors to blocking submission silently.
569. Never use `cursor: not-allowed` as the only signal that an action is unavailable.
570. Explain why a disabled control is disabled, in a tooltip or adjacent text.
571. Make a disabled control still focusable, or use `aria-disabled` so it remains discoverable.
572. Give buttons a real `<button>` element, never a styled `<div>`.
573. Give links a real `<a>` with an `href`, since a link without one is not focusable.
574. Use a link for navigation and a button for action, since the two behave differently under middle-click.
575. Never style a link to look identical to a button when its behaviour differs.
576. Do not append an arrow character to every link or button label, which is a generated-page tell.
577. Icon-only buttons need an accessible name and, usually, a tooltip.
578. Never use an icon-only button for a rare or ambiguous action.
579. Group related actions and separate unrelated ones by at least one spacing step.
580. Order button groups consistently: the safe option in the same position every time.
581. Provide keyboard shortcuts for high-frequency actions and reveal them in tooltips.

## 23. Forms

Forms are where products lose people, and almost all of it is avoidable. The
governing insight from Wroblewski's work is that every field is a question you
are asking a person to answer, and the cost is not the typing, it is the
deciding. This is why removing one field beats optimising five.

The second insight is that the label-field relationship is a proximity problem
(Chapter 2) and gets broken constantly. A label placed above its field with the
same spacing as the gap to the field above it is genuinely ambiguous, and users
do misread which label belongs to which input.

582. Remove a field before optimising it, since every field is a decision you are charging for.
583. Ask only for what you will use, and be able to say why for every field.
584. Mark optional fields rather than required ones, when most are required.
585. Never mark fields only with an asterisk without a legend.
586. Place the label above the field for scannability and for narrow screens.
587. Never place the label inside the field as a placeholder that disappears on focus.
588. Floating labels are acceptable but shrink to a size that may fail contrast, so check.
589. Keep the label closer to its own field than to the previous field, by at least 2:1.
590. Use one column, since multi-column forms cause fields to be skipped.
591. Group related fields with a `fieldset` and a `legend`, not just a heading.
592. Size fields to their expected content: a postcode field should not be as wide as an address.
593. Field width is an affordance that tells the user how much to type.
594. Never use a dropdown for fewer than about five options, since radios show them all.
595. Never use a dropdown for more than about fifteen options without search.
596. Use a segmented control or radio group for two to five mutually exclusive options.
597. Use a native `<select>` on mobile unless you have a strong reason, since the platform picker is better.
598. Never build a custom select without full keyboard and screen reader support.
599. Use checkboxes for independent options and radios for exclusive ones, never the reverse.
600. Give radio groups a sensible default, or state explicitly that none is selected.
601. Never pre-check a consent, marketing, or payment option.
602. Make the whole label clickable for checkboxes and radios.
603. Set the correct `type` on every input so mobile keyboards match.
604. Set `inputmode` and `autocomplete` on every field, since autofill is the biggest speed win available.
605. Use standard `autocomplete` tokens, since custom values do nothing.
606. Never disable paste, especially on password and code fields.
607. Never split a code into separate one-character inputs without handling paste across them.
608. Allow and normalise formatting the user types: spaces in card numbers, dashes in phone numbers.
609. Never reject input for formatting you could strip yourself.
610. Format as the user types only where the format is unambiguous, and never move the caret unexpectedly.
611. Preserve entered data across errors, navigation, and refresh.
612. Never clear a form on validation failure.
613. Never clear a password field on a failed submission.
614. Do not ask for information the system already has.
615. Prefill from previous steps, per WCAG 2.2 SC 3.3.7 Redundant Entry.
616. Offer "same as billing address" style shortcuts rather than repeat entry.
617. Split long forms into steps with visible progress and the ability to go back without loss.
618. Save partial progress on multi-step forms automatically.
619. Let the user review before final submission on anything consequential.
620. Support Enter to submit single-field forms and be careful with it on multi-field ones.
621. Set a logical tab order matching visual order, and never use positive `tabindex`.
622. Move focus to the first invalid field on failed submission.
623. Never auto-advance focus between fields unless the field length is fixed and known.
624. Never auto-submit on the last character of a code without a visible confirm option.
625. Support password managers: standard field names, no split fields, no paste blocking.
626. Never require a CAPTCHA that is a cognitive test, per WCAG 2.2 SC 3.3.8.

## 24. Validation, errors, and recovery

627. Validate on blur for format, on submit for completeness, and never on every keystroke from empty.
628. Never show an error for a field the user has not finished, or has not yet touched.
629. Do show live positive confirmation for complex rules like password strength.
630. Show requirements before the user types, not after they fail.
631. Put the error message adjacent to the field, not only in a summary at the top.
632. Provide both: a summary at the top with links, and an inline message at each field.
633. Move focus to the error summary on submit failure and make it a labelled region.
634. Associate each message with its field using `aria-describedby` and mark the field `aria-invalid`.
635. Never signal an error with colour alone, since a red border is invisible to many users.
636. Add an icon and text to every error state.
637. Write what is wrong and how to fix it, in that order.
638. Never say "invalid" without saying what valid looks like.
639. Preserve the user's input in the field alongside the error.
640. Never make the user retype something to correct one character.
641. Offer a correction where you can infer one: "Did you mean @gmail.com?"
642. Accept ambiguous input and interpret it rather than rejecting it.
643. Never validate email addresses with a strict regex, since valid addresses fail it.
644. Never limit password length below about 64 characters, and never restrict characters.
645. Never impose composition rules that force predictable substitutions.
646. Time out sessions generously and warn before expiry with an option to extend.
647. Never lose work to a session timeout.
648. Make every error recoverable, and say what state the system is in after the failure.
649. Distinguish "failed and nothing changed" from "failed partway through".
650. Retry idempotent operations automatically once before reporting failure.
651. Offer a manual retry that does not require redoing input.
652. Log the technical detail and show the human message, with a reference code for support.
653. Never show a stack trace or a raw exception to a user.
654. Handle offline explicitly rather than letting requests hang.
655. Queue actions taken offline and reconcile visibly when connectivity returns.
656. Test every form with autofill, with a password manager, and with the keyboard only.

## 25. Navigation

657. Answer three questions on every screen: where am I, what is here, where can I go.
658. Mark the current location distinctly and consistently.
659. Never rely on colour alone for the current-page indicator.
660. Keep primary navigation in the same place on every screen.
661. Limit primary navigation to about seven items, and use grouping rather than a longer list.
662. Label navigation with destinations, not with actions.
663. Never label a navigation item with an internal team or system name.
664. Provide breadcrumbs for hierarchies more than two levels deep.
665. Make the logo link home, since users expect it.
666. Provide a visible search when the content set is large.
667. Never hide primary navigation behind a hamburger on desktop.
668. On mobile, put primary navigation within thumb reach, which means the bottom.
669. Bottom tab bars carry three to five items, and more needs a different pattern.
670. Never nest a tab bar inside a tab bar.
671. Keep the back button working, and never trap the user in a flow without an exit.
672. Make browser back do the obvious thing, including closing a modal.
673. Update the URL for any state a user might bookmark, share, or return to.
674. Restore state fully from the URL, including filters, tabs, and scroll region.
675. Never use a hover-only menu, since it is unusable on touch and hostile to motor impairment.
676. Give dropdown menus a click or tap trigger as well as hover.
677. Add an intent delay or a safe triangle so submenus survive diagonal pointer travel.
678. Close menus on Escape, on outside click, and on focus leaving.
679. Return focus to the trigger when a menu closes.
680. Provide a skip link to main content as the first focusable element.
681. Use landmark roles so screen reader users can jump between regions.
682. Never remove the outline from the currently focused navigation item.
683. Keep navigation depth shallow: three levels is usually the practical limit.
684. Show where a link goes when it leaves the site or opens a file.
685. Never open a new tab without indicating it, and prefer not to open one at all.
686. Make megamenus keyboard navigable and closeable, or do not build one.

## 26. Tables and lists

687. Right-align numbers, left-align text, and align headers with their columns.
688. Use tabular figures throughout.
689. Keep the header visible when scrolling long tables.
690. Freeze the identifying column when scrolling horizontally.
691. Never build a table that requires horizontal scrolling on desktop if it can be avoided.
692. On mobile, transform a table into cards rather than shrinking it into illegibility.
693. Show the most important two or three columns by default and let users add more.
694. Let users choose, reorder, and persist their columns for data-heavy products.
695. Make column sorting obvious, indicate the sorted column and direction, and keep it stable.
696. Use a stable sort so equal values do not reshuffle.
697. Show the total row count and the range currently displayed.
698. Prefer pagination for data that will be returned to, infinite scroll for browsing.
699. Never use infinite scroll on a page with a footer.
700. Provide a way to jump to a specific page or record.
701. Keep row height consistent, and if rows can expand, animate the expansion.
702. Use hairline separators or zebra striping, never both.
703. Make the whole row a target if there is a single row action, and use explicit buttons if there are several.
704. Put row actions in a consistent position and reveal them on hover with a keyboard-accessible equivalent.
705. Never hide the only way to perform an action behind hover.
706. Support selection with checkboxes, shift-click ranges, and a select-all that says what it selected.
707. Say whether select-all means "this page" or "all matching", and let the user choose.
708. Show the count of selected items and provide a clear way to deselect.
709. Keep bulk actions visible near the selection, not at the bottom of a long page.
710. Confirm destructive bulk actions with the count in the label.
711. Filters should show what is currently applied and offer one-click clearing.
712. Persist filters in the URL.
713. Show an empty state that distinguishes "no data yet" from "no results for this filter".
714. Give the filtered-empty state a button that clears the filter.
715. Truncate long cell content with an ellipsis and reveal the full value on hover and focus.
716. Never truncate an identifier the user needs to copy.

## 27. Modals, dialogs, and overlays

717. Use a modal only when the task genuinely must block everything else.
718. Never use a modal for content the user needs to compare with the page behind.
719. Never stack modals.
720. Use the native `<dialog>` element, which gives focus trapping and Escape handling.
721. Trap focus inside the modal while it is open and restore it to the trigger on close.
722. Close on Escape, on backdrop click, and on an explicit close button, unless data would be lost.
723. Warn before discarding unsaved changes rather than silently losing them.
724. Give the modal a labelled heading referenced by `aria-labelledby`.
725. Mark the background inert so screen readers and tab order skip it.
726. Prevent background scroll without causing a layout shift from the scrollbar disappearing.
727. Size modals to content, with a maximum height and internal scrolling.
728. Keep the primary action visible without scrolling inside the modal.
729. Never put a long form in a modal.
730. Use a drawer or a full page instead of a modal on mobile.
731. Bottom sheets should be dismissible by swipe and by a visible control.
732. Do not animate modals in for longer than about 200ms.
733. Use popovers for lightweight, dismissible, non-blocking content.
734. Position popovers with collision detection so they never render off-screen.
735. Tooltips are for supplementary information only, never for essential information.
736. Tooltips must appear on focus as well as hover, and be dismissible with Escape.
737. Never put interactive content inside a tooltip.
738. Give tooltips a delay on show and a shorter one on hide.
739. Never use a tooltip on a touch device as the only way to get information.
740. Do not use `title` attributes for tooltips, since they are inaccessible and slow.
741. Confirm dialogs should state the consequence and count in the button label.

## 28. Empty, loading, and error states

An empty state is the first screen most users see and the last one anyone
designs. It is also the highest-leverage screen in the product, because it is
the only moment when you have the user's full attention and no content
competing for it.

742. Design the empty state before the populated state, since it is what a new user sees.
743. Distinguish first-run empty from user-cleared empty from filtered-empty from error.
744. Give every empty state exactly one obvious action.
745. Explain what will appear here and why it is worth creating.
746. Never use an empty state to apologise.
747. Consider seeding sample or demo data rather than showing nothing.
748. Show a partial or skeleton state rather than a blank screen while loading.
749. Match skeleton shapes to the real content, or do not use a skeleton.
750. Never animate a skeleton so fast that it draws attention from the content that arrives.
751. Keep the same layout across loading, loaded, and empty, so nothing jumps.
752. Show errors in place, at the level that failed, rather than replacing the whole page.
753. A failed widget should not take down the page around it.
754. Give every error state a retry that does not lose context.
755. Distinguish "we failed" from "you are offline" from "this does not exist" from "you lack permission".
756. Never show a 404 for a permission error, and never leak existence through the difference unless it is safe.
757. Give the 404 page navigation and search, not just an apology.
758. Never leave a loading state with no timeout, since a hung request looks identical to a slow one.
759. Show a message after a threshold: "This is taking longer than usual."
760. Log the error and give the user a reference they can quote.
761. Test every state by forcing it, not by waiting for it to happen.

## 29. Notifications and feedback

762. Every action gets a visible response, immediately.
763. Prefer in-place feedback (the thing changed) to a notification (a message says it changed).
764. Use a toast for transient, non-critical confirmation only.
765. Never put a critical message or the only undo affordance in a toast that auto-dismisses.
766. Give toasts a minimum readable duration, roughly 4 to 6 seconds, and longer if there is an action.
767. Pause toast dismissal on hover and on focus.
768. Stack toasts in a fixed position and cap the number visible.
769. Never let a toast cover the primary action or the element that triggered it.
770. Announce toasts to screen readers with an appropriate live region politeness.
771. Use `aria-live="polite"` for status and `assertive` only for genuine urgency.
772. Never make a live region so chatty that users turn it off.
773. Use inline banners for persistent conditions the user must resolve.
774. Make banners dismissible unless the condition genuinely blocks use.
775. Do not use a badge count without a way to clear it.
776. Never show a notification badge for something the user cannot act on.
777. Batch notifications rather than sending one per event.
778. Respect quiet hours and let users choose channels per category.
779. Default new notification categories to off, not on.
780. Make unsubscribe one click and honour it immediately.
781. Never use a notification to re-engage a user who has not asked to be re-engaged.
782. Provide undo instead of confirmation wherever the action is reversible.
783. Keep the undo available long enough to notice the mistake, roughly 5 to 10 seconds minimum.
784. Say what was undone when undo completes.
785. Never require confirmation for a reversible action.
786. Make irreversibility explicit in the confirmation copy.

## 30. Search

787. Put search where users expect it: top of the page, or a persistent control.
788. Give the search input a visible label or an accessible name.
789. Make the search input wide enough to show a typical query.
790. Support Enter to submit and Escape to clear.
791. Show suggestions as the user types, with keyboard navigation through them.
792. Never let suggestions steal Enter from the raw query.
793. Debounce suggestion requests and cancel superseded ones.
794. Handle typos, plurals, and synonyms rather than returning zero results.
795. Never return zero results without offering an alternative query or a browse path.
796. Show the query in the results, so the user can see what was searched.
797. Show the result count and the applied filters.
798. Highlight matched terms in results.
799. Preserve the query when the user goes back from a result.
800. Support search within filtered context and make the scope obvious.
801. Provide recent and saved searches for repeat tasks.
802. Make search results linkable via URL.
803. Rank by relevance and expose the sort control rather than hiding the ranking.
804. Search should cover what users actually look for, including IDs and synonyms.
805. Never require exact case, punctuation, or diacritics to match.
806. Make the empty-search state useful: recent items, popular items, or browse categories.

## 31. Icons

807. Never use an icon alone for an action whose meaning is not universal.
808. Pair icons with labels wherever space permits, since labelled icons are found faster.
809. The universally understood icons are roughly: home, search, print, close, back, and the platform's share.
810. Everything else needs a label, including the hamburger, the kebab, and the gear.
811. Use one icon set with one stroke weight, one grid, and one corner treatment.
812. Size icons by optical weight, not by bounding box.
813. Match icon stroke weight to adjacent text weight.
814. Give every icon an accessible name, or mark it `aria-hidden` when it is decorative beside a label.
815. Never convey information only in an icon without text or an accessible name.
816. Use filled versus outlined consistently to mean selected versus unselected, or not at all.
817. Do not animate icons on hover as a default treatment.
818. Animate an icon only when it represents a state change, such as a menu becoming a close.
819. Keep icon meanings stable across the product: one icon, one meaning.
820. Never reuse a system icon for a different meaning than the platform uses.
821. Provide a text alternative for every icon-only control in the accessibility tree.
822. Use SVG rather than icon fonts, since icon fonts break with font-blocking and screen readers.
823. Inline critical icons and lazy-load the rest.
824. Ensure icons meet 3:1 contrast when they convey information.
825. Scale icons in whole pixels at common sizes so strokes stay crisp.
826. Test icons at their smallest rendered size, where detail collapses first.

---

# Part VI. Motion

## 32. Motion physics and timing

Motion in an interface has exactly one job: to explain what changed. When an
element moves from A to B, the movement preserves the user's sense that it is
the same object, which means no re-identification is needed. When an element
appears out of nowhere, the user must find it and work out what it is. This is
why motion is functional, not decorative, and why decorative motion is worse
than none.

The timing constants come from perception. Under roughly 100ms a transition is
below the threshold of noticing and reads as instant. Between 200 and 300ms is
the band where a movement is legible without feeling slow. Beyond about 500ms
the user is waiting for the interface. Larger objects need longer durations
because they travel further and because a large fast-moving object reads as
violent, which is the same reason film cameras pan slowly on wide shots.

827. Motion exists to explain change, so any motion that explains nothing should be deleted.
828. Keep interface transitions between 150 and 300ms.
829. Use shorter durations for small elements and longer for large ones.
830. Enter animations can be slightly longer than exit animations, since leaving should feel quick.
831. Never exceed about 400ms for anything the user is waiting on.
832. Use `ease-out` for things entering, since they should decelerate into place.
833. Use `ease-in` for things leaving, since they should accelerate away.
834. Use `ease-in-out` only for things moving between two on-screen positions.
835. Never use `linear` for spatial movement, since nothing physical moves linearly.
836. Use `linear` for continuous indeterminate loops such as spinners.
837. Prefer spring physics for gesture-driven and direct-manipulation motion.
838. Make gesture-driven animation interruptible and reversible mid-flight.
839. Never let an animation block input.
840. Animate only `transform` and `opacity` where possible, since they are compositor-only.
841. Never animate `width`, `height`, `top`, or `left` in a loop.
842. Avoid animating `box-shadow` and `filter`, which are expensive, and cross-fade a pseudo-element instead.
843. Use `will-change` sparingly and remove it after the animation.
844. Use FLIP for layout transitions rather than animating layout properties.
845. Use the View Transitions API for cross-state and cross-page transitions where supported.
846. Keep motion within a small set of named durations and easings, as tokens.
847. Never use more than three easing curves in a product.
848. Move an element along one axis at a time unless it is following a gesture.
849. Avoid animating more than about three properties at once.
850. Stagger a list entrance by no more than about 30 to 50ms per item, and cap the total.
851. Never stagger a long list, since the last item arrives after the user has stopped caring.
852. Do not animate on page load unless there is one orchestrated moment.
853. Fade-and-slide-up on every section as you scroll is the commonest generated-page tell.
854. Never animate content into view on scroll if the content is what the user came for.
855. Scroll-triggered animation delays reading, so use it once or not at all.
856. Anchor a transition to the element that triggered it, so the origin is legible.
857. A modal should appear to come from its trigger, not from the centre of the screen.
858. Loading spinners should rotate at a rate that reads as working, roughly 0.8 to 1.2s per revolution.
859. Never animate a progress indicator backwards.
860. Match the animation to the physical metaphor: drawers slide, dialogs scale, tooltips fade.
861. Test every animation at 6x CPU throttling, since that is a real phone.

## 33. Motion accessibility

Vestibular disorders make large-scale movement genuinely painful, and this is
not rare. Parallax, zoom, and large translations are the worst offenders. The
`prefers-reduced-motion` media query exists for this and is widely supported,
which makes ignoring it a choice.

862. Respect `prefers-reduced-motion: reduce` on every animation.
863. Reduced motion means replace movement with a cross-fade, not remove feedback entirely.
864. Never remove a state change along with its animation, since the user still needs to know what happened.
865. Avoid parallax entirely, since it is the strongest vestibular trigger.
866. Avoid large-scale zoom and full-screen translation.
867. Avoid continuous background motion, including autoplaying video behind text.
868. Give any auto-playing motion over five seconds a pause control, per WCAG 2.2.1.
869. Never autoplay video with sound.
870. Nothing may flash more than three times per second, per WCAG 2.3.1, since that is a seizure risk.
871. Avoid large areas of high-contrast rapid change even below the flash threshold.
872. Do not use motion as the only indicator of anything.
873. Make carousels pausable, and give them keyboard controls.
874. Never move content under a pointer that is about to click.
875. Avoid animation that changes layout after the user has begun reading.
876. Test the whole product with reduced motion enabled.

---

# Part VII. Accessibility

## 34. The operative standard

Accessibility is a design constraint, not a remediation phase, and it is
cheaper by roughly an order of magnitude when handled at design time. WCAG 2.2
became a W3C Recommendation in October 2023, adding nine success criteria and
removing 4.1.1 Parsing. It is backward compatible with 2.1, so meeting 2.2
means meeting 2.1.

The nine additions are worth knowing by name because they encode real failures:
Focus Not Obscured (Minimum, AA) and Enhanced (AAA), Focus Appearance (AAA),
Dragging Movements (AA), Target Size Minimum (AA), Consistent Help (A),
Redundant Entry (A), and Accessible Authentication Minimum (AA) and Enhanced
(AAA). Several of these are things designers already believed and never
enforced.

877. Meet WCAG 2.2 Level AA as the baseline, since AA is what regulation references.
878. Treat AAA criteria as targets where they are cheap: 7:1 contrast and 1.5 line-height especially.
879. Design for accessibility from the first wireframe, since retrofitting costs far more.
880. Interactive targets are at least 24×24 CSS pixels, or spaced so a miss is harmless (SC 2.5.8).
881. Prefer 44×44, which is the AAA minimum and the platform guidance on both mobile OSes.
882. Every drag interaction needs a single-pointer alternative such as buttons or a menu (SC 2.5.7).
883. Keyboard focus must never be entirely hidden by sticky headers, banners, or chat widgets (SC 2.4.11).
884. Help mechanisms appear in the same relative place on every page that has them (SC 3.2.6).
885. Never require re-entry of information already given in the same process (SC 3.3.7).
886. Never require a cognitive function test to log in, and always allow paste and password managers (SC 3.3.8).
887. Support text resize to 200 percent without loss of content or function.
888. Support 400 percent zoom at 1280px width with reflow and no two-dimensional scrolling.
889. Allow text spacing overrides: line-height 1.5, paragraph spacing 2x, letter spacing 0.12em, word spacing 0.16em.
890. Never fix container heights so that enlarged text is clipped.
891. Support both orientations unless the content genuinely requires one.
892. Never convey information by shape, size, or visual location alone.
893. Provide captions for all prerecorded audio and video, and transcripts as well.
894. Provide audio description for video where visual information is not in the dialogue.
895. Give every non-decorative image a meaningful alt text, and every decorative image an empty one.
896. Write alt text describing the function in context, not the appearance.
897. Never begin alt text with "image of".
898. Make complex images (charts, diagrams) available as a table or a long description.
899. Give every page a unique, descriptive title, with the specific part first.
900. Set the `lang` attribute on the document and on any element in another language.
901. Content must not depend on hover or focus alone to remain available (SC 1.4.13).
902. Content revealed on hover must be dismissible, hoverable, and persistent.
903. Never set a time limit without allowing extension, adjustment, or removal.
904. Warn before a session expires and allow the user to continue.
905. Never trigger a change of context on focus or on input without warning.
906. Do not open a new window, submit a form, or navigate on a `select` change.
907. Provide multiple ways to find a page: navigation, search, sitemap.
908. Keep navigation order and identification consistent across pages.
909. Do not rely on automated testing, which catches roughly a third of issues.
910. Test with a keyboard, then with a screen reader, then with zoom, then with reduced motion.
911. Test with real assistive technology users where possible, since simulation misses the workflow.
912. Do not use an accessibility overlay widget, which does not achieve conformance and often breaks assistive tech.
913. Publish an accessibility statement with known issues and a contact route.
914. Fix the design, not the audit finding, since the same failure will recur otherwise.
915. Treat every accessibility failure as a usability failure with a smaller affected group.
916. Curb-cut effects are real: captions, high contrast, and large targets help everyone.

## 35. Keyboard and focus

917. Everything operable by mouse must be operable by keyboard.
918. Tab order must follow visual order.
919. Never use positive `tabindex` values.
920. Use `tabindex="-1"` for programmatic focus targets, not for removing elements from tab order carelessly.
921. Every focusable element needs a visible focus indicator.
922. Never write `outline: none` without providing a replacement.
923. Use `:focus-visible` so mouse users do not see rings but keyboard users do.
924. Focus indicators need 3:1 contrast against adjacent colours and adequate thickness.
925. Use a two-tone focus ring (light and dark) so it works on any background.
926. Add `outline-offset` so the ring is not lost against the element's own border.
927. Never trap focus except deliberately in a modal, and always provide an escape.
928. Restore focus to the triggering element when a dialog or menu closes.
929. Move focus to new content when it appears as a result of user action.
930. Never move focus without user action.
931. Announce dynamically loaded content through a live region rather than stealing focus.
932. Provide a skip link as the first focusable element, visible on focus.
933. Support Escape to close and cancel, consistently.
934. Support arrow keys within composite widgets: menus, tabs, radio groups, grids.
935. Use roving tabindex so a composite widget is one tab stop, not twenty.
936. Support Home and End in lists and grids.
937. Support type-ahead in long option lists.
938. Document keyboard shortcuts and provide a way to see them.
939. Allow shortcuts to be remapped or disabled, per WCAG 2.1.4.
940. Never bind a single-character shortcut without a modifier unless it can be turned off.
941. Test the entire critical path using only the keyboard, with the mouse unplugged.

## 36. Semantics and screen readers

942. Use the correct native element before reaching for ARIA.
943. The first rule of ARIA is not to use ARIA when HTML will do.
944. Never put an ARIA role on an element that already has that semantic.
945. Bad ARIA is worse than no ARIA.
946. Use one `<h1>` per page and never skip heading levels.
947. Headings describe structure, so never choose a heading level for its size.
948. Use landmarks: `header`, `nav`, `main`, `aside`, `footer`, and label duplicates.
949. Use lists for lists, so the count is announced.
950. Use `<table>` with proper `th`, `scope`, and `caption` for tabular data.
951. Never use a table for layout, and never use divs for a table.
952. Associate every form control with a label using `for` and `id`.
953. Use `aria-describedby` for hints and error messages.
954. Use `aria-invalid` on fields that failed validation.
955. Give every icon-only control an accessible name via `aria-label` or visually hidden text.
956. Ensure the accessible name starts with the visible label text, so voice control works.
957. Never use `aria-label` on an element with visible text that differs.
958. Use `aria-expanded`, `aria-controls`, and `aria-current` on the controls that need them.
959. Mark decorative images and duplicated icons `aria-hidden="true"`.
960. Never put focusable content inside an `aria-hidden` subtree.
961. Use `inert` on background content behind a modal.
962. Use live regions sparingly and with the right politeness level.
963. Never make a live region announce on every keystroke.
964. Give status messages `role="status"` so they are announced without focus change.
965. Ensure reading order in the DOM matches visual order, since CSS reordering does not move it.
966. Never use `order` or `grid-area` to produce a visual order the DOM does not have.
967. Hide purely visual text from assistive tech and expose the meaning instead.
968. Test with at least two screen readers, since behaviour differs materially.
969. Test on mobile with VoiceOver and TalkBack gestures, not just desktop.
970. Announce the result of an action, not just its start.
971. Do not rely on a screen reader to compensate for a bad information hierarchy.

## 37. Touch, pointer, and input diversity

972. Detect capability, not device: use `pointer: coarse` and `hover: none`.
973. Never assume touch means small screen or mouse means large.
974. Support both simultaneously, since laptops have touchscreens.
975. Never build an interaction that requires hover on a touch device.
976. Make hit targets at least 44×44 regardless of visual size.
977. Place primary actions in the bottom third on mobile, within thumb reach.
978. Keep destructive actions out of the thumb zone.
979. Avoid gestures as the only way to do anything.
980. Provide a visible control for every gesture.
981. Never override the platform's back or home gestures.
982. Keep swipe actions consistent with platform convention.
983. Avoid long-press as a primary interaction, since it is undiscoverable.
984. Give immediate visual feedback on touch down, not on touch up.
985. Never use `:hover` styles that stick after a tap on touch devices.
986. Add `touch-action` to prevent scroll interference on custom gesture surfaces.
987. Never disable pinch zoom with `user-scalable=no`.
988. Support keyboard, mouse, touch, stylus, voice, and switch input.
989. Voice control needs visible labels that match accessible names.
990. Support external keyboards on tablets.
991. Make drag and drop operable without dragging, per SC 2.5.7.
992. Give drag operations a keyboard equivalent such as cut and paste or move buttons.
993. Support undo for every drag operation.
994. Allow interruption and cancellation of any gesture mid-flight.
995. Increase target sizes for users with motor impairment through a density setting.
996. Never require precise timing, double-tap speed, or simultaneous inputs.

---

# Part VIII. Data visualisation

## 38. Graphical perception

Cleveland and McGill's 1984 experiments produced the ranking that governs every
chart decision. They identified ten elementary perceptual tasks and measured
accuracy across them, producing an ordering from most to least accurate:
position along a common scale, position along non-aligned identical scales,
length, direction, angle, slope, area, volume, shading, and colour saturation.

The magnitudes matter as much as the order. Position judgements were measured
as 1.4 to 2.5 times more accurate than length and about 1.96 times more
accurate than angle. This is the whole argument against pie charts stated
quantitatively: a pie asks for an angle judgement where a bar asks for a
position judgement, and the position judgement is roughly twice as accurate for
identical data. Heer and Bostock replicated the results by crowdsourcing in
2010 and found the same ordering.

997. Encode the most important quantity with position along a common scale.
998. Use length next, then direction, then angle, then area, and avoid volume entirely.
999. Never encode a precise quantity in area, since area judgements are badly compressed.
1000. If you must use area, scale by area and not by radius or by side length.
1001. Avoid pie charts, since angle is roughly half as accurate as position for the same data.
1002. Never use a pie chart with more than about three slices.
1003. Never use a donut, a 3D pie, or an exploded pie.
1004. Use a bar chart wherever you were about to use a pie chart.
1005. Start bar chart axes at zero, since bar length encodes magnitude.
1006. Line charts may use a non-zero baseline, since they encode change rather than magnitude.
1007. Always label the axis when the baseline is not zero.
1008. Never truncate an axis to exaggerate a difference.
1009. Use horizontal bars when category labels are long.
1010. Sort bars by value unless the categories have an inherent order.
1011. Never sort alphabetically when magnitude is the question.
1012. Use grouped bars for comparison within categories and stacked bars only for part-to-whole.
1013. Stacked bars only allow accurate comparison of the bottom series, so put the important series there.
1014. Avoid stacked area charts for more than about three series.
1015. Use a dot plot or a slope chart instead of a stacked bar when comparing two points in time.
1016. Use small multiples instead of many series on one chart.
1017. Never plot more than about five lines on one chart without interaction.
1018. Label lines directly rather than using a legend, since a legend is a lookup task.
1019. Put the label at the end of the line where the eye already is.
1020. Use a legend only when direct labelling is impossible.
1021. Never use a rainbow colourmap for ordered data.
1022. Use a perceptually uniform sequential ramp with monotonic lightness.
1023. Use a diverging ramp only when there is a meaningful midpoint.
1024. Encode the most important series with the strongest visual weight and grey out the rest.
1025. Show uncertainty when it exists, and never present an estimate as a point.
1026. Never connect points with a line when the x axis is categorical.

## 39. Chart craft

1027. Every chart answers one question, so write the question as the title.
1028. Use a sentence as the title that states the finding, not a label that names the variables.
1029. Remove chart junk: gridlines that are not read, borders, backgrounds, and 3D effects.
1030. Reduce, do not remove, gridlines, and make them lighter than the data.
1031. Never let a gridline sit in front of the data.
1032. Label axes with units.
1033. Reduce the number of axis ticks to those that will be read.
1034. Format axis numbers for humans: 1.2M, not 1200000.
1035. Never rotate axis labels to 90 degrees, and use horizontal bars instead.
1036. Annotate the point the reader is meant to notice.
1037. Show data values directly on the chart when there are few enough.
1038. Give the chart a stated time range and data source.
1039. Use consistent scales across small multiples.
1040. Never use dual y-axes, since the crossing point is an arbitrary artefact of scaling.
1041. Use two charts stacked with a shared x axis instead of a dual axis.
1042. Keep aspect ratio deliberate, since slope judgement depends on it, so bank to 45 degrees for trend reading.
1043. Never use a chart where a single number or a sentence would do.
1044. Never use a chart where a table would be read more accurately.
1045. Use a table when values will be looked up and a chart when the shape is the point.
1046. Sort table rows by the column that matters.
1047. Make every chart accessible: a text summary, a data table, and non-colour encoding.
1048. Give charts an accessible description, not just an image alt.
1049. Make interactive charts keyboard navigable, with values announced.
1050. Never put essential information only in a tooltip.
1051. Test every chart in grayscale and in a colour vision deficiency simulation.

---

# Part IX. Systems, process, and escaping the generated look

## 40. Design tokens and systems

A design system's value is not consistency, which is a side effect. Its value
is that it moves decisions from the moment of use to the moment of definition,
where they can be made once, carefully, by someone with the whole picture. A
token used a thousand times was decided once. A hex value used a thousand times
was decided a thousand times, badly, by whoever was in a hurry.

The failure mode is a system that encodes appearance rather than intent.
`blue-500` tells you what it looks like and nothing about when to use it.
`action-primary` tells you when to use it and can be changed without a
find-and-replace. Systems built on the first kind cannot be re-themed, cannot
support dark mode, and cannot be changed at all.

1052. Name tokens by intent, not by appearance: `surface-raised`, not `grey-100`.
1053. Keep a private primitive layer (the ramps) and a public semantic layer (the intents).
1054. Never reference a primitive token in a component.
1055. Build three tiers: primitive, semantic, component-specific.
1056. Define every token for every theme, so a new theme is a data change.
1057. Never let a component contain a conditional for dark mode, and let the token change.
1058. Give every token exactly one job, and split it when it acquires a second.
1059. Document when to use each token, not just what it equals.
1060. Version the system and communicate breaking changes.
1061. A component with more than about eight props is two components.
1062. Design the component's states before its appearance: default, hover, focus, active, disabled, loading, error, empty, selected.
1063. Every component needs a documented accessible behaviour, not just a visual spec.
1064. Ship the accessible implementation, so consumers cannot get it wrong.
1065. Build on a headless primitive library rather than reimplementing focus management.
1066. Make the correct thing the easiest thing, since developers use what is convenient.
1067. Provide escape hatches, or the system will be forked.
1068. Track adoption and off-system usage, since the exceptions tell you what is missing.
1069. Treat every one-off exception as a bug report against the system.
1070. Audit for near-duplicate values, which are the signature of a system being bypassed.
1071. Keep design tool and code in sync from one source of truth, not by manual mirroring.
1072. Do not add a component until it appears three times.
1073. Delete components nobody uses.
1074. Write the usage guidance where the developer works, not in a separate site.
1075. Include the "when not to use this" section, which is the most-read part of any component doc.
1076. Review the system against real screens quarterly, since drift is invisible from inside.

## 41. Responsive design

1077. Design content-out, not device-in: let the content decide where it breaks.
1078. Use container queries so components respond to their slot, not the viewport.
1079. Prefer intrinsic layout (`auto-fit`, `minmax`, `clamp`) to breakpoint lists.
1080. Use as few breakpoints as the content needs, usually two or three.
1081. Never name a breakpoint after a device.
1082. Design the smallest and largest cases first, since the middle interpolates.
1083. Test at 320px, which is the narrowest viewport still in real use.
1084. Test at 400 percent zoom on a 1280px viewport, which is the WCAG reflow case.
1085. Never require horizontal scrolling for content at any width.
1086. Never hide content on mobile that is available on desktop.
1087. Reordering is fine, but removing is a different product.
1088. Keep the DOM order equal to the visual order at every breakpoint.
1089. Serve appropriately sized images with `srcset` and `sizes`.
1090. Use `aspect-ratio` to reserve space before images load.
1091. Set explicit width and height attributes on images to prevent layout shift.
1092. Lazy-load below-the-fold images, and never lazy-load the hero.
1093. Use `fetchpriority="high"` on the largest contentful element.
1094. Account for safe areas and notches with `env(safe-area-inset-*)`.
1095. Account for the mobile browser's collapsing address bar with `dvh` rather than `vh`.
1096. Test with the on-screen keyboard open, which halves the viewport.
1097. Ensure fixed bottom bars do not cover the focused input when the keyboard opens.
1098. Test in landscape on a phone, which is the most-neglected viewport.
1099. Do not change the interaction model between breakpoints if you can avoid it.
1100. Keep the same information architecture at every size.
1101. Verify every state at every breakpoint, not just the default state.

## 42. Performance as a design decision

1102. Set a performance budget in milliseconds and kilobytes, and treat it as a design constraint.
1103. Measure on a mid-range Android on a slow network, not on your laptop.
1104. Optimise for the metric that matches perception: Interaction to Next Paint for responsiveness.
1105. Largest Contentful Paint under 2.5s, INP under 200ms, CLS under 0.1, as the field thresholds.
1106. Never let a layout shift happen after content is visible.
1107. Reserve space for every element that arrives late, including ads and embeds.
1108. Never insert content above content the user is already reading.
1109. Subset fonts to the characters actually used.
1110. Preload the fonts used above the fold and no others.
1111. Use `font-display: swap` with metric-matched fallbacks to avoid the shift.
1112. Avoid webfonts entirely for dense interface text where a system stack will do.
1113. Compress and format images correctly: AVIF or WebP with a fallback.
1114. Never ship an image larger than its maximum rendered size.
1115. Defer non-critical JavaScript and never block rendering on analytics.
1116. A design that requires 500KB of JavaScript is a design decision, not an engineering one.
1117. Virtualise long lists rather than rendering ten thousand rows.
1118. Paginate or window anything unbounded.
1119. Cache aggressively and invalidate deliberately.
1120. Render something meaningful on the server for the first paint.
1121. Make the perceived start of the interaction immediate even when the work is slow.
1122. Prefetch the likely next route on intent.
1123. Test with the cache empty, which is every first visit.
1124. Test with JavaScript failing, since it does, and decide what the fallback is.
1125. Test on a throttled connection before claiming the design works.
1126. Treat every animation as a performance cost and profile the ones that run often.

## 43. Internationalisation and RTL

1127. Design for text expansion: German and Finnish run 30 to 100 percent longer than English.
1128. Never fix the width of a container to its English content.
1129. Never build a layout that breaks when a label wraps to two lines.
1130. Test every screen with pseudo-localised strings before translation exists.
1131. Never concatenate translated sentence fragments, since word order differs.
1132. Use full sentences with named placeholders as translation units.
1133. Handle pluralisation with proper plural rules, not with `if (n === 1)`.
1134. Never assume a name has a first and last part, or that it fits Latin characters.
1135. Never assume an address format, a postcode format, or that a state exists.
1136. Use locale-aware date, time, number, and currency formatting.
1137. Never hardcode a date format, and never show an ambiguous numeric one.
1138. Store and transmit timestamps in UTC and render in the user's zone.
1139. Show the timezone whenever a time is actionable.
1140. Use logical CSS properties (`margin-inline-start`) so RTL mirrors automatically.
1141. Set `dir` on the document and use `dir="auto"` on user-generated content.
1142. Mirror layout, navigation, and progress direction in RTL, but not clocks, media controls, or physical metaphors.
1143. Do not mirror numbers, code, or phone numbers.
1144. Choose fonts with the script coverage you need, and test them.
1145. Never apply `text-transform` or letter-spacing to non-Latin scripts.
1146. Allow more line-height for scripts with tall ascenders and descenders such as Thai and Devanagari.
1147. Never use text baked into images, since it cannot be translated.
1148. Choose culturally neutral icons and check gestures, animals, and colours for local meaning.
1149. Provide a language selector that is findable without reading the current language.
1150. Name languages in their own language in the selector.
1151. Never infer language from IP address alone, and always let it be overridden.

## 44. Ethics and deceptive patterns

Deceptive design is now a legal category in the EU, the UK, California, and
elsewhere, which means the ethical argument has been joined by an enforcement
one. The design test is simple: would the user be annoyed to discover how this
works. If the pattern only functions because the user does not understand it,
it is a dark pattern regardless of what it is called internally.

1152. Make the cancellation path as easy as the signup path.
1153. Never require a phone call to cancel something bought online.
1154. Never pre-select a paid option, an add-on, or a consent.
1155. Never use a double negative in a consent checkbox.
1156. Make "reject all" as prominent and as few clicks as "accept all".
1157. Never style the declining option as disabled or secondary.
1158. Show the total price including fees at the first price shown, not at checkout.
1159. Never introduce a fee at the last step of a purchase.
1160. Never use a countdown timer that resets, or scarcity claims that are not true.
1161. Never use fake activity notifications.
1162. Never use confirmshaming: the decline option is a neutral verb, not a self-insult.
1163. Never hide the close button on an interstitial, and never delay it.
1164. Never disguise an advertisement as content or as a system message.
1165. Never make an unsubscribe link require a login.
1166. Honour a data deletion request completely and say when it is done.
1167. Default to the privacy-protective setting.
1168. Ask for a permission at the moment it is needed, with an explanation, not on launch.
1169. Never re-ask for a permission the user denied.
1170. Never use nagging repetition to wear down a refusal.
1171. Make the consequence of every destructive action legible before it is taken.
1172. Never obscure the terms that matter in a document nobody reads.
1173. Design for the user's stated goal, not the metric you are compensated on.
1174. If a metric improves because users are confused, that is a regression.
1175. Watch for accessibility being used as an excuse for surveillance or friction.
1176. Write down which patterns you have decided not to use, and why, so the decision survives staff turnover.

## 45. Research and evaluation

1177. Watch someone use it before you argue about it.
1178. Five participants surface most severe usability problems in a given design, so run small studies often.
1179. Five is not enough for quantitative claims, so do not report percentages from five people.
1180. Test tasks, not opinions: what people do diverges from what they say.
1181. Never ask "would you use this", since the answer is meaningless.
1182. Never demo the product and then ask for feedback, since you have taught them the answer.
1183. Give the participant a goal and stay silent.
1184. Test with people who match your actual users, including on device, connection, and expertise.
1185. Test with assistive technology users, not simulations of them.
1186. Recruit for the edge of your audience, since designing for the edge improves the middle.
1187. Run Nielsen's ten heuristics as a cheap expert review before user testing.
1188. Use a cognitive walkthrough for first-use flows specifically.
1189. Instrument the funnel and look at where people stop, not at aggregate satisfaction.
1190. Satisfaction scores are inflated by attractiveness, so never treat them as usability data.
1191. Separate the metric that tells you it broke from the metric that tells you why.
1192. A/B test the decision you are genuinely unsure about, not everything.
1193. Never A/B test something that would be unethical to ship to the losing arm.
1194. Beware of local maxima: A/B testing optimises the current design and cannot find a different one.
1195. Run the test long enough to cover the weekly cycle.
1196. Report effect sizes and confidence intervals, not just significance.
1197. Write down the hypothesis before the test, since post-hoc stories always fit.
1198. Keep a record of what you tried and what failed, since teams re-litigate settled questions.
1199. Re-test after fixing, since fixes create new problems.
1200. Test the failure paths, which are never in the happy-path script.
1201. Read the support tickets, which are the largest free usability study you have.

## 46. Escaping the generated look

Generated interfaces cluster, and the cluster is recognisable. This matters
practically: a design that reads as machine-produced reads as low-effort, and
low-effort reads as untrustworthy. The tells below are current as of this
writing and will move, because they are a function of what preference data
rewards rather than anything intrinsic. The underlying rule is durable even
when the specific list is not: a default chosen because it is a default is
visible as one.

1202. A tracked-out all-caps eyebrow label above every heading is the strongest single tell.
1203. The warm cream background near `#F4F1EA` with a high-contrast serif and a terracotta accent near `#D97757`.
1204. Near-black background with one acid-green or vermilion accent.
1205. Content chopped into identical rounded cards, one border-radius on everything regardless of hierarchy.
1206. The same soft grey shadow `rgba(0,0,0,.1)` under every card.
1207. Gradient washes used as decoration rather than as information.
1208. Numbered markers 01 / 02 / 03 on content that is not a sequence.
1209. Meta strings joined with middle dots: "A · B · C".
1210. Labels built as "WORD — fragment" with a spaced em dash.
1211. Tinted near-blacks such as `#0B0B0B` or `#111` standing in for black.
1212. A monospace face for small data labels with no data reason.
1213. An arrow character appended to every link and button label.
1214. Accenting exactly one word in a headline in italic, bold, or a different colour.
1215. Fade-and-slide-up entrance animation on every section as it scrolls into view.
1216. Hover transitions with a scale transform on every card.
1217. Three feature columns with an icon, a two-word heading, and two lines of body copy.
1218. A hero of one big number with a small label, supporting stats, and a gradient accent.
1219. Unnecessary typographic labels floated above content blocks.
1220. Perfectly even spacing everywhere, with no rhythm and no emphasis.
1221. Every one of these is legitimate for some brief, and none of them is legitimate as a default.
1222. The test: would you arrive here from a different brief? If yes, it is a default, not a choice.
1223. Spend boldness in one place and keep everything around it quiet.
1224. Derive the visual direction from the subject matter, since that is where distinctiveness comes from.
1225. A design for children's toys and a design for a bond trading desk should share nothing but the accessibility floor.
1226. Use the real content, since lorem ipsum hides every layout problem that real text creates.
1227. Design with the longest real string, the shortest, and the empty case.
1228. Remove one thing before shipping, per Chanel, and see whether it was missed.

## 47. Craft details that compound

1229. Set `text-wrap: balance` on headings so the last line is not one word.
1230. Set `scroll-behavior: smooth` only with `prefers-reduced-motion` respected.
1231. Add `scroll-margin` to every anchor target.
1232. Use `overscroll-behavior: contain` on scrollable panels so the page behind does not scroll.
1233. Style the scrollbar only if you can keep it discoverable and accessible.
1234. Never hide a scrollbar on a scrollable region without another affordance.
1235. Set `::selection` colours that meet contrast.
1236. Style the `:focus-visible` ring once, globally, and let components inherit it.
1237. Set `caret-color` where the background makes the default invisible.
1238. Use `accent-color` so native checkboxes and radios match the brand cheaply.
1239. Set `color-scheme` so scrollbars and form controls match the theme.
1240. Use `tabular-nums` on any number that updates in place, so it does not jitter.
1241. Use `font-variant-numeric: tabular-nums` on timers and counters.
1242. Set `min-height: 0` on flex children that need to scroll.
1243. Use `:has()` for parent-state styling rather than adding classes in JavaScript.
1244. Prefer `gap` to margins, everywhere it works.
1245. Use `aspect-ratio` rather than padding-top hacks.
1246. Use `clamp()` for fluid values with real bounds, never unbounded `vw`.
1247. Add `-webkit-tap-highlight-color` deliberately rather than leaving the default flash.
1248. Prevent iOS input zoom by never setting an input font-size below 16px.
1249. Set `autocapitalize`, `autocorrect`, and `spellcheck` appropriately on each field.
1250. Add `enterkeyhint` so the mobile keyboard's action key says the right thing.
1251. Use `loading="lazy"` and `decoding="async"` on non-critical images.
1252. Give every interactive element a transition on the properties that change, and no others.
1253. Set transition durations on the specific properties, not on `all`, which animates unexpected things.
1254. Add a subtle inner border to images so light images do not float on light backgrounds.
1255. Round the corners of an image inside a card to the concentric inner radius.
1256. Give a truncated string a `title` or a tooltip, and never truncate an identifier.
1257. Test every screen with a very long name, a very short one, and one in another script.
1258. Take a screenshot of every state and look at them side by side, since problems appear in comparison.

## 48. The bar

1259. Would a person who uses this every day for a year still like it.
1260. Does every element earn its place, or is it there because the template had one.
1261. Can a person who cannot see colour, cannot use a mouse, and cannot see fine detail complete the primary task.
1262. Does the first screen answer what this is and what to do next.
1263. Does the interface tell the truth about what the system is doing.
1264. Is the most common action the easiest one.
1265. Is the most dangerous action the hardest one.
1266. Is there exactly one obvious next step on every screen.
1267. Would you be able to explain every design decision to the person paying for it.
1268. If you removed the brand, would anyone know whose product this is.
