---
name: awesome-design
description: >-
  A curated library of production-ready DESIGN.md system prompts organised by aesthetic
  family (brutalist, cinematic, data-dense, editorial, glass, indie, playful, terminal,
  warm, remix), each inspired by a real brand's visual language. Use when building or
  redesigning a UI/website and you want a strong, opinionated, non-generic aesthetic
  direction rather than a templated default — pick a family, load its DESIGN.md, and design
  to it. Also provides remix recipes for blending two brand languages and an audit prompt
  for reverse-engineering a live site's design.
---

# awesome-design

A library, not a generator. It gives the *aesthetic direction* — the tokens, the rules, and
the reasons — that keep a design from looking like a default. Source:
`github.com/rohitg00/awesome-claude-design`.

## When to use

Reach for this whenever a task involves building or reshaping a web UI and the choice of
*visual identity* is open. It answers "what should this look like, specifically, and why" —
which fonts, which greys, which spacing logic, which border treatment — before a line of code
is written. Pair it with `screenshot-to-code` (to match an existing look), `taste` (to
reverse-engineer a URL's taste), and `web-design-guidelines` (to audit the result).

## How to use it

1. **Pick a family** that fits the brief. The families live in `design-md/<family>/`:

   | Family | Feel |
   |---|---|
   | `editorial` | Grayscale, geometric, type-and-geometry carry it. Linear / Vercel. |
   | `brutalist` | Raw, high-contrast, structural, unapologetic. |
   | `cinematic` | Dark, dramatic, depth and light. |
   | `data-dense` | Information-first, tight grids, functional. |
   | `glass` | Translucent surfaces, blur, layered depth. |
   | `indie` | Personal, handmade, characterful. |
   | `playful` | Bright, motion-forward, friendly. |
   | `terminal` | Monospace, command-line, developer-native. |
   | `warm` | Soft, human, inviting palettes. |
   | `remix` | Blends of two of the above. |

2. **Read the family's `DESIGN.md`** — each is a complete reference: visual theme, palette,
   type, spacing, components, and the *reasons* behind each call. Follow it as the design lead
   for the piece.

3. **Use a recipe when the brief needs one** (`prompts/` and `recipes/`):
   - `family-picker.md` — choose the right family from a brief.
   - `brand-to-design-md.md` — turn a named brand into a fresh DESIGN.md.
   - `remix-two-brands.md` — blend two brand languages coherently.
   - `audit-live-site.md` — reverse-engineer a live site's design into a DESIGN.md.
   - `break-default-aesthetic.md` — push a design off the generic middle.
   - `3-designer-debate.md` — stress-test a direction from three viewpoints.

## The one rule the collection is built on

If a design looks like AI made it, it is wrong. Every family exists to give a piece a
specific, defensible identity — a reason for each colour, weight, and border — so the result
could not be mistaken for a template. Choose a direction and commit to it; do not average
families into a safe middle.

## Files

- `design-md/<family>/*.md` — the reference DESIGN.md files, by family and brand.
- `prompts/` and `recipes/` — the workflows above.
- `showcase/` — worked examples.
