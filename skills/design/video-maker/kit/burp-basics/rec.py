# Record chosen sections with the locked voice, paced under 3 requests a minute.
#   GEMINI_API_KEY=... python3 rec.py 0 1 2 3 4     (default: all)
import sys, time
from voice import ask
from script import SECTIONS
idx = [int(x) for x in sys.argv[1:]] or list(range(len(SECTIONS)))
for n, k in enumerate(idx):
    ask("Charon", "\n\n".join(t for _, t in SECTIONS[k]), f"s{k}.wav")
    if n < len(idx) - 1: time.sleep(22)   # keep to the free 3-a-minute limit
print("DONE", idx, flush=True)
