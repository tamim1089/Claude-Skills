---
name: workshop-teaching
description: >
  How to plan and teach a live, hands-on workshop (security, AI, any technical field) using
  proven learning research: productive failure, contrasting cases, prediction, retrieval,
  spacing, interleaving, worked examples, cognitive apprenticeship and the hypercorrection
  effect. Contains 100 teaching steps covering direct and indirect, internal and external
  teaching, from design to the months after the session. It ends with how to compress a field
  into a few rules students keep. Use when designing a workshop, a lesson sequence, a CTF meant
  to teach, or a year-long club curriculum. For slide layout, use teaching-and-slides and
  slide-guard instead.
---

# Workshop teaching

The idea behind this skill: students learn a field by struggling with real material first, comparing cases, getting surprised, and only then hearing the rule. They keep it when they're asked to pull it out of memory again weeks later, mixed in with other things.

Every step below cites its evidence. A step with no source is labelled (practice) and is common teaching craft, not a research finding.

## Sources (all real, checked)

| Key | Source | What it shows |
|---|---|---|
| PF | Kapur 2008, *Cognition and Instruction*. Sinha & Kapur 2021, *Review of Educational Research* (53 studies, 166 comparisons) | Students who try a problem *before* being taught understand the concept better than those taught first |
| TFT | Schwartz & Bransford 1998, "A Time for Telling", *Cognition and Instruction* | Students who analyse contrasting cases first learn far more from a lecture given afterwards |
| AE | Gentner, Loewenstein & Thompson 2003, *J. Educational Psychology* | Comparing two cases side by side beats studying them separately. Studying cases one at a time was no better than no training |
| TE | Roediger & Karpicke 2006, *Psychological Science* | Being tested beats re-studying for long-term memory |
| DUN | Dunlosky et al. 2013, *Psychological Science in the Public Interest* | Practice testing and spaced practice have the highest utility. Rereading, highlighting and summarizing have low utility |
| SP | Cepeda et al. 2006, *Psychological Bulletin* | Spacing practice over time beats massing it |
| IL | Rohrer & Taylor 2007, *Instructional Science* | Mixing problem types (interleaving) beats blocking them |
| PT | Richland, Kornell & Kao 2009, *J. Experimental Psychology: Applied* | Trying to answer before learning, even when wrong, improves learning (pretesting) |
| HC | Butterfield & Metcalfe 2001, *J. Experimental Psychology: LMC* | Errors made with high confidence are the ones corrected best when the answer is revealed |
| CUR | Loewenstein 1994, *Psychological Bulletin* | Curiosity comes from a known gap in knowledge |
| PI | Crouch & Mazur 2001, *American Journal of Physics* | Vote, discuss with a neighbour, vote again: conceptual gains |
| POE | White & Gunstone 1992, *Probing Understanding* | Predict, observe, explain |
| CC | Posner et al. 1982, *Science Education* | A misconception changes only when it is made visible and fails |
| CLT | Sweller 1988, *Cognitive Science*. Sweller & Cooper 1985 | Working memory is small. Worked examples help beginners |
| ER | Kalyuga et al. 2003, *Educational Psychologist* | What helps beginners (worked examples) can hurt experts. Fade support |
| SE | Chi et al. 1994, *Cognitive Science* | Explaining to yourself while studying improves understanding |
| GEN | Slamecka & Graf 1978, *J. Exp. Psych: HLM* | People remember what they generate better than what they read |
| DD | Bjork 1994, in *Metacognition* (MIT Press) | Difficulties that slow learning now can improve it later |
| CA | Collins, Brown & Newman 1989, in *Knowing, Learning, and Instruction* | Cognitive apprenticeship: show your thinking out loud, coach, then fade support |
| SC | Wood, Bruner & Ross 1976, *J. Child Psychology and Psychiatry* | Scaffolding: support at first, removed step by step |
| CF | Fyfe et al. 2014, *Educational Psychology Review* | Concreteness fading: real objects first, then pictures, then symbols |
| DC | Paivio 1986. Mayer, *Multimedia Learning* | Words plus a matching picture beat words alone. Cut decoration |
| DP | Ericsson, Krampe & Tesch-Römer 1993, *Psychological Review* | Expertise comes from focused practice on weaknesses, with feedback |
| LBT | Nestojko et al. 2014, *Memory & Cognition* | Expecting to teach the material improves learning it |
| TC | Meyer & Land 2003 | Threshold concepts change how the learner sees the whole field |
| VT | Marton & Booth 1997, *Learning and Awareness* | People notice a feature only when it varies while everything else stays the same |
| SL | Lave & Wenger 1991, *Situated Learning* | People learn by joining a community's real practice |
| FP | Merrill 2002, *Educational Technology Research and Development* | First principles: real problem, activate prior knowledge, demonstrate, apply, integrate |
| NAR | Willingham 2004, *American Educator* | Stories are remembered better than other formats |
| CTF | Švábenský et al. 2021, *Computers & Security* (arXiv 2101.01421) | 15,963 CTF writeups. CTFs teach crypto and networks but neglect human aspects (social engineering, awareness) |

## The 100 steps

### A. Design before the room (1-20)
1. Write the one ability students gain, as a thing they can do on a real object. Example: "decide if a voice note is AI and say why". (FP)
2. Pick a real problem from the last 2 years as the spine of the session. (FP, SL)
3. Find the field's threshold concept for this topic: the idea that changes how they see everything else. (TC)
4. Write down the misconception students arrive with. Example: "fake voices sound robotic". (CC)
5. Design a moment where that misconception fails in front of them. (CC, HC)
6. Collect at least two contrasting cases that differ in one key feature only. (AE, VT)
7. Hold everything else constant between the cases, so the one difference stands out. (VT)
8. Write the problem students attempt *before* any teaching. (PF, TFT)
9. Make that problem solvable in several imperfect ways, so attempts differ. (PF)
10. Prepare the canonical solution to show *after* their attempts. (PF)
11. Prepare one worked example for beginners and remove it for students who already have the skill. (CLT, ER)
12. Cut every slide, word and tool not needed for the one ability. (CLT, DC)
13. Pair every explanation with one real figure or object that shows the same thing. (DC)
14. Order representations from concrete to abstract: the real sample, then a picture of the data, then the number, then the formula. (CF)
15. Prepare 3 questions students answer from memory at the end. (TE)
16. Plan which earlier workshop's skill comes back inside this one. (SP, IL)
17. Plan a final task in a domain students haven't seen, to test transfer. (AE)
18. Decide what counts as a right answer, so feedback is objective. (DP)
19. Test the whole hands-on part yourself on real data. Drop any check that doesn't work. (practice)
20. Time each block with a stopwatch in rehearsal. (practice)

### B. The opening: create the gap (21-35)
21. Open on a real sample, not a title slide. Play the clip, show the email. (NAR, CUR)
22. Ask one question students can't answer yet but badly want to. (CUR)
23. Make everyone commit to an answer: vote or write it down. (PT, PI)
24. Ask for confidence 1-5 next to the answer. (HC)
25. Do not reveal the answer yet. Keep the gap open. (CUR)
26. Tell the true story behind the sample in under 2 minutes: who, when, the money lost. (NAR)
27. Name what is at stake for *them*: their mum's phone, their bank login. (practice)
28. Show the class's vote split. Disagreement creates the need to find out. (PI)
29. Ask what evidence would settle it. Collect their ideas on the board. (GEN)
30. Keep their ideas. You will test them later. (GEN, CC)
31. State the one ability they will have by the end, in one plain line. (FP)
32. Skip the agenda slide; the problem is the agenda. (CLT)
33. Skip definitions at the start; they come after the struggle. (PF, TFT)
34. Get hands on keyboards by minute 10. (practice)
35. Seat people in pairs: one drives the keyboard, one checks. (PI, practice)

### C. The struggle: they do it first (36-55)
36. Give the raw sample and a minimal tool. Example: a clip and a function that plots a spectrogram. (PF)
37. Ask them to find any difference between real and fake on their own. (PF, GEN)
38. Let them fail for a while. Walk the room and don't give answers. (PF, DD)
39. When stuck, ask a question rather than giving a hint. Example: "what's in the pauses?" (SC)
40. Ask each pair to write down their best rule, even if wrong. (GEN, SE)
41. Put two cases side by side and ask what's different. (AE)
42. Let them change one variable and watch the result. (VT)
43. Have them predict the output before every run. (POE)
44. After every run, have them explain the gap between prediction and result in one sentence. (POE, SE)
45. Collect 3-4 different student rules on the board. (PF)
46. Test each student rule on new samples in front of everyone. (CC)
47. Let a confident wrong rule fail publicly and kindly. That is where the strongest learning happens. (HC)
48. Praise the reasoning of good failed attempts, not just correct ones. (PF, practice)
49. Ask: "which rule survived, and why?" (SE)
50. Keep this block at about half the session. (PF)
51. If most pairs are lost after 10 minutes, give one worked example, then return to the task. (CLT, ER)
52. If a pair finishes early, give a harder sample, not a new topic. (DP)
53. Use real data, not toy data, whenever possible. (SL)
54. Keep one shared notebook so everyone sees the same numbers. (practice)
55. Note which wrong rules came up. They go into next year's design. (practice)

### D. Name it: the telling comes after (56-65)
56. Now give the expert method, naming how it differs from the class's rules. (TFT, PF)
57. Name the concept only now, attached to what they already saw. (TFT)
58. Show the expert's thinking out loud on one new sample, including doubts. (CA)
59. Show the one figure that holds the whole idea. (DC)
60. Show the source and the real numbers, with where each number came from. (practice)
61. Give the formal version (formula, rule) last, as a summary of what they found. (CF)
62. Connect it to one earlier workshop: "this is the same move as…" (AE, SP)
63. Ask one student to re-explain it to the room in their own words. (SE, LBT)
64. Correct gently and precisely; leave nothing vague. (practice)
65. Keep the telling short, under 10 minutes. (CLT)

### E. Break it and transfer (66-80)
66. Switch roles: students become the attacker and try to beat their own check. (practice)
67. Show the check dying, for example when the attacker adds room noise. (CC)
68. Ask which other check survives, and why it is harder to fake. (SE)
69. Combine checks and show that independent evidence beats any single clue. (practice)
70. Put in a base rate: if fakes are rare, how often is an alarm wrong? Compute it. (practice)
71. Give a sample from a new domain with the same structure. Example: from audio to an email header. (AE)
72. Ask them to find the parallel themselves before you name it. (AE, GEN)
73. Mix problem types from earlier sessions into this one. (IL)
74. Give a sample where the right answer is "can't tell". Teach that uncertainty is a valid verdict. (practice)
75. Have them write down what evidence they would need to be sure. (SE)
76. Run a short timed round: verdicts on 5 new samples, scored. (TE, DP)
77. Show each pair's score against the class's opening vote. (practice)
78. Have them name their single biggest mistake of the day. (DP)
79. Let them design a sample to fool the next pair. (GEN)
80. Swap samples and solve each other's. (LBT)

### F. Compress the field into rules (81-90)
81. Ask the class to state the day's rule in one plain sentence before you do. (GEN)
82. Compare their sentence with the expert rule; keep the better one. (practice)
83. Check the rule is actionable: it says what to *do*, not what to believe. (practice)
84. Check the rule holds in the transfer case too. (AE)
85. Link it to the year's running list of field rules. (SP)
86. Show where the rule breaks, its limits. (CC)
87. Keep the list short: a field compresses to a handful of rules plus many cases. (AE, TC)
88. Every rule must come with two cases that taught it. (AE)
89. Don't turn rules into slogans; keep them plain and testable. (practice)
90. Write the rule on the wall or the club channel where they see it again. (SP)

### G. Indirect teaching: what they absorb without being told (91-96)
91. Show how you check a claim yourself: look up the source live and say when you're unsure. (CA)
92. Treat being wrong as normal by sharing your own wrong guess first. (practice)
93. Invite one practitioner to show 10 minutes of their real work. (SL, CA)
94. Use real tools and real formats the field uses (`.eml`, `.wav`, `pcap`). This is joining the practice. (SL)
95. Give roles with real names (analyst, attacker, reviewer); identity drives effort. (SL)
96. Let a strong student teach a segment next time, telling them in advance. (LBT)

### H. After the room: make it last (97-100)
97. Two to seven days later, post 3 questions from memory in the club channel. (TE, SP)
98. In the next workshop, open with one sample from the previous one. (SP, IL)
99. Once a semester, run a mixed CTF where each flag needs a different workshop's skill. (IL, TE)
100. Collect which items students got wrong and redesign those parts first. (DP)

## The workshop shape these steps produce

1. Real sample + vote + confidence (B)
2. Struggle in pairs, with their own rules (C)
3. Contrast two cases, then name it (C, D)
4. Break it as the attacker (E)
5. New domain, same rule (E)
6. One plain rule, linked to the year list (F)
7. Retrieval days later (H)

## Checks before teaching
- Is there a moment where a confident belief fails? If not, add one. (HC, CC)
- Do students attempt before being told? (PF)
- Are there at least two cases compared side by side? (AE)
- Is there a transfer case from another domain? (AE)
- Does an earlier skill come back? (SP, IL)
- Is every number sourced or measured? (practice)
- Does the session fill a gap CTFs usually ignore (human aspects)? (CTF)
