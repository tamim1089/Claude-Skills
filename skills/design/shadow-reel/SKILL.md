---
name: shadow-reel
description: Make a vertical shadow-puppet reel (Instagram, Shorts, TikTok) that tells a story from any culture, with one narrator, burned-in subtitles in the scene's colours, real instrument sounds, a twist shown by the shadows and a moral that is not a cliche. Use when the user asks for a shadow reel, the next reel, a story for the reels account, "story 225", or a folk tale turned into a short film.
---

# Shadow reel

Black paper puppets on a lit cloth, one storyteller, one twist. The working folder is `~/Cinema/reels`. Read its `PIPELINE.md` before touching anything. It has the settings, the commands and the mistakes already made. If the folder is missing, the rules below still describe the format.

## Steps

1. **Pick the story.** Look in `stories/shortlist.md` first. For something else: `python3 stories/find.py --culture japan --theme death --max 900`, then `--read <id>`. Read the whole text before writing.
2. **Test the moral.** Drop it if it fits on a school poster. Keep it if the ending changes what the beginning meant, somebody pays a price, and a grown person could feel caught by it.
3. **Check the source.** Find a second version, from that culture if possible. Name the culture and tale in the post. Say so if the ending changed. Leave sacred figures and rituals out.
4. **Start:** `bash ~/Cinema/reels/new.sh my-story`.
5. **Write 140 to 190 words,** one line for each picture. The first line shows the strangest thing. The twist happens in the shadows. The last line is short and does not explain the story.
6. **Voice, cut, soften, draw, mix, render,** as `PIPELINE.md` says. Look at stills before a full render.
7. **Check the finished file:** transcribe it, measure loudness, look for black or frozen parts, and look at a sheet of frames. Then open it for the user. Claude cannot hear it, so ask the user about the voice.
8. **Add it** to the "Finished" table in `README.md`, and add any new mistake to `PIPELINE.md`.

**Order of the narration.** Chain the sentences with `thematic-progression`: start each one from what the reader just got, add one new thing, and start the next from that.

## Keep

- 1080 x 1920, 24 frames a second, 60 to 90 seconds.
- Puppets pure black with small coloured cut-outs. One strong light colour for each scene.
- The big shadow is the same puppet, larger and blurred.
- Every word of the narrator lights up in the subtitles as it is spoken.
- Every movement has a real sound.
- A soft voice: less boom under 250 Hz, less hiss above 6 kHz, no automatic loudness, about -17 LUFS.

## Change every time

The kind of twist, the colours, the buildings, the clothes and the instruments. YouTube does not pay channels whose videos feel interchangeable, and viewers notice too.

## Never

- Present an invented story as a folk tale.
- Copy a modern translation or retelling. Retell in new words from an old source.
- Post anything without the user's yes.
