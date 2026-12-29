"""Shared parts of the end-to-end tests: a private copy of the site, a person at the screen (Human), the result list."""
import http.server, functools, json, os, re, shutil, subprocess, sys, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from chrome import Chrome, DEVICES, ROOT  # noqa: E402

WORK = os.path.join(ROOT, "scratch", "webapp")
SHOTS = os.path.join(WORK, "shots", "e2e")
AUDIT = open(os.path.join(HERE, "audit.js"), encoding="utf-8").read()
DIRS = ["en", "it", "fr", "es", "de", "en-us"]
OWNER = {"reader": "W1", "safety": "W1", "core": "W1", "app": "W1", "notes": "W2", "notebook": "W2", "store": "W2", "ink": "W2", "home": "W3", "map": "W3",
         "progress": "W3", "shell": "W4", "pwa": "W4", "offline": "W4", "settings": "W4", "data": "W1", "strings": "W5"}


# ---- the site under test ------------------------------------------------------------------------------------------
def snapshot(dest, android_font=True):
    """a private copy (APFS clone: instant), so files other people write during the run cannot disturb it"""
    os.makedirs(dest, exist_ok=True)
    src, dst = os.path.join(ROOT, "site"), os.path.join(dest, "site")
    for _ in range(3):
        r = subprocess.run(["cp", "-cR", src, dst], capture_output=True)
        if r.returncode and not os.path.isdir(dst):
            shutil.copytree(src, dst)
        if os.path.exists(os.path.join(dst, "app", "index.html")):
            break
        shutil.rmtree(dst, ignore_errors=True)
        time.sleep(1)
    if android_font:      # the devices have no Avenir Next: without it this Mac falls to Helvetica Neue, a little wider than Roboto
        css = os.path.join(dst, "app", "css")
        for f in os.listdir(css):
            p = os.path.join(css, f)
            s = open(p, encoding="utf-8").read()
            n = re.sub(r'"?Avenir Next"?\s*,\s*|\bAvenir\s*,\s*', "", s)
            if n != s:
                open(p, "w", encoding="utf-8").write(n)
        reseal(os.path.join(dst, "app"))
    return dst


def reseal(app):
    """give sw.js the version of the files as they are now (build_app.py does the same: a hash over names and bytes)"""
    import hashlib
    p = os.path.join(app, "sw.js")
    if not os.path.exists(p):
        return ""
    s = open(p, encoding="utf-8").read()
    core = re.search(r"const CORE = (\[.*?\]);", s, re.S)
    ver = re.search(r"const VERSION = '([0-9a-f]+)'", s)
    if not core or not ver:
        return ""
    hx = hashlib.sha256()
    for f in json.loads(core.group(1)):
        if f != "./":
            hx.update(f.encode() + open(os.path.join(app, f), "rb").read())
    new = hx.hexdigest()[:len(ver.group(1))]
    open(p, "w", encoding="utf-8").write(s.replace(ver.group(0), f"const VERSION = '{new}'"))
    return new


class Site:
    """a server that can really go away (a service worker's own requests do not see DevTools' offline switch)"""
    def __init__(self, folder):
        self.folder, self.port, self.s = folder, 0, None
        self.up()

    def up(self):
        class H(http.server.SimpleHTTPRequestHandler):
            protocol_version = "HTTP/1.0"

            def log_message(self, *a):
                pass

            def translate_path(self, path):
                if path.startswith("/stemjourney/"):
                    path = path[len("/stemjourney"):]
                return super().translate_path(path)

            def copyfile(self, a, b):
                try:
                    super().copyfile(a, b)
                except (BrokenPipeError, ConnectionResetError):
                    pass

            def end_headers(self):
                self.send_header("Cache-Control", "max-age=0" if self.path.endswith((".js", ".json", ".css", ".html", "/")) else "max-age=600")
                super().end_headers()
        http.server.ThreadingHTTPServer.request_queue_size = 128
        self.s = http.server.ThreadingHTTPServer(("127.0.0.1", self.port), functools.partial(H, directory=self.folder))
        self.s.handle_error = lambda *a: None
        self.port = self.s.server_port
        threading.Thread(target=self.s.serve_forever, kwargs=dict(poll_interval=0.05), daemon=True).start()
        self.url = f"http://127.0.0.1:{self.port}/stemjourney/app/"

    def down(self):
        if self.s:
            self.s.shutdown()
            self.s.server_close()
            self.s = None


# ---- a person at the screen ----------------------------------------------------------------------------------------
class Human(Chrome):
    def __init__(self, device, site, profile=None, args=()):
        self.workers = set()
        super().__init__(device, site.url, profile, args)
        self.site = site
        self._send("Target.setAutoAttach", autoAttach=True, waitForDebuggerOnStart=False, flatten=True)
        self.cdp("Page.addScriptToEvaluateOnNewDocument", source=AUDIT)
        self.js(AUDIT + ";1")

    def listen_workers(self):
        for e in list(self.events):
            if e["method"] == "Target.attachedToTarget" and e["params"]["targetInfo"]["type"] == "service_worker":
                s = e["params"]["sessionId"]
                if s not in self.workers:
                    self.workers.add(s)
                    for d in ("Runtime", "Network"):
                        try:
                            self._send(d + ".enable", _sid=s, _timeout=3)
                        except Exception:  # noqa: BLE001
                            pass

    # -- looking
    def exists(self, css):
        return bool(self.js(f"!!document.querySelector({json.dumps(css)})"))

    def visible(self, css):
        return bool(self.js(f"SJ.find({json.dumps(css)}).length>0"))

    def text(self, css="body"):
        return self.js(f"(document.querySelector({json.dumps(css)})||{{}}).innerText||''")

    def find(self, words, sel="button,a,[role=button],[role=tab],summary,label,input[type=button]"):
        """the first visible control whose name matches the regular expression; marks it and returns a selector"""
        return self.js(f"SJ.mark({json.dumps(sel)},{json.dumps(words)})")

    def hash(self):
        return self.js("location.hash")

    # -- touching: like a finger, and it notices when something else is on top
    def press(self, css, why="", quick=False):
        """tap the first visible match in the middle; returns None when it worked, else what was in the way"""
        r = self.js(f"SJ.aim({json.dumps(css)})")
        if not r:
            return f"nothing to tap: {css} {why}"
        time.sleep(0.03 if quick else 0.12)
        r = self.js(f"SJ.aim({json.dumps(css)})")
        self.tap(x=r["x"], y=r["y"])
        time.sleep(0 if quick else 0.25)
        return None if r["hit"] else f"{css} is covered by {r['by']}"

    def press_words(self, words, sel=None):
        css = self.find(words, sel) if sel else self.find(words)
        return self.press(css) if css else f"no control named /{words}/"

    def key(self, key, code=None, vk=0, mods=0, text=None):
        kw = dict(key=key, code=code or key, windowsVirtualKeyCode=vk, modifiers=mods)
        self.cdp("Input.dispatchKeyEvent", type="keyDown", **(dict(kw, text=text) if text else kw))
        self.cdp("Input.dispatchKeyEvent", type="keyUp", **kw)

    def swipe(self, x0, y0, x1, y1, steps=12, ms=180, rest=0.35):
        self.cdp("Input.dispatchTouchEvent", type="touchStart", touchPoints=[dict(x=x0, y=y0)])
        for i in range(1, steps + 1):
            self.cdp("Input.dispatchTouchEvent", type="touchMove", touchPoints=[dict(x=x0 + (x1 - x0) * i / steps, y=y0 + (y1 - y0) * i / steps)])
            time.sleep(ms / 1000 / steps)
        self.cdp("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
        time.sleep(rest)

    def pinch(self, x, y, a=60, b=160, steps=10):
        """two fingers from distance a to b (wider = zoom in)"""
        def pts(d):
            return [dict(x=x - d / 2, y=y, id=1), dict(x=x + d / 2, y=y, id=2)]
        self.cdp("Input.dispatchTouchEvent", type="touchStart", touchPoints=pts(a))
        for i in range(1, steps + 1):
            self.cdp("Input.dispatchTouchEvent", type="touchMove", touchPoints=pts(a + (b - a) * i / steps))
            time.sleep(0.015)
        self.cdp("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
        time.sleep(0.4)

    # -- the browser
    def reload(self):
        self.cdp("Page.reload")
        time.sleep(0.4)
        self.wait("document.documentElement.dataset.ready", 25)
        self.settle()

    def cut(self):
        """no network at all: the switch in the page and the server itself"""
        self.offline(True)
        self.site.down()

    def back(self):
        self.site.up()
        self.offline(False)

    def forget(self):
        self.events.clear()

    def problems(self, offline=False):
        """console errors, exceptions, failed requests, requests to another host"""
        self.listen_workers()
        out, urls, own = [], {}, self.url.split("/stemjourney")[0]
        for e in list(self.events):
            m, p = e["method"], e.get("params", {})
            if m == "Network.requestWillBeSent":
                u = p["request"]["url"]
                urls[p["requestId"]] = u
                if not u.startswith((own, "data:", "blob:", "about:")):
                    out.append(("other-host", u[:200]))
            elif m == "Network.responseReceived" and p["response"]["status"] >= 400:
                out.append(("http", f"{p['response']['status']} {p['response']['url'].replace(self.url, '')}"))
            elif m == "Network.loadingFailed" and not p.get("canceled") and not offline and p.get("errorText") != "net::ERR_ABORTED":
                out.append(("request-failed", f"{p.get('errorText')} {urls.get(p['requestId'], '?').replace(self.url, '')}"))
            elif m == "Runtime.exceptionThrown":
                d = p["exceptionDetails"]
                out.append(("exception", (d.get("exception", {}).get("description") or d["text"]).replace(self.url, "")[:400]))
            elif m == "Runtime.consoleAPICalled" and p["type"] in ("error", "assert"):
                out.append(("console", " ".join(str(a.get("value") or a.get("description")) for a in p["args"]).replace(self.url, "")[:400]))
            elif m == "Log.entryAdded" and p["entry"]["level"] == "error" and p["entry"].get("source") != "network":
                out.append(("log", (p["entry"]["text"] + " " + p["entry"].get("url", "")).replace(self.url, "")[:300]))
        return list(dict.fromkeys(out))

    def load_all_pictures(self, timeout=40):
        """scroll like a reader would until every picture has loaded; returns the ones that did not"""
        self.js("[...document.images].forEach(i=>i.loading='eager')")
        try:
            self.wait("[...document.images].every(i=>i.complete)", timeout)
        except TimeoutError:
            pass
        return self.js("[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.getAttribute('src'))")


# ---- results --------------------------------------------------------------------------------------------------------
class Result:
    """one scenario on one device; states: pass, fail, warn, not-built"""
    def __init__(self, scenario, device, app):
        self.scenario, self.device, self.app, self.rows, self.t0 = scenario, device, app, [], time.time()
        self.dir = os.path.join(SHOTS, device, scenario)
        os.makedirs(self.dir, exist_ok=True)

    def built(self, *mods):
        """False when one of these modules is still a stub"""
        for m in mods:
            p = os.path.join(self.app, "js", m + ".js")
            if not os.path.exists(p) or "STUB" in open(p, encoding="utf-8").read(400):
                return False
        return True

    def add(self, state, name, detail="", owner="", sev="", route="", shot=""):
        self.rows.append(dict(scenario=self.scenario, device=self.device, state=state, name=name, detail=str(detail)[:600], owner=owner, sev=sev, route=route,
                              shot=os.path.relpath(shot, ROOT) if shot else ""))
        return state == "pass"

    def check(self, name, ok, detail="", owner="", sev="major", route="", shot="", needs=()):
        """needs = modules whose stub explains a failure"""
        if ok:
            return self.add("pass", name, "", owner, "", route, shot)
        if needs and not self.built(*needs):
            return self.add("not-built", name, detail, owner, "", route, shot)
        return self.add("warn" if sev == "minor" else "fail", name, detail, owner, sev, route, shot)

    def shot(self, c, name, full=False):
        return c.shot(os.path.join(self.dir, name + ".png"), full)

    def noproblems(self, c, name, route="", offline=False, shot=""):
        for kind, d in c.problems(offline):
            self.check(f"{name}: {kind}", False, d, guess(d), "critical" if kind in ("exception", "other-host") else "major", route, shot)
        c.forget()


def guess(text):
    """the owning workstream from a file name in an error text"""
    for f, w in re.findall(r"(?:js/)?(\w+)\.js", text) and [(f, OWNER.get(f)) for f in re.findall(r"(\w+)\.js", text)]:
        if w:
            return w
    if "manifest" in text or "icon" in text:
        return "W4"
    if "strings/" in text:
        return "W5"
    return "W1"


def data(app, *parts):
    with open(os.path.join(app, "data", *parts), encoding="utf-8") as f:
        return json.load(f)


def blocks(ep):
    """every block of an episode with its section and the boxes around it"""
    def walk(bs, sec, path):
        for b in bs:
            yield b, sec, path
            sub = path + ([b["kind"]] if b.get("kind") else [])
            yield from walk(b.get("blocks", []), sec, sub)
            for it in b.get("items", []):
                if isinstance(it, dict):
                    yield from walk(it["blocks"], sec, sub + ([f"step-{it['step']}"] if it.get("step") else []))
    for s in ep["sections"]:
        yield from walk(s["blocks"], s, [])


TAG = re.compile(r"<[^>]+>")
SAFE = re.compile(r"grown-?up|safety|never|stop\b|adult|only a|careful|warning|adulto|grande|mai\b|sicurezza|erwachsen|sicherheit|niemals|\bnie\b|adulte|jamais|sécurité|nunca|seguridad", re.I)


def is_safety(b, path):
    """a line a grown-up must see: in a grown-up box, the 'adv' line, or a line with a safety word"""
    return "grown-up" in path or b.get("cls") == "adv" or bool(SAFE.search(TAG.sub(" ", b.get("html", ""))))


def plain(html):
    import html as H
    return H.unescape(TAG.sub(" ", re.sub(r"<span[^>]*data-nf[^>]*>.*?</span>", " \u0001 ", html)))
