#!/usr/bin/env python3
"""Reading check for a booklet: measure every child-facing text block and write it into story.md.

  reading_check.py MC-1            measure, print a table, rewrite the `reading_check:` front-matter block
  reading_check.py MC-1 --dry-run  measure and print only
  options: [--json]

Sources (pure Python, nothing downloaded):
  * content/<id>/story.md, split at its `+++ page` markers (one per printed page);
  * the comic script content/<id>/illustrations/make_comic.py, read with `ast` (not run): every `say(p, who, text)`,
    `p.say(who, text)`, `p.caption(text)` and `p.fx(text)` call is assigned to the SVG written by the next
    `pg.save(F("<name>.svg"))`, and that SVG to the story page that shows it.

Blocks and bands:
  bubbles      comic bubbles + captions + sound words of one page, 6-8 read-aloud (story words; <= 8 per bubble)
  read-aloud   6-8 text read aloud to the child (Explorer's Question, Guess first!, steps, map, Why it works ...)
  reading      9-12 prose the child reads alone (any segment after an "Ages 9-12:" / "9-12:" marker, the Logbook)
  try-this-too the `.tbubble` bubbles; everyday tiles the `.tile`s; grown-up the `::: grown-up` box (adult: report only)
  gu-reads     instructions tagged GROWN-UP READS (Build steps, Try it, the fix box): reported, not held to the 6-8 caps
  Inside a block, the markers "Ages 6-8:", "6-8:", "Ages 9-12:", "9-12:" and "Everyone:" switch the band of the text
  that follows. Tables, pictures, <style> and HTML tags are not prose and are skipped.

Measures per block: words, sentences, longest sentence (words), Flesch-Kincaid grade
(0.39 * words/sentence + 11.8 * syllables/word - 15.59; syllables = vowel groups, silent final e dropped, numbers 2),
plus a one-line note (who reads it, what they do) taken from the story's `reading_blocks:` when it names the block.

Flags (exit 1 when any): 6-8 sentence > 12 words; 9-12 sentence > 18 words; a 6-8 block > 60 words; 6-8 story
words on one page > 60 (bubbles, captions, sound words, Explorer's Question, Why it works: BUILDER_BRIEF §8
lesson 23; the GROWN-UP READS map steps are held to the 60-word block cap instead);
with front matter `reading_scope: all-read-aloud` (fx1-17, judge E r17) the 6-8 page total sums every 6-8 block on the
page that is not tagged <span class="reader">grown-up reads</span> (tiles, page text, Guess first! ...), not only the story kinds; 9-12 prose on one page > 160 words; a bubble > 8 words;
FK > 3 (6-8 blocks of >= 20 words) or > 7 (9-12 blocks of >= 40 words; shorter blocks are too short for FK).

Plain-English phrase flags (HUMAN_DIRECTIVES 12; also exit 1): in every child-facing block (bubbles, captions, sound
words and all story.md blocks except the adult-only Grown-up check and the What-you-need notes):
  * back-references: "adventure <number>" (digits or one..twelve), "like in adventure", "like last time",
    "remember adventure", "in the last adventure" -> restate the idea in one plain sentence instead;
  * idioms that a non-native reader or a translation would miss: the IDIOMS list below (simple regexes, case-
    insensitive; literal uses such as "over the top of the pulley" are not listed; extend it when a judge finds a new
    one). A needed line, e.g. a reused part "(the knob you printed for adventure 2)", is exempted with
    `<!-- plain-ok -->` at the end of that story.md line (not possible in comic bubbles: rephrase those).
"""
import argparse
import ast
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
LIM = {"6-8": {"sentence": 12, "page": 60, "fk": 3.0, "fk_min_words": 20},
       "9-12": {"sentence": 18, "page": 160, "fk": 7.0, "fk_min_words": 40}}
BUBBLE_MAX = 8
STORY_KINDS = ("bubbles", "question", "science", "text")
NUM = r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
BACKREF = [r"\badventures?\s+" + NUM + r"\b", r"\blike in (?:the )?(?:last |first )?adventure", r"\blike last time\b",
           r"\bremember (?:the )?adventure", r"\bin the (?:last|previous|other) adventure", r"\bepisode\s+" + NUM + r"\b",
           r"\bEXP-\d{3}\b"]   # an old id (before 2026-11-26)
# Changed by hand in the id rename (2026-11-26): an experiment id in child text is a back-reference too. Ids come from
# tools/ids.py (Core MC-1, Optional MC+1), matched case-sensitively; the booklet's own id (its cover line, its print
# path) is not a back-reference. OWN is set in main().
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ids as IDS
OWN = set()
IDIOMS = [r"rub (?:it |this |that |\w+ )?out", r"jump(?:s|ing)? about", r"(?:gear|teeth|tooth)s? bites?", r"bites? (?:a|the) (?:small|big|other)",  # judges R r13 (HUMAN_DIRECTIVES 12)
          r"piece of cake", r"easy[- ]peasy", r"in a nutshell", r"break a leg", r"hit the nail", r"spill the beans",
          r"on the same page", r"under the weather", r"over the moon", r"hold your horses", r"in no time",
          r"cost an arm", r"let the cat out", r"raining cats", r"once in a blue moon", r"the ball is in",
          r"beats me", r"bob'?s your uncle", r"jump the gun", r"break the ice", r"give it a whirl", r"call it a day",
          r"back to square one", r"back to the drawing board", r"no-brainer", r"a long shot", r"by the skin of",
          r"cut corners", r"get the hang of", r"hang in there", r"keep (?:an|your) eyes? (?:on|peeled)", r"knock it out",
          r"(?:the )?bee'?s knees", r"rule of thumb", r"sit tight", r"smart cookie", r"tough cookie", r"up to speed",
          r"you bet", r"wrap (?:it|this) up", r"in the bag", r"eagle eyes?", r"all ears",
          r"cool as a cucumber", r"butterflies in", r"head over heels", r"time flies", r"on cloud nine",
          r"a (?:real )?game[- ]changer", r"mind[- ]blown", r"nailed it", r"spot on", r"go bananas", r"quick as a flash",
          r"the penny drop", r"see eye to eye", r"in hot water", r"steal the show"]
PHRASE_EXEMPT_BANDS = ()  # HUMAN_DIRECTIVES 12: the Grown-up check is not exempt either — judges E flagged bare "adventure N" links there (round 13)


def phrase_flags(text):
    """[(kind, phrase)] for back-references and idioms in one block of cleaned text"""
    out = []
    for rx in BACKREF:
        out += [("back-reference", m.group(0)) for m in re.finditer(rx, text, re.I)]
    out += [("back-reference", m.group(0)) for m in re.finditer(r"(?<![A-Za-z0-9])" + IDS.pattern() + r"(?![0-9])", text)
            if m.group(0) not in OWN]
    for rx in IDIOMS:
        out += [("idiom", m.group(0)) for m in re.finditer(r"(?<![A-Za-z])" + rx + r"(?![A-Za-z])", text, re.I)]
    return out   # 6-8 story words counted per page (map steps: own block cap)

DEFAULT_NOTES = {
    "bubbles": "6-8: a grown-up reads the bubbles and captions aloud while the child follows the pictures; 9-12 read alone",
    "question": "6-8: read aloud, the child answers with a guess; 9-12 alone",
    "predict": "grown-up reads the 6-8 part; the child points at a picture / holds up fingers; 9-12 writes a sentence",
    "build": "grown-up reads each step aloud; the child follows the picture and does it",
    "try": "grown-up reads each step aloud; the child turns, counts and compares with the guess",
    "fix": "grown-up and child read it together when something goes wrong",
    "logbook": "9-12 reads alone and fills in the table and the CER lines",
    "mapmark": "grown-up reads aloud; the child draws the mark on the big map",
    "science": "6-8: read aloud (two sentences) with the pictures; 9-12 alone",
    "try-this-too": "grown-up reads to 6-8, who makes the choice; 9-12 reads alone and tests",
    "life": "grown-up reads the tiles to 6-8 and they talk about them; 9-12 reads alone",
    "grownup": "adult helper only (not measured against the child limits)",
    "text": "page text",
    "bom": "grown-up reads the parts and home-kit notes; the child points at the pictures",
}
BAND_MARK = re.compile(r"(?:\*\*)?(?:Ages\s+)?(6[–-]8|9[–-]12|Everyone)(?:\*\*)?\s*:(?:\*\*)?")


# ------------------------------------------------------------------ text measures
PB = "\u2029"     # paragraph / block break: always ends a sentence


def clean(md):
    md = re.sub(r"<style>.*?</style>", " ", md, flags=re.S)
    md = re.sub(r"</(div|p|li)>|\n\s*\n|^\s*(?:-|\d+\.)\s+", PB, md, flags=re.M)
    md = re.sub(r'<span class="reader">.*?</span>', " ", md)
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?", " ", md)
    md = re.sub(r"<[^>]+>", " ", md)
    md = re.sub(r"^\s*\|.*\|\s*$", " ", md, flags=re.M)          # tables are not prose
    md = re.sub(r"`[^`]*`", " ", md)
    md = md.replace("**", "").replace("&nbsp;", " ")
    md = re.sub(r"(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)", "", md)
    md = re.sub(r"^\s*(#+|-|\d+\.)\s+", "", md, flags=re.M)
    md = re.sub(r"[ \t\r\n\f\v]+", " ", md)
    md = re.sub(r"\s*\u2029[\s\u2029]*", PB, md)
    return md.strip(" " + PB)


def words(s):
    return re.findall(r"[A-Za-z0-9À-ÿ½⅔¼¾]+(?:['’][A-Za-z]+)?", s)


def sentences(s):
    parts = re.split(r"(?<=[.!?…])[\"”’)]*\s+(?=[\"“(]?[A-Z0-9(])|\u2029", s)
    return [p for p in (x.strip() for x in parts) if words(p)]


def syllables(w):
    if re.fullmatch(r"[0-9½⅔¼¾]+", w):
        return 2
    w = w.lower()
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(1, n)


def measure(text):
    ss = sentences(text)
    ws = words(text.replace(PB, " "))
    nw, ns = len(ws), max(1, len(ss))
    syl = sum(syllables(w) for w in ws)
    fk = 0.39 * nw / ns + 11.8 * syl / max(1, nw) - 15.59 if nw else 0.0
    lens = [(len(words(s)), s) for s in ss]
    return {"words": nw, "sentences": len(ss), "max_sentence": max((l for l, _ in lens), default=0),
            "fk": round(fk, 1), "_sent": lens}


# LESSONS 76 (build run 7 retrospective): a line addressed to the child is held to the 6-8 sentence cap whatever box
# it sits in. Child-addressed: a sentence that starts "Child:", "Kids:", "Say:", "Ask:", "Tell the child:", "Ask the
# child:" (any box), a quoted line after such a cue, and, in a GROWN-UP READS block (band gu-reads, read aloud while
# the child does it), a "you"/"your" sentence that does not speak about the grown-up. Adult boxes otherwise address
# the grown-up. Episodes passed before build run 7 (tools/ids.py PASSED_BEFORE_R7) get these as NOTE lines only.
ADULT_WORDS = re.compile(r"\b(grown-?ups?|adults?|helpers?|parents?|your child|the child)\b", re.I)
YOU = re.compile(r"\byou(r|rs|'ll|'re|'ve)?\b", re.I)
CUE = re.compile(r"^\s*(child|children|kids?|say|ask|tell (?:the|your) child|ask (?:the|your) child|to the child)\s*:\s*(.*)$", re.I | re.S)
QUOTED = re.compile(r"[\"“]([^\"”]{3,})[\"”]")


def child_addressed(text, band):
    out = []
    for s in sentences(text):
        m = CUE.match(s)
        if m:
            q = QUOTED.findall(m.group(2))
            out += q if q else [m.group(2)]
        elif band == "gu-reads" and YOU.search(s) and not ADULT_WORDS.search(s):
            out.append(s)
    return [x for x in out if words(x)]


# ------------------------------------------------------------------ story.md
def split_pages(body):
    chunks = re.split(r"^\+\+\+ page\s*(\S*).*$", body, flags=re.M)
    pages = []
    for i in range(1, len(chunks), 2):
        pages.append((chunks[i], chunks[i + 1]))
    return pages


def div_blocks(text, cls):
    """[(inner, start, end)] of <div class="cls" ...> ... matching </div>"""
    out = []
    for m in re.finditer(r'<div class="%s\b[^"]*"[^>]*>' % re.escape(cls), text):
        depth, i = 1, m.end()
        for t in re.finditer(r"<div\b|</div>", text[m.end():]):
            depth += 1 if t.group().startswith("<div") else -1
            if depth == 0:
                out.append((text[m.end():m.end() + t.start()], m.start(), m.end() + t.end()))
                break
    return out


def fenced(text):
    """[(kind, title, inner, start, end)] for ::: kind title ... ::: boxes"""
    out = []
    for m in re.finditer(r"^::: *(\S+)([^\n]*)\n(.*?)^:::\s*$", text, flags=re.M | re.S):
        out.append((m.group(1), m.group(2).strip(), m.group(3), m.start(), m.end()))
    return out


def band_segments(text, default):
    """split cleaned text at band markers -> [(band, text)]"""
    segs, band, pos = [], default, 0
    if default == "adult":
        return [("adult", text)]
    for m in list(re.finditer(r"\((?:Ages\s+)?(6[–-]8|9[–-]12):\s*([^)]*)\)", text))[::-1]:   # "(9-12: add ...)"
        segs.append(("9-12" if m.group(1).startswith("9") else "6-8", m.group(2)))
        text = text[:m.start()] + text[m.end():]
    for m in BAND_MARK.finditer(text):
        if text[pos:m.start()].strip():
            segs.append((band, text[pos:m.start()]))
        tag = m.group(1)
        band = "9-12" if tag.startswith("9") else ("6-8" if tag.startswith("6") else default)
        pos = m.end()
    if text[pos:].strip():
        segs.append((band, text[pos:]))
    return segs


KIND_OF_BOX = {"question": "question", "predict": "predict", "fix": "fix", "stamp": "mapmark", "why": "science",
               "grown-up": "grownup"}
DEFAULT_BAND = {"question": "6-8", "predict": "6-8", "fix": "gu-reads", "mapmark": "6-8", "science": "6-8",
                "try-this-too": "6-8", "life": "6-8", "build": "gu-reads", "try": "gu-reads", "logbook": "9-12",
                "grownup": "adult", "bom": "adult", "text": "6-8"}
# gu-reads = instructions tagged GROWN-UP READS (steps, Try it, fix box): measured and reported, not held to the
# 6-8 story caps (BUILDER_BRIEF §8 lesson 23: the tag is for instructions the adult reads, never for story).
TITLE = {"question": "Explorer's Question", "predict": "Guess first!", "fix": "If it doesn't work", "mapmark": "Mark your map",
         "science": "Why it works", "try-this-too": "Try this too", "life": "Everyday life tiles", "build": "Build steps",
         "try": "Try it steps", "logbook": "Logbook", "grownup": "Grown-up check", "bom": "What you need notes", "text": "page text"}


GU_TAG = re.compile(r'<span class="reader">\s*grown-up reads\s*</span>', re.I)


def story_blocks(pages):
    blocks = []
    for pno, (cls, text) in enumerate(pages, 1):
        found = []          # (kind, raw, start, end)
        for kind, title, inner, s, e in fenced(text):
            found.append((KIND_OF_BOX.get(kind, kind), inner, s, e))
        for inner, s, e in div_blocks(text, "tbubble"):
            found.append(("try-this-too", inner, s, e))
        for inner, s, e in div_blocks(text, "tile"):
            found.append(("life", inner, s, e))
        for inner, s, e in div_blocks(text, "nine-twelve"):
            found.append(("logbook", inner, s, e))
        found = [f for f in found if not any(g is not f and g[2] <= f[2] and f[3] <= g[3] for g in found)]
        rest = text
        for _, _, s, e in sorted(found, key=lambda f: -f[2]):
            rest = rest[:s] + " " + rest[e:]
        rest = re.sub(r"^#+ .*$", " ", rest, flags=re.M)            # headings
        rest = re.sub(r'<div class="half-title">.*?</div>', " ", rest)
        rest = re.sub(r'<p class="(adv|credit)"[^>]*>.*?</p>', " ", rest)
        page_kind = {"bom": "bom"}.get(cls, "text")
        if re.search(r"^## Build", text, flags=re.M):
            page_kind = "build"
        elif re.search(r"^## Try it", text, flags=re.M):
            page_kind = "try"
        if clean(rest):
            found.append((page_kind, rest, 0, 0))
        # merge tiles / tbubbles per page into one block each, keep the order of appearance
        merged = {}
        for kind, raw, s, e in found:
            merged.setdefault(kind, []).append(raw)
        for kind, raws in merged.items():
            band0 = DEFAULT_BAND.get(kind, "6-8")
            segs = []
            for raw in raws:
                segs += band_segments(clean(raw), band0)
            by_band = {}
            for b, t in segs:
                by_band.setdefault(b, []).append(t)
            gu_tag = all(GU_TAG.search(r) for r in raws)   # every part of the block is tagged "grown-up reads"
            for b, ts in by_band.items():
                blocks.append({"page": pno, "kind": kind, "band": b, "text": PB.join(ts), "gu_tag": gu_tag})
    return blocks


# ------------------------------------------------------------------ comic script
def comic_texts(script):
    """{svg_name: [(kind, text)]} from the comic script, statically"""
    tree = ast.parse(open(script).read())
    calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else None)
            if name in ("say", "caption", "fx", "save"):
                calls.append((node.lineno, node.col_offset, name, node))
    calls.sort(key=lambda c: (c[0], c[1]))
    out, cur = {}, []
    for _, _, name, node in calls:
        consts = [a.value for a in node.args if isinstance(a, ast.Constant) and isinstance(a.value, str)]
        if name == "save":
            svg = None
            for sub in ast.walk(node):
                if isinstance(sub, ast.Constant) and isinstance(sub.value, str) and sub.value.endswith(".svg"):
                    svg = sub.value
            if svg:
                out.setdefault(svg, []).extend(cur)
            cur = []
            continue
        if name == "say":
            if len(consts) >= 2:
                cur.append(("bubble", consts[-1] if len(consts) == 2 else consts[1]))
        elif consts:
            cur.append(("caption" if name == "caption" else "sound", consts[0]))
    return out


# ------------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("exp")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    OWN.add(a.exp)
    story = os.path.join(ROOT, "content", a.exp, "story.md")
    src = open(story, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", src, flags=re.S)
    if not m:
        sys.exit("no front matter in " + story)
    fm_text, body = m.group(1), m.group(2)
    import yaml
    fm = yaml.safe_load(fm_text) or {}
    notes = dict(DEFAULT_NOTES)
    rb_alias = {"science": "science", "life": "life", "logbook": "logbook", "mapmark": "mapmark", "fix": "fix",
                "build": "build", "try": "try", "predict": "predict", "question": "question", "grownup": "grownup",
                "bubbles": "comic"}
    rb = {b.get("id"): b.get("reader", "") for b in fm.get("reading_blocks", []) or [] if isinstance(b, dict)}
    for k, rid in rb_alias.items():
        if rb.get(rid):
            notes[k] = rb[rid]
    pages = split_pages(body)
    pages_phr = split_pages(re.sub(r"^.*<!-- (?:plain|idiom)-ok -->.*$", " ", body, flags=re.M))
    blocks = story_blocks(pages)
    for b, bp in zip(blocks, story_blocks(pages_phr)):
        b["text_phr"] = bp["text"] if (bp["page"], bp["kind"], bp["band"]) == (b["page"], b["kind"], b["band"]) else b["text"]

    script = os.path.join(ROOT, "content", a.exp, "illustrations", "make_comic.py")
    bubble_flags = []
    if os.path.exists(script):
        for svg, items in comic_texts(script).items():
            pno = next((i for i, (_, t) in enumerate(pages, 1) if "illustrations/" + svg in t), None)
            if pno is None or not items:
                continue
            for k, t in items:
                if k == "bubble" and len(words(t)) > BUBBLE_MAX:
                    bubble_flags.append(f"p{pno} bubble over {BUBBLE_MAX} words: {t!r}")
            txt = PB.join(t for _, t in items)
            blocks.append({"page": pno, "kind": "bubbles", "band": "6-8", "text": txt, "svg": svg,
                           "n_bubbles": sum(1 for k, _ in items if k == "bubble")})

    flags = list(bubble_flags)
    all_ra = fm.get("reading_scope", "all-read-aloud") != "story-kinds"   # default ON; opt out only for a booklet not yet re-checked
    per_page = {}
    r7_notes = []
    for b in blocks:
        b.update(measure(b["text"]))
        lim = LIM.get(b["band"])
        b["flags"] = []
        if lim:
            for n, s in b["_sent"]:
                if n > lim["sentence"]:
                    b["flags"].append(f"sentence {n} words > {lim['sentence']}: {s[:70]!r}")
            if b["words"] >= lim["fk_min_words"] and b["fk"] > lim["fk"]:
                b["flags"].append(f"FK grade {b['fk']} > {lim['fk']:g}")
            if b["band"] == "6-8" and b["kind"] not in ("bubbles",) and b["words"] > lim["page"]:
                b["flags"].append(f"6-8 block {b['words']} words > {lim['page']} per page block")
            # fx1-17 (judge E r17): the 6-8 page total sums every 6-8 block read aloud to the child (story, tiles,
            # page text ...), not only the story kinds; blocks tagged "grown-up reads" are instructions (lesson 23)
            # opt-in per booklet (front matter `reading_scope: all-read-aloud`) so booklets checked under the
            # story-kinds rule are not re-flagged before their own re-check
            if b["band"] == "9-12" or b["kind"] in STORY_KINDS or (all_ra and b["band"] == "6-8" and not b.get("gu_tag")):
                key = (b["page"], b["band"])
                per_page[key] = per_page.get(key, 0) + b["words"]
        if b["band"] in ("gu-reads", "adult") and b["kind"] != "bom":
            cap = LIM["6-8"]["sentence"]
            for cs in child_addressed(b["text"], b["band"]):
                n = len(words(cs))
                if n > cap:
                    msg = f"child-addressed sentence in a {b['band']} block {n} words > {cap}: {cs[:70]!r} (LESSONS 76)"
                    if IDS.strict_r7(a.exp):
                        b["flags"].append(msg)
                    else:
                        r7_notes.append(f"p{b['page']} {b['kind']}: {msg}")
        if b["band"] not in PHRASE_EXEMPT_BANDS and b["kind"] != "bom":
            for k, ph in phrase_flags(b.get("text_phr", b["text"])):
                b["flags"].append(f"{k} {ph!r} (plain English: restate it in one sentence)" if k == "back-reference"
                                  else f"{k} {ph!r} (plain English: say what happens)")
        flags += [f"p{b['page']} {b['kind']} ({b['band']}): {f}" for f in b["flags"]]
    for (pno, band), n in sorted(per_page.items()):
        if n > LIM[band]["page"]:
            flags.append(f"p{pno} {band} {'story read-aloud' if band == '6-8' else 'prose'} words {n} > {LIM[band]['page']}")
    blocks.sort(key=lambda b: (b["page"], b["kind"] != "bubbles", b["band"]))

    # ------------------------------------------------ print
    print(f"{'pg':>2} {'block':<13} {"band":<8} {'words':>5} {'sent':>4} {'max':>3} {'FK':>5}  flags")
    for b in blocks:
        print(f"{b['page']:>2} {b['kind']:<13} {b["band"]:<8} {b['words']:>5} {b['sentences']:>4} {b['max_sentence']:>3} "
              f"{b['fk']:>5}  {'; '.join(b['flags'])}")
    print("page totals (6-8 " + ("read aloud: every 6-8 block not tagged grown-up reads" if all_ra else "story read-aloud: bubbles, captions, question, why") + "; 9-12 prose):",
          ", ".join(f"p{p} {bd} {n}" for (p, bd), n in sorted(per_page.items())))
    for n in r7_notes:
        print("NOTE " + n + " (passed before build run 7: not a flag)")
    print("FLAGS:" if flags else "OK: no flags", *(["\n  " + f for f in flags] if flags else []))
    if a.json:
        print(json.dumps([{k: v for k, v in b.items() if not k.startswith("_") and k != "text"} for b in blocks], indent=1))

    if not a.dry_run:
        q = fm.get("reading_check", {}) if isinstance(fm.get("reading_check"), dict) else {}
        qual = q.get("qualitative")
        y = ["reading_check:   # GENERATED by tools/reading_check.py " + a.exp + " (re-run after every text change; do not edit)",
             '  method: "pure-Python count of story.md (split at +++ page) and the bubbles/captions/sound words in '
             'illustrations/make_comic.py; FK = 0.39 w/s + 11.8 syl/w - 15.59 (vowel-group syllables)"',
             '  limits: "6-8 read-aloud: <= 12 words/sentence, <= 60 story words/page, FK <= 3, bubbles <= 8 words; '
             '9-12 reading: <= 18 words/sentence, <= 160 words/page, FK <= 7; FK only judged on blocks of >= 20 (6-8) / '
             '>= 40 (9-12) words"',
             f"  ok: {'true' if not flags else 'false'}",
             "  flags: " + (json.dumps(flags, ensure_ascii=False) if flags else "[]"),
             "  page_totals: {" + ", ".join(f'"p{p} {bd}": {n}' for (p, bd), n in sorted(per_page.items())) + "}",
             "  blocks:"]
        for b in blocks:
            title = TITLE.get(b["kind"], b["kind"]) if b["kind"] != "bubbles" else f"comic bubbles and captions ({b['svg']})"
            note = notes.get(b["kind"], "")
            d = {"page": b["page"], "block": title, "band": b["band"], "words": b["words"], "sentences": b["sentences"],
                 "max_sentence": b["max_sentence"], "fk": b["fk"], "note": note}
            if b["kind"] == "bubbles":
                d["bubbles"] = b["n_bubbles"]
            y.append("    - " + json.dumps(d, ensure_ascii=False))
        if qual:
            y.append("  qualitative: " + json.dumps(qual, ensure_ascii=False))
        new_block = "\n".join(y)
        lines = fm_text.split("\n")
        out, i, done = [], 0, False
        while i < len(lines):
            if lines[i].startswith("reading_check:"):
                i += 1
                while i < len(lines) and (lines[i].startswith(" ") or not lines[i].strip()):
                    i += 1
                out.append(new_block); done = True
                continue
            out.append(lines[i]); i += 1
        if not done:
            out.append(new_block)
        new_fm = "\n".join(out)
        yaml.safe_load(new_fm)              # must stay valid YAML for tools/render.py
        open(story, "w", encoding="utf-8").write("---\n" + new_fm + "\n---\n" + body)
        print("wrote reading_check block to", os.path.relpath(story, ROOT))
    sys.exit(1 if flags else 0)


if __name__ == "__main__":
    main()
