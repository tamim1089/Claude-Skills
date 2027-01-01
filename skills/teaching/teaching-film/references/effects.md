# Effects: what the picture does when a sentence is spoken

An effect is chosen by what the sentence means. The googly eyes were one example of this: a man likes a woman, so his eyes follow her. They belong in a sentence about looking or following, and nowhere else.

## How to pick one

1. Write the sentence without its names. What happens to what?
2. Say it as a physical event: something gets hot, falls, grows, splits, gets lost, comes back, follows, is pulled.
3. Do that event to the thing on the board that the sentence is about. Not to a decoration beside it.
4. Mute the voice and look. If a person can't guess the sentence from the picture, the effect is wrong.
5. Use an effect once in a reel. The second time it is a habit, unless it brings back the first scene on purpose.
6. Between two effects the board is calm. A study of 15,692 short videos found that a medium level of stimulation gets the most likes, comments and shares, and more than that gets less ([Xue et al. 2026](https://arxiv.org/abs/2604.19995), correlation only).

## The families

| The sentence says | What the picture does | In the engine |
|---|---|---|
| something is hit, lands, breaks | the camera is hit too, dust, a low thud | `quake(word, amp)`, `dust`, `sound thud/slam` |
| hot, burning, active | the part glows, the word moves like hot air, a hand jumps back | `glow`, `heat`, `steam`, `fx="heat"` on a word |
| cold, fear | the word shivers | `fx="cold"` |
| dead, worn out, tired | it slumps and nothing pushes back | write it in the scene: drop it with no bounce |
| fast | pale copies behind it, and everything else stops | draw it 3 times with less ink |
| stops, exactly here | everything freezes with a click | hold the scene's time, `sound click` |
| turns, flows around | the whole view turns a few degrees with it | `roll(word, degrees, seconds)` |
| a huge number | start close on a few of them and back away until all are there | see `tenk` in reel 02 |
| much smaller, all of it is really one thing | the many fall together into one | see `tenk` in reel 02 |
| it is made of two | the drawing comes apart while it moves, then a plus sign | see `split` in reel 02 |
| the same, equal | leave a pale copy of each, so the eye can compare | see the spokes in `plot`, reel 02 |
| gone, lost, spent | it drains out of one thing and fills another | see `end` in reel 02 |
| this number is that thing | the thing drops its number onto the plot | see the dot in `plot`, reel 02 |
| a person did this | their real portrait on moving paper, with the thing they did next to it | `cast` |
| someone looks at, wants, follows | the head turns, or eyes that follow | `cast`, `eye` |
| more than, less than, by how much | two bars with the same start, and only the difference turns red | see `more` in reel 06 |
| a length that is hidden in a round thing | roll it once along a line, and the line it leaves is the length | see `more` in reel 06 |
| grows in two directions | stretch it sideways, stop, then upwards | see `grow` in reel 06 |
| a word becomes a number | the card turns over | see `swap` in reel 07 |
| found in a long list | the list runs past and stops on the line | see `swap` in reel 07 |
| you can't see it | show it in red for a moment, then let it fade into the background | see `hotel` in reel 08 |
| two things are treated as one | both frames slide together and become one frame | see `one` in reel 08 |
| seen in steps | draw it at its true place in every picture, so the screen itself shows the effect | see `spin` in reel 05 |
| back to the start | the first object returns, changed | reuse the first scene |

New sentence, no row: do steps 1 to 4, build it in the reel's `scene.js`, then add the row here.

## Rules for the movement

- Something small always moves: the camera drifts, lines shiver, water flows. It is felt more than noticed.
- One big movement at a time. The thing that moves first is what people look at.
- Weight shows in the timing. Light things are quick. Heavy things start slowly and overshoot once.
- Things come in a bit slower than they leave.
- The hit lands on the word, not after it. Check the frame at the time of the word.
- Every sound belongs to something visible on that frame.
- At most one soft flash, never a blinking screen.

Read for this: the motion skills (motion-foundations, remotion-motion-graphics, hyperframes-animation and hyperframes-creative) and ThePrimeagen's shorts.
