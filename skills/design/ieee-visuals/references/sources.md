# Sources

Checked 2026-12-28 unless noted.

**Where the method comes from.** Two versions of the same figures for the OctaviuX README (https://github.com/tamim1089/OctaviuX), drawn on 27 December 2026. The first had correct numbers, a default font and boxes with only words, and was rejected as cheap. The second kept the facts and put real signals inside each block, the decision rule on the data, and 252 tried settings around the chosen one. The method in SKILL.md is what changed between them. That is one project and one reader's judgement, so treat it as a strong habit and test it on your own readers.

**IEEE rules**
- IEEE Transactions template, "TRANS-JOUR", copy at https://www4.comp.polyu.edu.hk/~edoc06/TRANS-JOUR.pdf. Read. Axis labels use words with the unit in brackets, "Magnetization (A/m)". Figure labels are about 8 to 12 point. This is an older copy, and it gives 3.45 in for one column.
- IEEE Author Center, "Resolution and Size", https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/. Seen only through a search summary, because the site blocked the download: 3.5 in and 7.16 in widths, over 600 dpi for black line art and over 300 dpi for colour. Open it before a real submission.

**Why it works**
- J. Mackinlay, "Automating the Design of Graphical Presentations of Relational Information", ACM Transactions on Graphics 5(2), 1986. https://courses.ischool.berkeley.edu/i247/f05/readings/Mackinlay_APT_TOG86.pdf. Selected passages read. Expressiveness asks whether a graphic can express the desired information. Effectiveness asks whether it uses the medium and human vision well.
- J. Larkin and H. Simon, "Why a Diagram is (Sometimes) Worth Ten Thousand Words", Cognitive Science 11, 1987. https://mechanism.ucsd.edu/bill/teaching/F12/cs200/Readings/larkin.whyadiagramissometimesworth.1987.pdf. Selected passages read. Diagrams group information that is used together, which saves search. The authors also warn that nothing ensures the easy inferences are useful ones. This is the reason for a picture inside the block instead of a separate plot.
- C. Shannon, "A Mathematical Theory of Communication", 1948, for the ideal code length in the example. From memory.

**Not tested.** No reader study was run on these figures. The size limits in the script (7.5 px on a screen, 16 pt on a slide) are working values.
