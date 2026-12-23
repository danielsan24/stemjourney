#!/usr/bin/env python3
"""No sideways scroll at 320 px wide, at normal text and at 200 % text size (WCAG reflow).

    python tools/site/check_reflow.py [--require]

Serves site/ under /stemjourney/ on a local port and loads pages in an iframe 320 px wide in headless Chrome
(CHROME env var, the macOS app, or google-chrome on PATH). Test only: the wrapper page uses a script, the site does not.
Skips with a notice when no Chrome is found, unless --require. Exit 1 when a page is wider than its viewport.
"""
import argparse, http.server, os, re, shutil, subprocess, sys, tempfile, threading

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SITE = os.path.join(ROOT, "site")
PAGES = ["", "it/", "en-us/", "en/", "fr/", "es/", "de/", "it/safety/", "en/safety/", "qr/", "404.html"]
if os.path.exists(os.path.join(SITE, "en", "extras", "index.html")):
    PAGES.append("en/extras/")
WRAP = """<!doctype html><body><pre id=out></pre><script>
const pages=%s, res=[];let i=0;
function next(){ if(i>=pages.length){document.getElementById('out').textContent='RESULT '+JSON.stringify(res);return}
 const f=document.createElement('iframe');f.width=320;f.height=600;f.style.border=0;document.body.appendChild(f);
 f.onload=()=>{const d=f.contentDocument;for(const z of ['100%%','200%%']){d.documentElement.style.fontSize=z==='100%%'?'':z;
  res.push([pages[i],z,d.documentElement.scrollWidth])}f.remove();i++;next()};f.src='/stemjourney/'+pages[i]}
next()</script>"""


def chrome():
    for c in (os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")):
        if c and os.path.exists(c):
            return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--require", action="store_true")
    a = ap.parse_args()
    ch = chrome()
    if not ch:
        print("check_reflow: no Chrome found, skipped")
        sys.exit(1 if a.require else 0)
    tmp = tempfile.mkdtemp()
    os.symlink(SITE, os.path.join(tmp, "stemjourney"))
    pages = [p for p in PAGES]
    open(os.path.join(tmp, "wrap.html"), "w").write(WRAP % repr(pages).replace("'", '"'))

    class Q(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *x, **k):
            super().__init__(*x, directory=tmp, **k)

        def log_message(self, *x):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Q)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_port}/wrap.html"
    r = subprocess.run([ch, "--headless=new", "--disable-gpu", "--no-sandbox", "--window-size=600,800", "--virtual-time-budget=20000", "--dump-dom", url],
                       capture_output=True, text=True, timeout=120)
    srv.shutdown()
    shutil.rmtree(tmp, ignore_errors=True)
    m = re.search(r"RESULT (\[.*\])", r.stdout)
    if not m:
        print("check_reflow: no result from Chrome"); sys.exit(1)
    import json
    bad = [(p, z, w) for p, z, w in json.loads(m.group(1)) if w > 320]
    for p, z, w in bad:
        print(f"FAIL {p or '/'} at text {z}: scrollWidth {w} > 320")
    print("check_reflow:", "FAILED" if bad else f"ok ({len(pages)} pages, 320 px, 100 % and 200 % text)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
