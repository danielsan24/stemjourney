"""The scenarios. Each is a function (r: Result, device, site: Site, app: folder of the app, opt) and acts like a person: tap, swipe, type, look."""
import glob, json, os, re, shutil, time
from lib import DIRS, ROOT, OWNER, Human, Result, Site, blocks, data, guess, is_safety, plain, snapshot  # noqa: F401
from blocks import SAFE as PICTURE_SAFE  # noqa: E402  (tools/app/blocks.py; lib put the folder on the path)

LINK_OK = re.compile(r"^https://github\.com/danielsan24/stemjourney(/|$)")
AUDIT_OWNER = {"small target": None, "contrast": None}


def known(app):
    """what a link may point to: {dir: {ep: set(places)}}"""
    if not hasattr(known, "c"):
        known.c = {}
    if app not in known.c:
        idx, out = data(app, "index.json"), {}
        for d, e in idx["editions"].items():
            out[d] = {}
            for x in e["episodes"] + e["extras"]:
                f = os.path.join(app, "data", x.get("dir", d), x["id"] + ".json")
                pl = set()
                if os.path.exists(f):
                    ep = json.load(open(f, encoding="utf-8"))
                    pl |= {"do-start", "comic-start"}
                    for s in ep["sections"]:
                        pl.add(s["id"])
                    for b, _, path in blocks(ep):
                        pl.add(b["id"])
                        pl |= {p["id"] for p in b.get("panels", [])} | {f"comic-{p['n']}" for p in b.get("panels", [])}
                        pl |= {f"{w}-{k}" for i in b.get("items", []) if isinstance(i, dict) for k in [i.get("key") or i.get("step")] + i.get("also", []) if k for w in ("step", "do")}
                out[d][x["id"]] = pl
        here = os.path.dirname(app)
        a = json.load(open(os.path.join(ROOT, "release", "assets.json"), encoding="utf-8"))
        names = {x["name"] if isinstance(x, dict) else x for x in a.get("assets", [])} if isinstance(a.get("assets"), list) else set(a.get("assets", {}))
        known.c[app] = (out, names, here)
    return known.c[app]


def bad_link(app, href):
    """'' when the address leads somewhere real"""
    eps, assets, sitedir = known(app)
    if href.startswith("#"):
        p = [x for x in href.lstrip("#").split("/") if x]
        if not p or p[0] not in eps:
            return "" if "/" not in href or href == "#/" else "unknown language"      # an id on the same page
        if len(p) == 1 or p[1] in ("notes", "settings", "safety"):
            return ""
        if p[1] == "map":
            return "" if len(p) == 2 or p[2] in eps[p[0]] else "unknown circle"
        if p[1] not in eps[p[0]]:
            return "unknown adventure"
        return "" if len(p) == 2 or p[2] in eps[p[0]][p[1]] else "unknown place"
    if "://" in href:
        if not LINK_OK.match(href):
            return "outside address"
        m = re.search(r"/releases/latest/download/([^/?#]+)$", href)
        return "" if not m or m.group(1) in assets else "download not in release/assets.json"
    if href.startswith(("blob:", "data:", "mailto:")):
        return ""
    q = os.path.normpath(os.path.join(app, href.split("#")[0].split("?")[0]))
    return "" if os.path.exists(q) else "file not found"


def ready(app, d, ep):
    """the index offers the adventure and its data are there"""
    ed = data(app, "index.json")["editions"][d]
    e = next((x for x in ed["episodes"] + ed["extras"] if x["id"] == ep), None)
    return bool(e and e["ready"]) and os.path.exists(os.path.join(app, "data", e.get("dir", d), ep + ".json"))


def want(ep):
    """every text block as [id, pieces, safety] for SJ.words"""
    out = []
    for b, _, path in blocks(ep):
        for k in ([b["html"]] if "html" in b else []) + [i for i in b.get("items", []) if isinstance(i, str)] + [c["h"] for row in (b["rows"] if b["t"] == "table" else []) for c in row]:
            out.append([b["id"], [p for p in plain(k).split("\u0001") if p.strip()], is_safety(dict(b, html=k), path)])
        if b.get("title"):
            out.append([b["id"], [plain(b["title"])], "grown-up" == b.get("kind")])
        if b["t"] == "comic":
            out += [[p["id"], [l["t"]], False] for p in b["panels"] for l in p["lines"] if l.get("t") and l["k"] != "fx"]
            out += [[p["id"], [plain(x) for x in re.findall(r"<text[^>]*>(.*?)</text>", p.get("text") or "")], False] for p in b["panels"]]
        if b["t"] == "fig" and b.get("text"):
            out.append(["-", [plain(x) for x in re.findall(r"<text[^>]*>(.*?)</text>", b["text"])], False])
    return out


SEV = {"picture far too large": "critical", "page scrolls sideways": "critical", "sticks out to the right": "major", "text cut off": "major", "text over text": "major", "picture words leave the picture": "minor",
       "picture words over each other": "minor", "a picture or table is cut at the side": "critical", "the bar with Next is not on the screen": "critical", "words run under the bar": "critical", "no sign that there is more below": "critical", "a place to write is dead": "critical", "the rules are not right under the words of the step": "critical", "the rules are not at the top beside the step": "critical", "the timer is below the first screen": "major", "the words of the step are not in the first view": "critical", "the first rule is not in the first view": "critical", "picture words too small": "major", "text under 16 px": "major", "contrast": "major", "small target": "major"}


def owner_of(el, default):
    """who draws an element, from its class or id"""
    e = el.lower()
    for words, w in ((("#nav", "nav ", "rail", "toast", "dialog", "install", "overlay", "offline"), "W4"), (("data-nf", "ink", "draw", "pencil", "note", "blank", "tick", "profile"), "W2"),
                     (("finish", "badge", "stamp-", "station", "home", "card"), "W3")):
        if any(x in e for x in words):
            return w
    return default


def report(r, c, items, route, default, name="", limit=400):
    shot = ""
    if items:
        kinds = {}
        for i in items:
            kinds.setdefault(i["kind"], []).append(i)
        for k, l in kinds.items():
            if k not in r.__dict__.setdefault("shotkinds", {}):      # the first of a kind gets a picture of the place
                sel = l[0]["el"].split(" ")[0]
                try:
                    c.js(f"document.querySelector({json.dumps(sel)})?.scrollIntoView({{block:'center',behavior:'instant'}})")
                    time.sleep(0.15)
                    r.shotkinds[k] = r.shot(c, "bad-" + k.replace(" ", "-") + "-" + re.sub(r"\W+", "-", route).strip("-"))
                except Exception:  # noqa: BLE001
                    r.shotkinds[k] = ""
            for i in l[:limit]:
                r.check(k, False, f"{i['el']}: {i['d']}", owner_of(i["el"], default), SEV.get(k, "major"), route, r.shotkinds[k])


def words(r, c, ep, route):
    w = want(ep)
    bad = c.js(f"SJ.words({json.dumps(w)})")
    for b in bad:
        r.check(("SAFETY line " if b["safe"] else "text ") + b["why"], False, f"{b['id']}: {b['d']}", "W1", "critical" if b["safe"] else "major", route)
    if not bad:
        r.check(f"all {len(w)} texts there, {sum(1 for x in w if x[2])} safety lines in sight without a tap", True, route=route)
    return bad


def pictures(r, c, ep, route):
    missing = c.load_all_pictures()
    n = c.js("document.querySelectorAll('.book img.fig-base').length")
    exp = sum(1 for b, *_ in blocks(ep) if b["t"] == "fig" and b.get("src")) + sum(len(b["panels"]) for b, *_ in blocks(ep) if b["t"] == "comic")
    if missing:
        r.check("drawing missing", False, ", ".join(map(str, missing[:5])), "W1", "critical", route)
    if n < exp:
        r.check("drawings not on the page", False, f"{n} of {exp}", "W1", "major", route)


# ---------------------------------------------------------------------------------------------------------------- crawl
def crawl(r, device, site, app, opt):
    """every adventure of one edition"""
    d = opt
    idx = data(app, "index.json")["editions"][d]
    eps = [(e["id"], d) for e in idx["episodes"]] + ([(e["id"], "en") for e in idx["extras"]] if d == "en" else [])
    with Human(device, site) as c:
        c.goto(f"#/{d}/")
        for i, (ep, src) in enumerate(eps):
            route, f = f"#/{d}/{ep}", os.path.join(app, "data", src, ep + ".json")
            c.forget()
            if not ready(app, d, ep):
                r.add("not-built", "data of the adventure not generated yet", ep, "W1", "", route)
                continue
            js = json.load(open(f, encoding="utf-8"))
            try:
                c.goto(route)
                c.wait(f"document.querySelector('.book[data-ep=\"{ep}\"] .sheet:last-of-type')", 20)
            except TimeoutError as e:
                r.check("adventure does not open", False, f"{e} {c.text()[:150]}", "W1", "critical", route, r.shot(c, "noload-" + ep))
                r.noproblems(c, "crawl", route)
                continue
            before = len(r.rows)
            pictures(r, c, js, route)
            words(r, c, js, route)
            report(r, c, c.js("SJ.hscroll()") + c.js("SJ.text()") + c.js("SJ.covered()") + c.js("SJ.cut()"), route, "W1")
            # the pictures whose English words are about safety: the same ones in every language
            en = json.load(open(os.path.join(app, "data", "en", ep + ".json"), encoding="utf-8"))
            ids = [b["id"] for b, *_ in blocks(en) if b["t"] == "fig" and (b.get("safe") or any(x.get("warn") for x in b.get("facts") or []))]
            code = "en" if src.startswith("en") else src
            bad = c.js(f"SJ.safe({json.dumps(ids)},{json.dumps(PICTURE_SAFE[code] )})")
            for b in bad:
                r.check(b["kind"], False, f"{b['el']}: {b['d']}", "W1", "critical", route)
            if ids and not bad:
                r.check("the safety words of every picture stand as text beside it", True, route=route)
            for l in c.js("SJ.links()"):
                why = bad_link(app, l["href"])
                if why:
                    r.check("link leads nowhere", False, f"{l['href']} \"{l['text']}\": {why}", "W1", "major", route)
            r.noproblems(c, "crawl", route)
            if all(x["state"] == "pass" for x in r.rows[before:]):
                r.check("adventure is sound", True, route=route)
        for v in ("", "map", "notes", "settings", "safety"):
            route = f"#/{d}/{v}"
            c.forget()
            try:
                c.goto(route)
            except TimeoutError as e:
                r.check("page does not open", False, e, OWNER.get(v or "home", "W3"), "critical", route)
                continue
            time.sleep(0.4)
            who = OWNER.get({"": "home", "notes": "notebook"}.get(v, v))
            if not r.built({"": "home", "notes": "notebook"}.get(v, v)):
                r.add("not-built", "view is a stub", v or "home", who, "", route)
                continue
            r.shot(c, f"{d}-{v or 'home'}")
            report(r, c, c.js("SJ.hscroll()") + c.js("SJ.text(document.body)"), route, who)
            keys = c.js(r"[...new Set((document.body.innerText.match(/\b(app|reader|notes|home|map|progress|shell|offline|settings)\.[a-z_]+\b/g)||[]))]")
            r.check("no raw text key on the page", not keys, ", ".join(keys or []), "W5" if d != "en" else who, "major", route)
            for l in c.js("SJ.links()"):
                why = bad_link(app, l["href"])
                if why:
                    r.check("link leads nowhere", False, f"{l['href']} \"{l['text']}\": {why}", who, "major", route)
            r.noproblems(c, "crawl", route)


# ----------------------------------------------------------------------------------------------------------------- read
READ = [("en", "AC-1"), ("it", "DY-1"), ("de", "MS-1")]


def read(r, device, site, app, opt):
    d, ep = opt
    route, f = f"#/{d}/{ep}", os.path.join(app, "data", d, ep + ".json")
    if not ready(app, d, ep):
        r.add("not-built", "data of the adventure not generated yet", f"{d}/{ep}", "W1", "", route)
        return
    js = json.load(open(f, encoding="utf-8"))
    tag = f"{d}-{ep}"
    with Human(device, site) as c:
        c.goto(f"#/{d}/")
        why = c.press(f"#view a[href='#/{d}/{ep}']")
        r.check("open the adventure by tapping it on the home page", why is None, why, "W3", "critical", f"#/{d}/")
        c.wait(f"document.querySelector('.book[data-ep=\"{ep}\"]')", 15)
        c.settle()
        r.check("the address is the adventure's", c.hash().startswith(route), c.hash(), "W3", route=route)
        r.shot(c, f"{tag}-00-open")
        sw, sh = c.size
        # read down with the finger until the end; every section must come past
        seen, last, turns = set(), -1, 0
        c.js("window.__past=new Set();const __io=new IntersectionObserver(l=>l.forEach(x=>x.isIntersecting&&__past.add(x.target.id)),{threshold:[0,.05,.2]});document.querySelectorAll('.book section.sheet').forEach(e=>__io.observe(e))")
        while turns < 400:
            y = c.js("scrollY")
            if y == last:
                break
            last, turns = y, turns + 1
            c.swipe(sw * 0.93, sh * 0.8, sw * 0.93, sh * 0.8 - sh * 0.62, steps=5, ms=40)
        exp, seen = [s["id"] for s in js["sections"]], set(c.js("[...__past]"))
        r.check("every section comes past when you swipe down", set(exp) <= seen, f"not seen: {[x for x in exp if x not in seen]} after {turns} swipes", "W1", "critical", route, r.shot(c, f"{tag}-99-end"))
        pictures(r, c, js, route)
        words(r, c, js, route)
        report(r, c, c.js("SJ.hscroll()") + c.js("SJ.text()"), route, "W1")
        head = c.js("(()=>{const e=document.querySelector('.ep-head');return e?Math.max(0,e.getBoundingClientRect().bottom):0})()")
        r.check("the bar at the top leaves room to read", head <= sh * 0.16, f"{head:.0f} of {sh} px stay covered while reading", "W1", "minor", route)
        off = c.js("[...document.querySelectorAll('.ink-pen')].filter(SJ.vis).filter(b=>{const i=b.querySelector('svg'),r=b.getBoundingClientRect();if(!i)return true;const q=i.getBoundingClientRect();return Math.hypot(q.x+q.width/2-r.x-r.width/2,q.y+q.height/2-r.y-r.height/2)>8}).map(b=>b.closest('[data-fid]')?.dataset.fid)")
        r.check("the pencil sits inside its button", not off, f"{len(off)} pictures: {off[:6]}; home.css `.cover svg` (made for the cards on the home page) also catches the cover page of the reader", "W3", "major", route)
        # look at each section (for the eyes)
        for s in js["sections"]:
            n = c.js(f"(()=>{{const e=document.getElementById({json.dumps(s['id'])});if(!e)return 0;e.scrollIntoView({{block:'start',behavior:'instant'}});return e.getBoundingClientRect().height}})()")
            c.settle()
            k = 0
            while n and k < (4 if device != "phone-land" else 2):
                r.shot(c, f"{tag}-{s['id']}-{k}")
                k += 1
                if n <= k * (sh - 110):
                    break
                c.js(f"scrollBy({{top:{sh - 110},behavior:'instant'}})")
                c.settle()
        # comic panels: words readable, panel as wide as the screen allows
        small = c.js("[...document.querySelectorAll('.panel')].filter(SJ.vis).map(p=>{const i=p.querySelector('img').getBoundingClientRect();return [p.id,Math.round(i.width),Math.round(i.height)]}).filter(p=>p[1]<Math.min(300,innerWidth*.7))")
        r.check("comic panels are large enough to read", not small, small, "W1", "major", route)
        # links: tap one of each kind and see where it lands
        kinds = {}
        for l in c.js("SJ.links()"):
            why = bad_link(app, l["href"])
            r.check("link leads somewhere", not why, f"{l['href']}: {why}", "W1", "major", route) if why else None
            h = l["href"]
            k = ("map" if "/map/" in h else "page" if re.search(r"/p\d+$", h) else "step" if "/step-" in h else "adventure" if h.startswith("#/") and h.count("/") == 2 else "home" if h.startswith("#") else "outside")
            if l["seen"] and l["book"]:
                kinds.setdefault(k, h)
        for k, h in kinds.items():
            if k in ("outside", "home"):
                continue
            c.goto(route)
            why = c.press(f"#view .book a[href='{h}']" if k != "home" else f"#view a[href='{h}']")
            if why:
                r.check(f"tap a {k} link", False, why, "W1", "major", route)
                continue
            time.sleep(0.9)
            place = h.split("/")[-1]
            if k in ("page", "step") and h.startswith(route + "/"):
                y = c.js(f"document.getElementById({json.dumps(place)})?.getBoundingClientRect().top")
                r.check(f"a {k} link brings its place to the top", y is not None and -20 <= y < sh * 0.45, f"{h}: top at {y}", "W1", "major", route, r.shot(c, f"{tag}-link-{k}"))
            else:
                r.check(f"a {k} link opens its page", c.hash() == h and c.js("document.getElementById('view').innerText.length") > 5, f"{h} -> {c.hash()}", "W3" if k == "map" else "W1", "major", route,
                        r.shot(c, f"{tag}-link-{k}"), needs=("map",) if k == "map" else ())
            y0 = c.js("history.back(),1")
            time.sleep(0.7)
            r.check(f"back from a {k} link returns to the adventure", (c.hash() or "").startswith(route) and c.exists(f".book[data-ep='{ep}']"), c.hash(), "W1", "major", route)
        r.noproblems(c, "read", route)


# ---------------------------------------------------------------------------------------------------------------- a11y
def a11y(r, device, site, app, opt):
    d, who = "it" if device == "phone" else "en", {"": "home", "map": "map", "notes": "notebook", "settings": "settings", "safety": "safety", "DY-1": "reader"}
    with Human(device, site) as c:
        for v, mod in who.items():
            route = f"#/{d}/{v}"
            if not r.built(mod):
                r.add("not-built", "view is a stub", mod, OWNER[mod], "", route)
                continue
            if v == "DY-1" and not os.path.exists(os.path.join(app, "data", d, "DY-1.json")):
                continue
            c.goto(route)
            time.sleep(0.5)
            c.load_all_pictures()
            # names, from Chrome's own accessibility tree
            c.cdp("Accessibility.enable")
            nodes = c.cdp("Accessibility.getFullAXTree")["nodes"]
            bad, n = [], 0
            for x in nodes:
                role = x.get("role", {}).get("value")
                if x.get("ignored") or role not in ("button", "link", "textbox", "checkbox", "radio", "combobox", "slider", "switch", "tab", "menuitem", "searchbox", "spinbutton", "image", "img"):
                    continue
                n += 1
                if not (x.get("name", {}).get("value") or "").strip():
                    try:
                        o = c.cdp("DOM.resolveNode", backendNodeId=x["backendDOMNodeId"])["object"]["objectId"]
                        nm = c.cdp("Runtime.callFunctionOn", objectId=o, functionDeclaration="function(){return SJ.name(this)}", returnByValue=True)["result"].get("value")
                    except Exception:  # noqa: BLE001
                        nm = "?"
                    bad.append((role, nm))
            c.cdp("Accessibility.disable")
            r.check(f"all {n} controls and pictures have a name" if not bad else "control or picture without a name", not bad, f"{len(bad)} of {n}: " + "; ".join(f"{a} {b}" for a, b in bad[:6]), owner_of(bad[0][1] or "", OWNER[mod]) if bad else "", "major", route)
            report(r, c, c.js("SJ.targets()"), route, OWNER[mod], limit=40)
            heads = c.js("[...document.querySelectorAll('h1')].filter(SJ.vis).length")
            r.check("one main heading", heads == 1, f"{heads} h1", OWNER[mod], "minor", route)
            r.check("the page says its language", c.js("document.documentElement.lang").startswith(d[:2]), c.js("document.documentElement.lang"), "W1", "major", route)
            # keyboard: Tab goes through in reading order, with a visible ring
            c.js("scrollTo(0,0);document.activeElement&&document.activeElement.blur();window.__seen=new Map();window.getSelection().removeAllRanges()")
            path = []
            for _ in range(45):
                c.key("Tab", vk=9)
                path.append(c.js("SJ.focus()"))
            got = [p for p in path if p]
            r.check("Tab reaches the controls", len({p["n"] for p in got}) >= min(8, n), f"{len({p['n'] for p in got})} stops", OWNER[mod], "major", route)
            noring = {p["el"] for p in got if not p["ring"] and not p["sr"]}
            r.check("focus can be seen", not noring, ", ".join(sorted(noring)[:5]), "W4", "major", route)
            order = c.js("(()=>{const l=[...window.__seen.keys()].filter(e=>e.isConnected);let bad=0;for(let i=1;i<l.length;i++)if(l[i-1].compareDocumentPosition(l[i])&2)bad++;return bad})()")
            r.check("focus follows the page order", order <= 1, f"{order} jumps back", OWNER[mod], "minor", route)
            r.shot(c, f"focus-{mod}")
            for theme in ("light", "sepia", "dark"):
                c.js(f"localStorage.setItem('sj.theme',JSON.stringify('{theme}'))")
                c.reload()
                time.sleep(0.4)
                on = c.js("document.documentElement.dataset.theme")
                if on != theme:
                    r.check("theme can be set", False, f"{theme} -> {on}", "W4", "major", route, needs=("shell",))
                    continue
                report(r, c, c.js("SJ.contrast()"), route + f" ({theme})", OWNER[mod], limit=25)
                r.shot(c, f"{theme}-{mod}")
            c.js("localStorage.setItem('sj.theme','\"light\"')")
        r.noproblems(c, "a11y")


# ----------------------------------------------------------------------------------------------------------- first run
def lang_is(c, d):
    return c.hash().startswith(f"#/{d}/") and c.js("document.documentElement.lang").lower().startswith(d[:2])


def firstrun(r, device, site, app, opt):
    with Human(device, site) as c:
        c.goto("")
        r.check("the bare address opens a language", bool(c.hash()) and c.hash().count("/") == 2, c.hash(), "W1", "critical", "#/")
        time.sleep(0.8)
        r.shot(c, "1-first-screen")
        r.check("the first screen has a heading and a way in", c.visible("h1") and c.js("SJ.find('#view a[href^=\"#/\"]').length") > 0, "", "W3", "critical", "#/")
        # weight of the first load, as a server that compresses sends it
        import gzip
        base, files = c.url, {}
        for u in c.requests():
            if u.startswith(base) and "/img/" not in u:
                f = u[len(base):].split("?")[0] or "index.html"
                p = os.path.join(app, f)
                if os.path.isfile(p) and "shot-" not in f:
                    files[f] = len(gzip.compress(open(p, "rb").read()))
        kb = sum(files.values()) / 1000
        r.check(f"first load without pictures is under 300 kB ({kb:.0f} kB)", kb < 300, f"{kb:.0f} kB: " + ", ".join(f"{k} {v // 1000}" for k, v in sorted(files.items(), key=lambda x: -x[1])[:5]), "W4", "minor", "#/")
        # language
        why = None
        if c.find("Italiano", "a,button,label,option"):
            r.add("pass", "the language can be chosen on the first screen")
        else:
            r.check("the language can be chosen on the first screen", False, "a family that does not read the guessed language has to find Settings first", "W3", "minor", "#/")
            c.press("#nav [data-nav=settings]")
            c.wait("document.body.dataset.view==='settings'", 8)
            time.sleep(0.5)
            r.shot(c, "2-settings")
        why = c.press_words("Italiano", "label,a,button")
        time.sleep(1.2)
        r.check("choose Italian", why is None and lang_is(c, "it"), f"{why or ''} {c.hash()}", "W4", "critical", "#/", r.shot(c, "3-italian"), needs=("settings",))
        # a child
        why = c.press("#nav [data-nav=child]")
        time.sleep(0.8)
        shot = r.shot(c, "4-children")
        if not r.built("profiles"):
            r.add("not-built", "create a child profile", "", "W2", "", c.hash(), shot)
        else:
            r.check("the child button opens the children", why is None and c.visible("[role=dialog]"), why, "W4", "major", c.hash(), shot)
            why = c.press_words(r"^(aggiung|nuov|add|\\+)", "[role=dialog] button")
            time.sleep(0.6)
            c.js("(SJ.find('#nt-name')[0]||SJ.find('[role=dialog] input[type=text],[role=dialog] input:not([type])').at(-1)||{focus(){}}).focus()")
            c.js("document.activeElement.select&&document.activeElement.select()")
            c.type("Nina")
            time.sleep(0.3)
            r.shot(c, "5-new-child")
            w2 = c.press_words(r"^(salva|save)$", "dialog[open] button,[role=dialog] button")
            time.sleep(0.8)
            if c.visible("[role=dialog]"):
                c.press_words(r"^(fatto|chiudi|done|ok)", "[role=dialog] button")
                time.sleep(0.5)
            c.reload()
            who = c.js("(document.querySelector('#nav [data-nav=child]')||{getAttribute(){}}).getAttribute('aria-label')") or ""
            r.check("a new child is there and chosen after a reload", "Nina" in who, f"{why or ''} {w2 or ''} label: {who}", "W2", "major", c.hash(), r.shot(c, "6-child-chosen"))
        c.press("#nav [data-nav=home]")
        time.sleep(0.8)
        n = c.js("new Set([...document.querySelectorAll('#view .ep-card h3 a')].map(a=>a.getAttribute('href'))).size")
        r.check("home shows 36 adventures and the cards", n >= 36 and lang_is(c, "it"), f"{n} adventures, {c.hash()}", "W3", "critical", "#/it/", r.shot(c, "7-home"))
        c.goto("#/")
        time.sleep(0.5)
        r.check("next time the app opens in the chosen language", lang_is(c, "it"), c.hash(), "W1", "major", "#/")
        c.js("window.__q=SJ.find('input[type=search]')[0]")
        if c.js("!!window.__q"):
            c.press("input[type=search]")
            c.type("razzo")
            time.sleep(0.4)
            n = c.js("SJ.find('.ep-card').length")
            r.check("search finds the straw rocket", 1 <= n <= 6, f"{n} results for razzo", "W3", "major", "#/it/", r.shot(c, "8-search"))
        r.noproblems(c, "first run", "#/")


# --------------------------------------------------------------------------------------------------- comic and step modes
def modes(r, device, site, app, opt):
    """opt = (language, k): every sixth adventure, panel by panel and step by step"""
    d, k = opt
    if "do-" not in open(os.path.join(app, "js", "reader.js"), encoding="utf-8").read():
        r.add("not-built", "comic and step modes", "", "W1")
        return
    eps = [e["id"] for e in data(app, "index.json")["editions"][d]["episodes"]][k::6]
    with Human(device, site) as c:
        c.goto(f"#/{d}/")
        sw, sh = c.size
        for j, ep in enumerate(eps):
            f = os.path.join(app, "data", d, ep + ".json")
            if not ready(app, d, ep):
                r.add("not-built", "data of the adventure not generated yet", ep, "W1", "", f"#/{d}/{ep}")
                continue
            js = json.load(open(f, encoding="utf-8"))
            route = f"#/{d}/{ep}"
            c.goto(route)
            c.wait(f".book[data-ep='{ep}']" and f"document.querySelector('.book[data-ep=\"{ep}\"]')", 15)
            # --- comic: tap the tab, swipe to the end
            panels = [p for b, *_ in blocks(js) if b["t"] == "comic" for p in b["panels"]]
            if panels:
                why = c.press(".modes a[data-mode=comic]")
                r.check("the comic opens", why is None and c.exists(".film"), why, "W1", "critical", route)
                time.sleep(0.4)
                seen, same = set(), 0
                look = "(()=>{const o=[],w=innerWidth,hh=innerHeight;for(const p of document.querySelectorAll('.film .panel')){const q=p.querySelector('.fig-stage').getBoundingClientRect();if(q.left>-3&&q.right<w+3&&q.width>40){const t=[...p.querySelectorAll('svg.fig-text text')].map(e=>parseFloat(getComputedStyle(e).fontSize)*Math.hypot(e.getScreenCTM().b,e.getScreenCTM().d));const sd=p.querySelector('.gloss.said');if(sd&&getComputedStyle(sd).display!=='none')t.length=0;o.push([+p.dataset.n||+(p.id.match(/\\d+/)||[0])[0],Math.round(Math.min(99,...t)*10)/10,Math.round(q.top),Math.round(q.bottom),hh])}}return o})()"
                first2 = set()
                for part in (1,):      # one film holds the whole story
                    for _ in range(45):
                        for n, px, top, bot, hh in c.js(look):
                            if n not in seen:
                                seen.add(n)
                                r.check("comic panel words are readable", px >= 15.4, f"panel {n}: {px} px", "W1", "major", f"{route}/comic-{n}") if px < 15.4 else None
                                if bot - top > hh:
                                    first2.add(n)
                        x0 = c.js("(document.querySelector('.film')||{}).scrollLeft")
                        if j == 0 and len(seen) <= 3:
                            c.settle()
                            r.shot(c, f"{d}-{ep}-comic-{part}")
                        c.swipe(sw * 0.8, sh * 0.45, sw * 0.2, sh * 0.45, steps=6, ms=90, rest=0.5)
                        if c.js("(document.querySelector('.film')||{}).scrollLeft") == x0:
                            break
                r.check("swiping shows every panel of the comic", {p["n"] for p in panels} <= seen, f"{sorted({p['n'] for p in panels} - seen)} never seen whole", "W1", "major", route, "" if {p["n"] for p in panels} <= seen else r.shot(c, f"{d}-{ep}-comic-missing"))
                r.check("a panel fits the height of the screen", not first2, f"taller than the screen: {sorted(first2)}", "W1", "minor", route + "/comic-1")
                # the translated lines (or the repeated words): on every slide in sight, or reached by scrolling that slide; never under the bar
                lost = c.js("""(async()=>{const out=[],film=document.querySelector('.film'),bar=document.querySelector('.film-bar').getBoundingClientRect();
                  if(film.getBoundingClientRect().bottom>bar.top+1)out.push('the film runs under its bar');
                  const nav=document.getElementById('nav').getBoundingClientRect();if(nav.top>innerHeight/2&&bar.bottom>nav.top+1)out.push('the bar runs under the menu');
                  for(const s of document.querySelectorAll('.slide')){const y=s.scrollTop;for(const g of s.querySelectorAll('.gloss')){if(getComputedStyle(g).display==='none')continue;
                    g.lastElementChild.scrollIntoView({block:'nearest',inline:'nearest',behavior:'instant'});const a=g.lastElementChild.getBoundingClientRect(),b=s.getBoundingClientRect();
                    if(a.bottom>b.bottom+2||a.top<b.top-2||a.right>b.right+2||a.left<b.left-2)out.push('cut: '+g.innerText.slice(0,60))}
                    if(s.scrollHeight>s.clientHeight+6&&y===0){s.scrollTop=0;s.dispatchEvent(new Event('scroll'));if(!s.classList.contains('more'))out.push('no sign that the slide goes on: '+s.innerText.slice(0,40))}s.scrollTop=0}
                  return out})()""")
                r.check("the lines under or beside a panel can be read", not lost, "; ".join(lost[:4]), "W1", "critical", route + "/comic-1", r.shot(c, f"{d}-{ep}-comic-lines") if lost else "")
                if d not in ("en", "en-us"):
                    shown = c.js("[...document.querySelectorAll('.gloss.tr')].length")
                    r.check("every panel has its translated lines", shown > 0, f"{shown}", "W1", "critical", route + "/comic-1")
            # --- step by step: Next until the end; nothing lost, the safety lines always there
            c.goto(route)
            why = c.press(".modes a[data-mode=do]")
            if why:
                r.check("step by step opens", False, why, "W1", "critical", route)
                continue
            c.wait("document.querySelector('.do-screen')", 8)
            time.sleep(0.3)
            texts, stop, lost = {}, 0, []
            w = {x[0]: x for x in want(js)}
            got, keys, ticked, before_words = "", [], None, None
            leads = {}      # page -> safety texts that stand before the first step
            for s in js["sections"]:
                at = next((i for i, b in enumerate(s["blocks"]) if b.get("kind") == "steps"), None)
                if at is not None:
                    leads[s["page"]] = [x for x in want(dict(sections=[dict(s, blocks=[b for b in s["blocks"][:at] if b.get("care")])]))]      # "grown-up reads" alone is no rule
            pages = {i["key"]: s["page"] for b, s, _ in blocks(js) for i in b.get("items", []) if isinstance(i, dict) and i.get("key") and s["role"] not in ("comic1", "comic2")}
            low = steps_n = 0
            for _ in range(80):
                key = c.js("document.querySelector('.do-screen').dataset.key")
                keys.append(key)
                txt = c.js("document.querySelector('.do-stage').textContent.normalize('NFC').replace(/\\s+/g,'').toLowerCase()")
                got += "|" + txt
                if key in pages:
                    for _id, pieces, _s in leads.get(pages[key], []):
                        miss = [p for p in pieces if norm(p) and norm(p) not in txt]
                        if miss:
                            r.check("SAFETY line of the page missing beside a step", False, f"step {key}: {miss[0][:90]}", "W1", "critical", f"{route}/do-{key}", r.shot(c, f"{d}-{ep}-do-{key}-lead"))
                c.js("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(r,30))))")       # the words of a new picture are fitted in the next frame
                bad = c.js("SJ.hscroll()") + [x for x in c.js("SJ.text()") if x["kind"] != "picture words over each other"]
                bad += c.js("SJ.step()") + c.js("SJ.cut()") + c.js("SJ.covered()")
                if len(keys) == 1:
                    adult = [x for x in js["sections"] if x["role"] == "adult" or js.get("card") and x["role"] == "cover"]
                    first = "".join(norm(p) for x in want(dict(sections=adult[:1])) for p in x[1])
                    r.check("step by step opens with the pages for the grown-up", bool(adult) and key == adult[0]["id"] + "g" and all(norm(p) in txt for x in want(dict(sections=adult[:1])) for p in x[1]) and bool(first), f"opens at {key}", "W1", "critical", f"{route}/do-{key}")
                grades = {b["id"]: 2 if b.get("kind") == "grown-up" and not any(x.get("kind") == "upside" for x in b["blocks"]) else b.get("care", 0) for b, s2, _ in blocks(js) if s2["page"] == pages.get(key)}
                shown = [i for i in c.js("[...document.querySelectorAll('.do-lead>[id]')].filter(e=>!/^H/.test(e.tagName)&&!e.dataset.own).map(e=>e.id)") if i in grades]
                if shown and [grades[i] for i in shown] != sorted((grades[i] for i in shown), reverse=True):
                    r.check("bans and dangers come first beside a step", False, f"{key}: {[(i, grades[i]) for i in shown][:5]}", "W1", "critical", f"{route}/do-{key}")
                report(r, c, bad, f"{route}/do-{key}", "W1", limit=6)
                if len(txt) < 25 and not c.js("document.querySelectorAll('.do-stage figure').length"):
                    r.check("a screen with nothing on it but a title", False, f"{key}: {txt}", "W1", "minor", f"{route}/do-{key}", r.shot(c, f"{d}-{ep}-do-{key}-empty"))
                if key in pages and leads.get(pages[key]):
                    low += not c.exists(".do-lead")
                    steps_n += 1
                if key in pages and ticked is None:
                    ticked = key
                    if j == 0:
                        c.load_all_pictures()
                        r.shot(c, f"{d}-{ep}-do-{key}")
                    why = c.press(".do-bar .step-tick")
                    time.sleep(0.3)
                    r.check("tick a step", why is None and c.js("document.querySelector('.do-bar .step-tick').getAttribute('aria-pressed')") == "true", why, "W1", "major", f"{route}/do-{key}")
                if c.exists(".do-bar a.btn"):
                    break
                why = c.press(".do-bar button.btn:not(.alt)", quick=True)
                if why:
                    r.check("Next goes on", False, why, "W1", "critical", f"{route}/do-{key}", r.shot(c, f"{d}-{ep}-do-stuck"))
                    break
                time.sleep(0.1)
            r.check("the page's safety lines stand with every step", not low, f"{low} of {steps_n} steps", "W1", "critical", route)
            r.check("every step has a screen of its own", set(pages) <= set(keys), f"shown together on one page screen: {[k for k in pages if k not in keys]}", "W1", "major", route)
            need = [x for s in js["sections"] if any(b.get("kind") == "steps" for b in s["blocks"]) or s["role"] in ("instructions", "result", "adult") for x in want(dict(sections=[s]))]
            for _id, pieces, safe in need:
                miss = [p for p in pieces if norm(p) and norm(p) not in got]
                if miss:
                    r.check(("SAFETY line" if safe else "text") + " of the page never shown step by step", False, f"{_id}: {miss[0][:90]}", "W1", "critical" if safe else "major", route)
            lost = []
            for k in [k for k in pages if k not in keys][:3]:
                c.goto(f"{route}/do-{k}")
                if not c.exists(f".do-stage [id='step-{k}']"):
                    lost.append(k)
            if lost:
                r.check("the address of a step opens another page", False, f"do-{lost[0]} opens {c.hash()}", "W1", "major", f"{route}/do-{lost[0]}")
            if ticked:
                c.goto(f"{route}/step-{ticked}")
                time.sleep(0.4)
                on = c.js(f"(document.getElementById('step-{ticked}')?.querySelector('.step-tick')||document.createElement('i')).getAttribute('aria-pressed')")
                r.check("a ticked step is ticked in the booklet too", on == "true", f"step {ticked}: {on}", "W1", "major", route)
            r.noproblems(c, "modes", route)


def norm(s):
    import unicodedata
    return re.sub(r"\s+", "", re.sub("[\u00ad\u200b\u2060]", "", unicodedata.normalize("NFC", s))).lower()


# ----------------------------------------------------------------------------------------------------------------- map
def mapview(r, device, site, app, opt):
    d = "it" if device == "phone" else "en"
    if not r.built("map"):
        r.add("not-built", "the map", "", "W3")
        return
    with Human(device, site) as c:
        c.goto(f"#/{d}/")
        why = c.press("#nav [data-nav=map]")
        c.wait("document.querySelector('.map-port .station')", 10)
        c.settle()
        time.sleep(0.5)
        r.check("the map opens from the menu", why is None, why, "W4", "critical", f"#/{d}/map", r.shot(c, "1-open"))
        sw, sh = c.size
        st = "document.querySelector('.map-stage').style.transform"
        k = "+document.querySelector('.map-port').dataset.k"
        box = c.js("(()=>{const r=document.querySelector('.map-port').getBoundingClientRect();return [r.x,r.y,r.width,r.height]})()")
        cx, cy = box[0] + box[2] / 2, box[1] + box[3] / 2
        r.check("the map fills the screen", box[2] * box[3] > sw * sh * 0.5, f"{box[2]:.0f}x{box[3]:.0f} of {sw}x{sh}", "W3", "minor", f"#/{d}/map")
        a = c.js(st)
        c.swipe(cx + 60, cy + 60, cx - 60, cy - 40)
        b = c.js(st)
        r.check("one finger moves the map", a != b and "map" in c.hash(), f"{a} -> {b}", "W3", "major", f"#/{d}/map", r.shot(c, "2-panned"))
        k0 = c.js(k)
        c.pinch(cx, cy, 60, 220)
        k1 = c.js(k)
        r.check("two fingers make it larger", k1 > k0 * 1.5, f"{k0} -> {k1}", "W3", "major", f"#/{d}/map", r.shot(c, "3-pinched"))
        c.pinch(cx, cy, 260, 40)
        c.pinch(cx, cy, 260, 40)
        k2 = c.js(k)
        r.check("two fingers make it smaller", k2 < k1 / 2, f"{k1} -> {k2}", "W3", "major", f"#/{d}/map", r.shot(c, "4-whole"))
        report(r, c, c.js("SJ.hscroll()"), f"#/{d}/map", "W3")
        n = c.js("document.querySelectorAll('.map-port a.station').length")
        r.check("36 circles", n == 36, n, "W3", "critical", f"#/{d}/map")
        # tap the circle nearest to the middle, as many times as the map asks for
        c.press_words(r"^(mein|my|il mio|la mia|dove|where|qui|the next|prossim|next|now|ora)", ".map-tools button")
        time.sleep(0.6)
        ep = c.js(f"(()=>{{const l=[...document.querySelectorAll('.map-port a.station')].map(a=>{{const r=a.getBoundingClientRect();return [Math.hypot(r.x+r.width/2-{cx},r.y+r.height/2-{cy}),a.dataset.ep]}}).sort((a,b)=>a[0]-b[0]);return l[0][1]}})()")
        for _ in range(3):
            p = c.js(f"(()=>{{const r=document.querySelector('.map-port a.station[data-ep=\"{ep}\"]').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.width]}})()")
            c.tap(x=p[0], y=p[1])
            time.sleep(0.8)
            if c.visible(f"[data-open='{ep}']"):
                break
        r.check("a circle is large enough for a finger at the start zoom", p[2] >= 47, f"{p[2]:.0f} px", "W3", "major", f"#/{d}/map")
        ok = c.visible(f"[data-open='{ep}']")
        r.check("tapping a circle shows its adventure", ok, f"{ep}: {c.hash()}", "W3", "critical", f"#/{d}/map", r.shot(c, "5-circle"))
        if not ok:
            r.noproblems(c, "map", f"#/{d}/map")
            return
        report(r, c, c.js("SJ.text()"), f"#/{d}/map/{ep}", "W3", limit=20)
        report(r, c, c.js("SJ.targets()"), f"#/{d}/map/{ep}", "W3", limit=20)
        why = c.press(f"[data-open='{ep}']")
        time.sleep(1.2)
        r.check("open the adventure from its circle", why is None and c.exists(f".book[data-ep='{ep}']"), f"{why} {c.hash()}", "W3", "critical", f"#/{d}/map/{ep}")
        if not c.exists("section.finish"):
            c.wait("document.querySelector('section.finish')", 8)
        c.load_all_pictures()
        why = c.press("section.finish button.btn.big")
        time.sleep(0.6)
        r.check("We did it! can be tapped", why is None and c.exists("section.finish.done"), why, "W3", "critical", f"#/{d}/{ep}", r.shot(c, "6-finish"))
        time.sleep(2.2)
        r.shot(c, "7-finish-after")
        why = c.press("section.finish .star:nth-of-type(3)")
        r.check("give three stars", why is None and c.js("document.querySelectorAll('.star[aria-pressed=true]').length") == 3, why, "W3", "major", f"#/{d}/{ep}")
        why = c.press(f"section.finish a[href='#/{d}/map/{ep}']")
        time.sleep(1.5)
        r.check("the stamp is on the map", c.exists(f"[data-stamp='{ep}']"), f"{why} {c.hash()}", "W3", "critical", f"#/{d}/map/{ep}", r.shot(c, "8-stamp"))
        r.check("the trail is coloured", c.exists(f".map-trail path.done[data-to='{ep}']"), "", "W3", "major", f"#/{d}/map/{ep}")
        # draw in the circle
        if r.built("notes") and c.exists(".map-card-actions button"):
            c.press(".map-card-actions button")
            time.sleep(0.8)
            q = c.js("(()=>{const e=SJ.find('.map-draw canvas')[0];if(!e)return null;e.scrollIntoView({block:'center',behavior:'instant'});const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.width]})()")
            if q:
                c.drag([(q[0] - q[2] * .25 + i * q[2] * .05, q[1] + (i % 3 - 1) * q[2] * .1) for i in range(11)])
                time.sleep(0.6)
                r.shot(c, "9-drawing")
                c.press(".map-card-actions button")
                time.sleep(0.8)
            c.reload()
            time.sleep(0.8)
            r.check("a drawing in the circle stays on the map", c.exists(f".drawing[data-ep='{ep}']"), f"canvas {q}", "W3/W2", "major", f"#/{d}/map/{ep}", r.shot(c, "10-drawn"))
        else:
            r.add("not-built", "draw in a circle of the map", "", "W2")
            c.reload()
        r.check("the stamp is still there after a reload", c.exists(f"[data-stamp='{ep}']"), "", "W2", "critical", f"#/{d}/map/{ep}", needs=("store",))
        c.press("#nav [data-nav=home]")
        time.sleep(0.8)
        r.check("home shows the adventure as done", c.js(f"document.querySelector('.ep-card[data-ep=\"{ep}\"]')?.dataset.state") == "done", "", "W3", "major", f"#/{d}/", r.shot(c, "11-home"))
        r.noproblems(c, "map", f"#/{d}/map")


# ------------------------------------------------------------------------------------------------------------- offline
def offline(r, device, site, app, opt):
    if not r.built("offline", "pwa") or not os.path.exists(os.path.join(app, "sw.js")):
        r.add("not-built", "the offline app", "", "W4")
        return
    d, ep, other = "it", "DY-1", "MS-1"
    if not ready(app, d, ep):
        d = "en"
    js = data(app, d, ep + ".json")
    # a copy of its own: the update test changes files
    own = site.folder + f"-offline-{device}"
    import subprocess
    if not os.path.isdir(own):
        subprocess.run(["cp", "-cR", site.folder, own], check=True)
    mine = Site(own)
    myapp = os.path.join(own, "app")
    try:
        with Human(device, mine) as c:
            c.goto(f"#/{d}/")
            try:
                c.wait("navigator.serviceWorker.controller", 25)
                sw = True
            except TimeoutError:
                sw = False
            r.check("the service worker installs and takes over", sw, c.js("navigator.serviceWorker.getRegistration().then(r=>r?[r.installing,r.waiting,r.active].map(x=>x&&x.state).join():'none')"), "W4", "critical", f"#/{d}/")
            errs = c.cdp("Page.getInstallabilityErrors").get("installabilityErrors", [])
            r.check("Chrome says the app can be installed", not errs, json.dumps(errs), "W4", "critical", "manifest")
            m = c.cdp("Page.getAppManifest")
            r.check("the manifest has no error", not m.get("errors") and bool(m.get("data")), json.dumps(m.get("errors")), "W4", "critical", "manifest")
            if not sw:
                r.noproblems(c, "offline", f"#/{d}/")
                return
            btn = f"button.offline[data-ep='{ep}']"
            c.wait(f"document.querySelector(\"{btn}\")?.dataset.state==='keep'", 10)
            label = c.js(f"document.querySelector(\"{btn}\").innerText")
            r.check("the button says how big the adventure is", bool(re.search(r"\d", label or "")), label, "W4", "minor", f"#/{d}/")
            why = c.press(btn)
            r.shot(c, "1-saving")
            try:
                c.wait(f"document.querySelector(\"{btn}\")?.dataset.state==='kept'", 60)
                kept = True
            except TimeoutError:
                kept = False
            r.check("keep an adventure on the device", kept, f"{why} state {c.js(f'document.querySelector(`{btn}`)?.dataset.state')}", "W4", "critical", f"#/{d}/", r.shot(c, "2-kept"))
            r.noproblems(c, "offline, before the cut", f"#/{d}/")
            # ---- no network from here
            c.cut()
            try:
                c.reload()
                up = c.exists("#view h1")
            except TimeoutError:
                up = False
            r.check("the app opens without network", up, "", "W4", "critical", f"#/{d}/", r.shot(c, "3-offline-home"))
            why = c.press(f"#view .ep-card a[href='#/{d}/{ep}']")
            try:
                c.wait(f"document.querySelector('.book[data-ep=\"{ep}\"] .sheet:last-of-type')", 10)
                miss = c.load_all_pictures(20)
                r.check("the kept adventure opens without network, with every picture", not miss, f"{why or ''} {len(miss)} missing: {miss[:4]}", "W4", "critical", f"#/{d}/{ep}", r.shot(c, "4-offline-book"))
                words(r, c, js, f"#/{d}/{ep}")
            except TimeoutError:
                r.check("the kept adventure opens without network, with every picture", False, why, "W4", "critical", f"#/{d}/{ep}", r.shot(c, "4-offline-book"))
            c.cdp("Page.navigate", url="about:blank")
            time.sleep(0.2)
            c.goto(f"#/{d}/{ep}/p10")
            time.sleep(0.8)
            y = c.js("document.getElementById('p10')?.getBoundingClientRect().top")
            r.check("a deep link opens at its page without network", y is not None and -30 < y < c.size[1] / 2, y, "W1", "major", f"#/{d}/{ep}/p10", r.shot(c, "5-offline-deep"))
            fid = next(b["nf"] for b, *_ in blocks(js) if b["t"] == "lines")
            c.press(f"[data-nf='{fid}'] textarea,[data-nf='{fid}'] input")
            c.type("scritto senza rete")
            time.sleep(1.2)
            c.reload()
            time.sleep(0.5)
            val = f"(document.querySelector(\"[data-nf='{fid}'] textarea,[data-nf='{fid}'] input\")||{{}}).value"
            r.check("a note written without network is still there", c.js(val) == "scritto senza rete", c.js(val), "W2", "critical", f"#/{d}/{ep}/p10", needs=("store", "notes"))
            for v, mod in (("map", "map"), ("notes", "notebook"), ("settings", "settings"), ("safety", "safety")):
                try:
                    c.goto(f"#/{d}/{v}")
                    time.sleep(0.6)
                    ok = c.js("document.getElementById('view').innerText.trim().length") > 20 and not c.js("SJ.find('#view .panel[role=alert]').length")
                except TimeoutError:
                    ok = False
                r.check(f"{v} works without network", ok, c.text("#view")[:120], OWNER[mod], "major", f"#/{d}/{v}", r.shot(c, f"6-offline-{v}"), needs=(mod,))
            c.goto(f"#/{d}/{other}")
            time.sleep(1)
            txt = c.text("#view")
            r.check("an adventure that is not kept says so kindly, with a way back", len(txt) > 30 and c.js(f"SJ.find('#view a[href^=\"#/{d}\"]').length") > 0 and "undefined" not in txt, txt[:150], "W1", "major", f"#/{d}/{other}", r.shot(c, "7-not-kept"))
            c.forget()
            # ---- a new version
            c.back()
            p = os.path.join(myapp, "css", "tokens.css")
            open(p, "a", encoding="utf-8").write("\n:root{--sj-e2e:2}\n")
            from lib import reseal
            new = reseal(myapp)
            c.goto(f"#/{d}/")
            c.reload()
            try:
                c.wait("SJ.find('.toast[data-id=update] button').length", 25)
                toast = True
            except TimeoutError:
                toast = False
            r.check("a new version is offered", toast, f"version {new}", "W4", "critical", f"#/{d}/", r.shot(c, "8-update"))
            if toast:
                why = c.press(".toast[data-id=update] button.do")
                try:
                    c.wait("getComputedStyle(document.documentElement).getPropertyValue('--sj-e2e').trim()==='2'&&document.documentElement.dataset.ready", 20)
                    ok = True
                except TimeoutError:
                    ok = False
                r.check("Reload brings the new version", ok, why, "W4", "critical", f"#/{d}/")
                time.sleep(1)
                c.goto(f"#/{d}/{ep}/p10")
                time.sleep(0.8)
                r.check("notes survive the update", c.js(val) == "scritto senza rete", c.js(val), "W2", "critical", f"#/{d}/{ep}", r.shot(c, "9-after-update"), needs=("store", "notes"))
                c.cut()
                c.reload()
                miss = c.load_all_pictures(20)
                r.check("the kept adventure still works offline after the update", c.exists(f".book[data-ep='{ep}']") and not miss, miss[:3], "W4", "critical", f"#/{d}/{ep}")
                c.back()
    finally:
        mine.down()
        shutil.rmtree(own, ignore_errors=True)


# --------------------------------------------------------------------------------------------------------------- notes
DB = """(async()=>{const db=await new Promise((a,b)=>{const r=indexedDB.open('stemjourney');r.onsuccess=()=>a(r.result);r.onerror=()=>b(r.error)});
const all=s=>new Promise(a=>{const r=db.transaction(s).objectStore(s).getAll();r.onsuccess=()=>a(r.result)});const o={};for(const n of await all('notes'))o[n.ep+'|'+n.fid]=n.value;db.close();return o})()"""
PAINT = """(f=>{const c=[...document.querySelectorAll(`figure[data-fid="${f}"] canvas`)][0];if(!c||!c.width)return 0;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=16)if(d[i]>20)n++;return n})"""


def paper(c):
    """the place where a stroke lands now: x, y, width, height on the screen"""
    c.wait("SJ.find('.fig-stage.inking').length", 6)
    time.sleep(0.4)
    return c.js("(()=>{const l=SJ.find('dialog[open] .fig-stage.inking');const e=(l.length?l:SJ.find('.fig-stage.inking'))[0];let r=e.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight-60&&!l.length){e.scrollIntoView({block:'center',behavior:'instant'});r=e.getBoundingClientRect()}"
                "const v=(e.closest('.st-area')||e.closest('.fig-scroll')||e).getBoundingClientRect();const x=Math.max(r.left,v.left,0),y=Math.max(r.top,v.top,0);return [x,y,Math.min(r.right,v.right,innerWidth)-x,Math.min(r.bottom,v.bottom,innerHeight)-y]})()")


def wave(b, n=40, a=0.2, x0=0.15, x1=0.85, y=0.5):
    import math
    return [(b[0] + b[2] * (x0 + (x1 - x0) * i / (n - 1)), b[1] + b[3] * (y + a * math.sin(i / 3))) for i in range(n)]


def strokes(v):
    return len(v.get("strokes", [])) if isinstance(v, dict) else 0


def notes(r, device, site, app, opt):
    if not r.built("notes", "store") or not os.path.exists(os.path.join(app, "js", "ink.js")):
        r.add("not-built", "notes, ink and colouring", "", "W2")
        return
    ep, W2 = "DY-1", dict(owner="W2")
    js = data(app, "en", ep + ".json")
    f = {}
    for b, sec, _ in blocks(js):
        for m in re.finditer(r'data-nf="([^"]+)" data-nk="(\w+)"', json.dumps(b.get("html", "")).replace('\\"', '"')):
            f.setdefault(m.group(2), m.group(1))
        if b["t"] == "lines":
            f.setdefault("lines", b["nf"])
        if b["t"] == "fig" and b.get("ticks"):
            f.setdefault("tick", b["ticks"][0]["id"])
        if b["t"] == "fig" and b.get("draw") == "open":
            f.setdefault("open", b["id"])
    page = lambda fid: fid.split(".")[0]  # noqa: E731
    down = os.path.join(os.path.dirname(site.folder), f"downloads-{device}")
    os.makedirs(down, exist_ok=True)
    route = f"#/en/{ep}"
    with Human(device, site) as c:
        db = lambda: c.js(DB)  # noqa: E731
        c.goto(f"{route}/{page(f['blank'])}")
        time.sleep(1)
        # a finger on a picture still scrolls the page
        y = c.js("scrollY")
        c.js("document.querySelector('figure[data-ink] .fig-stage').scrollIntoView({block:'center',behavior:'instant'})")
        y = c.js("scrollY")
        w, h = c.size
        q = c.js("(()=>{const r=document.querySelector('figure[data-ink] .fig-stage').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
        c.swipe(q[0], q[1], q[0], max(5, q[1] - 200))
        r.check("a finger on a picture scrolls the page", c.js("scrollY") > y + 60, f"{y} -> {c.js('scrollY')}", sev="major", route=route, **W2)
        # type
        box = f"[data-nf='{f['blank']}'] textarea,[data-nf='{f['blank']}'] input"
        why = c.press(box)
        c.type("the middle one, 45")
        time.sleep(0.2)
        r.check("type in a blank", why is None and c.js(f"document.querySelector(\"{box}\").value") == "the middle one, 45", why, sev="critical", route=route, shot=r.shot(c, "1-typed"), **W2)
        cut = c.js(f"(()=>{{const e=document.querySelector(\"{box}\");return [e.scrollWidth,e.clientWidth,e.scrollHeight,e.clientHeight]}})()")
        r.check("the blank grows with the words", cut[0] <= cut[1] + 2 and cut[2] <= cut[3] + 4, cut, sev="major", route=route, **W2)
        c.js("document.activeElement.blur()")
        # tick
        c.goto(f"{route}/{page(f['tick'])}")
        tk = f"[data-nf='{f['tick']}'] button,[data-nf='{f['tick']}'] input"
        why = c.press(tk)
        if c.exists("dialog.viewer[open]"):          # boxes too small for a finger open the large picture: tick there, close, and it is ticked on the page
            why = c.press(f"dialog.viewer [data-nf='{f['tick']}'] button")
            r.shot(c, "2-tick-large")
            c.press(".viewer-bar button:last-child")
        r.check("tick a box of a picture", why is None and c.js(f"(e=>e.getAttribute('aria-checked')==='true'||e.checked)(document.querySelector(\"{tk}\"))"), why, sev="critical", route=route, shot=r.shot(c, "2-tick"), **W2)
        # lines: words, then by hand
        c.goto(f"{route}/{page(f['lines'])}")
        ln = f"[data-nf='{f['lines']}'] textarea"
        why = c.press(ln)
        c.type("First guess: far.\nThen we saw it was wrong!")
        c.js("document.activeElement.blur()")
        time.sleep(0.3)
        why = why or c.press(f"[data-nf='{f['lines']}'] .nf-tohand")
        try:
            b = paper(c)
            c.drag(wave(b))
            c.drag(wave(b, 12, 0.05, 0.2, 0.5, 0.75))
            time.sleep(0.5)
            r.shot(c, "3-by-hand")
            why = c.press(".it-done")
        except TimeoutError as e:
            why = f"{why} {e}"
        time.sleep(0.5)
        v = db().get(f"{ep}|{f['lines']}.hw")
        r.check("write by hand with a finger", why is None and strokes(v) == 2, f"{why} strokes {strokes(v)}", sev="critical", route=route, shot=r.shot(c, "4-hand-done"), **W2)
        # the open picture: a pen on the tablet draws at once; on the phone tap the button
        c.goto(f"{route}/{page(f['open'])}")
        c.js(f"document.querySelector('figure[data-fid=\"{f['open']}\"]').scrollIntoView({{block:'center',behavior:'instant'}})")
        time.sleep(0.6)
        why, kind = None, "touch"
        if device == "tab":
            kind = "pen"
            b = c.js(f"(()=>{{const r=document.querySelector('figure[data-fid=\"{f['open']}\"] .fig-stage').getBoundingClientRect();return [r.x,Math.max(r.y,80),r.width,Math.min(r.bottom,innerHeight-20)-Math.max(r.y,80)]}})()")
        else:
            why = c.press(f"figure[data-fid='{f['open']}'] .ink-open")
            b = paper(c)
        c.js("window.__f=[];(function t(a){__f.push(a);window.__on!==0&&requestAnimationFrame(t)})(performance.now())")
        t0 = time.time()
        c.drag(wave(b, 300, 0.3), kind, 0.7)
        dt = time.time() - t0
        gaps = c.js("(()=>{window.__on=0;const g=__f.slice(1).map((x,i)=>x-__f[i]);return [g.length,Math.max(...g)]})()")
        time.sleep(0.5)
        v = db().get(f"{ep}|{f['open']}")
        r.check(f"draw on a picture with a {'pen' if kind == 'pen' else 'finger'}", why is None and strokes(v) == 1, f"{why} strokes {strokes(v)}", sev="critical", route=route, shot=r.shot(c, "5-drawn"), **W2)
        r.check(f"a stroke of 300 points keeps up ({dt:.1f} s, {gaps[0]} frames, longest gap {gaps[1]:.0f} ms)", gaps[1] < 250, f"longest gap {gaps[1]:.0f} ms", sev="minor", route=route, **W2)
        if kind == "pen":      # the pressure of the pen makes the line
            ps = {round(p, 1) for s in (v or {}).get("strokes", []) for p in s["p"][2::3]}
            r.check("the pressure of the pen is used", bool(ps) and max(ps) > 0.55, ps, sev="minor", route=route, **W2)
        # undo and redo
        if c.visible(".it-b.undo"):
            c.press(".it-b.undo")
            time.sleep(0.6)
            a = strokes(db().get(f"{ep}|{f['open']}"))
            c.press(".it-b.redo")
            time.sleep(0.6)
            z = strokes(db().get(f"{ep}|{f['open']}"))
            r.check("undo and redo", a == 0 and z == 1, f"{a}, {z}", sev="major", route=route, **W2)
            for x in ("[data-nav]",):
                pass
            report(r, c, [x for x in c.js("SJ.targets()") if "it-" in x["el"] or "ink" in x["el"]], route + " drawing", "W2", limit=6)
            c.press(".it-done")
        else:
            r.check("the drawing tools are there while drawing", False, "no undo button", sev="major", route=route, **W2)
        time.sleep(0.4)
        # colour a panel of the comic
        c.goto(f"{route}/panel-1")
        time.sleep(1)
        why = c.press("figure[data-fid=panel-1] .ink-pen")
        try:
            b = paper(c)
            why = why or c.press(".it-b[data-tool=fill]") or c.press(".it-b.col:nth-of-type(5)")
            time.sleep(0.3)
            b = paper(c)
            if c.visible(".it-b.finger[aria-pressed=false]"):      # a pen was used before: the finger is off until this button is on
                c.tap(x=b[0] + b[2] * .5, y=b[1] + b[3] * .3)
                time.sleep(0.9)
                r.check("after the pen, a finger can still colour an area with the paint bucket", bool((db().get(f"{ep}|panel-1") or {}).get("fills")), "one use of the pen turns every finger off until the hand button is found; a tap with the paint bucket does nothing and says nothing", sev="minor", route=route, shot=r.shot(c, "6-finger-off"), **W2)
                c.press(".it-b.finger")
            for (x, y) in ((.5, .3), (.3, .15), (.75, .55), (.5, .8), (.15, .5)):
                c.tap(x=b[0] + b[2] * x, y=b[1] + b[3] * y)
                time.sleep(0.9)
                v = db().get(f"{ep}|panel-1") or {}
                if v.get("fills"):
                    break
            r.shot(c, "6-coloured")
            why = why or c.press(".it-done")
        except TimeoutError as e:
            why, v = f"{why} {e}", {}
        r.check("colour a comic panel with a tap", why is None and bool(v.get("fills")), f"{why} {len(v.get('fills', []))} areas", sev="critical", route=route, shot=r.shot(c, "7-coloured-done"), **W2)
        time.sleep(0.8)
        full = db()
        r.check("everything is stored", {f"{ep}|{x}" for x in (f["blank"], f["tick"], f["lines"], f["lines"] + ".hw", f["open"], "panel-1")} <= set(full), sorted(full), sev="critical", route=route, **W2)

        def still(when, d="en", cc=None):
            cc = cc or c
            rt = f"#/{d}/{ep}"
            cc.goto(f"{rt}/{page(f['blank'])}")
            time.sleep(1)
            got = [cc.js(f"document.querySelector(\"{box}\").value") == "the middle one, 45", cc.js(f"document.querySelector(\"{ln}\").value").startswith("First guess")]
            got.append(cc.js(f"(e=>e.getAttribute('aria-checked')==='true'||e.checked)(document.querySelector(\"{tk}\"))"))
            for x in (f["open"], f["lines"] + ".hw", "panel-1"):
                cc.js(f"document.querySelector('figure[data-fid=\"{x}\"]')?.scrollIntoView({{block:'center',behavior:'instant'}})")
                try:
                    cc.wait(f"{PAINT}('{x}')>5", 6)
                    got.append(True)
                except TimeoutError:
                    got.append(False)
                if x == f["open"]:
                    s = r.shot(cc, "8-" + re.sub(r"\W+", "-", when))
            names = ("blank", "lines", "tick", "drawing", "handwriting", "coloured panel")
            r.check(f"notes and drawings are there {when}", all(got), "missing: " + ", ".join(n for n, g in zip(names, got) if not g), sev="critical", route=rt, shot=s, **W2)
        c.reload()
        still("after a reload")
        if ready(app, "it", ep):
            c.goto("#/en/settings")
            time.sleep(0.8)
            c.press_words("Italiano", "label")
            time.sleep(1.2)
            still("after a switch to Italian", "it")
        else:
            r.add("not-built", "language switch with notes: Italian data", "", "W1")
        # the notebook
        c.goto("#/en/notes")
        time.sleep(1.5)
        c.settle()
        t = c.text("#view")
        r.check("the notebook shows the notes", "the middle one, 45" in t and "First guess" in t, t[:200], sev="critical", route="#/en/notes", shot=r.shot(c, "9-notebook"), needs=("notebook",), **W2)
        n = c.js("document.querySelectorAll('.nb-pic').length")
        r.check("the notebook shows the drawings", n >= 4, f"{n} pictures", sev="major", route="#/en/notes", needs=("notebook",), **W2)
        report(r, c, c.js("SJ.hscroll()") + [x for x in c.js("SJ.text()") if x["kind"] != "picture words too small"], "#/en/notes with notes", "W2", limit=20)
        r.shot(c, "9-notebook-full", full=True)
        # a copy as a file
        c._send("Browser.setDownloadBehavior", behavior="allow", downloadPath=down)
        why = c.press_words("^Save a copy", "#view button")
        end, got = time.time() + 12, []
        while time.time() < end and not got:
            got = [x for x in glob.glob(os.path.join(down, "*.json"))]
            time.sleep(0.2)
        r.check("save a copy of the notes", bool(got), why, sev="critical", route="#/en/notes", shot=r.shot(c, "10-copy"), **W2)
        # a second child starts with an empty page
        c.press("#nav [data-nav=child]")
        time.sleep(0.6)
        why = c.press_words("^Add a child", "button")
        time.sleep(0.6)
        c.press("#nt-name")
        c.type("Leo")
        r.shot(c, "11-add-child")
        why = why or c.press_words("^Save$", "dialog button,[role=dialog] button")
        time.sleep(0.8)
        r.shot(c, "12-children")
        if c.visible("#overlay [role=dialog]"):
            c.press_words("^(Done|Close|OK)", "#overlay button")
        c.goto(f"{route}/{page(f['blank'])}")
        time.sleep(0.8)
        val = c.js(f"document.querySelector(\"{box}\").value")
        r.check("a new child has an empty page", val == "" and why is None, f"{why} sees {val!r}", sev="critical", route=route, **W2)
        c.press("#nav [data-nav=child]")
        time.sleep(0.6)
        why = c.press_words("^Go on as", "button")
        time.sleep(1)
        if c.visible("#overlay [role=dialog]"):
            c.press_words("^(Done|Close|OK)", "#overlay button")
            time.sleep(0.4)
        val = c.js(f"document.querySelector(\"{box}\").value")
        r.check("the first child's notes come back", val == "the middle one, 45", f"{why} sees {val!r}", sev="critical", route=route, **W2)
        r.noproblems(c, "notes", route)
    if not got:
        return
    with Human(device, site) as c:      # another device
        c.goto("#/en/notes")
        time.sleep(0.8)
        root = c.cdp("DOM.getDocument")["root"]["nodeId"]

        def give(path):
            root = c.cdp("DOM.getDocument")["root"]["nodeId"]
            n = c.cdp("DOM.querySelector", nodeId=root, selector="#view input[type=file]")["nodeId"]
            c.cdp("DOM.setFileInputFiles", nodeId=n, files=[path])
            time.sleep(1)
        bad = os.path.join(down, "wrong.txt")
        open(bad, "w").write("{\"hello\": 1}")
        give(bad)
        r.check("a wrong file is refused with kind words", c.visible("dialog[open],[role=dialog]"), "", sev="major", route="#/en/notes", shot=r.shot(c, "13-wrong-file"), **W2)
        c.press_words("^OK", "dialog button,[role=dialog] button")
        time.sleep(0.4)
        give(got[0])
        r.shot(c, "14-import")
        why = c.press_words("^Open them", "dialog button,[role=dialog] button")
        time.sleep(1.5)
        c.press_words("^OK", "dialog button,[role=dialog] button")
        time.sleep(0.5)
        new = c.js(DB)
        r.check("a copy opened on another device gives the same notes", why is None and new == full, f"{why} {len(new)} of {len(full)}; differ: {[k for k in full if new.get(k) != full[k]][:5]}", sev="critical", route="#/en/notes", shot=r.shot(c, "15-imported"), **W2)
        still("on the other device", cc=c)
        r.noproblems(c, "import", "#/en/notes")


# -------------------------------------------------------------------------------------------------------------- layout
def layout(r, device, site, app, opt):
    """a very narrow screen, and the largest words"""
    with Human(device, site) as c:
        for name, w, h, zoom in (("320 px", 320, 640, 1), ("words x1.5", *c.size, 1.5)):
            c.cdp("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=2, mobile=True)
            c.goto("#/en/")
            c.js(f"localStorage.setItem('sj.zoom','{zoom}')")
            c.reload()
            for v in ("", "map", "notes", "settings", "safety", "DY-1", "DY-1/comic-1", "DY-1/do-2", "MS-1", "MC+2"):
                route = f"#/en/{v}"
                c.goto(route)
                time.sleep(0.6)
                c.load_all_pictures()
                who = OWNER.get({"": "home", "notes": "notebook"}.get(v, v), "W1")
                r.shot(c, f"{name}-{v or 'home'}".replace(" ", "-").replace("/", "-"))
                bad = c.js("SJ.hscroll()") + [x for x in c.js("SJ.text(document.body)") if x["kind"] in ("text cut off", "text over text", "picture words too small")]
                report(r, c, bad, f"{route} ({name})", who, limit=8)
                if not bad:
                    r.check(f"fits at {name}", True, route=route)
        r.noproblems(c, "layout")


def slow(r, device, site, app, opt):
    """a slow phone, an adventure opened directly (a link, a QR code): its fields come in late, and no table may run off the screen or widen the page"""
    d, eps = opt
    for ep in eps:
        with Human(device, site) as c:
            c.cdp("Emulation.setCPUThrottlingRate", rate=4)
            c.goto(f"#/{d}/{ep}", timeout=40)
            time.sleep(2.5)
            bad = c.js("SJ.cut()") + c.js("SJ.hscroll()")
            w = c.js("[innerWidth,document.documentElement.scrollWidth,Math.round(document.getElementById('nav').getBoundingClientRect().right)]")
            r.check("tables stay on the screen of a slow phone", not bad and w[1] <= w[0] + 1 and w[2] <= w[0] + 1, f"{w} " + "; ".join(f"{b['el']} {b['d']}" for b in bad[:3]), "W1", "critical", f"#/{d}/{ep}", r.shot(c, f"{d}-{ep}") if bad else "")


def places(r, device, site, app, opt):
    """Back returns to the place left; a table is the same table in both ways of reading; yes or no can be ringed; a card is ticked by its picture; pictures open large"""
    with Human(device, site) as c:
        c.goto("#/en/OP-3")
        c.js("scrollTo(0,document.querySelector('#p2 a[href*=step-]').getBoundingClientRect().top+scrollY-300)")
        time.sleep(0.5)
        y = c.js("scrollY")
        why = c.press("#p2 a[href*=step-]")
        time.sleep(0.8)
        y1 = c.js("scrollY")
        c.js("history.back()")
        time.sleep(0.9)
        r.check("Back after a link returns to the place left", why is None and abs(c.js("scrollY") - y) < 8 and abs(y1 - y) > 400, f"{why or ''} {y} -> {y1} -> {c.js('scrollY')}", "W1", "major", "#/en/OP-3/p2")
        why = c.press("#p9 .nf-opt")
        on = c.js("document.querySelector('#p9 .nf-opt').getAttribute('aria-checked')")
        c.goto("#/de/OP-3/p9")
        time.sleep(0.4)
        r.check("yes or no can be ringed, in every language", why is None and on == "true" and c.js("document.querySelector('#p9 .nf-opt').getAttribute('aria-checked')") == "true", f"{why or ''} {on}", "W1", "major", "#/en/OP-3/p9")
        n = c.js("document.querySelectorAll('#p10 [data-nk=check] button').length")
        r.check("OP-3 page 10 has its three boxes", n >= 3, n, "W1", "critical", "#/de/OP-3/p10")
        c.goto("#/en/DY-1/p9")
        why = c.press("#p9 .table-box textarea")
        c.type("17")
        c.js("document.activeElement.blur()")
        time.sleep(0.4)
        c.goto("#/en/DY-1/do-21")
        time.sleep(0.6)
        v = c.js("document.querySelector('.do-stage .table-box textarea')?.value")
        r.check("the table beside a step is the child's own table", why is None and v == "17", f"{why or ''} shows {v!r}", "W1", "critical", "#/en/DY-1/do-21", r.shot(c, "table-live"))
        c.goto("#/en/DY-1/p6")
        why = c.press("#p6 .choice .fig-stage")
        r.check("a tap on a guess picture ticks its box", why is None and c.js("document.querySelector('#p6 .choice .nf-tick').getAttribute('aria-checked')") == "true", why, "W1", "minor", "#/en/DY-1/p6")
        c.goto("#/en/DY-1/p2")
        why = c.press("#p2 .fig .fig-stage")
        r.check("a tap on a picture opens it on the whole screen", why is None and c.exists("dialog.viewer[open]"), why, "W1", "major", "#/en/DY-1/p2", r.shot(c, "viewer"))
        px = c.js("(()=>{const t=document.querySelector('.viewer svg.fig-text text');return t?parseFloat(getComputedStyle(t).fontSize)*t.getScreenCTM().d:0})()")
        r.check("its words are large there", px >= 16, f"{px:.1f} px", "W1", "major", "#/en/DY-1/p2")
        r.noproblems(c, "places")


ALL = {"places": (places, [None]), "slow": (slow, [("en", ["LO-1", "MA-3", "MA-1", "MC-3"]), ("en", ["AC-1", "AC-3", "BI-3", "BI-4"]), ("en", ["DY-5", "EM-2", "FL-4", "FL-5"]), ("de", ["AC-1", "CH-2", "PL-2", "LO-2"]), ("fr", ["FL-5", "DY-2", "OP-3", "MS-2"])]), "layout": (layout, [None]), "notes": (notes, [None]), "firstrun": (firstrun, [None]), "map": (mapview, [None]), "offline": (offline, [None]),
       "modes": (modes, [(d, k) for d in ("en", "it") for k in range(6)]), "crawl": (crawl, DIRS), "read": (read, READ), "a11y": (a11y, [None])}
DEVICES = {"slow": ["phone"], "read": ["tab", "phone", "phone-land"]}


def wanted(name, device, opt):
    """step and comic modes: English on both devices, Italian on the phone and a third of it on the tablet"""
    return not (name == "modes" and device == "tab" and opt[0] == "it" and opt[1] > 1)
