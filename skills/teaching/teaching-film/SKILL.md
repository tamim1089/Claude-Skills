---
name: teaching-film
description: Designs a teaching video so the viewer understands something new and can use it on a case the video never showed. Use before scripting any lesson, explainer, lecture clip, maths or science video, whiteboard lesson or course episode, and when a teaching video feels flat, confusing or forgettable. Gives the brief, the order of beats, the job of every picture, a script checker and a viewer test. For voice, animation, sound and rendering it hands over to video-maker.
---

# Teaching film

A teaching video works when the viewer can do something afterwards that they could not do before: explain the idea, rebuild it from memory, and use it on a new case. Views, praise and "that was clear" do not show this. In one experiment (N=149), people who watched a wrong physics video felt they understood as well as people who watched the correct one, and came away with more wrong ideas (Kulgemeyer & Wittwer 2022).

This skill covers the thinking before production and the test after it. `education` holds the learning evidence. `video-maker` holds the voice, tools, sound and rendering. Load `education` when the topic is new to you, and `video-maker` once the script passes.

## The order

| Step | You finish with | Do not go on until |
| --- | --- | --- |
| 1. Brief | six lines | the new-case question is written |
| 2. Truth | a list of claims with sources | every number is sourced, measured or computed |
| 3. The one picture | one drawing that can change | someone can see the cause in it with the sound off |
| 4. Beats | a table, one row per beat | `check.py` passes |
| 5. Rough cut | voice plus still drawings | one new viewer passes the test |
| 6. Production | the film | each beat was looked at in the middle of its line |
| 7. Test | scores from 3 to 5 new viewers | the failing beat is fixed |

Steps 1 to 5 are cheap and decide most of the result. edX producers said planning mattered more than filming or editing (Guo, Kim & Rubin 2014). That was their opinion, supported by one pair of courses.

**Order of the script.** Chain the sentences with `thematic-progression`: start each one from what the reader just got, add one new thing, and start the next from that. Make its two-column table for the whole script before recording.

## 1. The brief

Answer in one plain sentence each. If a line is vague, the film will be too.

1. **Question:** what does the viewer want to know by the tenth second?
2. **Wrong idea:** what do they believe now, in their own words? Ask two real people if you can.
3. **Case that breaks it:** what would their idea predict, and what happens instead?
4. **Principle:** the one relation that explains it, with its cause.
5. **New case:** a question the film never answers, which only someone with the principle gets right. Write it now, because it defines "understood".
6. **Limit:** where does the principle stop being true?

One principle per film. If you need two, make two films.

## 2. Truth

Read the original source for anything the film rests on. Give every claim one label:

| Label | Means | In the film |
| --- | --- | --- |
| fact | measured, or read at its source | say it |
| model | a simplification that works within limits | say "treat it as", and give the limit |
| analogy | the same relation in something familiar | name what matches what, and where it breaks |
| open | nobody is sure | say so, and give the rival views |

An open question told honestly makes good material. Leaving something out is fine. Saying something false to make it easier is not.

## 3. The one picture

Find the quantity that decides the answer, then one picture where that quantity can be seen changing. Keep that picture for the whole film and change one thing at a time. New pictures are for comparing, or for proving that something is real.

Each visual must do one of six jobs. If it does none, cut it, because extra material lowers learning (Mayer: d=0.86 for removing it).

| Job | Good choice |
| --- | --- |
| orient | a map, the whole object, where we are in it |
| reveal | cutaway, slow motion, macro shot, simulation of something invisible |
| explain | a diagram that grows one part per spoken idea |
| compare | same layout twice with one difference, both kept on screen |
| demonstrate | the real thing filmed, or real software running |
| prove | the original figure, page or data, with its source |

- Labels sit on the part, and arrive with the word that names it.
- One thing to look at. It moves, then holds still.
- Go from real thing, to drawing, to symbol. An equation comes last and names what they have already seen.
- Curves and motion are computed from the real numbers.

### Which tool draws it

Decide this for each beat, because it is the choice that shapes the film. Ask what the viewer needs at that moment, and take the first row that fits.

| The viewer needs to | Show | Write it as |
| --- | --- | --- |
| believe that it happens | real footage, or a real experiment | `film:` |
| see how a program behaves | the real program, run live | `software:` |
| know who found it, or see the evidence | the original page, figure or recording | `original:` |
| see how much, or how it varies | a chart from real numbers | `chart:` |
| know where, or how far | a map or a scale drawing | `map:` |
| watch a cause act over time, when it is too small, big, fast or slow to film | a simulation that computes the motion | `sim:` |
| understand a shape by turning it | a 3D model | `3d:` |
| see how parts connect | a drawing that grows one part at a time | `draw:` |
| follow a line of reasoning, step by step | handwriting | `write:` |
| see one formula turn into another | an animated formula | `formula:` |

- Real beats drawn when the claim is "this happens". Drawn beats real when the claim is "this is why".
- A simulation shows what the model says. It does not prove the world agrees, so pair it with footage or data.
- Two or three kinds are plenty for one film. Change kind when the question changes.
- The same idea in two subjects should get the same kind of picture, so viewers can match them.

Examples: a cipher is `write:` for the maths, `software:` for the attack and `original:` for the paper. A nerve signal is `film:` or `original:` for the recording, `sim:` for the ions and `chart:` for the voltage.

### Footage and originals

Every `film:` and `original:` needs `(source: link, licence)`. Until it is found, write `(to find: what)`, and the checker keeps it on the list. Never fill the gap with generated footage that looks real.

```sh
python3 ~/.claude/skills/teaching-film/find.py out video "astronaut floating" "microgravity water"
```

- It searches five open archives and makes a sheet of numbered thumbnails. Use short wordings, try several, and look at the sheet yourself.
- Then look inside the clip and note the seconds you will use. A thumbnail does not show what happens.
- Write every clip you check into `references/archives.md`, which also lists specialist archives by subject and people who find footage for a living.
- Read the licence on the item's own page. "On the internet" is not a licence.
- Check that the clip shows what the line says, and from when and where.
- NASA material may be used for teaching, with NASA named as the source, if nothing suggests NASA endorses the film. Items marked as someone else's copyright are not included. Recognisable people need care once the film earns money or promotes something, and NASA's logos may not appear with AI-made imagery (nasa.gov/nasa-brand-center/images-and-media, read 31 December 2026).
- If nothing suitable turns up, film it yourself or change the beat.

**Writing maths by hand.** Khan-style drawing held people 1.5 to 2 times as long as slides or code screencasts in edX logs (Guo 2014, not a controlled trial). For learning, the visible hand mattered: watching a hand draw beat finished diagrams on new problems (d=0.35), and the same drawing with no hand did not (d=-0.16) (Fiorella & Mayer 2016, one topic). This owner does not want a hand on screen, so do not claim that the writing itself teaches. Make each stroke land on its spoken word, which is where the benefit without a hand has to come from. The pen is `hand.js`. It takes Markdown and LaTeX.

## 4. The beats

**The first line and the effects.** Read `references/hooks.md` before writing the opening, and `references/effects.md` before choosing what moves: each sentence gets the one effect its meaning asks for, and with the sound off it should still say what the sentence said.

**The words come first.** Read `references/spoken-script.md` and the user's own rules in `../ultimate-humanizer/natural-expression.md` before writing a line. Write the explanation as one piece of natural speech, then cut it into the beats below. The user's strongest complaint is scripts that sound like marketing, with a full stop after every few words.

The beats are a list of things that help people learn. Use the ones this subject needs, in the order the explanation needs. Beats can repeat.

| Beat | What it does | Rule |
| --- | --- | --- |
| mystery | shows something real that does not fit | early, stated plainly. No suspense, and skip it if the subject opens better another way |
| reveal | shows what really happens | said straight, in the same flow |
| clash | says the wrong idea fairly, then the case it gets wrong | give the replacement cause straight after |
| build | adds one part of the explanation | joined to the last beat by "so", "because" or "but" |
| name | gives the word or symbol | after the thing has been seen |
| apply | works a real case with real values | show why each step is taken, and one natural mistake |
| limit | says where it stops being true | one sentence |
| elsewhere | shows the same relation in another field | only if you can say what matches what |
| answer | answers the opening question using the principle | return to the opening shot |
| new case | leaves the untaught question open | give the answer in the description or the next film |

Why the wrong idea belongs in the film: videos that raised it beat a clear explanation by about 0.8 standard deviations, although viewers found one of them confusing (Muller et al. 2008, N=364). Show it once, correct it, and never leave it on screen alone.

**No questions with a wait in them.** On 31 December 2026 the user cut the pauses for guessing and recalling: "its too long and not needed". The voice keeps talking. A question may appear when the next words answer it, or as the last line. Retrieval practice does help learning (Szpunar, Khan & Schacter 2013, a classroom lecture setting), so put a question in the description or a comment.

**Length.** As long as one principle needs. In edX logs the median viewer stayed at most 6 minutes whatever the length, so past 6 minutes split the film or give it chapters that each answer a question. For a Short, use the opening fact, one build and the answer. Before any reel of about a minute, read `references/one-minute-reels.md`.

**Feeling.** It comes from the problem itself, so never write it into the words.  Music stays out of the hard part. No hype and no invented reactions.

### Write the beats as a table, then check it

```
| beat | says | shows | job | label |
| --- | --- | --- | --- | --- |
| reveal | Gravity up there is about eighty-nine percent of what you feel now, so the station is being pulled down almost as hard as you are. | chart: a gauge beside the station, filling to eighty-nine | reveal | model |
```

```sh
python3 ~/.claude/skills/teaching-film/check.py beats.md
```

It checks the order, waits after a question, the picture jobs, the drawing tools, the labels, line length and total time (at 190 words a minute), and whether the words suit a voice: choppy runs, symbols and stock phrases. It then lists what has to be made with which tool, and what still has to be found. It cannot tell whether the film is true or good. A complete example is in `examples/floating.md`.

Then read the script aloud, and show the user the words before making any pictures.

## 5. Rough cut first

Put the voice over still drawings and show it to one person new to the topic before animating. A beat that fails as a still will fail as animation, and now it costs minutes to change.

## 6. Production

Hand over to `video-maker`: voice first, then motion on the words, then sound. Its default voice (`kit/say.py`, which reads the beat table directly), taste notes and pitfalls apply.

Craft choices follow the explanation:

| Choice | Use it to |
| --- | --- |
| cut | start a new idea. Never cut in the middle of one |
| camera move | show where a part sits in the whole |
| colour | keep one meaning for the whole film |
| light and contrast | make the thing to look at the brightest or darkest |
| sound effect | mark the moment a cause acts |
| stillness | give time to think after each change |

## 7. Test it on people

Find 3 to 5 people who do not know the topic. They watch once, then answer without the film. Do not ask if it was clear.

1. What is the answer to the opening question, and why? (explain)
2. Draw the main picture and say what changes. (rebuild)
3. The new case from the brief. (use)
4. What did you believe before, and what is wrong with it? (corrected)
5. Is there anything else you now think is true? (catches a new wrong idea)

Ask question 3 again a week later if you can, since memory straight after watching says little about what lasts.

| Result | Fix |
| --- | --- |
| cannot explain | the principle never had its own beat, or the cause was missing |
| explains but cannot rebuild | too many pictures. Keep one |
| rebuilds but fails the new case | they learned the example. Add a second case that looks different, and compare the two |
| keeps the wrong idea | the clash was too gentle, or no replacement cause followed |
| gained a new wrong idea | an analogy or a drawing misled them. Add its limit or replace it |
| stopped watching | look at the beat where they left. Usually nothing new had been said for a while |

With 3 to 5 people you find problems. You cannot claim "it works" as a percentage. Claude can play a confused beginner to find undefined words, but that does not count as a viewer.

## A series

Keep one file per subject, and add to it with every film: each idea, what must be understood first, the wrong ideas people really had, the picture that worked, and the test results. The next film starts from it. This is how the system gets better at teaching, so fill it from real viewers and never from guesses.

## Before you call it finished

- The new-case question can be answered from the film, and the film does not answer it.
- With the sound off, the cause is visible. With the picture off, the argument still holds.
- Every number is explained out loud and has a source.
- Fact, model, analogy and open question are told apart in the words.
- Nothing could be removed without breaking a later beat.
- Real people took the test, or the report says plainly that nobody has yet.

## Sources

Read on 31 December 2026. Full text: Guo, Kim & Rubin 2014, doi 10.1145/2556325.2566239 (four courses, 6.9 million sessions, observational). Abstracts only: Fiorella & Mayer 2016, doi 10.1037/edu0000065; Szpunar et al. 2013, doi 10.1073/pnas.1221764110; Kulgemeyer & Wittwer 2022, doi 10.1007/s10763-022-10265-7. From a search summary: Muller et al. 2008, *Journal of Computer Assisted Learning*. The Mayer figure and the learning laws come from `education/references/evidence.md`. The beat order, the 20-second rule, the 3-second pause and the checker's limits are our own settings, untested on our viewers.
