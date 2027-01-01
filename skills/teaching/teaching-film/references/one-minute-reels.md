# One-minute reels: what ThePrimeagen's shorts do

Read this before writing or drawing any reel of about a minute. Studied on 31 December 2026 from the auto-captions of 32 shorts, plus ten frames from each of four of them. Views and speeds are counts from that day. The link between a habit and its views is our reading, since nobody tested it.

## The shorts that explain something

| Short | Views | Length | Words a minute | On screen |
| --- | --- | --- | --- | --- |
| This Is A Game Changer | 5.56 M | 43 s | 180 | one small function, edited live |
| Programming Curves | 4.46 M | 51 s | 225 | three hand-drawn learning curves |
| Magic Swap | 2.61 M | 48 s | 175 | not looked at |
| AI Scuffed Programming | 2.37 M | 51 s | 185 | hand-drawn distributions |
| Don't Make This Mistake | 1.88 M | 49 s | 227 | boxes, lines and arrows |

Pure jokes also do well (Peak Production Code, 3.95 M in 14 s), so views alone don't show that an explanation worked.

## The words

0. **The owner's rule, ahead of all the others: one opening sentence that starts in real life and names the field.** Begin with something the viewer has seen or felt, then say what the topic is, so they know where to file it before any mechanism arrives. "When your car goes over a bump, it bounces a little and then settles, and this is about teaching AI to predict motion like that." Keep that same object through the script, so the example never has to be swapped.
1. **Start on the subject in the first sentence.** "Every language has a learning curve." "I just changed the way I program after doing it for 20 years." No greeting and no introduction.
2. **Make one simple claim.** You could repeat it to a friend in one sentence: most code is bad, so a model trained on it gives you bad code.
3. **Join the ideas.** Each step follows from the last with "so", "because", "and then", "now here's the problem". The refactoring short is one chain of "you go back here and you refactor".
4. **Talk in long, connected sentences,** at 175 to 227 words a minute, without stopping for the viewer to answer.
5. **Point with words.** "This", "right here", "looks like this", said while the pen or cursor is on that spot.
6. **Go from easy to hard.** Go, then JavaScript, then Rust. The first case teaches how to read the drawing, so the last one needs no explaining.
7. **Tell it from inside the experience.** "You're like, oh, this is easy. And then you try async."
8. **Explain a needed term in the same breath,** then use it at once. XOR gets one plain sentence before the swap.
9. **Say what you honestly think, and what you did about it.** They say Copilot's small bugs are why they dropped it.
10. **Admit the cost or the doubt.** A crash means "either that I was wrong" or there is a bug to fix.
11. **Be funny through the content.** The Rust curve ends in a scribble, and the advice is to learn Haskell. No joke is added from outside.
12. **Stop when the point is made.** The last line is the result or a practical instruction. In these five there is no summary and no request to follow.

## The picture

1. **One drawing on pure black, in rough white lines.** Boxes don't close, lines wobble, and nothing is tidied up.
2. **It grows while they talk.** The screen starts empty, and each mark arrives with the words it belongs to.
3. **Earlier marks stay,** so the finished drawing holds the whole argument.
4. **Labels are tiny:** "go", "JS", "Rust", "R". Sentences belong to the voice.
5. **Simple shapes do the work:** a curve, a bracket, an arrow, a line across.
6. **When space runs out, the canvas slides** and the drawing carries on beside the old one.
7. **The small cursor stays visible,** so you can follow the hand.
8. **When the subject is code, show the real code** and highlight only the line being discussed.
9. **Face on top, drawing below, two short caption lines between them.**

## What we do differently

- Their captions are monospace and purple. Ours are a plain white sans.
- They show their face. Our board reels are the board and the voice, unless the owner films themselves.
- We add real evidence from the post: a picture dragged in, or a page with the exact words highlighted.
- We take the way of explaining. The person's own opinions, stories and jokes have to come from the owner, so ask for them and never invent one.

## Casual does not mean vague

The owner rejected two drafts of one script on 31 December 2026. The first was a packed essay read aloud. The second was fake slang: "it bounces like twice and then it's fine", "weirdly annoying", "stupid simple", "that's it". "Then it's fine" fails because it doesn't say what happened: the car settles. Casual comes from plain words and one thought leading to the next. Slang added on top sounds forced.

Before showing a script, go through it line by line and ask what each phrase tells the viewer. If the answer is nothing, or "what is fine?", write what physically happens. The owner should not have to find these one at a time.

## Every word has a job

The owner's rule, 31 December 2026: "every single word must be for a purpose, literally." Take each word out in turn. If the sentence still means the same, leave it out. "Keeps bouncing forever" became "never stops bouncing", and "it gets good at that" and "what fixed it was" went completely. Teasers go too ("there are two things it has to learn"): say the two things. Keep the joining words, because "so", "because" and "but" carry the reasoning, and cutting them makes the voice choppy. A script shorter than a minute is fine.

## Keep the intellectual content

The owner also rejected a version that was plain but thin: "too casual and not intellectual enough". Plain words are for the sentences, and the ideas stay at full depth. Name the real concept, the person behind it and the mechanism, and explain each term in the same breath. End on an insight that changes how the opening looks, such as "conservation of energy still holds, because heat is energy too".

## One picture carries every idea

The first spring reel had true sentences and good drawings, and the viewer said they understood nothing because the connections were not clear. It named five ideas and drew a new picture for each one. The second version kept one picture for the whole reel: the bounce is a dot on a plot, its distance from the center is the energy, a circle means the energy stays and a spiral means it leaves.

- Before writing, put the chain in one line. Every link has to be something that happens to the same picture.
- Say why each step follows from the last one. "Its slope points outward, because the energy grows away from the center" teaches. "Those arrows split into two parts" only reports.
- Write the equation while the shape it describes is on screen, and give each quantity one color for the whole reel.
- Cut an idea that can't be shown on that picture, even a good one.
- When the explanation needs 100 seconds, take 100 seconds. Cutting the reasons to reach one minute is what lost the viewer.

The steps and commands are in `board-reel-pipeline.md`.

## Introduce the idea, then the failure

The owner rejected "a neural network built on conservation of energy predicts that it never stops" as an opening. It reports a result about something the viewer hasn't met. Start from a belief the viewer already holds, show the everyday case that seems to break it, and only then bring in the technical thing, so the viewer can see why it must fail before being told.

## Check a script before drawing

- Does the first sentence start in real life and name the field?
- Does the same everyday object carry through to the end?
- Can the claim be said in one sentence?
- Does every sentence follow from the one before?
- Is there something the owner did, measured or thinks?
- Does each mark on the board have a word it lands on?
- Is there any line after the point is made? Cut it.
- Is the whole reel 2 minutes 10 seconds or less with its ending? At most about 370 words, so there is a real pause after each sentence and a longer one between ideas.
- Does any line only sound clever, such as "Nobody labels the friction"? Delete it.
