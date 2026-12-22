#!/usr/bin/env python3
"""Localized editions of a built episode (design/L10N.md; how-to: locales/README.md).

    l10n.py extract MC-1              # English master -> locales/_catalog/MC-1.yaml (generated, do not edit)
    l10n.py init MC-1 it              # create or refresh locales/it/MC-1.yaml (keeps existing translations)
    l10n.py build MC-1 it-IT          # -> dist/it-IT/pdf-a4/MC-1.pdf, previews and a pre-check report
    l10n.py build MC-1 it-IT --edition full      # Italian in the bubbles too (comparison only)
    l10n.py build MC-1 en-US --paper a4          # override the locale's paper size
    l10n.py scale MC-1                # the bilingual panel scale each translated language needs
    l10n.py status                       # -> locales/STATUS.md
    l10n.py enus-check [ID ...]          # after a shared.yaml change: rebuild the en-US editions in scratch/, diff the text
build exits 0 when the pre-check says OK and 1 when it says FAIL.

The English master in content/ is never edited. A build copies content/<id> into scratch/l10n/<locale>/ (a mirror
of the repo made of symlinks), runs the episode's own make_comic.py there with the text hooks below, swaps the
figure labels and the story.md paragraphs, and renders with tools/render.py.

Translation units (one list per episode and language, matched by id AND exact English source):
    bubble / caption / fx   comic text, through tools/comic.py (Panel.say / caption / fx)
    role                    the who's who strip (tools/whoswho.py)
    label                   every <text> leaf of the other figures (parts tray, steps, kit strip, tiles, ...)
    title / para            story.md: the title, box titles and paragraphs
A unit whose English source changed is STALE: it falls back to English and the report says so.

Editions (locales/locales.yaml):
    bilingual   comic story pages keep the English bubbles; the translation is printed under each panel at the
                bubble's type size; everything else is in the target language
    full        everything in the target language
    variant     same language as the master (en-US): word table + optional overrides, laid out like "full"
"""
import argparse
import contextlib
import hashlib
import html
import io
import os
import re
import runpy
import shutil
import subprocess
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOC = os.path.join(ROOT, "locales")
PY = sys.executable
sys.path.insert(0, os.path.join(ROOT, "tools"))
import ids as IDS   # experiment ids: order, tier, validity (id rename, 2026-11-26)

GLOSS_MM = 4.0        # the line under a panel: 11.3 pt, the bubble's own size (never smaller; design/L10N.md §3)
GLOSS_LH = 1.3
GLOSS_PAD = 1.6       # panel -> its gloss
ROW_GAP = 3.0         # gloss -> next row of panels
NOT_MIRRORED = {"content", "scratch", "dist", "locales", "workers", "quarantine", "Inputs", "inputs"}


# ---------------------------------------------------------------- yaml helpers
class _Dumper(yaml.SafeDumper):
    pass


def _str(dumper, data):
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style="|" if "\n" in data else None)


_Dumper.add_representer(str, _str)


def load(path, default=None):
    if not os.path.exists(path):
        return default
    return yaml.load(open(path, encoding="utf-8"), Loader=yaml.SafeLoader) or default


def dump(path, data, header=""):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    body = yaml.dump(data, Dumper=_Dumper, allow_unicode=True, sort_keys=False, width=10000)
    tmp = f"{path}.{os.getpid()}.tmp"                  # atomic: agents for other languages may be reading it
    open(tmp, "w", encoding="utf-8").write(header + body)
    os.replace(tmp, path)


def registry():
    return load(os.path.join(LOC, "locales.yaml"))["locales"]


def letters(s):
    return len(re.findall(r"[^\W\d_]", s))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:28]


# ---------------------------------------------------------------- the mirror a build runs in
def workroot(tag, exp):
    wr = os.path.join(ROOT, "scratch", "l10n", tag)
    os.makedirs(os.path.join(wr, "content"), exist_ok=True)
    for name in os.listdir(ROOT):
        src, dst = os.path.join(ROOT, name), os.path.join(wr, name)
        if name.startswith(".") or name in NOT_MIRRORED or not os.path.isdir(src) or os.path.lexists(dst):
            continue
        os.symlink(src, dst)
    for name in os.listdir(os.path.join(ROOT, "content")):          # other content (the map, other episodes): read-only links
        src, dst = os.path.join(ROOT, "content", name), os.path.join(wr, "content", name)
        if name != exp and os.path.isdir(src) and not os.path.lexists(dst):
            os.symlink(src, dst)
    c = os.path.join(wr, "content", exp)
    if os.path.islink(c):
        os.unlink(c)
    elif os.path.exists(c):
        shutil.rmtree(c)
    shutil.copytree(os.path.join(ROOT, "content", exp), c, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    ft = os.path.join(ROOT, "scratch", exp, "fig_tmp")
    wft = os.path.join(wr, "scratch", exp, "fig_tmp")
    if os.path.exists(wft):
        shutil.rmtree(wft)
    if os.path.exists(ft):
        shutil.copytree(ft, wft)
    else:
        os.makedirs(wft)
    return wr


# ---------------------------------------------------------------- the comic hooks
class Ctx:
    """one pass over an episode: mode 'record' (extract) or 'apply' (build)"""

    def __init__(self, mode, edition="full", lookup=None, boxes=None, k=1.0, gloss=None):
        self.mode, self.edition, self.k = mode, edition, k
        self.lookup = lookup or (lambda uid, src, kind: None)
        self.boxes = boxes or {}
        self.gloss = gloss or {}          # panel number -> [(word, bold)] (bilingual)
        self.units, self.pages, self.lines = [], [], set()
        self.files, self.skip, self.lint = {}, set(), []

    @property
    def bi(self):
        return self.mode == "apply" and self.edition == "bilingual"


def is_story(page):
    return len(page.panels) >= 2 and page.frame and not page.lineart


def unit_id(panel, kind, who=None):
    page = panel.page
    seen = page.__dict__.setdefault("_l10n_seen", {})
    base = (f"c.p{page.first + panel.i:02d}" if is_story(page) else slug(page.title)) + "." + (who or kind)
    seen[base] = seen.get(base, 0) + 1
    return base if seen[base] == 1 else f"{base}.{seen[base]}"


def install(ctx):
    import comic
    import whoswho as W
    P, CP = comic.Panel, comic.ComicPage
    if not hasattr(comic, "_l10n_orig"):
        comic._l10n_orig = (P.say, P.caption, P.fx, CP.save, CP.render, W.whoswho)
    o_say, o_cap, o_fx, o_save, o_render, o_ww = comic._l10n_orig

    def text_for(panel, kind, src, who=None):
        ids = panel.__dict__.setdefault("_l10n_ids", {})      # a script may place the same bubble twice (trial, then final)
        new = (kind, who, src) not in ids
        uid = ids.setdefault((kind, who, src), unit_id(panel, kind, who) if new else None)
        n = panel.page.first + panel.i if is_story(panel.page) else None
        if ctx.mode == "record":
            if new:
                ctx.units.append(dict(id=uid, kind=kind, src=src, panel=n, where=panel.page.title))
            return uid, src
        if ctx.bi and is_story(panel.page):
            return uid, src                                   # the bubble stays English; the gloss carries the translation
        if kind == "fx":
            return uid, ctx.lookup(uid, src, kind) or src     # sound words: only when a translation was written
        return uid, ctx.lookup(uid, src, kind) or src

    def set_top(uid, top):
        """record where a comic unit sits (its top edge, panel mm): the gloss under the panel follows reading order"""
        if ctx.mode == "record":
            for u in ctx.units:
                if u["id"] == uid:
                    u["top"] = round(float(top), 1)

    def say(self, who, text, x, y, w=None, size=comic.BUBBLE_MM, lines=None, tail_to=None):
        uid, new = text_for(self, "bubble", text, who)
        if new != text:
            text, lines = new, None
        if ctx.bi and is_story(self.page):
            size = size / ctx.k                               # printed size stays 11.3 pt on the smaller panel
            w = w / ctx.k if w else w
            lines = None
        g = ctx.boxes.get(uid, {})
        r = o_say(self, who, text, g.get("x", x), g.get("y", y), g.get("w", w), size, lines, tail_to)
        ctx.lines.update(self.bubbles[-1]["lines"])
        b = self.bubbles[-1]
        set_top(uid, b["cy"] - b["h"] / 2)
        return r

    def caption(self, text, x=None, y=None, w=None, size=comic.CAPTION_MM):
        uid, text = text_for(self, "caption", text)
        if ctx.bi and is_story(self.page):
            size = size / ctx.k
        g = ctx.boxes.get(uid, {})
        r = o_cap(self, text, g.get("x", x), g.get("y", y), g.get("w", w), size)
        ctx.lines.update(self.captions[-1]["lines"])
        set_top(uid, self.captions[-1]["y"])
        return r

    def fx(self, text, x, y, size=8.0, rot=-8, colour=comic.CORAL):
        uid, text = text_for(self, "fx", text)
        ctx.lines.add(text)
        return o_fx(self, text, x, y, size, rot, colour)

    def save(self, out, strict=None):
        out = os.path.abspath(out)
        ctx.files[out] = is_story(self)
        if ctx.mode == "record" and is_story(self):
            ys = sorted({p.y for p in self.panels})
            ctx.pages.append(dict(title=self.title, first=self.first, w=self.w, h=self.h, pw=self.panels[0].w,
                                  cols=sum(1 for p in self.panels if p.y == ys[0]),
                                  rows=[next(p.h for p in self.panels if p.y == y) for y in ys]))
        err, _ = self.lint()
        ctx.lint += [f"{os.path.basename(out)}: {e}" for e in err
                     if not (ctx.mode == "apply" and re.search(r"bubble has \d+ words", e))]   # word caps: see precheck
        return o_save(self, out, strict=False)

    def render(self, out):
        return render_bilingual(self, out, ctx) if ctx.bi and is_story(self) else o_render(self, out)

    def ww(cast, out, roles=None, names=None, w=182.0, layout="auto", title="Who's who"):
        allr = {**comic.ROLES, **(roles or {})}
        ctx.skip.add(os.path.abspath(out))
        if ctx.mode == "record":
            ctx.units.append(dict(id="ww.title", kind="role", src=title, panel=None, where="who's who strip"))
            ctx.units += [dict(id=f"ww.role.{c}", kind="role", src=allr[c], panel=None, where="who's who strip") for c in cast]
        else:
            title = ctx.lookup("ww.title", title, "role") or title
            roles = {c: ctx.lookup(f"ww.role.{c}", allr[c], "role") or allr[c] for c in cast}
        return o_ww(cast, out, roles=roles, names=names, w=w, layout=layout, title=title)

    def art(key, src):
        """OPT-IN: words drawn into comic art (a card, a Logbook page) that make_comic.py passes through
        comic.l10n_art(key, src): a label unit art.<key>; '|' in src or translation is a line break the script draws.
        Without tools/l10n.py (the English build) the attribute is absent and the script keeps src."""
        uid = f"art.{key}"
        if ctx.mode == "record":
            if not any(u["id"] == uid for u in ctx.units):
                ctx.units.append(dict(id=uid, kind="label", src=src, panel=None, where="comic art"))
            return src
        return ctx.lookup(uid, src, "label") or src

    comic.l10n_art = art
    P.say, P.caption, P.fx, CP.save, CP.render, W.whoswho = say, caption, fx, save, render, ww


def run_comic(wr, exp, ctx):
    """run the episode's own make_comic.py inside the mirror, with the hooks on"""
    install(ctx)
    ill = os.path.join(wr, "content", exp, "illustrations")
    path = os.path.join(ill, "make_comic.py")
    if not os.path.exists(path):
        sys.exit(f"{exp}: no illustrations/make_comic.py (only built episodes can be localized)")
    os.environ["COMIC_LAX"] = "1"
    for m in [m for m, mod in sys.modules.items() if getattr(mod, "__file__", None) and "/illustrations/" in mod.__file__]:
        del sys.modules[m]
    sys.path.insert(0, ill)
    log = io.StringIO()
    try:
        with contextlib.redirect_stdout(log):
            runpy.run_path(path, run_name="__main__")
    except SystemExit as e:
        if e.code not in (None, 0):
            ctx.lint.append(f"make_comic.py stopped: {e.code}")
    finally:
        sys.path.remove(ill)
    open(os.path.join(wr, f"{exp}.{ctx.mode}.log"), "w", encoding="utf-8").write(log.getvalue())
    return ill


def regen_figs(wr, exp, ill, labels):
    """OPT-IN: an episode whose illustrations/make_figs.py sets the module constant L10N_LABELS = True is re-run here in
    the mirror with env L10N_LABELS = JSON {English label: translated label}, so figures whose geometry depends on the
    words are drawn for the translation (before swap_labels). Every other episode: nothing happens. Returns True if run."""
    path = os.path.join(ill, "make_figs.py")
    if not labels or not os.path.exists(path) or not re.search(r"^L10N_LABELS\s*=\s*True\b", open(path, encoding="utf-8").read(), re.M):
        return False
    src, dst = os.path.join(ROOT, "scratch", exp), os.path.join(wr, "scratch", exp)   # its CAD/mesh caches (read)
    if os.path.isdir(src):
        os.makedirs(dst, exist_ok=True)
        for name in os.listdir(src):
            if not os.path.lexists(os.path.join(dst, name)):
                os.symlink(os.path.join(src, name), os.path.join(dst, name))
    import json
    cad = os.path.join(ROOT, "experiments", exp, "cad")
    out = os.path.join(cad, "out")
    listing = lambda: {os.path.join(d, f) for d, _, fs in os.walk(out) for f in fs} if os.path.isdir(out) else set()
    before, had_out = listing(), os.path.isdir(out)
    if not any(f.endswith(".stl") for f in (os.listdir(out) if os.path.isdir(out) else [])):
        # the figures are drawn from the episode's meshes, which are built files (git-ignored, absent in a clean
        # checkout such as CI): make them first with the episode's CAD script, as `make cad EP=<id>` does
        script = sorted(f for f in os.listdir(cad) if re.fullmatch(r"[a-z][a-z0-9_]*\.py", f)) if os.path.isdir(cad) else []
        if script:
            # the script also rewrites its own records (oracle.json ...): only the meshes are wanted, so every file of
            # the CAD folder outside out/ is put back byte for byte afterwards
            keep = {}
            for d, _, fs in os.walk(cad):
                if os.path.relpath(d, cad).split(os.sep)[0] in ("out", "__pycache__"):
                    continue
                for f in fs:
                    keep[os.path.join(d, f)] = open(os.path.join(d, f), "rb").read()
            try:
                c = subprocess.run([PY, os.path.join(cad, script[0])], cwd=ROOT, capture_output=True, text=True,
                                   env=dict(os.environ, PYTHONUTF8="1"))   # PL-2 prints non-ASCII; CI has no UTF-8 locale
            finally:
                for f, b in keep.items():
                    if not os.path.exists(f) or open(f, "rb").read() != b:
                        open(f, "wb").write(b)
                for d, _, fs in os.walk(cad):
                    if os.path.relpath(d, cad).split(os.sep)[0] in ("out", "__pycache__"):
                        continue
                    for f in fs:
                        if os.path.join(d, f) not in keep:
                            os.remove(os.path.join(d, f))
            open(os.path.join(wr, f"{exp}.cad.log"), "w", encoding="utf-8").write(c.stdout + c.stderr)
            if c.returncode:
                sys.exit(f"{exp}: the CAD script {script[0]} failed (see {os.path.join(wr, exp + '.cad.log')})")
    try:
        r = subprocess.run([PY, path], cwd=wr, capture_output=True, text=True,
                           env=dict(os.environ, L10N_LABELS=json.dumps(labels, ensure_ascii=False)))
    finally:
        # the meshes made here are removed again: cad/out is git-ignored but tools/gate.py hash counts what is there,
        # so a mesh left behind changes the edition's hash against a clean checkout (DY-1, 2026-12-19)
        for f in listing() - before:
            os.remove(f)
        if not had_out and os.path.isdir(out):
            shutil.rmtree(out, ignore_errors=True)
    open(os.path.join(wr, f"{exp}.make_figs.log"), "w", encoding="utf-8").write(r.stdout + r.stderr)
    if r.returncode:
        sys.exit(f"{exp}: make_figs.py with translated labels failed (see {os.path.join(wr, exp + '.make_figs.log')})")
    return True


# ---------------------------------------------------------------- bilingual page: smaller panels, a gloss under each
def reading_order(us):
    """bubbles keep their authored order (the first speaker's bubble is the higher one, COMIC_HOWTO); a caption goes
    before the first bubble that starts below its top edge (a caption box at the top of a panel is read first)"""
    bubbles = [u for u in us if u["kind"] == "bubble"]
    out = list(bubbles)
    for c in [u for u in us if u["kind"] == "caption"]:
        i = next((k for k, b in enumerate(out) if b["kind"] == "bubble" and c.get("top") is not None
                  and b.get("top") is not None and b["top"] > c["top"]), len(out))
        out.insert(i, c)
    return out


def gloss_tokens(units, n, tgt_of, display, colon=":"):
    toks = []
    for u in reading_order([u for u in units if u.get("panel") == n and u["kind"] in ("caption", "bubble")]):
        t = tgt_of(u)
        if not t:
            continue
        if u["kind"] == "bubble":
            who = u["id"].split(".")[2]
            toks.append((display.get(who, who.title()).split()[-1] + colon, True))
        # split on ordinary whitespace only: a no-break space (U+00A0, U+202F) keeps « ! ? : ; » with its word
        toks += [(w, False) for w in re.split(r"[ \t\r\n]+", t.strip()) if w]
    return toks


def gloss_wrap(toks, width):
    import comic
    lines, cur, cw = [], [], 0.0
    sp = comic.cap_w(" ", GLOSS_MM)
    for w, b in toks:
        ww = comic.cap_w(w, GLOSS_MM) * (1.04 if b else 0.97)
        if cur and cw + sp + ww > width:
            lines.append(cur)
            cur, cw = [], 0.0
        cw += (sp if cur else 0) + ww
        cur.append((w, b))
    return lines + ([cur] if cur else [])


def page_scale(pg, gloss):
    """the scale at which a story page keeps its height once every row has room for its gloss"""
    need = 0.0
    for r in range(len(pg["rows"])):
        ns = [pg["first"] + r * pg["cols"] + c for c in range(pg["cols"])]
        need += max(len(gloss_wrap(gloss.get(n, []), pg["pw"])) for n in ns) * GLOSS_MM * GLOSS_LH + GLOSS_PAD
    return (pg["h"] - need - ROW_GAP * (len(pg["rows"]) - 1)) / sum(pg["rows"])


def render_bilingual(page, out, ctx):
    import comic
    rel = os.path.relpath(comic.ASSETS, os.path.dirname(os.path.abspath(out))).replace(os.sep, "/")
    uid = f"bi{page.first}"
    ys = sorted({p.y for p in page.panels})
    o, y = [], 0.0
    for ry in ys:
        row = [p for p in page.panels if p.y == ry]
        rh, k = row[0].h, ctx.k
        nl = 0
        for p in row:
            keep = (p.x, p.y)
            colx, p.x, p.y = p.x, 0.0, 0.0
            art = p.svg(rel, uid)
            p.x, p.y = keep
            o.append(f'<g transform="translate({colx + (p.w - p.w * k) / 2:.2f},{y:.2f}) scale({k:.4f})">{art}</g>')
            lines = gloss_wrap(ctx.gloss.get(page.first + p.i, []), p.w)
            nl = max(nl, len(lines))
            for i, ln in enumerate(lines):
                spans = "".join(f'<tspan font-weight="{700 if b else 500}">{html.escape(w)} </tspan>' for w, b in ln)
                o.append(f'<text x="{colx:.2f}" y="{y + rh * k + GLOSS_PAD + GLOSS_MM * 0.95 + i * GLOSS_MM * GLOSS_LH:.2f}" '
                         f'font-family="{comic.FONT}" font-size="{GLOSS_MM:.2f}" fill="{comic.INK}" xml:space="preserve">{spans}</text>')
        y += rh * k + GLOSS_PAD + nl * GLOSS_MM * GLOSS_LH + ROW_GAP
    hh = y - ROW_GAP
    if hh > page.h + 0.5:
        ctx.lint.append(f"{os.path.basename(out)}: the page is {hh - page.h:.1f} mm taller than the master "
                        f"(gloss too long for scale {ctx.k:.3f}; lower k in locales/bilingual/ or shorten the gloss)")
    title = html.escape(page.title + ". " + page.transcript())
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {page.w:.1f} {hh:.1f}" width="{page.w:.1f}mm" '
            f'height="{hh:.1f}mm" role="img" aria-label="{title}"><title>{title}</title>{"".join(o)}</svg>')


# ---------------------------------------------------------------- figure labels: every <text> leaf of the other SVGs
TEXT_RE = re.compile(r"(<text\b[^>]*>)(.*?)(</text>)", re.S)
TSPAN_RE = re.compile(r"(<tspan\b[^>]*>)([^<]*)(</tspan>)")


def label_files(ill, ctx):
    return [p for p in sorted(os.path.join(ill, f) for f in os.listdir(ill) if f.endswith(".svg"))
            if not ctx.files.get(os.path.abspath(p)) and os.path.abspath(p) not in ctx.skip]


def scan_labels(ill, ctx):
    out = []
    for p in label_files(ill, ctx):
        k, seen = 0, {}
        for m in TEXT_RE.finditer(open(p, encoding="utf-8").read()):
            inner = m.group(2)
            leaves = [inner] if "<" not in inner else [t.group(2) for t in TSPAN_RE.finditer(inner)]
            for leaf in leaves:
                s = html.unescape(leaf).strip()
                if letters(s) < 2 or s in ctx.lines:
                    continue
                if s in seen:
                    continue
                k += 1
                seen[s] = dict(id=f"fig.{os.path.basename(p)[:-4]}.{k}", kind="label", src=s, panel=None, where=os.path.basename(p))
                out.append(seen[s])
    return out


def _attr(tag, name):
    m = re.search(rf'\b{name}="([^"]*)"', tag)
    return m.group(1) if m else None


def swap_labels(ill, ctx, tr, warn, swaps=None):
    import comic
    n = 0
    for p in label_files(ill, ctx):
        txt = open(p, encoding="utf-8").read()

        def one(m):
            nonlocal n
            open_, inner, close = m.groups()
            fs = float(_attr(open_, "font-size") or 4.0)

            def tgt(leaf):
                s = html.unescape(leaf).strip()
                if letters(s) < 2:
                    return None
                t = tr(os.path.basename(p), s)
                if t and t != s and "|" not in t and len(t) >= len(s) + 4 and comic.cap_w(t, fs) > comic.cap_w(s, fs) * 1.4:
                    warn.append(f"{os.path.basename(p)}: label {s!r} -> {t!r} is {comic.cap_w(t, fs) / comic.cap_w(s, fs):.1f}x as wide: "
                                "look at the figure (a '|' in tgt breaks the line)")
                if t and t != s and swaps is not None:
                    swaps.setdefault(os.path.basename(p), set()).add((s, t))
                return t if t and t != s else None

            if "<" not in inner:
                t = tgt(inner)
                if not t:
                    return m.group(0)
                n += 1
                parts = t.split("|")
                y = _attr(open_, "y")
                if len(parts) == 1 or y is None:
                    return open_ + html.escape(t.replace("|", " "), quote=False) + close
                lh = fs * 1.18
                return "".join(re.sub(r'\by="[^"]*"', f'y="{float(y) + (i - (len(parts) - 1) / 2) * lh:.2f}"', open_, count=1)
                               + html.escape(s_, quote=False) + close for i, s_ in enumerate(parts))

            shift = 0

            def span(t_):
                nonlocal n, shift
                t = tgt(t_.group(2))
                if not t:
                    return t_.group(0)
                n += 1
                parts = t.split("|")
                x = _attr(open_, "x")
                if len(parts) == 1 or x is None:
                    return t_.group(1) + html.escape(t.replace("|", " "), quote=False) + t_.group(3)
                shift = max(shift, len(parts) - 1)
                return "".join((t_.group(1) if i == 0 else t_.group(1)[:-1] + f' x="{x}" dy="{fs * 1.18:.2f}">')
                               + html.escape(s_, quote=False) + t_.group(3) for i, s_ in enumerate(parts))

            inner2 = TSPAN_RE.sub(span, inner)
            y = _attr(open_, "y")
            if shift and y is not None:
                open_ = re.sub(r'\by="[^"]*"', f'y="{float(y) - shift * fs * 0.59:.2f}"', open_, count=1)
            return open_ + inner2 + close

        new = TEXT_RE.sub(one, txt)
        if new != txt:
            open(p, "w", encoding="utf-8").write(new)
    return n


# ---------------------------------------------------------------- clipped labels (retrospective after run 7)
CLIP_JS = """
const box=(e,m0)=>{const b=e.getBBox(),m=m0.inverse().multiply(e.getScreenCTM());
 const P=[[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]].map(([x,y])=>[m.a*x+m.c*y+m.e,m.b*x+m.d*y+m.f]);
 const X=P.map(p=>p[0]),Y=P.map(p=>p[1]);return [Math.min(...X),Math.min(...Y),Math.max(...X),Math.max(...Y)]};
const out={};
for(const d of document.querySelectorAll('div[data-k]')){const s=d.querySelector('svg');if(!s)continue;const m=s.getScreenCTM();const v=s.viewBox.baseVal;
 const r={view:[v.x,v.y,v.x+v.width,v.y+v.height],texts:[],rects:[]};
 for(const t of s.querySelectorAll('text')){if(t.closest('defs'))continue;const ts=[...t.querySelectorAll('tspan')];
  for(const e of (ts.length?ts:[t])){const c=e.textContent.trim();if(c)r.texts.push([c,...box(e,m)])}}
 for(const e of s.querySelectorAll('rect')){if(!e.closest('defs'))r.rects.push(box(e,m))}
 out[d.dataset.k]=r}
document.body.innerHTML='';const o=document.createElement('pre');o.id='out';o.textContent=JSON.stringify(out);document.body.append(o);
"""
CLIP_MM = 0.3         # a label may pass its edge by this much (side bearing) before it counts as clipped


def measure_svgs(paths, tmp, name="_labels"):
    """{key: {view, texts: [text, x0, y0, x1, y1], rects}} measured by headless Chrome, the engine that prints the booklet.
    Only the svg tag, groups, rects and texts are kept, so a figure of several MB costs nothing."""
    import json
    import render
    keep = re.compile(r"<svg\b[^>]*>|</svg>|<defs\b[^>]*>|</defs>|<g\b[^>]*>|</g>|<rect\b[^>]*/>|<rect\b[^>]*>\s*</rect>|<text\b[^>]*>.*?</text>", re.S)
    body = "".join(f'<div data-k="{html.escape(k)}">' + "".join(keep.findall(open(p, encoding="utf-8").read())) + "</div>" for k, p in paths.items())
    os.makedirs(tmp, exist_ok=True)
    page = os.path.abspath(os.path.join(tmp, f"{name}.html"))
    open(page, "w", encoding="utf-8").write(f'<!DOCTYPE html><meta charset="utf-8"><body>{body}<script>{CLIP_JS}</script></body>')
    r = subprocess.run([render.CHROME, "--headless=new", "--disable-gpu", "--dump-dom", "file://" + page], capture_output=True, text=True, timeout=180)
    m = re.search(r'<pre id="out">(.*?)</pre>', r.stdout, re.S)
    if not m:
        raise RuntimeError("label measurement failed: " + r.stderr[-300:])
    return json.loads(html.unescape(m.group(1)))


def clipped_labels(exp, ill, swaps, tmp):
    """Translated labels cut by the figure's edge (its viewBox) or leaving the box the English label sits in.
    swaps: {svg file: {(English, translation)}}. A box counts only when the English label is wholly inside it and the
    same box is still in the translated figure; a label the English master already clips is not the translation's fault."""
    paths = {}
    for f in swaps:
        new, old = os.path.join(ill, f), os.path.join(ROOT, "content", exp, "illustrations", f)
        if os.path.exists(new):
            paths["new/" + f] = new
            if os.path.exists(old):
                paths["old/" + f] = old
    if not paths:
        return []
    got, out = measure_svgs(paths, tmp, f"{exp}.labels"), []
    over = lambda t, b: max(b[0] - t[1], t[3] - b[2], b[1] - (t[2] + 0.2 * (t[4] - t[2])), (t[4] - 0.25 * (t[4] - t[2])) - b[3])
    for f, pairs in sorted(swaps.items()):
        n, o = got.get("new/" + f), got.get("old/" + f)
        if not n:
            continue
        mid = lambda x: ((x[1] + x[3]) / 2, (x[2] + x[4]) / 2)
        gap = lambda x, t: (mid(x)[0] - mid(t)[0]) ** 2 + (mid(x)[1] - mid(t)[1]) ** 2
        master = (o or {"texts": []})["texts"]
        for src, tgt in sorted(pairs):
            # two labels may share a word ("gear 15" and "gear 30" -> "ingranaggio|.."): each belongs to the nearest
            rivals = lambda part: [x for x in master if x[0] != src and (x[0] == part or any(x[0] == a and part in [q.strip() for q in b.split("|")] for a, b in pairs))]
            olds = [t for t in (o or {"texts": []})["texts"] if t[0] == src]
            for part in tgt.split("|"):
                for t in [t for t in n["texts"] if t[0] == part.strip()]:
                    if olds and min(gap(x, t) for x in olds) > min([gap(x, t) for x in rivals(part.strip())] or [1e9]):
                        continue
                    by = over(t, n["view"])
                    if by > CLIP_MM:
                        if not any(over(x, o["view"]) > CLIP_MM for x in olds):
                            out.append(f"{f}: {src!r} -> {part.strip()!r} runs past the figure edge ({by:.1f} mm outside: cut in print unless the page leaves room)")
                        continue
                    # the English label this one replaces: the nearest with the same source
                    e = min(olds, key=lambda x: gap(x, t), default=None)
                    if not e:
                        continue
                    inside = [r for r in o["rects"] if over(e, r) <= 0 and any(max(abs(a - b) for a, b in zip(r, q)) < 0.05 for q in n["rects"])]
                    if inside:
                        r = min(inside, key=lambda r: (r[2] - r[0]) * (r[3] - r[1]))
                        if over(t, r) > CLIP_MM:
                            out.append(f"{f}: {src!r} -> {part.strip()!r} leaves its box ({over(t, r):.1f} mm outside)")
    return sorted(set(out))


# ---------------------------------------------------------------- story.md: title, box titles, paragraphs
_IMG = r"!\[[^\]]*\]\([^)]*\)(?:\{[^}]*\})?"
STRUCT = re.compile(r"^\s*($|\+\+\+\s*page\b.*$|<style\b.*</style>\s*$|:::\s*$"
                    r"|(?:<div[^>]*>\s*)*(?:" + _IMG + r")?\s*(?:</div>\s*)*$)")
FENCE = re.compile(r"^(:::[ \t]*[\w-]+)(?:([ \t]+)(.+?))?[ \t]*$")
PREFIX = re.compile(r"^((?:\s*<div[^>]*>|\s*" + _IMG + r")*\s*(?:#+[ \t]+)?)")
SUFFIX = re.compile(r"((?:\s*</div>)*\s*)$")
FIGCAP = re.compile(r"^(\s*(?:<div[^>]*>\s*)*!\[)([^\]]+)(\]\([^)]*\)(?:\{[^}]*\})?\s*(?:</div>\s*)*)$")


def segment(body):
    """[('raw', text)] and [('unit', id, kind, prefix, src, suffix)] in file order"""
    items, para, page, n = [], [], 0, 0

    def flush():
        nonlocal n
        if not para:
            return
        text = "\n".join(para)
        para.clear()
        pre = PREFIX.match(text).group(1)
        rest = text[len(pre):]
        suf = SUFFIX.search(rest).group(1)
        src = rest[:len(rest) - len(suf)] if suf else rest
        if letters(re.sub(r"<[^>]+>|`[^`]*`", "", src)) < 2 or src.lstrip().startswith("<style"):
            items.append(("raw", text))
            return
        n += 1
        items.append(("unit", f"s.p{page:02d}.{n:02d}", "para", pre, src, suf))

    cap = 0
    for line in body.split("\n"):
        f = FENCE.match(line)
        c = FIGCAP.match(line)
        if c and letters(c.group(2)) >= 2:
            # a figure with alt text prints that text as a visible caption (.tryfig): translate it.
            # Own numbering (cap1, cap2 ...) so the para ids of the page do not shift.
            flush()
            cap += 1
            items.append(("unit", f"s.p{page:02d}.cap{cap}", "figcap", c.group(1), c.group(2), c.group(3)))
            continue
        if f and f.group(3):
            flush()
            n += 1
            items.append(("unit", f"s.p{page:02d}.{n:02d}", "title", f.group(1) + f.group(2), f.group(3), ""))
        elif STRUCT.match(line) or f:
            flush()
            if re.match(r"^\+\+\+\s*page\b", line):
                page, n, cap = page + 1, 0, 0
            items.append(("raw", line))
        else:
            para.append(line)
    flush()
    return items


def split_story(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^(---\n.*?\n---\n)(.*)$", text, re.S)
    return (m.group(1), m.group(2)) if m else ("", text)


def story_units(exp):
    fm, body = split_story(os.path.join(ROOT, "content", exp, "story.md"))
    title = (yaml.safe_load(fm.strip("-\n")) or {}).get("title", "") if fm else ""
    out = [dict(id="s.title", kind="title", src=str(title), panel=None, where="story.md front matter")] if title else []
    for it in segment(body):
        if it[0] == "unit":
            out.append(dict(id=it[1], kind=it[2], src=it[4], panel=None, where=f"story.md page {int(it[1][3:5])}"))
    return out


def write_story(wr, exp, lang, tr):
    path = os.path.join(wr, "content", exp, "story.md")
    fm, body = split_story(path)
    out = []
    for it in segment(body):
        out.append(it[1] if it[0] == "raw" else it[3] + (tr(it[1], it[4], it[2]) or it[4]) + it[5])
    if fm:
        title = (yaml.safe_load(fm.strip("-\n")) or {}).get("title", "")
        t = tr("s.title", str(title), "title") or title
        fm = re.sub(r"^title:.*$", lambda m: "title: " + yaml.safe_dump(str(t), allow_unicode=True, default_style='"').strip(), fm, count=1, flags=re.M)
        fm = re.sub(r"^lang:.*\n", "", fm, flags=re.M).replace("---\n", f"---\nlang: {lang}\n", 1)
    open(path, "w", encoding="utf-8").write(fm + "\n".join(out))
    return path


# ---------------------------------------------------------------- extract / init
def extract(exp, quiet=False, tag="_extract", write=True):
    ctx = Ctx("record")
    wr = workroot(tag, exp)
    ill = run_comic(wr, exp, ctx)
    units = story_units(exp) + ctx.units + scan_labels(ill, ctx)
    cat = dict(exp_id=exp, source=f"content/{exp}", pages=ctx.pages, units=units)
    if write:
        dump(os.path.join(LOC, "_catalog", f"{exp}.yaml"), cat,
             f"# GENERATED by tools/l10n.py extract {exp} from the English master. Do not edit.\n")
    if not quiet:
        kinds = {}
        for u in units:
            kinds[u["kind"]] = kinds.get(u["kind"], 0) + 1
        print(f"{exp}: {len(units)} units " + ", ".join(f"{v} {k}" for k, v in kinds.items()) + f"; {len(ctx.pages)} story pages")
        for e in ctx.lint:
            print("  master lint:", e)
    cat["lines"] = ctx.lines   # the English comic lines (after the dump: not in the catalog file)
    return cat


def lang_file(lang, exp):
    return os.path.join(LOC, lang, f"{exp}.yaml")


def init(exp, lang):
    cat = extract(exp, quiet=True, tag=f"_extract-init-{lang}")
    old = load(lang_file(lang, exp), {}) or {}
    by_id = {u["id"]: u for u in old.get("units", [])}
    by_src = {}
    for u in old.get("units", []) + old.get("stale", []):
        if u.get("tgt"):
            by_src.setdefault(u["src"], u["tgt"])
    # the title is binding (closing-gaps Task 4, 2026-11-26): an empty title unit takes the title already fixed in
    # locales/<lang>/map.yaml (title.<id>), when its English source is the same title
    mp = {u["id"]: u for u in (load(os.path.join(LOC, lang, "map.yaml"), {}) or {}).get("units", [])}.get(f"title.{exp}")
    units, used = [], set()
    for c in cat["units"]:
        o = by_id.get(c["id"])
        tgt = o["tgt"] if o and o["src"] == c["src"] and o.get("tgt") else by_src.get(c["src"], "")
        u = dict(id=c["id"], kind=c["kind"], src=c["src"], tgt=tgt)
        if o and o.get("note"):
            u["note"] = o["note"]
        if not tgt and mp and mp.get("tgt") and c["src"].strip() == mp["src"].strip():
            u["tgt"] = mp["tgt"]
            u["note"] = f"pre-filled from locales/{lang}/map.yaml title.{exp} (binding title)"
        units.append(u)
        used.add(c["src"])
    stale = [dict(id=u["id"], src=u["src"], tgt=u["tgt"]) for u in old.get("units", []) + old.get("stale", [])
             if u.get("tgt") and u["src"] not in used]
    seen, st = set(), []
    for u in stale:
        if u["src"] not in seen:
            seen.add(u["src"])
            st.append(u)
    meta = {**{"exp_id": exp, "lang": lang, "revised": False, "read_aloud": False}, **(old.get("meta") or {})}
    data = dict(meta=meta, units=units)
    if st:
        data["stale"] = st
    if old.get("layout"):
        data["layout"] = old["layout"]
    if old != data:   # an up-to-date file is left byte for byte as it is (init must not reformat a passed file)
        dump(lang_file(lang, exp), data,
             f"# {exp} — translation units for '{lang}'. Fill tgt; never edit id or src (they come from the English master).\n"
             f"# Rules: locales/TRANSLATOR_BRIEF.md. Terms: locales/glossary.csv. Refresh after a master change: tools/l10n.py init {exp} {lang}\n")
    done = sum(1 for u in units if u["tgt"] or u["kind"] == "fx")
    if lang in MUST:
        sids = safety_ids(exp)
        first_pass(exp, lang, [u for u in units if u["id"] in sids or comic_safety(u)])
    print(f"{lang}/{exp}.yaml: {done}/{len(units)} units translated" + (f"; {len(st)} stale kept under 'stale:'" if st else ""))


# ---------------------------------------------------------------- build
PAPER_ROW = re.compile(r"\bA[345]\b")
PAPER_CTX = re.compile(r"paper|sheet|\bcards?\b|\bpage|\bmap\b|journey_map|\bprint|\bposter", re.I)


def paper_context(s, start, end):
    """LESSONS 86: A3/A4/A5 is a paper size only near a paper word and never right after 'well' (CH-1: plate wells A3, A4)"""
    return bool("×" in s[start:end] or PAPER_CTX.search(s[max(0, start - 45):end + 45])) and not re.search(r"\bwells?\W+(\w+\W+){0,2}$", s[max(0, start - 30):start], re.I)


def word_table(words):
    """the en-US table. Phrase rows (more than one word) run first, then single words on what no phrase took
    (LESSONS 86); within a pass the longest row wins. A paper-size row needs a paper context."""
    if not words:
        return lambda s: s
    rows = lambda ks: re.compile(r"\b(" + "|".join(re.escape(w) for w in sorted(ks, key=len, reverse=True)) + r")\b", re.I) if ks else None
    passes = [rx for rx in (rows([w for w in words if re.search(r"\s", w)]), rows([w for w in words if not re.search(r"\s", w)])) if rx]

    def fix(m):
        w = m.group(1)
        if PAPER_ROW.search(w) and not paper_context(m.string, m.start(), m.end()):
            return w
        t = words.get(w) or words.get(w.lower())
        if t is None:
            return w
        return t[:1].upper() + t[1:] if w[:1].isupper() and not words.get(w) else t
    # never inside a `code` span, a bare path (a token with a slash: dist/pdf-a3/journey_map.pdf must not become
    # "pdf-11 x 17 in (Tabloid)") or an HTML tag (2026-11-26, en-US on Letter: the table now holds paper sizes)
    keep = re.compile(r"`[^`]*`|<[^>]+>|[^\s`<>]*/[^\s`<>]*")

    def table(s):
        busy = [m.span() for m in keep.finditer(s)]       # spans no row may touch; each pass adds what it replaced
        edits = []
        for rx in passes:
            pos, new = 0, []
            for x, y in sorted(busy) + [(len(s), len(s))]:
                for m in rx.finditer(s, pos, x):
                    new.append((m.start(), m.end(), fix(m)))
                pos = max(pos, y)
            edits += new
            busy += [(x, y) for x, y, _ in new]
        for x, y, t in sorted(edits, reverse=True):
            s = s[:x] + t + s[y:]
        return s
    return table


def build(exp, locale, edition=None, paper=None, lang_path=None, layout_path=None, out_root=None):
    """lang_path / layout_path / out_root: build a copy (e.g. a seeded booklet for a judge experiment) from another
    language file and bilingual layout into another folder; the normal locales/ and dist/ are not touched"""
    reg = registry()
    if locale not in reg:
        sys.exit(f"unknown locale {locale}: add it to locales/locales.yaml")
    cfg = reg[locale]
    lang, edition = cfg["lang"], edition or cfg["edition"]
    # its own mirror and no catalog write: builds of different locales can run at the same time
    cat = extract(exp, quiet=True, tag=f"_extract-{locale}-{edition}", write=False)
    data = load(lang_path or lang_file(lang, exp), {}) or {}
    over = load(lang_file(locale, exp), {}) if locale != lang else {}
    shared = {u["src"]: u["tgt"] for u in (load(os.path.join(LOC, lang, "shared.yaml"), {}) or {}).get("units", []) if u.get("tgt")}
    words = word_table((load(os.path.join(LOC, lang, "shared.yaml"), {}) or {}).get("words"))
    units = {u["id"]: u for u in data.get("units", [])}
    units.update({u["id"]: u for u in (over or {}).get("units", []) if u.get("tgt")})
    by_src = {}
    for u in units.values():
        if u.get("tgt"):
            by_src.setdefault(u["src"], u["tgt"])
    label_src = {u["src"] for u in units.values() if u.get("kind") == "label"}
    stats = dict(total=0, done=0, stale=[], missing=[])

    def lookup(uid, src, kind):
        u = units.get(uid)
        if u and u["src"] != src and u.get("tgt"):
            stats["stale"].append(uid)
            u = None
        own = (u or {}).get("tgt")
        t = own or by_src.get(src) or shared.get(src)
        if t and not own and kind != "label" and src in label_src and "|" in t:
            t = re.sub(r"\s*\|\s*", " ", t)   # a label's '|' line break, borrowed by a text unit (heading)
        if not t and edition == "variant":
            t = words(src)
        if kind != "fx":
            stats["total"] += 1
            stats["done" if t else "missing"] = stats["done"] + 1 if t else stats["missing"] + [uid]
        return t or None

    # the gloss and the comic scale (bilingual). One scale per episode, shared by every bilingual language, so the
    # bubble boxes in locales/bilingual/<id>.yaml are tuned once.
    shared_layout = load(layout_path or os.path.join(LOC, "bilingual", f"{exp}.yaml"), {}) or {}
    import comic
    gloss, k = {}, 1.0
    if edition == "bilingual":
        quiet = lambda u: (units.get(u["id"]) or {}).get("tgt") if (units.get(u["id"]) or {}).get("src") == u["src"] else by_src.get(u["src"])
        ns = {u["panel"] for u in cat["units"] if u.get("panel")}
        colon = "\u202f:" if lang == "fr" else ":"            # French sets a (narrow) no-break space before the colon
        gloss = {n: gloss_tokens(cat["units"], n, quiet, comic.DISPLAY, colon) for n in ns}
        k = shared_layout.get("k") or min([page_scale(pg, gloss) for pg in cat["pages"]] or [1.0])
    boxes = (shared_layout.get("boxes") or {}) if edition == "bilingual" else (data.get("layout") or {})
    ctx = Ctx("apply", edition, lookup, boxes, k, gloss)
    tag = locale if edition == cfg["edition"] else f"{locale}-{edition}"
    wr = workroot(tag + ("-out" if out_root else ""), exp)
    ill = run_comic(wr, exp, ctx)
    warn = []
    label_tr = {(u["where"], u["src"]): u["id"] for u in cat["units"] if u["kind"] == "label"}
    # a figure label whose text is also a comic line is not extracted (scan_labels skips ctx.lines), so it has no
    # unit of its own: give it the translation that text already has (a story unit or shared.yaml), never leave it English
    # (cat["lines"]: the English lines; ctx.lines here holds the translated ones, so an English label rarely matched)
    same = lambda s: (by_src.get(s) or shared.get(s)) if s in cat["lines"] else None
    regen, fig_labels = False, {}
    if os.path.exists(os.path.join(ill, "make_figs.py")) and "L10N_LABELS" in open(os.path.join(ill, "make_figs.py"), encoding="utf-8").read():
        snap = {k: list(v) if isinstance(v, list) else v for k, v in stats.items()}   # look up without counting
        fig_labels = {}
        for (f, s), uid in label_tr.items():
            t = lookup(uid, s, "label")
            if t and t != s:
                fig_labels.setdefault(s, t)
        for u in units.values():   # a hand-added fig.* label unit (src is a comic line, no catalog unit): sizes too
            if u.get("kind") == "label" and u["id"].startswith("fig.") and u.get("tgt") and u["src"] in cat["lines"]:
                fig_labels.setdefault(u["src"], u["tgt"])
        stats.clear()
        stats.update(snap)
        regen = regen_figs(wr, exp, ill, fig_labels)
        if regen:   # count once the labels the figures now carry translated
            for (f, s), uid in label_tr.items():
                p, p0 = os.path.join(ill, f), os.path.join(ROOT, "content", exp, "illustrations", f)
                if os.path.exists(p) and os.path.exists(p0):
                    leaf = ">" + html.escape(s, quote=False) + "<"
                    for _ in range(open(p0, encoding="utf-8").read().count(leaf) - open(p, encoding="utf-8").read().count(leaf)):
                        lookup(uid, s, "label")
    swaps = {}                                             # {figure: {(English, translation)}} for the clipped-label check
    for (f, s), uid in label_tr.items() if regen else ():  # figures drawn again with the translated words
        if fig_labels.get(s) and os.path.exists(os.path.join(ill, f)):
            swaps.setdefault(f, set()).add((s, fig_labels[s]))
    swap_labels(ill, ctx, lambda f, s: lookup(label_tr[(f, s)], s, "label") if (f, s) in label_tr else same(s), warn, swaps)
    story = write_story(wr, exp, lang, lookup)

    fmt = "pdf-letter" if (paper or cfg.get("paper")) == "letter" else "pdf-a4"
    out_dir = os.path.join(out_root, tag) if out_root else os.path.join(ROOT, "dist", tag)
    pdf = os.path.join(out_dir, fmt, f"{exp}.pdf")
    subprocess.run([PY, os.path.join(ROOT, "tools", "render.py"), "booklet", story, "--format", fmt, "--out", pdf],
                   check=True, capture_output=True)
    subprocess.run([PY, os.path.join(ROOT, "tools", "pdf_preview.py"), pdf, "--out", os.path.join(out_dir, "preview", exp)],
                   check=True, capture_output=True)
    clipped = clipped_labels(exp, ill, swaps, wr)
    rep = precheck(exp, locale, edition, cfg, pdf, stats, ctx, warn, units, k, clipped, record=not (out_root or lang_path))
    open(os.path.join(out_dir, f"{exp}.report.txt"), "w", encoding="utf-8").write(rep)
    print(rep)
    print(os.path.relpath(pdf, ROOT))
    return "RESULT: OK" in rep


MAP_PATH = re.compile(r"`dist/pdf-a3/journey_map([\w.-]*)\.pdf`")


def own_map_path(span_src, span_tgt, locale):
    """The one allowed file-path difference (2026-11-26): the journey-map path may point to the same locale's own map
    file, `dist/<locale>/pdf-<paper>/journey_map<same suffix>.pdf`, if that file exists."""
    m = MAP_PATH.fullmatch(span_src)
    t = re.fullmatch(r"`(dist/" + re.escape(locale or "-") + r"/pdf-[\w-]+/journey_map([\w.-]*)\.pdf)`", span_tgt)
    return bool(locale and m and t and t.group(2) == m.group(1) and os.path.exists(os.path.join(ROOT, t.group(1))))


def markup_issues(u, locale=None):
    """structure the translator must keep: HTML tags, backtick spans, list items, table bars, bold pairs"""
    s, t = u["src"], u.get("tgt") or ""
    if not t or u["kind"] not in ("para", "title"):
        return []
    out = []
    tags = lambda x: sorted(re.sub(r"\s+", " ", m) for m in re.findall(r"</?[a-zA-Z][^>]*>", x))
    if tags(s) != tags(t):
        out.append(f"HTML tags differ (source {tags(s)}, target {tags(t)})")
    cs, ct = re.findall(r"`[^`]*`", s), re.findall(r"`[^`]*`", t)
    if sorted(cs) != sorted(ct):
        rest_s = [x for x in cs if x not in ct]; rest_t = [x for x in ct if x not in cs]
        if not (len(rest_s) == len(rest_t) and all(own_map_path(a, b, locale) for a, b in zip(sorted(rest_s), sorted(rest_t)))):
            out.append("a `code` span (file path) was changed or lost")
    for name, rx in (("list items", r"(?m)^\s*[-*] "), ("table bars", r"\|"), ("image links", r"!\[")):
        if len(re.findall(rx, s)) != len(re.findall(rx, t)):
            out.append(f"{name}: {len(re.findall(rx, s))} in the source, {len(re.findall(rx, t))} in the target")
    if t.count("**") % 2:
        out.append("unbalanced ** (bold)")
    return out


def number_issues(u):
    """every number of the source should be in the target (67.6 may be written 67,6); a note, because 1½ may become words"""
    s, t = u["src"], u.get("tgt") or ""
    if not t or u["kind"] == "fx":
        return []
    strip = lambda x: re.sub(r"`[^`]*`|<[^>]+>", "", x)
    want, have = re.findall(r"\d+", strip(s)), re.findall(r"\d+", strip(t))
    miss = [n for n in set(want) if want.count(n) > have.count(n)]
    return [f"number(s) {', '.join(sorted(miss))} of the source not found in the target"] if miss else []


# LESSONS 81 (build run 7 retrospective): safety units are never condensed. A safety unit is a story.md unit on an
# adult page (+++ page ... adult), inside a GROWN-UP READS span or a ::: grown-up box, or marked <!-- safety -->.
# Each keeps every negation ("never", "must not", "only", "do not", "no ...") and every named hazard object of its
# English source. FAIL for episodes judged after build run 7; a note for the earlier ones (tools/ids.py strict_r7).
NEG_EN = {"never": r"\bnever\b", "must not": r"\bmust not\b|\bmustn't\b", "only": r"\bonly\b",
          "do not": r"\bdo not\b|\bdon't\b", "no": r"\bno\b", "not": r"\bnot\b"}
NEG_TGT = {   # per language: any of these counts for the English negation
    "it": {"never": r"\bmai\b", "must not": r"\bnon\b", "only": r"\bsolo\b|\bsoltanto\b|\bsolamente\b|\bunic\w*|\bsol\w*",
           "do not": r"\bnon\b", "no": r"\bnessun\w*|\bniente\b|\bnon\b|\bsenza\b|\bno\b|\bné\b", "not": r"\bnon\b"},
    "fr": {"never": r"\bjamais\b", "must not": r"\bne\b|\bn'|\bpas\b|\binterdit", "only": r"\bseul\w*|\buniquement\b|\bne\b.*\bque\b|\bqu'",
           "do not": r"\bne\b|\bn'|\bpas\b", "no": r"\baucun\w*|\bpas\b|\bsans\b|\bni\b|\bnon\b|\brien\b", "not": r"\bpas\b|\bne\b|\bn'|\bnon\b"},
    "es": {"never": r"\bnunca\b|\bjamás\b", "must not": r"\bno\b", "only": r"\bsolo\b|\bsólo\b|\bsolamente\b|\bunicamente\b|\búnicamente\b|\bsól?\w*",
           "do not": r"\bno\b", "no": r"\bningún\b|\bningun\w*|\bnada\b|\bsin\b|\bno\b|\bni\b", "not": r"\bno\b"},
    "de": {"never": r"\bnie\b|\bniemals\b", "must not": r"\bnicht\b|\bkein\w*|\bverboten", "only": r"\bnur\b|\beinzig\w*|\bausschließlich\b|\berst\b",
           "do not": r"\bnicht\b|\bkein\w*", "no": r"\bkein\w*|\bohne\b|\bnicht\b|\bnichts\b|\bweder\b", "not": r"\bnicht\b|\bkein\w*"},
}
OBJ = {   # hazard objects named in safety lines: English -> per-language stems
    "sun": {"it": "sol", "fr": "soleil", "es": "sol", "de": "sonne"},
    "blade": {"it": "lam", "fr": "lame", "es": "hoja|cuchill|cúter|cutter", "de": "klinge|messer|cutter"},
    "knife": {"it": "coltell|taglierin|cutter", "fr": "couteau|cutter", "es": "cuchill|cúter|cutter", "de": "messer|cutter"},
    "scissors": {"it": "forbic", "fr": "ciseau", "es": "tijera", "de": "schere"},
    "mouth": {"it": "bocca", "fr": "bouche", "es": "boca", "de": "mund"},
    "eye": {"it": "occhi", "fr": "œil|yeux|oeil", "es": "ojo|ojit", "de": "auge"},
    "magnet": {"it": "magnet|calamit", "fr": "aimant", "es": "imán|iman", "de": "magnet"},
    "battery": {"it": "batteri|pil", "fr": "pile|batterie", "es": "pila|bater", "de": "batterie|akku"},
    "washer": {"it": "rondell", "fr": "rondelle", "es": "arandela", "de": "unterlegscheibe|scheibe"},
    "skewer": {"it": "spiedin|stecchin", "fr": "brochette|pique", "es": "brocheta|pincho", "de": "spieß|schaschlik"},
    "glass": {"it": "vetro|bicchier", "fr": "verre", "es": "vidrio|cristal|vaso", "de": "glas"},
    "printer": {"it": "stampant", "fr": "imprimante", "es": "impresora", "de": "drucker"},
    "glue": {"it": "colla", "fr": "colle", "es": "pegamento|cola", "de": "kleber|klebstoff|leim"},
    "socket": {"it": "presa", "fr": "prise", "es": "enchufe|toma", "de": "steckdose"},
    "candle": {"it": "candel", "fr": "bougie", "es": "vela", "de": "kerze"},
    "flame": {"it": "fiamm", "fr": "flamme", "es": "llama", "de": "flamme"},
    "bath": {"it": "vasca", "fr": "baignoire|bain", "es": "bañera|baño", "de": "wanne|bad"},
    "pond": {"it": "stagn|laghett", "fr": "mare|étang", "es": "estanque", "de": "teich"},
    "under 3": {"it": "3", "fr": "3", "es": "3", "de": "3"},
}
# English trigger, where the bare word is too wide. "socket" in the masters (AC-1, BI-4, CH-2, MS-2) is a printed part's
# hole, never a mains socket; the check asks for a mains-socket word only when the English names a mains socket
# (lesson 98, parity run 2026-12-18). The target words are unchanged; a part-hole word never stands for a mains socket.
OBJ_EN = {"socket": r"\b(?:wall|mains|power|plug|electric\w*)[ -]sockets?\b"}


def safety_ids(exp):
    """ids of the story.md units that carry a safety rule (LESSONS 81)"""
    fm, body = split_story(os.path.join(ROOT, "content", exp, "story.md"))
    out, adult, box = set(), False, 0
    for it in segment(body):
        if it[0] == "raw":
            ln = it[1]
            if re.match(r"^\+\+\+\s*page\b", ln):
                adult, box = bool(re.search(r"\badult\w*\b", ln)), 0
            elif re.match(r"^:::\s*grown-up\b", ln.strip()):
                box = 1
            elif ln.strip() == ":::":
                box = 0
            continue
        if it[2] == "title" and re.match(r"^:::\s*grown-up\b", it[3].strip()):
            box = 1
        src = it[3] + it[4] + it[5]
        if adult or box or re.search(r"grown-up reads|<!--\s*safety\s*-->", src, re.I):
            out.add(it[1])
    return out


def safety_issues(u, lang):
    s = re.sub(r"`[^`]*`|<[^>]+>", " ", u["src"]).lower()
    t = re.sub(r"`[^`]*`|<[^>]+>", " ", u.get("tgt") or "").lower()
    if not t or lang not in NEG_TGT:
        return []
    out = []
    for k, rx in NEG_EN.items():
        n = len(re.findall(rx, s))
        if n and k in ("never", "must not", "only") and len(re.findall(NEG_TGT[lang][k], t)) < 1:
            out.append(f"negation '{k}' of the English is missing")
    for obj, tr in OBJ.items():
        if re.search(OBJ_EN.get(obj, r"\b" + re.escape(obj) + r"s?\b"), s) and not re.search(tr[lang], t):
            out.append(f"named object '{obj}' of the English is missing")
    return out


# LESSONS 82, 83, 85 (retrospective after run 7, 2026-12-11). Comic units whose English holds a safety word are safety
# units too; a safety unit also keeps its instruction, the grown-up as actor, its time clauses and its length. FAIL for
# episodes localized after that day; a note for the ones already passed (tools/ids.py strict_l10n_r7b).
SAFE_WORD = re.compile(r"\b(never|must|mustn't|don't touch|sun|eyes?|hot|sharp|blades?|knife|knives|scissors|glass|mouth|magnets?|"
                       r"batter(?:y|ies)|flames?|candles?|sockets?|swallow|danger\w*|careful\w*|poison\w*)\b", re.I)
MUST = {"it": r"\bdev\w+|\bdov\w+|\bva\b|\bvanno\b|\bbisogna|\boccorr\w+|\bobblig|\bsempre\b|\bmai\b",
        "fr": r"\bdoi\w+|\bdev\w+|\bfaut\b|\bobligat|\btoujours\b|\bjamais\b",
        "es": r"\bdeb\w+|\btien\w+ que\b|\bhay que\b|\bobligat|\bsiempre\b|\bnunca\b",
        "de": r"\bm[uü]ss\w*|\bdarf\b|\bdürfen\b|\bsoll\w*|\bimmer\b|\bnie\b|\bunbedingt\b|\bpflicht"}
ADULT = {"it": r"\badult|\bgrand[ei]\b|\bgenitor", "fr": r"\badulte|\bgrande? personne|\bgrand[es]*\b|\bparent",
         "es": r"\badult|\bmayor|\bpadre|\bmadre", "de": r"erwachsen|\bgroße[rn]?\b|\beltern"}
TIME_EN = r"\b(before|after|afterwards|until|while|when|whenever)\b"
TIME = {   # any time word counts: "until it stops" may become "as long as it turns"
    "it": r"\bprima\b|\bdopo\b|\bpoi\b|\bfinch[eé]|\bfino\b|\bfin\b|\bmentre\b|\bquando\b|\bappena\b|\bdurante\b|\bse\b|\bogni volta|\bvigilia|\bsenza\b|\bferm[oaie]\b",
    "fr": r"\bavant\b|\baprès\b|\bensuite\b|\bpuis\b|\bjusqu|\bpendant\b|\bquand\b|\blorsqu|\btant qu|\bune fois\b|\bdès\b|\btandis\b|\bsi\b|\ben \w+ant\b|\bau moment|\bveille\b|\bchaque fois|\bà fond\b|\bà l\'arrêt",
    "es": r"\bantes\b|\bdespués\b|\bluego\b|\bhasta\b|\bmientras\b|\bcuando\b|\btras\b|\bal \w+[rs]e?\b|\bdurante\b|\bsi\b|\ben cuanto\b|\buna vez\b|\w+ndo\b|\bvíspera|\bcada vez|\bquiet[oa]s?\b|\bsiempre que\b|\bnada más\b",
    "de": r"\bvor\w*|\bbevor\b|\bnach\w*|\bdanach\b|\bdann\b|\bbis\b|\bwährend\w*|\bwenn\b|\bsobald\b|\bsolange\b|\bbeim\b|\bals\b|\berst\b|\bdabei\b|\bjedes ?mal|\bim stehen\b|\bvortag|\bdavor\b|\bwann\b"}
FIRST_PASS_MIN = 0.85


def comic_safety(u):
    return u.get("kind") in ("bubble", "caption") and bool(SAFE_WORD.search(u["src"]))


def instruction_issues(u, lang):
    """LESSONS 83: the instruction, the grown-up who acts, the time clause"""
    clean = lambda x: re.sub(r"`[^`]*`|<[^>]+>", " ", x).replace("’", "'").lower()
    s, t = clean(u["src"]), clean(u.get("tgt") or "")
    if not t.strip() or lang not in MUST:
        return []
    out = []
    if re.search(r"\bmust\b", s) and not re.search(MUST[lang], t):
        out.append("'must' of the English is missing: the translation describes instead of instructing")
    if t.rstrip(" *»”\"").endswith("?") and not s.rstrip(" *»”\"").endswith("?"):
        out.append("the English instructs, the translation ends in a question")
    must = len(re.findall(r"\bmust\b", s))
    if must > len(re.findall(MUST[lang], t)) > 0 and t.count("?") > s.count("?"):     # OP-3 it: "it must still go in" -> "does it go in?"
        out.append("a 'must' of the English is gone and the translation has a question more: an instruction became a question")
    who = re.sub(r"grown-up (?:reads|check)\b", " ", s)
    if re.search(r"\bgrown-ups?\b|\badults?\b", who) and not re.search(ADULT[lang], t):
        out.append("the grown-up named in the English is missing")
    n = len(re.findall(TIME_EN, s))
    if n and not re.search(TIME[lang], t):
        out.append(f"time clause ({', '.join(sorted(set(re.findall(TIME_EN, s))))}) of the English is missing")
    return out


def first_pass(exp, lang, units, record=True):
    """LESSONS 85: {unit id: the length of its first translation}, kept in locales/_first_pass/<lang>/<id>.json, which
    travels with the locale. A unit is recorded the first time it is seen translated (init or build) and is never
    overwritten; a changed English source starts it again. Returns {id: first length} for units already stored."""
    import json
    path = os.path.join(LOC, "_first_pass", lang, f"{exp}.json")
    old = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    new, known = dict(old), {}
    for u in units:
        t = (u.get("tgt") or "").strip()
        h = hashlib.sha256(u["src"].encode()).hexdigest()[:12]
        if not t:
            continue
        if (old.get(u["id"]) or {}).get("src") == h:
            known[u["id"]] = old[u["id"]]["len"]
        else:
            new[u["id"]] = {"src": h, "len": len(t)}
    if record and new != old:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = f"{path}.{os.getpid()}.tmp"
        open(tmp, "w", encoding="utf-8").write(json.dumps(new, ensure_ascii=False, indent=0, sort_keys=True) + "\n")
        os.replace(tmp, path)
    return known


def scale(exp):
    """the bilingual panel scale each translated language needs; the layout pins the smallest (locales/LAYOUT_BRIEF.md)"""
    import comic
    cat = load(os.path.join(LOC, "_catalog", f"{exp}.yaml")) or extract(exp, quiet=True)
    ks = {}
    for loc, cfg in registry().items():
        d = load(lang_file(cfg["lang"], exp))
        if cfg["edition"] != "bilingual" or not d:
            continue
        by = {u["id"]: u for u in d.get("units", [])}
        tgt = lambda u: (by.get(u["id"]) or {}).get("tgt") if (by.get(u["id"]) or {}).get("src") == u["src"] else None
        todo = [u["id"] for u in cat["units"] if u.get("panel") and u["kind"] in ("bubble", "caption") and not tgt(u)]
        colon = "\u202f:" if cfg["lang"] == "fr" else ":"
        gloss = {n: gloss_tokens(cat["units"], n, tgt, comic.DISPLAY, colon) for n in {u["panel"] for u in cat["units"] if u.get("panel")}}
        ks[loc] = min(page_scale(pg, gloss) for pg in cat["pages"])
        print(f"{exp} {loc}: k = {ks[loc]:.3f}" + (f"  (comic not fully translated: {len(todo)} units missing, k will drop)" if todo else ""))
    pinned = (load(os.path.join(LOC, "bilingual", f"{exp}.yaml"), {}) or {}).get("k")
    if ks:
        print(f"{exp}: smallest k = {min(ks.values()):.3f}; pinned in locales/bilingual/{exp}.yaml: {pinned}")


def fmt_letter(pdf):
    return os.sep + "pdf-letter" + os.sep in pdf


def precheck(exp, locale, edition, cfg, pdf, stats, ctx, warn, units, k, clipped=(), record=True):
    import pymupdf
    fm, body = split_story(os.path.join(ROOT, "content", exp, "story.md"))
    import booklet_format                                  # 12 or 14 pages, decided by the episode id
    want = booklet_format.page_count(exp)
    doc = pymupdf.open(pdf)
    # comic story pages (a page of story.md that shows a comic-N.svg). On them the bubbles and the gloss print at
    # 11.3 pt, and what is drawn in the comic art prints at k times its master size. Human decision 2026-11-20:
    # words AND numbers drawn in the comic art may go down to 10 pt (not lower); the master draws them >= 4.3 mm.
    # Every other page keeps the 11 pt floor (numbers exempt there, as before).
    comic_pages = {i for i, chunk in enumerate(re.split(r"^\+\+\+\s*page\b.*$", body, flags=re.M)[1:], 1)
                   if re.search(r"comic-\d+\.svg", chunk)}
    small = []
    # 11 pt floor; a locale whose paper template scales the page (registry page_scale: en-US on Letter, 0.99) gets the
    # floor times that scale: 11 pt set text prints at 10.9 pt, which the human accepted for en-US only (2026-11-26)
    floor = 10.95 * float(cfg.get("page_scale", 1.0)) if fmt_letter(pdf) else 10.95
    for i, page in enumerate(doc, 1):
        foot = page.rect.height - 40
        for b in page.get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                for s in ln["spans"]:
                    t = s["text"].strip()
                    if not t or "Apache" in t or "licen" in t.lower():
                        continue
                    if i in comic_pages and edition == "bilingual":
                        if t == str(i) and s["bbox"][1] > foot:      # the page number, same as in the master
                            continue
                        if s["size"] < 9.95:
                            small.append(f"p{i} {s['size']:.1f} pt {t[:40]!r} (comic art, floor 10 pt)")
                    elif s["size"] < floor and not re.fullmatch(r"[\d\W¼½¾⅓⅔⅛]+", t):
                        small.append(f"p{i} {s['size']:.1f} pt {t[:40]!r}")
    fail, notes = [], []
    import check_stations                                   # Q-032: the map circle and the trail, in every edition
    if check_stations.ids.is_core(exp):
        fail += check_stations.check_pdf(exp, pdf)
    if len(doc) != want:
        fail.append(f"pages: {len(doc)} (the master has {want}) — a page overflows; trim words, never shrink type")
    if small:
        fail.append(f"text too small (11 pt; comic art 10 pt): {len(small)} span(s): " + "; ".join(small[:6]))
    miss = sorted(set(stats["missing"]))
    if miss:
        (fail if edition != "variant" else notes).append(f"untranslated units (English shown): {len(miss)}: " + ", ".join(miss[:12]) + (" …" if len(miss) > 12 else ""))
    if stats["stale"]:
        fail.append(f"STALE units (English master changed): {len(set(stats['stale']))}: " + ", ".join(sorted(set(stats["stale"]))[:12]))
    for e in ctx.lint:
        fail.append("comic: " + e)
    if edition == "bilingual" and k < 0.78:   # LESSONS 42 (FL-1: k 0.73 was pinned on an orchestrator prompt error and cost a layout pass)
        fail.append(f"comic scale k = {k:.2f} is below 0.78: the pictures get too small. Do not pin it: the translators shorten the longest bubble lines first (locales/LAYOUT_BRIEF.md)")
    lang = cfg.get("lang", "")
    sids = safety_ids(exp)
    for u in units.values():
        if u["id"] in sids:
            for m in safety_issues(u, lang):
                msg = f"safety: {u['id']}: {m} (safety units are never condensed, LESSONS 81)"
                (fail if IDS.strict_r7(exp) else notes).append(msg)
    r7b = fail if IDS.strict_l10n_r7b(exp) else notes      # retrospective after run 7: LESSONS 82, 83, 85 and the label check
    safe = [u for u in units.values() if u["id"] in sids or comic_safety(u)]
    for u in safe:
        why = instruction_issues(u, lang)
        if u["id"] not in sids:                           # comic units: negations and hazard objects too (LESSONS 82)
            why = safety_issues(u, lang) + why
        r7b += [f"safety: {u['id']}: {m} (LESSONS 82, 83)" for m in why]
    if lang in MUST:
        first = first_pass(exp, lang, safe, record)
        for u in safe:
            n, n0 = len((u.get("tgt") or "").strip()), first.get(u["id"])
            if n0 and n < FIRST_PASS_MIN * n0:
                r7b.append(f"safety: {u['id']}: {n} characters, its first translation had {n0} ({100 * n / n0:.0f} %, floor 85 %): "
                           "restore it and shorten coaching or list units instead (LESSONS 85)")
    r7b += [f"figure label clipped: {c}" for c in clipped]
    for i, page in enumerate(doc, 1):                      # LESSONS 92: the figure does not break this label
        fail += [f"p{i}: a literal '|' is printed in {ln.strip()[:60]!r}: this figure does not break lines there; use a space"
                 for ln in page.get_text().splitlines() if "|" in ln]
    for u in units.values():
        fail += [f"markup: {u['id']}: {m}" for m in markup_issues(u, locale)]
        notes += [f"number: {u['id']}: {m}" for m in number_issues(u)]
    cap = cfg.get("bubble_words")
    if cap and edition != "bilingual":
        for u in units.values():
            if u["kind"] == "bubble" and u.get("tgt") and len(u["tgt"].split()) > cap:
                notes.append(f"bubble over {cap} words ({len(u['tgt'].split())}): {u['id']} {u['tgt']!r}")
    if cfg.get("decimal") == ",":
        for u in units.values():
            if u.get("tgt") and re.search(r"\d\.\d", re.sub(r"`[^`]*`", "", u["tgt"])):
                notes.append(f"decimal point in a comma locale: {u['id']}")
    notes += warn
    if cfg.get("readability") == "gulpease":
        for u in units.values():
            t = re.sub(r"[*_`«»]|<[^>]+>", "", u.get("tgt") or "")
            w = t.split()
            if u["kind"] == "para" and len(w) >= 40:
                g = 89 + (300 * max(1, len(re.findall(r"[.!?]+", t))) - 10 * letters(t)) / len(w)
                notes.append(f"Gulpease {g:.0f} ({len(w)} words) {u['id']} — a flag for review, not a pass mark")
    head = (f"l10n pre-check — {exp} {locale} ({edition}" + (f", comic scale {k:.3f}" if edition == "bilingual" else "") + ")\n"
            f"units translated: {stats['done']}/{stats['total']}; PDF pages: {len(doc)}\n"
            f"RESULT: {'FAIL' if fail else 'OK'} ({len(fail)} blocking, {len(notes)} notes)\n")
    return head + "".join(f"  FAIL {f}\n" for f in fail) + "".join(f"  note {n}\n" for n in notes)


# ---------------------------------------------------------------- status
def enus_check(only=None, out=None):
    """LESSONS 86, 87: after a change to locales/en-US/shared.yaml. Builds every en-US booklet that has a PDF in dist/,
    and the SAFETY sheet, into a scratch folder and prints a word diff against the dist PDF. Never writes into dist/.
    Returns the names that differ. (The journey map has its own builder, tools/map_release.py, and is not covered.)"""
    import difflib
    import pymupdf
    import safety_l10n                                    # now: a build puts its mirror's tools/ first in sys.path
    out = os.path.abspath(out or os.path.join(ROOT, "scratch", "l10n_enus_check"))
    if out == os.path.join(ROOT, "dist") or out.startswith(os.path.join(ROOT, "dist") + os.sep):
        sys.exit("enus-check never writes into dist/: choose a scratch folder")
    base = os.path.join(ROOT, "dist", "en-US", "pdf-letter")
    have = [f[:-4] for f in os.listdir(base) if f.endswith(".pdf")]
    todo = IDS.ordered(x for x in have if IDS.is_id(x)) + (["SAFETY"] if "SAFETY" in have else [])
    todo = [x for x in todo if not only or x in only]

    def words_of(pdf):
        d = pymupdf.open(pdf)
        return [(w, i) for i, p in enumerate(d, 1) for w in p.get_text().split()], len(d)
    bad = []
    for x in todo:
        new = os.path.join(out, "en-US", "pdf-letter", f"{x}.pdf")
        try:
            if os.path.exists(new):
                os.remove(new)
            if x == "SAFETY":
                md = os.path.join(out, "SAFETY.md")
                os.makedirs(os.path.dirname(new), exist_ok=True)
                open(md, "w", encoding="utf-8").write(safety_l10n.en_us_text())
                subprocess.run([PY, os.path.join(ROOT, "tools", "render.py"), "booklet", md, "--format", "pdf-letter", "--out", new],
                               check=True, capture_output=True)
            else:
                with contextlib.redirect_stdout(io.StringIO()):
                    build(x, "en-US", out_root=out)
        except (Exception, SystemExit) as e:
            bad.append(x)
            print(f"{x}: BUILD FAILED {type(e).__name__}: {str(e)[:300]}", flush=True)
            continue
        (a, na), (b, nb) = words_of(os.path.join(base, f"{x}.pdf")), words_of(new)
        wa, wb = [w for w, _ in a], [w for w, _ in b]
        ops = [o for o in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes() if o[0] != "equal"]
        if not ops and na == nb:
            print(f"{x}: same text, {na} pages", flush=True)
            continue
        bad.append(x)
        print(f"{x}: DIFFERS, {len(ops)} place(s), pages {na} -> {nb}", flush=True)
        for _, i, j, k, l in ops:
            pg = a[min(i, len(a) - 1)][1]
            print(f"    p{pg}: [{' '.join(wa[max(0, i - 3):i])}] - {' '.join(wa[i:j])!r} + {' '.join(wb[k:l])!r}", flush=True)
    print(f"enus-check: {len(todo)} edition(s), {len(bad)} differ" + (": " + " ".join(bad) if bad else "") + f"; scratch copies in {os.path.relpath(out, ROOT)}")
    return bad


def status():
    reg = registry()
    # journey order from tools/ids.py (was: sorted file names, which matched journey order only for the old ids; id rename 2026-11-26)
    cats = IDS.ordered(f[:-5] for f in os.listdir(os.path.join(LOC, "_catalog")) if f.endswith(".yaml")) if os.path.isdir(os.path.join(LOC, "_catalog")) else []
    rows = ["# Localization status", "", "Generated by `tools/l10n.py status`. A cell is translated/total units, the stage (draft, translated, revised, passed, held) and ✔ when a PDF exists in `dist/<locale>/`.", "",
            "| episode | " + " | ".join(reg) + " |", "|---|" + "---|" * len(reg)]
    for exp in cats:
        cat = load(os.path.join(LOC, "_catalog", f"{exp}.yaml"))
        total = sum(1 for u in cat["units"] if u["kind"] != "fx")
        cells = []
        for loc, cfg in reg.items():
            d = load(lang_file(cfg["lang"], exp))
            fmt = "pdf-letter" if cfg.get("paper") == "letter" else "pdf-a4"
            built = " ✔" if os.path.exists(os.path.join(ROOT, "dist", loc, fmt, f"{exp}.pdf")) else ""
            if cfg["edition"] == "variant":   # en-US: the word table + overrides; its stage is meta.stage of locales/en-US/<id>.yaml
                st = ((d or {}).get("meta") or {}).get("stage")
                cells.append(f"{total}/{total} word table" + (f" {st}" if st else "") + built)
            elif not d:
                cells.append("—")
            else:
                src = {u["id"]: u["src"] for u in cat["units"]}
                done = sum(1 for u in d.get("units", []) if u.get("tgt") and u["kind"] != "fx" and src.get(u["id"]) == u["src"])
                rev = " " + str((d.get("meta") or {}).get("stage") or ("revised" if (d.get("meta") or {}).get("revised") else "draft"))
                cells.append(f"{done}/{total}{rev}{built}")
        rows.append(f"| {exp} | " + " | ".join(cells) + " |")
    open(os.path.join(LOC, "STATUS.md"), "w", encoding="utf-8").write("\n".join(rows) + "\n")
    print("\n".join(rows))


def english_only(exp):
    """HUMAN_DIRECTIVES 33: Optional episodes have no edition besides the English master (also tools/gate.py english_only)"""
    return IDS.is_optional(exp)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("extract"); a.add_argument("exp")
    a = sub.add_parser("init"); a.add_argument("exp"); a.add_argument("lang")
    a = sub.add_parser("build"); a.add_argument("exp"); a.add_argument("locale"); a.add_argument("--edition", choices=["bilingual", "full", "variant"]); a.add_argument("--paper", choices=["a4", "letter"])
    a.add_argument("--lang-file"); a.add_argument("--layout"); a.add_argument("--out-dir")
    sub.add_parser("status")
    a = sub.add_parser("enus-check"); a.add_argument("only", nargs="*"); a.add_argument("--out-dir")
    a = sub.add_parser("scale"); a.add_argument("exp")
    a = ap.parse_args()
    if getattr(a, "exp", None) and a.cmd in ("init", "build") and english_only(a.exp):
        sys.exit(f"l10n.py: {a.exp} is an Optional episode: English only until the owner says otherwise (HUMAN_DIRECTIVES 33)")
    if getattr(a, "exp", None):   # added in the id rename (2026-11-26): a clear message instead of a missing-file error
        why = IDS.explain(a.exp)
        if why:
            sys.exit(f"l10n.py: {why}")
        if not os.path.exists(os.path.join(ROOT, "content", a.exp, "story.md")):
            sys.exit(f"l10n.py: {a.exp} ({IDS.tier(a.exp)}, status {IDS.status(a.exp)}) has no booklet yet "
                     f"(content/{a.exp}/story.md is missing); only built episodes are localized (locales/README.md)")
    if a.cmd == "extract":
        extract(a.exp)
    elif a.cmd == "init":
        init(a.exp, a.lang)
    elif a.cmd == "build":
        sys.exit(0 if build(a.exp, a.locale, a.edition, a.paper, a.lang_file, a.layout, a.out_dir and os.path.abspath(a.out_dir)) else 1)
    elif a.cmd == "enus-check":
        sys.exit(1 if enus_check(a.only, a.out_dir) else 0)
    elif a.cmd == "scale":
        scale(a.exp)
    else:
        status()


if __name__ == "__main__":
    main()
