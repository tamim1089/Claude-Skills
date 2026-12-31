# Writing a script for the voice

Read `../../ultimate-humanizer/natural-expression.md` first. Those are the user's rules, saved word for word, and they win over anything here and over the beat list. This page only adds what the voice model needs.

The script is one person explaining something to another. Write what they would say in one go, then divide it into beats. Writing beat by beat is what makes each line come out as a slogan.

## What the voice does with the text

- **It breathes at long full stops.** Our narrator gets a breath in every long silence. The first astronaut script had so many short sentences that it breathed 15 times in 56 seconds (measured). Join thoughts that belong together with "so", "because", "which", "and", "but" or "while".
- **Commas steer it.** Put one where a speaker would lean, and leave it out where they would run on.
- **It reads what is written.** Write "eighty-nine percent", "kilometres every second", "x squared". No symbols, brackets, abbreviations, headings, lists, bold or dashes.
- **It copies the mood of the words.** A line that sounds like a trailer is read like one.
- **Each request holds about 170 words.** Finish a thought before the break where possible.

## Sound like someone explaining

- Say how you know, how sure you are, and why someone would think otherwise, at the place where a person would mention it.
- Refer back: "that same four metres", "the ball from before". Speech leans on what was just said.
- Let some sentences be long when the reasoning is long. A short one is fine when the thought is short.
- Never stop to let the listener answer. Ask a question only if it is the real next step in the reasoning, and go straight on.
- Open with whatever the subject offers. It can be an ordinary observation.
- Stop when the explanation is finished. No closing line about how amazing it is.

## The same lines, before and after

Before: "It is 89 percent. Almost all of it is still there."

After: "It comes out at about eighty-nine percent, so if you could stand still at that height you would weigh only a little less than you do at home."

Before: "Because the floor is falling too. The person, the spoon and the station all fall at the same rate, so nothing presses on anything."

After: "They don't, because the floor is falling as well. Nothing is holding the station up, so the walls, the astronaut and the water are all dropping together, and when everything around you falls at the same rate as you do, nothing pushes against your feet."

## Check

1. `check.py` reports choppy runs, symbols and stock phrases. It cannot hear whether it sounds like a person.
2. Read all of it aloud without stopping. Rewrite where you stumble, or where you hear yourself performing.
3. Hide the visuals and read only the "says" column from top to bottom. It should read as one continuous explanation.
4. Send the user the words before making pictures.
