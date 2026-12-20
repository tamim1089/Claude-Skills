"""Use real software on a hidden screen, film it, and hand the film to Recordly.

    with Screen("out/demo") as s:
        s.open("xterm -fa 'DejaVu Sans Mono' -fs 30 -geometry 80x22+200+150")
        s.record()
        s.click(900, 500)
        with s.zoom(900, 400, depth=2):
            s.type("openssl version"); s.key("Return"); s.wait(2)

Writes demo.mp4, demo.mp4.cursor.json and demo.recordly. Then run recordly_export.sh.
Run this file directly for a short self-check.
"""
import contextlib, json, os, re, shlex, signal, subprocess, sys, time



class Screen:
    def __init__(self, out, size=(2560, 1440), display=":97", fps=60):   # bigger than 1080p, so zooms stay sharp
        self.out, self.display, self.fps = os.path.abspath(out), display, fps
        self.w, self.h = size
        self.env = {**os.environ, "DISPLAY": display, "QT_QPA_PLATFORM": "xcb", "GDK_BACKEND": "x11"}
        self.env.pop("WAYLAND_DISPLAY", None)
        self.procs, self.points, self.zooms, self.film = [], [], [], None
        self.x, self.y, self.t0 = self.w // 2, self.h // 2, None

    def __enter__(self):
        os.makedirs(os.path.dirname(self.out), exist_ok=True)
        if os.path.exists(f"/tmp/.X11-unix/X{self.display[1:]}"):
            raise SystemExit(f"display {self.display} is in use, pick another")
        self._start(["Xvfb", self.display, "-screen", "0", f"{self.w}x{self.h}x24", "-nolisten", "tcp", "-wr"])
        time.sleep(1)
        return self

    def __exit__(self, failed, *_):
        try:
            if self.film:
                self._stop_film()
                if not failed:
                    self._save()
        finally:
            for p in reversed(self.procs):   # only what this script started
                with contextlib.suppress(ProcessLookupError):
                    os.killpg(p.pid, signal.SIGTERM)

    def _start(self, cmd, **kw):
        p = subprocess.Popen(cmd, env=self.env, start_new_session=True,
                             stdout=subprocess.DEVNULL, **{"stderr": subprocess.DEVNULL, **kw})
        self.procs.append(p)
        return p

    def _x(self, *args):
        subprocess.run(["xdotool", *map(str, args)], env=self.env, check=True)

    def open(self, cmd, wait=3):
        self._start(shlex.split(cmd))
        time.sleep(wait)

    def record(self):
        self._x("mousemove", self.x, self.y)
        self.film = self._start(
            ["ffmpeg", "-y", "-hide_banner", "-f", "x11grab", "-draw_mouse", "0", "-framerate", str(self.fps),
             "-video_size", f"{self.w}x{self.h}", "-i", self.display, "-c:v", "libx264", "-preset", "ultrafast",
             "-crf", "16", "-pix_fmt", "yuv420p", self.out + ".mp4"], stderr=subprocess.PIPE, text=True)
        # x11grab reports the wall-clock time of its first frame, so pointer and film share one clock
        for line in self.film.stderr:
            m = re.search(r"start: (\d+\.\d+)", line)
            if m:
                self.t0 = float(m[1])
                break
        else:
            raise SystemExit("ffmpeg did not start filming")
        import threading
        threading.Thread(target=self.film.stderr.read, daemon=True).start()   # keep the pipe from filling
        self._log("move")
        self.wait(0.6)

    def _stop_film(self):
        self._log("move")
        self.film.send_signal(signal.SIGINT)
        self.film.wait(30)

    def now(self):
        return int((time.time() - self.t0) * 1000)

    def _log(self, kind):
        self.points.append({"timeMs": max(0, self.now()), "cx": self.x / self.w, "cy": self.y / self.h,
                            "interactionType": kind, "cursorType": "arrow"})

    def move(self, x, y, seconds=0.7):
        x0, y0, start = self.x, self.y, time.time()
        while (p := min(1, (time.time() - start) / seconds)) < 1:
            e = p * p * (3 - 2 * p)
            self.x, self.y = x0 + (x - x0) * e, y0 + (y - y0) * e
            self._x("mousemove", int(self.x), int(self.y))
            self._log("move")
            time.sleep(1 / 60)
        self.x, self.y = x, y
        self._x("mousemove", x, y)
        self._log("move")

    def click(self, x, y, double=False):
        self.move(x, y)
        self.wait(0.15)
        self._log("double-click" if double else "click")
        self._x("click", "--repeat", 2 if double else 1, "--delay", 90, 1)
        self._log("mouseup")

    def type(self, text, per_second=14):
        self._x("type", "--delay", int(1000 / per_second), "--", text)

    def key(self, name):
        self._x("key", name)

    def wait(self, seconds):
        time.sleep(seconds)

    def until(self, second):
        """Wait for a time in the film, to land an action on a word of the voice."""
        time.sleep(max(0, second - self.now() / 1000))

    @contextlib.contextmanager
    def zoom(self, x, y, depth=2):
        """Depth 1 to 6 is 1.25x, 1.5x, 1.8x, 2.2x, 3.5x, 5x, centred on x, y."""
        start = self.now()
        yield
        self.zooms.append({"id": f"zoom-{len(self.zooms) + 1}", "startMs": start, "endMs": self.now(),
                           "depth": depth, "focus": {"cx": x / self.w, "cy": y / self.h}, "mode": "manual"})

    def _save(self):
        with open(self.out + ".mp4.cursor.json", "w") as f:
            json.dump({"version": 2, "samples": self.points}, f)
        with open(self.out + ".recordly", "w") as f:
            # Recordly keeps only two exact motion presets and resets anything else. This is its "smooth" one.
            json.dump({"version": 2, "videoPath": self.out + ".mp4", "editor": {
                "wallpaper": "#ffffff", "padding": 0, "borderRadius": 0, "shadowIntensity": 0, "aspectRatio": "native",
                "showCursor": True, "cursorSize": 2.5, "cursorSmoothing": 0.67, "cursorSpringMassMultiplier": 1.29,
                "cursorSpringStiffnessMultiplier": 0.92, "cursorSpringDampingMultiplier": 1.36,
                "cursorClickBounce": 2, "cursorClickBounceDuration": 350, "cursorSway": 0,
                "cursorMotionBlur": 0, "zoomMotionBlur": 0, "zoomInDurationMs": 1522.575, "zoomOutDurationMs": 1015.05,
                "zoomInEasing": "smooth", "zoomOutEasing": "smooth", "zoomRegions": self.zooms}}, f, indent=1)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out/check"
    with Screen(out) as s:
        s.open("xterm -fa 'DejaVu Sans Mono' -fs 24 -bg white -fg black -geometry 88x22+60+60 -e bash --norc")
        s.type("PS1='$ '; clear", 60); s.key("Return"); s.wait(0.5)
        s.record()
        s.click(900, 420)
        with s.zoom(800, 300, depth=2):
            for word in ("hello", "hellp"):
                s.type(f"printf {word} | openssl dgst -sha256"); s.key("Return"); s.wait(1.5)
        s.move(1500, 1000)
        s.wait(1.2)
    for ext in (".mp4", ".mp4.cursor.json", ".recordly"):
        assert os.path.getsize(os.path.abspath(out) + ext) > 100, ext
    pts = json.load(open(out + ".mp4.cursor.json"))["samples"]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out + ".mp4"]))
    assert abs(dur - pts[-1]["timeMs"] / 1000) < 0.5, (dur, pts[-1]["timeMs"])
    print(f"ok: {dur:.1f} s filmed, {len(pts)} pointer samples")
