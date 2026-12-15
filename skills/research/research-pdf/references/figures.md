# Figures

## When a figure earns its place

- The text refers to it and says what to look at.
- It shows a structure or a result faster than prose could: an architecture, a protocol flow, a threat model, a measured comparison.
- One figure per idea. If two figures from different papers show the same thing, keep the clearer one.

Leave out logos, decorative diagrams, ASCII art, and figures that illustrate a catalogue rather than a step.

## Figures from papers

1. Put the paper PDFs in a folder that is **not** under public version control (the papers are copyrighted).
2. Run `python3 scripts/extract_figs.py --papers papers --out figs_raw`. It finds "Figure N" / "Fig. N" captions, takes the union of vector drawings and images between the previous caption (or the top of the page) and this caption, and crops at 220 dpi. `figs_raw/index.json` lists every crop with its paper, page and caption.
3. **Look at every crop you plan to use.** Common failures:
   - a two-column paper where the crop takes only one column;
   - a crop that includes body text above the figure;
   - a figure so small it is unreadable.
4. Re-crop by hand:
   - by page and coordinates: `--pdf paper.pdf --page 3 --clip 60,90,540,420`;
   - by text: `--find "Figure 2:"`, which crops the region above that text on the page where it occurs.
5. **Caption:** what the figure shows, in one sentence, then "From <paper>, Fig. N." Put the citation in the caption.
6. **Text:** tell the reader what to look at ("the network observer box keeps a residual timing leakage"). Do not narrate how you found the figure.

## Figures from our data

- Generate them from the result files with a committed script (`scripts/fig_<name>.py`), so the figure changes when the data changes.
- Use a serif font matching the document, label the axes with units, and place legends where they cover no data (`ncol=2, loc="upper center"` plus headroom in `ylim`).
- Put the conditions in the caption: simulated or measured, seeds, parameters.
- After drawing, open the PNG and look at it before putting it in the document.
- When the numbers change, regenerate the figure and re-run the numbers gate.

## Side-by-side figures

Use two `minipage`s inside one `figure[H]` with separate `\caption`/`\label`, widths summing to below 1.0 (for example 0.40 and 0.56 with `\hfill`).
