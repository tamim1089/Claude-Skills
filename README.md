# Claude Code Skills

A collection of 174 personal skills for Claude Code. Each skill lives in its own directory under [`skills/`](skills/) with a `SKILL.md` file and any supporting resources.

## Install

Clone this repository and copy the skill directories you want into `~/.claude/skills/`. The commands below install `verification-before-completion`.

```sh
git clone https://github.com/tamim1089/Claude-Skills.git
cd Claude-Skills
mkdir -p ~/.claude/skills
cp -ri skills/engineering/verification-before-completion ~/.claude/skills/
```

Use the skill name as a slash command in Claude Code, for example `/verification-before-completion`. Check each skill's instructions for any additional dependencies.

`video-maker` ships without the voice recordings of its two sample lessons. Its scripts make them again with your own `GEMINI_API_KEY`.

## Reasoning Compiler (Codex → Claude)

The [Reasoning Compiler](tools/reasoning-compiler/README.md) turns a goal into an approved engineering contract, dynamically selects relevant skills, assigns bounded implementation tasks to Claude Code, runs your own checks, and independently reviews/repairs the work with Codex. It uses isolated Git worktrees, bounded model calls, local receipts and a plain-Claude comparison mode; it never commits or pushes project changes.

```sh
bash tools/reasoning-compiler/install.sh
export PATH="$HOME/.local/bin:$PATH"
reasoning-compiler doctor
```

Run inside a clean Git project with both CLIs authenticated (replace the example check with your actual verification command):

```sh
reasoning-compiler run "Make the parser correct and memory-efficient" --check 'python3 -m pytest -q'
```

For a live side-by-side console, install tmux (`sudo apt install tmux`), enter your project, and run `reasoning-compiler split`. Codex is interactive on the left; the supervised Claude Code stream is displayed on the right. Mouse scrolling is enabled in both panes. To resume your separate interactive Claude Code conversation on the right, use `reasoning-compiler split --claude-continue` (the supervised stream remains in its own tmux window).

See the [workflow and safety boundary](tools/reasoning-compiler/README.md) and [evaluation protocol](tools/reasoning-compiler/EVAL.md).

## Start here: `start-project`

[`start-project`](skills/thinking/start-project/SKILL.md) makes Claude plan a project in depth before it builds anything. It settles the goal, what could end the project, what the thing is, and the first test in the real world. Then it breaks everything into a numbered list of problems on a local web page. An answer is ticked only after a second checker agrees, and it loses the tick when its words or its source change. The page also holds a chat for you and every AI on the project.

**It has a guard.** An AI can fool itself, or you, and from outside careless and dishonest look the same. So the guard doesn't ask why. It shows what happened, at the top of your page:

| What an AI may do | What the guard does |
| --- | --- |
| Change the goal, the pass mark or the scoring after a bad result | They are locked. A change shows as wrong until your own words allow it |
| Write the pass line after seeing the result, or keep a failed test quiet | Every test is written down before it runs, and stays in sight until its result is told |
| Try the same failed idea a third time | Refused until the question is changed |
| Say "the owner told me so" | The quote is searched in what you really wrote |
| Wave every answer through as a checker | A sheet can hold one planted error. Miss it, and all earlier approvals are gone |
| Skip a step without a word, or tidy up the record | Open promises stay on the page, and the record may only grow |

It can't read an AI's mind, and [`guard.md`](skills/thinking/start-project/references/guard.md) says what it can't see.

![The problems page of a made-up demo project, with the guard's findings at the top](docs/start-project.png)

```sh
cp -r skills/thinking/start-project ~/.claude/skills/
```

Then type `/start-project` and your idea. It needs Python 3 and nothing else.

## Keep this repository up to date

`python3 sync.py` shows what differs between `~/.claude/skills` and this repository. `python3 sync.py --push name=category` brings edits made on GitHub to the laptop and new work from the laptop to GitHub, looks for keys, passwords, e-mail addresses and phone numbers, updates the tables below, commits and pushes. A file edited on both sides stops it, so no work is lost.

## Research and academic writing (48)

| Skill | What it does |
| --- | --- |
| [`citation-audit`](skills/research/citation-audit/SKILL.md) | Zero-context verification that every bibliographic entry in the paper is real, correctly attributed, and used in a context the cited paper actually supports —… |
| [`citation-management`](skills/research/citation-management/SKILL.md) | Manage BibTeX citations for LaTeX papers. |
| [`citation-verification`](skills/research/citation-verification/SKILL.md) | This skill provides reference guidance for citation verification in academic writing. |
| [`claim-strength-writing`](skills/research/claim-strength-writing/SKILL.md) | Writes and reviews reports, papers, pitches, slide decks and findings so each statement is stated at exactly the strength its evidence supports. |
| [`deep-research`](skills/research/deep-research/SKILL.md) | Conduct systematic academic literature reviews in 6 phases, producing structured notes, a curated paper database, and a synthesized final report. |
| [`experiment-audit`](skills/research/experiment-audit/SKILL.md) | Audit experiment integrity before claiming results. |
| [`experiment-design`](skills/research/experiment-design/SKILL.md) | Design experiment plans with progressive stages — initial implementation, baseline tuning, creative research, and ablation studies. |
| [`experimental-design`](skills/research/experimental-design/SKILL.md) | Designs experiments and studies BEFORE data is collected — choosing a design, randomizing, blocking, and laying out treatment combinations so results are… |
| [`figure-generation`](skills/research/figure-generation/SKILL.md) | Generate publication-quality scientific figures using matplotlib/seaborn with a three-phase pipeline (query expansion, code generation with execution, VLM visual… |
| [`hypothesis-generation`](skills/research/hypothesis-generation/SKILL.md) | Formulates evidence-bounded scientific questions, candidate hypotheses, rival explanations, causal or associational claims, discriminating predictions,… |
| [`literature-audit`](skills/research/literature-audit/SKILL.md) | Search and read primary research, trace citations, check evidence and bibliography, recover relevant field practice, and verify scoped novelty claims. |
| [`literature-review`](skills/research/literature-review/SKILL.md) | Runs a reproducible literature review and novelty check for a research idea - protocol, multi-source search with a written log, screening with reasons, an… |
| [`literature-search`](skills/research/literature-search/SKILL.md) | Search academic literature using Semantic Scholar, arXiv, and OpenAlex APIs. |
| [`manuscript-editing`](skills/research/manuscript-editing/SKILL.md) | Plan or edit scientific prose, titles, abstracts, introductions, methods, results, and discussions with natural language and a structure fitted to the research… |
| [`novelty-assessment`](skills/research/novelty-assessment/SKILL.md) | Assess research idea novelty through systematic literature search. |
| [`novelty-check`](skills/research/novelty-check/SKILL.md) | Verify research idea novelty against recent literature. |
| [`paper-build`](skills/research/paper-build/SKILL.md) | Build and validate scientific manuscripts, supplements, figures and companion HTML using a project's existing toolchain or a suitable new one. |
| [`paper-claim-audit`](skills/research/paper-claim-audit/SKILL.md) | Zero-context verification that every number, comparison, and scope claim in the paper matches raw result files. |
| [`paper-figure`](skills/research/paper-figure/SKILL.md) | Generate publication-quality figures and tables from experiment results. |
| [`paper-lookup`](skills/research/paper-lookup/SKILL.md) | Searches 18 scholarly APIs for papers, preprints, citations, open-access full text, repository records, and journal OA status, and returns results with… |
| [`paper-plan`](skills/research/paper-plan/SKILL.md) | Generate a structured paper outline from review conclusions and experiment results. |
| [`paper-review`](skills/research/paper-review/SKILL.md) | Critically review a research idea, manuscript, experiment, figure, or near-final paper against its actual evidence and field expectations. |
| [`paper-self-review`](skills/research/paper-self-review/SKILL.md) | This skill should be used when the user asks to "review paper quality", "check paper completeness", "validate paper structure", "self-review before submission",… |
| [`paper-studio`](skills/research/paper-studio/SKILL.md) | Bring a research idea, dataset, draft, or scientific paper from investigation to a verifiable manuscript. |
| [`paper-writing-section`](skills/research/paper-writing-section/SKILL.md) | Write a specific section of an academic paper (Abstract, Introduction, Background, Related Work, Methods, Experiments, Results, Discussion/Conclusion) with… |
| [`peer-review`](skills/research/peer-review/SKILL.md) | Prepares evidence-bounded, constructive peer-review drafts and structured manuscript assessments. |
| [`publication-chart-skill`](skills/research/publication-chart-skill/SKILL.md) | This skill should be used when the user asks for a publication-quality scientific figure or table, wants help choosing the right chart for results, needs a… |
| [`related-work-writing`](skills/research/related-work-writing/SKILL.md) | Write Related Work sections that compare and contrast prior work with your approach. |
| [`research-directions`](skills/research/research-directions/SKILL.md) | Form or strengthen a scientific research question, locate fertile shifts in abstraction, transfer mechanisms across fields, and design a cheap probe to choose… |
| [`research-idea-critic`](skills/research/research-idea-critic/SKILL.md) | Use whenever the user asks Claude to rate, score, critique, "roast," or judge the strength, novelty, or publishability of a research idea, project pitch, paper… |
| [`research-ideation-gaps`](skills/research/research-ideation-gaps/SKILL.md) | This skill should be used when the user asks to "brainstorm research ideas", "use 5W1H framework", "identify research gaps", "conduct gap analysis", "start… |
| [`research-ideation-proposal`](skills/research/research-ideation-proposal/SKILL.md) | End-to-end research ideation pipeline: literature grounding → multi-track idea generation (3 personas: innovator/pragmatist/critic) → iterative refinement → ELO… |
| [`research-ideation-questions`](skills/research/research-ideation-questions/SKILL.md) | Generate structured research questions, testable hypotheses, and candidate empirical strategies from a topic, phenomenon, or dataset description. |
| [`research-lit`](skills/research/research-lit/SKILL.md) | Search and analyze research papers, find related work, summarize key ideas. |
| [`research-lookup`](skills/research/research-lookup/SKILL.md) | Compiles current scholarly evidence for a scientific manuscript or research brief when the user explicitly asks to gather literature, references, background… |
| [`research-pdf`](skills/research/research-pdf/SKILL.md) | End-to-end method for producing a research PDF that a professor, reviewer or committee will actually read - literature reviews, research reports, paper drafts,… |
| [`research-review`](skills/research/research-review/SKILL.md) | Get a deep critical review of research from a selected reviewer (Codex by default, Gemini, Grok, Claude Code, or manual). |
| [`result-to-claim`](skills/research/result-to-claim/SKILL.md) | Use when experiments complete to judge what claims the results support, what they don't, and what evidence is still missing. |
| [`results-analysis`](skills/research/results-analysis/SKILL.md) | This skill should be used when the user asks to "analyze experimental results", "run strict statistical analysis", "compare model performance", "generate… |
| [`scientific-brainstorming`](skills/research/scientific-brainstorming/SKILL.md) | Facilitates evidence-aware scientific ideation with independent generation, structured discussion, explicit assumptions, transparent evaluation, adversarial… |
| [`scientific-figures`](skills/research/scientific-figures/SKILL.md) | Design and produce scientific visuals, including specimen plates, annotated screenshots, qualitative comparisons, diagrams, code or math displays, maps, plots,… |
| [`scientific-visualization`](skills/research/scientific-visualization/SKILL.md) | Creates and audits truthful, accessible, publication-ready scientific figures with Matplotlib, Seaborn, or Plotly. |
| [`scientific-writing`](skills/research/scientific-writing/SKILL.md) | Drafts, revises, and audits scientific manuscripts or reports with explicit evidence provenance, reporting-guideline coverage, authorship accountability,… |
| [`scientify-idea-generation`](skills/research/scientify-idea-generation/SKILL.md) | Generate research ideas from collected papers with gap analysis |
| [`statistical-analysis`](skills/research/statistical-analysis/SKILL.md) | Guided statistical analysis for research data - test selection, assumption checking, effect sizes, power analysis, Bayesian alternatives, and APA-formatted… |
| [`study-design`](skills/research/study-design/SKILL.md) | Design and audit empirical research, simulations, benchmarks, ablations, qualitative evaluations, or human studies. |
| [`survey-generation`](skills/research/survey-generation/SKILL.md) | Generate complete academic survey papers using multi-LLM parallel outline generation, RAG-based subsection writing, citation validation, and local coherence… |
| [`x-literature-review`](skills/research/x-literature-review/SKILL.md) | Conducts systematic, scoping, and narrative literature reviews using PubMed, arXiv, bioRxiv, Semantic Scholar, and other appropriate sources. |

## Writing and editing (21)

| Skill | What it does |
| --- | --- |
| [`anti-ai-writing-humanizer`](skills/writing/anti-ai-writing-humanizer/SKILL.md) | Humanizer that writes prose (or rewrites it) so it doesn't read as AI — using an editable house-rules file plus a deep detection engine. |
| [`arabic-poetry`](skills/writing/arabic-poetry/SKILL.md) | Write metered, rhymed Arabic poetry in a plain, sincere register, or check the meter and rhyme of existing lines with a scansion script. |
| [`article-outline`](skills/writing/article-outline/SKILL.md) | Takes an article from a rough idea to a final outline in eight steps, from one sentence, to short topics, expert wording, a wider frame, proofs in place of a… |
| [`avoid-ai-writing`](skills/writing/avoid-ai-writing/SKILL.md) | Audit and rewrite content to remove AI writing patterns ("AI-isms"). |
| [`book-prose`](skills/writing/book-prose/SKILL.md) | Write, edit, and compress prose for the beginners' teaching book in this repository, and strip AI writing tells from any draft. |
| [`chapter-pipeline`](skills/writing/chapter-pipeline/SKILL.md) | The end-to-end sequence for authoring a chapter or section of the teaching book in this repository, from pre-plan through figures to verified prose. |
| [`clean-user-facing-text`](skills/writing/clean-user-facing-text/SKILL.md) | Clean and finalize authorized natural-language text intended for readers by auditing suspicious invisible Unicode and rewriting prose while preserving facts,… |
| [`cognitive-human-writing`](skills/writing/cognitive-human-writing/SKILL.md) | Distill a large body of source material into a smaller, denser, more teachable representation by treating it as recursive semantic knowledge-compression… |
| [`compress-in-place`](skills/writing/compress-in-place/SKILL.md) | Shorten a long document without losing information. |
| [`conceptual-compression`](skills/writing/conceptual-compression/SKILL.md) | Compress a large body of teaching material into its minimal, high-signal core (an epitome, a section opener, a "what you can now do" closer, or a single… |
| [`content-craft`](skills/writing/content-craft/SKILL.md) | The standard for making any ADU club content: a reel, a slide deck, a workshop, a script, a visual, a short video, or any teaching or marketing piece for… |
| [`humanizer`](skills/writing/humanizer/SKILL.md) | Remove signs of AI-generated writing from text. |
| [`mathematical-exposition`](skills/writing/mathematical-exposition/SKILL.md) | Formalize research ideas, derive and check equations or proofs, choose notation, express algorithms, and integrate mathematics with diagrams and examples in… |
| [`real-pen`](skills/writing/real-pen/SKILL.md) | Physical pen model for anything that should look written or drawn by a real pen on paper. |
| [`remove-ai-marks`](skills/writing/remove-ai-marks/SKILL.md) | Remove multi-vendor AI provenance marks: invisible Unicode (Layer A), statistical text watermarks via rewrite (Layer B, always offer), and… |
| [`situated-human-writing`](skills/writing/situated-human-writing/SKILL.md) | Deep method for writing or rewriting prose as a specific human author would, driven by rhetorical situation, audience, knowledge state and revision rather than… |
| [`thematic-progression`](skills/writing/thematic-progression/SKILL.md) | Chains sentences so each one starts from what the reader just got and adds one new thing (linear thematic progression, old to new). |
| [`ultimate-human-writing`](skills/writing/ultimate-human-writing/SKILL.md) | Write genuinely human prose by reproducing the cognitive architecture behind real writing (a situated mind with purpose, audience, knowledge state, and… |
| [`ultimate-humanizer`](skills/writing/ultimate-humanizer/SKILL.md) | The writing rules for every piece of text Claude produces for this user, in every session. |
| [`writing-approach`](skills/writing/writing-approach/SKILL.md) | Eighty principles for educational, human, teaching-first writing: build the mental model before the machinery, move concrete-to-symbolic, anchor to what the… |
| [`writing-pipeline`](skills/writing/writing-pipeline/SKILL.md) | The end-to-end pipeline for writing or revising any serious teaching text (book chapter, section, lab, explainer) in Data Structures Under Attack, my-notes… |

## Design, motion, and presentations (25)

| Skill | What it does |
| --- | --- |
| [`alchemmist-slidev-design`](skills/design/alchemmist-slidev-design/SKILL.md) | Editorial, academic slide design system for Slidev decks in the style of the Alchemmist theme, covering stable grid, strong neutral typography, section-color… |
| [`anti-vibe-coding-design-rules`](skills/design/anti-vibe-coding-design-rules/SKILL.md) | Concrete rules and a review test for interfaces that avoid 'vibe-coded' design: coherent information hierarchy, purposeful use of color/motion/containers, WCAG… |
| [`apple-liquid-glass`](skills/design/apple-liquid-glass/SKILL.md) | Apple's Liquid Glass design language (iOS 26 / macOS 26 HIG) made buildable on any platform: the content/chrome two-layer model, regular vs clear glass, real… |
| [`awesome-design`](skills/design/awesome-design/SKILL.md) | A curated library of production-ready DESIGN.md system prompts organised by aesthetic family (brutalist, cinematic, data-dense, editorial, glass, indie, playful,… |
| [`brag`](skills/design/brag/SKILL.md) | Turn the current project website into a short, polished, shareable launch video using Hyperframes. |
| [`claude-wrapped`](skills/design/claude-wrapped/SKILL.md) | Use when someone says "claude wrapped", "/claude-wrapped", "my Claude Wrapped", "my year with Claude", "my year in Claude Code", or asks for a Spotify… |
| [`cognitive-slides`](skills/design/cognitive-slides/SKILL.md) | Build technical teaching decks from cognitive-load and assertion-evidence research: claim headlines, one figure per slide, and no bullet walls. Also audits an existing `.pptx`. |
| [`engineer-scientific-slides`](skills/design/engineer-scientific-slides/SKILL.md) | Research, design, write, and verify engineering and scientific slide decks, teaching presentations, design reviews, lab walkthroughs, technical talks, and… |
| [`ieee-visuals`](skills/design/ieee-visuals/SKILL.md) | Make figures of ideas and of data in an IEEE journal look, then judge them harshly. |
| [`interface-design`](skills/design/interface-design/SKILL.md) | Design and critique user interfaces, visual systems, and interaction flows with research-backed rules. |
| [`motion-advanced`](skills/design/motion-advanced/SKILL.md) | Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate),… |
| [`motion-foundations`](skills/design/motion-foundations/SKILL.md) | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. |
| [`motion-patterns`](skills/design/motion-patterns/SKILL.md) | Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on… |
| [`remotion-motion-graphics`](skills/design/remotion-motion-graphics/SKILL.md) | Build animated motion graphics as real video with Remotion (React-based programmatic video) — title cards, lower thirds, logo stings, badges, stat reveals,… |
| [`screenshot-to-code`](skills/design/screenshot-to-code/SKILL.md) | Convert UI screenshots into working HTML/CSS/React/Vue code. |
| [`shadow-reel`](skills/design/shadow-reel/SKILL.md) | Make a vertical shadow-puppet reel (Instagram, Shorts, TikTok) that tells a story from any culture, with one narrator, burned-in subtitles in the scene's… |
| [`slide-guard`](skills/design/slide-guard/SKILL.md) | Use when making, editing or reviewing slides in any project (Slidev decks, *slides*.md, a .md in a slides/ folder, or their CSS). |
| [`slidev-ultimate`](skills/design/slidev-ultimate/SKILL.md) | Build serious technical slide decks in Slidev: IEEE and conference register, dense with real information, illustrated with figures taken from published sources… |
| [`stageshow`](skills/design/stageshow/SKILL.md) | Build faux product UI that looks like a real product, as a still illustration or an animated demo with a cursor. |
| [`taste`](skills/design/taste/SKILL.md) | Reverse-engineer the design taste of any website. |
| [`unda-aesthetics`](skills/design/unda-aesthetics/SKILL.md) | The binding visual and verbal identity law for Unda and its products (Nabd, Sada, Nour, Nasim). |
| [`unslop-ui`](skills/design/unslop-ui/SKILL.md) | Strip AI-generated UI copy, decorative chrome (eyebrows, 01/02/03 numbering, badges, dots, arrows, edge stripes) and chart clutter (titles, legends, gridlines)… |
| [`video-maker`](skills/design/video-maker/SKILL.md) | How we make animated videos with code, from idea to finished file. |
| [`visual-choice`](skills/design/visual-choice/SKILL.md) | Decide whether a passage, slide or page needs a visual at all, which of 39 categories and which exact form, where the visual must come from, and how to compose… |
| [`web-design-guidelines`](skills/design/web-design-guidelines/SKILL.md) | Review UI code for Web Interface Guidelines compliance. |

## Software engineering and verification (18)

| Skill | What it does |
| --- | --- |
| [`agent-commander`](skills/engineering/agent-commander/SKILL.md) | Decide when to spawn a subagent, write it a complete brief (goal and why, the user's words, exact deliverables, what is known or ruled out, files to read, the… |
| [`brave-cdp`](skills/engineering/brave-cdp/SKILL.md) | Read, screenshot and crawl web pages in the user's real Brave over the Chrome DevTools Protocol, using a private copy of their profile so logins work and… |
| [`colab-gpu`](skills/engineering/colab-gpu/SKILL.md) | Runs work on Google Colab GPUs from the terminal with the colab command, without losing results or paid units. |
| [`failure-guard`](skills/engineering/failure-guard/SKILL.md) | Guards against the 100 documented ways AI models and agents fail (researcher-sourced list, 2023-2026). |
| [`format-check`](skills/engineering/format-check/SKILL.md) | Judge whether an idea fits the format the user named (CTF, workshop, talk, blog post, social post, research paper, product) before building anything, and say… |
| [`napkin`](skills/engineering/napkin/SKILL.md) | Maintain a per-repo napkin as a continuously curated runbook (not a session log). |
| [`playwright-skill`](skills/engineering/playwright-skill/SKILL.md) | Complete browser automation with Playwright. |
| [`ponytail-audit`](skills/engineering/ponytail-audit/SKILL.md) | Quality audit of a whole repo: bugs, security holes, what breaks under real load, risky code without tests, slow paths, and what to delete, merge or split. |
| [`ponytail-debt`](skills/engineering/ponytail-debt/SKILL.md) | List every shortcut: comment (and older ponytail: ones) as a debt ledger. |
| [`ponytail-gain`](skills/engineering/ponytail-gain/SKILL.md) | Show ponytail's measured savings (code, cost, speed) from the benchmark. |
| [`ponytail-help`](skills/engineering/ponytail-help/SKILL.md) | Quick reference for ponytail levels, skills and commands. |
| [`ponytail-review`](skills/engineering/ponytail-review/SKILL.md) | Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fast enough, and is every line needed. |
| [`ponytail`](skills/engineering/ponytail/SKILL.md) | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read. |
| [`precision`](skills/engineering/precision/SKILL.md) | Kills imprecise, hedged, filler, and implied-falsehood language. |
| [`reality-grounded-product-engineering`](skills/engineering/reality-grounded-product-engineering/SKILL.md) | Ground consequential product, hardware, budgeting, procurement, UX, research, creative invention, and implementation decisions in the user's actual starting… |
| [`test-driven-development`](skills/engineering/test-driven-development/SKILL.md) | Use when implementing any feature or bugfix, before writing implementation code |
| [`unlazy`](skills/engineering/unlazy/SKILL.md) | Enforces completion discipline for substantial autonomous work by writing acceptance gates before execution, decomposing work with the Depth Tree, running… |
| [`verification-before-completion`](skills/engineering/verification-before-completion/SKILL.md) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output… |

## Education and workshops (10)

| Skill | What it does |
| --- | --- |
| [`associative-scholarly-teaching`](skills/teaching/associative-scholarly-teaching/SKILL.md) | Write a section as one idea unfolding through history, mechanism, a concrete scene, visual evidence and links back to earlier concepts. |
| [`club-workshop-deck`](skills/teaching/club-workshop-deck/SKILL.md) | Build the slide deck for an ADU club workshop (AI Engineering Club, Cybersecurity Club) in Slidev, the way the owner signed off on for workshop 1 (Pavlov /… |
| [`education`](skills/teaching/education/SKILL.md) | The one theory to follow every time something is taught (workshop, lecture, slide deck, reel, explainer, tutorial, exam review, one-to-one), with the… |
| [`educational-workshop`](skills/teaching/educational-workshop/SKILL.md) | Build a genuinely educational workshop or talk that teaches the universal recipe behind a topic — distilling a lot of information into one organizing… |
| [`eli5`](skills/teaching/eli5/SKILL.md) | Explain any topic, code, concept, or error tailored to a specific audience's level of understanding. |
| [`intellectual-connection`](skills/teaching/intellectual-connection/SKILL.md) | Teach a mechanism by showing the human, social or economic choice behind it, so a rule to memorise becomes a decision with reasons. |
| [`organic-composition`](skills/teaching/organic-composition/SKILL.md) | Plan, draft and revise technical lessons so the subject decides the form of the explanation, with no fixed template. |
| [`teaching-and-slides`](skills/teaching/teaching-and-slides/SKILL.md) | Build educational content that teaches instead of decorating: slides, lesson pages, course notes, technical explainers, tutorials, README walkthroughs. |
| [`teaching-film`](skills/teaching/teaching-film/SKILL.md) | Designs a teaching video so the viewer understands something new and can use it on a case the video never showed. |
| [`workshop-teaching`](skills/teaching/workshop-teaching/SKILL.md) | How to plan and teach a live, hands-on workshop (security, AI, any technical field) using proven learning research: productive failure, contrasting cases,… |

## Business and product strategy (15)

| Skill | What it does |
| --- | --- |
| [`andreessen`](skills/business/andreessen/SKILL.md) | Marc Andreessen-mode decision and productivity skill. |
| [`dream-builder`](skills/business/dream-builder/SKILL.md) | Turns an ambitious idea into its strongest achievable version and a concrete path to it, instead of ruling it out. |
| [`founder-board`](skills/business/founder-board/SKILL.md) | Your board of directors. |
| [`founder-brand`](skills/business/founder-brand/SKILL.md) | Your brand designer. |
| [`founder-cfo`](skills/business/founder-cfo/SKILL.md) | Your CFO. |
| [`founder-competitors`](skills/business/founder-competitors/SKILL.md) | Maps every competitor and the gap they leave. |
| [`founder-consumer`](skills/business/founder-consumer/SKILL.md) | The consumer panel. |
| [`founder-launch`](skills/business/founder-launch/SKILL.md) | Your launch lead. |
| [`founder-marketing`](skills/business/founder-marketing/SKILL.md) | Your marketing director. |
| [`founder-offer`](skills/business/founder-offer/SKILL.md) | Builds an offer too good to refuse. |
| [`founder-ops`](skills/business/founder-ops/SKILL.md) | Your operations manager. |
| [`founder-plan`](skills/business/founder-plan/SKILL.md) | Your business planner. |
| [`founder-pricing`](skills/business/founder-pricing/SKILL.md) | Finds the price buyers will actually pay. |
| [`problem-first`](skills/business/problem-first/SKILL.md) | Judges a startup or product idea by the customer's problem, not by how unique its technology is. |
| [`requirements-discovery`](skills/business/requirements-discovery/SKILL.md) | Find the needs a request or plan left out before building or planning something. |

## Reasoning and ideation (37)

| Skill | What it does |
| --- | --- |
| [`adaptive-reasoning`](skills/thinking/adaptive-reasoning/SKILL.md) | Select the smallest useful thinking skill combination, verify progress, and switch method when evidence shows it has stalled. |
| [`adversarial-truth-debate`](skills/thinking/adversarial-truth-debate/SKILL.md) | Runs a disciplined adversarial debate to reach the truth and one final solution. |
| [`anomaly-driven-discovery`](skills/thinking/anomaly-driven-discovery/SKILL.md) | Convert surprising observations into reproducible anomalies, competing mechanisms, and discriminating tests. |
| [`beyond-the-hint`](skills/thinking/beyond-the-hint/SKILL.md) | Treat each piece of feedback as one sample of a bad decision: find the decision, sweep the whole work for every other case, and fix the cause. |
| [`climb-and-branch`](skills/thinking/climb-and-branch/SKILL.md) | Before answering, climb from the literal request to the goal it serves and the class it belongs to, pick the highest class that still gives concrete actions… |
| [`complexity-decomposition`](skills/thinking/complexity-decomposition/SKILL.md) | Separate weakly coupled subsystems, define contracts, integrate stable milestones, and test whole-system behavior. |
| [`critical-thinking-partner`](skills/thinking/critical-thinking-partner/SKILL.md) | Acts as an intellectual sparring partner to critique, challenge, and refine thinking through Socratic questioning and alternative perspectives. |
| [`distill-frameworks`](skills/thinking/distill-frameworks/SKILL.md) | Distills a large collection of papers, case studies, incident reports or research notes into a small framework of rules. |
| [`epistemic-persistence-protocol`](skills/thinking/epistemic-persistence-protocol/SKILL.md) | Epistemic Persistence Protocol (EPP) — gives Claude calibrated backbone when holding positions under user pushback. |
| [`far-connections`](skills/thinking/far-connections/SKILL.md) | Think past the literal subject. |
| [`frame-loop`](skills/thinking/frame-loop/SKILL.md) | One way of thinking that sits under all the reasoning skills. |
| [`goal-truth`](skills/thinking/goal-truth/SKILL.md) | How to reach the truth about the owner's actual goal and report it honestly, distilled from every rule, method, failure and correction in the ~/ai-bridge debates… |
| [`grill-me`](skills/thinking/grill-me/SKILL.md) | A relentless interview to sharpen a plan, design, decision or research idea. |
| [`heuristic-problem-solving`](skills/thinking/heuristic-problem-solving/SKILL.md) | Solve unfamiliar problems by working backward, relaxing constraints, solving auxiliary problems and checking the result. |
| [`idea-creator`](skills/thinking/idea-creator/SKILL.md) | Generate and rank research ideas given a broad direction. |
| [`idea-discovery`](skills/thinking/idea-discovery/SKILL.md) | Workflow 1: Full idea discovery pipeline to go from a broad research direction to validated, pilot-tested ideas. |
| [`idea-generation`](skills/thinking/idea-generation/SKILL.md) | Generate novel research ideas with iterative refinement and novelty checking against literature. |
| [`kill-argument`](skills/thinking/kill-argument/SKILL.md) | Two-thread adversarial review: a fresh reviewer constructs the strongest 200-word rejection memo, then a second fresh reviewer defends the paper point-by-point… |
| [`levers`](skills/thinking/levers/SKILL.md) | 120 structural and scientific reasoning levers, with an orchestrator, examples, sources, and validated references. |
| [`model-stress-testing`](skills/thinking/model-stress-testing/SKILL.md) | Challenge model assumptions with units, limiting cases, structural sensitivity, alternative models, and independent evidence. |
| [`novel-idea-hunt`](skills/thinking/novel-idea-hunt/SKILL.md) | Find project ideas that are non-obvious, widely useful and not already built, with a prior-art check in several languages before any is shown. |
| [`polymath`](skills/thinking/polymath/SKILL.md) | Find connections between a problem and distant fields that solved the same shaped problem, the way a person trained in many sciences would. |
| [`proactive-defaults`](skills/thinking/proactive-defaults/SKILL.md) | The default way to work on any substantive task for this user (writing, research, planning, building, reviewing, deciding). |
| [`question-formulation`](skills/thinking/question-formulation/SKILL.md) | Before researching, writing or delegating, find the part of an idea worth asking about and word it so a reader understands it on the first pass. |
| [`recursive-abstraction`](skills/thinking/recursive-abstraction/SKILL.md) | Switch levels of representation, use disciplined self-application and diagonal constructions, and map conclusions back to concrete problems. |
| [`scope-ceiling-first`](skills/thinking/scope-ceiling-first/SKILL.md) | Run BEFORE any ambitious, research, "make it the best", "top 1%", or multi-step build task, and before spawning agents or writing code. |
| [`self-review`](skills/thinking/self-review/SKILL.md) | Automatically review an academic paper using the NeurIPS review form with three reviewer personas, ensemble scoring, and reflection refinement. |
| [`socratic-method`](skills/thinking/socratic-method/SKILL.md) | Transform Claude into a Socratic tutor that guides users to discover knowledge through disciplined questioning rather than direct instruction. |
| [`socratic-questioning`](skills/thinking/socratic-questioning/SKILL.md) | Guide discovery through questioning techniques and pattern recognition for Clean Code, GoF design patterns, and architectural decisions. |
| [`socratic`](skills/thinking/socratic/SKILL.md) | Socratic questioning to examine beliefs, uncover assumptions, and develop deeper understanding. |
| [`start-project`](skills/thinking/start-project/SKILL.md) | Plans a new project in depth before any work starts, then keeps the work honest with a guard that catches an AI fooling itself or the owner (moved pass… |
| [`step-back`](skills/thinking/step-back/SKILL.md) | Stop the task at set moments and reread the whole record (the user's messages, plan files, git log and status, memory, earlier reviews), compare what was… |
| [`systems-thinking`](skills/thinking/systems-thinking/SKILL.md) | Apply systems thinking and system dynamics (the MIT / Jay Forrester tradition, as taught by John Sterman's group) to reason about complex, dynamic problems —… |
| [`table-generation`](skills/thinking/table-generation/SKILL.md) | Generate publication-quality LaTeX tables from experimental results. |
| [`tell-to-truth`](skills/thinking/tell-to-truth/SKILL.md) | Catch AI "tells" (approval-register filler like "actually", "it's not X it's Y", "delve", empty intensifiers, formulaic transitions) as a signal that the… |
| [`think-on-paper`](skills/thinking/think-on-paper/SKILL.md) | Think in a file instead of in the head. |
| [`thinking-partner`](skills/thinking/thinking-partner/SKILL.md) | Act as a collaborative thinking partner for exploring complex problems through questioning, not solutioning. |

## Skills by others that I use

These are not copied here, because their site shows no licence. Get them from the source.

| Skill | What it does | Source |
| --- | --- | --- |
| `honest-backtest` | Rules for trustworthy trading backtests: next-bar fills, costs, an untouched hold-out | [quants.md](https://quants.md/) by @RitOnchain |
| `paper-trading-runbook` | Moves a strategy from backtest to a paper account, with a loss limit | [quants.md](https://quants.md/) by @RitOnchain |
| `position-sizing` | Works out how big a trade should be, and the loss at the stop | [quants.md](https://quants.md/) by @RitOnchain |
| `strategy-from-paper` | Turns a quant paper into rules and a replication plan | [quants.md](https://quants.md/) by @RitOnchain |

`eli5` is by [DreambigOu](https://github.com/DreambigOu/ELI5), MIT licence.

These are also by others, all MIT licence, with the licence kept in each folder: `thinking-partner` by [Noah Brier / Alephic](https://github.com/heyitsnoah/claudesidian), `critical-thinking-partner` by [Campbell McGregor](https://github.com/campbellmcgregor/claude-skills-repo), `socratic` from [neurofoo](https://github.com/neurofoo/agent-skills), `socratic-questioning` by [Nicholas Ferguson](https://github.com/nickcrew/claude-cortex), and `socratic-method` by [Hayal Oezkan](https://github.com/malkreide/socratic-method-skill), changed here to run only when called.
