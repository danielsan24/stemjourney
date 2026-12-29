#!/usr/bin/env python3
"""A small driver for headless Chrome (DevTools protocol over a pipe; standard library only) and a screenshot command.

    python tools/app/chrome.py '#/en/DY-1' --device tab --out scratch/webapp/shots/x.png [--full] [--js "expression"]
                               [--click CSS] [--url http://127.0.0.1:8765/app/]

    from chrome import Chrome
    with Chrome(device="phone") as c:           # tab | tab-app | phone | phone-land
        c.goto("#/en/DY-1"); c.js("document.title"); c.tap("#p7 .step"); c.type("hello"); c.shot("a.png"); c.offline(True)

Without --url it serves site/ itself on a free port under /stemjourney/, like GitHub Pages.
"""
import argparse, base64, functools, http.server, json, os, shutil, subprocess, sys, tempfile, threading, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAC = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
AND = "Mozilla/5.0 (Linux; Android 16; {m}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 {k}Safari/537.36"
DEVICES = {   # CSS width, height, device pixel ratio, user agent
    "tab": (1152, 720, 2, AND.format(m="SM-X520", k="")), "tab-app": (1152, 768, 2, AND.format(m="SM-X520", k="")),
    "tab-port": (768, 1100, 2, AND.format(m="SM-X520", k="")),
    "phone": (412, 923, 2.625, AND.format(m="Pixel 10a", k="Mobile ")), "phone-land": (923, 412, 2.625, AND.format(m="Pixel 10a", k="Mobile ")),
}


def find_chrome():
    for c in (os.environ.get("CHROME_BIN"), os.environ.get("CHROME"), MAC, shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")):
        if c and os.path.exists(c):
            return c


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def translate_path(self, path):
        if path.startswith("/stemjourney/"):
            path = path[len("/stemjourney"):]
        return super().translate_path(path)


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 256        # the default of 5 resets connections when a page asks for many files at once
    daemon_threads = True


def serve(folder=os.path.join(ROOT, "site"), port=0):
    s = Server(("127.0.0.1", port), functools.partial(Quiet, directory=folder))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, f"http://127.0.0.1:{s.server_port}/stemjourney/app/"


class Chrome:
    def __init__(self, device="tab", url=None, profile=None, args=()):
        self.server = None
        if not url:
            self.server, url = serve()
        self.url, self.device = url, device
        self.tmp = None if profile else tempfile.mkdtemp(prefix="sj-chrome-")
        r1, w1 = os.pipe()
        r2, w2 = os.pipe()

        def fds():
            a, b = os.dup(r1), os.dup(w2)
            os.dup2(a, 3)
            os.dup2(b, 4)
        exe = find_chrome()
        if not exe:
            raise RuntimeError("no Chrome found")
        self.p = subprocess.Popen([exe, "--headless=new", "--remote-debugging-pipe", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                                   "--no-default-browser-check", f"--user-data-dir={profile or self.tmp}", *args, "about:blank"],
                                  preexec_fn=fds, pass_fds=(3, 4), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os.close(r1)
        os.close(w2)
        self.w, self.r = os.fdopen(w1, "wb", 0), r2
        self.id, self.replies, self.events, self.cv = 0, {}, [], threading.Condition()
        threading.Thread(target=self._read, daemon=True).start()
        t = next(t for t in self._send("Target.getTargets")["targetInfos"] if t["type"] == "page")
        self.sid = self._send("Target.attachToTarget", targetId=t["targetId"], flatten=True)["sessionId"]
        for d in ("Page", "Runtime", "Network", "Log"):
            self.cdp(f"{d}.enable")
        self.emulate(device)

    # ---- protocol
    def _read(self):
        buf = b""
        while True:
            b = os.read(self.r, 1 << 20)
            if not b:
                return
            buf += b
            while b"\0" in buf:
                m, buf = buf.split(b"\0", 1)
                m = json.loads(m)
                with self.cv:
                    if "id" in m:
                        self.replies[m["id"]] = m
                    else:
                        self.events.append(m)
                    self.cv.notify_all()

    def _send(self, method, _sid=None, _timeout=60, **params):
        with self.cv:
            self.id += 1
            i = self.id
        msg = dict(id=i, method=method, params=params)
        if _sid:
            msg["sessionId"] = _sid
        self.w.write(json.dumps(msg).encode() + b"\0")
        with self.cv:
            if not self.cv.wait_for(lambda: i in self.replies, _timeout):
                raise TimeoutError(method)
            m = self.replies.pop(i)
        if "error" in m:
            raise RuntimeError(f"{method}: {m['error']}")
        return m.get("result", {})

    def cdp(self, method, **params):
        return self._send(method, _sid=self.sid, **params)

    # ---- the page
    def emulate(self, device):
        w, h, dpr, ua = DEVICES[device]
        self.size = (w, h)
        self.cdp("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=dpr, mobile=True,
                 screenOrientation=dict(type="landscapePrimary" if w > h else "portraitPrimary", angle=90 if w > h else 0))
        self.cdp("Emulation.setTouchEmulationEnabled", enabled=True, maxTouchPoints=5)
        self.cdp("Emulation.setUserAgentOverride", userAgent=ua, platform="Linux armv8l")

    def js(self, expr):
        r = self.cdp("Runtime.evaluate", expression=expr, awaitPromise=True, returnByValue=True, userGesture=True)
        if "exceptionDetails" in r:
            raise RuntimeError(r["exceptionDetails"].get("exception", {}).get("description") or r["exceptionDetails"]["text"])
        return r["result"].get("value")

    def wait(self, expr, timeout=15):
        end = time.time() + timeout
        while time.time() < end:
            try:
                if self.js(f"!!({expr})"):
                    return True
            except RuntimeError:
                pass
            time.sleep(0.05)
        raise TimeoutError(f"wait: {expr}")

    def goto(self, where="", timeout=20):
        """'#/en/DY-1' in the app, or a full address; waits for the app and its visible pictures"""
        if where.startswith("#") and (self.js("location.href") or "").startswith(self.url):
            self.js(f"location.hash={json.dumps(where)}")
            time.sleep(0.25)
        else:
            self.cdp("Page.navigate", url=where if "://" in where else self.url + where)
        self.wait("document.documentElement.dataset.ready", timeout)
        self.settle()

    def settle(self, timeout=10):
        time.sleep(0.2)
        self.wait("[...document.images].filter(i=>{const r=i.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth&&r.width}).every(i=>i.complete)", timeout)
        time.sleep(0.1)

    def box(self, css):
        b = self.js(f"(()=>{{const e=document.querySelector({json.dumps(css)});if(!e)return null;e.scrollIntoView({{block:'center',inline:'center'}});"
                    "const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        if not b:
            raise RuntimeError(f"no element {css}")
        time.sleep(0.05)
        return b

    def tap(self, css=None, x=None, y=None):
        if css:
            bx = self.box(css)
            x, y = bx[0] + bx[2] / 2, bx[1] + bx[3] / 2
        self.cdp("Input.dispatchTouchEvent", type="touchStart", touchPoints=[dict(x=x, y=y)])
        self.cdp("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
        time.sleep(0.15)

    def drag(self, points, kind="touch", force=0.5):
        """a stroke through [(x, y), ...] with a finger ('touch') or a stylus ('pen')"""
        if kind == "touch":
            for i, (x, y) in enumerate(points):
                self.cdp("Input.dispatchTouchEvent", type="touchStart" if i == 0 else "touchMove", touchPoints=[dict(x=x, y=y, force=force)])
            self.cdp("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
        else:
            for i, (x, y) in enumerate(points):
                self.cdp("Input.dispatchMouseEvent", type="mousePressed" if i == 0 else "mouseMoved", x=x, y=y, button="left", buttons=1, clickCount=1, pointerType="pen", force=force)
            self.cdp("Input.dispatchMouseEvent", type="mouseReleased", x=x, y=y, button="left", pointerType="pen")
        time.sleep(0.1)

    def type(self, text):
        self.cdp("Input.insertText", text=text)

    def offline(self, on=True):
        self.cdp("Network.emulateNetworkConditions", offline=on, latency=0, downloadThroughput=-1, uploadThroughput=-1)

    def errors(self):
        """console errors, exceptions and failed requests so far"""
        out = []
        for e in list(self.events):
            m, p = e["method"], e.get("params", {})
            if m == "Runtime.exceptionThrown":
                d = p["exceptionDetails"]
                out.append("exception: " + (d.get("exception", {}).get("description") or d["text"]))
            elif m == "Runtime.consoleAPICalled" and p["type"] == "error":
                out.append("console: " + " ".join(str(a.get("value") or a.get("description")) for a in p["args"]))
            elif m == "Network.responseReceived" and p["response"]["status"] >= 400:
                out.append(f"{p['response']['status']}: {p['response']['url']}")
        return out

    def requests(self):
        return [e["params"]["request"]["url"] for e in list(self.events) if e["method"] == "Network.requestWillBeSent"]

    def shot(self, path, full=False):
        kw = {}
        if full:
            h = self.js("document.documentElement.scrollHeight")
            kw = dict(captureBeyondViewport=True, clip=dict(x=0, y=0, width=self.size[0], height=min(h, 12000), scale=0.5))
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        open(path, "wb").write(base64.b64decode(self.cdp("Page.captureScreenshot", format="png", **kw)["data"]))
        return path

    def close(self):
        try:
            self._send("Browser.close", _timeout=5)
        except Exception:  # noqa: BLE001
            pass
        try:
            self.p.wait(5)
        except subprocess.TimeoutExpired:
            self.p.kill()
        if self.server:
            self.server.shutdown()
        if self.tmp:
            shutil.rmtree(self.tmp, ignore_errors=True)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("where")
    ap.add_argument("--device", default="tab", choices=list(DEVICES))
    ap.add_argument("--out")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--click", action="append", default=[])
    ap.add_argument("--js")
    ap.add_argument("--url")
    a = ap.parse_args()
    with Chrome(a.device, a.url) as c:
        c.goto(a.where)
        for s in a.click:
            c.tap(s)
            c.settle()
        if a.js:
            print(json.dumps(c.js(a.js), ensure_ascii=False, indent=1))
        if a.full:      # lazy pictures load when they come near the screen
            c.js("(async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}scrollTo(0,0)})()")
            time.sleep(0.5)
        if a.out:
            print(c.shot(a.out, a.full))
        for e in c.errors():
            print("ERROR", e, file=sys.stderr)
