# Driving the user's real Brave profile over CDP — field notes for AI agents

Verified working on 2026-09-03, machine `hex`, Ubuntu 24.04, Wayland. Every command
and claim below was actually run and confirmed, not assumed.

The goal: control the user's **actual Brave browser with their real logged-in
sessions** (cookies, keyring-decrypted), navigate, wait for dynamic content, and
screenshot — for both a visible and a headless setup.

---

## TL;DR (the one thing that matters)

**Do NOT rely on the `chrome-devtools` MCP (or any "browser" MCP) to attach to the
user's Brave.** In this environment that MCP launches and drives its **own bundled
Chrome**, not Brave. It silently gave a *blank, logged-out* browser and produced a
completely wrong answer ("not logged into GitHub") while the user was in fact logged in.

**Instead: launch Brave yourself with a remote-debugging port and talk to the
Chrome DevTools Protocol (CDP) directly** over HTTP + WebSocket. That demonstrably
uses the user's real profile, cookies, and logins.

How to catch the MCP-Chrome trap in one call — run this in the page and check:
```js
async () => ({ isBrave: !!navigator.brave && await navigator.brave.isBrave(),
               ua: navigator.userAgent })
```
- Real Brave → `navigator.brave` exists, `isBrave() === true`, UA/version matches the
  Brave you launched (here **Chrome/151.0.7922.34**, Brave Nightly 151.1.94.75).
- The MCP's Chrome → `navigator.brave` is **undefined**, brands say "Google Chrome",
  a **different** version (here Chrome/150). If you see that, you are on the wrong browser.

---

## This machine's specifics (confirm equivalents on any new machine)

| Thing | Value |
|---|---|
| Brave binary | `/usr/bin/brave-browser-nightly` → `/opt/brave.com/brave-nightly/brave` |
| Version | Brave Browser Nightly `151.1.94.75` (reports `Chrome/151.0.7922.34` to CDP) |
| Default profile (user-data-dir) | `~/.config/BraveSoftware/Brave-Browser-Nightly` |
| Profiles inside it | only `Default` (no `Profile 1`, etc.) |
| Cookie DB | `<user-data-dir>/Default/Cookies` (SQLite, encrypted) |
| os_crypt key | `<user-data-dir>/Local State` (JSON, holds `os_crypt.encrypted_key`) |

Find these dynamically, never hardcode:
```bash
# which binary + profile is a running Brave using?
PID=$(ss -tlnp 2>/dev/null | grep -oP '<PORT>.*pid=\K[0-9]+' | head -1)   # if already on a port
pgrep -af 'brave-nightly/brave' | grep -v type=          # main process (no --type=)
readlink -f /proc/<PID>/exe                              # the real binary
tr '\0' '\n' < /proc/<PID>/cmdline | grep user-data-dir  # empty => the DEFAULT dir above
```

---

## A. Visible mode — drive the user's live Brave (preferred for real logins)

Login state lives in the **profile**, and cookies decrypt cleanly when Brave runs in
the user's own desktop session (keyring/D-Bus reachable). This is the most reliable path.

### 1. Fully quit Brave, then relaunch with the debug port
The flag is ignored if an instance is already running (it just focuses the old window),
so quit first.
```bash
pkill -TERM -f '/opt/brave.com/brave-nightly/brave'
# wait until gone, then:
brave-browser-nightly --remote-debugging-port=9222 --restore-last-session
```
- No `--user-data-dir` ⇒ uses the **Default** profile (the user's real one). Good.
- `--restore-last-session` brings their tabs back.
- Launch it from a shell that carries the desktop session env (see §C) so it lands in
  the real session. On this machine the agent's shell already had:
  `DISPLAY=:0`, `WAYLAND_DISPLAY=wayland-0`, `XDG_RUNTIME_DIR=/run/user/1000`,
  `DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus`.

### 2. Confirm the endpoint is your Brave
```bash
curl -s http://127.0.0.1:9222/json/version   # Browser should be Chrome/151… (your Brave)
curl -s http://127.0.0.1:9222/json           # lists real tabs => you'll SEE the user's tabs
```
If `/json` shows the user's actual tabs and extensions, you're on the real profile.

---

## B. Headless mode — quick, non-disruptive (VERIFIED to keep logins)

You cannot open a second instance on the **same** `user-data-dir` (single-instance
lock). So to run headless *without* disturbing the user's live browser, drive a
**copy** of the profile. Cookies still decrypt headless **as long as the launching
shell has keyring/D-Bus env** (§C) — confirmed: `dotcom_user` came out correctly.

### 1. Make a lean copy — MUST include `Local State`
`Local State` holds the AES key that decrypts `Cookies`. Omit it and every cookie is
unreadable (silent logged-out). Minimum viable copy:
```bash
SRC=~/.config/BraveSoftware/Brave-Browser-Nightly
DST=/tmp/brave-clone            # anywhere writable
mkdir -p "$DST/Default"
cp -f "$SRC/Local State"        "$DST/Local State"        # the decrypt key — REQUIRED
cp -f "$SRC/Default/Cookies"    "$DST/Default/Cookies"     # the session cookies
cp -f "$SRC/Default/Preferences" "$DST/Default/Preferences" 2>/dev/null || true
# (Copying while Brave runs is fine for read; the SQLite file copies cleanly enough.)
```

### 2. Launch headless on a DIFFERENT port
```bash
brave-browser-nightly --headless=new \
  --remote-debugging-port=9223 \
  --user-data-dir="$DST" \
  --no-first-run --no-default-browser-check about:blank &
```
`--headless=new` needs no display. Confirm: `curl -s http://127.0.0.1:9223/json/version`.

### 3. When done, kill just the clone
```bash
pkill -f "user-data-dir=$DST"
```

Same profile headless (not a copy) is only safe when the user's Brave is fully closed —
then you can point headless straight at the real `user-data-dir`.

---

## C. The keyring / session-env gotcha (why cookies "don't decrypt")

Brave on Linux encrypts cookies with a key stored in the OS keyring
(gnome-keyring/kwallet) via `os_crypt`, reached over the session D-Bus. A browser
started from a bare/background shell with **no** `DBUS_SESSION_BUS_ADDRESS` /
`XDG_RUNTIME_DIR` can't reach the keyring → cookies fail to decrypt → the profile
looks *logged out* even though it isn't.

Before launching Brave from a script, make sure the shell has these (pull them from an
existing session process if missing):
```bash
# copy the live session env from any process in the user's GUI session, e.g. the wrapper:
cat /proc/<gui-pid>/environ | tr '\0' '\n' | grep -E \
  '^(DISPLAY|WAYLAND_DISPLAY|XDG_RUNTIME_DIR|DBUS_SESSION_BUS_ADDRESS|XAUTHORITY|XDG_SESSION_TYPE)='
```
On this machine the agent's own shell already had them, so no extra work was needed.

---

## D. Talking to CDP directly (no MCP)

### HTTP control endpoints
- `GET  /json/version` → browser info + `webSocketDebuggerUrl` (browser-level socket).
- `GET  /json` → list of targets (tabs/pages/workers) each with a `webSocketDebuggerUrl`.
- `PUT  /json/new?<url>` → open a new tab (newer Chromium requires **PUT**, not GET).
- `GET  /json/close/<id>` → close a target.

### WebSocket handshake — the Origin 403 trap
Chromium ≥111 rejects a CDP WebSocket whose `Origin` header isn't allow-listed:
```
Handshake status 403 Forbidden … Use --remote-allow-origins=…
```
Two fixes (either works):
1. **Client side (no relaunch):** don't send an Origin header.
   With Python `websocket-client`: `create_connection(url, suppress_origin=True)`.
2. **Browser side:** add `--remote-allow-origins=http://127.0.0.1:9222` (or `=*`) at launch.

### Reading cookies incl. httpOnly session cookies — ground truth
`document.cookie` **hides** httpOnly cookies (like `user_session`). For a definitive
login check use CDP `Storage.getCookies` on the browser socket:
```python
import json, urllib.request, websocket   # pip: websocket-client
ver = json.load(urllib.request.urlopen("http://127.0.0.1:9222/json/version"))
ws  = websocket.create_connection(ver["webSocketDebuggerUrl"],
                                  max_size=None, suppress_origin=True)
def cmd(method, params=None, _i=[0]):
    _i[0]+=1; n=_i[0]
    ws.send(json.dumps({"id":n,"method":method,"params":params or {}}))
    while True:
        m=json.loads(ws.recv())
        if m.get("id")==n: return m
cookies = cmd("Storage.getCookies")["result"]["cookies"]
gh = {c["name"]: c["value"] for c in cookies if c.get("domain","").endswith("github.com")}
print(gh.get("dotcom_user"), gh.get("logged_in"))   # -> 'tamim1089' 'yes'
```
GitHub login tell-tales: `logged_in=yes`, `dotcom_user=<username>` (both non-httpOnly),
`user_session` + `__Host-user_session_same_site` (httpOnly). Absence of `logged_in`/
`dotcom_user` = not signed in.

---

## E. Screenshot pipeline (full-page, waits for load)

Drive a **page** target's socket (from `/json` or `PUT /json/new?<url>`):
```python
import json, urllib.request, websocket, base64, time
tab = json.load(urllib.request.urlopen(
        urllib.request.Request("http://127.0.0.1:9222/json/new?https://github.com/dashboard",
                               method="PUT")))
ws = websocket.create_connection(tab["webSocketDebuggerUrl"],
                                 max_size=None, suppress_origin=True, timeout=30)
def cmd(m,p=None,_i=[0]):
    _i[0]+=1; n=_i[0]; ws.send(json.dumps({"id":n,"method":m,"params":p or {}}))
    while True:
        x=json.loads(ws.recv())
        if x.get("id")==n: return x
def wait_event(name, t=25):
    end=time.time()+t
    while time.time()<end:
        m=json.loads(ws.recv())
        if m.get("method")==name: return m

cmd("Page.enable"); cmd("Runtime.enable")
cmd("Page.navigate", {"url":"https://github.com/dashboard"})
wait_event("Page.loadEventFired")          # dynamic wait, not a fixed sleep
time.sleep(2)                               # settle async widgets (tune per site)

# verify identity before trusting the shot
who = cmd("Runtime.evaluate", {"returnByValue":True,
    "expression":"(document.querySelector('meta[name=\\\"user-login\\\"]')||{}).content"})
print("user:", who["result"]["result"]["value"])   # -> tamim1089

m  = cmd("Page.getLayoutMetrics")["result"]
cs = m.get("cssContentSize") or m["contentSize"]
shot = cmd("Page.captureScreenshot", {"format":"png","captureBeyondViewport":True,
        "clip":{"x":0,"y":0,"width":cs["width"],
                "height":min(cs["height"],4000),"scale":1}})
open("github-home.png","wb").write(base64.b64decode(shot["result"]["data"]))
ws.close()
```
Notes:
- **Dynamic waiting**: prefer `Page.loadEventFired` / `Network` idle / polling for a
  specific selector via `Runtime.evaluate`, over blind `sleep`.
- **Full page**: `captureBeyondViewport:true` + a `clip` from `getLayoutMetrics`
  (`cssContentSize`). Cap the height (CDP/Skia bitmap limits ~ a few thousand px).
- Deliver the PNG to the user with `SendUserFile` (`display:"render"`).

---

## E2. Viewport & scale — get a real 16:9 desktop shot (don't ship a "mobile" dump)

Two separate things went wrong the first time and both make the output look like a
narrow phone screenshot:

1. **`captureBeyondViewport:true` = full-page.** It stitches the entire scroll height,
   so you get a tall skinny strip (e.g. 1028×4000), not a screen. Use it **only** when
   the user explicitly wants the whole page. For a normal "what the screen looks like"
   shot, capture the **viewport only** (no `captureBeyondViewport`).
2. **Width below the site's desktop breakpoint.** GitHub (and most sites) collapse to a
   compact/mobile layout under ~1012–1280px CSS width. If the rendered width is small,
   you get the mobile chrome even on "desktop". Force a real desktop width.

**Do this for a standard 16:9 desktop screenshot (verified — full 3-column GitHub layout):**
```bash
# at launch:
brave-browser-nightly --headless=new --remote-debugging-port=9225 \
  --user-data-dir="$DST" --window-size=1920,1080 --force-device-scale-factor=1 --hide-scrollbars ...
```
```python
cmd("Emulation.setDeviceMetricsOverride",
    {"width":1920,"height":1080,"deviceScaleFactor":1,"mobile":False,
     "screenWidth":1920,"screenHeight":1080})
cmd("Page.navigate", {"url": URL}); wait_ev("Page.loadEventFired"); time.sleep(2.5)
# VIEWPORT-ONLY capture => exact 1920x1080, no full-page scroll:
shot = cmd("Page.captureScreenshot",
           {"format":"png","clip":{"x":0,"y":0,"width":1920,"height":1080,"scale":1}})
```
Notes:
- Common 16:9 sizes: **1920×1080** (default desktop), 1600×900, 1366×768, 2560×1440.
- `--force-device-scale-factor=1` + `deviceScaleFactor:1` keeps 1 CSS px = 1 image px, so
  the PNG comes out exactly the clip size regardless of the host monitor's HiDPI. (Left
  unset, the host DPI can shrink `innerWidth` — we saw `innerWidth≈1371` from a HiDPI
  scale; forcing scale 1 fixes it.)
- Rule of thumb: **viewport-only + explicit 1920×1080** = normal screenshot;
  **`captureBeyondViewport` + `getLayoutMetrics` clip** = full-page tall capture. Pick on
  purpose, never by accident.

---

## F. Mistakes that already burned time — do not repeat

1. **Trusting a browser MCP to be "Brave".** The `chrome-devtools` MCP drove its own
   **Chrome**, gave a logged-out blank profile, and produced a wrong conclusion.
   Always verify with `navigator.brave.isBrave()` **and** version match, or just
   `curl /json` and confirm you see the user's real tabs.
2. **Copying a profile without `Local State`.** Cookies then can't be decrypted →
   looks logged out. Always copy `Local State` too.
3. **Launching Brave from a shell with no session/keyring env.** No
   `DBUS_SESSION_BUS_ADDRESS`/`XDG_RUNTIME_DIR` ⇒ keyring unreachable ⇒ cookies don't
   decrypt. Carry the GUI session env (§C).
4. **Adding the debug flag without quitting Brave first.** Ignored; you attach to
   nothing new.
5. **Two instances on the same `user-data-dir`.** Profile lock — use a copy or close
   the original.
6. **WebSocket 403 on connect.** It's the Origin allow-list; `suppress_origin=True`
   or `--remote-allow-origins`.
7. **`GET /json/new`.** Newer Chromium needs **PUT**.
8. **Judging login by `document.cookie`.** It omits httpOnly session cookies; use
   `Storage.getCookies`.
9. **Doing real actions in the user's live browser.** Attaching drives their real
   session — clicks/sends/deletes are real. Confirm before anything destructive or
   outward-facing; a copy-profile headless run is safer for pure read/screenshot.
10. **Shipping a "mobile-looking" screenshot.** Caused by (a) `captureBeyondViewport`
    giving a tall full-page strip and/or (b) a sub-desktop render width collapsing the
    site's responsive layout. Default to **viewport-only capture at an explicit
    1920×1080 (16:9)** with `--force-device-scale-factor=1`. See §E2.

---

## G. Quick recipe cards

**Read who's logged into GitHub (non-disruptive, headless copy):**
```
copy profile (+Local State) → headless Brave on 9223 → Storage.getCookies → dotcom_user
```
**Screenshot a logged-in page from the user's live browser:**
```
quit Brave → relaunch --remote-debugging-port=9222 → PUT /json/new?url
→ Page.enable/navigate → wait loadEventFired → captureScreenshot(clip) → SendUserFile
```
**Dependency:** `websocket-client` (`import websocket`) was already present here. Plain
`urllib` covers the HTTP endpoints. No Selenium/Puppeteer needed.

---

## H. Follow-up run: fast one-line headless screenshot (2026-09-03)

The following single shell line was run successfully on this machine. It creates a
minimal temporary clone of the real profile, captures a viewport-only 1920×1080 PNG
after giving YouTube 10 seconds of virtual time to render, preserves the browser exit
status, and removes the temporary profile whether the capture succeeds or fails:

```bash
mkdir -p /tmp/brave-youtube-oneliner/Default && cp -f "$HOME/.config/BraveSoftware/Brave-Browser-Nightly/Local State" "/tmp/brave-youtube-oneliner/Local State" && cp -f "$HOME/.config/BraveSoftware/Brave-Browser-Nightly/Default/Cookies" /tmp/brave-youtube-oneliner/Default/Cookies && cp -f "$HOME/.config/BraveSoftware/Brave-Browser-Nightly/Default/Preferences" /tmp/brave-youtube-oneliner/Default/Preferences && brave-browser-nightly --headless=new --user-data-dir=/tmp/brave-youtube-oneliner --window-size=1920,1080 --force-device-scale-factor=1 --hide-scrollbars --disable-extensions --no-first-run --no-default-browser-check --virtual-time-budget=10000 --screenshot="$PWD/youtube.png" https://www.youtube.com/; capture_status=$?; rm -rf /tmp/brave-youtube-oneliner; exit $capture_status
```

Verified result: `youtube.png` was a rendered, signed-in YouTube home page at exactly
1920×1080. The command printed `1335205 bytes written` during this run. This built-in
`--screenshot` shortcut is useful for a quick capture; use the CDP pipeline in §E when
the task needs selector-aware waiting, page inspection, or interaction.

### Mistakes observed and corrections made

1. **Wrong mode on the first attempt:** the agent attached to the already-running
   visible Brave on port 9222 and opened a real YouTube tab. That produced a valid
   image, but it was not the requested non-disruptive headless flow. Correction: use a
   copied profile and a separate headless process, leaving the live browser untouched.
2. **The sandboxed headless launch crashed:** the first launch printed Crashpad
   `setsockopt: Operation not permitted` and ended with `Trace/breakpoint trap`.
   Correction: run the local Brave process with the environment's approved host-process
   permission; do not interpret this sandbox failure as a Brave/profile failure.
3. **Lean profile copies can reference missing extensions:** copying `Preferences`
   without copying the extension directories produced content-verification and missing
   schema warnings. They were non-fatal, but noisy. Correction for screenshot-only
   clones: pass `--disable-extensions`.
4. **`navigator.brave.isBrave()` was not sufficient by itself in this run:** one CDP
   evaluation returned a false value even though the debug endpoint reported the
   expected Chromium version and the process had been launched explicitly with the
   Brave Nightly binary. Correction: corroborate page-level detection with the exact
   launched executable and `/json/version`; do not reject an otherwise verified Brave
   session based on only one JavaScript signal.
5. **`xdg-open` did not guarantee a visible image-viewer window:** `image/png` was
   associated with `google-chrome.desktop`, so `xdg-open youtube.png` returned success
   without surfacing a dedicated viewer. A plain `eog` call could also reuse an old
   instance and immediately return. Correction: when a visible viewer is required, use:

   ```bash
   eog --new-instance --fullscreen --display=:0 youtube.png
   ```

6. **Generated helper scripts should not be left behind:** the temporary CDP Python
   helper used during diagnosis was deleted after capture. The reusable artifact is the
   PNG; the quick repeatable procedure is the one-liner above.

7. **Cleanup must target only the clone:** the corrected flow stopped only the headless
   process and removed only its explicit `/tmp/brave-youtube-*` directory. It did not
   kill, modify, or clean the user's live Brave process or real profile.
