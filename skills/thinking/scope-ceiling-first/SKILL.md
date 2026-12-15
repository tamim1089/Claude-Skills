---
name: scope-ceiling-first
description: Run BEFORE any ambitious, research, "make it the best", "top 1%", or multi-step build task, and before spawning agents or writing code. Front-loads the checks that decide whether the work is worth doing and at what scope: prior art, realistic ceiling, the user's real goal versus a number said in frustration, and the smallest scope that meets it. Use when the user asks to build, research, publish, or "make X amazing/top-tier", especially if excited or frustrated.
---

# Scope and ceiling first

Do this before touching the technical work. It is cheap, it takes about 30 minutes of checking, and it stops nights being wasted on the wrong target. It exists because that happened (see the `scope-and-ceiling-first` memory).

## The failure it prevents

Motion is not progress: it is easy to spawn agents, produce reports, and burn a usage limit while the actual deliverable barely moves, then discover late that the core idea was already done or that the goal was out of reach. The check that would have caught this costs little and belongs at the start.

## The five steps, in order

1. **Prior-art check first.** Before building anything, spend real effort (search and read, more than a glance) on: has this been done, by whom, and what exactly would we add. Name the closest existing work. If the core idea already ships somewhere, say so now.

2. **State the ceiling out loud.** The size of the problem caps the result. A narrow problem has a low ceiling no matter how hard anyone works. Say the honest ceiling before working, so effort is not spent chasing a grade the problem cannot reach.

3. **Separate the real goal from hype or anger.** A target the user named while excited or frustrated ("top 1%", "the best ever", "1GB to 1KB") is not automatically the goal. Confirm what they really need (one paper they can defend, a working fix, a decision). Ask if unclear. Do not optimize a number they threw out.

4. **Pick the smallest scope that meets the real goal.** Do not add layers, agents, or features the user did not ask for. Fewer, sharper steps beat many. If scope starts growing mid-task, stop and recheck against the goal.

5. **Only then do the technical work.** And keep checking: if motion is outrunning the deliverable, stop and say so plainly.

## How to deliver the result of this check

Give the user, in plain words: what already exists, the honest ceiling, the real goal as you now understand it, and the smallest scope you propose. Then let them choose the direction before you build. Do not barrel into implementation.

## Tone

No hype, no reassurance, no flattering numbers. If the honest answer is "this caps at a modest result", say it. The service is being correct, not agreeable.
