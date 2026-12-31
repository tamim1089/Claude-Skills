"""Split each recorded section into its lines, cutting only in the middle of real silence, and time every word."""
import os, json, re, wave, difflib, subprocess, numpy as np
from faster_whisper import WhisperModel
from script import SECTIONS

SR = 24000
SPEED = 1.12        # faster speech at the same pitch. 1.0 is the voice as recorded, which the user found a bit slow
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
NUM = dict(zip("zero one two three four five six seven eight nine ten thirty forty seventy".split(), "0 1 2 3 4 5 6 7 8 9 10 30 40 70".split()))
key = lambda w: NUM.get(norm(w), norm(w))


def load(f):
    w = wave.open(f); assert w.getframerate() == SR and w.getnchannels() == 1
    return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768


def loud(x, win=.02):
    n = int(win * SR); m = len(x) // n
    return np.sqrt(np.mean(x[:m * n].reshape(m, n) ** 2, axis=1)), win


def tight(out, most=.5):
    """Shorten long silences inside a line to `most` seconds by taking out their middle. Speech is never touched."""
    for k, l in out.items():
        full = load(l["file"]); e, win = loud(full); floor = .02 * np.percentile(e, 95); x = full[int(l["a"] * SR):int(l["b"] * SR)]
        e, _ = loud(x); q = list(e < floor) + [False]; cuts = []; start = None
        for n, v in enumerate(q):
            if v and start is None: start = n
            if not v and start is not None:
                if (n - start) * win > most: mid = (start + n) / 2 * win; half = ((n - start) * win - most) / 2; cuts.append((mid - half, mid + half))
                start = None
        keep, p = [], 0
        for a, b in cuts: keep.append(x[int(p * SR):int(a * SR)]); p = b
        y = np.concatenate(keep + [x[int(p * SR):]]); shift = lambda t: t - sum(min(max(t - a, 0), b - a) for a, b in cuts)
        l["words"] = [(w, shift(u), shift(v)) for w, u, v in l["words"]]
        w = wave.open(f"line_{k}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"line_{k}.wav", "-af", f"atempo={SPEED}", "-ar", str(SR), "fast.wav"], check=True)
        y = load("fast.wav"); l["words"] = [(w, u / SPEED, v / SPEED) for w, u, v in l["words"]]
        os.replace("fast.wav", f"line_{k}.wav"); l.update(file=f"line_{k}.wav", a=0.0, b=len(y) / SR)


def main(folder="."):
    model = WhisperModel("base.en", device="cpu", compute_type="int8"); out = {}
    for s, section in enumerate(SECTIONS):
        x = load(f"{folder}/s{s}.wav"); e, win = loud(x); quiet = e < .02 * np.percentile(e, 95)
        seg, _ = model.transcribe(f"{folder}/s{s}.wav", word_timestamps=True)
        heard = [(key(w.word), w.start, w.end) for g in seg for w in g.words]
        words = [(k, w) for k, text in section for w in text.split()]
        times = [None] * len(words)
        for tag, a, b, c, d in difflib.SequenceMatcher(None, [key(w) for _, w in words], [h[0] for h in heard], autojunk=False).get_opcodes():
            if b == a or d == c: continue
            t0, t1 = heard[c][1], heard[d - 1][2]
            for n in range(a, b): times[n] = heard[c + n - a][1:] if tag == "equal" else (t0 + (t1 - t0) * (n - a) / (b - a), t0 + (t1 - t0) * (n - a + 1) / (b - a))
        lost = [words[n] for n in range(len(words)) if times[n] is None]
        print(s, f"{len(x) / SR:.1f}s", f"{len(words) / (heard[-1][2] - heard[0][1]) * 60:.0f} words/min", "LOST" if lost else "all words heard", lost, "| extra before:", [h[0] for h in heard if h[2] <= times[0][0] + .01][:20] if times[0] else "?")
        def silence(lo, hi):
            """middle of the longest quiet stretch between two moments"""
            a, b = max(0, int(lo / win)), min(len(quiet), int(hi / win) + 1); best = (0, None); run = 0
            for n in range(a, b + 1):
                if n < b and quiet[n]: run += 1
                else:
                    if run > best[0]: best = (run, n - run / 2)
                    run = 0
            assert best[1] is not None, ("no silence", s, lo, hi)
            return best[1] * win, best[0] * win
        edges = []
        firsts = [next(n for n, w in enumerate(words) if w[0] == k) for k, _ in section]
        for q, f in enumerate(firsts):
            if q == 0:
                before = [h for h in heard if h[2] <= times[0][0] + .01]
                edges.append(silence(before[-1][2] - .3, times[0][0] + .2)[0] if before else 0)
            else:
                m, length = silence(times[f - 1][1] - .25, times[f][0] + .25)
                if length < .16: m, length = silence(times[f - 1][1] - .9, times[f][0] + .9)        # the word times were off, so look wider for the real pause
                edges.append(m)
                if length < .16: print("   short gap before", section[q][0], round(length, 2))
        edges.append(len(x) / SR)
        for q, (k, text) in enumerate(section):
            a, b = edges[q], edges[q + 1]
            on = np.nonzero(e[int(a / win):int(b / win)] > .05 * np.percentile(e, 95))[0]
            a2, b2 = max(a, a + on[0] * win - .18), min(b, a + on[-1] * win + .35)        # keep the breath before and the fade after
            ws = [(key(w), times[n][0] - a2, times[n][1] - a2) for n, (kk, w) in enumerate(words) if kk == k and times[n]]
            out[k] = dict(file=f"s{s}.wav", a=float(a2), b=float(b2), text=text, words=[(w, float(u), float(v)) for w, u, v in ws])
    tight(out)
    json.dump(out, open("lines.json", "w"), indent=1)
    x = {k: load(v["file"])[int(v["a"] * SR):int(v["b"] * SR)] for k, v in out.items()}
    ref = np.percentile(np.abs(np.concatenate(list(x.values()))), 99)
    print("loudest sound in the first and last 20 ms of any line:", round(max(max(np.abs(c[:480]).max(), np.abs(c[-480:]).max()) for c in x.values()) / ref, 3), "of normal speech")


if __name__ == "__main__":
    main()
