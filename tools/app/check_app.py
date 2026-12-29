#!/usr/bin/env python3
"""Static checks of the tablet and phone app in site/app/ (make app-check, part of make site-check). Exit 1 on any failure.

    python -I tools/app/check_app.py [--strings]

Standard library and PyYAML only, no browser. Checks: every file named by index.html, the manifest, the service
worker's list, data/index.json and data/<dir>/files.json exists; every picture in img/ is used; every link
#/<dir>/<EP>/<place> in the data names a page, step, panel or block that exists; no address of another host in any
file (only the project's repository and its release downloads); no eval, new Function or document.write; every string
key used in the scripts has its English text; the five other languages have the same keys and placeholders and are
translated (site-src/app/strings/same.json lists the words that are rightly the same as in English), from the English
there is now (strings/source.json); the manifest
fields an installable app needs; the sizes (at most 1 MB a file, 200 MB in all).
--strings runs the string checks only.
"""
import json
import os
import re
import struct
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
APP = os.path.join(ROOT, "site", "app")
SRC = os.path.join(ROOT, "site-src", "app")
STR = os.path.join(SRC, "strings")
FILE_LIMIT = 1_000_000
TOTAL_LIMIT = 200_000_000
TEXT_EXT = (".html", ".js", ".mjs", ".css", ".json", ".svg", ".webmanifest")
NOT_A_REQUEST = ("http://www.w3.org/",)          # XML namespace names, never fetched
URL = re.compile(r"""\b(?:https?|wss?):\\?/\\?/[^\s"'<>\\)`]*""", re.I)
# //host without a scheme, where a browser would load it: after a quote, "(" or "="
BARE_URL = re.compile(r"""["'(=]\s*//[a-z0-9-]+(?:\.[a-z0-9-]+)+[^\s"'<>)]*""", re.I)
BAD_JS = (("eval", re.compile(r"(?<![\w.$])eval\s*\(")), ("new Function", re.compile(r"\bnew\s+Function\s*\(")),
          ("document.write", re.compile(r"\bdocument\s*\.\s*write(?:ln)?\s*\(")))
T_CALL = re.compile(r"""(?<![\w.$])t\(\s*(['"])([a-z][\w-]*\.[\w.+-]*)\1\s*[,)]""")
PLACEHOLDER = re.compile(r"\{(\w+)\}")
ROUTE = re.compile(r"""#/([a-z][a-z-]*)/([^"'\\\s<>&?]*)""")

fails = []


def fail(msg):
    fails.append(msg)


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        fail(f"{os.path.relpath(path, ROOT)}: {e}")
        return None


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def walk(x):
    if isinstance(x, dict):
        yield x
        for v in x.values():
            yield from walk(v)
    elif isinstance(x, list):
        for v in x:
            yield from walk(v)


def strings_of(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from strings_of(v)
    elif isinstance(x, list):
        for v in x:
            yield from strings_of(v)


# ---------------------------------------------------------------- strings

def check_strings():
    cfg = yaml.safe_load(read(os.path.join(ROOT, "site-src", "site.yaml")))
    dirs = [l["dir"] for l in cfg["languages"]]
    en_dir = os.path.join(STR, "en")
    spaces = sorted(f for f in os.listdir(en_dir) if f.endswith(".json"))
    en = {f: load(os.path.join(en_dir, f)) or {} for f in spaces}
    same_path = os.path.join(STR, "same.json")
    same = (load(same_path) or {}) if os.path.exists(same_path) else {}
    keys = {f"{f[:-5]}.{k}" for f, words in en.items() for k in words}
    for d in dirs:
        if d == "en":
            continue
        ddir = os.path.join(STR, d)
        have = sorted(f for f in os.listdir(ddir) if f.endswith(".json")) if os.path.isdir(ddir) else []
        for f in have:
            if f not in en:
                fail(f"strings/{d}/{f}: there is no English file of this name")
        for f in spaces:
            words = (load(os.path.join(ddir, f)) or {}) if f in have else {}
            ns = f[:-5]
            for k in sorted(set(words) - set(en[f])):
                fail(f"strings/{d}/{f}: key {k} is not in English")
            missing = sorted(set(en[f]) - set(words))
            if missing and d != "en-us":
                fail(f"strings/{d}/{f}: {len(missing)} missing: {', '.join(missing[:8])}{' ...' if len(missing) > 8 else ''}")
            for k in sorted(set(words) & set(en[f])):
                v, e = words[k], en[f][k]
                if not isinstance(v, str) or not v.strip() and e.strip():
                    fail(f"strings/{d}/{f}: {k} is empty or not a text")
                    continue
                if sorted(PLACEHOLDER.findall(v)) != sorted(PLACEHOLDER.findall(e)):
                    fail(f"strings/{d}/{f}: {k} has placeholders {PLACEHOLDER.findall(v)}, English {PLACEHOLDER.findall(e)}")
                if "\u2014" in v:
                    fail(f"strings/{d}/{f}: {k} has an em dash")
                words_in_english = re.search(r"[A-Za-z]{2,}", PLACEHOLDER.sub("", e))
                if d != "en-us" and v == e and words_in_english and f"{ns}.{k}" not in same.get(d, []):
                    fail(f"strings/{d}/{f}: {k} is not translated ({e!r}); if it is rightly the same, list it in strings/same.json")
    for d, ks in same.items():
        for k in ks:
            if k not in keys:
                fail(f"strings/same.json: {d}: {k} is not a key")
    # source.json holds the English each translation was made from: a changed English sentence is found here
    src_path = os.path.join(STR, "source.json")
    made_from = (load(src_path) or {}) if os.path.exists(src_path) else {}
    for f, words in en.items():
        for k, v in words.items():
            key = f"{f[:-5]}.{k}"
            if made_from.get(key) != v:
                fail(f"strings/source.json: the English of {key} is new or changed: translate it again, then copy it into source.json")
    used = 0
    js = os.path.join(SRC, "js")
    for f in sorted(os.listdir(js)):
        if not f.endswith(".js"):
            continue
        code = re.sub(r"/\*.*?\*/|^\s*//.*?$", "", read(os.path.join(js, f)), flags=re.S | re.M)
        for m in T_CALL.finditer(code):
            used += 1
            k = m.group(2)
            # a key ending in "." is put together at run time (t('reader.box.' + kind))
            if not (k in keys or k.endswith(".") and any(x.startswith(k) for x in keys)):
                fail(f"site-src/app/js/{f}: t('{k}') has no English text")
    print(f"check_app: {len(keys)} strings, {len(dirs)} languages, {used} literal uses in the scripts")


# ---------------------------------------------------------------- files

def app_file(ref, base, where):
    """the path under site/app of a relative reference made by the file `base`; None for a hash or outside link"""
    ref = ref.split("#")[0].split("?")[0]
    if not ref or re.match(r"^[a-z][a-z0-9+.-]*:", ref, re.I):
        return None
    if ref.startswith("/"):
        fail(f"{where}: root address {ref!r} (the app uses relative links)")
        return None
    p = os.path.normpath(os.path.join(os.path.dirname(base), ref))
    if p.startswith(".."):
        return None                     # the family site around the app: tools/site/check_site.py and linkcheck
    if ref.endswith("/") or p == ".":
        p = os.path.normpath(os.path.join(p, "index.html"))
    return p.replace(os.sep, "/")


def need(rel, where):
    if rel is not None and not os.path.isfile(os.path.join(APP, rel)):
        fail(f"{where}: names {rel}, which is not in site/app/")


def png_size(path):
    with open(path, "rb") as f:
        b = f.read(24)
    return struct.unpack(">II", b[16:24]) if b[:8] == b"\x89PNG\r\n\x1a\n" else None


def check_shell():
    """index.html, manifest, service worker"""
    ix = os.path.join(APP, "index.html")
    if not os.path.isfile(ix):
        fail("index.html is missing")
        return
    page = read(ix)
    for ref in re.findall(r"""\b(?:href|src)\s*=\s*["']([^"']*)["']""", page):
        need(app_file(ref, "index.html", "index.html"), "index.html")
    for f in sorted(os.listdir(os.path.join(APP, "js"))) if os.path.isdir(os.path.join(APP, "js")) else []:
        src = read(os.path.join(APP, "js", f))
        for ref in re.findall(r"""(?:\bfrom\s+|\bimport\s*\(\s*|\bimport\s+)["'](\.[^"']*)["']""", src):
            need(app_file(ref, f"js/{f}", f"js/{f}"), f"js/{f}")
    m = re.search(r"""<link\b[^>]*rel=["']manifest["'][^>]*href=["']([^"']+)["']""", page)
    if not m:
        fail("index.html: no manifest link")
    else:
        check_manifest(m.group(1))
    sw = os.path.join(APP, "sw.js")
    if not os.path.isfile(sw):
        fail("sw.js is missing: the app does not work offline")
        return
    src = read(sw)
    if "/*@CORE@*/" in src or "/*@VERSION@*/" in src:
        fail("sw.js: the build did not fill its list or version")
    m = re.search(r"""\bconst\s+CORE\s*=\s*(\[.*?\])\s*;""", src, re.S)
    try:
        core = json.loads(m.group(1))
    except (AttributeError, ValueError):
        fail("sw.js: no list `const CORE = [...]`")
        return
    if not core:
        fail("sw.js: the precache list is empty")
    for ref in core:
        need(app_file(ref, "sw.js", "sw.js"), "sw.js")
    for must in ("index.html", "data/index.json", "manifest.webmanifest"):
        if must not in core:
            fail(f"sw.js: the precache list lacks {must}")


def check_manifest(ref):
    rel = app_file(ref, "index.html", "index.html")
    need(rel, "index.html")
    if not rel or not os.path.isfile(os.path.join(APP, rel)):
        return
    m = load(os.path.join(APP, rel))
    if m is None:
        return
    want = {"id": "/stemjourney/app/", "start_url": "./", "scope": "./", "display": "standalone"}
    for k, v in want.items():
        if m.get(k) != v:
            fail(f"manifest: {k} must be {v!r}, it is {m.get(k)!r}")
    for k in ("name", "short_name", "theme_color", "background_color", "icons"):
        if not m.get(k):
            fail(f"manifest: {k} is missing")
    pngs = set()
    icons = list(m.get("icons") or []) + [i for s in m.get("shortcuts") or [] for i in s.get("icons") or []]
    for i in icons + list(m.get("screenshots") or []):
        p = app_file(i.get("src", ""), rel, "manifest")
        need(p, "manifest")
        if p and p.endswith(".png") and os.path.isfile(os.path.join(APP, p)):
            size = png_size(os.path.join(APP, p))
            if size is None or i.get("sizes") != f"{size[0]}x{size[1]}":
                fail(f"manifest: {p} is {size}, declared {i.get('sizes')}")
            if i in (m.get("icons") or []):
                pngs.update((i.get("sizes"), pur) for pur in (i.get("purpose") or "any").split())
    for size in ("192x192", "512x512"):
        for pur in ("any", "maskable"):
            if (size, pur) not in pngs:
                fail(f"manifest: no PNG icon {size} with purpose {pur}")
    for s in m.get("shortcuts") or []:
        u = s.get("url", "")
        need(app_file(u, rel, "manifest"), "manifest")


# ---------------------------------------------------------------- data

def check_download(u, where, repo, assets):
    pre = f"https://github.com/{repo}/releases/latest/download/"
    if not (u.startswith(pre) and u[len(pre):] in assets):
        fail(f"{where}: {u!r} is not a download named in release/assets.json")


def targets(path):
    """the places of one episode's data: section ids, block ids, step-N, panel-N"""
    out = set()
    for d in walk(load(path) or {}):
        for k in ("id",):
            if isinstance(d.get(k), str):
                out.add(d[k])
        if d.get("step") is not None:              # a step's own key: "5", or "5@7" when page 7 counts again
            out.add(f"step-{d.get('key') or d['step']}")
    return out


def check_data(repo, assets):
    index = load(os.path.join(APP, "data", "index.json"))
    if not index:
        return
    dirs = [l["dir"] for l in index["langs"]]
    cfg = yaml.safe_load(read(os.path.join(ROOT, "site-src", "site.yaml")))
    if dirs != [l["dir"] for l in cfg["languages"]]:
        fail(f"data/index.json: languages {dirs} differ from site-src/site.yaml")
    used_img = set()
    known = {}        # (dir, ep) -> places
    eds = index["editions"]
    ids = {d: {e["id"] for e in eds[d]["episodes"] + eds[d]["extras"]} for d in eds}
    for d in dirs:
        ed = eds.get(d)
        if ed is None:
            fail(f"data/index.json: no edition {d}")
            continue
        for e in ed["episodes"] + ed["extras"]:
            for f in (e.get("files") or {}).values():
                if f:
                    check_download(f["u"], f"index.json {d} {e['id']}", repo, assets)
            if e.get("ready"):
                owner = e.get("dir") or d
                need(f"data/{owner}/{e['id']}.json", f"index.json {d} {e['id']}")
        for f in (ed.get("files") or {}).values():
            if f:
                check_download(f["u"], f"index.json {d}", repo, assets)
        for name in ("map", "safety"):
            need(f"data/{d}/{name}.json", f"index.json {d}")
        fl = os.path.join(APP, "data", d, "files.json")
        if not os.path.isfile(fl):
            fail(f"data/{d}/files.json is missing")
            continue
        fl = load(fl) or {}
        for name, group in [("base", fl.get("base"))] + sorted((fl.get("episodes") or {}).items()):
            for ref in (group or {}).get("files", []):
                need(ref, f"data/{d}/files.json {name}")
    dd = os.path.join(APP, "data")
    cards = 0
    for dp, _, fn in os.walk(dd):
        for f in sorted(fn):
            if not f.endswith(".json"):
                continue
            path = os.path.join(dp, f)
            rel = os.path.relpath(path, APP).replace(os.sep, "/")
            text = read(path)
            used_img.update(re.findall(r"img/[\w.-]+\.(?:svg|png|jpg|webp)", text))
            obj = load(path)
            if obj is None:
                continue
            for s in strings_of(obj):
                if "#/" not in s:
                    continue
                for m in ROUTE.finditer(s):
                    check_route(m.group(1), m.group(2).rstrip("/"), rel, dirs, ids, known)
            cards += 1
    for ref in sorted(used_img):
        need(ref, "data")
    imgdir = os.path.join(APP, "img")
    have = {f"img/{f}" for f in os.listdir(imgdir)} if os.path.isdir(imgdir) else set()
    orphan = sorted(have - used_img)
    if orphan:
        fail(f"{len(orphan)} pictures in img/ that no data names: {', '.join(orphan[:6])}{' ...' if len(orphan) > 6 else ''}")
    print(f"check_app: {cards} data files, {len(used_img)} pictures named, {len(have)} in img/")


def check_route(d, rest, where, dirs, ids, known):
    link = f"#/{d}/{rest}"
    if d not in dirs:
        fail(f"{where}: {link}: no language {d}")
        return
    parts = [p for p in rest.split("/") if p]
    if not parts or parts[0] in ("notes", "safety", "settings"):
        if len(parts) > 1:
            fail(f"{where}: {link}: no such page")
        return
    if parts[0] == "map":
        if len(parts) > 2 or len(parts) == 2 and parts[1] not in ids[d]:
            fail(f"{where}: {link}: no such circle")
        return
    ep = parts[0]
    if ep not in ids[d]:
        fail(f"{where}: {link}: no adventure {ep} in {d}")
        return
    if len(parts) == 1:
        return
    owner = d if os.path.isfile(os.path.join(APP, "data", d, f"{ep}.json")) else "en"
    path = os.path.join(APP, "data", owner, f"{ep}.json")
    if (owner, ep) not in known:
        known[(owner, ep)] = targets(path) if os.path.isfile(path) else set()
    if len(parts) > 2 or parts[1] not in known[(owner, ep)]:
        fail(f"{where}: {link}: no such place")


# ---------------------------------------------------------------- every file

def check_content(repo, assets):
    repo_url = f"https://github.com/{repo}"
    pre = f"{repo_url}/releases/latest/download/"
    total, count, biggest = 0, 0, (0, "")
    by_top = {}
    for dp, dn, fn in os.walk(APP):
        dn.sort()
        for f in sorted(fn):
            path = os.path.join(dp, f)
            rel = os.path.relpath(path, APP).replace(os.sep, "/")
            if f == ".DS_Store":
                continue
            if f.endswith(".tmp") or os.path.islink(path):
                fail(f"{rel}: a temporary file or a link")
                continue
            size = os.path.getsize(path)
            total += size
            count += 1
            biggest = max(biggest, (size, rel))
            top = rel.split("/")[0] if "/" in rel else "(shell)"
            by_top[top] = by_top.get(top, 0) + size
            if size > FILE_LIMIT:
                fail(f"{rel}: {size} bytes (limit {FILE_LIMIT})")
            if not f.endswith(TEXT_EXT):
                continue
            text = read(path)
            for u in URL.findall(text):
                u = u.replace("\\/", "/").rstrip(".,;:")
                if u.startswith(NOT_A_REQUEST) or u.rstrip("/") == repo_url or u.startswith(pre) and u[len(pre):] in assets:
                    continue
                # a script may put a download together from the prefix
                if u == pre and f.endswith(".js"):
                    continue
                fail(f"{rel}: address of another host: {u[:120]}")
            for u in BARE_URL.findall(text):
                fail(f"{rel}: address without a scheme: {u[:120]}")
            if f.endswith((".js", ".mjs", ".html", ".svg")):
                for name, rx in BAD_JS:
                    if rx.search(text):
                        fail(f"{rel}: {name}")
            if f.endswith(".svg") and re.search(r"<script\b|\son[a-z]+\s*=", text):
                fail(f"{rel}: a script in a picture")
    if total > TOTAL_LIMIT:
        fail(f"site/app/ is {total / 1e6:.0f} MB (limit {TOTAL_LIMIT / 1e6:.0f})")
    print(f"check_app: {count} files, {total / 1e6:.1f} MB ("
          + ", ".join(f"{k} {v / 1e6:.1f}" for k, v in sorted(by_top.items())) + f"); largest {biggest[1]} {biggest[0] / 1e3:.0f} kB")


def main():
    only_strings = "--strings" in sys.argv[1:]
    check_strings()
    if not only_strings:
        if not os.path.isdir(APP):
            fail("site/app/ is missing: run make app")
        else:
            repo = yaml.safe_load(read(os.path.join(ROOT, ".github", "protected.yaml")))["repo"]
            assets = {a["name"] for a in json.load(open(os.path.join(ROOT, "release", "assets.json"), encoding="utf-8"))["assets"]}
            check_shell()
            check_data(repo, assets)
            check_content(repo, assets)
    for m in fails[:60]:
        print("FAIL", m)
    if len(fails) > 60:
        print(f"... and {len(fails) - 60} more")
    print(f"check_app: FAILED ({len(fails)} failures)" if fails else "check_app: all checks passed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
