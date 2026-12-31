# How a board reel is made

One folder per reel in `~/Videos/boardreels/`. You write a script and a list of what happens on which word, and one command makes the video. The spring reel (`02-spring-friction/`) is the example to copy.

## 1. Pick one picture that can carry every idea

This is the step the first spring reel missed. It named five ideas and the viewer could not see how one led to the next. The second version has one picture: the bounce is a dot on a plot, its distance from the center is the energy, a circle means the energy stays, a spiral means it leaves. Each new idea is something that happens to that picture.

- Write the chain in one line before the script: car bounces → two numbers → a dot → distance is energy → circle is the law → spiral is friction → turned slope makes the circle → plain slope makes friction → add them.
- If an idea can't be shown on that picture, leave it out. Version 2 dropped the ocean currents and the real pendulum for this reason.
- Put the math in the picture. The equation is written while the right triangle it describes is on screen.
- One color per quantity for the whole reel. Here position is white and momentum is red, in the labels, the arrows on the car, the plot and the equation.

## 2. Write the script (`say.txt`)

Blank line between paragraphs. One paragraph is one part of the board.

- Start in real life with something the viewer already agrees with, then the everyday case that strains it.
- Explain each term in the same sentence that brings it in.
- Join the sentences with because, so and but. Every word needs a job.
- No question with a pause in the middle, no teaser, no filler, no source name, no claim of having built it.
- About 3.2 words are spoken per second, so 200 words is a minute. The spring reel is 344 words and 109 seconds.

The full rules are in the `teaching-film` skill, `references/one-minute-reels.md`.

## 3. Get the voice (`voice.wav`)

Your own recording: save it as `voice.m4a`, `voice.wav` or `voice.mp3` in the folder. Small changes in wording are fine.

The reader:

```
python3 ~/.claude/skills/video-maker/kit/say.py say.txt guide.mp3 && cp guide.wav voice.wav
```

It uses about one request for every 170 words, and the free limit is 10 requests a day. The limit starts again at midnight Pacific time, which is 12:00 in Dubai in winter and 11:00 in summer. An unchanged section is not recorded again. It checks that every word was heard.

## 4. Pictures (`img/`)

Public domain or free licence only, with the source written in `img/SOURCES.txt`. About 900 px wide is enough.

## 5. Moving drawings (`scene.js`)

Each one is a function that draws one moment: `SCENES.name = (g, t, a, st) => …`, with `PREP.name` for anything made once. It gets the time `t` and the times of the words it needs in `a.marks`.

- Compute the motion from the real equation. In the spring reel `damp(q0, p0, rho, s)` moves the car, the dot, the spiral and the energy level, so they can't disagree.
- `part` draws a line up to a fraction of its length, `many` does that for a group, `field` draws a grid of arrows, `car` draws the car.
- Ask of every motion what the viewer learns from it. If nothing, leave it still.

## 6. The plan (`plan.py` writes `reel.json`)

A list of actions for each paragraph. Every action starts on a spoken word: `W("momentum", "momentum", x, y, scale)` writes when "momentum" is said, and `"the#2"` means the second "the".

- Kinds: write, circle, line, arrow, curve, box, dot, pull (the mouse drags in a picture), page (the board blurs behind a page), mark (yellow marker), pan, sim (a moving drawing).
- `lead` starts it early, `speed` makes the pen faster, `until` rubs it out, `take` picks one of the four handwritten versions of a word.
- Keep ink between x 35 and 1045, and y 220 and 1345. Below y 1155 stay left of x 945, because Instagram's buttons are there.

## 7. Look, then render

```
python3 plan.py
python3 ../reel.py . --sheet --at=12,30.5,61      stills at those seconds
python3 ../reel.py .                              the video, reel.mp4
```

The sheet also prints where the pen is more than a second late and where ink leaves the safe area. Fix lateness with fewer words, an earlier `lead` or a higher `speed`. Look at every still before the full render, then look at frames of the finished file.

## What each file does

| File | Job |
| --- | --- |
| `reel.py` | word times, handwriting, stills, render in 5 parts, sound |
| `board.html` | the board: pen, mouse, pictures, pans |
| `pen9.ts` | the handwriting model's writer, run once per new word and kept in `pen.json` |
| `02-spring-friction/` | the example to copy |
| `02-spring-friction-v1/` | the first version, kept to compare |

## Times on this laptop (measured 31 Dec 2026)

| Step | Time |
| --- | --- |
| Voice, 344 words in 3 requests | under 95 s |
| Render, 74 s video | 65 s |
| Render, 109 s video | 99 s |
