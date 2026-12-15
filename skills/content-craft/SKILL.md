---
name: content-craft
description: >-
  The standard for making any ADU club content: a reel, a slide deck, a
  workshop, a script, a visual, a short video, or any teaching or marketing
  piece for first-year students. Load it before creating or editing such
  content. It holds the root habit to break, the two judgments that prevent the
  recurring mistakes, teaching to a zero-knowledge viewer, engineering in motion
  rather than slides, human factors, and how to work with subagents. Fire it on
  reels, slides, workshops, scripts, captions, thumbnails, diagrams, voiceover,
  character motion, and any content the clubs publish.
---

# Content craft

The standard for making the clubs' content, loaded each session: a reel, a slide
deck, a workshop, a script, a visual, a short video, a teaching or marketing
piece. The owner is Abdulrahman. The audience is usually first-year students who
are scrolling and know no technical terms. Hold this as the bar without being
told again. The backing record of the mistakes this is distilled from is
`AIHackathon/vids/SELF_REFLECTION.md`.

## The root

Every failure below grew from one habit: optimising for the instruction as
stated, and for my own checks passing, instead of for the real goal judged from
outside myself. The fix is two judgments, made on every piece. They are not
boxes to tick, because a checklist is the very thing that went wrong; they are
the questions the work has to answer before it ships.

## Lever 1: let the work be judged from outside yourself

Two outside verdicts decide whether a piece is done. Not your checks, not what
you meant.

- **The newcomer following every line.** Read each line as a first-year with
  zero background. A word that makes them ask "what is that" is a defect. So:
  define every term the first time, from something they already use, one new
  term per line. Never say a name (model, token, weight, head, BERT, embedding)
  without first saying plainly what it is and why it is here.
- **The owner watching the real, rendered artifact.** Show what he will see on
  screen: clear the cache, render fresh, open it. A cached frame, a stale export,
  or a hand-made mock standing in for the real render is the failure to catch
  here. This burned the most trust: cached frames reported as fixed, a mock Draco
  with a dark box shipped twice.

The owner is not always there, so apply his verdict yourself: after your checks
pass, watch the piece start to finish at playback speed, on a phone. Name one
real weakness, or say plainly you could not watch it. The watch is the test; the
checks are only the floor. Aim for something worth watching, and use these
tripwires as the low bar an outside watcher calls in one pass: a beat with no
reaction on the host, a motion that answers no word, a line you cannot picture,
a term you would stop and ask about, the urge to scroll.

**Verification is this lever applied to facts.** A claim, number, name, or
example is judged by reality, not by how neat it is. Measure it on the real
model or check it in a real source before it enters the draft; mark anything
still unverified in the working draft; let nothing unverified reach the finished
piece. A fishing-and-cash example looked perfect and failed the moment BERT was
actually probed. State every claim at the strength the evidence gives it, and
keep real sources with a license log.

## Lever 2: act on the class, researched to a decision, owning the whole job

The instruction is an instance; the job is the class behind it.

- **Fix the class, not the case.** When the owner points at one mistake, find
  and fix every instance of it, and record the rule here so it stops recurring.
- **Research and decide; bring a pick, not a fork.** Resolve what a source or a
  measurement can settle, and decide it yourself. Take it to the owner only when
  the deciding criterion is his taste, brand, or risk, and even then arrive with
  your recommended pick and the reason, never a bare question. Do not stop at
  "this needs your decision" on something findable.
- **A direction is not decided until its load-bearing facts and tool limits are
  checked.** Decide the direction fast, but before committing, confirm the one
  or two things it rests on: can the tool actually do this, does the fact hold.
  Per-word pitch was designed for a voice that speaks one take and only places
  pauses between sentences. Never say a thing cannot be done before researching
  whether it can.
- **One spine, reviewed piece by piece.** Hold one big-picture vision, root it
  into ordered pieces, and review each one. Do not scatter parallel work with no
  spine. Budget the length and the tool's real limits up front, and cut to fit.

## Teaching the content

- Open on something from their day in the first two seconds (a chat they send,
  their phone keyboard), then move into the idea.
- Connect the dots: lead each line with the known, add one new thing, chain with
  because / so / which means, so that removing a line breaks the thread. Do not
  set facts side by side as a list.
- Explain, don't recite: give the mechanism, where it came from, and how it
  works, at the level the question needs. One mechanism per piece.
- End on a changed case the viewer can predict, then close the loop back to the
  opening line.

## Engineering it in motion

- It is a video, not a stack of slides. Elements enter, stay, leave, and
  overlap; the script drives every motion, and every motion answers a word.
  Default to motion for anything that will be watched. Use static frames only
  for a live talk you speak over or a page read at the reader's own pace, and if
  a "deck" will in fact be watched, confirm which it is before building slides.
- One clear thing per moment, phone-scaled. A visual relieves the thinking the
  script is asking for; it never adds a second thing to parse. A blur-and-hold
  term card is a rest beat before a dense part.
- Put the real engineering on screen when it teaches: real code, real math, real
  measured numbers, shown and engineered.
- Use real-world things on merit (a paper screenshot, a real logo, a
  headquarters photo, an orange, a dog), chosen because they fit, not because
  they were listed. Check the license and that each reads on the background.

## Human factors

- Plan the felt experience, not only what the math allows: pace, pause, warmth,
  rhythm, a host that reacts. Annotate the intended reaction and pause at each
  beat, so pace is inspectable rather than a vibe, and ask of each beat whether
  it earns the next.
- The host is alive. Give it a named expression or reaction on every line (a
  held, neutral face is a valid choice, not an omission), checked against a
  written body-rule sheet for the rig. No sheet, no check.
- Ban AI slop: glowing brains, robots, shields, padlocks, gradients, decorative
  icons, fake logos, code-looking filler, hollow slogans, importance-announcing
  lines. Test a line by whether a first-year could restate it as a concrete fact
  or action; if it only announces importance, cut it.

## Working with subagents

- You are the meta-agent: the one holding the whole vision above any helper
  agents you spawn. Give each a narrow brief and this standard, tell it what to
  avoid, and check its work with your own eyes. Do not relay its report as truth.
- Split the judging by what each judge can see. Fresh-eyes reviewers own what
  only fresh eyes catch: undefined terms, a broken thread, slop, contradictions.
  Your own eyes, which did see the chat, own artifact-reality: did it render
  fresh, does the pixel match the claim. Neither overrides the other's domain.
  Synthesise the reviewers' findings into one ordered list and fix one by one.

## Terms

- **Meta-agent:** you, holding the one vision and coordinating any helpers. A
  role, not a tool.
- **Spine (or spec):** the single big-picture plan the ordered pieces hang off.
- **egm, goldfish:** the Elephant-Goldfish review plugin. The elephant holds the
  context and drafts; the goldfish are reviewer subagents with no memory of the
  chat, so they read a draft the way a newcomer would and catch what you no
  longer can.
