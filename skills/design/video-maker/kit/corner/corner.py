"""A tall lesson clip: a real terminal typed live, timed to the voice, with the club's snake explaining in the corner.

    python3 corner.py out_folder            voice, film, snake, final video and captions. An existing take.wav is kept
    python3 corner.py out_folder --redo     keep the voice and film, redraw the snake and layout
    python3 corner.py out_folder --redo --layout     only put the parts together again

Edit BEATS for another lesson. Each beat is one or more sentences, what gets typed under them, and the snake's cues.
The typed commands really run, so the output on screen is whatever the program printed.
"""
import json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from screen import Screen

RIG = Path.home() / "University/AIHackathon/charecter/rig"
MODELS, VOICE = ("gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts"), "Erinome"   # stand-in: the club's own voice needs human-voice-pipeline/.venv, not installed now
ROWS, COLS, CELL = 13, 32, (28, 54)        # 32 columns, so the 64 characters are exactly two rows
TERM = (COLS * CELL[0], ROWS * CELL[1])    # 896 wide: the width Instagram's buttons leave free
SCALE, SNAKE_X, FLOOR = 1.2, 205, 1470     # where the snake's coil sits. The rig's own floor is y=1300

# text, command typed under it, seconds to hold before Enter, seconds to wait after, snake cues as (seconds into the beat, cue)
BEATS = [
    ("Here is a password, camel seven.", "printf camel7 | sha256sum", .3, .5, [(0, {"face": "happy"})]),
    ("This program turns it into sixty four characters.", None, 0, .6, [(0, {"point": True, "face": "neutral"})]),
    ("Change the seven to an eight. How many of the sixty four will change?", "printf camel8 | sha256sum", 1.5, 1.2,
     [(0, {"point": False}), (1.9, {"face": "curious", "head": "tilt"})]),
    ("Let's line them up and count.", "./compare camel7 camel8", .3, .6, [(0, {"face": "neutral", "head": "still"})]),
    ("Sixty one changed. Two unrelated passwords would differ in about sixty.", None, 0, .5,
     [(0, {"point": True, "face": "surprised"}), (1.6, {"face": "thinking"})]),
    ("So the result never tells you how close your guess was.", None, 0, .5, [(0, {"point": False, "face": "sure", "head": "nod"})]),
    ("A scramble like this is called a hash.", None, 0, 1.6, [(0, {"face": "happy"})]),
]


def run(*cmd):
    subprocess.run([str(c) for c in cmd], check=True)


def speak(text, path):
    """One take of the whole script, so the delivery holds together. [calm] is a direction and is not spoken."""
    import base64, urllib.error, urllib.request
    body = {"contents": [{"parts": [{"text": "[calm] " + text}]}], "generationConfig": {
        "responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    for model in MODELS:   # each model has its own allowance on the free plan
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                     json.dumps(body).encode(), {"Content-Type": "application/json",
                                                                 "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
        try:
            answer = json.load(urllib.request.urlopen(req, timeout=120)); break
        except urllib.error.HTTPError as e:
            if e.code != 429 or model == MODELS[-1]:
                raise SystemExit(f"{model}: {e.code} {e.read().decode()[:400]}")
    pcm = base64.b64decode(answer["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", str(path)],
                   input=pcm, check=True)


def hear(path, script):
    """Time every script word against the audio, and stop if the voice said something else."""
    import difflib
    from faster_whisper import WhisperModel
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    segments, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(str(path), word_timestamps=True)
    heard = [(norm(w.word), w.start, w.end) for s in segments for w in s.words]
    words, times = [norm(w) for w in script.split()], {}
    for tag, a, b, c, d in difflib.SequenceMatcher(None, words, [h[0] for h in heard], autojunk=False).get_opcodes():
        if tag == "insert" or d == c:
            continue
        for k in range(a, b):   # numbers come back as digits, so a changed run shares its time evenly
            t0, t1 = heard[c][1], heard[d - 1][2]
            times[k] = heard[c + k - a][1:] if tag == "equal" else (t0 + (t1 - t0) * (k - a) / (b - a), t0 + (t1 - t0) * (k - a + 1) / (b - a))
    print("heard:", " ".join(h[0] for h in heard))
    missing = [words[k] for k in range(len(words)) if k not in times]
    assert not missing, f"not heard: {missing}"
    return [times[k] for k in range(len(words))]


def make_voice(out):
    """Cut the take between beats and leave the pauses the typing needs. Saves when every word is said."""
    script = "\n\n".join(b[0] for b in BEATS)
    if not (out / "take.wav").exists():
        speak(script, out / "take.wav")
    times, t, k, plan, graph = hear(out / "take.wav", script), .6, 0, [], []
    for i, (text, typed, hold, after, _) in enumerate(BEATS):
        n = len(text.split()); mine = times[k:k + n]; k += n
        before = times[k - n - 1][1] if i else 0
        nxt = times[k][0] if k < len(times) else mine[-1][1] + .6
        a, b = max(mine[0][0] - .12, (before + mine[0][0]) / 2), min(mine[-1][1] + .25, (mine[-1][1] + nxt) / 2)
        said = mine[-1][1] - a
        enter = t + said + hold if typed else None
        plan.append({"start": t, "end": t + said, "enter": enter, "words": [[x - a, y - a] for x, y in mine]})
        graph.append(f"[0]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,areverse,afade=t=in:d=0.03,areverse,"
                     f"adelay={int(t * 1000)}:all=1[a{i}]")
        t = (enter or t + said) + after
    mix = ";".join(graph) + ";" + "".join(f"[a{i}]" for i in range(len(BEATS)))
    mix += f"amix={len(BEATS)}:normalize=0,apad,atrim=0:{t},loudnorm=I=-16:TP=-1.5,aresample=48000"
    run("ffmpeg", "-v", "error", "-y", "-i", out / "take.wav", "-filter_complex", mix, out / "voice.wav")
    (out / "plan.json").write_text(json.dumps({"seconds": t, "beats": plan}, indent=1))


def film(out, plan):
    os.chdir(HERE)
    with Screen(out / "term", size=TERM) as s:
        s.open(f"xterm -fa 'DejaVu Sans Mono' -fs 33 -b 0 -bw 0 -bg '#16181d' -fg '#f4f4f2' -cr '#f4f4f2' "
               f"-geometry {COLS}x{ROWS}+0+0 -e bash --norc")
        s.type("PS1='$ '; clear", 80); s.key("Return"); s.wait(.6)
        s.record()
        for beat, (_, typed, *_) in zip(plan["beats"], BEATS):
            if typed:
                s.until(beat["start"] + .3)
                room = beat["end"] - beat["start"] - .3
                s.type(typed, per_second=max(9, len(typed) / room))
                s.until(beat["enter"]); s.key("Return")
        s.until(plan["seconds"])


def mouth(path, seconds, fps):
    """How far the mouth opens on each frame: one open and close for each bump in loudness, which is about a syllable.
    Each bump is measured against the half second around it, so quiet words move the mouth as well."""
    import numpy as np
    from scipy.ndimage import maximum_filter1d, minimum_filter1d
    from scipy.signal import butter, sosfiltfilt
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-af", "highpass=f=200,lowpass=f=3000",
                          "-ar", "12000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(float)
    x = np.sqrt(np.mean(x[:len(x) // 100 * 100].reshape(-1, 100) ** 2, axis=1))          # 120 values a second
    loud = np.maximum(sosfiltfilt(butter(2, 9, fs=120, output="sos"), x), 0)
    high, low = maximum_filter1d(loud, 60), minimum_filter1d(loud, 30)
    opening = .7 * ((loud - low) / np.maximum(high - low, 1)) ** .8 * (loud > .07 * loud.max())
    at = np.clip(((np.arange(int(seconds * fps)) + 1) / fps * 120).astype(int), 0, len(opening) - 1)   # one frame early
    return opening[at]


def snake(out, plan):
    cues = [{"t": 0, "body": {"mode": "coil", "at": [250, 1300]}}]
    for beat, (*_, moves) in zip(plan["beats"], BEATS):
        for at, cue in moves:
            cue = dict(cue)
            if "point" in cue:
                cue["tail"] = {"to": [430, 885], "k": 12, "stop": 2} if cue.pop("point") else None
            cues.append({"t": round(beat["start"] + at, 2), **cue})
    (out / "cues.json").write_text(json.dumps(cues))
    sys.path.insert(0, str(RIG))
    import render_stage
    render_stage.mouth_track = mouth
    sys.argv = ["render_stage.py", str(out / "cues.json"), str(plan["seconds"]), str(out / "snake.mov"),
                "--alpha", "--audio", str(out / "voice.wav"), "--width", "1080"]
    render_stage.main()


def captions(out, plan):
    """Nothing is drawn on the picture. YouTube and the other apps show this file as their own captions."""
    stamp = lambda t: f"{int(t // 3600):02}:{int(t // 60) % 60:02}:{int(t) % 60:02},{int(t * 1000) % 1000:03}"
    rows = []
    for beat, (text, *_) in zip(plan["beats"], BEATS):
        k = 0
        for sentence in re.split(r"(?<=[.?!]) ", text):
            n = len(sentence.split())
            a, b = beat["words"][k][0], beat["words"][k + n - 1][1]; k += n
            rows.append(f"{len(rows) + 1}\n{stamp(beat['start'] + a)} --> {stamp(beat['start'] + b + .2)}\n{sentence}\n")
    (out / "lesson.srt").write_text("\n".join(rows))


def join(out, plan):
    x, y = SNAKE_X - 250 * SCALE, FLOOR - 1300 * SCALE
    graph = (f"color=white:s=1080x1920:r=60:d={plan['seconds']},drawbox=40:200:940:{TERM[1] + 44}:#16181d:fill[bg];"
             f"[bg][0]overlay=62:222[a];[1]scale={int(1080 * SCALE)}:-2[s];[a][s]overlay={x}:{y}[v]")
    run("ffmpeg", "-v", "error", "-y", "-i", out / "term.mp4", "-i", out / "snake.mov", "-i", out / "voice.wav",
        "-filter_complex", graph, "-map", "[v]", "-map", "2", "-t", plan["seconds"], "-c:v", "libx264", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out / "lesson.mp4")


if __name__ == "__main__":
    out, flags = Path(sys.argv[1]).resolve(), sys.argv[2:]
    out.mkdir(parents=True, exist_ok=True)
    if "--redo" not in flags:
        make_voice(out)
        film(out, json.loads((out / "plan.json").read_text()))
    plan = json.loads((out / "plan.json").read_text())
    if "--layout" not in flags:
        snake(out, plan)
    captions(out, plan)
    join(out, plan)
    print(out / "lesson.mp4", plan["seconds"], "s")
