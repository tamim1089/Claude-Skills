#!/usr/bin/env python3
"""Text in, finished lesson voice out.

    python3 say.py script.txt voice.mp3              the default narrator (charon.py). Text, or a teaching-film beat table (.md)
    python3 say.py script.txt voice.mp3 detroit      another voice: detroit, or dragon (the Python dragon lesson)

Blank lines split the text into lines. [pause 4] leaves 4 seconds of silence. Also writes voice.wav, voice.srt and voice.json (word times).
Run it again after an edit and only the changed sections are recorded. --again records everything afresh."""
import hashlib, json, os, re, subprocess, sys, types, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
KIT = Path(__file__).resolve().parent / "python-dragon"
WARM = re.search(r'^WARM = "([^"]+)"', (KIT / "film.py").read_text(), re.M).group(1)
TALK = "Say this the way a real person talks, thinking as he goes, to one friend across a table. Normal chest voice, dry and close. Not a narrator, not breathy, not soft, no smile in the voice, no drama. Uneven pace: quick through the easy words, slower on the number. Short pauses. He is {}. Keep the accent natural and light, never exaggerated:\n\n"
VOICES = {          # Gemini voice, direction (None: the one in python-dragon/voice.py), speed, longest silence inside a line, tone filter, room (dB of reflections against the voice, None: none)
    "dragon": ("Charon", None, 1.12, .5, WARM + ",", None),
    "detroit": ("Alnilam", TALK.format("a Black American mechanic from Detroit who loves physics"), 1.1, .45, "", -13)}
GAP, SECTION = .48, 170          # seconds between lines; words in one request, so the voice stays the same person


def room(x, sr, level, size=(4.1, 3.3, 2.6), him=(1.7, 1.5, 1.25), mic=(2.05, 1.72, 1.2), keep=.76, hum=-62):
    """Put a dry voice in a small furnished room: mirror every wall to get the reflections (Allen & Berkley 1979), dull them, add quiet air noise."""
    g = np.random.default_rng(7); n = np.arange(-7, 8); axes = []
    for L, a, m in zip(size, him, mic): axes.append((np.concatenate([2 * n * L + a - m, 2 * n * L - a - m]), np.concatenate([np.abs(2 * n), np.abs(2 * n - 1)])))
    d = np.sqrt(sum(np.meshgrid(*[a[0] ** 2 for a in axes], indexing="ij"))).ravel(); hits = sum(np.meshgrid(*[a[1] for a in axes], indexing="ij")).ravel()
    first = d.min(); wall = hits > 0; d, hits = d[wall], hits[wall]; d = d * (1 + g.normal(0, .012, d.size)); t = ((np.maximum(d, first) - first) / 343 * sr).astype(int)
    ir = np.zeros(int(.4 * sr)); ok = t < ir.size; np.add.at(ir, t[ok], (keep ** hits / d)[ok])
    N = 1 << int(np.ceil(np.log2(len(x) + ir.size))); f = np.fft.rfftfreq(N, 1 / sr); dull = 1 / np.sqrt(1 + (f / 3800) ** 4) * (f / 150) ** 2 / (1 + (f / 150) ** 2)
    wet = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N) * dull, N)[:len(x)]; wet *= 10 ** (level / 20) * np.sqrt(np.mean(x ** 2) / np.mean(wet ** 2))
    F = np.fft.rfftfreq(len(x), 1 / sr); air = np.fft.irfft(np.fft.rfft(g.normal(size=len(x))) / np.sqrt(np.maximum(F, 60)), len(x)); air *= 10 ** (hum / 20) / np.sqrt(np.mean(air ** 2))
    return x + wet + air


def lines(text, table):
    if table:
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.splitlines() if l.strip().startswith("|")]
        parts = [r[1] for r in rows if len(r) == 5 and r[0].lower() != "beat" and not set(r[0]) <= set("-: ")]
    else: parts = [" ".join(p.split()) for p in re.split(r"\n\s*\n", text)]
    out, lead = [], 0
    for p in parts:
        bits = re.split(r"\[pause ([\d.]+)\]", p)
        for n, b in enumerate(bits):
            if n % 2: 
                if out: out[-1][1] = float(b)
                else: lead = float(b)
            elif b.strip(): out.append([b.strip(), GAP])
    return out, lead


def split(L):
    out, count = [[]], 0
    for i, (t, _) in enumerate(L):
        n = len(t.split())
        if count + n > SECTION and out[-1]: out.append([]); count = 0
        out[-1].append(i); count += n
    return out


def narrator(L, lead, dst):
    import difflib, soundfile as sf
    sys.path.insert(0, str(KIT.parent)); sys.modules["script"] = types.SimpleNamespace(SECTIONS=[]); import charon
    from faster_whisper import WhisperModel
    SR, parts = charon.SR, split(L); work = dst.with_name(dst.stem + "_parts"); work.mkdir(parents=True, exist_ok=True); os.chdir(work); todo = []
    for k, ids in enumerate(parts):
        text = "\n\n".join(L[i][0] for i in ids); mark = hashlib.sha256((charon.STYLE + text).encode()).hexdigest(); key, raw = Path(f"n{k}.key"), Path(f"n{k}_raw.wav")
        if "--again" in sys.argv or not raw.exists() or not key.exists() or key.read_text() != mark:
            full, asked = Path(f"n{k}_full.wav"), Path(f"n{k}.asked")
            if "--again" in sys.argv or not asked.exists() or asked.read_text() != mark: full.unlink(missing_ok=True)   # a take that failed the check is cut again, not recorded again
            for f in (raw, key): f.unlink(missing_ok=True)
            asked.write_text(mark); todo.append((k, text, raw, key, mark))
    def record(job):
        k, text, raw, key, mark = job
        try: charon.record(text, str(raw)); key.write_text(mark)
        except AssertionError as e: return f"Part {k + 1}: {e}."
    with ThreadPoolExecutor(3) as ex: bad = [e for e in ex.map(record, todo) if e]      # all parts at once: a reel's three take as long as the longest one
    if bad: sys.exit(" ".join(bad) + " Finished parts are kept, so run the same command again.")
    dry = [charon.shape(sf.read(f"n{k}_raw.wav")[0]) for k in range(len(parts))]
    y = np.concatenate(dry); sf.write("dry.wav", y, SR)
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower()); W = [(i, w) for i, (t, _) in enumerate(L) for w in t.split()]
    heard = [w for g in WhisperModel("base.en", device="cpu", compute_type="int8").transcribe("dry.wav", word_timestamps=True)[0] for w in g.words]; T = [None] * len(W)
    for tag, a, b, c, d in difflib.SequenceMatcher(None, [norm(w) for _, w in W], [norm(h.word) for h in heard], False).get_opcodes():
        if b > a and d > c:
            for n in range(a, b): T[n] = (heard[c + n - a].start, heard[c + n - a].end) if tag == "equal" else tuple(heard[c].start + (heard[d - 1].end - heard[c].start) * (n - a + q) / (b - a) for q in (0, 1))
    lost = [w for (_, w), t in zip(W, T) if t is None]; print("check by ear, not heard:" if lost else "every word heard", lost or "")
    # put the written pauses in the longest silence between two lines, before the room is added, so the room sound carries through them
    quiet = np.array([np.max(np.abs(y[i:i + 240])) < 1e-3 for i in range(0, len(y), 240)]); cuts, edge = [], [0]
    for i in range(1, len(L)):
        a = max((t[1] for (j, _), t in zip(W, T) if j == i - 1 and t), default=edge[-1]); b = min((t[0] for (j, _), t in zip(W, T) if j == i and t), default=a); best, run = (0, int((a + b) * 50)), 0
        for n in range(max(0, int((min(a, b) - .4) * 100)), min(len(quiet), int((max(a, b) + .4) * 100)) + 1):
            if n < len(quiet) and quiet[n]: run += 1
            else: best = max(best, (run, n - run // 2)); run = 0
        if best[0] < 5: print("no clean silence before line", i + 1, "so listen there")
        edge.append(best[1] / 100); cuts.append((best[1] * 240, max(0, L[i - 1][1] - best[0] / 100) if L[i - 1][1] != GAP else 0))
    cuts.append((len(y), L[-1][1] if L[-1][1] != GAP else 0)); z, p, add, shift = [np.zeros(int(lead * SR))], 0, lead, []
    for at, more in cuts: z += [y[p:at], np.zeros(int(more * SR))]; p = at; shift.append(add); add += more
    charon.mic(np.concatenate(z), str(dst.with_suffix(".wav")))
    if dst.suffix != ".wav": subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(dst.with_suffix(".wav")), "-b:a", "192k", str(dst)], check=True)
    words = [dict(line=i, word=w, start=round(t[0] + shift[i], 3), end=round(t[1] + shift[i], 3)) for (i, w), t in zip(W, T) if t]; stamp = lambda s: f"{int(s // 3600):02d}:{int(s // 60 % 60):02d}:{int(s % 60):02d},{int(s * 1000 % 1000):03d}"
    rows = [(i, [w for w in words if w["line"] == i]) for i in range(len(L))]
    dst.with_suffix(".srt").write_text("\n".join(f"{i + 1}\n{stamp(w[0]['start'])} --> {stamp(w[-1]['end'])}\n{L[i][0]}\n" for i, w in rows if w)); dst.with_suffix(".json").write_text(json.dumps(words))
    print(f"{dst}: {sum(map(len, z)) / SR:.0f} s, {len(L)} lines, {len(parts)} request(s)")


def main():
    args = [a for a in sys.argv[1:] if a != "--again"]
    if len(args) == 2: args.append("narrator")
    if len(args) != 3 or args[2] not in (*VOICES, "narrator"): sys.exit(__doc__ + "\nVoices: " + "narrator, " + ", ".join(VOICES))
    who, style, speed, most, tone, space = VOICES.get(args[2], [None] * 6)
    src, dst = Path(args[0]).resolve(), Path(args[1]).resolve(); L, lead = lines(src.read_text(), src.suffix == ".md")
    if not L: sys.exit("nothing to say in " + str(src))
    if args[2] == "narrator": return narrator(L, lead, dst)
    sections, count = [[]], 0
    for i, (t, _) in enumerate(L):
        n = len(t.split())
        if count + n > SECTION and sections[-1]: sections.append([]); count = 0
        sections[-1].append((f"{i:03d}", t)); count += n
    sys.modules["script"] = types.SimpleNamespace(SECTIONS=sections); sys.path.insert(0, str(KIT)); import cut, voice
    voice.STYLE = style or voice.STYLE; cut.SPEED = speed; cut.tight.__defaults__ = (most,)
    work = dst.with_name(dst.stem + "_parts"); work.mkdir(parents=True, exist_ok=True); os.chdir(work)
    for k, s in enumerate(sections):
        text = "\n\n".join(t for _, t in s); mark = hashlib.sha256((voice.STYLE + text).encode()).hexdigest(); f = Path(f"s{k}.key")
        if "--again" in sys.argv or not f.exists() or f.read_text() != mark or not Path(f"s{k}.wav").exists():
            Path(f"s{k}.wav").unlink(missing_ok=True); voice.ask(who, text, f"s{k}.wav")
            if not Path(f"s{k}.wav").exists(): sys.exit(f"Gemini gave no audio for part {k + 1}. The finished parts are kept, so run it again later.")
            f.write_text(mark)
    cut.main(); done, SR = json.load(open("lines.json")), cut.SR
    t, sound, words, srt = lead, [np.zeros(int(lead * SR))], [], []; stamp = lambda s: f"{int(s // 3600):02d}:{int(s // 60 % 60):02d}:{int(s % 60):02d},{int(s * 1000 % 1000):03d}"
    for i, (text, gap) in enumerate(L):
        x = cut.load(done[f"{i:03d}"]["file"]); end = t + len(x) / SR
        words += [dict(line=i, word=w, start=round(t + a, 3), end=round(t + b, 3)) for w, a, b in done[f"{i:03d}"]["words"]]
        srt.append(f"{i + 1}\n{stamp(t)} --> {stamp(end)}\n{text}\n"); sound += [x, np.zeros(int(gap * SR))]; t = end + int(gap * SR) / SR
    sound = np.concatenate(sound + [np.zeros(SR // 2)]); sound = sound if space is None else room(sound, SR, space)
    w = wave.open("joined.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(sound, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    measure = lambda f, af: float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", af + "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
    chain = f"{tone}volume={-16.5 - measure('joined.wav', tone):.2f}dB,aresample=96000,alimiter=limit=0.7:level=false,aresample=48000"
    wav = dst.with_suffix(".wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "joined.wav", "-af", chain, str(wav)], check=True)
    if dst.suffix != ".wav": subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-b:a", "192k", str(dst)], check=True)
    dst.with_suffix(".srt").write_text("\n".join(srt)); dst.with_suffix(".json").write_text(json.dumps(words))
    print(f"{dst}: {t:.0f} s, {len(L)} lines, {len(sections)} request(s), {measure(str(dst), ''):.1f} LUFS")


if __name__ == "__main__": main()
