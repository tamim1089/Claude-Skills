---
name: club-workshop-deck
description: Build the slide deck for an ADU club workshop (AI Engineering Club, Cybersecurity Club) in Slidev, the way the owner signed off on for workshop 1 (Pavlov / Rescorla-Wagner, 13 Nov 2026). Use when making or fixing workshop slides, a teaching deck, or its PDF. Covers the teaching sequence, the research-backed task moves, original visuals, literal wording, the logo bar, the pixel type and chart style, numbers from code, and the look-at-the-render loop.
---

# Club workshop deck

The working example is `~/University/AIHackathon/workshops/01_learning_from_surprise/`. Copy its files instead of starting from nothing:

| File | What it does |
|---|---|
| `rw.py` | computes every number in the deck and checks the run-of-show numbers ("all match") |
| `gen_figs.py` | draws every computed figure from `data/*.json` and inlines it into `slides.md` between `<!-- fig:NAME -->` markers |
| `global-top.vue` | the navy logo bar on every slide |
| `layouts/photo.vue` | photo on one half, text on the other, below the bar |
| `components/CardRun.vue` | a timed card task that also prints as a full sequence in the PDF |
| `styles/index.css`, `pixel/palette.json`, `pixel/PIXEL_SYSTEM.md` | the type, colour and chart rules |
| `SOURCES_READ.md` | every claim, its source with page, and its status |

Load these with it: `slide-guard` (the lint and render loop), `workshop-teaching` (run of show), `humanizer` (wording).

## 1. Think before any slide

- Write the spine in 4 to 6 numbered steps: the old view, the anomaly that breaks it, the fix, where else the fix shows up, the limit. If you can't, you don't understand the topic yet.
- Read the primary sources in full and take quotes and numbers with page numbers. The best details are usually in the original: Kamin's own word "block" (1967 report, p. 5), Pavlov's 11 drops in 45 seconds (Lecture II, p. 22).
- Every number on a slide comes out of a script (`rw.py`), so a typo in a slide can be caught by rerunning it.

## 2. Build from the ground up, indirectly

First years aren't stupid; they need the concrete thing before the symbol.

1. An experience they have in the room (the clap, the doctor cards).
2. Real evidence from the original source (photo, quote, measured number).
3. A concrete picture they can count, such as a 10×10 grid where each square is 0.01.
4. They work the rule in the picture themselves ("3 of every 10 green squares turn navy").
5. Only then name the symbols, one per click, each pointing at something they already counted.

## 3. Task moves that held up in the research check (13 Nov)

Use these, in this order of strength. The evidence table is in the example's `SOURCES_READ.md`.

- **Written prediction before each reveal.** Every student writes an answer, then sees the right one at once (Richland, Kornell and Kao 2009: 75% vs 56% recall). A show of hands is weaker.
- **Fixed order of steps, prepared answers.** Two hints per compute slide, each on its own click. The presenter notes list the expected wrong answers, the question to ask for each, and the computed answers.
- **One erroneous worked example, with the wrong row highlighted.** Build it from the most common mistake ("3 of every 10 of all squares"). An open-ended hunt overloads beginners (2025 review of 40 studies).
- **Written changed case after a reveal** ("with 6 of every 10, sooner or later?"), with the computed answer in the notes.
- **Pair step where the listener asks one "why"**, and an exit ticket line for "one thing still unclear". These are cheap heuristics with weak evidence (ICAP, Chi and Wylie 2014).
- Skip tutor-bot ideas with no data behind them (learning-by-teaching bots, "Socratic middleware").

## 4. Wording on the slides

- Titles: the finding or the task as one plain sentence, 62 characters or fewer, with its number. Task slides keep the question; the answer comes on a click.
- Literal statements only. Cut metaphors and slogans, and cut objects that "take", "turn into" or "become": "the light can only take mint pixels" became "With two signals, surprise = λ − (V metronome + V light)".
- Name the person or dog when the source does (one of Pavlov's dogs, "possibly Baikal").
- Callbacks belong on screen, not only in the notes: the missing clap, the room's own vote counts.

## 5. Visuals

- Use the original photos and figures as they are. Don't pixelate, dither, recolour or redraw them. Crop paper figures from the PDF at 150 to 300 dpi.
- Find photos with licence data: Wikimedia Commons API (Wellcome Collection is CC BY 4.0; Stanford 1963 photos are public domain). Credit CC BY-SA authors on the slide.
- Computed charts and grids follow the pixel system: 4 px unit, Bresenham steps, square dots, crisp edges, 6 colours. Mint means surprise only.
- Type: Jersey 15. Pixelify Sans draws 5 like S (".45" read "0.4S"); render candidate fonts and check digits before choosing.
- No empty slides. If a slide is mostly white space in the PDF, give it its real object (all 14 meals face-up, the six clap beats, option cards).

## 6. Logos

- A navy bar (76 px) on every slide, via `global-top.vue`: club logo top-left, ADU negative logo top-right (ADU Brand Guidelines v2.0 p. 5). Content starts below it.
- The club logo text is unreadable when stacked; use the horizontal version `public/logo_aiec_white_lockup.png`, built from the official logo's own pieces at 2400 dpi.

## 7. Check and ship

1. `python3 rw.py && python3 gen_figs.py`, then the slide-guard lint. Fix every error.
2. Run `~/.claude/skills/slide-guard/check.sh slides.md` in the background. Look at every PNG at full size, not only the contact sheet; text clipped at the bottom edge is the most common fault.
3. Count slides against the request before reporting. The PNG folder also holds `contact.png`, so don't count files.
4. PDF: `slidev export slides.md --output <name>.pdf` in the background. The PDF shows every click revealed, so present tasks from the live deck (`slidev slides.md --port 3030`). Components check `useNav().isPrintMode` to print a useful page.
5. Report what was checked, what is inferred, and what is still open, in plain words.

## 8. Companion skill

Load `engineer-scientific-slides` with this one for slide-type recipes (worked example, find the mistake, change one condition, closing slides), the research-to-deck workflow and `scripts/research.py` (Crossref and OpenAlex search, reviewed PDF downloads). The example deck uses its frame rule: one slide count, bottom-right, from the per-slide layer `slide-top.vue`.
