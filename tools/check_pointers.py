#!/usr/bin/env python3
"""No back and forth (HUMAN_DIRECTIVES 24): a booklet is read once, from its first page to its last, and no text sends
the reader back to an earlier page. Finds every pointer to an earlier page. 14- and 16-page booklets (the page count comes from tools/booklet_format.py); the nine 12-page
booklets passed before the rule and are not checked. Called by tools/precheck.py (group flow).

  P=.venv/bin/python; $P tools/check_pointers.py <id>                     story.md, its pictures and dist/pdf-a4/<id>.pdf
  $P tools/check_pointers.py <id> --pdf FILE | --story FILE [...]         only these files
  $P tools/check_pointers.py --text N "see page 2"                        one text, as printed on page N
  $P tools/check_pointers.py --selftest
Exit 1 when a backward pointer is found.

Found: "page 2", "p. 2", "pages 2 and 3", "pages 2-4", "page two" when any of those pages is earlier than the page
the words are printed on; "the previous page", "the page before", "turn back a page", "back on page"; and, after the
adult pages, "see / check / look at / go back to ... the Grown-up check / What you need / Who's who".
Not found: the same page or a later page, the printed page number, a number that does not point at a page ("a 12-page
book", "2 pages", "turn the page. 2. Peel the tape", "page 1 of 2", "3 p.m."). On an adult page, "Essential: pages
1-13" is a plan of the session, not a pointer back, if its range reaches the current page or later.
If a line needs something from an earlier page, repeat it there. Never drop a safety line to lose its pointer."""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import booklet_format as BF  # noqa: E402

WORDS = {w: n for n, w in enumerate("one two three four five six seven eight nine ten eleven twelve thirteen fourteen".split(), 1)}
NUM = r"(?:\d{1,2}(?!\d|[.,]\d)|(?:%s)\b)" % "|".join(sorted(WORDS, key=len, reverse=True))
DASH = r"\s*(?:-|–|—|\bto\b|\bthrough\b)\s*"
ITEM = rf"{NUM}(?:{DASH}{NUM})?"
POINTER = re.compile(rf"(?i)(?<![\w-])(?P<word>pages|page|pgs?\.?|pp\.?|p\.|(?-i:p)(?=\d))(?P<gap>\s*)(?P<nums>{ITEM}(?:\s*(?:,\s*(?:and|or)\b|,|\band\b|\bor\b|&|/)\s*{ITEM})*)")
PLAIN = re.compile(r"(?i)\b(?:previous|earlier|preceding) pages?\b|\bpages? before this\b|\bthe pages? (?:before(?!\s+\w)|you (?:just )?read\b)"
                   r"|\b(?:turn|flip|page|leaf) back\b(?! (?:over|on its|onto))[^.!?]{0,20}\bpages?\b|\bback (?:on|to|at) (?:the )?pages?\b|\bpages? back\b")
SECTION = re.compile(r"(?i)\b(?:see|check|read|re-?read|look (?:again )?(?:at|in)|(?:go|look|turn) back (?:to|at|in)|find (?:it )?(?:in|under))\b"
                     r"[^.!?:;]{0,30}\b(?:grown-up check\b(?! box below)|what you need\b(?= (?:list|page|box)|[.,;)!?\"”]|$)|who['’]s who)")
ARTICLE = re.compile(r"(?i)\b(?:the|this|that|next|last|each|every|a|one|whole|same|new)\s+$")


def _n(s):
    return WORDS.get(s.lower()) or int(s)


def _numbers(nums, plural):
    """(start, end) of each item of the list. After a singular 'page 8, 2 coins' only the first item is a page."""
    out, last = [], 0
    for k, m in enumerate(re.finditer(rf"(?i)(?P<sep>^|\s*(?:,\s*(?:and|or)\b|,|\band\b|\bor\b|&|/)\s*)(?P<a>{NUM})(?:{DASH}(?P<b>{NUM}))?", nums)):
        a = _n(m.group("a"))
        if k and not plural:
            break
        if k and m.group("sep").strip() == "," and a <= last:      # "pages 9 and 10, 2 coins"
            break
        last = _n(m.group("b")) if m.group("b") else a
        out.append((a, last))
    return out


def find(text, page, adult=(), total=14):
    """Backward pointers in one block of text printed on `page`: [the words found]."""
    out = []
    for m in POINTER.finditer(text):
        before, after = text[:m.start()], text[m.end():]
        word = m.group("word").lower()
        if re.match(r"(?i)\s+of\s+(?:\d|(?:your|my|the|a)\s+(?:own\s+)?(?:note|sketch|exercise|scrap)?book\b(?!let))", after):
            continue                                               # "page 1 of 2", "page 1 of your notebook"
        if re.search(r"\n", m.group("gap")) and ARTICLE.search(before) and re.match(r"[.)]\s", after):
            continue                                               # "... turn the page" + the next line's "2. Peel"
        if word in ("p.", "pp", "pp.", "pg", "pg.") and re.search(r"(?i)\d\s*$", before):
            continue                                               # "3 p. 2 ..." is not a pointer
        items = _numbers(m.group("nums"), word in ("pages", "pp", "pp.", "pgs", "pgs."))
        if page in adult and re.search(r"(?i)\bessential\b[^.!?]{0,25}$", before):
            items = [(a, b) for a, b in items if not a < page <= b]
        if any(a < page and a <= total for a, b in items):
            out.append(re.sub(r"\s+", " ", (before[-25:] + m.group(0)).strip()))
    flat = re.sub(r"\s+", " ", text)
    out += [m.group(0) for m in PLAIN.finditer(flat)]
    if not adult or page > max(adult):
        out += [m.group(0) for m in SECTION.finditer(flat)]
    return out


def _report(hits, where, page):
    return [f"{where} p{page}: sends the reader back: \"{h}\" (no back and forth: repeat what is needed on this page)" for h in hits]


def check_pdf(item, path):
    """Each text block of the printed page is read on its own, so words of two blocks never join into a pointer."""
    import pymupdf
    adult, total, out = BF.pages(item, "adult"), BF.page_count(item), []
    for i, pg in enumerate(pymupdf.open(path), 1):
        foot = pg.rect.height - 16 * 72 / 25.4
        for b in pg.get_text("blocks"):
            if b[6] == 0 and not (b[4].strip() == str(i) and b[1] > foot):
                out += _report(find(b[4], i, adult, total), os.path.basename(path), i)
    return list(dict.fromkeys(out))


def check_story(item, path):
    """story.md, one paragraph at a time, with the words drawn in its pictures (a pointer split by the PDF's column or
    page layout is still found here)."""
    body = re.sub(r"^---\n.*?\n---\n", "", open(path, encoding="utf-8").read(), count=1, flags=re.S)
    chunks = re.split(r"^\+\+\+[ \t]*page\b[^\n]*$", body, flags=re.M)
    adult, total, out = BF.pages(item, "adult"), BF.page_count(item), []
    for i, md in enumerate(chunks[1:], 1):
        md = re.sub(r"<!--.*?-->|<style\b.*?</style>", " ", md, flags=re.S)
        pics = re.findall(r"\(([^)\s]+\.svg)\)", md)
        texts = [(re.sub(r"!\[([^\]]*)\]\([^)]*\)(\{[^}]*\})?", r"\1", p), os.path.basename(path)) for p in re.split(r"\n\s*\n|\n(?=\s*(?:[-*]|\d+[.)])\s)|</p>|</li>|</td>|\|", md)]
        for pic in pics:
            f = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(path)), pic))
            if os.path.exists(f):
                svg = re.sub(r"<(title|desc|style)\b.*?</\1>", " ", open(f, encoding="utf-8").read(), flags=re.S)
                texts += [(t, os.path.basename(f)) for t in re.findall(r"<text\b[^>]*>(.*?)</text>", svg, flags=re.S)]
        for t, where in texts:
            t = html.unescape(re.sub(r"[*_`]", "", re.sub(r"<[^>]+>", " ", t)))
            out += _report(find(t, i, adult, total), where, i)
    return list(dict.fromkeys(out))


def check(item, story=None, pdf=None):
    if BF.legacy(item):
        return []
    out = check_story(item, story) if story and os.path.exists(story) else []
    return out + (check_pdf(item, pdf) if pdf and os.path.exists(pdf) else [])


BACK = [(8, "See page 2."), (9, "see page 5"), (8, "the list on\npage 3 again"), (3, "page 2"), (9, "(p. 7)"), (10, "pp. 7-8"), (9, "p7"),
        (13, "your guess on page six"), (9, "pages 11 and 3"), (9, "pages 3, 12"), (9, "pages 8 to 12"), (9, "a page 8 hint"),
        (9, "page 8, row 1"), (9, "Page 8."), (9, "Look at the previous page."), (8, "Turn back two pages."), (9, "back on page"),
        (8, "Check the Grown-up check first."), (8, "See “What you need”."), (4, "Essential: pages 2-13"), (9, "see page\n2. Then stop."),
        (9, "pages 7/8"), (12, "go to page 1"), (9, "as on the page before"), (14, "Do page 13 first")]
FINE = [(2, "Essential: up to page 13."), (2, "Essential: pages 4–13; optional: page 14."), (3, "Essential: pages 1-13."), (8, "Logbook: page 10."),
        (8, "Fix box on p. 9"), (8, "this is page 8"), (8, "8"), (9, "turn the page\n2. Peel the tape."), (9, "a 12-page book"), (9, "2 pages, 3 pens"),
        (9, "page 1 of 2"), (9, "page 1 of your notebook"), (9, "3 p.m. 2 cups"), (9, "pages 10 and 11, 2 coins"), (9, "page 10, 2 coins"),
        (9, "Step 2: push. Circle 7. 5 p. 2 ways"), (9, "Turn the tube back."), (2, "Guess (page 6): why?"), (3, "Grown-up check"), (3, "balcony (pages 5, 12)"),
        (8, "Check that you have what you need to build."), (9, "a page 10 hint, 3 times"), (9, "the 2 page corners"), (9, "Put part P7 in."), (9, "Finish the page before you test."), (9, "Read page 12 before page 13.")]


def selftest():
    bad = [(p, t, "missed") for p, t in BACK if not find(t, p, (2, 3))] + [(p, t, f"fired: {find(t, p, (2, 3))}") for p, t in FINE if find(t, p, (2, 3))]
    for b in bad:
        print("FAIL", b)
    print(f"{len(BACK) + len(FINE) - len(bad)} of {len(BACK) + len(FINE)} pointer tests passed")
    return 1 if bad else 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--selftest":
        return selftest()
    if argv[0] == "--text":
        hits = find(argv[2], int(argv[1]), BF.PLANS[14]["adult"])
        print("\n".join("FAIL " + h for h in hits) or "OK")
        return 1 if hits else 0
    item = argv[0]
    msg = BF.IDS.explain(item)
    if msg:
        sys.exit(msg)
    opt = {k: argv[argv.index(k) + 1] for k in ("--pdf", "--story") if k in argv}
    if BF.legacy(item):
        print(f"{item}: a 12-page booklet, passed before the rule: not checked")
        return 0
    story, pdf = (opt.get("--story"), opt.get("--pdf")) if opt else (
        os.path.join(ROOT, "content", item, "story.md"), os.path.join(ROOT, "dist", "pdf-a4", item + ".pdf"))
    missing = [f for f in (story, pdf) if f and not os.path.exists(f)]
    if missing and (opt or len(missing) == 2):
        sys.exit("not found: " + ", ".join(missing))
    out = check(item, story, pdf)
    for o in out:
        print("FAIL " + o)
    print(f"{item}: " + (f"{len(out)} pointers to an earlier page" if out else "OK, no pointer to an earlier page"))
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
