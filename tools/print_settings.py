#!/usr/bin/env python3
"""The slicer settings a family must change, per episode (print/settings.yaml).

  print_settings.py --check     exit 1 if a language is missing, the numbers differ between languages, or an episode
                                whose booklet or print notes name a setting has no entry
  print_settings.py <id> [lang] print the lines of one episode

Used by tools/release_assets.py (read-me files of the print zips) and tools/print_pack.py (HOW_TO_PRINT.md). The .3mf
plates carry shapes only, so a setting that is not written down for the family is lost.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, "print", "settings.yaml")
LANGS = ["en", "it", "fr", "es", "de"]
# a setting named in the grown-up pages of a booklet (never "peel off any brim", which is said of every print)
IN_BOOKLET = re.compile(r"wall loops|\binfill\b|add a pause|choose Add pause|\bmm brim\b|\bbrim \d", re.I)
NOTES_LINE = re.compile(r"^Print settings:.*$|^\*\*[^*\n]*\bwall loops\b.*$", re.I | re.M)
STOCK = {"wall loops": "2", "top shell layers": "5", "bottom shell layers": "3", "sparse infill": "15"}
_CACHE = None


def load():
    global _CACHE
    if _CACHE is None:
        import yaml
        with open(FILE, encoding="utf-8") as f:
            _CACHE = yaml.safe_load(f)
    return _CACHE["episodes"]


def lines(ep, lang="en"):
    """the lines of one episode in one language; [] when the stock profile is enough"""
    return list((load().get(ep) or {}).get(lang) or [])


def print_files(ep):
    """the single_parts files to print instead of the plates (plates that mix two filaments), or []"""
    return [f"single_parts/{n}.3mf" for n in (load().get(ep) or {}).get("print_files") or []]


HEAD = "**Set these in the slicer first** (the files do not carry them; everything else stock):"


def with_block(how, ep):
    """HOW_TO_PRINT.md with the episode's settings above the plates; unchanged when it has none or holds them already"""
    try:
        with open(os.path.join(ROOT, "release", "slicer.json"), encoding="utf-8") as f:
            s = json.load(f)["episodes"].get(ep)
    except OSError:
        s = None
    if s:
        how = re.sub(r"about [\d.]+ g of filament and [\d.]+ h on the reference printer\. Grams and hours are estimates from a volume model, not from a slicer",
                     f"about {s['grams']:g} g of filament and {s['hours']:g} h on a Bambu Lab A1, by a slicer; nobody has weighed or timed it", how)
    own = lines(ep)
    if not own or HEAD in how:
        return how
    mark = "Pick the folder for your printer's bed:"
    if how.count(mark) != 1:
        raise SystemExit(f"{ep}: HOW_TO_PRINT.md has no line {mark!r}: cannot place its print settings")
    return how.replace(mark, "\n".join([HEAD, ""] + [f"- {t}" for t in own] + ["", mark]))


def off_plates(ep):
    """parts that must not sit on a ready plate (they need settings that would stop the whole plate from slicing)"""
    return list((load().get(ep) or {}).get("off_plates") or [])


def variant_set(ep):
    """what to do with the fit_variants files when they are one whole set to print, or None (a choice of tighter and looser versions)"""
    return (load().get(ep) or {}).get("variant_set")


def numbers(texts):
    """the numbers of a text, without part names such as M8 or cap_1, decimal comma or point alike"""
    t = re.sub(r"\bM8\b|\w*_\w*", " ", " ".join(texts))
    return sorted(n.replace(",", ".") for n in re.findall(r"\d+(?:[.,]\d+)?", t))


def names_a_setting(ep):
    """why an episode needs an entry, or None"""
    def read(*p):
        try:
            with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
                return f.read()
        except OSError:
            return ""
    m = IN_BOOKLET.search(read("content", ep, "story.md"))
    if m:
        return f"the booklet says {m.group(0)!r}"
    for line in NOTES_LINE.findall(read("experiments", ep, "cad", "print_notes.md")):
        for k, stock in STOCK.items():
            v = re.search(re.escape(k) + r"\W+(\d+)", line, re.I)
            if v and v.group(1) != stock:
                return f"print_notes.md asks for {v.group(0)!r} (stock: {stock})"
    try:
        mesh = json.loads(read("experiments", ep, "cad", "check_mesh.json") or "{}")
    except ValueError:
        mesh = {}
    brim = (mesh.get("summary", {}).get("a1mini") or {}).get("brim_parts")
    if brim and ep not in (_CACHE.get("optional_brim") or []):
        return f"check_mesh.json lays out a brim on {', '.join(brim)}"
    return None


def check():
    bad = []
    data = load()
    for ep, d in data.items():
        if not os.path.isdir(os.path.join(ROOT, "content", ep)):
            bad.append(f"{ep}: no such episode")
        for l in LANGS:
            v = d.get(l)
            if v is None and l != "en" and "+" in ep:
                continue          # an activity card is in English only, and so is its read-me (HUMAN_DIRECTIVES 33)
            if not isinstance(v, list) or not v or not all(isinstance(x, str) and x.strip() for x in v):
                bad.append(f"{ep}: no text for {l}")
            elif len(v) != len(d["en"]) or numbers(v) != numbers(d["en"]):
                bad.append(f"{ep}: {l} does not say the same numbers as en: {numbers(v)} / {numbers(d['en'])}")
    for ep in sorted(os.listdir(os.path.join(ROOT, "content"))):
        if os.path.exists(os.path.join(ROOT, "content", ep, "story.md")) and ep not in data:
            why = names_a_setting(ep)
            if why:
                bad.append(f"{ep}: {why}, but print/settings.yaml has no entry: the family would not be told")
    return bad


def main():
    a = sys.argv[1:]
    if a == ["--check"]:
        bad = check()
        for b in bad:
            print("FAIL", b)
        print(f"print settings: {len(load())} episodes with their own settings, {len(bad)} problems")
        return 1 if bad else 0
    if not a or a[0].startswith("-"):
        print(__doc__)
        return 0
    print("\n".join(lines(a[0], a[1] if len(a) > 1 else "en")) or "stock profile")
    return 0


if __name__ == "__main__":
    sys.exit(main())
