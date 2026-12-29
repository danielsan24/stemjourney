#!/usr/bin/env python3
"""Step by step loses nothing: for every booklet of every language (220), every step has a screen of its own, and that
screen holds every word of the printed page that is not another step's own text (headings, safety lines, boxes, tables).
The lines graded as safety (blocks.py) stand together at the top: the step's own, then bans and dangers, then other rules;
nothing else stands among them (a grown-up box with the answers upside down is no rule).

    .venv/bin/python tools/app/e2e/steps.py

Runs the app's own reader-do.js (screens, wordsOf) on the committed data in headless Chrome; the expected words are
collected here from the data alone. Pictures and frames to draw in stand on the page's own screen.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(HERE)]
from chrome import Chrome, ROOT  # noqa: E402

DATA = os.path.join(ROOT, "site", "app", "data")
JS = """(async () => {
  const m = await import('./js/reader-do.js'), d = await (await fetch('data/%s.json')).json();
  const text = b => { const o = []; for (const k of ['title','html','cap']) if (b[k]) o.push(b[k]);
    if (b.t === 'list') o.push(...b.items); if (b.t === 'table') o.push(...b.rows.flat().map(c => c.h));
    for (const x of b.blocks || []) o.push(...text(x)); for (const i of b.items || []) if (i && i.blocks) for (const x of i.blocks) o.push(...text(x)); return o; };
  const answers = b => b.kind === 'upside' || (b.blocks || []).some(answers), adult = b => b.kind === 'grown-up' && !answers(b);
  const deep = b => b.kind === 'upside' ? 0 : Math.max(adult(b) ? 2 : b.care || 0, ...(b.cares || []).filter(g => g > 1), ...(b.t === 'box' && !adult(b) ? (b.blocks || []).map(deep).filter(g => g > 1) : []), 0);
  const raw = {}, note = bs => (bs || []).forEach(b => { raw[b.id] = Math.max(deep(b), ...(b.cares || [])); note(b.blocks); (b.items || []).forEach(i => i && i.blocks && note(i.blocks)); });
  d.sections.forEach(s => note(s.blocks));       // the grades in the data, not those that the page gives itself
  const order = s => { const { care, more } = m.ordered(m.wordsOf(s.lead)), g = care.filter(b => b.t !== 'head').map(b => b.own ? 3 : b.care || 0);
    return { loose: care.filter(b => b.t !== 'head' && (answers(b) || !(raw[b.id] ?? raw[b.id.slice(0, -1)]))).map(b => b.id), late: [...(s.before || []), ...(s.after || [])].filter(b => b.t !== 'fig' && deep(b)).map(b => b.id).concat([...more, ...m.wordsOf(s.rest)].filter(b => b.t !== 'head' && deep(b)).map(b => b.id)), sorted: g.every((x, i) => !i || g[i - 1] >= x) }; };
  return m.screens(d).map(s => ({ key: s.key, ...(s.step ? order(s) : {}), page: s.page, step: !!s.step, also: s.step?.also || [],
    words: s.step ? [...s.step.blocks, ...(s.before || []), ...(s.after || []), ...m.wordsOf(s.lead), ...m.wordsOf(s.rest)].flatMap(text) : s.blocks.flatMap(text) }));
})()"""


def flat(s):
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def pieces(b):
    """the texts of a block, without what is inside"""
    out = [b[k] for k in ("title", "html", "cap") if b.get(k)]
    if b["t"] == "list":
        out += b["items"]
    if b["t"] == "table":
        out += [c["h"] for r in b["rows"] for c in r]
    return [flat(x) for x in out if flat(x)]


def split(blocks, steps, page):
    """steps: {key: its own texts}; page: the texts that belong to no step"""
    for b in blocks:
        page += pieces(b)
        split(b.get("blocks") or [], steps, page)
        for i in b.get("items") or []:
            if isinstance(i, dict):
                if i.get("key"):
                    own = steps.setdefault(i["key"], [])
                    split(i["blocks"], steps, own)
                else:
                    split(i["blocks"], steps, page)


def main():
    bad, n, books = [], 0, 0
    with Chrome("tab") as c:
        c.goto("#/en/")
        for d in sorted(x for x in os.listdir(DATA) if os.path.isdir(os.path.join(DATA, x))):
            for f in sorted(os.listdir(os.path.join(DATA, d))):
                if not re.fullmatch(r"[A-Z]{2}[-+]\d\.json", f):
                    continue
                books += 1
                data = json.load(open(os.path.join(DATA, d, f), encoding="utf-8"))
                got = c.js(JS % f"{d}/{f[:-5]}")
                by = {x["key"]: x for x in got}
                for s in data["sections"]:
                    steps, page = {}, []
                    split(s["blocks"], steps, page)
                    for k, own in steps.items():
                        n += 1
                        if k not in by or not by[k]["step"]:
                            bad.append(f"{d}/{f[:-5]} step {k}: no screen of its own")
                            continue
                        if by[k]["late"] or not by[k]["sorted"]:
                            bad.append(f"{d}/{f[:-5]} step {k}: a line about safety is not among the rules at the top: {by[k]['late'][:4]}")
                        if by[k]["loose"]:
                            bad.append(f"{d}/{f[:-5]} step {k}: among the rules at the top stands a block that is no safety line: {by[k]['loose'][:4]}")
                        have = "|".join(flat(w) for w in by[k]["words"])
                        lost = [w for w in own + page if w not in have]
                        if lost:
                            bad.append(f"{d}/{f[:-5]} step {k} (page {s['page']}): {len(lost)} texts of the page missing, first {lost[0][:80]!r}")
                    if s["role"] in ("instructions", "result"):
                        have = "|".join(flat(w) for x in got if x["page"] == s["page"] for w in x["words"])
                        bad += [f"{d}/{f[:-5]} page {s['page']}: never shown step by step: {w[:80]!r}" for w in page if w not in have]
    for b in bad[:60]:
        print("FAIL", b)
    print(f"steps: {n} step screens in {books} booklets: " + (f"FAILED, {len(bad)} problems" if bad else "each holds every word of its page"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
