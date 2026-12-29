#!/usr/bin/env python3
"""Build the tablet and phone app into site/app/ from the judged booklet sources and site-src/app/.

    python tools/app/build_app.py                      everything (data of every edition, then the static files)
    python tools/app/build_app.py --static             only the files of site-src/app/ (scripts, styles, strings, icons)
    python tools/app/build_app.py --only DY-1 --dirs en it     the data of some episodes and languages (development)
    python tools/app/build_app.py --check              fail when site/app/ does not match its sources (no Chrome, no CAD)

The words and pictures of an edition come from the same HTML and SVG files that become its PDF: the English master in
content/<id>/, a localized edition from tools/l10n.py. Nothing in content/ or locales/ is written.
"""
import argparse
import concurrent.futures as cf
import contextlib
import hashlib
import html
import io
import json
import os
import re
import runpy
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
for _p in (HERE, os.path.join(ROOT, "tools")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import yaml  # noqa: E402
import blocks as B  # noqa: E402
import booklet_format as BF  # noqa: E402
import svgfig  # noqa: E402

SRC = os.path.join(ROOT, "site-src", "app")
OUT = os.path.join(ROOT, "site", "app")
CFG = yaml.safe_load(open(os.path.join(ROOT, "site-src", "site.yaml"), encoding="utf-8"))
LANGS = {l["dir"]: l for l in CFG["languages"]}
STATIONS = yaml.safe_load(open(os.path.join(ROOT, "content", "map", "stations.yaml"), encoding="utf-8"))
CORE = [s["id"] for s in STATIONS["stations"]]
SITE = json.load(open(os.path.join(ROOT, "site-src", "episodes.json"), encoding="utf-8"))
EXTRAS = [x["id"] for x in SITE["extras"]]
ASSETS = {a["name"]: a["bytes"] for a in json.load(open(os.path.join(ROOT, "release", "assets.json"), encoding="utf-8"))["assets"]}
REPORTS = os.path.join(ROOT, "scratch", "webapp", "reports")     # what each edition was built from (merged into the lists)
TEMP = []
DL = f"https://github.com/{CFG['repo']}/releases/latest/download/"


def die(msg):
    sys.exit(f"build_app: {msg}")


def dumps(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def write(rel, data):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    data = data.encode("utf-8") if isinstance(data, str) else data
    if not os.path.exists(p) or open(p, "rb").read() != data:
        tmp = f"{p}.{os.getpid()}.tmp"
        open(tmp, "wb").write(data)
        os.replace(tmp, p)


# ---------------------------------------------------------------- one edition's judged files
def git_files(*paths):
    r = subprocess.run(["git", "ls-files", "-z", "--", *paths], cwd=ROOT, capture_output=True, check=True)
    return sorted(f for f in r.stdout.decode().split("\0") if f)


def source_hash(exp, d):
    """one hash over everything an edition's words and pictures come from (all of it committed files)"""
    fs = git_files(f"content/{exp}", "design/style/assets.svg")
    if d != "en":
        l = LANGS[d]
        fs += git_files(f"locales/{l['src']}/{exp}.yaml", f"locales/{l['src']}/shared.yaml", f"locales/{l['locale']}/{exp}.yaml",
                        f"locales/bilingual/{exp}.yaml", f"locales/_catalog/{exp}.yaml")
    h = hashlib.sha256()
    for f in sorted(set(fs)):
        h.update(f.encode() + b"\0" + hashlib.sha256(open(os.path.join(ROOT, f), "rb").read()).digest())
    return h.hexdigest()[:16]


INPUTS = os.path.join(ROOT, "scratch", "webapp", "inputs")       # <EP>/...: files laid over a working copy (see lay_inputs)


def lay_inputs(exp, wr):
    """MC-1 and MA-2 draw their comic from built files that git does not hold (part icons, meshes). Put them under
    scratch/webapp/inputs/<EP>/ with their path from the repository root (made by make cad and make_figs.py)."""
    src = os.path.join(INPUTS, exp)
    if not os.path.isdir(src):
        return
    for dp, _, fn in os.walk(src):
        rel = os.path.relpath(dp, src)
        parts = [] if rel == "." else rel.split(os.sep)
        cur = wr
        for part in parts:                       # a linked folder on the way becomes a real one with links in it
            cur = os.path.join(cur, part)
            if os.path.islink(cur):
                real = os.path.realpath(cur)
                os.unlink(cur)
                os.mkdir(cur)
                for n in os.listdir(real):
                    os.symlink(os.path.join(real, n), os.path.join(cur, n))
            os.makedirs(cur, exist_ok=True)
        for f in fn:
            t = os.path.join(cur, f)
            if os.path.lexists(t):
                os.unlink(t)
            shutil.copy2(os.path.join(dp, f), t)


def edition_sources(exp, d):
    """(story.md, its illustrations folder) of an edition. A localized one is assembled by tools/l10n.py in scratch/ and
    kept in scratch/webapp/editions/ (some episodes draw their figures again from the CAD model: minutes, not seconds)"""
    if d == "en":
        c = os.path.join(ROOT, "content", exp)
        return os.path.join(c, "story.md"), os.path.join(c, "illustrations")
    keep = os.path.join(ROOT, "scratch", "webapp", "editions", d, exp)
    key = os.path.join(keep, "key")
    if not os.path.exists(key) or open(key).read() != source_hash(exp, d):
        story, ill = assemble(exp, d)
        shutil.rmtree(keep, ignore_errors=True)
        os.makedirs(os.path.join(keep, "illustrations"))
        shutil.copy2(story, os.path.join(keep, "story.md"))
        for f in os.listdir(ill):
            if f.endswith(".svg"):
                shutil.copy2(os.path.join(ill, f), os.path.join(keep, "illustrations", f))
        open(key, "w").write(source_hash(exp, d))
    return os.path.join(keep, "story.md"), os.path.join(keep, "illustrations")


def assemble(exp, d):
    import l10n
    loc = LANGS[d]["locale"]
    real = l10n.subprocess

    class NoPdf:
        """the PDF, its page images and its checks are not needed here; everything before them runs as for the booklet"""
        CalledProcessError = real.CalledProcessError

        @staticmethod
        def run(cmd, **kw):
            if any(str(x).endswith(("render.py", "pdf_preview.py")) for x in cmd):
                return real.CompletedProcess(cmd, 0, "", "")
            return real.run(cmd, **kw)
    keep = l10n.clipped_labels, l10n.precheck, l10n.workroot
    work = []

    def own_copy(tag, x):          # a working copy of its own: editions can be built at the same time
        work.append(keep[2](f"app-{tag}-{x}", x))
        lay_inputs(x, work[-1])
        return work[-1]
    l10n.workroot = own_copy

    class OwnModules:
        """an episode's own illustrations/cadfig.py goes before tools/cadfig.py when its comic script imports `cadfig`
        (BI-4 looks in tools/ first and finds the wrong one)"""
        @staticmethod
        def run_path(path, **kw):
            own = os.path.join(os.path.dirname(path), "cadfig.py")
            if os.path.exists(own):
                import importlib.util
                spec = importlib.util.spec_from_file_location("cadfig", own)
                sys.modules["cadfig"] = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(sys.modules["cadfig"])
            return runpy.run_path(path, **kw)
    l10n.runpy = OwnModules
    l10n.subprocess, l10n.clipped_labels, l10n.precheck = NoPdf, lambda *a, **k: (), lambda *a, **k: "RESULT: OK"
    out = os.path.join(ROOT, "scratch", "webapp", "l10n-out")
    os.makedirs(os.path.join(out, loc), exist_ok=True)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            l10n.build(exp, loc, out_root=out)
    finally:
        l10n.subprocess = real
        l10n.clipped_labels, l10n.precheck, l10n.workroot = keep
    TEMP.extend(work)
    wr = os.path.join(work[-1], "content", exp)
    return os.path.join(wr, "story.md"), os.path.join(wr, "illustrations")


def comic_lines(exp, d):
    """panel number -> [{who, k, s (English), t (translation)}] in reading order"""
    import comic
    import l10n
    p = os.path.join(ROOT, "locales", "_catalog", f"{exp}.yaml")
    if not os.path.exists(p):
        return lambda n: []
    cat = l10n.load(p)
    src = LANGS[d]["src"]
    tr, words = {}, None
    if src:
        shared = l10n.load(os.path.join(ROOT, "locales", src, "shared.yaml"), {}) or {}
        words = l10n.word_table(shared.get("words")) if d == "en-us" else None
        us = (l10n.load(os.path.join(ROOT, "locales", src, f"{exp}.yaml"), {}) or {}).get("units", [])
        tr = {u["id"]: u["tgt"] for u in us if u.get("tgt")}
        by = {u["src"]: u["tgt"] for u in us + shared.get("units", []) if u.get("tgt")}
    out = {}
    for u in l10n.reading_order([u for u in cat["units"] if u.get("panel") and u["kind"] in ("caption", "bubble", "fx")]):
        t = None
        if src:
            t = tr.get(u["id"]) or by.get(u["src"]) or (words(u["src"]) if words else None)
        e = dict(k=u["kind"], s=u["src"])
        if u["kind"] == "bubble":
            who = u["id"].split(".")[2]
            e["who"] = comic.DISPLAY.get(who, who.title()).split()[-1]
        if t and t != u["src"]:
            e["t"] = t
        out.setdefault(u["panel"], []).append(e)
    return lambda n: out.get(n, [])


MARGINS = os.path.join(HERE, "margins.json")      # {episode: {picture: [left, right]}}, committed: see svgfig.overshoot


def pictures(story):
    """the pictures of a story page by page that are not comic pages: their file names"""
    return [f for f in dict.fromkeys(re.findall(r"illustrations/([\w-]+\.svg)\)", open(story, encoding="utf-8").read())) if not re.match(r"comic-\d", f)]


def find_margins(exp):
    """the widest reach of each picture's words over all six languages: one frame for all, so drawings on it stay in place"""
    out = {}
    for d in LANGS:
        if d != "en" and exp not in CORE:
            continue
        story, ill = edition_sources(exp, d)
        for f in pictures(story):
            l, r = svgfig.overshoot(svgfig.figure(os.path.join(ill, f)))
            a = out.setdefault(f[:-4], [0, 0])
            a[0], a[1] = max(a[0], l), max(a[1], r)
    return {k: [round(v[0], 1), round(v[1], 1)] for k, v in sorted(out.items()) if max(v) > .05}


def margins(exp):
    return json.load(open(MARGINS, encoding="utf-8")).get(exp, {}) if os.path.exists(MARGINS) else {}


def safe_pictures(exp):
    """the pictures whose English words are about safety"""
    ill = os.path.join(ROOT, "content", exp, "illustrations")
    return {f[:-4] for f in pictures(os.path.join(ROOT, "content", exp, "story.md"))
            if any(re.search(B.SAFE["en"], w, re.I) for w in svgfig.phrases(svgfig.figure(os.path.join(ill, f)).every))}


def measure_letters():
    """site-src/app/js/letters.js: the letter widths of the booklets' type for every letter the pictures use (macOS, Chrome)"""
    from chrome import Chrome
    used = set()
    for exp in CORE + EXTRAS:
        for d in LANGS:
            if d != "en" and exp not in CORE:
                continue
            _, ill = edition_sources(exp, d)
            for f in os.listdir(ill):
                if f.endswith(".svg"):
                    used |= set(html.unescape(re.sub(r"<[^>]+>", "", "".join(re.findall(r"<text.*?</text>", open(os.path.join(ill, f), encoding="utf-8").read(), re.S)))))
    used = "".join(sorted(c for c in used if c.isprintable() or c in "\u00a0\u202f"))
    have = svgfig.letters()
    if have and all(c in have["600"] for c in used):
        return
    with Chrome("tab") as c:
        c.cdp("Page.navigate", url="about:blank")
        t = c.js("(()=>{const x=document.createElement('canvas').getContext('2d'),o={};if(!document.fonts.check('600 20px \"Avenir Next\"'))return null;"
                 f"for(const w of [400,500,600,700,800,900]){{o[w]={{}};x.font=w+' 1000px \"Avenir Next\", \"Helvetica Neue\", Arial';for(const c of {json.dumps(used)})o[w][c]=Math.round(x.measureText(c).width)}}return o}})()")
    if not t:
        die("the booklets' type (Avenir Next) is not on this computer: letters.js cannot be measured here")
    open(svgfig.LETTERS, "w", encoding="utf-8").write("// GENERATED by tools/app/build_app.py: how wide each letter is in the booklets' type, in thousandths of its size, by weight.\n"
                                                      "// Numbers only, measured in Chrome; the app has no font file. Used to keep the words in a picture to their printed width.\n"
                                                      "export default " + dumps(t) + ";\n")
    svgfig._letters.clear()


def required_safety(exp):
    """[(pages, pattern)] of the lines the episode's contract requires for safety: judge F, GUIDANCE 7, or a named hazard"""
    p = os.path.join(ROOT, "experiments", exp, "contract.json")
    if not os.path.exists(p):
        return []
    out = []
    for r in json.load(open(p, encoding="utf-8")).get("required_lines") or []:
        if re.search(r"judge F|judges [A-Z, and]*\bF\b|\b7\.\d|safety|hazard|choking|hygiene", r.get("why") or "", re.I):
            try:
                out.append((r["page"] if isinstance(r["page"], list) else [r["page"]], re.compile(r["regex"])))
            except (re.error, KeyError):
                continue
    return out


def grades_en(exp):
    """the grades of the English lines, by block (and place in a list), from the English data made just before"""
    out = {}
    for s in json.load(open(os.path.join(OUT, "data", "en", f"{exp}.json"), encoding="utf-8"))["sections"]:
        for b in B.walk(s["blocks"]):
            if b.get("care"):
                out[b["id"]] = b["care"]
            for n, g in enumerate(b.get("cares") or []):
                out[f"{b['id']}/{n}"] = g
    return out


def build_episode(exp, d):
    """writes the pictures; returns (episode data, report)"""
    lang = LANGS[d]
    story, ill = edition_sources(exp, d)
    sizes = {}

    def sink(f):
        write(f"img/{f.name}.svg", f.base)
        sizes[f.name] = len(f.base.encode("utf-8"))
        return f.name
    # in a bilingual edition the comic keeps its English bubbles: the panels are cut from the master's pages, and the
    # translated lines stand under each panel as text; the en-US edition has its own bubbles
    cut = ill if d in ("en", "en-us") else os.path.join(ROOT, "content", exp, "illustrations")
    numbers = {i: n for n, i in enumerate(CORE, 1)} | {x: 0 for x in EXTRAS if d == "en"}
    code = "en" if d.startswith("en") else d
    b = B.Builder(exp, lang["locale"], code, d, story, ill, numbers, sink, comic_lines(exp, d), cut, margins(exp), None if d == "en" else safe_pictures(exp),
                  required_safety(exp) if d == "en" else None, None if d == "en" else grades_en(exp))
    secs, src_words = b.build(lambda n: BF.role_of(exp, n))
    flat = lambda s: re.sub(r"\s", "", s)
    for s, w in zip(secs, src_words):
        got = B.words_of(s["blocks"])
        if flat(got) != flat(w):
            g, w2 = flat(got), flat(w)
            k = next((i for i, (x, y) in enumerate(zip(g, w2)) if x != y), min(len(g), len(w2)))
            die(f"{exp} {d} page {s['page']}: the app's words differ from the booklet's at …{w2[max(0, k - 40):k + 40]!r} / {g[max(0, k - 40):k + 40]!r}")
    steps = [it["key"] for s in secs for x in B.walk(s["blocks"]) if x.get("kind") == "steps" for it in x["items"] if it.get("step")]
    ep = dict(v=1, id=exp, dir=d, lang=lang["lang"], title=str(b.fm.get("title", "")), n=numbers.get(exp) or None,
              card=BF.is_card(exp) or None, steps=len(steps), sections=secs)
    cov = next((x for x in B.walk(secs[0]["blocks"]) if x["t"] == "fig" and x["name"] in ("cover", "hero")), None)
    rep = dict(cover={k: cov[k] for k in ("src", "vb", "text") if k in cov} if cov else None, fields=[f[0] for f in b.fields], figs=sizes, words=len(" ".join(src_words).split()), steps=steps, links=b.links)
    write(f"data/{d}/{exp}.json", dumps({k: v for k, v in ep.items() if v is not None}))
    return ep, rep


def _prepare(exp):
    for d in LANGS:
        if d == "en" or exp in CORE:
            edition_sources(exp, d)
        while TEMP:
            shutil.rmtree(TEMP.pop(), ignore_errors=True)


def _job(a):
    """one episode, its languages one after the other (tools/l10n.py may make the meshes of an episode for a moment)"""
    exp, ds = a
    out = []
    for d in sorted(ds, key=lambda x: x != "en"):        # English first: a translation takes over its safety grades
        try:
            rep = build_episode(exp, d)[1]
            os.makedirs(os.path.join(REPORTS, d), exist_ok=True)
            json.dump(rep, open(os.path.join(REPORTS, d, f"{exp}.json"), "w"))
            out.append((exp, d, rep, None))
        except BaseException as e:  # noqa: BLE001  (a worker reports every failure, SystemExit too)
            import traceback
            out.append((exp, d, None, f"{exp} {d}: {e if isinstance(e, SystemExit) else traceback.format_exc()}"))
        while TEMP:
            shutil.rmtree(TEMP.pop(), ignore_errors=True)
    return out


# ---------------------------------------------------------------- the lists
def asset(name):
    if name not in ASSETS:
        die(f"download {name} is not in release/assets.json")
    return dict(u=DL + name, b=ASSETS[name])


def index(dirs, reports):
    site_strings = {d: yaml.safe_load(open(os.path.join(ROOT, "site-src", "strings", d + ".yaml"), encoding="utf-8")) for d in dirs}
    out = dict(v=1, langs=[dict(dir=l["dir"], lang=l["lang"], name=l["name"]) for l in CFG["languages"] if l["dir"] in dirs], editions={})
    st = {s["id"]: s for s in STATIONS["stations"]}
    for d in dirs:
        l, eps = LANGS[d], []
        for e in SITE["languages"][d]["episodes"]:
            own = (site_strings[d].get("episodes") or {}).get(e["id"], {})
            f = {k: (v if v is not None else own.get(k)) for k, v in e["fields"].items()}
            r = reports.get((e["id"], d))
            eps.append(dict(id=e["id"], n=CORE.index(e["id"]) + 1, arc=e["arc"], week=e["week"], title=f["title"], q=f["discovery"],
                            buy=f.get("buy"), bands=e["bands"], session=e["session"], hours=e["hours"], grams=e["grams"], parts=e["parts"],
                            level=st[e["id"]]["difficulty"], ready=bool(r), cover=(r or {}).get("cover"),
                            files=dict(booklet=asset(CFG["assets"]["booklet"].format(id=e["id"], locale=l["locale"])),
                                       print220=asset(CFG["assets"]["print220"].format(id=e["id"])),
                                       print180=asset(CFG["assets"]["print180"].format(id=e["id"])))))
        ed = dict(places={k: v for k, v in SITE["languages"][d]["places"].items()}, episodes=eps, extras=[],
                  files=dict(map=asset(CFG["assets"]["map"].format(locale=l["locale"], paper=l["map_paper"])),
                             map2=asset(CFG["assets"]["map2"].format(locale=l["locale"], paper2=l["map2_paper"])),
                             safety=asset(CFG["assets"]["safety"].format(locale=l["locale"])),
                             fitgauge=asset(CFG["assets"]["fitgauge"])))
        for x in SITE["extras"]:
            a = x["id"].replace("+", "-plus-")
            ed["extras"].append(dict(id=x["id"], dir="en", title=x["title"], q=x["question"], topic=x["topic"], from_=x["branches_from"], bands=x["bands"],
                                     session=x["session"], hours=x["hours"], grams=x["grams"], parts=x["parts"], level=x["difficulty"],
                                     ready=bool(reports.get((x["id"], "en"))), cover=(reports.get((x["id"], "en")) or {}).get("cover"),
                                     files=dict(booklet=asset(CFG["assets"]["card"].format(id=a)), print220=asset(CFG["assets"]["print220"].format(id=a)),
                                                print180=asset(CFG["assets"]["print180"].format(id=a)))))
        out["editions"][d] = ed
    write("data/index.json", dumps(out).replace('"from_"', '"from"'))


def map_data(d):
    """the journey map without its words, the words, and where each circle, trail and side dot is"""
    loc = "" if d == "en" else "." + LANGS[d]["locale"]
    path = os.path.join(ROOT, "content", "map", f"journey_map{loc}.svg")
    f = svgfig.figure(path, 4200)
    write(f"img/{f.name}.svg", f.base)
    txt = open(path, encoding="utf-8").read()
    stations = []
    for n, i in enumerate(CORE, 1):
        g = txt[txt.index(f'id="st-{i}"'):]
        m = re.search(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"', g)
        stations.append(dict(id=i, n=n, x=float(m[1]), y=float(m[2]), r=float(m[3])))
    trail = [dict(to=to, d=re.search(rf'<path class="segment" data-from="{re.escape(fr)}" d="([^"]+)"', txt)[1])
             for fr, to in zip(["start"] + CORE, CORE + ["end"]) if f'data-from="{fr}"' in txt]
    write(f"data/{d}/map.json", dumps(dict(v=1, src=f"img/{f.name}.svg", vb=f.vb, text="".join(f.overlay), stations=stations, trail=trail)))
    return {f.name: len(f.base.encode())}


def safety_data(d):
    import markdown
    src = os.path.join(ROOT, "SAFETY.md") if LANGS[d]["src"] is None else os.path.join(ROOT, "locales", LANGS[d]["src"], "SAFETY.md")
    write(f"data/{d}/safety.json", dumps(dict(v=1, html=markdown.markdown(open(src, encoding="utf-8").read(), extensions=["sane_lists"]))))


def static(check=False):
    """site-src/app/ -> site/app/: copied as they are; the strings merged per language; the service worker gets its list.
    check: write nothing, return the differences"""
    keep, diffs = set(), []

    def write(r, data):
        if not check:
            return globals()["write"](r, data)
        p = os.path.join(OUT, r)
        data = data.encode("utf-8") if isinstance(data, str) else data
        if not os.path.exists(p) or open(p, "rb").read() != data:
            diffs.append(f"site/app/{r} differs from site-src/app (run make app-static)")
    for dp, _, fn in os.walk(SRC):
        rel = os.path.relpath(dp, SRC)
        if rel.split(os.sep)[0] == "strings":
            continue
        for f in fn:
            if f.startswith(".") or f.endswith((".md", ".py")):
                continue
            r = f if rel == "." else os.path.join(rel, f).replace(os.sep, "/")
            keep.add(r)
            if r != "sw.js":
                write(r, open(os.path.join(dp, f), "rb").read())
    base = {}
    sd = os.path.join(SRC, "strings")
    for ns in sorted(os.listdir(os.path.join(sd, "en"))):
        if ns.endswith(".json"):
            base[ns[:-5]] = json.load(open(os.path.join(sd, "en", ns), encoding="utf-8"))
    for d in LANGS:
        merged = {}
        for ns, words in base.items():
            p = os.path.join(sd, d, ns + ".json")
            own = json.load(open(p, encoding="utf-8")) if d != "en" and os.path.exists(p) else {}
            merged.update({f"{ns}.{k}": own.get(k, v) for k, v in words.items()})
        write(f"strings/{d}.json", dumps(merged))
        keep.add(f"strings/{d}.json")
    # what is left over from an earlier build of the static files goes
    for dp, _, fn in os.walk(OUT):
        rel = os.path.relpath(dp, OUT).replace(os.sep, "/")
        if rel.split("/")[0] in ("data", "img"):
            continue
        for f in fn:
            r = f if rel == "." else f"{rel}/{f}"
            if r not in keep and r != "sw.js" and not f.endswith(".tmp"):
                if check:
                    diffs.append(f"site/app/{r} has no source in site-src/app")
                else:
                    os.remove(os.path.join(dp, f))
    core = sorted((keep - {"sw.js"}) | ({"data/index.json"} if os.path.exists(os.path.join(OUT, "data", "index.json")) else set()))
    if os.path.exists(os.path.join(SRC, "sw.js")):
        h = hashlib.sha256()
        for r in core:
            h.update(r.encode() + open(os.path.join(OUT, r), "rb").read())
        sw = open(os.path.join(SRC, "sw.js"), encoding="utf-8").read()
        write("sw.js", sw.replace("/*@CORE@*/[]", json.dumps(["./"] + core)).replace("/*@VERSION@*/''", f"'{h.hexdigest()[:12]}'"))
    return diffs if check else len(keep)


# ---------------------------------------------------------------- the check (CI: no Chrome, no CAD model, no network)
def digest(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def record(dirs, reports):
    """data/built.json: from which sources each edition's data was made, and the hash of that data"""
    out = {}
    for (e, d) in sorted(reports):
        out[f"{d}/{e}"] = [source_hash(e, d), digest(os.path.join(OUT, "data", d, f"{e}.json"))]
    write("data/built.json", json.dumps(out, indent=0, sort_keys=True))


def unit_words(exp, d):
    """the judged words of a localized edition, from locales/ itself (independent of how the data was made):
    [(id, words)] of every title and paragraph, and [(id, words)] of the comic lines"""
    load = lambda p: yaml.load(open(p, encoding="utf-8"), Loader=yaml.CSafeLoader) if os.path.exists(p) else {}
    y = load(os.path.join(ROOT, "locales", LANGS[d]["src"], f"{exp}.yaml"))
    if d == "en-us":        # a variant of the master: its own units, else the word table, else the English words
        import l10n
        sh = load(os.path.join(ROOT, "locales", LANGS[d]["src"], "shared.yaml"))
        own = {u["src"]: u["tgt"] for u in sh.get("units", []) + y.get("units", []) if u.get("tgt")}
        word = l10n.word_table(sh.get("words"))
        y = dict(units=[dict(u, tgt=own.get(u["src"]) or word(u["src"]) or u["src"]) for u in l10n.story_units(exp)])
    para, lines = [], []
    for u in y["units"]:
        t = u.get("tgt")
        if not t:
            continue
        if u["kind"] in ("para", "title"):
            h = render_words(t)
            if h:
                para.append((u["id"], h))
        elif u["kind"] in ("caption", "bubble"):
            lines.append((u["id"], re.sub(r"\s+", "", t)))
    return para, lines


def render_words(md):
    import markdown
    from lxml import html as LH
    h = markdown.markdown(md, extensions=["tables", "attr_list", "md_in_html", "sane_lists"])
    if not h.strip():
        return ""
    el = LH.fragment_fromstring(h, create_parent="div")
    for st in el.iter("style"):
        st.text = ""
    for m in el.iter("img"):
        m.tail = m.tail or ""
    return re.sub(r"\s", "", B.norm("".join(el.itertext())))


def _check_en(exp):
    """build the English data again in memory and compare it with the committed file"""
    global write
    made, keep = {}, write
    write = lambda rel, data: made.__setitem__(rel, data)
    try:
        build_episode(exp, "en")
    except SystemExit as e:
        return [str(e)]
    finally:
        write = keep
    bad = []
    for rel, data in made.items():
        p = os.path.join(OUT, rel)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != data:
            bad.append(f"{rel} differs from what the sources of {exp} give (run make app)")
    p = os.path.join(OUT, "data", "en", f"{exp}.json")
    return bad[:3] + (twins(exp, "en", json.load(open(p, encoding="utf-8"))) if os.path.exists(p) else [])


def twins(exp, d, data, en=None):
    """every safety word inside a picture stands as text with it: collected here from the finished data, line by line"""
    bad, code = [], "en" if d.startswith("en") else d
    names = None if en is None else {b["name"] for s in en["sections"] for b in B.walk(s["blocks"]) if b["t"] == "fig" and (b.get("safe") or b.get("facts"))}
    for s in data["sections"]:
        for b in B.walk(s["blocks"]):
            if b["t"] != "fig":
                continue
            words = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<text.*?</text>", b.get("text") or "", re.S)] + (b.get("inside") or [])
            said = " | ".join([f["s"] for f in b.get("facts") or []] + (b.get("safe") or []))
            flat = re.sub(r"[\s-]", "", said)
            if b.get("facts") or s["role"] == "cover" and any(re.search(B.WARN[code], w, re.I) for w in words):
                need = words
                if len(words) > 1 and any(re.search(B.WARN[code], w, re.I) for w in words) and not (b.get("facts") or [{}])[0].get("warn"):
                    bad.append(f"{exp} {d} {b['id']}: the grown-up warning is not the first of the cover's facts")
            elif names is None or b["name"] in names:
                need = [w for w in words if re.search(B.SAFE[code], w, re.I)]
                if names and not need and not b.get("safe"):
                    bad.append(f"{exp} {d} {b['id']} ({b['name']}): the English picture has safety words, this one shows none")
            else:
                need = []
            bad += [f"{exp} {d} {b['id']} ({b['name']}): {w!r} is only inside the picture" for w in need if re.sub(r"[\s-]", "", w) not in flat]
    return bad


def _check_local(a):
    exp, d = a
    p = os.path.join(OUT, "data", d, f"{exp}.json")
    if not os.path.exists(p):
        return [f"data/{d}/{exp}.json is missing"]
    data = json.load(open(p, encoding="utf-8"))
    flat = re.sub(r"\s", "", "".join(B.words_of(s["blocks"]) for s in data["sections"]))
    para, lines = unit_words(exp, d)
    bad = [f"{exp} {d}: the judged unit {i} is not in the app, whole and unchanged: {w[:80]!r}" for i, w in para if w not in flat]
    said = {re.sub(r"\s+", "", l.get("t") or l["s"]) for s in data["sections"] for b in B.walk(s["blocks"]) if b["t"] == "comic" for q in b["panels"] for l in q.get("lines") or []}
    drawn = ["".join(re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", x))) for x in re.findall(r"<text.*?</text>", b["text"], re.S))
             for s in data["sections"] for b in B.walk(s["blocks"]) if b.get("text")] + ["".join(re.sub(r"\s+", "", x) for x in b["inside"]) for s in data["sections"] for b in B.walk(s["blocks"]) if b.get("inside")]
    lines = [(i, w) for i, w in lines if not any(w in x for x in drawn)]       # a bubble that is not on a story page is in its picture
    if d != "en-us":
        bad += [f"{exp} {d}: the comic line {i} is not in the app: {w[:80]!r}" for i, w in lines if w not in said]
    en = json.load(open(os.path.join(OUT, "data", "en", f"{exp}.json"), encoding="utf-8"))
    ids = lambda x: [b["id"] for s in x["sections"] for b in B.walk(s["blocks"]) if b["t"] == "fig"]        # drawings are kept by picture
    fields = lambda x: re.findall(r'data-nf=\\"([^"\\]+)|"nf":"([^"]+)"|"id":"(p\d+\.\d+\.\d+)"', dumps(x))
    bad += twins(exp, d, data, en)
    if ids(en) != ids(data) or fields(en) != fields(data):
        bad.append(f"{exp} {d}: pictures or places to write differ from the English edition: notes would not follow a language switch")
    return bad


def check():
    bad = []
    built = json.load(open(os.path.join(OUT, "data", "built.json"), encoding="utf-8"))
    want = {f"{d}/{e}" for d in LANGS for e in CORE} | {f"en/{e}" for e in EXTRAS}
    bad += [f"{k}: no data in site/app (run make app)" for k in sorted(want - set(built))]
    for k in sorted(want & set(built)):
        d, e = k.split("/")
        if built[k][0] != source_hash(e, d):
            bad.append(f"{k}: its sources changed after the app was built (run make app)")
        if built[k][1] != digest(os.path.join(OUT, "data", d, f"{e}.json")):
            bad.append(f"data/{k}.json was changed by hand or by an unfinished build (run make app)")
    with cf.ProcessPoolExecutor() as ex:
        for r in ex.map(_check_en, CORE + EXTRAS):
            bad += r
        for r in ex.map(_check_local, [(e, d) for d in LANGS if d != "en" for e in CORE]):
            bad += r
    named = set()
    for d in LANGS:
        f = json.load(open(os.path.join(OUT, "data", d, "files.json"), encoding="utf-8"))
        named |= set(f["base"]["files"]) | {x for e in f["episodes"].values() for x in e["files"]}
        for e, x in f["episodes"].items():
            used = set(re.findall(r'"src":"(img/[^"]+)"', open(os.path.join(OUT, "data", d, f"{e}.json"), encoding="utf-8").read()))
            if used != set(x["files"][1:]):
                bad.append(f"data/{d}/files.json: the pictures of {e} are not the ones its data uses")
    have = {"img/" + f for f in os.listdir(os.path.join(OUT, "img"))}
    bad += [f"{f}: missing" for f in sorted(named) if not os.path.exists(os.path.join(OUT, f))][:5]
    bad += [f"{f}: no edition uses it" for f in sorted(have - named)][:5]
    for f in sorted(have):
        if digest_name(os.path.join(OUT, f)) != os.path.basename(f)[:-4]:
            bad.append(f"{f}: its name is not the hash of its content")
    bad += static(check=True)
    for b in bad:
        print("FAIL", b)
    size = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fn in os.walk(OUT) for f in fn)
    print(f"build_app --check: {'FAILED, ' + str(len(bad)) + ' problems' if bad else 'site/app matches its sources'} "
          f"({len(built)} booklets in {len(LANGS)} languages, {len(have)} pictures, {size / 1e6:.0f} MB)")
    return 1 if bad else 0


def digest_name(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:12]


def files_lists(dirs, reports, maps):
    for d in dirs:
        eps = {}
        for (exp, dd), r in sorted(reports.items()):
            if dd == d:
                size = sum(r["figs"].values()) + os.path.getsize(os.path.join(OUT, "data", d, f"{exp}.json"))
                eps[exp] = dict(bytes=size, files=[f"data/{d}/{exp}.json"] + [f"img/{n}.svg" for n in sorted(r["figs"])])
        base = [f"data/{d}/map.json", f"data/{d}/safety.json"] + [f"img/{n}.svg" for n in maps.get(d, {})]
        write(f"data/{d}/files.json", dumps(dict(v=1, base=dict(bytes=sum(os.path.getsize(os.path.join(OUT, f)) for f in base), files=base), episodes=eps)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--static", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--dirs", nargs="*")
    ap.add_argument("--jobs", type=int, default=6)
    a = ap.parse_args()
    if a.check:
        sys.exit(check())
    if a.static:
        print(f"build_app: {static()} static files")
        return
    dirs = list(LANGS)
    want = a.dirs or dirs
    jobs = [(e, [d for d in want if e in CORE or d == "en"]) for e in CORE + EXTRAS if not a.only or e in a.only]
    bad = []
    if not a.only and not a.dirs:                # a whole build: first what all languages share
        with cf.ProcessPoolExecutor(a.jobs, max_tasks_per_child=1) as ex:
            for f in [ex.submit(_prepare, e) for e in CORE + EXTRAS]:
                f.result()
        measure_letters()
        with cf.ProcessPoolExecutor(a.jobs) as ex:
            m = {e: v for e, v in zip(CORE + EXTRAS, ex.map(find_margins, CORE + EXTRAS)) if v}
        open(MARGINS, "w", encoding="utf-8").write(json.dumps(m, indent=1, sort_keys=True) + "\n")
    with cf.ProcessPoolExecutor(a.jobs, max_tasks_per_child=1) as ex:      # a new process for each episode: their drawing modules share names
        for f in cf.as_completed([ex.submit(_job, j) for j in jobs if j[1]]):
            for exp, d, rep, err in f.result():
                if err:
                    bad.append(err)
                    print(err, file=sys.stderr, flush=True)
    reports = {}
    for d in dirs:
        for e in CORE + EXTRAS:
            p = os.path.join(REPORTS, d, f"{e}.json")
            if os.path.exists(p) and os.path.exists(os.path.join(OUT, "data", d, f"{e}.json")):
                reports[(e, d)] = json.load(open(p))
    for (exp, d), r in reports.items():
        en = reports.get((exp, "en"))
        if en and en["fields"] != r["fields"]:
            bad.append(f"{exp} {d}: the places to write differ from the English edition ({len(r['fields'])} / {len(en['fields'])})")
        if en and en["steps"] != r["steps"]:
            bad.append(f"{exp} {d}: steps differ from the English edition: {r['steps']} / {en['steps']}")
    maps = {}
    for d in dirs:
        maps[d] = map_data(d)
        safety_data(d)
    index(dirs, reports)
    files_lists(dirs, reports, maps)
    record(dirs, reports)
    if not a.only and not a.dirs and not bad:          # a whole build: pictures that no edition uses any more go
        used = {f"{n}.svg" for r in reports.values() for n in r["figs"]} | {f"{n}.svg" for m in maps.values() for n in m}
        for f in set(os.listdir(os.path.join(OUT, "img"))) - used:
            os.remove(os.path.join(OUT, "img", f))
    static()
    print(f"build_app: {len(reports)} booklets; " + ", ".join(f"{d} {sum(1 for k in reports if k[1] == d)}" for d in dirs))
    if bad:
        print("\n".join(bad))
        die(f"{len(bad)} problems")


if __name__ == "__main__":
    main()
