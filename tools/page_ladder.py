#!/usr/bin/env python3
"""The page ladder: 12 -> 14 -> 16 pages. It decides how many pages a new episode has, from a measurement, so nobody
has to debate it (HUMAN_DIRECTIVES 25). The only writer of experiments/<id>/pages.json.

  P=.venv/bin/python
  $P tools/page_skeleton.py skel.md --numbers 2,3,7,8,9,10 --out scratch/<ID>/<worker-id>/skel --json > scratch/<ID>/<worker-id>/skel.json
  $P tools/page_ladder.py <id> --skel scratch/<ID>/<worker-id>/skel.json              first measurement
  $P tools/page_ladder.py <id> --skel scratch/<ID>/<worker-id>/skel.json --trimmed    after the one trim pass
  $P tools/page_ladder.py <id> --up         the decided plan was laid out and a page still does not fit: one step up
  $P tools/page_ladder.py <id>              print the decision on file
  $P tools/page_ladder.py --ledger          write release/COST_LEDGER.md: pages and print weight of every episode

What it measures: the millimetres the draft's adult pages (what you need, Grown-up check) and its instruction pages
(build, Try it, If it doesn't work, Logbook) use at full type size, with every required and safety line, from
tools/page_skeleton.py. Comic, cover, map and last page are fixed. A page holds 267 mm; a plan counts as fitting when
the text needs at most 93 % of its pages (steps and boxes cannot be split anywhere, so some room is lost at breaks).

  plan   adult pages   instruction pages   penalty points
  12     1             3                   0
  14     2             4                   1
  16     2             6                   2

The rule:
  1. The smallest plan that fits is the candidate.
  2. Try once more. If the candidate is above 12 and the text is within 12 % of fitting the plan below, the answer is
     TRIM (exit 2): ONE trim pass, then measure again and run with --trimmed. If it is further away than a trim can
     save, the candidate is taken at once. After --trimmed the smallest plan that fits is taken; no second trim pass.
  3. The trim pass may: drop optional blocks in the page plan's priority order, shorten sentences that are not
     safety lines, merge two pictures into one, move a nice-to-have tip to the last page. It may never: cut,
     shorten or weaken a safety line; make type or line height smaller; drop a step the child needs or the thing the
     child learns; send the reader back to an earlier page.
  4. Nothing fits 16 pages, or 16 was laid out and still fails: SIMPLIFY (exit 2): one design round that makes the
     experiment smaller (fewer steps, variants or adult jobs), on the designer's own judgement, then measure again.
     If that fails too: HELD (exit 3). That is the only page stop.
  5. The plan is final when the laid-out pages print SKELETON OK. If one page still does not fit in the decided plan,
     --up moves one step up (the try-once-more is already spent).

The penalty is real and is not a stop: the points go in the ledger and in the episode's index line, a 16-page
booklet cannot get a 5 from judge N (the grown-up's load), and the year aims at an average of at most 1 point per
Core episode. Nobody asks the human for a page count.
"""
import datetime, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import booklet_format as BF  # noqa: E402

PAGE_MM, PACK, NEAR = 267.0, 0.93, 0.12
LADDER = (12, 14, 16)


def cap(n, role):
    return len(BF.PLANS[n][role]) * PAGE_MM * PACK


def path(i):
    return os.path.join(ROOT, "experiments", i, "pages.json")


def load(i):
    try:
        return json.load(open(path(i), encoding="utf-8"))
    except (OSError, ValueError):
        return {"history": []}


def save(i, d):
    json.dump(d, open(path(i), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def measure(skel, i):
    """mm used by the adult pages and by the instruction pages of the draft (laid out for the episode's current plan)"""
    rows = json.load(open(skel, encoding="utf-8"))["pages"]
    cur = BF.plan(i)
    a = sum(r["used_mm"] for r in rows if r["page"] in cur["adult"])
    n = sum(r["used_mm"] for r in rows if r["page"] in cur["instructions"])
    if not a or not n:
        sys.exit(f"the skeleton must hold the adult pages {cur['adult']} and the instruction pages {cur['instructions']} "
                 f"of the current plan ({BF.page_count(i)} pages); found pages {[r['page'] for r in rows]}")
    return round(a, 1), round(n, 1)


def decide(i, skel, trimmed):
    d = load(i)
    a, n = measure(skel, i)
    fits = [p for p in LADDER if a <= cap(p, "adult") and n <= cap(p, "instructions")]
    h = {"utc": now(), "adult_mm": a, "instructions_mm": n, "trimmed": trimmed, "drafted_for": BF.page_count(i)}
    print(f"{i}: adult text {a} mm, instructions {n} mm (drafted for {BF.page_count(i)} pages)")
    for p in LADDER:
        print(f"  {p} pages hold {cap(p, 'adult'):.0f} mm adult, {cap(p, 'instructions'):.0f} mm instructions: "
              + ("fits" if p in fits else f"over by {max(0, a - cap(p, 'adult')):.0f} mm adult, {max(0, n - cap(p, 'instructions')):.0f} mm instructions"))
    if not fits:
        asked = any(x.get("decision") == "SIMPLIFY" for x in d["history"])
        if not trimmed:
            h["decision"], code = "TRIM", 2
            print("TRIM: it does not fit 16 pages. One trim pass (rule 3 in --help), measure again, run with --trimmed.")
        elif not asked:
            h["decision"], code = "SIMPLIFY", 2
            print("SIMPLIFY: still over 16 pages after the trim pass. One design round that makes the experiment smaller "
                  "(fewer steps, variants or adult jobs; your own judgement, keep what the child learns), then measure and run again with --trimmed.")
        else:
            h["decision"], code = "HELD", 3
            print("HELD: over 16 pages after a trim pass and a simpler design. Write the numbers in release/GAPS.md and go on with the next episode.")
        d["history"].append(h)
        save(i, d)
        return code
    cand = fits[0]
    if cand > 12 and not trimmed:
        low = LADDER[LADDER.index(cand) - 1]
        oa, on_ = max(0, a - cap(low, "adult")), max(0, n - cap(low, "instructions"))
        if oa <= NEAR * a and on_ <= NEAR * n:
            h["decision"] = "TRIM"
            d["history"].append(h)
            save(i, d)
            print(f"TRIM: {low} pages are within reach: save {oa:.0f} mm of adult text and {on_:.0f} mm of instructions. "
                  f"ONE trim pass (rule 3 in --help), measure again, run with --trimmed. If it still does not fit, {cand} pages are taken without further question.")
            return 2
        print(f"no trim pass: {low} pages are {oa:.0f} mm (adult) and {on_:.0f} mm (instructions) away, more than a trim can save")
    return accept(i, d, cand, h)


def accept(i, d, n, h):
    h["decision"] = n
    d["history"].append(h)
    d.update(pages=n, points=BF.PAGE_POINTS[n], decided_utc=h["utc"])
    save(i, d)
    print(f"DECIDED: {i} has {n} pages ({BF.PAGE_POINTS[n]} penalty point{'s' if BF.PAGE_POINTS[n] != 1 else ''}). "
          f"Plan: `tools/booklet_format.py {i}`. Lay the pages out for this plan; it is final when page_skeleton prints SKELETON OK. "
          f"Write the line 'Pages: {n} (page ladder: adult {h.get('adult_mm', '-')} mm, instructions {h.get('instructions_mm', '-')} mm"
          f"{', one step up: a laid-out page did not fit' if h.get('why') else (', after one trim pass' if h.get('trimmed') else '')})' in spec.md.")
    return 0


def up(i):
    d = load(i)
    cur = d.get("pages")
    if cur is None:
        sys.exit(f"{i}: no decision yet; run with --skel first")
    h = {"utc": now(), "trimmed": True, "why": "laid out in the decided plan, a page still does not fit"}
    if cur == LADDER[-1]:
        asked = any(x.get("decision") == "SIMPLIFY" for x in d["history"])
        h["decision"] = "HELD" if asked else "SIMPLIFY"
        d["history"].append(h)
        save(i, d)
        print("HELD: 16 pages laid out still do not fit after a simpler design. release/GAPS.md, next episode." if asked else
              "SIMPLIFY: 16 pages laid out still do not fit. One design round that makes the experiment smaller, then measure again.")
        return 3 if asked else 2
    return accept(i, d, LADDER[LADDER.index(cur) + 1], h)


def ledger():
    import capcheck, ids as IDS
    rows, tot = [], [0, 0, 0]
    seen = [i for i in IDS.core_ids()
            if BF.legacy(i) or "pages" in load(i)]
    for i in seen:
        n = BF.page_count(i)
        decided = BF.legacy(i) or "pages" in load(i)
        pp = BF.PAGE_POINTS[n] if decided else None
        g, hh = capcheck.corrected(i) if os.path.exists(os.path.join(ROOT, "experiments", i, "cad", "check_mesh.json")) else (None, None)
        wp, wl = capcheck.tier(g, hh) if g is not None else (None, "not designed yet")
        rows.append(f"| {i} | {n if decided else 'not decided'} | {pp if pp is not None else ''} | "
                    f"{f'{g} g / {hh} h' if g is not None else ''} | {wl} | {wp if wp is not None else ''} |")
        if pp is not None and wp is not None:
            tot = [tot[0] + pp, tot[1] + wp, tot[2] + 1]
    o = ["# Cost ledger: booklet pages and print weight per episode", "",
         "Generated by `tools/page_ladder.py --ledger` (HUMAN_DIRECTIVES 25). Longer booklets and heavier prints are allowed and penalized, "
         "never forbidden: the only hard limits are safety and that every part fits the printer's bed.", "",
         "| id | pages | page points | print (estimate) | print tier | print points |", "|---|---|---|---|---|---|"] + rows + [""]
    if tot[2]:
        o += [f"Average over {tot[2]} episodes with both numbers: {tot[0] / tot[2]:.2f} page points and {tot[1] / tot[2]:.2f} print points "
              f"(the year aims at 1.0 or less for each; a target, reported, not a stop).", ""]
    open(os.path.join(ROOT, "release", "COST_LEDGER.md"), "w", encoding="utf-8").write("\n".join(o))
    print(f"release/COST_LEDGER.md written: {len(rows)} episodes")
    return 0


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if a[0] == "--ledger":
        return ledger()
    i = a[0]
    msg = BF.IDS.explain(i)
    if msg:
        sys.exit(msg)
    if BF.legacy(i):
        sys.exit(f"{i} is one of the nine booklets passed at 12 pages; the ladder is for later episodes")
    if "--up" in a:
        return up(i)
    if "--skel" in a:
        return decide(i, a[a.index("--skel") + 1], "--trimmed" in a)
    d = load(i)
    print(f"{i}: {d['pages']} pages, {d['points']} point(s), decided {d['decided_utc']}" if "pages" in d else
          f"{i}: not decided yet ({BF.DEFAULT_PAGES} pages until the ladder runs); {len(d['history'])} measurement(s) on file")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
