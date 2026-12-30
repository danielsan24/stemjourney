#!/usr/bin/env python3
"""Build the family site into site/ from data (site-src/episodes.json), words (site-src/strings/<lang>.yaml),
the safety texts and the release manifest (release/assets.json).

    python tools/site/build_site.py            write site/
    python tools/site/build_site.py --check    fail if site/ differs from what the sources generate

Rules kept here: every visible sentence comes from a strings file or from judged booklet text; every link is relative
(the 404 page sets a base); every download name must be in release/assets.json; no script, no external request.
Generated, never edited by hand: everything in site/ except site/qr/ and site/q/ (tools/qr/make_qr.py) and site/app/ (the
tablet and phone app, tools/app/build_app.py).
Needs: PyYAML and markdown (requirements.txt). Output is deterministic (no dates, sorted keys).
"""
import argparse, html, json, os, posixpath, re, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "site-src")
OUT = os.path.join(ROOT, "site")

import yaml  # noqa: E402
import markdown  # noqa: E402


def die(msg):
    sys.exit(f"build_site: {msg}")


def load_yaml(p):
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)


def strkeys(x):
    if isinstance(x, dict):
        return {str(k): strkeys(v) for k, v in x.items()}
    return x


class Strings:
    def __init__(self, path):
        self.path = path
        self.d = strkeys(load_yaml(path))

    def raw(self, key):
        cur = self.d
        for part in key.split("."):
            if not isinstance(cur, dict) or part not in cur:
                die(f"{os.path.basename(self.path)}: missing key {key}")
            cur = cur[part]
        if not isinstance(cur, str):
            die(f"{os.path.basename(self.path)}: key {key} is not a text")
        return cur

    def __call__(self, key, **kw):
        t = self.raw(key)
        if "{" in t:
            kw.setdefault("fitgauge", (self.d.get("term") or {}).get("fitgauge", ""))
        try:
            return t.format(**kw) if kw or "{" in t else t
        except (KeyError, IndexError) as e:
            die(f"{os.path.basename(self.path)}: key {key} uses {e} which the generator does not give")


def flat_keys(d, prefix=""):
    out = []
    for k, v in d.items():
        if isinstance(v, dict):
            out += flat_keys(v, prefix + k + ".")
        else:
            out.append(prefix + k)
    return out


NB_UNIT = re.compile(r"(?<=\d) (?=(?:min|mm|cm|ml|kB|MB|ko|Mo|Go|GB|EUR|\u20ac|h|g|m|in)(?![\w]))")


def esc(s):
    """escape for HTML; a number never parts from its unit (no-break space)"""
    return NB_UNIT.sub("\u00a0", html.escape(s, quote=True))


# ---------------------------------------------------------------- context

class Ctx:
    def __init__(self):
        self.cfg = load_yaml(os.path.join(SRC, "site.yaml"))
        self.qr = load_yaml(os.path.join(SRC, "qr_addresses.yaml"))
        self.langs = self.cfg["languages"]
        self.by_dir = {l["dir"]: l for l in self.langs}
        self.repo = self.cfg["repo"]
        self.data = json.load(open(os.path.join(SRC, "episodes.json"), encoding="utf-8"))
        self.strings = {l["dir"]: Strings(os.path.join(SRC, "strings", l["dir"] + ".yaml")) for l in self.langs}
        am = os.path.join(ROOT, "release", "assets.json")
        if not os.path.exists(am):
            die("release/assets.json is missing (made by the assets tool); the site cannot name its downloads without it")
        self.assets = {a["name"]: a for a in json.load(open(am, encoding="utf-8"))["assets"]}
        self.missing_ok = set(self.cfg.get("known_missing") or [])
        qi = os.path.join(OUT, "qr", "index.json")
        if not os.path.exists(qi):
            die("site/qr/index.json is missing: run tools/qr/make_qr.py first")
        self.qrinfo = {q["code"]: q for q in json.load(open(qi, encoding="utf-8"))}
        self.repo_url = f"https://github.com/{self.repo}"
        self.report_form = self.cfg.get("report_form") or ""
        self.issue_url = f"{self.repo_url}/issues/new?template=built-it.yml"
        self.dl_base = f"{self.repo_url}/releases/latest/download/"

    def asset(self, kind, lang=None, **kw):
        """(url, bytes) of a named download, or None if it is a known gap. Dies on a name the manifest does not list."""
        pat = self.cfg["assets"][kind]
        if lang is not None:
            kw.setdefault("locale", lang["locale"])
            kw.setdefault("paper", lang["map_paper"])
            kw.setdefault("paper2", lang["map2_paper"])
        name = pat.format(**kw)
        if name not in self.assets:
            if name in self.missing_ok:
                return None
            die(f"download name {name!r} ({kind}) is not in release/assets.json")
        return self.dl_base + name, self.assets[name]["bytes"]


def num(x, dec, digits=0):
    s = f"{x:.{digits}f}"
    if digits and "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", dec)


def size_text(n, S, dec):
    if n >= 1_000_000:
        v = n / 1_000_000
        return f"{num(v, dec, 1 if v < 100 else 0)}\u00a0{S('units.mb')}"
    return f"{num(round(n / 1000), dec)}\u00a0{S('units.kb')}"


def jpeg_size(path):
    b = open(path, "rb").read()
    i = 2
    while i < len(b):
        if b[i] != 0xFF:
            i += 1
            continue
        m = b[i + 1]
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            h, w = struct.unpack(">HH", b[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    die(f"no size in {path}")


# ---------------------------------------------------------------- page pieces

def rel(frm, to):
    """relative link from page `frm` (a path under site/, e.g. 'it/index.html') to `to` ('qr/it.png', 'it/', '')"""
    frm_dir = posixpath.dirname(frm)
    r = posixpath.relpath(to or ".", frm_dir or ".")
    if to.endswith("/") or to == "":
        r = (r if r != "." else "") + ("/" if r != "." else "")
        if r == "":
            r = "./"
    return r


def head(c, S, lang_attr, title, path, desc, alternates=None, base=None):
    css = rel(path, "style.css")
    out = ['<!doctype html>', f'<html lang="{esc(lang_attr)}">', '<head>', '<meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           '<meta name="color-scheme" content="light dark">']
    if base:
        out.append(f'<base href="{esc(base)}">')
        css = "style.css"
    out += [f'<title>{esc(title)}</title>', f'<meta name="description" content="{esc(desc)}">',
            f'<link rel="stylesheet" href="{css}">']
    for hl, href in (alternates or []):
        out.append(f'<link rel="alternate" hreflang="{esc(hl)}" href="{esc(href)}">')
    out.append('</head>')
    return "\n".join(out)


def foot(c, S, path, lang=None):
    """footer on every page"""
    def a(href, text, extra=""):
        return f'<a href="{esc(href)}"{extra}>{esc(text)}</a>'
    items = []
    sl = lang or c.by_dir["en"]
    items.append(a(rel(path, f"{sl['dir']}/safety/"), S("footer.safety")))
    items.append(a(rel(path, "qr/"), S("footer.qr")))
    others = [l for l in c.langs if l is not lang]
    lis = "".join('<li><a href="%s" lang="%s" hreflang="%s">%s</a></li>' % (esc(rel(path, l["dir"] + "/")), esc(l["lang"]), esc(l["lang"]), esc(l["name"]))
                  for l in others)
    main = "".join(f"<li>{x}</li>" for x in items)
    return (f'<footer class="foot"><div class="wrap">'
            f'<nav aria-label="{esc(S("footer.languages"))}"><ul>{main}</ul>'
            f'<p class="muted">{esc(S("footer.languages"))}</p><ul>{lis}</ul></nav>'
            f'<ul><li>{a(c.repo_url, S("footer.licence"))}</li>'
            f'<li>{a(c.repo_url, S("footer.developers"))}</li></ul>'
            f'<p class="muted">{esc(S("footer.no_tracking"))}</p>'
            f'</div></footer>')


def top(c, S, path, lang_attr_home="../"):
    return (f'<a class="skip" href="#main">{esc(S("nav.skip"))}</a>'
            f'<header class="top"><div class="wrap"><a href="{esc(rel(path, ""))}">{esc(S("site.name"))}</a></div></header>')


def qr_block(c, S, path, code, lang, h="h2", with_title=True, title_text=None):
    info = c.qrinfo[code]
    png, svg, card = f"qr/{code}.png", f"qr/{code}.svg", f"qr/card-{code}.pdf"
    for f in (png, svg, card):
        if not os.path.exists(os.path.join(OUT, f)):
            die(f"site/{f} is missing: run tools/qr/make_qr.py")
    px = info["png_px"] // 3          # CSS pixels at 3 device pixels per dot: 6 CSS px per module, never smoothed
    out = []
    if with_title:
        out.append(f'<{h}>{esc(title_text or S("share.title"))}</{h}>')
    out.append(f'<div class="panel"><div class="qrbox"><img src="{esc(rel(path, png))}" width="{px}" height="{px}" alt="{esc(S("share.alt"))}"></div>'
               f'<p class="addr"><span class="muted">{esc(S("share.address"))}</span><br>{esc(info["address"]).replace("/", "/<wbr>")}</p>'
               f'<p><a class="btn alt" href="{esc(rel(path, svg))}" download>{esc(S("button.qr_svg"))}</a>'
               f'<a class="btn alt" href="{esc(rel(path, png))}" download>{esc(S("button.qr_png"))}</a>'
               f'<a class="btn alt" href="{esc(rel(path, card))}">{esc(S("button.card"))}</a></p></div>')
    return "".join(out), px


def btn(url, text, alt=False, extra=""):
    return f'<a class="btn{" alt" if alt else ""}" href="{esc(url)}"{extra}>{esc(text)}</a>'


# ---------------------------------------------------------------- pages

def app_url(path, d, ep=""):
    """the tablet and phone app (site/app/, tools/app/build_app.py): its library, or one adventure"""
    return f'{rel(path, "app/")}#/{d}/{ep}'


def lines_in_all_languages(c, key):
    """(lang, text) for each language, an identical text of a later language shown once"""
    seen, out = set(), []
    for l in c.langs:
        t = c.strings[l["dir"]](key)
        if t in seen:
            continue
        seen.add(t)
        out.append((l, t))
    return out


def chooser_page(c, path="index.html", base=None, not_found=False):
    S = c.strings["en"]
    alts = [(l["lang"], rel(path, l["dir"] + "/")) for l in c.langs] if not base else []
    h = head(c, S, "en", S("site.name"), path, S("site.description"), alts, base)
    links = "".join(
        f'<li><a class="btn" href="{esc(l["dir"] + "/" if base else rel(path, l["dir"] + "/"))}" lang="{esc(l["lang"])}" hreflang="{esc(l["lang"])}">{esc(l["name"])}</a></li>'
        for l in c.langs)
    if not_found:
        paras = "".join(f'<p class="lead" lang="{esc(l["lang"])}"><strong>{esc(c.strings[l["dir"]]("notfound.title"))}</strong><br>{esc(c.strings[l["dir"]]("notfound.line"))}</p>'
                        for l, _ in lines_in_all_languages(c, "notfound.title"))
    else:
        paras = "".join(f'<p class="lead" lang="{esc(l["lang"])}">{esc(t)}</p>' for l, t in lines_in_all_languages(c, "chooser.line"))
    app = "" if not_found else ('<div class="panel"><ul class="jump">'
                                + "".join(f'<li><a href="{esc(app_url(path, l["dir"]))}" lang="{esc(l["lang"])}" hreflang="{esc(l["lang"])}">{esc(t)}</a></li>'
                                          for l, t in lines_in_all_languages(c, "app.title")) + "</ul></div>")
    tp = top_base(c, S) if base else top(c, S, path)
    body = (f'<body>{tp}<main id="main" class="wrap">'
            f'<h1>{esc(S("site.name"))}</h1>{paras}'
            f'<ul class="chooser">{links}</ul>{app}</main>{foot(c, S, path if not base else "index.html")}</body></html>')
    if base:
        body = body.replace('href="../', 'href="')
    return h + "\n" + body + "\n"


def top_base(c, S):
    return (f'<a class="skip" href="#main">{esc(S("nav.skip"))}</a>'
            f'<header class="top"><div class="wrap"><a href="./">{esc(S("site.name"))}</a></div></header>')


def episodes_for(c, lang):
    return c.data["languages"][lang["dir"]]["episodes"]


def field(c, S, lang, ep, f):
    v = ep["fields"][f]
    if v is None:
        e = (S.d.get("episodes") or {}).get(ep["id"], {})
        if f not in e:
            die(f"strings/{lang['dir']}.yaml: missing episodes.{ep['id']}.{f} (collect.py --sync-strings adds it)")
        v = e[f]
    return v


def band_text(bands, S):
    return S("units.ages_sep").join(b.replace("-", "–") for b in bands)


def extra_anchor(i):
    return i.replace("+", "-plus-")       # the same spelling as the download names (tools/release_assets.py asset_id)


def more_like_this(c, S, lang, path, ep):
    """links from a Core adventure to the extras that branch from it; the extras are in English only"""
    xs = [x for x in c.data["extras"] if x["branches_from"] == ep["id"]]
    if not xs:
        return ""
    note = "" if lang["dir"] in ("en", "en-us") else f' <span class="muted">{esc(S("extras.in_english"))}</span>'
    items = "".join(f'<li><a href="{esc(rel(path, "en/extras/"))}#{extra_anchor(x["id"])}" lang="en" hreflang="en">{esc(x["title"])}</a>{note}</li>' for x in xs)
    return f'<div class="more"><h4>{esc(S("extras.more"))}</h4><ul>{items}</ul></div>'


def card_pictures():
    """{id: (src under site/app/, width, height)}: the cover drawing of each card, for a small picture in the list. The app's
    build (make app) has drawn it, so the site keeps no second copy; its labels are left out there, so it is never shown large."""
    p = os.path.join(OUT, "app", "data", "index.json")
    if not os.path.exists(p):
        die("site/app/data/index.json is missing: run make app first (the extras page shows its pictures)")
    xs = json.load(open(p, encoding="utf-8"))["editions"]["en"]["extras"]
    return {x["id"]: (x["cover"]["src"], round(x["cover"]["vb"][2]), round(x["cover"]["vb"][3])) for x in xs if x.get("cover")}


def extras_page(c):
    """en/extras/: every activity card, by topic, then from easy to hard; closed cards, as the adventures on the language pages.
    English only, so its words are only in strings/en.yaml (extras_page.*)."""
    lang = c.by_dir["en"]
    S, d, dec = c.strings["en"], "en", lang["decimal"]
    X = lambda k, **kw: S("extras_page." + k, **kw)
    path = "en/extras/index.html"
    core = {e["id"]: (k + 1, e["fields"]["title"]) for k, e in enumerate(c.data["languages"]["en"]["episodes"])}
    xs = c.data["extras"]
    pics = card_pictures()
    lost = [x["id"] for x in xs if x["id"] not in pics]
    if lost:
        die(f"no cover picture in site/app/ for {', '.join(lost)}: run make app first")
    out = [head(c, S, lang["lang"], f'{X("title")} \u2013 {S("site.name")}', path, X("lead")), "<body>", top(c, S, path),
           f'<main id="main" class="wrap"><h1>{esc(X("title"))}</h1><p class="lead">{esc(X("lead"))}</p>',
           f'<div class="note" role="note"><p><strong>{esc(S("honest.line"))}</strong></p><p>{esc(X("safety"))}</p>'
           f'{btn(rel(path, "en/safety/"), S("honest.safety_button"))}</div>']
    topics = list(dict.fromkeys(x["topic"] for x in sorted(xs, key=lambda x: x["topic"])))
    out.append(f'<p>{esc(X("how", n=len(xs)))}</p>')
    if len(topics) > 1:
        out.append(f'<nav aria-label="{esc(X("jump"))}"><p class="muted">{esc(X("jump"))}</p><ul class="jump">'
                   + "".join(f'<li><a href="#topic-{next(x["topic_code"] for x in xs if x["topic"] == t)}">{esc(t)}</a></li>' for t in topics) + "</ul></nav>")
    def link(i):
        n, title = core[i]
        return f'<a href="{esc(rel(path, "en/"))}#{i}">{esc(S("episode.number", n=n))}, {esc(title)}</a>'
    for t in topics:
        code = next(x["topic_code"] for x in xs if x["topic"] == t)
        out.append(f'<section aria-labelledby="topic-{code}"><h2 id="topic-{code}">{esc(t)}</h2>')
        for x in sorted((x for x in xs if x["topic"] == t), key=lambda x: (x["difficulty"], x["id"])):
            bk, p220, p180 = (c.asset(k, lang, id=extra_anchor(x["id"])) for k in ("card", "print220", "print180"))
            times = " \u00b7 ".join(S("episode.time_band", minutes=m, ages=b.replace("-", "\u2013")) for b, m in sorted(x["session"].items()))
            mins = sorted(set(x["session"].values()))
            pkey = "episode.print_value_one" if x["parts"] == 1 else "episode.print_value"
            printv = S(pkey, parts=x["parts"], hours=num(x["hours"], dec, 1), grams=num(x["grams"], dec))
            src, w, h = pics[x["id"]]
            src = esc(rel(path, "app/" + src))
            out.append(f'<details class="ep extra" id="{extra_anchor(x["id"])}"><summary>'
                       f'<img class="thumb" src="{src}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(X("picture"))}" aria-hidden="true">'
                       f'<span class="ep-title">{esc(x["title"])}<span class="ep-ages">{esc(S("episode.ages", ages=band_text(x["bands"], S)))} \u00b7 '
                       f'{esc(X("minutes", minutes=chr(0x2013).join(map(str, mins))))}<br>{esc(X("level_" + str(x["difficulty"])))}</span></span></summary>'
                       f'<div class="ep-body"><dl>'
                       f'<dt>{esc(S("episode.question"))}</dt><dd>{esc(x["question"])}</dd>'
                       f'<dt>{esc(S("episode.time_title"))}</dt><dd>{esc(times)}</dd>'
                       f'<dt>{esc(S("episode.print_title"))}</dt><dd>{esc(printv)}<br><span class="muted">{esc(S("episode.print_note"))}</span></dd>'
                       + (f'<dt>{esc(S("episode.buy_title"))}</dt><dd>{esc(x["buy"])}</dd>' if x["buy"] else "")
                       + (f'<dt>{esc(X("reuses"))}</dt><dd>{", ".join(link(i) for i in x["reuses"])}<br><span class="muted">{esc(X("reuses_note"))}</span></dd>' if x["reuses"] else "")
                       + f'<dt>{esc(X("goes_with"))}</dt><dd>{link(x["branches_from"])}</dd></dl>'
                       f'<p class="muted">{esc(S("bed.rule"))}</p><div class="btns">'
                       + btn(app_url(path, d, x["id"]), S("app.episode"))
                       + btn(bk[0], X("button", size=size_text(bk[1], S, dec)))
                       + btn(p220[0], S("button.print220", size=size_text(p220[1], S, dec)), alt=True)
                       + btn(p180[0], S("button.print180", size=size_text(p180[1], S, dec)), alt=True) + "</div></div></details>")
        out.append("</section>")
    al = c.asset("extras_all")
    out.append(f'<h2>{esc(X("all_title"))}</h2><p>{esc(X("all_text"))}</p>{btn(al[0], X("all_button", size=size_text(al[1], S, dec)), alt=True)}')
    out += [f'<p><a href="{esc(rel(path, "en/"))}">{esc(S("safety.back"))}</a></p></main>', foot(c, S, path, lang), "</body></html>"]
    return "\n".join(out) + "\n"


def episode_card(c, S, lang, path, ep, n, opened=False):
    dec = lang["decimal"]
    title = field(c, S, lang, ep, "title")
    disc = field(c, S, lang, ep, "discovery")
    ages = band_text(ep["bands"], S)
    times = " \u00b7 ".join(S("episode.time_band", minutes=m, ages=b.replace("-", "\u2013")) for b, m in sorted(ep["session"].items()))
    pkey = "episode.print_value_one" if ep["parts"] == 1 else "episode.print_value"
    printv = S(pkey, parts=ep["parts"], hours=num(ep["hours"], dec, 1), grams=num(ep["grams"], dec))
    if ep["to_buy_eur"]:
        buyh = esc(field(c, S, lang, ep, "buy"))
    else:
        buyh = esc(S("episode.buy_none"))
    note = ((S.d.get("episodes") or {}).get(ep["id"]) or {}).get("band_note")
    bk = c.asset("booklet", lang, id=ep["id"])
    p220 = c.asset("print220", lang, id=ep["id"])
    p180 = c.asset("print180", lang, id=ep["id"])
    btns = [btn(app_url(path, lang["dir"], ep["id"]), S("app.episode")),
            btn(bk[0], S("button.booklet", size=size_text(bk[1], S, dec)), extra=f' hreflang="{esc(lang["lang"])}"'),
            btn(p220[0], S("button.print220", size=size_text(p220[1], S, dec)), alt=True),
            btn(p180[0], S("button.print180", size=size_text(p180[1], S, dec)), alt=True)]
    return (f'<details class="ep" id="{ep["id"]}"{" open" if opened else ""}><summary><span class="num" aria-hidden="true">{n}</span>'
            f'<span class="ep-title"><span class="sr">{esc(S("episode.number", n=n))}: </span>{esc(title)}'
            f'<span class="ep-ages">{esc(S("episode.ages", ages=ages))}</span></span></summary>'
            f'<div class="ep-body"><dl>'
            f'<dt>{esc(S("episode.question"))}</dt><dd>{esc(disc)}</dd>'
            f'<dt>{esc(S("episode.time_title"))}</dt><dd>{esc(times)}'
            + (f'<br><span class="muted">{esc(note)}</span>' if note else "") + '</dd>'
            f'<dt>{esc(S("episode.print_title"))}</dt><dd>{esc(printv)}<br><span class="muted">{esc(S("episode.print_note"))}</span></dd>'
            f'<dt>{esc(S("episode.prep_title"))}</dt><dd>{esc(S("episode.prep_note"))}</dd>'
            f'<dt>{esc(S("episode.buy_title"))}</dt><dd>{buyh}</dd></dl>'
            f'<p class="muted">{esc(S("bed.rule"))}</p>'
            f'<div class="btns">{"".join(btns)}</div>{more_like_this(c, S, lang, path, ep)}</div></details>')


def start_block(c, S, lang, eps):
    """the three adventures offered as a first try; every claim of the text is checked against the data"""
    by_id = {e["id"]: e for e in eps}
    ps = os.path.join(ROOT, "print", "settings.yaml")
    own = load_yaml(ps)["episodes"] if os.path.exists(ps) else {}
    items = []
    for i in c.cfg["start_with"]:
        e = by_id.get(i)
        if e is None:
            die(f"start_with {i}: not offered in {lang['dir']}")
        if e["to_buy_eur"] or e["hours"] > c.cfg["start_max_hours"] or i in own:
            die(f"start_with {i}: has something to buy, prints too long or needs its own slicer settings")
        items.append(f'<li><a href="#{i}">{esc(field(c, S, lang, e, "title"))}</a><br>{esc(field(c, S, lang, e, "discovery"))}</li>')
    return (f'<h2 id="first-try">{esc(S("start.title"))}</h2><p>{esc(S("start.text", hours=num(c.cfg["start_max_hours"], lang["decimal"], 1)))}</p>'
            f'<ul>{"".join(items)}</ul><p class="muted">{esc(S("start.note"))}</p>')


def lang_page(c, lang):
    S = c.strings[lang["dir"]]
    d = lang["dir"]
    path = f"{d}/index.html"
    dec = lang["decimal"]
    res = c.data["languages"][d]
    eps = res["episodes"]
    all_ids = [e["id"] for e in c.data["languages"]["en"]["episodes"]]
    number = {i: k + 1 for k, i in enumerate(all_ids)}
    alts = [(l["lang"], rel(path, l["dir"] + "/")) for l in c.langs] + [("x-default", rel(path, ""))]
    out = [head(c, S, lang["lang"], f'{S("site.name")}: {S("site.tagline")}', path, S("site.description"), alts), "<body>",
           top(c, S, path), '<main id="main" class="wrap">']
    out.append(f'<h1>{esc(S("site.tagline"))}</h1><p class="lead">{esc(S("about.line1"))}<br>{esc(S("about.line2"))}</p>')
    # honest line
    out.append(f'<div class="note" role="note"><p><strong>{esc(S("honest.line"))}</strong></p><p>{esc(S("honest.good_to_know"))}</p>'
               f'{btn(rel(path, d + "/safety/"), S("honest.safety_button"))}'
               f'<p><a href="{esc(c.issue_url)}">{esc(S("honest.built_link"))}</a></p>'
               + (f'<p><a href="{esc(c.report_form)}">{esc(S("honest.built_link_open"))}</a></p>' if c.report_form else "") + '</div>')
    out.append(f'<div class="panel"><h2 id="app">{esc(S("app.title"))}</h2><p>{esc(S("app.text"))}</p>{btn(app_url(path, d), S("app.button"))}</div>')
    # steps
    mp = c.asset("map", lang)
    mp2 = c.asset("map2", lang)
    fg = c.asset("fitgauge", lang)
    out.append(f'<h2>{esc(S("steps.title"))}</h2><ol class="steps">')
    out.append(f'<li><h3>{esc(S("steps.1.title"))}</h3><p>{esc(S("steps.1.text"))}</p>{btn(mp2[0], S("steps.1.button_2", size=size_text(mp2[1], S, dec)))}{btn(mp[0], S("steps.1.button", size=size_text(mp[1], S, dec)), alt=True)}</li>')
    out.append(f'<li><h3>{esc(S("steps.2.title"))}</h3><p>{esc(S("steps.2.text"))}</p>{btn(fg[0], S("steps.2.button", size=size_text(fg[1], S, dec)))}</li>')
    out.append(f'<li><h3>{esc(S("steps.3.title"))}</h3><p>{esc(S("steps.3.text"))}</p>{btn("#" + eps[0]["id"], S("steps.3.button"), alt=True)}</li></ol>')
    out.append(start_block(c, S, lang, eps))
    # map
    img = f"img/map-{d}.jpg"
    w, h = jpeg_size(os.path.join(SRC, "img", f"map-{d}.jpg"))
    out.append(f'<h2>{esc(S("map.title"))}</h2><figure class="map" style="margin:0 0 1rem">'
               f'<a href="{esc(mp2[0])}"><img src="{esc(rel(path, img))}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(S("map.alt"))}"></a>'
               f'<figcaption class="muted">{esc(S("map.caption"))}</figcaption></figure>')
    # journey
    out.append(f'<h2 id="journey">{esc(S("journey.title"))}</h2>')
    if len(eps) < len(all_ids):
        out.append(f'<p>{esc(S("journey.partial", n=len(eps)))} <a href="{esc(rel(path, "en/"))}#journey" lang="en">{esc(S("journey.partial_en"))}</a> '
                   f'&middot; <a href="{esc(rel(path, "it/"))}#journey" lang="it">{esc(S("journey.partial_it"))}</a></p>')
    out.append(f'<nav aria-label="{esc(S("nav.jump"))}"><p class="muted">{esc(S("nav.jump"))}</p><ul class="jump">')
    for n in c.cfg["places"]:
        if not any(e["arc"] == n for e in eps):
            continue
        out.append(f'<li><a href="#place-{n}">{esc(res["places"][str(n)]["place"])}</a></li>')
    out.append('</ul></nav>')
    for n in c.cfg["places"]:
        group = [e for e in eps if e["arc"] == n]
        if not group:
            continue
        pl = res["places"][str(n)]
        out.append(f'<section aria-labelledby="place-{n}"><h3 id="place-{n}">{esc(pl["place"])}</h3><p class="place-theme">{esc(pl["theme"])}</p>')
        for e in group:
            out.append(episode_card(c, S, lang, path, e, number[e["id"]], opened=(e["id"] == eps[0]["id"])))
        out.append('</section>')
    if c.data["extras"]:
        en = "" if d in ("en", "en-us") else " " + S("extras.in_english")
        out.append(f'<p>{esc(S("extras.line"))}<br><a href="{esc(rel(path, "en/extras/"))}" lang="en" hreflang="en">{esc(c.strings["en"]("extras_page.title"))}</a>{esc(en)}</p>')
    # all in one
    a220, a180 = c.asset("all220", lang), c.asset("all180", lang)
    out.append(f'<h2>{esc(S("all.title"))}</h2><p>{esc(S("all.text"))}</p>'
               f'{btn(a220[0], S("all.bed220", size=size_text(a220[1], S, dec)), alt=True)}'
               f'{btn(a180[0], S("all.bed180", size=size_text(a180[1], S, dec)), alt=True)}'
               f'<p class="muted">{esc(S("bed.rule"))}</p><p class="muted">{esc(S("all.warn"))}</p>')
    # share
    qb, _ = qr_block(c, S, path, lang["code"], lang)
    out.append(qb)
    out.append('</main>')
    out.append(foot(c, S, path, lang))
    out.append('</body></html>')
    return "\n".join(out) + "\n"


def safety_page(c, lang):
    S = c.strings[lang["dir"]]
    d = lang["dir"]
    path = f"{d}/safety/index.html"
    src = os.path.join(ROOT, "SAFETY.md") if lang["src"] is None else os.path.join(ROOT, "locales", lang["src"], "SAFETY.md")
    if not os.path.exists(src):
        die(f"no safety text {os.path.relpath(src, ROOT)}")
    body = markdown.markdown(open(src, encoding="utf-8").read(), extensions=["sane_lists"])
    alts = [(l["lang"], rel(path, l["dir"] + "/safety/")) for l in c.langs]
    pdf = c.asset("safety", lang)
    pdfh = btn(pdf[0], S("button.safety_pdf", size=size_text(pdf[1], S, lang["decimal"]))) if pdf else ""
    out = [head(c, S, lang["lang"], f'{S("safety.title")} – {S("site.name")}', path, S("safety.lead"), alts), "<body>",
           top(c, S, path), f'<main id="main" class="wrap safety"><div class="note" role="note"><p>{esc(S("safety.note"))}</p></div>{body}{pdfh}'
           f'<p><a href="{esc(rel(path, d + "/"))}">{esc(S("safety.back"))}</a></p></main>',
           foot(c, S, path, lang), "</body></html>"]
    return "\n".join(out) + "\n"


def qr_page(c):
    S = c.strings["en"]
    path = "qr/index.html"
    out = [head(c, S, "en", f'QR \u2013 {S("site.name")}', path, S("site.description")), "<body>", top(c, S, path),
           '<main id="main" class="wrap"><h1>QR</h1>']
    for l in c.langs:
        L = c.strings[l["dir"]]
        blk, _ = qr_block(c, L, path, l["code"], l, h="h2", title_text=l["name"])
        blk = blk.replace(f'<h2>{esc(l["name"])}</h2>', f'<h2>{esc(l["name"])}</h2><p>{esc(L("share.text"))}</p>')
        out.append(f'<section lang="{esc(l["lang"])}" aria-label="{esc(l["name"])}">{blk}</section>')
    out.append('</main>')
    out.append(foot(c, S, path))
    out.append("</body></html>")
    return "\n".join(out) + "\n"


def notfound_page(c):
    S = c.strings["en"]
    base = urlpath(c.qr["base_url"])
    return chooser_page(c, "404.html", base=base, not_found=True)


def urlpath(u):
    m = re.match(r"https?://[^/]+(/.*)$", u)
    return m.group(1) if m else "/"


def render_all(c):
    files = {}
    files["index.html"] = chooser_page(c).encode()
    files["404.html"] = notfound_page(c).encode()
    for l in c.langs:
        files[f'{l["dir"]}/index.html'] = lang_page(c, l).encode()
        files[f'{l["dir"]}/safety/index.html'] = safety_page(c, l).encode()
    if c.data["extras"]:
        files["en/extras/index.html"] = extras_page(c).encode()
    files["qr/index.html"] = qr_page(c).encode()
    files["style.css"] = open(os.path.join(HERE, "templates", "style.css"), "rb").read()
    files[".nojekyll"] = b""
    for l in c.langs:
        p = os.path.join(SRC, "img", f'map-{l["dir"]}.jpg')
        if not os.path.exists(p):
            die(f"{os.path.relpath(p, ROOT)} is missing: run tools/site/make_map_images.py")
        files[f'img/map-{l["dir"]}.jpg'] = open(p, "rb").read()
    return files


def existing(out):
    got = {}
    for dp, dn, fn in os.walk(out):
        rel_dir = os.path.relpath(dp, out).replace(os.sep, "/")
        if rel_dir == "." and False:
            pass
        top_ = rel_dir.split("/")[0]
        if top_ in ("q", "app"):          # q: tools/qr/make_qr.py; app: tools/app/build_app.py (tools/app/check_app.py checks it)
            dn[:] = []
            continue
        for f in fn:
            p = f if rel_dir == "." else f"{rel_dir}/{f}"
            if top_ == "qr" and p != "qr/index.html":
                continue          # generated by tools/qr/make_qr.py, never touched here
            got[p] = open(os.path.join(dp, f), "rb").read()
    return got


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    c = Ctx()
    # same keys in every strings file (the per-episode block excepted, and the English-only extras page)
    base = sorted(k for k in flat_keys(c.strings["en"].d) if not k.startswith(("episodes.", "extras_page.")))
    for d, S in c.strings.items():
        ks = sorted(k for k in flat_keys(S.d) if not k.startswith(("episodes.", "extras_page.")))
        if ks != base:
            die(f"strings/{d}.yaml and strings/en.yaml do not have the same keys: {sorted(set(ks) ^ set(base))[:5]}")
    files = render_all(c)
    if a.check:
        got = existing(OUT)
        bad = [p for p in sorted(set(files) | set(got)) if files.get(p) != got.get(p)]
        if bad:
            die("site/ differs from its sources: " + ", ".join(bad[:10]) + (" ..." if len(bad) > 10 else "") + "  (run tools/site/build_site.py)")
        todo = [f"{d}: {k}" for d, S in sorted(c.strings.items()) for k in flat_keys(S.d) if "TODO-WRITER" in S.raw(k)]
        if todo:
            die("TODO-WRITER still in the strings: " + ", ".join(todo))
        print(f"build_site --check: site/ matches its sources ({len(files)} files)")
        return
    old = existing(OUT) if os.path.isdir(OUT) else {}
    for p in sorted(set(old) - set(files)):
        os.remove(os.path.join(OUT, p))
    for p, data in sorted(files.items()):
        fp = os.path.join(OUT, p)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        with open(fp, "wb") as f:
            f.write(data)
    print(f"build_site: wrote {len(files)} files to site/")


if __name__ == "__main__":
    main()
