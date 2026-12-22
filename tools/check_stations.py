#!/usr/bin/env python3
"""Map circle and trail numbers: every built episode, every edition (Q-032, HUMAN_DIRECTIVES 24).

The journey map prints STATION numbers (tools/ids.py station_no). A booklet must name its own station's circle and
send the trail to the next Core station; a week number (weeks include rest weeks) is always wrong. FL-2 and FL-3
passed with week numbers because the old check ran on new episodes only, and on the English master only.

  P=.venv/bin/python; $P tools/check_stations.py            every built episode (contract, text, drawings, all PDFs)
                                                  and the spec and premise of every other Core episode
  $P tools/check_stations.py FL-2 [FL-3 ...]                only these
Exit 1 on any failure. No episode is exempt. Also called by tools/precheck.py, tools/l10n.py and tools/build_release.py."""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import ids  # noqa: E402

CIRCLE = r"(?:circles?|kreise?|cerchi[oe]?|c[ií]rculos?|cercles?|stations?|stazion[ei]|estaci[oó]n(?:es)?)"
TRAIL = r"(?:trail|spur|scia|rastro|camino|chemin|path|percorso|traccia|sentier|sendero|weg)"
MAP = r"(?:map|mappa|karte|carte|mapa|stamp)"
NO = r"(?:(?:no|nr|num|n)\s?[.°º]\s*|(?:number|nummer|numero|número|numéro)\s+)?"       # "no. 12", "n° 12", "Nummer 12"
NUM = r"(\d{1,2})(?![\d.,]*\d)(?!\s*(?:mm|cm|m|ml|g|%|°)(?!\w))"                           # not "12 cm" or "12.5"
AND = r"(?:\s*(?:,|&|/|and|und|et|e|y)\s*(?:then\s+|dann\s+|poi\s+|puis\s+|luego\s+)?" + NUM + r")?"
WORDS = {w: n for n, w in enumerate("one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
                                    "fifteen sixteen seventeen eighteen nineteen twenty".split(), 1)}
CIRCLE_RE = re.compile(rf"(?i)\b{CIRCLE}\s+{NO}{NUM}{AND}")
ORD_RE = re.compile(rf"(?i)\b(\d{{1,2}})\s?(?:st|nd|rd|th|\.|º|°|ª|er|e|ème)\s+{CIRCLE}\b")     # "12th circle", "12. Kreis"
WORD_RE = re.compile(rf"(?i)\bcircle\s+({'|'.join(sorted(WORDS, key=len, reverse=True))})\b")
YOURS_RE = re.compile(r"(?i)\b(\d{1,2})\s+(?:is yours|gehört dir|è tuo|est à toi|es tuyo)")
TRAIL_RE = re.compile(rf"(?i)\b{TRAIL}\b([^!?]*?)(?=[.!?](?:\s+[A-ZÀ-Ý¡¿(]|\s*$)|[!?]|$)")   # the rest of the sentence
TO_RE = re.compile(rf"(?i)(?:\b(?:to|towards|bis|zu|fino al?|al|hasta(?: el)?|au)\b|jusqu['’]au)\s+(?:{CIRCLE}\s+)?{NO}{NUM}{AND}")


def clean(text):
    t = text.replace("­", "")
    t = re.sub(r"(?<=[a-zà-ÿ])-\s*\n\s*(?=[a-zà-ÿ])", "", t)                # a word split at a line end
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\*", "", t))
    t = re.sub(r"\(?\b(?:6\s?[–-]\s?8|9\s?[–-]\s?12)\b", " ", t)            # the age bands are not stations
    return re.sub(r"\bSt\. ", "St ", t)


def marks(t):
    """[(number, start)] of every circle or station named in a cleaned text, in reading order."""
    out = [(int(g), m.start()) for m in CIRCLE_RE.finditer(t) for g in m.groups() if g]
    out += [(int(m.group(1)), m.start()) for r in (ORD_RE, YOURS_RE) for m in r.finditer(t)]
    out += [(WORDS[m.group(1).lower()], m.start()) for m in WORD_RE.finditer(t)]
    return sorted(out, key=lambda x: x[1])


def trail_numbers(t):
    """The numbers a trail sentence says to go TO. Its other numbers (pages, labels on the drawn map) are not stations."""
    return {int(g) for m in TRAIL_RE.finditer(t) for k in TO_RE.finditer(m.group(1)) for g in k.groups() if g}


# the last circle drawn is the next station; MS-1's drawing also shows the one after it (checked 2026-12-01)
DRAWN_EXTRA = {"MS-1": 1}


def wanted(item):
    core = ids.core_ids()
    n = core.index(item)
    return ids.station_no(item), (ids.station_no(core[n + 1]) if n + 1 < len(core) else None)


def check_text(item, text, where, need=True, earlier=False, map_page=True):
    """Failures for one text. need: it must name the circle and the next one. earlier: circles already marked may be
    named too ("circle 6 is marked"). map_page=False: only a number named next to the map counts."""
    own, nxt = wanted(item)
    ok = {own, nxt}
    t = clean(text)
    found = [(n, at) for n, at in marks(t)
             if map_page or re.search(rf"(?i)\b{MAP}\b", t[max(0, at - 60):at + 60])]
    to = trail_numbers(t) if map_page else set()
    nums = {n for n, _ in found}
    out = [f"{where}: map circle {n}, it must be {own} (trail to {nxt})" for n in sorted(nums - ok) if not (earlier and n < own)]
    out += [f"{where}: the trail goes to {n}, it must go to {nxt}" for n in sorted(to - {nxt})]
    out += [f"{where}: says {n} is the reader's, it must be {own}" for n in sorted({int(x) for x in YOURS_RE.findall(t)} - {own})]
    if need and own not in nums:
        out.append(f"{where}: does not name circle {own}")
    if need and nxt and nxt not in nums | to:
        out.append(f"{where}: does not send the trail to {nxt}")
    return out


def check_pdf(item, path):
    """The map page (the last page but one) must be right; no other page may name a wrong circle next to the map."""
    import pymupdf
    d = pymupdf.open(path)
    where = os.path.relpath(path, ROOT) if path.startswith(ROOT) else path
    if len(d) < 12:
        return [f"{where}: {len(d)} pages, no map page found"]
    out = []
    for i in range(len(d)):
        last = i == len(d) - 2
        out += check_text(item, d[i].get_text(), f"{where} p{i + 1}", need=last, earlier=not last, map_page=last)
    return out


MAP_LINE = re.compile(rf"(?i)\b(?:{MAP}|{TRAIL})\b|\bin circle\s+\S+")


def check_plans(item):
    """spec.md and premise.md, where an episode starts: every Core episode, built or not."""
    out = []
    for rel in (f"experiments/{item}/spec.md", f"content/{item}/premise.md"):
        p = os.path.join(ROOT, rel)
        if os.path.exists(p):
            for i, line in enumerate(open(p, encoding="utf-8"), 1):
                if MAP_LINE.search(line):
                    out += check_text(item, line, f"{rel}:{i}", need=False, earlier=True, map_page=bool(marks(clean(line))))
    return out


def check_drawing(item, s, where):
    """The numbers drawn on the map picture: one unbroken run that ends at the next circle."""
    own, nxt = wanted(item)
    drawn = []
    for t in re.findall(r"<text[^>]*>(.*?)</text>", s, flags=re.S):
        t = re.sub(r"<[^>]+>", "", t).strip()
        if re.fullmatch(r"\d{1,2}", t):
            drawn.append(int(t))
    if not nxt or not drawn:
        return []
    last = nxt + DRAWN_EXTRA.get(item, 0)
    if own in drawn and sorted(set(drawn)) == list(range(min(drawn), last + 1)):
        return []
    return [f"{where}: circles drawn are {sorted(set(drawn))}; they must run without a gap through {own} and end at {last}"]


def check_sources(item):
    own, nxt = wanted(item)
    out = check_plans(item)
    cj = os.path.join(ROOT, "experiments", item, "contract.json")
    if os.path.exists(cj):
        raw = open(cj, encoding="utf-8").read()
        k = json.loads(raw)
        for key, want in (("station", own), ("next_station", nxt)):
            if key in k and k[key] != want:
                out.append(f"experiments/{item}/contract.json: {key} is {k[key]}, it must be {want}")
        for n in sorted({n for n, _ in marks(raw)} - {own, nxt}):
            out.append(f"experiments/{item}/contract.json: names map circle {n}, it must be {own} (trail to {nxt})")
    base = os.path.join(ROOT, "content", item)
    for name in ("story.md", "script.md"):
        p = os.path.join(base, name)
        if os.path.exists(p):
            for i, line in enumerate(open(p, encoding="utf-8"), 1):
                if MAP_LINE.search(line):
                    out += check_text(item, line, f"content/{item}/{name}:{i}", need=False, earlier=name == "script.md")
    alt = os.path.join(base, "illustrations", "alt_text.py")
    if os.path.exists(alt):
        for i, line in enumerate(open(alt, encoding="utf-8"), 1):
            if re.search(rf"(?i)\b{MAP}\b", line):
                out += check_text(item, line, f"content/{item}/illustrations/alt_text.py:{i}", need=False, earlier=True)
    for p in sorted(glob.glob(os.path.join(base, "illustrations", "*.svg"))):
        s, rel = open(p, encoding="utf-8").read(), os.path.relpath(p, ROOT)
        the_map = os.path.basename(p) in ("mapmark.svg", "stamp.svg")
        for pair in sorted(set(re.findall(r'<title[^>]*>([^<]*)</title>|aria-label="([^"]*)"', s))):
            t = " ".join(pair)
            out += check_text(item, t, f"{rel} (description)", need=False, earlier=True, map_page=the_map)
            if the_map and re.search(r"(?i)rest stop", t):
                out.append(f"{rel}: draws a rest stop (the map's circles are stations, not weeks)")
            for m in re.finditer(r"(?i)\bpoints? (?:at|to) circle (\d+)", t):
                if the_map and int(m.group(1)) != own:
                    out.append(f"{rel} (description): points at circle {m.group(1)}, it must be {own}")
        if os.path.basename(p) == "mapmark.svg":
            out += check_drawing(item, s, rel)
    return sorted(set(out))


def check(item):
    if not ids.is_core(item):
        return []
    out = check_sources(item)
    if not os.path.exists(os.path.join(ROOT, "dist", "pdf-a4", item + ".pdf")):
        out.append(f"dist/pdf-a4/{item}.pdf is missing, so its map page was not checked")
    for p in sorted(glob.glob(os.path.join(ROOT, "dist", "pdf-a4", item + ".pdf"))
                    + glob.glob(os.path.join(ROOT, "dist", "??-??", "pdf-*", item + ".pdf"))):
        if not re.search(r"pdf-(a3|tabloid)", p):
            out += check_pdf(item, p)
    return out


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    bad = 0
    for item in argv or [i for i in ids.built() if ids.is_core(i)]:
        if ids.is_optional(item):                       # no circle, no trail: the page names the dot beside its branch station
            f, n = os.path.join(ROOT, "content", item, "story.md"), ids.station_no(ids.info(item)["branches_from"])
            txt = re.sub(r"<[^>]+>|\*", "", open(f, encoding="utf-8").read()) if os.path.exists(f) else ""
            ok = bool(re.search(rf"(?i)\bdot {re.escape(item)}[^.!?]{{0,40}}\bstation {n}\b", txt))      # a station can have five dots
            print(f"{item}: " + (f"OK (side-quest dot {item} beside station {n})" if ok else f"FAIL story.md does not name 'the small dot {item}' beside station {n} (a station can have several dots)"))
            bad += not ok
            continue
        out = check(item)
        bad += len(out)
        print(f"{item}: " + ("OK (circle %s, trail to %s)" % wanted(item) if not out else f"{len(out)} wrong"))
        for o in out:
            print("  FAIL " + o)
    if not argv:
        rest = [i for i in ids.core_ids() if i not in set(ids.built())]
        out = [o for i in rest for o in check_plans(i)]
        bad += len(out)
        print(f"specs and premises of the {len(rest)} Core episodes not built yet: " + ("OK" if not out else f"{len(out)} wrong"))
        for o in out:
            print("  FAIL " + o)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
