#!/usr/bin/env python3
"""Checks of the family site (CI runs this). Exit 1 on any failure.

    python tools/site/check_site.py

Covers: no script (the app page app/index.html has exactly its own one), no external request, size budgets, images, language and headings, contrast of both colour
schemes, QR display rules, internal links and anchors, download names against release/assets.json, strings parity,
plain-words rule for the placeholder text, the issue forms the site links to, and that site/ equals what build_site.py generates.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# isolation (tools/gate.py): no file of the checked tree may stand in for a module imported here
sys.path[:] = [p for p in sys.path if p not in ("", ".") and os.path.abspath(p) not in (HERE, os.getcwd())]

import json, posixpath, re, subprocess  # noqa: E402,E401
from html.parser import HTMLParser  # noqa: E402
from urllib.parse import unquote, urlsplit  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
SITE = os.path.join(ROOT, "site")
import yaml  # noqa: E402

fails = []
ASSET_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.-]*$")   # one URL segment (tools/release_assets.py ASSET_NAME)


def download_name(u, repo):
    """the asset name of a download link, or None when the link is not exactly
    https://github.com/<repo>/releases/latest/download/<one safe segment>. Parsed, never startswith alone: a name
    like ../../other-repo/... would otherwise leave the release (red team a10)."""
    if any(c in u for c in "\\ \t\n%"):
        return None
    try:
        sp = urlsplit(u)
    except ValueError:
        return None
    if sp.scheme != "https" or sp.netloc != "github.com" or sp.query or sp.fragment or ";" in sp.path:
        return None
    pre = f"/{repo}/releases/latest/download/"
    if not sp.path.startswith(pre) or unquote(sp.path) != sp.path:
        return None
    rest = sp.path[len(pre):]
    if "/" in rest or ".." in rest or not ASSET_NAME.fullmatch(rest):
        return None
    if posixpath.normpath(sp.path) != sp.path:
        return None
    return rest


def fail(msg):
    fails.append(msg)
    print("FAIL", msg)


def page_problems(rp, txt, repo, site):
    """problems of one page: a <base> tag (only 404.html may carry the site's own root), a meta refresh outside
    site/q/ or to anything but a relative site folder, a javascript:, data: or vbscript: URL"""
    out = []
    for b in re.findall(r"<base\b[^>]*>", txt, re.I):
        if rp != "404.html" or b != f'<base href="/{repo.split("/")[1]}/">':
            out.append(f"{rp}: a <base> tag (it would move every relative link): {b}")
    for m in re.finditer(r"<meta\b[^>]*http-equiv\s*=\s*[\"']?refresh[^>]*>", txt, re.I):
        tgt = re.search(r"url\s*=\s*([^\"'>\s]+)", m.group(0), re.I)
        t = tgt.group(1) if tgt else ""
        if not rp.startswith("q/"):
            out.append(f"{rp}: meta refresh outside site/q/: {m.group(0)[:80]}")
        elif not re.fullmatch(r"\.\./[a-z0-9-]+/", t) or not os.path.isfile(os.path.join(site, t[3:], "index.html")):
            out.append(f"{rp}: meta refresh must go to a relative site folder (../<dir>/): {t!r}")
    for u in re.findall(r"""(?:href|src|action|formaction)\s*=\s*["']?\s*([^"'>\s]*)""", txt, re.I):
        if re.sub(r"[\s\x00-\x1f]", "", u).lower().startswith(("javascript:", "data:", "vbscript:")):
            out.append(f"{rp}: {u[:40]!r} URL")
    return out


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags, self.links, self.ids, self.heads, self.imgs, self.lang, self.base = [], [], set(), [], [], None, None
        self.metas, self.alts = [], []
        self._h = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "base":
            self.base = a.get("href")
        if tag in ("a", "link") and a.get("href") is not None:
            self.links.append((tag, a["href"], a))
            if tag == "link" and a.get("rel") == "alternate":
                self.alts.append(a)
        if tag in ("img", "script", "iframe", "source", "video", "audio", "embed", "object") and a.get("src"):
            self.links.append((tag, a["src"], a))
        if tag == "img":
            self.imgs.append(a)
        if re.fullmatch(r"h[1-6]", tag):
            self.heads.append(int(tag[1]))


def parse(path):
    p = Page()
    p.feed(open(os.path.join(SITE, path), encoding="utf-8").read())
    return p


def lum(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


APP_PAGE = "app/index.html"
APP_SCRIPT = '<script type="module" src="js/app.js"></script>'      # the one script of the site: the tablet and phone app


def app_problems(txt):
    """the app's page (tools/app/check_app.py checks the rest of site/app/): exactly its own script, nothing else"""
    out = []
    found = re.findall(r"<script\b[^>]*>.*?</script\s*>|<script\b[^>]*>", txt, re.I | re.S)
    if found != [APP_SCRIPT]:
        out.append(f"{APP_PAGE}: must load exactly {APP_SCRIPT}, found {found[:3]}")
    if re.search(r"\son[a-z]+\s*=", txt, re.I):
        out.append(f"{APP_PAGE}: an inline event handler")
    return out


def app_route(frag, dirs):
    """True when a link app/#/<dir>/[<EP>] of a family page names a language and an adventure the app has"""
    m = re.fullmatch(r"/([a-z-]+)/([A-Z]{2}[+-][0-9]+)?", frag)
    if not m or m.group(1) not in dirs:
        return False
    if not m.group(2):
        return True
    try:
        eds = json.load(open(os.path.join(SITE, "app", "data", "index.json"), encoding="utf-8"))["editions"]
    except (OSError, ValueError, KeyError):
        return False
    # an activity card (English only) is addressed in the English app
    return any(e["id"] == m.group(2) for e in eds[m.group(1)]["episodes"] + eds[m.group(1)]["extras"])


def form_problems(name, txt):
    """problems of one issue form that make GitHub refuse it: an option or a label that YAML reads as something else
    than text (an unquoted Yes, No or a number)"""
    out = []
    for b in (yaml.safe_load(txt) or {}).get("body") or []:
        at = b.get("attributes") or {}
        for o in at.get("options") or []:
            v = o.get("label") if isinstance(o, dict) else o
            if not isinstance(v, str):
                out.append(f"{name}: field {b.get('id')!r}: option {v!r} is not text: put it in quotes")
        if "label" in at and not isinstance(at["label"], str):
            out.append(f"{name}: field {b.get('id')!r}: the label is not text: put it in quotes")
    return out


def main():
    forms = os.path.join(ROOT, ".github", "ISSUE_TEMPLATE")
    for f in sorted(os.listdir(forms)):
        if f.endswith(".yml") and f != "config.yml":
            for m in form_problems(f, open(os.path.join(forms, f), encoding="utf-8").read()):
                fail(m)
    cfg = yaml.safe_load(open(os.path.join(ROOT, "site-src", "site.yaml")))
    repo = cfg["repo"]
    prot = yaml.safe_load(open(os.path.join(ROOT, ".github", "protected.yaml"), encoding="utf-8"))["repo"]
    if repo != prot:
        fail(f"site-src/site.yaml repo {repo!r} differs from the protected value in .github/protected.yaml {prot!r}")
    repo = prot
    dl_base = f"https://github.com/{repo}/releases/latest/download/"
    assets = {a["name"] for a in json.load(open(os.path.join(ROOT, "release", "assets.json")))["assets"]}
    pages = []
    for dp, dn, fn in os.walk(SITE):
        for f in fn:
            if f.endswith(".html"):
                rp = os.path.relpath(os.path.join(dp, f), SITE).replace(os.sep, "/")
                if not rp.startswith(("q/", "app/")):
                    pages.append(rp)
    pages.sort()
    for dp, dn, fn in os.walk(os.path.join(SITE, "app")):
        for f in fn:
            rp = os.path.relpath(os.path.join(dp, f), SITE).replace(os.sep, "/")
            if f.endswith((".html", ".htm", ".xhtml")) and rp != APP_PAGE:
                fail(f"{rp}: the app has one page only, {APP_PAGE}")
    if os.path.exists(os.path.join(SITE, APP_PAGE)):
        for m in app_problems(open(os.path.join(SITE, APP_PAGE), encoding="utf-8").read()):
            fail(m)
    else:
        fail(f"{APP_PAGE} is missing (tools/app/build_app.py)")
    if not os.path.exists(os.path.join(SITE, ".nojekyll")):
        fail(".nojekyll missing")

    # external references anywhere in site/**.html (also q/ and qr/): only the repository, the issue form and download links
    allowed = {f"https://github.com/{repo}", f"https://github.com/{repo}/issues/new?template=built-it.yml"}
    form = cfg.get("report_form") or ""       # the owner's form for a build report without an account (site.yaml, protected)
    if form and not re.fullmatch(r"https://(?!github\.com/)[a-z0-9.-]+\.[a-z]{2,}/[A-Za-z0-9/_-]+", form):
        fail(f"site.yaml report_form must be a plain https address without a query, not on github.com: {form!r}")
    elif form:
        allowed.add(form)
    for dp, dn, fn in os.walk(SITE):
        for f in sorted(fn):
            if not f.endswith(".html"):
                continue
            rp = os.path.relpath(os.path.join(dp, f), SITE).replace(os.sep, "/")
            txt = open(os.path.join(dp, f), encoding="utf-8").read()
            for u in re.findall(r"""(?:href|src|content)\s*=\s*["']([^"']*)["']""", txt, re.I) + re.findall(r"url=(\S+?)[\"']", txt):
                if not u.lower().startswith(("http://", "https://", "//")):
                    continue
                last = u.split("?")[0].rstrip("/").rsplit("/", 1)[-1]
                if u in allowed:
                    continue
                if download_name(u, repo) in assets:
                    continue
                why = "contains github.com/ or /releases/ or an asset name" if ("github.com/" in u or "/releases/" in u or last in assets) else "external link"
                fail(f"{rp}: not allowed ({why}): {u}")

    # no <base>, no meta refresh outside site/q/ (and there only to a relative in-site folder), no javascript:/data: URL
    for dp, dn, fn in os.walk(SITE):
        for f in sorted(fn):
            if f.endswith(".html"):
                rp = os.path.relpath(os.path.join(dp, f), SITE).replace(os.sep, "/")
                for msg in page_problems(rp, open(os.path.join(dp, f), encoding="utf-8").read(), repo, SITE):
                    fail(msg)

    # generated output equals sources
    r = subprocess.run([sys.executable, os.path.join(HERE, "build_site.py"), "--check"], capture_output=True, text=True)
    if r.returncode:
        fail((r.stderr or r.stdout).strip())

    for l in cfg["languages"]:
        if "TODO-WRITER" in open(os.path.join(ROOT, "site-src", "strings", l["dir"] + ".yaml"), encoding="utf-8").read():
            fail(f"strings/{l['dir']}.yaml still has TODO-WRITER")
    css = open(os.path.join(SITE, "style.css"), encoding="utf-8").read()
    if len(css.encode()) >= 12000:
        fail(f"style.css is {len(css.encode())} bytes (limit 12000)")
    if re.search(r"@import|url\(|@font-face", css):
        fail("css loads something (import/url/font-face)")
    if re.search(r"font-size:\s*(\d+)px", css) and min(int(x) for x in re.findall(r"font-size:\s*(\d+)px", css)) < 17:
        fail("a css font-size under 17px")
    m = re.search(r"body\{[^}]*font:\s*([\d.]+)(px|rem)", css)
    if not m or float(m.group(1)) * (16 if m.group(2) == "rem" else 1) < 17:
        fail("body text under 17px")
    if m and m.group(2) != "rem":
        fail("body font must be in rem so that a larger text setting scales it")
    for mm in re.finditer(r"\.btn\{[^}]*min-height:([\d.]+)rem", css):
        if float(mm.group(1)) * 16 < 48:
            fail("button min-height under 48px")

    # contrast
    def block(txt):
        return dict(re.findall(r"--([\w-]+):(#[0-9a-fA-F]{3,6})", txt))
    light = block(re.search(r":root\{([^}]*)\}", css).group(1))
    dark = {**light, **block(re.search(r"prefers-color-scheme:dark\)\{:root\{([^}]*)\}", css).group(1))}
    pairs = [("ink", "bg"), ("ink", "surface"), ("mist", "bg"), ("mist", "surface"), ("link", "bg"), ("link", "surface"),
             ("accent-ink", "accent"), ("link", "warn-bg"), ("ink", "warn-bg"), ("ink", "bg")]
    worst = 99
    for name, pal in (("light", light), ("dark", dark)):
        for fg, bg in pairs:
            cr = ratio(pal[fg], pal[bg])
            worst = min(worst, cr)
            if cr < 4.5:
                fail(f"contrast {name} {fg} on {bg}: {cr:.2f}")
    print(f"contrast: lowest {worst:.2f}:1 over {len(pairs) * 2} pairs")
    if "mix-blend-mode:normal" not in css or "filter:none" not in css:
        fail("the QR image rule must pin filter:none and mix-blend-mode:normal")

    # per page
    heads_ok = True
    for pg in pages:
        p = parse(pg)
        raw = open(os.path.join(SITE, pg), encoding="utf-8").read()
        if "<script" in raw.lower():
            fail(f"{pg}: a script")
        if not p.lang:
            fail(f"{pg}: no lang")
        if not any(t == "main" for t, _ in p.tags) or not any(t == "footer" for t, _ in p.tags) or not any(t == "nav" for t, _ in p.tags):
            fail(f"{pg}: landmarks missing (main, nav, footer)")
        h = p.heads
        if not h or h[0] != 1 or h.count(1) != 1:
            fail(f"{pg}: needs exactly one h1 first ({h[:4]})")
        for a, b in zip(h, h[1:]):
            if b - a > 1:
                fail(f"{pg}: heading jumps h{a} to h{b}")
        for i in p.imgs:
            if not i.get("alt") or not i.get("width") or not i.get("height"):
                fail(f"{pg}: img without alt/width/height: {i.get('src')}")
        for i in p.imgs:
            if "map-" in i["src"] and i.get("loading") != "lazy":
                fail(f"{pg}: map image not lazy")
        if pg.endswith("/index.html") and pg.count("/") == 1 and pg.split("/")[0] in {l["dir"] for l in cfg["languages"]}:
            hl = {a.get("hreflang") for a in p.alts}
            if len(hl) < 7:
                fail(f"{pg}: hreflang alternates incomplete: {sorted(h_ for h_ in hl if h_)}")
        # links
        base_dir = posixpath.dirname(pg)
        if p.base:
            base_dir = p.base.strip("/").split("/", 1)[1] if p.base.strip("/").count("/") else ""
            base_dir = ""     # the page behaves as if it sat at the site root
        for tag, href, a in p.links:
            if href.startswith(("http://", "https://")):
                if tag != "a":
                    fail(f"{pg}: external request via <{tag}> {href}")
                elif href.startswith(dl_base) or "/releases/" in href:
                    n = download_name(href, repo)
                    if n is None:
                        fail(f"{pg}: download link is not one safe asset name after {dl_base}: {href}")
                    elif n not in assets:
                        fail(f"{pg}: download {n} not in release/assets.json")
                elif href != form and not href.startswith(f"https://github.com/{repo}"):
                    fail(f"{pg}: external link {href}")
                continue
            if re.sub(r"[\s\x00-\x1f]", "", href).lower().startswith(("mailto:", "tel:", "javascript:", "data:", "vbscript:", "/")):
                fail(f"{pg}: non-relative or unsafe link {href}")
                continue
            target, _, frag = href.partition("#")
            target = target.split("?")[0]
            full = posixpath.normpath(posixpath.join(base_dir, target)) if target else pg
            if target.endswith("/") or full in (".", ""):
                full = posixpath.join(full if full != "." else "", "index.html")
            if not os.path.exists(os.path.join(SITE, full)):
                fail(f"{pg}: broken link {href} -> {full}")
                continue
            if full == APP_PAGE and frag.startswith("/"):
                if not app_route(frag, {l["dir"] for l in cfg["languages"]}):
                    fail(f"{pg}: the app has no page #{frag}")
            elif frag and full.endswith(".html"):
                if frag not in parse(full).ids:
                    fail(f"{pg}: anchor #{frag} not in {full}")

    # budgets for entry pages
    for l in cfg["languages"]:
        pg = f'{l["dir"]}/index.html'
        size = os.path.getsize(os.path.join(SITE, pg))
        if size >= 120_000:
            fail(f"{pg}: {size} bytes (limit 120000)")
        p = parse(pg)
        total = size + os.path.getsize(os.path.join(SITE, "style.css"))
        for i in p.imgs:
            if "map-" in i["src"]:
                continue
            total += os.path.getsize(os.path.join(SITE, posixpath.normpath(posixpath.join(posixpath.dirname(pg), i["src"]))))
        if total >= 200_000:
            fail(f"{pg}: transfer without the map {total} bytes (limit 200000)")
        mp = os.path.join(SITE, "img", f'map-{l["dir"]}.jpg')
        if os.path.getsize(mp) >= 250_000:
            fail(f"{mp}: over 250 kB")
        # QR display rules
        qr = [i for i in p.imgs if "qr/" in i["src"]]
        if len(qr) != 1 or int(qr[0]["width"]) < 240 or int(qr[0]["height"]) < 240:
            fail(f"{pg}: QR image missing or under 240 css px")
        if qr and re.search(r"style=|border|padding", " ".join(f"{k}={v}" for k, v in qr[0].items() if k != "src")):
            fail(f"{pg}: QR img carries style")
        print(f"{pg}: html {size} B, transfer without map {total} B")
    for pg in ("index.html", "404.html", "qr/index.html"):
        print(f"{pg}: {os.path.getsize(os.path.join(SITE, pg))} B")

    # strings
    base = None
    for l in cfg["languages"]:
        d = yaml.safe_load(open(os.path.join(ROOT, "site-src", "strings", l["dir"] + ".yaml"), encoding="utf-8"))
        if d.get("status") not in ("placeholder", "written"):
            fail(f"strings/{l['dir']}.yaml: status must be placeholder or written")
        keys = set()

        def walk(x, pre=""):
            for k, v in x.items():
                if isinstance(v, dict):
                    walk(v, f"{pre}{k}.")
                else:
                    keys.add(f"{pre}{k}")
        walk(d)
        core = {k for k in keys if not k.startswith(("episodes.", "extras_page."))}    # the extras page is English only
        if base is None:
            base = core
        elif core != base:
            fail(f"strings/{l['dir']}.yaml: keys differ from the first file: {sorted(core ^ base)[:4]}")
        if d["status"] == "placeholder":
            for k in core - {"status", "lang"}:
                pass
        # plain words (placeholder text)
        txt = []

        def vals(x):
            for k, v in x.items():
                if isinstance(v, dict):
                    if k != "episodes":
                        vals(v)
                elif isinstance(v, str):
                    txt.append((k, v))
        vals(d)
        if d["status"] == "placeholder" and l["dir"] in ("en", "en-us"):
            for k, v in txt:
                if re.search(r"\b(repository|repo|release|assets?|clone|pull request|zip|github|git|json|sha-?256|api|url)\b", v, re.I):
                    fail(f"strings/{l['dir']}.yaml: jargon in {k}: {v}")
    # per-episode gaps are covered
    data = json.load(open(os.path.join(ROOT, "site-src", "episodes.json"), encoding="utf-8"))
    for l in cfg["languages"]:
        d = yaml.safe_load(open(os.path.join(ROOT, "site-src", "strings", l["dir"] + ".yaml"), encoding="utf-8"))
        have = {str(k): v for k, v in (d.get("episodes") or {}).items()}
        for e in data["languages"][l["dir"]]["episodes"]:
            for f, v in e["fields"].items():
                if v is None and f not in (have.get(e["id"]) or {}):
                    fail(f"strings/{l['dir']}.yaml: missing episodes.{e['id']}.{f}")

    # every internal asset the pages refer to exists, all six code files exist
    for l in cfg["languages"]:
        for ext in ("png", "svg"):
            if not os.path.exists(os.path.join(SITE, "qr", f'{l["code"]}.{ext}')):
                fail(f"qr/{l['code']}.{ext} missing")
    print("FAILED" if fails else "check_site: all checks passed", f"({len(fails)} failures)" if fails else "")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
