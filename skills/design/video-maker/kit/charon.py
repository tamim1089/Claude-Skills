"""The narrator the user locked on 2026-12-27 and made the default on 2026-12-31: Charon, American English with barely a trace of Arabic, casual, breaths, small room.
say.py uses this. The sound settings are locked, so ask the user before changing STYLE, ROOM, AIR or anything in shape() and mic()."""
import glob, re, subprocess, os, sys, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 24000; h = SR // 100
# until 2026-12-31: a good university tutor at a whiteboard with "a natural Gulf Arab accent". The user then asked for "a bit more casual and just a bit arab", and the same day for "more alive". A "light Arab accent, just a touch of it" was still "too arabic", so the accent is American now
STYLE = "A guy with a deep, low voice has just found out something he loves, and he is telling his best friend, who is sitting next to him. He is wide awake, enjoying himself, and he talks briskly. His voice stays low and in his chest the whole time. It lifts for a moment when something is surprising, drops and slows down on the word that matters, and hurries through the easy words. You can hear him grin at the odd details and you can hear that he is impressed. Real talking, with energy and short pauses. Never high, never squeaky, never flat, never reading aloud, never a narrator, a lecturer or an advert. He speaks natural, casual American English, and only someone listening very closely would guess that he also speaks Arabic:\n\n"
ROOM, AIR = -15, -62            # dB against the voice: room echo, background air. Was -7, -48, then -11, -56; the user asked for purer twice
MODEL = os.environ.get("TTS", "gemini-3.8-flash-tts")   # TTS=gemini-3.8-flash-lite-tts has its own daily limit: use it only as a stand-in
def record(text, out):
    """Record, then cut off the instructions, because this model reads them aloud. The uncut file is kept as _full.wav."""
    assert text, "no text on stdin"
    sys.path.insert(0, os.path.join(HERE, "python-dragon")); import voice
    from difflib import SequenceMatcher as S; from faster_whisper import WhisperModel
    full = out.replace("_raw.wav", "_full.wav"); voice.STYLE = STYLE
    if not os.path.exists(full): voice.ask("Callirrhoe" if "--callirrhoe" in sys.argv else "Charon", text, full, models=(MODEL,))
    assert os.path.exists(full), "no recording, probably the daily limit"
    W = [w for g in WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=4).transcribe(full, word_timestamps=True)[0] for w in g.words]
    k = lambda t: re.sub(r"[^a-z0-9]", "", t.lower()); want = [k(t) for t in text.split()]; got = [k(w.word) for w in W]; n = min(8, len(want))
    r, _, i = max((S(None, want[:n], got[i:i+n], False).ratio(), got[i] == want[0], -i) for i in range(len(got))); i = -i; assert r >= .6, ("cannot find the first words", got[:40])
    x, _ = sf.read(full); c = 0
    if i:
        a, b = int((W[i-1].end-.3)*100), int((W[i].start+.15)*100); q = np.r_[[np.sqrt(np.mean(x[m*h:(m+1)*h]**2)) < .03*np.percentile(np.abs(x), 99) for m in range(a, b)], False]; run = 0; best = (0, 0)
        for m, v in enumerate(q):
            if v: run += 1
            else: best = max(best, (run, a+m-run//2)); run = 0
        assert best[0] >= 10, "no silence before the first word, listen to the _full file"; c = best[1]*h
    m = S(None, want, got[i:], False).ratio(); print(f"cut {c/SR:.1f}s of spoken instructions, words match {m:.3f}")
    assert m >= .88, "bad take: words missing, or instructions read again in the middle. Move the _full file away and record again"
    sf.write(out, x[c:], SR)
def db(x): return 20*np.log10(np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0, len(x)-h+1, h)])+1e-9)
def gaps(x, least):
    e = db(x); q = np.r_[False, e < np.percentile(e, 95)-26, False]; d = np.flatnonzero(np.diff(q.astype(int))); return [(a, b) for a, b in zip(d[::2], d[1::2]) if b-a >= least], e
found = [(0,)*5 + (sf.read(f)[0],) for f in sorted(glob.glob(os.path.join(HERE, "breaths", "*.wav")))]
def shape(x):
    """Let words die away, throw out stray air, set the gaps, put a breath in the long ones."""
    gs, e = gaps(x, 25); top = np.percentile(e, 95); out = []; p = 0; rng = np.random.default_rng(3); k = 0; log = []
    for a, b in gs:
        n = b-a; tail = min(12, n//3); head = 3
        if a == 0: p = (b-head)*h; continue
        if b >= len(e)-2: out.append(x[p:(a+tail)*h]*np.r_[np.ones((a+tail)*h-p-tail*h), np.cos(np.linspace(0, np.pi/2, tail*h))**2]); p = len(x); break
        w = x[p:(a+tail)*h].copy(); w[-tail*h:] *= np.cos(np.linspace(0, np.pi/2, tail*h))**2; out.append(w)      # word dies away, stray air goes
        want = .26 if n < 45 else .42 if n < 70 else .56+.1*rng.random()
        mid = np.zeros(int(max(.05, want-(tail+head)/100)*SR))
        if n >= 70 and found:
            z = found[k % min(3, len(found))][5].copy(); k += 1; m = len(z); z *= np.sin(np.linspace(0, np.pi, m))**.6; z *= 10**((top-31-20*np.log10(np.sqrt(np.mean(z**2))))/20)
            rest = int(.07*SR); need = m+rest+int(.12*SR)
            if len(mid) < need: mid = np.zeros(need)
            mid[-rest-m:-rest] += z; log.append(f"{(sum(map(len,out))+len(mid)-rest-m)/SR:.2f}-{(sum(map(len,out))+len(mid)-rest)/SR:.2f}")
        out.append(mid); p = (b-head)*h
    if p < len(x): out.append(x[p:])
    y = np.r_[np.zeros(int(.25*SR)), np.concatenate(out), np.zeros(int(.7*SR))]; print(f"{len(y)/SR:.1f}s, breaths at", log)
    return y
def mic(y, out):
    """Arm's length, small furnished room, low air sound (no hiss)."""
    y = sosfilt(butter(2, 120, "high", fs=SR, output="sos"), y); r = np.random.default_rng(7); n = int(.34*SR); t = np.arange(n)/SR
    ir = r.standard_normal(n)*10**(-3*t/.34); ir[:72] = 0; ir = sosfilt(butter(1, [200, 5000], "band", fs=SR, output="sos"), ir); w = fftconvolve(y, ir)[:len(y)]
    y = y + w/np.std(w)*np.std(y)*10**(ROOM/20)
    air = sosfilt(butter(1, [80, 500], "band", fs=SR, output="sos"), r.standard_normal(len(y))); y = y + air/np.std(air)*np.std(y)*10**(AIR/20)
    sf.write("t.wav", y/2, SR); q = subprocess.run("ffmpeg -hide_banner -i t.wav -af ebur128 -f null -", shell=True, capture_output=True, text=True).stderr
    g = -17-float(re.findall(r"I:\s+(-?[\d.]+) LUFS", q)[-1])
    subprocess.run(["ffmpeg","-v","error","-y","-i","t.wav","-af",f"equalizer=f=450:t=q:w=1:g=2,volume={g:.2f}dB,aresample=96000,alimiter=limit=0.8:level=false,aresample=48000",out], check=True); os.remove("t.wav")
    z, s2 = sf.read(out); hh = s2//100; e = 20*np.log10(np.array([np.sqrt(np.mean(z[i:i+hh]**2)) for i in range(0, len(z)-hh, hh)])+1e-9); print("gaps now", round(np.percentile(e, 80)-np.percentile(e, 3)), "dB below the voice")
