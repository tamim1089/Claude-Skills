#!/usr/bin/env python3
"""Drive a copy of the user's real Brave profile over the Chrome DevTools Protocol.

  brave.py start [--visible] [--no-login]   open Brave on a private copy of the profile
  brave.py text URL [--wait S] [--scroll]   print the page's text
  brave.py links URL [--wait S] [--scroll]  print every link: text <tab> address
  brave.py shot URL OUT.png [--full] [--wait S] [--size 1920x1080]
  brave.py crawl URLS.txt OUTDIR [--wait S] [--scroll]   text, links and a screenshot of each address
  brave.py eval URL 'JS' [--wait S]         run JavaScript in the page, print the result as JSON
  brave.py stop                             close that Brave only, and delete the copy

The live Brave is never attached to, closed or changed.
"""
import argparse, base64, json, os, re, shutil, signal, subprocess, sys, tempfile, time, urllib.parse, urllib.request
import websocket

RUN = os.environ.get("XDG_RUNTIME_DIR") or tempfile.gettempdir()      # tmpfs, readable by this user only
STATE, PREFIX = os.path.join(RUN, "brave-cdp.json"), "brave-cdp-"
BUILDS = [("brave-browser-nightly", "Brave-Browser-Nightly"), ("brave-browser-beta", "Brave-Browser-Beta"), ("brave-browser", "Brave-Browser")]


def build():
    """The installed Brave whose profile was used last: an unused build has no Local State."""
    found = []
    for exe, name in BUILDS:
        src = os.path.expanduser(f"~/.config/BraveSoftware/{name}")
        key = os.path.join(src, "Local State")
        if shutil.which(exe) and os.path.exists(key): found.append((os.path.getmtime(key), exe, src))
    if not found: sys.exit("no Brave with a used profile was found")
    return max(found)[1:]


def alive(pid):
    try: return "brave" in open(f"/proc/{pid}/cmdline").read()
    except OSError: return False


def stop(quiet=False):
    if not os.path.exists(STATE): return quiet or print("nothing to stop")
    s = json.load(open(STATE))
    if alive(s["pid"]):
        os.killpg(s["pid"], signal.SIGTERM)
        for _ in range(30):
            if not alive(s["pid"]): break
            time.sleep(.1)
        else: os.killpg(s["pid"], signal.SIGKILL)
    if os.path.basename(s["dir"]).startswith(PREFIX):   # helper processes can write Local State back while they quit
        for _ in range(12):
            shutil.rmtree(s["dir"], ignore_errors=True); time.sleep(.25)
            if not os.path.exists(s["dir"]) and subprocess.run(["pgrep", "-f", os.path.basename(s["dir"])], stdout=subprocess.DEVNULL).returncode: break
    os.remove(STATE)
    quiet or print("stopped, copy deleted:", not os.path.exists(s["dir"]))


def start(visible, no_login):
    stop(quiet=True)
    exe, src = build(); d = tempfile.mkdtemp(prefix=PREFIX, dir=RUN)   # mkdtemp is 0700
    os.mkdir(f"{d}/Default")
    if not no_login:   # Local State holds the key that decrypts Cookies, so the two go together
        for f in ("Local State", "Default/Cookies", "Default/Preferences"):
            if os.path.exists(f"{src}/{f}"): shutil.copy2(f"{src}/{f}", f"{d}/{f}")
    cmd = [exe, f"--user-data-dir={d}", "--remote-debugging-port=0", "--no-first-run", "--no-default-browser-check", "--disable-extensions",
           "--disk-cache-size=40000000", "--window-size=1920,1080", "--mute-audio",
           "--disable-background-timer-throttling", "--disable-renderer-backgrounding", "--disable-backgrounding-occluded-windows"]   # several tabs at once
    if not visible: cmd += ["--headless=new", "--force-device-scale-factor=1", "--hide-scrollbars"]
    p = subprocess.Popen(cmd + ["about:blank"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=open(f"{d}/log", "w"), start_new_session=True)
    json.dump({"pid": p.pid, "dir": d, "port": 0}, open(STATE, "w"))
    for _ in range(100):
        try:
            port = int(open(f"{d}/DevToolsActivePort").readline()); v = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=2)); break
        except (OSError, ValueError): time.sleep(.1)
    else:
        tail = open(f"{d}/log").read()[-400:]; stop(quiet=True); sys.exit("Brave did not start: " + tail)
    json.dump({"pid": p.pid, "dir": d, "port": port}, open(STATE, "w"))
    print(f"{exe} {v['Browser']}, port {port}, {'visible' if visible else 'headless'}, {'no logins' if no_login else 'logins copied'}")


class Tab:
    def __init__(self, size=(1920, 1080)):
        if not os.path.exists(STATE): sys.exit("run: brave.py start")
        self.port = json.load(open(STATE))["port"]; self.n = 0; self.status = None
        t = json.load(urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{self.port}/json/new?about:blank", method="PUT")))   # newer Chromium wants PUT
        self.id = t["id"]; self.ws = websocket.create_connection(t["webSocketDebuggerUrl"], max_size=None, suppress_origin=True, timeout=40)   # an Origin header gets a 403
        for m in ("Page.enable", "Runtime.enable", "Network.enable"): self.cmd(m)
        self.size = size
        self.cmd("Emulation.setDeviceMetricsOverride", {"width": size[0], "height": size[1], "deviceScaleFactor": 1, "mobile": False})

    def _recv(self):
        m = json.loads(self.ws.recv())
        if m.get("method") == "Network.responseReceived" and m["params"].get("type") == "Document" and m["params"].get("frameId") == self.id: self.status = m["params"]["response"]["status"]
        return m

    def cmd(self, method, params=None):
        self.n += 1; n = self.n; self.ws.send(json.dumps({"id": n, "method": method, "params": params or {}}))
        while True:
            m = self._recv()
            if m.get("id") == n:
                if "error" in m: raise RuntimeError(f"{method}: {m['error']['message']}")
                return m["result"]

    def js(self, code):
        r = self.cmd("Runtime.evaluate", {"expression": code, "returnByValue": True, "awaitPromise": True})
        if "exceptionDetails" in r: raise RuntimeError(r["exceptionDetails"].get("exception", {}).get("description", "script error"))
        return r["result"].get("value")

    def go(self, url, wait=3.0, scroll=False):
        self.status = None; r = self.cmd("Page.navigate", {"url": url})
        if r.get("errorText"): raise RuntimeError(f"{url}: {r['errorText']}")
        end = time.time() + 25
        while time.time() < end and self.js("document.readyState") != "complete": time.sleep(.25)
        last, still, end = -1, 0, time.time() + wait + 8     # then until the text stops growing for `wait` seconds
        while time.time() < end and still < wait:
            n = self.js("(document.body ? document.body.innerText.length : 0)"); still = still + .5 if n == last else 0; last = n; time.sleep(.5)
        if scroll:   # wake lazy sections
            self.js("(async () => { for (let y = 0; y < Math.min(document.documentElement.scrollHeight, 40000); y += 800) { scrollTo(0, y); await new Promise(r => setTimeout(r, 180)); } scrollTo(0, 0); })()"); time.sleep(.5)
        return self.status

    def text(self): return self.js("document.body ? document.body.innerText : ''")
    def links(self): return self.js("[...document.querySelectorAll('a[href]')].map(a => [(a.innerText || a.getAttribute('aria-label') || '').trim().replace(/\\s+/g, ' ').slice(0, 120), a.href])")

    def shot(self, out, full=False):
        w, h = self.size
        if full: c = self.cmd("Page.getLayoutMetrics")["cssContentSize"]; w, h = c["width"], min(c["height"], 12000)
        r = self.cmd("Page.captureScreenshot", {"format": "png", "captureBeyondViewport": full, "clip": {"x": 0, "y": 0, "width": w, "height": h, "scale": 1}})
        open(out, "wb").write(base64.b64decode(r["data"]))

    def close(self):
        self.ws.close()
        try: urllib.request.urlopen(f"http://127.0.0.1:{self.port}/json/close/{self.id}", timeout=3).read()
        except OSError: pass


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("do", choices=["start", "text", "links", "shot", "crawl", "eval", "stop"]); a.add_argument("args", nargs="*")
    for f in ("--visible", "--no-login", "--full", "--scroll"): a.add_argument(f, action="store_true")
    a.add_argument("--wait", type=float, default=2.0); a.add_argument("--size", default="1920x1080"); o = a.parse_args()
    if o.do == "start": return start(o.visible, o.no_login)
    if o.do == "stop": return stop()
    need = {"text": 1, "links": 1, "shot": 2, "crawl": 2, "eval": 2}[o.do]
    if len(o.args) != need: a.error(f"{o.do} needs {need} argument(s)")
    t = Tab(tuple(int(x) for x in o.size.split("x")))
    try:
        if o.do == "crawl":
            os.makedirs(o.args[1], exist_ok=True)
            for u in dict.fromkeys(l.strip() for l in open(o.args[0]) if l.strip()):
                p = urllib.parse.urlparse(u); name = re.sub(r"[^\w.-]+", "_", (p.netloc + p.path + ("_" + p.query if p.query else "")).strip("/"))[:110]
                try:
                    st = t.go(u, o.wait, o.scroll); tx = t.text(); base = os.path.join(o.args[1], name)
                    open(base + ".txt", "w").write(tx); open(base + ".links.tsv", "w").write("\n".join("\t".join(x) for x in t.links())); t.shot(base + ".png", o.full)
                    print(st, len(tx), u, flush=True)
                except Exception as e: print("FAILED", u, str(e)[:120], flush=True)
            return
        st = t.go(o.args[0], o.wait, o.scroll)
        if st and st >= 400: print(f"page answered {st}", file=sys.stderr)
        if o.do == "text": print(t.text())
        elif o.do == "links": print("\n".join("\t".join(x) for x in t.links()))
        elif o.do == "shot": t.shot(o.args[1], o.full); print(o.args[1])
        else: print(json.dumps(t.js(o.args[1]), ensure_ascii=False, indent=1))
    finally: t.close()


if __name__ == "__main__":
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)   # `| head` should end quietly
    main()
