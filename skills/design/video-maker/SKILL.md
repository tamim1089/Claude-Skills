---
name: video-maker
description: How we make animated videos with code, from idea to finished file. Use for any video, ad, demo, explainer, lesson, YouTube video, Short, Reel or TikTok, for filming real software, for turning a question into visuals, and for voiceover, music, captions or fixing a video that feels flat or laggy. Covers what worked, what failed, which skill to load at each point, and has reusable characters, scenes, a screen recorder and sound tools in kit/.
---

# Making a video

Written on 20 December 2026, after the Lux Liwa ad: 62 seconds, 1080p at 60 fps, drawn in code. The user called it amazing. Their first reaction to the version before it was that the Arabic and the music were bad and it felt laggy. This file records what we changed and why.

This is a set of notes. Skip any part your video does not need. A 10-second clip can go straight from one sentence to key frames. No plan documents, no approval rounds, no agent swarms unless the user asks.

## First, which kind of video is it?

| | Ad or promo | Lesson |
| --- | --- | --- |
| Goal | Someone wants the product | Someone can explain the idea, and use it on a new case |
| Feel | Bold, fast, funny, loud music | Serious, precise and calm, at the level of a good MIT lecture |
| Motion | Springs, squash, a tapping hand, sweeps | Only the thing being explained moves, slowly, then holds still |
| Voice | Excited | Even. No hype, no invented reactions |
| Start from | `kit/ad/` | `kit/corner/`, `kit/lesson/`, and the club engine below |

The user said it directly: teaching must not have a "thick buttery fingers" style, or "hype like a kid with sugar overdose". Everything under "Motion that looked real" and the party music is for ads.

## Five things that decide whether it is good

1. **One idea per video, said in one plain sentence.** Ours was "you don't sell a pineapple the way you sell a shoe". If the sentence is weak, better animation will not save it.
2. **Something happens on screen for every line.** The seller freezes, bubbles pile up, a bite comes out of the pineapple. Text sliding in over a background is a slide deck, and the user rejects it on sight.
3. **Voice first, then motion.** We animated first and then stretched the scenes to fit the voice. It worked, but some moments ran at 0.4x and others at 1.45x. With the voice recorded first, every movement can land on its word.
4. **Sound counts as much as the picture.** Two of the three complaints about the first version were about sound.
5. **A person must listen before it is finished.** Claude cannot hear. It can only measure sound and transcribe it.

## The order that works

Go back a step whenever something feels wrong. Each step is cheap compared with the one after it.

1. **Sentence and audience.** Who is watching, and what should they do or understand at the end?
2. **Script, as a list of lines.** For each line write who says it and what moves. Read it out loud. The ad ran at about 180 words a minute, counting the crowd shouting. A lesson should be slower.
3. **Voice.** Get the clips, measure their lengths, and take the scene timing from them.
4. **Key frames.** Render 2 or 3 still frames per scene, put them on one sheet, and look. This takes seconds, and a full render takes minutes.
5. **Motion.** Entrances, exits, idle movement, scene changes.
6. **Sound.** Effects on the actions, then music under the voice.
7. **Full render, once.** Make the sound separately and join it afterwards, so changing the music takes seconds.
8. **Look at a frame sheet, let the user listen, then publish.**

**If there is a deadline,** publish the first version that works, then replace it at the same link. Submit forms before polishing.

## Which skill, and when

Load only what the video needs.

| When | Skill |
| --- | --- |
| Any animation in code | `remotion-motion-graphics`. Read its `references/traps.md` first |
| It teaches something | `education`: the viewer guesses, sees the real answer, then tries a new case |
| It states facts or numbers | `claim-strength-writing`, plus `research-pdf` for reading papers |
| The subject has equations or proofs | `mathematical-exposition` |
| Choosing what to show for an idea | `visual-choice` |
| A chart inside the video | `dataviz`. Compute it from the data |
| The app or site shown needs cleaning first | `unslop-ui` |
| The script sounds like a brochure | `ultimate-humanizer` |
| The video shows software that exists | Film the real thing. See "Real software" |
| A fake product screen, because no real one exists | `stageshow` |
| Equations that change on screen | Manim (installed, with LaTeX) |

We used `remotion-motion-graphics` and `unslop-ui` for the ad. The others were picked from their descriptions, so judge them when you open them.

**HyperFrames** is a second video system that is already installed. Its main skill wants a brief, a storyboard and a project for every video, and we have not made one with it. Reading it was still worth it:

- **How scenes join:** `~/.claude/plugins/cache/claude-plugins-official/hyperframes/<version>/.agents/skills/motion-doctrine/SKILL.md`. Leave a scene and enter the next one in the same direction at the same speed, and start each movement from something that caused it.
- **Small effects:** `skills/media-use/audio/assets/sfx/` has clicks, key presses and whooshes, free to use under the Pixabay licence.
- **If it suits the job better than Remotion:** `hyperframes:motion-graphics` for a short clip with no voice, `hyperframes:embedded-captions` for a person talking to camera.

Don't mix both systems in one video. Of the rest, `postiz:postiz` schedules posts, and Runway makes AI footage for money. `motion-foundations`, `motion-patterns` and `motion-advanced` are for websites.

## Real software

If the video mentions a program that exists, run it, do the real task, and film that. A drawn copy of a terminal or of Wireshark teaches a fake.

1. **Film with `kit/screen.py`.** It opens the program on a hidden screen, moves the real pointer, types live into it, and films at 60 fps. `until(second)` starts an action on a word of the voice.
2. **Finish with Recordly**, `kit/recordly_export.sh demo.recordly out.mp4`. It smooths the pointer and zooms in where you said. Recordly lives in `~/University/CyberClub/recordly`. A 9-second clip at 2560 x 1440 took 1.5 minutes.

Recordly's own record button opens a system window that an agent can't click on this laptop, so we film ourselves and use it for the pointer, zoom and export. A clip that is only typing needs no zoom, so it can skip Recordly.

So far we have only filmed a terminal this way; browsers, Wireshark and Burp are untried. Show attacks only on your own lab machines, and keep names, emails and keys off the screen.

## From a title to a picture

A title like "How does your phone know your face after a haircut?" does not need a list of scenes. It needs one picture that the viewer can watch change.

1. **Find the quantity that decides the answer.** For the face it is the gap between two shapes, in millimetres.
2. **Find one picture where that quantity can be seen.** A line across the face becomes a curve, so a gap between two curves is visible.
3. **Ask before you show.** The hair changes, the question appears, and only then do the dots arrive.
4. **Keep that picture and change one thing.** Same face with new hair, then same hair on a new face. The viewer compares by looking, with nothing to remember.
5. **Add one part at a time,** on the word that needs it, and stop at about four. Working memory holds about four things (Cowan 2001).
6. **Compute it.** Real data, a real model or a real program moves the picture. If the real numbers do not show the idea, choose another example.
7. **Know where the picture stops being true,** and say it in the voice or the post.

### Pick a building block for the idea

The user already built 41 moving examples, one per kind of idea. Open `~/University/CyberClub/video_pipeline/motion/library/index.html`, find the row that matches what the sentence says, and start from that block.

| The sentence says | Block |
| --- | --- |
| Something goes in and something else comes out | D1 input, box, output |
| Someone passes a thing to someone, or sits in the middle | D2 people and arrows |
| It repeats until it is done | D3 loop |
| Pieces pile up into one text, or the oldest falls out | D4 block building, D7 sliding window |
| One thing is cut into parts | D5 word to tokens |
| One thing depends on another | D6 lines between words |
| A signal passes through weights and gives an error | D8 neural network |
| Two things are alike, a third is not | D9 dots on a map |
| It improves step by step | D10 ball on a hill, N3 line chart |
| A thing changes state | D11 files changing state |
| Several defences, one behind the other | D12 stacked layers |
| How many out of how many | N1 counter, N6 mass of items |
| Which is bigger | N2 bar chart |
| Look it up and find the match | N4 list with match |
| Same input, two results | N5 side by side |
| The model looks at part of a picture, or builds one from noise | I2 regions lit, I3 noise and image |
| This really happened, or somebody really wrote it | P1 to P3, the real page with a yellow highlight |
| The user sees a chat, a site, an email, a login | P4 if it exists, S1 to S9 redrawn and tagged "Recreation" |
| A word the viewer has just seen happen | T1 term card |

**One block, kept and changed, beats five blocks in a row.** The face example is D1 with the box opened up: a face goes in, a curve comes out, and N5 compares two of them.

Each block is a short function in `motion/visuals_float.py` (for example `d1`), drawn at 1080 x 1920. Their look: cut paper, one orange, and orange goes behind the words that matter. The background is a blurred film of a person. For a faceless video, run a block on your own background and leave their files alone:

```sh
python3 kit/block.py D1 out_folder                  # plain dark background, no caption
python3 kit/block.py D1 out_folder background.mp4   # your own background
```

The words inside a block are examples. To change them, copy its function and edit it.

`VISUAL_CATALOG.md` in the folder above lists which of the 286 scenes in their scripts use each block.

Test it two ways: mute it and see if someone can still tell what causes what, then pause it anywhere and check there is one place to look.

**Neural networks.** Rows of circles joined by lines say only that there are circles and lines. Draw that when the wiring is the point. Otherwise show what goes in, what comes out, and what changed between two runs.

**Worked example, the face:** `python3 kit/lesson/face.py out.mp4`, 31 seconds, silent. It uses a standard 3D face. Two simulated scans of one person differ by 0.6 mm, and a second face we reshaped differs by 7.8 mm, so say on screen that this is a simplified model. It is a wide video. A tall one needs bigger text and fewer numbers. Apple says the phone projects thousands of infrared dots and compares the depth map with the stored one (support.apple.com/en-us/102381). Apple does not publish its exact measure, and it does not mention hair.

**Worked example, the voice (not built):** "How can AI copy your voice from three seconds of audio?"
- The deciding fact is in VALL-E's Table 5 (arXiv 2301.02111). Without the three-second clip it already speaks correctly: 5.9% of words wrong, the same as with it. The clip only raises how much it sounds like you, from 0.236 to 0.585.
- So the picture is one sentence spoken twice with two meters. The "right words" meter stays still and the "sounds like you" meter climbs while the three seconds play.
- A second view: in an older system the match stops improving at about three seconds (2.85 at one second, 3.31 at three, 3.18 at ten; Table 9, arXiv 1806.04558).
- Be careful with "only needs what's different about you". The older system does store a voice as 256 numbers. VALL-E continues from the clip and has no separate list of differences.

## A character in the corner, with live typing

`kit/corner/corner.py` makes a tall lesson: a real terminal typed live in time with the voice, and the club's block snake in the corner explaining it.

- **The character already exists.** It is in `~/University/AIHackathon/charecter/rig` (`README.md` and `SNAKE.md`). The user designed how it moves over many rounds. Keep its body, eyes on the viewer, and movement only for a reason. Its tail points at the thing being explained.
- **Its job is to think aloud in order:** what we did, what came out, what do you expect now, what happened, what that means, what it is called.
- **Pause after the question.** The command is typed, the voice asks, 1.5 seconds pass, then Enter is pressed. The answer is the program's own output.
- **The character goes quiet when the screen is hard.** A face takes attention from the content.
- **Look at the mouth and the tail before showing it.** The rig's simple mouth barely opened, so `corner.py` has its own (one move for each syllable, roughly). A short tail (`k` 8 to 10) crossed its face, and `k` 12 curves beside it.

It takes about 4 minutes for 27 seconds of video, most of it drawing the snake. `--redo` keeps the voice and the film.

## Motion that looked real (ads)

- **Layers at different speeds.** Sky, sun, back dune, front dune, stall, people, phone and hand all move separately.
- **Characters that keep moving between actions.** They blink, look around, bob while walking, and wave. The seller's eyes widen and he shakes when he panics. Simple SVG shapes were enough.
- **Springs for arrivals, eased curves for travel.** Things land with a small bounce and a squash. Start neighbours 3 to 5 frames apart.
- **A hand that really taps.** We recorded each button's position when we captured the app, so the fingertip lands on it. A ring and a click sound play on the same frame.
- **Real app screens.** Captured from the live site at 3x size and placed inside a phone that turns in 3D.
- **A shape that sweeps across to hide each cut.** Ours was a dune, so it fits the story.
- **Flat, strong colour per scene.** One background colour each, big type, one thing to look at.

**Could be better next time:** mouths only open and close while a line plays. The club engine's `lipsync.py` solves this.

## Pitfalls

Rows marked * are known traps we worked around in advance. The rest happened to us.

| What you see or hear | Why | Fix |
| --- | --- | --- |
| Feels laggy | The finished video was stretched with ffmpeg, so frames repeat | Change the timing inside the code and render again |
| Laggy only while previewing | A render is using the processor | Wait, or judge it after the render |
| "This is a slideshow" | Text and screens with transitions | Give each line an action by a character or object |
| Arabic sounds wrong | A general voice reading Arabic. Speech-to-text still got every word right | Use a voice made for that dialect, and have a speaker listen |
| The voice reads your directions aloud | `gemini-3.8-flash-lite-tts` reads style sentences out. `gemini-3.1-flash-tts-preview` followed one without reading it | Use a short tag such as `[calm]` on the lite model, and transcribe every clip |
| The narrator changes between lines * | One request per line | Ask for all of a speaker's lines in one request, then cut at the silences |
| "Too many requests" | Gemini's free tier allows 10 voice requests a day for each model, and 3 a minute | Put a whole section in one request. Each voice model has its own count, and `gemini-3.1-flash-tts-preview` speaks with the same voices |
| Words lose their start or end | Lines were cut at the times speech-to-text guessed | Cut in the middle of real silence, found from the loudness (`python-dragon/cut.py`) |
| A lesson feels rushed, or drags | 204 words a minute between pauses was too fast for this user, and 153 was "a bit slow" | Aim for about 170 while talking, with pauses up to half a second. `SPEED` in `python-dragon/cut.py` sets it without changing the pitch |
| The pace measures slow but sounds quick | Pauses were counted as speech: 113 words a minute overall was 153 while talking | Measure speed between the pauses, and look at pause lengths separately |
| A voice asked to speak slowly leaves long gaps | It adds silence, up to 1.6 seconds in the middle of a line | Take out the middle of long silences and leave the speech alone (`tight()` in `cut.py`) |
| The word check finds missing words that were spoken | Speech-to-text writes "three hundred and eighty" as 380, and "sine" as "sign" | Compare by hand before recording again |
| Loud words may crackle on some players * | Peaks measured -0.1 dB after the file was compressed. Nobody heard a fault | Limit at 96 kHz to about -3 dB, then measure the finished file |
| Music sounds cheap | We generated it with code | Use a produced track. Keep code for pops, clicks and whooshes |
| A line is cut or merged wrongly | Cut by silence alone | Transcribe the pieces and match them to the script |
| Movement runs twice as slow or fast after changing fps * | Some parts count frames, some count seconds | Write all motion on one clock and convert in one place. Check overlays outside the scenes |
| A number keeps climbing, or a flash shows from the start * | `interpolate` was not limited to its range | Clamp both ends, and show effects only inside their window |
| Arabic letters come apart * | Each letter was animated in its own box | Animate the whole word, and set right-to-left |
| Wrong font in the first frames * | The render started before the font loaded | Hold the render until the font is ready |
| Render fails at a small preview size | The size was not a whole number | At 1920 x 1080, 0.3, 0.35 and 0.4 work. 0.34 does not |
| Text overlaps, or sits under an object | You can't see it in code | Look at key frames before the full render |
| The frame sheet is mostly blank colours | It used the video's own key frames, which fall on scene changes | Sample at even intervals |
| A zoom hides the part that matters | The zoom is centred on the typing, and the result is at the edge | Look at a frame in the middle of every zoom |
| Recordly ignores your pointer or zoom speed | It keeps only two exact presets and resets anything else | Use the values already in `screen.py` |
| Recordly export stops with a canvas error | A hidden screen has no graphics by default | `recordly_export.sh` already sets this |
| The viewer is lost at the first line | A term was used before it was shown | Show it, then name it |
| The recorded app repeats a phrase | The fake microphone file loops | Add silence to the end of the clip |
| The video in a GitHub README is only a picture or a link | GitHub plays videos uploaded through its website, and removes `<video>` tags that point at repo files | Make an H.264 copy under 10 MB (two-pass, about 1,100 kbit/s for one minute), then the user drags it into the README editor and commits. It starts muted |
| The still before play is an empty frame, or looks grey | The player shows frame 0, and ffmpeg's `overlay` dulls full-range colour | Swap frame 0 for the title frame with `trim` and `concat`, then compare one pixel with the original |
| "Slop", before anything is built | The plan was a stock example (a guessing game) described in a sentence | Pick one living thing that every idea changes, build a short clip, and show that |
| A lesson is liked but not fully understood | Numbers were on screen with no explanation | List every number and symbol in the code. Each gets a spoken line, a highlight, and a measurement in the picture |
| The voice explains something the picture doesn't show | The stack of circles had closed again while the voice counted `i` | For each spoken line, look at a frame taken in the middle of it |
| Code is too small at the start | It was sized for the longest version of the program | Start large and shrink as lines are added |
| Something drifts behind the code or a label | Moving scenery was never checked late in the film | Keep scenery out of the text corner, and check frames from the end as well |
| Captions drawn on the video | We assumed they were wanted | This user leaves them to YouTube. Give an `.srt` file |
| We started drawing a character they already had | Their folders were not searched first | Look in the AIHackathon and CyberClub folders listed here before making anything |
| The disk fills during a job | About 2 GB is free, and speech-to-text began downloading a larger model | Use `base.en`, which is already here. Delete part files after joining |

## Voice

### Default voice, in one command

```sh
python3 kit/say.py script.txt voice.mp3
```

Charon on `gemini-3.8-flash-tts` with a light Gulf Arab accent, talking like a tutor to one student, with breaths in the long pauses and a small room around him. The recipe is `kit/charon.py`, and it needs `GEMINI_API_KEY`, ffmpeg, numpy, scipy, soundfile and faster-whisper.

- Give it text, or a `teaching-film` beat table. You get the voice, a WAV, an `.srt` and the time of every word (`voice.json`).
- `[pause 4]` leaves about 4 seconds between two lines.
- About 170 words go in one request, and the free limit is 10 requests a day. After an edit only the changed parts are recorded.
- The model reads its instructions aloud first, so the script cuts them off and checks every word.
- English only. Add `detroit` or `dragon` at the end for another voice.

### Voice of the Python dragon lesson (`dragon`)

On 20 December 2026 the user called this voice and speed perfect and asked to lock them. On 31 December they chose the default above for new lessons, so keep this one for the Python dragon.

| Setting | Value |
| --- | --- |
| Voice and model | Charon on `gemini-3.1-flash-tts-preview` |
| Direction | The `STYLE` sentence in `kit/python-dragon/voice.py`, word for word |
| Speed | `SPEED = 1.12`, which comes to 172 words a minute while talking |
| Pauses | Half a second at most inside a line (`tight()`). Gaps between lines are the `GAP` values times 0.8 |
| Tone and level | The `WARM` filter in `film.py`, then about -17 LUFS with peaks near -3 dB |
| How it should sound | `~/Videos/python-dragon-lesson.mp4`. Compare every new recording with it |

**Google shuts this model down on 30 January 2027** (its deprecations page, read 20 December 2026). Record lessons before then and keep the raw WAV files. Charon is also on `gemini-3.8-flash-tts`, but nobody has compared the two yet, so let the user hear both before switching. A lesson takes 5 requests. The free limit is 10 a day. Paid, a lesson costs about $0.12 (233 seconds at 25 tokens a second and $20 per million).

- **The user's own voice** is the best choice for a channel. It is theirs to use, and it sounds less like a template.
- **Gemini voices** (`gemini-3.8-flash-tts`, voice Puck) gave us the excited English narrator. The key is in the shell as `GEMINI_API_KEY`. When one model runs out, `gemini-3.8-flash-lite-tts` has its own limit.
- **Emirati Arabic:** Microsoft's `ar-AE-FatimaNeural` and `ar-AE-HamdanNeural`, through the `edge-tts` package. This is an unofficial route. It worked on 19 December and was refused (error 403) on 20 December, so don't plan a series around it. Check the licence before using it in anything that earns money.
- **The club's approved voice** is local and free (`~/human-voice-pipeline/VOICE_RECIPE.md`). Its Python environment and model have been deleted from this laptop and need several GB to put back. Until then `corner.py` uses Gemini's Erinome with the tag `[calm]`.
- **Not working when we tried:** Groq's Saudi voice needs the account owner to accept its terms. The OpenAI key was refused.

Use a different voice for each character. Speed the narrator up slightly (we used 1.07x). Pitch range is a rough sign of energy: our flat take had a spread of 126 Hz and the livelier one 137 Hz.

For a lesson, use one even, warm voice, slower than the ad, and leave silence after a question. Gemini's Charon is the one the user liked. Explain every number on screen: light it up in the code while the voice names it, and draw what it measures in the picture.

## Music and effects

Loud music is for ads, so in a lesson keep it very low or leave it out, above all under the hard part.

- Offer **two or three finished mixes on one page** and let the user pick by letter. That settled it in one message. They chose "Funkorama" by Kevin MacLeod, starting 9.7 seconds in, after its quiet intro.
- Kevin MacLeod's tracks (incompetech.com) need a credit wherever the video is posted. Check the exact licence on the track's page. We could not open that page on the night.
- Google's music models were not on the free plan.
- Voice about 11 dB above the music while someone speaks, with the music rising again in the gaps. The finished file measures -15.1 LUFS.
- Put effects on the exact frame of the action, and keep them quieter than the voice.

**Checking sound without ears:** transcribe the final mix and compare it with the script, and measure loudness. This proves the words are clear. It says nothing about whether it sounds good.

## Teaching videos

Aim for a viewer who can explain it to a friend afterwards and answer a case you did not show.

- **Assume they know none of the words.** Show the thing, then name it.
- **Give the cause.** Each line should make the next one necessary, joined by "so", "because" or "but". A list of facts is the script this user rejects most often.
- **Follow the mechanism in the order it runs,** with real values going through it.
- **Start from something they already do,** such as typing a password.
- **Go to the original:** the paper, the standard, the source code, a measurement you ran. Check every number before it enters the script.
- **End on something that carries over** to other systems, and say where the rule stops being true.
- Before the full render, let someone new to the subject say what they did not understand.

**Their own rules are better than anything here.** Read the ones that fit:

| File | What it holds |
| --- | --- |
| `~/University/AIHackathon/vids/PIPELINE.md` | How a club reel gets made, with the failures that shaped each step |
| `~/University/AIHackathon/vids/ai-visual-library/docs/reel-rules.md` | The nine rules for anything on a reel. These win over this file |
| `~/University/AIHackathon/vids/SELF_REFLECTION.md` | Thirteen mistakes Claude kept making on this content |
| `~/University/AIHackathon/vids/CONTENT_STRATEGY.md` | Hook, build-up, payoff, and real sources on screen |
| `~/University/CyberClub/video_pipeline/TEACHING_TECHNIQUES.md` | What research says about teaching on video, with sources |

The engine in `~/University/AIHackathon/vids/engine` builds whole reels with the snake, timed lips and automatic checks. Use it for AI topics. 3Blue1Brown's source code and several neural network explainers are in `~/University/CyberClub/video_pipeline/reference_repos`.

## YouTube, Shorts, Reels and TikTok

- **Wide (16:9)** for the full YouTube video. **Tall (9:16)** for the other three.
- Lay the tall version out again. Cropping cuts off people and text. On a 1080 x 1920 frame, keep the top 220 px, bottom 340, left 60 and right 120 clear, because the app's buttons sit there.
- Text at 64 px or more. Shrink each key frame to 360 px wide, and redo it if the idea is not clear in two seconds.
- **Draw no captions on the picture.** The user wants YouTube to show them. `corner.py` writes an `.srt` file next to the video, so upload that with it. Instagram and TikTok can add their own.
- Show the interesting thing in the first second or two.
- One long video can give about three short ones, each with its own complete point.
- YouTube does not pay channels that repeat a template, with or without AI. Reuse the characters and tools, and make the story new each time.
- Platform rules change. Check them on the day.

**A reel we studied** (instagram.com/p/DgopyGKv52Y, "10 Claude Animation styles", 23 seconds, 3,326 likes on 20 December 2026). One dragon flies through ten art styles, about two seconds each.

| Take this | Leave this |
| --- | --- |
| One subject in one position, so the eye sees only what changed | It names ten styles and explains none |
| A bright line wipes across while the dragon keeps flying, so nothing stops | "Comment and I'll send you the prompts" |
| A list of ten blanks fills in, so you know how much is left | Dark glow, floating specks, small grey text |
| All ten together at the end | |

The user called a plan for a guessing game with a mascot "slop", right after asking for something with soul. So start from one living thing that never stops moving, and let each idea in the lesson change it. Show a short clip of it, because a description of the plan gets rejected.

For a lesson, use the same wipe to change one cause at a time: the same message with and without encryption, the same network before and after training. We don't know how the dragon was made. The caption only tags Claude Code.

## Rendering on this laptop

Measured on 19 December 2026, with other programs running: 2,039 frames at 30 fps took about 4.5 minutes, and 3,698 frames at 60 fps took about 9.5 minutes. Run renders in the background.

```sh
npx remotion bundle src/index.tsx --out-dir=b
node stills.mjs b ../st 0.3 200 900 1500 && python3 sheet.py ../st ../st.png 3   # look at key frames
npx remotion render b Ad ../video.mp4 --concurrency=8 --crf=18 --muted --gl=angle \
  --browser-executable=/usr/bin/google-chrome --chrome-mode=chrome-for-testing
ffmpeg -i ../video.mp4 -i ../mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../final.mp4
```

The sound tools run from the kit folder, in this order. They need Python with numpy, scipy and Pillow, plus ffmpeg.

```sh
python3 tl.py "$PWD"                              # starting scene times
python3 build.py "$PWD" N2.wav f                  # cut the voice, set the timing, place the lines
python3 score.py music.mp3 9.7 mix.wav            # add a track, starting 9.7 s in
```

Run `build.py` before the video render, because it writes the timing the scenes use (`ad/src/tl.json`).

- The disk is nearly full: 2.5 GB left on 20 December. Check space before a long render, and delete old renders you made.
- Keep the project outside `/tmp`, because a restart can wipe it.
- Other work may be running on this laptop. Don't stop processes you did not start.
- Remotion is free for individuals and for companies of up to 3 people (its licence file, version 4.0.550).

## The kit

Copy a part out of the skill folder before changing it. `ad/` and the sound scripts are the real project behind the ad, from a deadline night, with nine fixed scenes.

| File | What to take from it |
| --- | --- |
| `screen.py`, `recordly_export.sh` | Film a real program on a hidden screen, then smooth the pointer and zoom |
| `corner/corner.py` | Tall lesson with live typing, the snake, a voice checked word by word, and an `.srt` caption file |
| `block.py` | One block from the motion library, on a plain background or your own |
| `python-dragon/` | Wide Python lesson, 3 min 24 s. The user loved its 47-second first version, kept in `first-clip/`. `script.py` holds the words, `voice.py` records them, `cut.py` splits them in silence, `film.py` runs the code on screen for every frame and draws the dragon |
| `lesson/face.py` | The face example, one picture that keeps changing, drawn from a real 3D mesh |
| `ad/src/parts.tsx` | Seller, tourist, stall, desert, phone, hand, cursor, speech bubble, sound wave, banknote, jumping letters, sweep |
| `ad/src/index.tsx` | The nine scenes, and `Stretch`, which changes a scene's timing without touching its motion |
| `ad/stills.mjs`, `ad/sheet.py` | Key frames on one sheet |
| `capture_app.py` | Captures a live site as a phone and laptop, and saves button positions. Written for Lux Liwa, so change the steps, photos and voice clip |
| `cast.py` | Script format: scene, frame, voice, words |
| `voice_gemini.py`, `voice_arabic.py` | Making the voices |
| `build.py` | Cuts the voice into lines, works out timing, places every line |
| `mix.py`, `tl.py` | Sound effects made from code, and the frame each one plays on |
| `score.py` | Voice, effects and a music track into one finished mix |
| `tracks.py`, `pitch.py` | Compare tracks by tempo and loudness, and voices by energy |

`build.py` sends clips to our own app to transcribe them (`lux-liwa.pages.dev/api/hear`). If that is gone, use any speech-to-text with the same job. For a new video, recording the voice first removes most of the need for it.

## This user's taste

- **Ads:** bold flat colour, real movement, humour, speed, and music with energy.
- **Lessons:** serious and exact, with a calm cartoon character in the corner, live typing in real software, and a picture that does the explaining. No slide show, no hype, no chunky hands, no childish examples.
- White or strong colour backgrounds. They dislike cream, serif "designer" looks and anything that feels like slides.
- **The lesson style they love:** the Python dragon. One living thing on screen, real code driving it, every number explained, a warm voice at a comfortable pace.
- Short replies and quick results. Show the video and ask one question at a time.
- Say plainly what is done and what is not.

## Keep this useful

When a video teaches you something new, change the line it affects, or add one row to the pitfalls. Delete advice that turned out wrong. If this file gets longer than it is helpful, cut it.
