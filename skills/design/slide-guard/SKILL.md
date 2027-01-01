---
name: slide-guard
description: Use when making, editing or reviewing slides in any project (Slidev decks, *slides*.md, a .md in a slides/ folder, or their CSS). Lints the source, renders PNGs, and has you answer a 15-question checklist against the rendered images. Repeat until clean, at least twice.
---

# Slide guard

Long rule files get skipped. So every rule that code can check lives in `lint.mjs`, and the rest is a short checklist you answer while looking at the rendered PNG, not the source.

## Why rules get skipped

- With 500 instructions at once, the best models followed 68% of them, and earlier ones won (primacy bias). [Jaroslawicz et al. 2025](https://arxiv.org/abs/2507.11538)
- Models use the start and end of a long context best and the middle worst. A rule on line 600 of a skill file is the one that gets dropped. [Liu et al. 2023](https://arxiv.org/abs/2307.03172)
- Without outside feedback, self-correction did not help on reasoning and sometimes made answers worse. [Huang et al. 2023](https://arxiv.org/abs/2310.01798)
- A survey found self-correction works when the feedback comes from a reliable outside source, such as tools or verifiers, not from the model judging itself. [Kamoi et al. 2024](https://arxiv.org/abs/2406.01297)
- Checking output with tools and then fixing it improved results. [CRITIC, Gou et al. 2023](https://arxiv.org/abs/2305.11738)
- Yes/no checklists raised agreement between an LLM judge and humans from 46.4% to 52.2%. Refining against a checklist gave +7.8 points on LiveBench reasoning. [TICK, Cook et al. 2024](https://arxiv.org/abs/2410.03608)
- Splitting a task into parts, and handing some parts to symbolic tools, beat one big prompt. [Decomposed Prompting, Khot et al. 2022](https://arxiv.org/abs/2210.02406)
- Generate, get feedback, refine: about 20% better on average across 7 tasks. [Self-Refine, Madaan et al. 2023](https://arxiv.org/abs/2303.17651)
- Slides written as code and then refined came out better than one-shot slides. [AutoPresent, Ge et al. 2025](https://arxiv.org/abs/2501.00912)
- So here: code checks what it can, a short checklist covers the rest, the checklist is answered against the render, and the loop runs at least twice.

## The loop (at least two full rounds)

1. **Lint.** Run `node ~/.claude/skills/slide-guard/lint.mjs deck.md` and fix every error. The hook already runs this after each Write, Edit or MultiEdit on a deck or its CSS. It says nothing when there are no errors.
2. **Export.** Run `~/.claude/skills/slide-guard/check.sh deck.md`. It lints, exports PNGs with the deck's own Slidev, checks the PNGs, builds `contact.png` and prints the paths.
3. **Look.** Open every PNG with Read. Judge the render, never the source.
4. **Checklist.** Answer all 15 questions below. Each answer is "yes" or "no" plus a place, such as "slide 2, figure, x-axis".
5. **Fix** every "no", then go back to step 1.

Stop only when a full round gives 0 lint errors and 15 yeses. In the final report, give:
- the lint result;
- any warnings you kept, and why;
- the checklist answers;
- every item the project marks non-compliant, such as Unda's "colour non-compliant" logo.

**Order of the slides.** Read the titles in a row. Each title should start from something the slide before it gave. `thematic-progression` has the table for checking this.

## Judgment checklist (answer against the PNG)

1. **One job.** Can you say what this slide teaches in one sentence, and does everything on it serve that?
2. **Title.** Does the title state the finding or the topic in plain words, with its number where there is one?
3. **Numbers.** Does every number match its source (report, data file, measurement), with its unit?
4. **Evidence.** Does every result carry its state (measured, modelled, simulated, hypothesis) right next to it? And does nothing modelled look like a field measurement?
5. **Figures.** Does each figure show real data or exact geometry, with axis values, units and direct labels? Is nothing hand-drawn passing as data?
6. **Legible.** Can you read every piece of text at contact-sheet size, with nothing tiny, faded or grey?
7. **Render.** Is nothing overlapping, clipped or off the slide? Is nothing raw on screen (Markdown, HTML tags, `$…$`, a broken image)?
8. **Hierarchy.** Within 3 seconds, do you see the title and then the one key number or figure?
9. **No decoration.** Does every line, box, icon, label and colour have an information job?
10. **Drawing in its place.** Does the illustration get less attention than the information?
11. **Layout.** Does it avoid template looks (centred hero, card grid, reflex left-text/right-picture) and empty "premium" space?
12. **Brand.** Is the mark the official asset, small, not rotated, cropped or recoloured, and quieter than the title? Is the project's spelling right?
13. **Copy.** Is every sentence literal and concrete, with no metaphor, slogan or filler? Would deleting any sentence lose a fact?
14. **Greyscale.** Does it still read without colour, so colour is never the only signal?
15. **Authored.** Would the project's own rule file pass it? Does it look made by a person for this project, not like a generic AI deck?

## What the lint checks (`node lint.mjs --list`)

- **Copy:**
  - 84 banned words;
  - 33 performative patterns from `brand/slides/harvest.md` (unda repo), including "X, not Y", "X becomes Y", "the first limit", personification, em dashes and semicolons;
  - an h1 over 62 characters;
  - more than 45 body words on a slide;
  - emoji.
- **Type:**
  - contrast below 4.5:1 for body text and 3:1 for large text, computed through the CSS cascade, opacity and background;
  - text opacity below 1;
  - grey text;
  - letter-spacing below −0.03em;
  - heading weight above 600;
  - ALL-CAPS words of 4 or more letters (an acronym list is allowed);
  - `text-transform: uppercase`;
  - the fonts Inter, Roboto, Space Grotesk, Montserrat and Poppins;
  - mono on ordinary text (p, h1–h3, li, page numbers);
  - serif text, if the project bans it;
  - text too small for the canvas;
  - line-height below the font size.
- **Slidev pitfalls:**
  - the default `p` line-height of 24px and `h1` line-height of 40px beating your CSS;
  - `h1 + p { opacity: .5 }`;
  - h6 styling;
  - blank lines, `$math$` or Markdown inside HTML;
  - `../` asset paths;
  - `/asset` files missing from `public/`;
  - `:root` inside a slide `<style>`.

  The lint loads `style.css`, `styles/index.css` and its imports, and `layouts/*.vue`, including scoped `:deep()` rules.
- **Figures:**
  - bezier `C/S/Q/T` paths in an element called plot, chart, graph or data with no `data-source`;
  - a missing data file;
  - no numeric x or y tick labels;
  - SVG text outside its viewBox.
- **Evidence:** SOURCE, MODELLED or SIMULATED in a header, footer or meta line (warning).
- **Project overlay:**
  - allowed palette;
  - banned colours (CIEDE2000 < 10);
  - body ink colour;
  - spelling;
  - wordmark font must differ from the title font;
  - the official logo file's colour, measured from the PNG.
- **Rendered PNGs** (`--png dir`, run by check.sh):
  - a blank slide;
  - content touching the edge;
  - banned colour, with its location;
  - PNG count against slide count.

The checklist covers what the lint cannot see: wrong numbers, weak claims, hierarchy, decoration and taste.

## Project rules

The lint merges `rules.base.json` with the nearest `.slide-rules.json` above the deck (for Unda, `/home/hex/unda/.slide-rules.json`):
- arrays are joined;
- objects merge;
- a project changes a rule's level with `"severity": {"rule.id": "warn" | "off"}`. For one pattern, use `"copy.performative.<id>"`.

## Notes

- **Files never linted:** rulebooks, because they hold BAD examples on purpose. These are `harvest.md`, `PLAN.md`, `SKILL.md`, `README.md` and `*rules*.md`. Any file with `<!-- slide-guard: off -->` is also skipped. `--force` lints any file anyway.
- **The hook:** `~/.claude/settings.json` has a PostToolUse hook on `Write|Edit|MultiEdit` that runs `lint.mjs --hook`.
  - When the deck has errors, it exits 2 and prints only the errors, which Claude sees.
  - Otherwise it exits 0 with no output.
  - Warnings are shown by the full lint and by check.sh.
- **Merges:** the harvest lists are merged into `rules.base.json`. When harvest.md changes, merge its section C JSON again: copy `banned_words` into `bannedWords` and `performative_regex` into `performative`, and dedupe by id.
- **Known gaps:**
  - text inside Vue components (`<PaperObject>`) and pre-rendered images is not read;
  - contrast over images or gradients is not computed;
  - the regexes give warnings on some plain sentences, like "6 dB, not 3 dB". Read a warning before you obey it.
