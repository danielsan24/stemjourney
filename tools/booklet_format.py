#!/usr/bin/env python3
"""The page plan of a booklet: how many pages an episode has and what each page is for. THE ONLY PLACE that says so.

HUMAN_DIRECTIVES 11 (12 pages), 24 (14 pages for episodes built from 2026-12-01; the nine passed ones keep 12) and
25 (the page ladder 12 -> 14 -> 16: a longer booklet is allowed when the text measurably needs it, and it is penalized).
The plan is decided by the episode id, never by how many pages a file happens to have: the nine passed booklets have
12; every other episode has the number in experiments/<id>/pages.json, written only by tools/page_ladder.py, and 14
until that file exists. Tools and briefs ask this
module; no tool types a page number. The plan in words: design/BOOKLET_TEMPLATE.md.

  P=.venv/bin/python; $P tools/booklet_format.py <id>       print the page plan of an episode
  from booklet_format import page_count, pages, first, last, label, reveal_page, resolution_page, name_by_page

Roles, in reading order: cover, adult (what you need, then the Grown-up check), comic1, instructions (build, Try it,
If it doesn't work, Logbook), comic2, map (mark the map, the science), last (everyday life, the activity).
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if os.path.join(ROOT, "tools") not in sys.path:
    sys.path.insert(0, os.path.join(ROOT, "tools"))
import ids as IDS  # noqa: E402

# The booklets that passed before 2026-12-01. This list is closed: no later episode is ever added to it.
PAGES_12_IDS = ("MS-1", "MC-1", "MC-2", "MA-1", "MC-3", "MA-2", "FL-1", "FL-2", "FL-3")

PLANS = {
    12: {"cover": (1,), "adult": (2,), "comic1": (3, 4, 5), "instructions": (6, 7, 8), "comic2": (9, 10),
         "map": (11,), "last": (12,)},
    14: {"cover": (1,), "adult": (2, 3), "comic1": (4, 5, 6), "instructions": (7, 8, 9, 10), "comic2": (11, 12),
         "map": (13,), "last": (14,)},
    16: {"cover": (1,), "adult": (2, 3), "comic1": (4, 5, 6), "instructions": (7, 8, 9, 10, 11, 12), "comic2": (13, 14),
         "map": (15,), "last": (16,)},
}
DEFAULT_PAGES = 14          # a new episode before tools/page_ladder.py has decided
PAGE_POINTS = {12: 0, 14: 1, 16: 2}   # the penalty of a longer booklet (HUMAN_DIRECTIVES 25)


def page_count(item):
    """12 for the nine passed booklets; else the decision in experiments/<id>/pages.json (12, 14 or 16); else 14."""
    if item in PAGES_12_IDS:
        return 12
    try:
        import json
        n = int(json.load(open(os.path.join(ROOT, "experiments", item, "pages.json"), encoding="utf-8"))["pages"])
        return n if n in PLANS else DEFAULT_PAGES
    except (OSError, ValueError, KeyError, TypeError):
        return DEFAULT_PAGES


def legacy(item):
    """True for the nine booklets passed before 2026-12-01: they keep their page plan and the rules they passed under.
    A later episode that the page ladder puts at 12 pages is NOT legacy: every later rule applies to it."""
    return item in PAGES_12_IDS


def plan(item):
    return PLANS[page_count(item)]


def pages(item, role):
    """the page numbers of a role, e.g. pages('FL-4', 'adult') == (2, 3)"""
    return plan(item)[role]


def first(item, role):
    return pages(item, role)[0]


def last(item, role):
    return pages(item, role)[-1]


def role_of(item, page):
    return next((r for r, ps in plan(item).items() if page in ps), None)


def label(item, role):
    """'page 2' or 'pages 2-3', for messages"""
    ps = pages(item, role)
    return f"page {ps[0]}" if len(ps) == 1 else f"pages {ps[0]}-{ps[-1]}"


def reveal_page(item):
    """the first page that may show the answer: the first page of comic part 2 (12 pages: 9; 14 pages: 11)"""
    return first(item, "comic2")


def resolution_page(item):
    """the page where the story uses the result: the last page of comic part 2 (12 pages: 10; 14 pages: 12)"""
    return last(item, "comic2")


def name_by_page(item):
    """every drawn character is named by panel 8, the end of the second comic page (12 pages: 4; 14 pages: 5)"""
    return pages(item, "comic1")[1]


def item_from_path(path):
    """The episode id a path belongs to, or None: the file name, then an id inside the file name (FL-2-new.pdf), then
    the nearest folder. A file name with two different ids belongs to no episode. The path, never the page count."""
    path = os.path.abspath(path)
    stem = os.path.splitext(os.path.basename(path))[0]
    for name in [stem] + os.path.dirname(path).split(os.sep)[::-1]:
        if IDS.is_id(name):
            return name
        if name is stem:
            found = {i for i in IDS.find_all(stem) if IDS.is_id(i)}
            if len(found) > 1:
                return None
            if found:
                return found.pop()
    return None


def rubric_page_map(item):
    """A neutral note for a judge's brief: where the rubrics' 12-page numbers are found in this booklet ('' for a
    12-page booklet). It changes no criterion, threshold or score."""
    if page_count(item) == 12:
        return ""
    new, rows = plan(item), []
    for role, old in PLANS[12].items():
        if new[role] != old:
            span = lambda t: f"page {t[0]}" if len(t) == 1 else f"pages {t[0]}-{t[-1]}"
            rows.append(f"{span(old)} in the rubric means {span(new[role])} here")
    rows.append(f"\"by page {PLANS[12]['comic1'][1]}\" for the names means by panel 8, page {name_by_page(item)} here")
    return (f"Page map (the rubrics were written for 12-page booklets; this one has {page_count(item)} pages): "
            + "; ".join(rows) + ". Only the page numbers differ: every criterion, anchor and score is unchanged.")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    msg = IDS.explain(argv[0])
    if msg:
        print(msg)
        return 1
    print(f"{argv[0]}: {page_count(argv[0])} pages")
    for role, ps in plan(argv[0]).items():
        print(f"  {role:<13}{'-'.join(map(str, (ps[0], ps[-1]) if len(ps) > 1 else ps))}")
    print(f"  answer shown from page {reveal_page(argv[0])}; result used on page {resolution_page(argv[0])}; "
          f"names spoken by page {name_by_page(argv[0])}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
