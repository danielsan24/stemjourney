#!/usr/bin/env python3
"""Pack the built files of a release as assets, deterministically.

Built files (booklet PDFs, maps, safety pages, print files) are not in the
repository. They live in a dist/ folder produced by the build and judged as
they are. This script copies or zips them under stable names (no version in
the name, so .../releases/latest/download/<name> stays valid), writes
SHA256SUMS.txt, and regenerates release/ASSETS.md and release/assets.json.

  python tools/release_assets.py --dist dist --out release-assets [--version v0.1.0]
  python tools/release_assets.py --dist dist --out release-assets --check
  python tools/release_assets.py --dist dist --out release-assets --extra safety-en.pdf=<path>

--extra NAME=PATH supplies an asset that dist/ does not hold. Only `safety-<locale>.pdf` is accepted. The English
safety PDF is made from SAFETY.md the way tools/safety_l10n.py publish makes the localized ones (copy the file, then
`tools/render.py booklet SAFETY.md --format pdf-a4 --out <dir>/SAFETY.pdf`), outside dist/. The file passes the same
personal-data scan as every other input.

What is offered comes from locales/STATUS.md (only cells that say "passed";
en-US and the English master are offered for every Core episode, see
RULES below). Nothing in dist/ is read for writing or changed.

RULES (decisions, see release/ASSETS.md):
  * English master: all Core episodes. en-US: all Core episodes (the Core year
    passed in en-US; its STATUS cells for later episodes read "word table").
  * it-IT, fr-FR, es-ES, de-DE: only the episodes whose STATUS cell says
    "passed".
  * Zips are deterministic: sorted entries, fixed timestamp, fixed modes,
    deflate level 9. Same inputs, same bytes.
  * Every packed file is scanned for personal data first (PDF metadata and
    object dictionaries, text, files inside 3MF zips). A name, an e-mail
    address or a home path stops the run (exit 2); other metadata is only
    counted.

Standard library only, except PyMuPDF for the PDF metadata scan (optional:
without it the PDFs are scanned as raw bytes only).
"""
from __future__ import annotations

import argparse
import getpass
import hashlib
import io
import json
import os
import re
import socket
import sys
import unicodedata
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_VERSION = "v0.1.0"
MAX_ASSET_BYTES = 500 * 1000 * 1000
MAX_ASSETS = 1000
ZIP_DATE = (1980, 1, 1, 0, 0, 0)

# edition key -> (dist subfolder of the booklets, folder of the maps, map files)
LOCALES = ["en", "en-US", "it-IT", "fr-FR", "es-ES", "de-DE"]
LOCALE_LANG = {"en": "en", "en-US": "en-US", "it-IT": "it", "fr-FR": "fr", "es-ES": "es", "de-DE": "de"}
STATUS_COL = {"en-US": 0, "it-IT": 1, "fr-FR": 2, "es-ES": 3, "de-DE": 4}
BEDS = {"bed220": "bed_220mm", "bed180": "bed_180mm"}
LABEL = {"en": "English (UK, A4)", "en-US": "English (US, Letter)", "it-IT": "Italian (bilingual, A4)",
         "fr-FR": "French (A4)", "es-ES": "Spanish (A4)", "de-DE": "German (A4)"}


def booklet_dir(loc: str) -> str:
    return {"en": "pdf-a4", "en-US": "en-US/pdf-letter"}.get(loc, f"{loc}/pdf-a4")


def map_specs(loc: str):
    """(suffix, dist-relative source, description)"""
    if loc == "en":
        return [("a3", "pdf-a3/journey_map.pdf", "Journey map, A3"),
                ("2xa4", "pdf-a3/journey_map_2xA4.pdf", "Journey map on two A4 sheets")]
    if loc == "en-US":
        return [("tabloid", "en-US/pdf-tabloid/journey_map.pdf", "Journey map, Tabloid (11 x 17 in)"),
                ("2xletter", "en-US/pdf-tabloid/journey_map_2xLetter.pdf", "Journey map on two Letter sheets")]
    return [("a3", f"{loc}/pdf-a3/journey_map.pdf", "Journey map, A3"),
            ("2xa4", f"{loc}/pdf-a3/journey_map_2xA4.pdf", "Journey map on two A4 sheets")]


EXTRA: dict[str, Path] = {}   # --extra NAME=PATH: inputs that are not in dist/ (keyed by the pseudo path "extra/NAME")


def safety_src(loc: str):
    if loc == "en":
        # no judged English safety PDF in dist/; one rendered from SAFETY.md is given with --extra safety-en.pdf=...
        return "extra/safety-en.pdf" if "safety-en.pdf" in EXTRA else None
    return f"{booklet_dir(loc)}/SAFETY.pdf"


# ---------------------------------------------------------------- inputs

def core_episodes():
    """[(id, week, title)] in journey order from release/INDEX.md (Core table)."""
    out, in_core = [], False
    for line in (ROOT / "release" / "INDEX.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            in_core = line.strip() == "## Core"
            continue
        if in_core and line.startswith("|"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if re.fullmatch(r"[A-Z]{2}-\d", c[0]):
                out.append((c[0], int(c[1]), c[3]))
    return out


def asset_id(ep):
    """the id inside a download name: an asset name holds no '+' (ASSET_NAME), so MC+2 is written MC-plus-2"""
    return ep.replace("+", "-plus-")


def extra_episodes():
    """[(id, title)] of the activity cards the site offers: the passed Optional episodes (tools/site/collect.py)"""
    d = json.loads((ROOT / "site-src" / "episodes.json").read_text(encoding="utf-8"))
    return [(e["id"], e["title"]) for e in d.get("extras", [])]


EXTRAS_README = """StemJourney extras: short activity cards

Each folder holds one small experiment: the card (a PDF of 4 to 6 pages, in English) and its 3D files.

1. Open the card and read its Grown-up check first.
2. Printer plate of 22 cm or more: print the files in print/bed_220mm.
   Smaller plate, such as 18 cm: print the files in print/bed_180mm.
   Print the files named plate_1, plate_2 and so on. The folder single_parts is only for a part that broke or got lost.
3. Some cards need their own slicer settings, for example 100 % infill. The card and print/HOW_TO_PRINT.md name them.
   Set them before you slice.
4. fit_variants.3mf, where there is one, holds tighter or looser parts. Print it only if the card's test fit asks for it.

Nobody has reported building these yet. They are sliced, and their hours and grams are computer estimates.
"""


def status_cells():
    """{(episode, locale): stage word} from locales/STATUS.md."""
    cells = {}
    for line in (ROOT / "locales" / "STATUS.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if not re.fullmatch(r"[A-Z]{2}-\d", c[0]) or len(c) < 6:
            continue
        for loc, i in STATUS_COL.items():
            cell = c[1 + i]
            m = re.search(r"\b(passed|translated|revised|draft|held)\b", cell)
            cells[(c[0], loc)] = m.group(1) if m else ("word-table" if "word table" in cell else "none")
    return cells


def offered(eps, cells):
    """{locale: [episode ids]}"""
    out = {"en": [e[0] for e in eps], "en-US": [e[0] for e in eps]}
    for loc in ("it-IT", "fr-FR", "es-ES", "de-DE"):
        out[loc] = [e[0] for e in eps if cells.get((e[0], loc)) == "passed"]
    return out


def slug(s: str, limit=48) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-")
    if len(s) > limit:
        s = s[:limit].rsplit("-", 1)[0]
    return s


def localized_title(ep: str, loc: str, english: str) -> str:
    lang = LOCALE_LANG[loc]
    f = ROOT / "locales" / lang / f"{ep}.yaml"
    if lang != "en" and f.is_file():
        lines = f.read_text(encoding="utf-8").splitlines()
        for i, ln in enumerate(lines):
            if ln.strip() == "- id: s.title":
                for ln2 in lines[i + 1:i + 5]:
                    m = re.match(r"\s+tgt:\s*(.*)$", ln2)
                    if m:
                        v = m.group(1).strip()
                        if v[:1] == "'" and v[-1:] == "'":
                            v = v[1:-1].replace("''", "'")
                        elif v[:1] == '"' and v[-1:] == '"':
                            v = v[1:-1]
                        if slug(v):
                            return v
                break
    return english


# ---------------------------------------------------------------- scan

class Scanner:
    def __init__(self):
        names = {getpass.getuser(), Path.home().name, socket.gethostname().split(".")[0]}
        self.idents = [n.lower().encode() for n in names if len(n) >= 4]
        self.pats = {
            "home-path": re.compile(rb"(/Users/[^\s/\\\"'<>]+|/home/[^\s/\\\"'<>]+|[A-Za-z]:\\\\?Users\\\\?[^\s\\\"'<>]+)"),
            "email": re.compile(rb"\b[A-Za-z0-9._%+-]{2,}@[A-Za-z0-9-]{3,}(?:\.[A-Za-z0-9-]+)*\.[a-z]{2,10}\b"),
        }
        self.cache = {}
        self.counts = Counter()      # kind -> hits
        self.files = Counter()       # kind -> files scanned
        self.meta = {}               # field -> Counter of values (non-personal summary)
        self.hits = []               # (path, kind, short)

    def _bytes(self, label, data: bytes):
        for kind, rx in self.pats.items():
            for m in rx.finditer(data):
                self.hits.append((label, kind, kind))
                self.counts[kind] += 1
        low = data.lower()
        for ident in self.idents:
            n = low.count(ident)
            if n:
                self.hits.append((label, "own-name-or-machine", "identity string"))
                self.counts["own-name-or-machine"] += n

    def scan(self, path: Path):
        if path in self.cache:
            return
        self.cache[path] = True
        label = str(path)
        ext = path.suffix.lower()
        if ext == ".pdf":
            self.files["pdf"] += 1
            self._bytes(label, path.read_bytes())
            try:
                import pymupdf as fitz  # PyMuPDF
            except ImportError:
                return
            doc = fitz.open(path)
            for k, v in (doc.metadata or {}).items():
                if v and k in ("author", "creator", "producer", "title", "subject", "keywords"):
                    self.meta.setdefault(k, Counter())[v if len(v) < 60 else v[:57] + "..."] += 1
                    self._bytes(label + f"#meta:{k}", v.encode("utf-8", "ignore"))
            for x in range(1, doc.xref_length()):
                try:
                    self._bytes(label + f"#obj{x}", doc.xref_object(x, compressed=False).encode("utf-8", "ignore"))
                except Exception:
                    pass
            try:
                self._bytes(label + "#xmp", (doc.get_xml_metadata() or "").encode("utf-8", "ignore"))
            except Exception:
                pass
            doc.close()
        elif ext == ".3mf":
            self.files["3mf"] += 1
            with zipfile.ZipFile(path) as z:
                for n in z.namelist():
                    self._bytes(label + "!" + n, z.read(n))
        else:
            self.files["text"] += 1
            self._bytes(label, path.read_bytes())


# ---------------------------------------------------------------- pack

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()


def write_zip(dest: Path, entries):
    """entries: list of (arcname, source Path). Sorted, fixed time and modes."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    seen = set()
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for arc, src in sorted(entries, key=lambda e: e[0]):
            assert arc not in seen, arc
            seen.add(arc)
            zi = zipfile.ZipInfo(arc, ZIP_DATE)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.create_system = 3
            zi.external_attr = 0o644 << 16
            if isinstance(src, bytes):
                z.writestr(zi, src)
                continue
            with open(src, "rb") as f, z.open(zi, "w", force_zip64=True) as w:
                for ch in iter(lambda: f.read(1 << 20), b""):
                    w.write(ch)


# ---------------------------------------------------------------- plain-language read-me files in the zips
# One text file per site language at the top of a zip, made from site-src/strings/<lang>.yaml (keys zip.*) and from the
# real file names in the zip. Names: README_FILES. en-US and en share the English text.
README_FILES = {"it": "LEGGIMI-it.txt", "en": "README-en.txt", "fr": "LISEZMOI-fr.txt", "es": "LEEME-es.txt", "de": "LIESMICH-de.txt"}
README_LANG_OF_LOCALE = {"en": "en", "en-US": "en", "it-IT": "it", "fr-FR": "fr", "es-ES": "es", "de-DE": "de"}
ALLOW_TODO = False
_STR = {}
_PS = None


def print_settings():
    """tools/print_settings.py, loaded by its path (this script may run isolated: python -I)"""
    global _PS
    if _PS is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location("print_settings", ROOT / "tools" / "print_settings.py")
        _PS = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_PS)
    return _PS


def zip_strings(lang):
    if lang not in _STR:
        import yaml
        d = yaml.safe_load((ROOT / "site-src" / "strings" / f"{lang}.yaml").read_text(encoding="utf-8"))
        z = {str(k): v for k, v in d["zip"].items()}
        flat = {}
        for k, v in z.items():
            if isinstance(v, dict):
                for k2, v2 in v.items():
                    flat[f"{k}.{k2}"] = v2
            else:
                flat[k] = v
        term = d["term"]["fitgauge"]
        _STR[lang] = (flat, term)
    return _STR[lang]


def readme_text(lang, kind, names, bed=None, ep=None):
    """kind: print | fit | bundle. ep: the episode of a print read-me (its slicer settings). names: file names inside the folder the read-me sits in (relative paths)."""
    flat, term = zip_strings(lang)
    todo = [k for k, v in flat.items() if "TODO-WRITER" in str(v)]
    if todo and not ALLOW_TODO:
        raise SystemExit(f"zip.* strings in {lang}.yaml still have TODO-WRITER ({todo[0]}...): the writer must fill them, or pass --allow-todo")
    bed_folder = BEDS.get(bed, "")
    mm = {"bed220": "220", "bed180": "180"}.get(bed, "")
    f = lambda key, **kw: flat[key].format(fitgauge=term, bed_folder=bed_folder, bed_mm=mm, **kw)
    out = []
    if kind == "print":
        plates = sorted(n for n in names if re.fullmatch(rf"{re.escape(bed_folder)}/plate_\d+\.3mf", n))
        out += [f("print.title"), ""]
        own = print_settings().lines(ep, lang) if ep else []
        if own:      # before the list of files: a plate sliced with the stock profile would be a wasted print
            out += [f("print.settings")] + [f"- {t}" for t in own] + [""]
        else:
            out += [f("print.stock"), ""]
        out += [f("print.intro"), ""]
        singles = print_settings().print_files(ep) if ep else []
        gone = [n for n in singles if n not in names]
        if gone:
            raise SystemExit(f"{ep}: print/settings.yaml print_files not in the pack: {gone}")
        out += [f("print.step", n=i + 1, file=n) for i, n in enumerate(singles or plates)]
        out.append("")
        fv = [n for n in names if n.endswith("fit_variants.3mf")]
        whole = print_settings().variant_set(ep) if ep else None
        if fv and whole:
            out += [" and ".join(sorted(n for n in names if "/fit_variants" in n)) + ": " + whole, ""]
        elif fv:
            out += [f("print.fitvariants", file=fv[0]), ""]
        if not singles and any(n.startswith("single_parts/") for n in names):
            out += [f("print.single", folder="single_parts"), ""]
        out += [f("print.names"), "", f("print.english")]
    elif kind == "fit":
        strips = sorted(n for n in names if n.startswith("coupon_"))
        one = [n for n in names if n.startswith("all-three")]
        out += [f("fit.title"), "", f("fit.what"), "", f("fit.need"), "", f("fit.files", strips=", ".join(strips), plate=(one[0] if one else ""))]
    else:
        out += [f("bundle.title"), "", f("bundle.start", folder="1-start-here"), "", f("bundle.episodes"), "", f("bundle.bed")]
    return ("\n".join(out) + "\n").encode("utf-8")


def with_readmes(entries, prefix, kind, langs, bed=None, ep=None):
    """entries of one folder (arc names start with prefix) plus the read-me files"""
    names = [a[len(prefix):] for a, _ in entries]
    extra = [(prefix + README_FILES[l], readme_text(l, kind, names, bed, ep)) for l in langs]
    return entries + extra


ALL_LANGS = ["it", "en", "fr", "es", "de"]


def human(n):
    return f"{n / 1e6:.1f} MB" if n >= 1e5 else f"{n / 1e3:.1f} kB"


class Plan:
    """Collects assets: each has a name, meta and either a file to copy or zip entries."""

    def __init__(self, dist: Path, allow_missing: bool):
        self.dist, self.allow_missing = dist, allow_missing
        self.assets = []      # dicts
        self.missing = []
        self.sources = set()

    def need(self, rel: str, what: str):
        p = EXTRA[rel[len("extra/"):]] if rel.startswith("extra/") else self.dist / rel
        if p.is_file():
            self.sources.add(p)
            return p
        self.missing.append(f"{what}: dist/{rel}")
        return None

    def add_file(self, name, rel, kind, ep, loc, bed, desc):
        p = self.need(rel, name)
        if p:
            self.assets.append(dict(name=name, kind=kind, episode=ep, locale=loc, bed=bed, desc=desc, copy=p))

    def add_zip(self, name, entries, kind, ep, loc, bed, desc):
        if entries:
            self.sources.update(s for _, s in entries if isinstance(s, Path))
            self.assets.append(dict(name=name, kind=kind, episode=ep, locale=loc, bed=bed, desc=desc, entries=entries))


def print_entries(plan: Plan, ep: str, bed: str | None, prefix: str, langs=ALL_LANGS):
    """Files of one episode's print pack. bed None = no bed folder (single parts only)."""
    base = plan.dist / "print" / ep
    ents = []
    how = plan.need(f"print/{ep}/HOW_TO_PRINT.md", f"{ep} HOW_TO_PRINT")
    if how:
        ents.append((f"{prefix}HOW_TO_PRINT.md", print_settings().with_block(how.read_text(encoding="utf-8"), ep).encode("utf-8")))
    folder = BEDS[bed]
    plates = sorted((base / folder).glob("*.3mf")) if (base / folder).is_dir() else []
    if not plates:
        plan.missing.append(f"{ep} plates: dist/print/{ep}/{folder}/*.3mf")
    for p in plates:
        ents.append((f"{prefix}{folder}/{p.name}", p))
    for p in sorted((base / "single_parts").glob("*.3mf")) if (base / "single_parts").is_dir() else []:
        ents.append((f"{prefix}single_parts/{p.name}", p))
    return with_readmes(ents, prefix, "print", langs, bed, ep)


def fit_coupon_entries(plan: Plan, prefix: str, langs=ALL_LANGS):
    fc = plan.dist.parent / "print" / "fit_coupon"
    out = []
    # tools/a1mini.py writes out/bed_180mm/; out/a1mini/ is the folder name of coupons built before 0.2.0
    plate = "out/bed_180mm/plate_1.3mf" if (fc / "out/bed_180mm/plate_1.3mf").is_file() else "out/a1mini/plate_1.3mf"
    for rel, arc in [(plate, "all-three-on-one-plate.3mf"),
                     ("out/coupon_marble.3mf", "coupon_marble.3mf"),
                     ("out/coupon_straw.3mf", "coupon_straw.3mf"),
                     ("out/coupon_syringe.3mf", "coupon_syringe.3mf")]:
        p = fc / rel
        if p.is_file():
            plan.sources.add(p)
            out.append((prefix + arc, p))
        else:
            plan.missing.append(f"fit coupon: {p}")
    return with_readmes(out, prefix, "fit", langs)


def build_plan(dist: Path, allow_missing: bool):
    eps = core_episodes()
    cells = status_cells()
    off = offered(eps, cells)
    plan = Plan(dist, allow_missing)
    eptitle = {e[0]: (e[1], e[2]) for e in eps}

    # fit coupon: the same files serve every bed (one plate of 166 x 102 mm fits 180 mm)
    plan.add_zip("fit-coupon.zip", fit_coupon_entries(plan, ""), "fit-coupon", None, None, "any",
                 "Fit gauge coupon: three ladders and one single plate for 180 mm beds and larger, with a plain-language read-me in five languages")

    # print packs per episode and bed
    for ep, wk, title in eps:
        for bed in BEDS:
            plan.add_zip(f"{ep}-print-{bed}.zip", print_entries(plan, ep, bed, f"{ep}/"), "print", ep, None, bed,
                         f"{ep} print files for a {'220 mm or larger' if bed == 'bed220' else '180 mm'} bed: its plates, "
                         f"the single parts (small, for a part that breaks), HOW_TO_PRINT.md, and a plain-language read-me in five languages")

    # the extras (Optional episodes): a card in English, the two print zips, one bundle of everything
    ents = []
    for ep, title in extra_episodes():
        a = asset_id(ep)
        plan.add_file(f"{a}-card-en.pdf", f"pdf-a4/{ep}.pdf", "card", ep, "en", None, f"{ep} activity card (an extra, English, A4)")
        folder = f"stemjourney-extras-en/{a}-{slug(title)}/"
        b = plan.need(f"pdf-a4/{ep}.pdf", "card")
        if b:
            ents.append((f"{folder}{a}-card-en.pdf", b))
        for bed in BEDS:
            pe = print_entries(plan, ep, bed, f"{a}/", ["en"])
            plan.add_zip(f"{a}-print-{bed}.zip", pe, "print", ep, None, bed,
                         f"{ep} print files for a {'220 mm or larger' if bed == 'bed220' else '180 mm'} bed: its plates, the single parts, "
                         "HOW_TO_PRINT.md and a plain-language read-me in English")
            have = {n for n, _ in ents}
            ents += [(n, s) for n, s in ((folder + "print/" + arc[len(a) + 1:], s) for arc, s in pe) if n not in have and not n.endswith("/README-en.txt")]
    if ents:
        ents.append(("stemjourney-extras-en/README-en.txt", EXTRAS_README.encode("utf-8")))
        plan.add_zip("stemjourney-extras-en.zip", ents, "bundle", None, "en", "any", f"All {len(extra_episodes())} extras (activity cards, English) with the print files for both bed sizes")

    for loc in LOCALES:
        ids = off[loc]
        # booklets
        for ep in ids:
            plan.add_file(f"{ep}-booklet-{loc}.pdf", f"{booklet_dir(loc)}/{ep}.pdf", "booklet", ep, loc, None,
                          f"{ep} booklet, {LABEL[loc]}")
        # maps, safety
        for suf, rel, d in map_specs(loc):
            plan.add_file(f"journey-map-{loc}-{suf}.pdf", rel, "map", None, loc, None, f"{d}, {LABEL[loc]}")
        s = safety_src(loc)
        if s:
            plan.add_file(f"safety-{loc}.pdf", s, "safety", None, loc, None, f"Safety page, {LABEL[loc]}")
        else:
            plan.missing.append(f"safety-{loc}.pdf: no judged English safety PDF exists in dist/ (SAFETY.md only)")

        # per-edition bundles
        for bed in BEDS:
            root = f"stemjourney-{loc}-{bed}/"
            ents = []
            start = root + "1-start-here/"
            for suf, rel, d in map_specs(loc):
                p = plan.need(rel, "map")
                if p:
                    ents.append((f"{start}journey-map-{loc}-{suf}.pdf", p))
            if s:
                p = plan.need(s, "safety")
                if p:
                    ents.append((f"{start}safety-{loc}.pdf", p))
            rl = README_LANG_OF_LOCALE[loc]
            ents += fit_coupon_entries(plan, start + "fit-coupon/", [rl])
            for ep in ids:
                wk, en_title = eptitle[ep]
                folder = f"{root}w{wk:02d}-{ep}-{slug(localized_title(ep, loc, en_title))}/"
                b = plan.need(f"{booklet_dir(loc)}/{ep}.pdf", "booklet")
                if b:
                    ents.append((f"{folder}{ep}-booklet-{loc}.pdf", b))
                ents += print_entries(plan, ep, bed, folder + "print/", [rl])
            ents.append((root + README_FILES[rl], readme_text(rl, "bundle", [], bed)))
            plan.add_zip(f"stemjourney-{loc}-{bed}.zip", ents, "bundle", None, loc, bed,
                         f"Everything for the {LABEL[loc]} edition, {len(ids)} episodes, print files for a "
                         f"{'220 mm or larger' if bed == 'bed220' else '180 mm'} bed: booklets, map, safety page, fit coupon")
    return plan, off, cells


# ---------------------------------------------------------------- status.json checks

def status_checks(dist: Path):
    """Compare the English PDFs in dist with the checksum recorded in experiments/<id>/status.json."""
    exp = dist.parent / "experiments"
    res = []
    for ep, _, _ in core_episodes():
        pdf = dist / "pdf-a4" / f"{ep}.pdf"
        sj = exp / ep / "status.json"
        rec = None
        if sj.is_file():
            ck = json.loads(sj.read_text(encoding="utf-8")).get("checksums", {})
            rec = next((v for k, v in ck.items() if k.endswith(f"{ep}.pdf") or k == "pdf"), None)
        if not pdf.is_file():
            res.append((ep, "no-pdf", None, None))
        elif rec is None:
            res.append((ep, "none-recorded", None, None))
        else:
            got = sha256_file(pdf)
            res.append((ep, "match" if got == rec else "MISMATCH", rec, got))
    return res


# ---------------------------------------------------------------- output files

# An asset name is one path segment of the download URL .../releases/latest/download/<name>: no "/", "..", "%", "?",
# "#", backslash or space, so a link built from it cannot leave the release (tools/site/check_site.py checks the links).
ASSET_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.-]*$")


def bad_names(names):
    return sorted(n for n in names if not isinstance(n, str) or not ASSET_NAME.fullmatch(n) or ".." in n)


def write_outputs(out: Path, assets, version, scan: Scanner, off, missing, check_status):
    bad = bad_names(a["name"] for a in assets)
    if bad:
        raise SystemExit(f"release_assets: asset names must match {ASSET_NAME.pattern} (one URL segment): {bad}")
    lines = []
    for a in sorted(assets, key=lambda a: a["name"]):
        lines.append(f"{a['sha256']}  {a['name']}")
    (out / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    rel = ROOT / "release"
    rel.mkdir(exist_ok=True)
    total = sum(a["bytes"] for a in assets)
    j = {
        "version": version,
        "url_pattern": "https://github.com/danielsan24/stemjourney/releases/latest/download/<name>",
        "count": len(assets) + 1,  # + SHA256SUMS.txt
        "total_bytes": total,
        "episodes_offered": {loc: off[loc] for loc in LOCALES},
        "assets": [{k: a[k] for k in ("name", "bytes", "sha256", "kind", "episode", "locale", "bed")}
                   | {"description": a["desc"]} for a in sorted(assets, key=lambda a: a["name"])],
    }
    (rel / "assets.json").write_text(json.dumps(j, indent=1, ensure_ascii=True) + "\n", encoding="utf-8")

    md = [f"# Release assets ({version})", "",
          "Generated by `tools/release_assets.py`; do not edit by hand. Machine-readable: `release/assets.json`. "
          "Download URL: `https://github.com/danielsan24/stemjourney/releases/latest/download/<name>`. "
          "Check a download against `SHA256SUMS.txt`.", "",
          f"{len(assets) + 1} files including `SHA256SUMS.txt`, {human(total)} in total, largest "
          f"{max(assets, key=lambda a: a['bytes'])['name']} ({human(max(a['bytes'] for a in assets))}).", "",
          "## Episodes offered per edition", ""]
    for loc in LOCALES:
        md.append(f"- {loc} ({LABEL[loc]}): {len(off[loc])} of 36")
    md.append(f"- Extras (activity cards, English only): {', '.join(e for e, _ in extra_episodes()) or 'none'}. In a file name `MC+2` is written `MC-plus-2`.")
    md += ["", "A locale offers an episode only when its locales/STATUS.md cell says passed.", "",
           "## Rules", "",
           "- Names use ASCII letters, digits, `-` and `.` only and carry no version.",
           "- Zips are deterministic (sorted entries, fixed timestamp, fixed deflate level): the same inputs give the same bytes.",
           "- `stemjourney-<locale>-bed<220|180>.zip` holds one top folder: `1-start-here/` (map, safety page, fit coupon), "
           "then one folder per episode in journey order, named `w<week>-<ID>-<title>` (ASCII), each with the booklet and its `print/` folder "
           "(`HOW_TO_PRINT.md`, the plates of that bed, the single parts, a read-me in the edition's language). The top folder and `1-start-here/fit-coupon/` carry a read-me too.",
           "- Print zips hold the plates of one bed size, `single_parts/` (each under 1.5 MB, for a part that breaks) and `HOW_TO_PRINT.md` "
           "(English; it names both bed folders, only one is in the zip). Each print zip also has a short plain-language read-me per site language "
           "(`LEGGIMI-it.txt`, `README-en.txt`, `LISEZMOI-fr.txt`, `LEEME-es.txt`, `LIESMICH-de.txt`) made from `site-src/strings/*.yaml` (keys `zip.*`) and the real file names.",
           "- `fit-coupon.zip` is one file for every bed: the three ladders as separate 3MF files, one plate with all three "
           "(166 mm wide, fits a 180 mm bed) and the five read-me files (the technical print notes stay in the repository).",
           "- No `START-HERE.txt` is included: no judged family text for it exists in `locales/`; the site carries the family pages.",
           "", "## Not available", ""]
    md += [f"- {m}" for m in missing] or ["- nothing"]
    md += ["", "## Personal-data scan of packed inputs", ""]
    md.append("Scanned: PDF bytes, PDF metadata and every object dictionary, XMP, every file inside each 3MF, text files. "
              "Looked for home paths, e-mail addresses and the build machine's user, home and host names. "
              + ("**Hits: " + ", ".join(f"{k} {v}" for k, v in scan.counts.items()) + "**" if scan.counts else "Hits: none."))
    md.append("")
    md.append("Files scanned: " + ", ".join(f"{k} {v}" for k, v in sorted(scan.files.items())) + ".")
    for k in sorted(scan.meta):
        md.append(f"- PDF `{k}` values: " + "; ".join(f"`{v}` x{n}" for v, n in scan.meta[k].most_common(5)))
    md += ["", "## Assets", "", "| name | size | what |", "|---|---:|---|"]
    for a in sorted(assets, key=lambda a: a["name"]):
        md.append(f"| `{a['name']}` | {human(a['bytes'])} | {a['desc']} |")
    md.append("| `SHA256SUMS.txt` | 0.0 MB | SHA-256 of every asset above |")
    (rel / "ASSETS.md").write_text("\n".join(md) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- main

def do_check(out: Path) -> int:
    man = json.loads((ROOT / "release" / "assets.json").read_text(encoding="utf-8"))
    bad = 0
    want = {a["name"]: a for a in man["assets"]}
    for n in bad_names(want):
        print(f"NAME    {n!r}: not one URL segment matching {ASSET_NAME.pattern}"); bad += 1
    for n, a in want.items():
        p = out / n
        if not p.is_file():
            print(f"MISSING {n}"); bad += 1; continue
        if p.stat().st_size != a["bytes"]:
            print(f"SIZE    {n}: {p.stat().st_size} != {a['bytes']}"); bad += 1; continue
        if sha256_file(p) != a["sha256"]:
            print(f"SHA256  {n}"); bad += 1
    sums = out / "SHA256SUMS.txt"
    if not sums.is_file():
        print("MISSING SHA256SUMS.txt"); bad += 1
    else:
        got = dict(reversed(l.split("  ", 1)) for l in sums.read_text(encoding="utf-8").splitlines() if l)
        for n, a in want.items():
            if got.get(n) != a["sha256"]:
                print(f"SUMS    {n}"); bad += 1
    for p in sorted(out.iterdir()):
        if p.name not in want and p.name != "SHA256SUMS.txt":
            print(f"EXTRA   {p.name}"); bad += 1
    print(f"check: {len(want)} assets, {bad} differences")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dist", default="dist")
    ap.add_argument("--out", default="release-assets")
    ap.add_argument("--version", default=DEFAULT_VERSION)
    ap.add_argument("--allow-missing", action="store_true", help="list missing inputs instead of failing")
    ap.add_argument("--extra", action="append", default=[], metavar="NAME=PATH",
                    help="add an input that is not in dist/; only safety-<locale>.pdf is accepted (repeatable)")
    ap.add_argument("--check", action="store_true", help="verify --out against release/assets.json")
    ap.add_argument("--names", action="store_true", help="only check that every name in release/assets.json is one safe URL segment, and print/settings.yaml (no dist needed)")
    ap.add_argument("--allow-todo", action="store_true", help="pack read-me files even if their strings still say TODO-WRITER (a test build only)")
    a = ap.parse_args()
    global ALLOW_TODO
    ALLOW_TODO = a.allow_todo
    dist, out = Path(a.dist).resolve(), Path(a.out).resolve()
    for e in a.extra:
        name, _, path = e.partition("=")
        if not re.fullmatch(r"safety-(%s)\.pdf" % "|".join(map(re.escape, LOCALES)), name) or not Path(path).is_file():
            print(f"--extra {e!r}: need safety-<locale>.pdf=<existing file>"); return 2
        EXTRA[name] = Path(path).resolve()
    if a.names:
        names = [x["name"] for x in json.loads((ROOT / "release" / "assets.json").read_text(encoding="utf-8"))["assets"]]
        bad = bad_names(names)
        for n in bad:
            print(f"NAME    {n!r}: not one URL segment matching {ASSET_NAME.pattern}")
        print(f"names: {len(names)} assets, {len(bad)} bad")
        unsaid = print_settings().check()
        for m in unsaid:
            print(f"SETTING {m}")
        print(f"print settings: {len(print_settings().load())} episodes with their own, {len(unsaid)} problems")
        return 1 if bad or unsaid else 0
    if a.check:
        return do_check(out)
    if not dist.is_dir():
        print(f"dist not found: {dist}"); return 2

    plan, off, cells = build_plan(dist, a.allow_missing)
    if plan.missing and not a.allow_missing:
        print("Missing inputs (use --allow-missing to list instead of failing):")
        for m in plan.missing:
            print("  " + m)
        return 2

    sc = Scanner()
    for p in sorted(plan.sources):
        sc.scan(p)
    bad = [h for h in sc.hits]
    if bad:
        print("PERSONAL DATA found, nothing packed:")
        for lab, kind, _ in bad[:40]:
            print(f"  {kind}: {lab}")
        return 2

    out.mkdir(parents=True, exist_ok=True)
    wanted = set()
    for asset in plan.assets:
        dest = out / asset["name"]
        if not re.fullmatch(r"[A-Za-z0-9.-]+", asset["name"]):
            raise SystemExit("bad asset name " + asset["name"])
        wanted.add(asset["name"])
        if "copy" in asset:
            if not dest.is_file() or sha256_file(dest) != sha256_file(asset["copy"]):
                dest.write_bytes(asset["copy"].read_bytes())
        else:
            write_zip(dest, asset["entries"])
        asset["bytes"] = dest.stat().st_size
        asset["sha256"] = sha256_file(dest)
        if asset["bytes"] >= MAX_ASSET_BYTES:
            raise SystemExit(f"{asset['name']} is over 500 MB")
    for p in out.iterdir():
        if p.name not in wanted and p.name not in ("SHA256SUMS.txt",):
            p.unlink()
    if len(plan.assets) + 1 > MAX_ASSETS:
        raise SystemExit("too many assets")

    write_outputs(out, plan.assets, a.version, sc, off, plan.missing, None)
    total = sum(x["bytes"] for x in plan.assets)
    big = max(plan.assets, key=lambda x: x["bytes"])
    print(f"{len(plan.assets) + 1} files, {total} bytes ({human(total)}), largest {big['name']} {human(big['bytes'])}")
    if plan.missing:
        print("missing (allowed):")
        for m in plan.missing:
            print("  " + m)
    print("scan hits:", dict(sc.counts) or "none", "| files scanned:", dict(sc.files))
    for k, c in sc.meta.items():
        print(f"  pdf {k}: {dict(c.most_common(4))}")
    mism = 0
    for ep, st, rec, got in status_checks(dist):
        if st != "match":
            print(f"status.json {ep}: {st}")
            mism += st == "MISMATCH"
    print(f"status.json checksum comparison done, mismatches: {mism}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
