"""Film a real Ubuntu GNOME desktop that is already running on a hidden screen (see kit/desktop/).

    with Desk("takes/intercept") as d:
        d.record()
        d.click(264, 922); d.mark("cart")      # mark = an action the edit can put on a word of the voice
        d.wait(2)

Writes intercept.mp4, intercept.mp4.cursor.json, intercept.recordly and intercept.events.json.
"""
import json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from screen import Screen

ENV = "/tmp/claude-1000/s/688897330166/scratchpad/burp/env.sh"     # written by the desktop session on start


class Desk(Screen):
    def __init__(self, out, display=":99", fps=30, **kw):
        super().__init__(out, display=display, fps=fps, **kw)
        self.events = []
        if os.path.exists(ENV):       # the session's own variables, so launched apps join that desktop
            for line in open(ENV):
                k, _, v = line.removeprefix("export ").strip().partition("=")
                self.env[k] = v.strip('"')
        self.env["DISPLAY"] = display

    def __enter__(self):              # the desktop is already running: attach, start nothing
        os.makedirs(os.path.dirname(self.out), exist_ok=True)
        out = subprocess.run(["xdotool", "getmouselocation"], env=self.env, capture_output=True, text=True).stdout
        self.x, self.y = (int(p.split(":")[1]) for p in out.split()[:2])
        return self

    def mark(self, name):
        self.events.append({"name": name, "ms": self.now()})

    def _save(self):
        super()._save()
        json.dump(self.events, open(self.out + ".events.json", "w"), indent=1)


if __name__ == "__main__":          # self-check: 4 s of the desktop, one marked move
    with Desk("/tmp/claude-1000/s/688897330166/scratchpad/burp/takes/check") as d:
        d.record(); d.move(1280, 720); d.mark("centre"); d.wait(2)
    base = d.out
    n = int(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", base + ".mp4"]))
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", base + ".mp4"]))
    ev = json.load(open(base + ".events.json"))
    assert ev and ev[0]["name"] == "centre", ev
    print(f"ok: {dur:.1f} s, {n} frames ({n / dur:.1f} fps), event at {ev[0]['ms']} ms")
