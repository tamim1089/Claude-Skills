# How a board reel is made

One folder per reel in `~/reels/`, the shared code in `engine/`, finished videos in `finished/`. Commands run from `the main folder`. The script (`say.txt`) controls the whole video: its words set when each drawing starts, its full stops and blank lines set the pauses, and its length sets the length of the reel. A reel lasts 2 minutes 10 seconds at the most, with the ending, and shorter is fine. The spring reel (`reels/02-spring-friction/`) is the full example.

## The short version

```
./make.sh new 03-name             a small reel that already works, in reels/03-name
                                  write say.txt, put pictures in img/, change plan.py
./make.sh 03-name                 records the voice if the script changed, sets the pauses, opens stills of the whole reel
./make.sh 03-name 90              the same, with the whole reel under 90 seconds
./make.sh 03-name draft           a small rough video with the sound, to judge a change
./make.sh 03-name all             voice, pauses, video and checks without stopping, when the drawings are already right
./make.sh 03-name video           makes the video, puts it in finished/ and opens it
```

The writing, the drawings and the ending are shared by every reel, so the work left is the script, the pictures and the plan.

## 1. Pick one picture that can carry every idea

Start from `visuals-by-field.md`: it has twelve ready scenes and says which ones suit each field.

This is the step the first spring reel missed. It named five ideas and the viewer could not see how one led to the next. The second version has one picture: the bounce is a dot on a plot, its distance from the center is the energy, a circle means the energy stays, a spiral means it leaves. Each new idea is something that happens to that picture.

- Write the chain in one line before the script: car bounces → two numbers → a dot → distance is energy → circle is the law → spiral is friction → turned slope makes the circle → plain slope makes friction → add them.
- If an idea can't be shown on that picture, find what it shares with the picture. Version 2 dropped the ocean, and the owner missed it. Version 3 has it, because an eddy goes around like the dot on the circle.
- Let the picture grow. In version 3 the flat plot tips over and the energy stands on it as a bowl, so the circle becomes one height in the bowl and friction becomes going down.
- **List every fact in the source before writing.** One line each: say it, show it or leave it out, with the reason. The owner said version 2 "missed so much details from the article", and this list is how to see that before they do.
- Real people and places help the viewer remember: Helmholtz was a doctor studying the heat of muscles, so his portrait and an arm come in. Check each fact at its source first.
- Put the math in the picture. The equation is written while the right triangle it describes is on screen.
- One color per quantity for the whole reel. Here position is white and momentum is red, in the labels, the arrows on the car, the plot and the equation.

## 2. Write the script (`say.txt`)

Blank line between paragraphs. One paragraph is one part of the board.

- The first line is a true claim about something the viewer owns, which sounds wrong until the next sentence proves it: "every speed bump heats up your car", then the mechanics who use that heat. The drawing is already moving in the first frame. The findings behind this are in `hooks.md`.
- The last line goes back to the first one, so the opening is answered.
- Explain each term in the same sentence that brings it in.
- Join the sentences with because, so and but. Every word needs a job.
- No question with a pause in the middle, no teaser, no filler, no source name, no claim of having built it.
- **At most about 370 words.** The owner said version 3, with 463 words, was rushing in many parts. A lively reading is slower than a flat one, so check the length `pace.py` prints. When it is too long, drop words that add nothing or a whole idea, and leave the pauses alone.
- No line that only sounds clever. "Nobody labels the friction" was in version 3 and the owner hated it. Read each line and ask what the viewer now knows; if the answer is nothing, delete it.

The full rules are in `one-minute-reels.md`, `spoken-script.md` and the owner's own rules.

## 3. Get the voice (`voice.wav`)

Your own recording: save it as `voice.m4a`, `voice.wav` or `voice.mp3` in the folder. Small changes in wording are fine.

The reader:

```
cd reels/03-name && python3 ~/.claude/skills/video-maker/kit/say.py say.txt guide.mp3 && python3 ../../engine/pace.py .
```

`pace.py` sets the silence after every sentence (0.42 to 0.8 seconds) and between paragraphs (0.9 to 1.6 seconds), as long as the 130 seconds allow. If they don't fit, it plays the speech up to 10% faster at the same pitch, and after that it prints how many words to cut.

The chosen reader is Charon on `gemini-3.8-flash-tts` with the instructions in `charon.py`, and both stay as they are. It gives 10 free recordings a day, and a reel needs 3. When they are used up, new ones come at 12:00 Dubai time. There is no backup: the owner said "always use him and never use anything but him". When a take is good and only a few words too long, cut them out with `python3 engine/cut.py reels/03-name 8 "wear out and"` (paragraph 8) and leave the rest: a new recording of the same words can come out worse, as it did on 31 December. Compare takes with numbers before choosing: the approved voice sits near 100 Hz, and a take that climbs above about 125 Hz sounds like another person.

It uses about one request for every 170 words, and the free limit is 10 requests a day. The limit starts again at midnight Pacific time, which is 12:00 in Dubai in winter and 11:00 in summer. An unchanged section is not recorded again. It checks that every word was heard.

## 4. Pictures (`img/`)

Public domain or free licence only, with the source written in `img/SOURCES.txt`. About 900 px wide is enough.

## 5. Moving drawings (`scene.js`)

Each one is a function that draws one moment: `SCENES.name = (g, t, a, st) => …`, with `PREP.name` for anything made once. It gets the time `t` and the times of the words it needs in `a.marks`.

- Compute the motion from the real equation. In the spring reel `damp(q0, p0, rho, s)` moves the car, the dot, the spiral and the energy level, so they can't disagree.
- The parts are in `kit.js` and every reel gets them:

| Part | What it draws |
| --- | --- |
| `part`, `many`, `spot`, `go` | a line up to a fraction of its length, a group of lines, a dot, an arrow |
| `car`, `carPrep` | a car on springs that bounces by the number you give it |
| `PREP.net`, `SCENES.net` | a small neural network |
| `field`, `path` | a flat grid of arrows, and the path of a dot through it |
| `view(center, size, tip, turn, height)` | a plot that can tip over into 3D |
| `bowl`, `valley`, `field3`, `go3` | a surface above that plot, and arrows on it |
| `drift` | dots carried along by any field, for water, air or traffic |
| `damp(q0, p0, rho, s)` | a weight on a spring with friction |
| `scrib` | scribble that fills a jar |

- A drawing that a second reel needs moves from its `scene.js` into `kit.js`.
- `photo` puts a real photo inside a drawing (`src="img/x.jpg"` in the plan), `print` and `typed` write printed words for screens and pages, and `bubble` is a chat message.
- Names in a `scene.js` can't clash with the kit any more, because each scene file has its own braces.
- The pen has no `/`, `=`, `%` or `+`. Say it in words, use `plus`, or `print` it.
- Ask of every motion what the viewer learns from it. If nothing, leave it still.
- **Each sentence gets the one effect its meaning asks for.** Heat glows and shimmers, a hit shakes the camera, a dead part slumps. Turn the sound off: the effect should still say what the sentence said. No effect is there because it is fun, and none comes back unless its meaning comes back. How to choose, with examples, is in `effects.md`.
- `life.js` has the ready ones: `glow`, `dust`, `ring`, `steam`, `heat`, `zap`, `finger`.

## 6. The plan (`plan.py` writes `reel.json`)

A list of actions for each paragraph. Every action starts on a spoken word: `write("momentum", "momentum", x, y, size)` writes when "momentum" is said, and `"the#2"` means the second "the".

- The short names are in `board.py`: `write`, `circle`, `line`, `arrow`, `curve`, `box`, `cross`, `plus`, `times`, `two`, `pull` (the mouse drags in a picture), `pan`, `sim` (a moving drawing). `quake` shakes the camera, `roll` turns the view, `sound` plays a sound, and `four`, `eight` and `zero` draw clean digits. `fx="heat"` or `fx="cold"` on a `write` makes the word shimmer or shiver. Two more kinds are plain entries: `page` (the board blurs behind a page) and `mark` (yellow marker).
- `lead` starts it early, `speed` makes the pen faster, `until` rubs it out, `take` picks one of the four handwritten versions of a word.
- Keep ink between x 35 and 1045, and y 220 and 1345. Below y 1155 stay left of x 945, because Instagram's buttons are there.

## Sounds

`reel.py` adds the quiet ones by itself: paper for a picture, wind for a pan, the pencil while writing, the spring in the ending. Everything else is `sound("word", "thud")` in the plan. Made by `sfx.py`: wind, tss, thud, zap, engine, rise, fall, wobble, bubbles, ticks. Recorded, public domain: paper, cloth, spring, plop, door, opens, slam, click, splash, drain, creak, metal. A sound belongs to something visible on screen and stays under the voice.

## 7. Look, then render

In the reel's folder:

```
python3 plan.py
python3 ../../engine/reel.py . --sheet --at=12,30.5,61      stills at those seconds
python3 ../../engine/reel.py . --sound                      mixes the sound of reel.mp4 again and keeps its pictures
python3 ../../engine/reel.py .                              the video, reel.mp4
```

The sheet also prints where the pen is more than a second late, and looks at every half second of the reel for ink under Instagram's top bar, its buttons or the captions. It leaves out the moments when the board is moving. Fix lateness with fewer words, an earlier `lead` or a higher `speed`. Look at every still before the full render, then look at frames of the finished file and run `python3 ../../engine/check.py .`, which prints the loudness, how far the voice is above the other sounds, and any moment with an empty board.

## 8. The ending

`brand.json` holds the name, the slogan, the handle and the list of accounts. The last 4 seconds of every reel come from it. The last frame blurs, and the red spring opens and bounces until it is still at 2 seconds. The name then switches on dot by dot, with the slogan and the account icons under it, and they stay until the end. Nothing in the ending is handwritten. `"outro": false` in `reel.json` leaves it out.

`python3 engine/logo.py` draws the icon, the logo with the name and the banners in `branding/`. Run it after changing `brand.json`.

## What each file does

All in `engine/`:

| File | Job |
| --- | --- |
| `reel.py` | word times, handwriting, stills, render in 5 parts, sound |
| `board.html` | the board: pen, mouse, pictures, pans |
| `pen9.ts` | the handwriting model's writer, run once per new word and kept in `pen.json` |
| `kit.js`, `board.py` | the ready parts for `scene.js` and `plan.py` |
| `outro.js`, `brand.json`, `brand/`, `logo.py` | the ending, the logo and the banners |
| `pace.py` | the pauses, the 2:10 limit and the time of every word |
| `cut.py` | takes words out of a finished recording |
| `check.py` | numbers about the finished video |
| `sfx.py`, `sounds/` | the sounds |
| `life.js` | the effects; `effects.md` says how to choose one |
| `../make.sh`, `template/` | the one command, the start of a new reel |

## Times on this laptop (measured 31 Dec 2026)

| Step | Time |
| --- | --- |
| Voice, 344 words in 3 requests | under 95 s |
| Render, 74 s video | 65 s |
| Render, 109 s video | 99 s |
| Voice, 463 words in 3 requests | about 2 minutes |
| Voice, 438 words, the 3 requests one after another | 99 s |
| The same, all 3 at once | about 65 s (47 s measured with a 3 s stand-in for Google's 19 s) |
| Render, 139 s video with other jobs running | 145 s |
| Render, 145 s video, on the laptop's graphics chip | 106 s |
| Draft, 145 s video | 35 s |
| New sound on a finished 145 s video | 9 s |

The browser draws on the laptop's own graphics chip, which gives 62 pictures a second instead of 40, and the pictures look the same. A rented graphics card has not been tried. The board has to be drawn in steps of 1/30 s: a bigger step makes it replay 45 steps to catch up, so a draft draws every step and saves every third picture.
