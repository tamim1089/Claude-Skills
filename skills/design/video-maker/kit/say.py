#!/usr/bin/env python3
"""Text in, finished lesson voice out.

    python3 say.py script.txt voice.mp3              the locked voice (see SKILL.md). Text, or a teaching-film beat table (.md)
    python3 say.py script.txt voice.mp3 detroit      another voice from VOICES below

Blank lines split the text into lines. [pause 4] leaves 4 seconds of silence. Also writes voice.wav, voice.srt and voice.json (word times).
Run it again after an edit and only the changed sections are recorded. --again records everything afresh."""
import hashlib, json, os, re, subprocess, sys, types, wave
from pathlib import Path
import numpy as np
KIT = Path(__file__).resolve().parent / "python-dragon"
WARM = re.search(r'^WARM = "([^"]+)"', (KIT / "film.py").read_text(), re.M).group(1)
TALK = "Say this the way a real person talks, thinking as he goes, to one friend across a table. Normal chest voice, dry and close. Not a narrator, not breathy, not soft, no smile in the voice, no drama. Uneven pace: quick through the easy words, slower on the number. Short pauses. He is {}. Keep the accent natural and light, never exaggerated:\n\n"
VOICES = {          # Gemini voice, direction (None: the locked one), speed, longest silence inside a line, tone filter, room (dB of reflections against the voice, None: none)
    "locked": ("Charon", None, 1.12, .5, WARM + ",", None),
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


def main():
    args = [a for a in sys.argv[1:] if a != "--again"]
    if len(args) == 2: args.append("locked")
    if len(args) != 3 or args[2] not in VOICES: sys.exit(__doc__ + "\nVoices: " + ", ".join(VOICES))
    who, style, speed, most, tone, space = VOICES[args[2]]
    src, dst = Path(args[0]).resolve(), Path(args[1]).resolve(); L, lead = lines(src.read_text(), src.suffix == ".md")
    if not L: sys.exit("nothing to say in " + str(src))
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
