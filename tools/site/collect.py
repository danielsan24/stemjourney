#!/usr/bin/env python3
"""Collect the facts of the family site from already judged sources into site-src/episodes.json.

Deterministic: the same sources give the same bytes. No text is translated here. A field that has no
judged text in a language is written as null; `--sync-strings` then appends its key
(episodes.<ID>.<field>) with the English text to site-src/strings/<lang>.yaml and to
site-src/TO_TRANSLATE.md, so that the writer sees exactly what is missing. Existing keys are never touched.

Sources, per field (first that has the field wins):
  title        locales/<lang>/<id>.yaml (unit s.title) ; locales/_catalog/<id>.yaml ; content/<id>/story.md
  discovery    the Explorer's Question unit of the same files
  buy          the "Top-up" line of the booklet's What-you-need box (same files), only where release/INDEX.md lists a price
  ages, week   content/map/stations.yaml
  session      release/INDEX.md
  parts, grams, hours   experiments/<id>/cad/print_notes.md (the estimate model), or release/slicer.json when it has the episode
  places       locales/<lang>/map.yaml (place.N, theme.N)
  extras       the passed activity cards (Optional episodes, English only): title, question and minutes from content/<id>/story.md,
               parts from experiments/<id>/contract.json, what to buy from experiments/<id>/topups.csv, grams and hours from release/slicer.json
For en-US the word table of locales/en-US/shared.yaml is applied to English text (tools/l10n.py word_table).
"""
import argparse, csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import yaml  # noqa: E402

SRC = os.path.join(ROOT, "site-src")
FIELDS = ("title", "discovery", "buy")      # the fields that carry words
LABEL = re.compile(r"(\*\*[^*\n]+?\*\*|<b>[^<]+?</b>)")
BUY_LABEL = re.compile(r"top-?up|to buy", re.I)
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-ZÀ-ÖØ-Þ])")


# What the writer must say in each key that is TODO-WRITER (the rows of TO_TRANSLATE.md). Plain words for a parent on a phone.
KEY_NOTES = {
    "safety.note": "Shown above the judged safety text, which stays unchanged. Two short sentences: in this text 'review' means the project's panel of AI programs, not people; file names in brackets are for developers, a parent can ignore them.",
    "bed.rule": "ONE rule for the printer plate, shown on every adventure card and under the all-in-one downloads, with no gap: a plate under 22 cm takes the 180 mm files; 22 cm or more takes the 220 mm files. Add two or three printers as examples (small plate: Bambu Lab A1 mini; large plate: A1, P1S, Prusa Core One). Say it by the button names ('plate 180 mm' / 'plate 220 mm'). It replaces the old episode.bed_help.",
    "all.text": "CHANGED MEANING. What the two big downloads are (all booklets and all print files of this language) in one sentence. Do NOT say which plate size to take here: bed.rule is shown right under it.",
    "share.address": "CHANGED MEANING. Label above the short address the QR code opens (it forwards to this page). It is not the page's own address, so do not say 'the address of this page'.",
    "episode.buy_none": "CHANGED MEANING. Shown when no shop purchase is needed. Say: nothing to buy in a shop, but the booklet's grown-up page lists things to find at home (the data does not separate 'to buy' from 'from home', so this is one generic line).",
    "episode.time_title": "Label (dt) of the session time with the child, e.g. 'With your child'. The value is 'about N min (ages X)'.",
    "episode.prep_title": "Label (dt) of the preparation line, e.g. 'Before the session'.",
    "episode.prep_note": "One generic line on every card: read the grown-up page of the booklet first; some adventures need preparation the day before (printing, cutting, glue drying). The data has no judged per-episode preparation time, so nothing is invented.",
    "episode.print_value_one": "Same as episode.print_value but for exactly 1 part (singular: '{parts} part'). Placeholders {parts} {hours} {grams}.",
    "term.fitgauge": "THE one name of the test piece (marble, straw, syringe strips) used everywhere on the site and in the zip read-me files, in this language. The booklets use several names (Italian: 'cartoncino della settimana 1', 'Biglia della prova (sett. 1)', 'cannuccia n. 3 della Settimana 1'); the glossary has no row for it. Choose one, and make the booklets' name appear in brackets once. Then REWORD steps.2.title, steps.2.text, steps.2.button, button.fitgauge to use {fitgauge} instead of their own wording.",
    "episodes.MS-1.band_note": "Shown under the ages of adventure 1: the booklet says its 9-12 role (sibling's Logbook, page 8). Use the booklet's own wording ('9-12: Diario' in Italian). English: '9-12: sibling Logbook role'.",
    "zip.print.title": "First line of the read-me inside every print zip (this file's language).",
    "zip.print.intro": "One sentence before the numbered list: print these files, in this order. The code lists the real plate file names.",
    "zip.print.step": "One list line; placeholders {n} and {file}: e.g. '{n}. Print {file}'.",
    "zip.print.fitvariants": "Placeholder {file}. What that file is: the same parts a little tighter or looser; print it ONLY if the booklet's fit test (page 2, test fit) asks for it; you may delete the pieces you do not need first.",
    "zip.print.single": "Placeholder {folder}. The single parts folder is only for one part that broke or got lost; ignore it otherwise.",
    "zip.print.names": "Placeholders {bed_folder} {bed_mm}. The booklet's grown-up box names folders of the project's source ('experiments/<ID>/cad/out/', 'a1mini/', 'dist/...'): in this download the plates are in {bed_folder} and the booklet is the PDF you downloaded; the map is the map PDF on the site. Say it in plain words.",
    "zip.print.english": "HOW_TO_PRINT.md in this zip is in English and is not needed; it names both plate sizes, only one is here.",
    "zip.fit.title": "First line of the read-me in the fit-gauge zip. Use {fitgauge}.",
    "zip.fit.what": "What the {fitgauge} is for: three strips with holes; you try your own marble, straw and syringe in them, and learn which size (S, M, L) of parts to print. Print it once, before adventure 1. Say whether adventure 1 needs it (see the booklet) in the words the booklet uses.",
    "zip.fit.need": "What you need at home: one marble, one drinking straw, one 10 ml syringe without a needle (the one from the booklets).",
    "zip.fit.files": "Placeholders {strips} (the three strip file names) and {plate} (one file with all three on one plate, fits a 180 mm plate). Say which to print: the single plate, or the three strips one by one.",
    "zip.bundle.title": "First line of the read-me at the top of the all-in-one zip.",
    "zip.bundle.start": "Placeholder {folder}: the folder to open first (map, safety page, fit gauge).",
    "zip.bundle.episodes": "One folder per adventure, in journey order, named week number + code + title; each has the booklet PDF and a 'print' folder with the plates and a read-me.",
    "zip.bundle.bed": "This download holds the print files for ONE plate size; the other size is a separate download on the site.",
}


def load(p):
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)


def site_cfg():
    return load(os.path.join(SRC, "site.yaml"))


def word_table_for_en_us():
    try:
        import l10n
        words = (load(os.path.join(ROOT, "locales", "en-US", "shared.yaml")) or {}).get("words")
        return l10n.word_table(words)
    except Exception as e:  # tools/l10n.py needs the project's own environment; say so, never guess
        sys.exit(f"collect: cannot import tools/l10n.py for the en-US word table: {e}")


def clean(text):
    t = re.sub(r"<[^>]+>", "", text)
    t = re.sub(r"\*\*|\*|`", "", t)
    return re.sub(r"[ \t\r\n]+", " ", t.replace("\xa0", " ")).strip(" ·")


def first_sentence(t):
    return SENT.split(t, 1)[0].strip().rstrip(".") if t else t


def segments(text):
    parts = LABEL.split(text)
    return [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]


def buy_segment(unit_src, unit_tgt):
    """(english, translated or None) body of the Top-up segment, same segment index in both."""
    ss = segments(unit_src)
    idx = next((i for i, (l, _) in enumerate(ss) if BUY_LABEL.search(l)), None)
    if idx is None:
        return None, None

    def body(b):
        b = re.split(r"\s·\s|</p>", b)[0]
        return first_sentence(clean(b))
    en = body(ss[idx][1])
    if unit_tgt is None:
        return en, None
    ts = segments(unit_tgt)
    if len(ts) != len(ss):
        return en, None
    tr = body(ts[idx][1]) or None
    # a judged line that no longer carries every number of the current master is stale: it needs the writer
    if tr and not numbers(en) <= numbers(tr):
        return en, None
    return en, tr


def numbers(t):
    return {n.replace(",", ".") for n in re.findall(r"\d+(?:[.,]\d+)?", t)} - {"1"}     # "1 roll" may be said without the digit


def parse_index():
    rows = {}
    for line in open(os.path.join(ROOT, "release", "INDEX.md"), encoding="utf-8"):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 9 and re.match(r"^[A-Z]{2}-\d$", c[0]):
            sess = {b: int(m) for b, m in re.findall(r"(6-8|9-12):\s*(\d+)", c[6])}
            price = re.search(r"€\s*([\d.]+)", c[7])
            rows[c[0]] = {"session": sess, "to_buy_eur": float(price.group(1)) if price else None}
    return rows


def parse_print_notes(ep):
    p = os.path.join(ROOT, "experiments", ep, "cad", "print_notes.md")
    lines = open(p, encoding="utf-8").read().splitlines()
    qi, parts, total = None, 0, None
    for ln in lines:
        if not ln.startswith("|"):
            continue
        cells = [x.strip() for x in ln.strip().strip("|").split("|")]
        if qi is None:
            if "qty" in [c.lower() for c in cells]:
                qi = [c.lower() for c in cells].index("qty")
            continue
        if ln.startswith("| **episode total"):
            g = re.search(r"\*\*(?:about |≈ )?([\d.]+) g", ln)
            h = re.search(r"\*\*(?:about |≈ )?([\d.]+) h", ln)
            if g and h:
                total = (float(g.group(1)), float(h.group(1)))
            break
        if set(ln) <= set("|-: "):
            continue
        m = re.match(r"\d+", cells[qi]) if qi < len(cells) else None
        if m:
            parts += int(m.group())
    if total is None or not parts:
        sys.exit(f"collect: cannot read parts/grams/hours from {p}")
    sl = os.path.join(ROOT, "release", "slicer.json")       # a slicer's figures win over the estimate model
    if os.path.exists(sl):
        row = json.load(open(sl, encoding="utf-8"))["episodes"].get(re.search(r"experiments/([^/]+)/", p.replace(os.sep, "/")).group(1))
        if row:
            total = (row["grams"], row["hours"])
    return {"parts": parts, "grams": total[0], "hours": total[1]}


def fit_gauge():
    p = os.path.join(ROOT, "print", "fit_coupon", "print_notes.md")
    txt = open(p, encoding="utf-8").read()
    row = next(l for l in txt.splitlines() if l.startswith("| **total**"))
    h = re.search(r"≈\s*([\d.]+)\s*h", row)
    g = re.search(r"≈\s*([\d.]+)\s*g", row)
    n = len([l for l in txt.splitlines() if re.match(r"\| \w+ ladder", l)])
    return {"parts": n, "hours": float(h.group(1)), "grams": float(g.group(1))}


def story_title(ep):
    t = open(os.path.join(ROOT, "content", ep, "story.md"), encoding="utf-8").read()
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    return str(yaml.safe_load(m.group(1))["title"])


def card_buy(i):
    """what a card's family has to buy (experiments/<id>/topups.csv), in one line, or None"""
    p = os.path.join(ROOT, "experiments", i, "topups.csv")
    rows = [r for r in csv.DictReader(open(p, encoding="utf-8")) if float(r["line_total"] or 0)] if os.path.exists(p) else []
    if not rows:
        return None
    t = "; ".join(f"{re.sub(r' *[(][^()]*[)]', '', r['item']).strip()}, about \u20ac{float(r['line_total']):g} (estimate)" for r in rows)
    return t[:1].upper() + t[1:]


def extras():
    """the Optional episodes that passed as cards, in the order of their branch stations"""
    import booklet_format
    import ids
    topics = load(os.path.join(ROOT, "design", "topic_codes.yaml"))["topics"]
    slicer = json.load(open(os.path.join(ROOT, "release", "slicer.json"), encoding="utf-8"))["episodes"]
    out = []
    for i in ids.optional_ids():
        story = os.path.join(ROOT, "content", i, "story.md")
        if not booklet_format.is_card(i) or not os.path.exists(story) or ids.status(i) != "passed":
            continue
        t = open(story, encoding="utf-8").read()
        fm = yaml.safe_load(re.match(r"---\n(.*?)\n---", t, re.S).group(1))
        q = re.search(r"(?ms)^::: *question\b[^\n]*\n(.*?)^:::", t)
        if not q or i not in slicer:
            sys.exit(f"collect: {i}: no question box in story.md, or not in release/slicer.json")
        parts = json.load(open(os.path.join(ROOT, "experiments", i, "contract.json"), encoding="utf-8"))["parts"]
        reused = sorted({p["reused_from"] for p in parts if p.get("reused_from")}, key=ids.journey_key)
        out.append({"id": i, "title": str(fm["title"]), "question": clean(q.group(1)), "branches_from": ids.branches_from(i),
                    "topic": topics[ids.topic(i)]["name"], "topic_code": ids.topic(i), "bands": fm["band"], "difficulty": fm["difficulty"],
                    "session": {str(b): int(m) for b, m in fm["session_minutes"].items()},
                    "parts": sum(int(p["qty"]) for p in parts if not p.get("reused_from")), "reuses": reused,
                    "grams": slicer[i]["grams"], "hours": slicer[i]["hours"], "buy": card_buy(i)})
    return sorted(out, key=lambda e: (ids.station_no(e["branches_from"]), e["id"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sync-strings", action="store_true", help="append missing episodes.<ID>.<field> keys to the strings files")
    ap.add_argument("--out", default=os.path.join(SRC, "episodes.json"))
    a = ap.parse_args()
    cfg = site_cfg()
    st = load(os.path.join(ROOT, "content", "map", "stations.yaml"))["stations"]
    core = sorted(st, key=lambda s: (s["week"], s["id"]))
    index = parse_index()
    table = word_table_for_en_us()
    cat = {s["id"]: {u["id"]: u for u in load(os.path.join(ROOT, "locales", "_catalog", s["id"] + ".yaml"))["units"]} for s in core}
    catmap = load(os.path.join(ROOT, "locales", "_catalog", "map.yaml"))
    catmap = {u["id"]: u for u in catmap["units"]}

    def lang_units(src_dir, name):
        p = os.path.join(ROOT, "locales", src_dir, name + ".yaml")
        if not os.path.exists(p):
            return None, None
        d = load(p)
        return {u["id"]: u for u in d["units"]}, d.get("meta", {}).get("stage")

    # A localized edition is offered only when it passed in its language AND the release holds its files: the site links
    # every edition to .../releases/latest/download/<name>, and build_site.py stops on a name the manifest lacks. An
    # edition that passes between two releases is merged with its verdicts and goes live with the next release.
    released = json.load(open(os.path.join(ROOT, "release", "assets.json"), encoding="utf-8")).get("episodes_offered", {})
    out = {"fit_gauge": fit_gauge(), "extras": extras(), "languages": {}}
    counts = {"judged": 0, "missing": 0}
    missing = {}     # lang -> [(ep, field, english)]
    for L in cfg["languages"]:
        d, srcdir = L["dir"], L["src"]
        res = {"places": {}, "episodes": []}
        # places: name and theme line
        mp, _ = lang_units(srcdir, "map") if srcdir else (None, None)
        for n in cfg["places"]:
            for kind in ("place", "theme"):
                uid = f"{kind}.{n}"
                en = catmap[uid]["src"]
                if d == "en":
                    txt = en
                elif d == "en-us":
                    tgt = (mp or {}).get(uid, {}).get("tgt")
                    txt = tgt or table(en)
                else:
                    txt = (mp or {}).get(uid, {}).get("tgt")
                res["places"].setdefault(str(n), {})[kind] = txt
                if txt is None:
                    sys.exit(f"collect: {d}: no judged text for {uid}")
        for s in core:
            ep = s["id"]
            units, stage = lang_units(srcdir, ep) if srcdir else (None, None)
            if d in ("fr", "es", "de") and (stage != "passed" or ep not in released.get(L["locale"], [])):
                continue            # offered only when the booklet passed in that language and is in the release
            if d == "it" and stage != "passed":
                sys.exit(f"collect: it/{ep} is not passed")
            cu = cat[ep]
            q_en = next(i for i, u in enumerate(cu.values()) if u["src"] == "Explorer's Question")
            ulist = list(cu.values())
            q_unit = ulist[q_en + 1]
            title_en = story_title(ep)
            row = {"id": ep, "week": s["week"], "arc": s["arc"], "bands": s["bands"]}
            row.update(index[ep])
            row.update(parse_print_notes(ep))
            eng = {"title": title_en, "discovery": q_unit["src"]}
            row["fields"] = {}

            def pick(uid, en_text):
                """judged text of one unit in this language, or None"""
                if d == "en":
                    return en_text
                u = (units or {}).get(uid)
                tgt = (u or {}).get("tgt") or None
                if d == "en-us":
                    return tgt or table(en_text)
                return tgt
            row["fields"]["title"] = pick("s.title", title_en)
            row["fields"]["discovery"] = pick(q_unit["id"], q_unit["src"])
            if row["to_buy_eur"]:
                bu = next(u for u in ulist if segments(u["src"]) and any(BUY_LABEL.search(l) for l, _ in segments(u["src"])))
                tgt_text = None
                if d == "en":
                    tgt_text = None
                else:
                    ut = (units or {}).get(bu["id"])
                    tgt_text = ut.get("tgt") if ut else None
                en_body, tr_body = buy_segment(bu["src"], tgt_text if d not in ("en",) else None)
                eng["buy"] = en_body
                if d == "en":
                    row["fields"]["buy"] = en_body
                elif d == "en-us":
                    row["fields"]["buy"] = tr_body or table(en_body)
                else:
                    row["fields"]["buy"] = tr_body
            for f, v in list(row["fields"].items()):
                if v is None:
                    counts["missing"] += 1
                    missing.setdefault(d, []).append((ep, f, eng[f]))
                else:
                    counts["judged"] += 1
            res["episodes"].append(row)
        out["languages"][d] = res
    out["_counts"] = counts
    text = json.dumps(out, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"collect: {counts['judged']} fields from judged text, {counts['missing']} need a writer -> {os.path.relpath(a.out, ROOT)}")
    if a.sync_strings:
        sync_strings(missing)


def yq(s):
    return json.dumps(s, ensure_ascii=False)


def sync_strings(missing):
    """append missing keys to the strings files; never touch a key that exists"""
    todo = []
    for d, items in sorted(missing.items()):
        p = os.path.join(SRC, "strings", d + ".yaml")
        data = load(p)
        have = (data.get("episodes") or {}) if data else {}
        add = [(ep, f, en) for ep, f, en in items if f not in (have.get(ep) or {})]
        if add:
            # the yaml mapping must stay one block, so the tail is rewritten as a whole
            merged = {ep: dict(v) for ep, v in have.items()}
            for ep, f, en in add:
                merged.setdefault(ep, {})[f] = en
            rewrite_episodes(p, merged)
        for ep, f, en in items:
            todo.append((d, ep, f, en))
    extra = []
    for fn in sorted(os.listdir(os.path.join(SRC, "strings"))):
        def walk(x, pre=""):
            for k, v in x.items():
                if isinstance(v, dict):
                    walk(v, f"{pre}{k}.")
                elif v == "TODO-WRITER":
                    extra.append((fn[:-5], pre + str(k)))
        walk(load(os.path.join(SRC, "strings", fn)))
    with open(os.path.join(SRC, "TO_TRANSLATE.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Words that need a writer\n\nGenerated by `tools/site/collect.py --sync-strings`. Each line is a key in "
                 "`site-src/strings/<lang>.yaml` under `episodes.<ID>.<field>`; its value is the English text for now.\n"
                 "When the writer has replaced a value, the line may stay (the list shows what had no judged text when it was made).\n\n"
                 "| language | key | English text, or what to say (TODO-WRITER keys) |\n|---|---|---|\n")
        for d, ep, f, en in todo:
            fh.write(f"| {d} | episodes.{ep}.{f} | {en} |\n")
        for d, k in extra:
            fh.write(f"| {d} | {k} | {KEY_NOTES.get(k, KEY_NOTES.get(k.replace('episodes.', '', 1).split('.', 1)[-1] if k.startswith('episodes.') else k, '(new key)'))} |\n")
    with open(os.path.join(SRC, "TO_TRANSLATE.md"), "a", encoding="utf-8", newline="\n") as fh:
        fh.write("\n## Written keys whose use changed (check them, not TODO)\n\n"
                 "- `steps.3.button`: now jumps to adventure 1, opened at the top of the list (it should say so: 'Start with adventure 1').\n"
                 "- `steps.1.button` and `steps.1.button_2`: the two-sheet map (A4; Letter for en-US) is now the FIRST button, the big sheet (A3; Tabloid) the second. The map picture links to the two-sheet file. `steps.1.text` should name the two-sheet file first.\n"
                 "- `steps.2.title`, `steps.2.text`, `steps.2.button`, `button.fitgauge`: use `{fitgauge}` (see `term.fitgauge`).\n"
                 "- `honest.built_link`: the form needs a free account on the site that hosts the project (a parent review said they would not create one). Decision for the coordinator if a second way to report is wanted.\n"
                 "- `chooser.line`, `notfound.title`, `notfound.line`: now shown in all six languages side by side (identical lines of en and en-us shown once). Keep each short.\n"
                 "- `episode.ages`, `episode.time_band`: ages now sit in the card's title line, time under `episode.time_title`.\n"
                 "- `qr.*` keys: the QR page now takes each language's own `share.title`, `share.text`, `share.address` and `button.*`; `qr.title`, `qr.intro`, `qr.for_language`, `qr.back` are no longer shown.\n")
    print(f"collect: TO_TRANSLATE.md lists {len(todo)} fields and {len(extra)} new keys")


def rewrite_episodes(path, merged):
    """replace the trailing `episodes:` block of a strings file with the merged mapping"""
    txt = open(path, encoding="utf-8").read()
    head = txt.split("\nepisodes:\n")[0].rstrip("\n")
    head = re.sub(r"\n# Per-episode words that have no judged text.*$", "", head, flags=re.S).rstrip("\n")
    lines = [head, "", "# Per-episode words that have no judged text in this language yet (written by collect.py --sync-strings).",
             "# The value is the English text: the writer replaces it, and the key stays.", "episodes:"]
    for ep in sorted(merged):
        lines.append(f"  {ep}:")
        for f in sorted(merged[ep]):
            lines.append(f"    {f}: {yq(merged[ep][f])}")
    open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
