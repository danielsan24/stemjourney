#!/usr/bin/env python3
"""Deterministic pre-check of one built booklet, run before any judge (adopted from proposals/tools on 2026-11-20).

  precheck.py <ID> [--json] [--only group,group]

Reads experiments/<ID>/contract.json (optional: without it only the contract-free groups run),
experiments/<ID>/cad/{check_mesh,parts,oracle}.json, the CAD source, content/<ID>/story.md and illustrations,
content/<ID>/illustrations/figures.json, dist/pdf-a4/<ID>.pdf and dist/preview/<ID>/.
Prints one line per finding: FAIL / WARN / ok <group>: message.  Exit 1 if any FAIL.

Each group answers a class of judge failure seen in batch 1 (proposals/ANALYSIS.md):
  files     everything the judge tooling expects exists and is fresh (stale previews: MC-3 r9 B)
  pdf       the episode's page count (tools/booklet_format.py: 12 or 14), >= 11 pt (tools/check_pdf.py)  (R r10)
  flow      14-page episodes: no pointer to an earlier page (tools/check_pointers.py), the contract's reveal and
            resolution pages fit the 14-page plan, both adult pages are there (HUMAN_DIRECTIVES 24)
  (Below, "page 2" is page 2 of a 12-page booklet and pages 2 and 3, read together, of a 14-page one.)
  required  every contract.required_lines regex is on its page of the PDF (MS-1 r15 F, r18 N; MA-1 r5 R); page 2 has
            judge F's page-2 lines: under-3s (broken bits, storage out of reach), You do / The child does, spills
            when water is used, an explicit stop condition (retro R1: LESSONS 16, 19)
            episodes built after 2026-11-30 also: 'under 3' and 'out of reach' in the under-3s line, children away from
            the running printer, and every hazard a script scene shows (open water, height, heat, sharp tool) named
            on page 2 (LESSONS 37, 39, 40)
  leak      no answer token or answer picture before the reveal page      (MC-2 r17 E; C/G/N/D on 001/002/004/005)
  need      the resolution page uses the result; recall sentence present  (MC-2 r5/r10/r17 E; MC-3 r13 H)
            episodes built after the retrospective R2 (2026-11-30) also: the contract, the map circle and the trail
            use the station numbers of tools/ids.py, not the week (LESSONS 46)
  bom       names, counts, Needed / Nice rows agree across contract, CAD, booklet, notes (B x10, Q)
  fixbox    one troubleshooting row per failure row and per variant       (MC-2 r6 K)
  oracle    every number the adult is told to expect equals the model     (MC-2 r1 K; MC-3 r8 M)
  safety    small parts, inspection list, fixed sentences, no blades      (F x13)
  cadsrc    no Text(), no bare numbers on fit lines, caps not typed       (L r7; A r1/r2/r17)
  stale     old caps, old names, brand names, absolute paths              (A r9/r13; REPO L)
  reading   tools/reading_check.py with per-page totals for every block   (E r6/r10/r11/r17)
  figures   figures.json: parts drawn = parts in state, arrows on target, choice icons differ (Q x18, D)
  steps     one action per numbered step, no characters in step figures, no tightened lines, guesses checkable,
            mechanism not stated early, one word per idea, adult prep on page 2 (TRIAL-003 r1: D, R, E, G, K)
  a1mini    every part fits the whole A1 mini bed (cad_check) or the episode ships a separate version rebuilt with every fit
            kept (cad_check: a1mini_build + A1MINI_FITS; never scaled meshes); plate layouts in cad/out/a1mini/; the spec
            says "A1 mini: native fit" or "A1 mini: separate version, fits kept" (then the parts that differ); the
            booklet's printing note names the A1 mini plates (HUMAN_DIRECTIVES 15, 18)
  comic     (contract episodes) make_comic.py keeps TAIL_MAX <= 0.9; no text drawn into comic-*.svg art (not a bubble,
            caption or fx) under 12.8 pt at master scale, 10 pt at the bilingual scale 0.78 (retro R1: LESSONS 7, 30)
  premise   (retro R6) premise.md grams, print hours and session minutes equal spec front matter and oracle.json
  status    status.json flags agree with the files
  NOTE lines (retro R6 checks on episodes up to run 6; run 7 retrospective checks, LESSONS 76 77 78, on the episodes
            passed before 2026-12-10, tools/ids.py PASSED_BEFORE_R7) are printed but not counted
  card      Optional episodes in the card format (tools/booklet_format.py is_card, design/CARD_TEMPLATE.md): `format: card`, the
            cover line, question, hours and grams equal release/slicer.json, no comic, character or map text, nothing said
            to be printed or tested. A card skips the groups need, comic and free, and has no premise.md; its parts and home
            items are read on page 1 with the Grown-up check, its help box on the result page.
  need/steps (run 7) cover 'Adventure N' = station number, cover place = arc place, story week = stations.yaml week;
            the page-2 Plan never counts Try this too as essential
"""
import ast, glob, hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import booklet_format as BF  # noqa: E402  (the page plan of each episode)
OUT = []


def say(level, group, msg):
    OUT.append((level, group, msg))


def load(path):
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception:
        return None


def pdf_pages(pdf):
    import warnings
    warnings.simplefilter("ignore")
    import fitz
    return [re.sub(r"\s+", " ", p.get_text()) for p in fitz.open(pdf)]


def adult_text(pdf, adult):
    """The adult pages as one text. With two pages the printed page numbers are left out, so a sentence that runs on
    from page 2 to page 3 is read whole."""
    import warnings
    warnings.simplefilter("ignore")
    import fitz
    out, doc = [], fitz.open(pdf)
    for n in adult:
        if n <= len(doc):
            p = doc[n - 1]
            foot = p.rect.height - 16 * 72 / 25.4
            out += [w[4] for w in p.get_text("words") if not (w[4] == str(n) and w[1] > foot)]
    return " ".join(out)


def story_pages(story):
    src = open(story, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", src, flags=re.S)
    fm, body = (m.group(1), m.group(2)) if m else ("", src)
    parts = re.split(r"^\+\+\+ page[^\n]*\n", body, flags=re.M)
    return fm, parts[1:] if len(parts) > 1 else [body]


def strip_adult(md):
    """child-facing text of a story.md page: drop the Grown-up check block, HTML comments and image syntax"""
    md = re.sub(r"^::: grown-up.*?^:::\s*$", " ", md, flags=re.S | re.M)
    md = re.sub(r"<!--.*?-->", " ", md, flags=re.S)
    return md


def svg_text(path):
    try:
        s = open(path, encoding="utf-8").read()
    except Exception:
        return ""
    t = " ".join(re.findall(r"<(?:title|desc|text|tspan)[^>]*>([^<]*)<", s))
    return re.sub(r"\s+", " ", t)


def _station_no(item):
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools")); import ids
        return (ids.info(item) or {}).get("station", "")
    except Exception:
        return ""


def _IDS_station(item):
    """the station a card is an extra of"""
    import ids
    return ids.station_no(ids.branches_from(item))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 0
    item = args[0]
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    E, C = os.path.join(ROOT, "experiments", item), os.path.join(ROOT, "content", item)
    pdf = os.path.join(ROOT, "dist", "pdf-a4", item + ".pdf")
    prev = os.path.join(ROOT, "dist", "preview", item)
    story = os.path.join(C, "story.md")
    if not os.path.exists(story):   # 2026-12-04 (run 5): without story.md the text groups check nothing; never print a bare PASS
        say("FAIL", "story", f"content/{item}/story.md does not exist: the text groups (required, safety, reading, steps, flow, need, leak) were not checked")
    K = load(os.path.join(E, "contract.json")) or {}
    mesh = load(os.path.join(E, "cad", "check_mesh.json")) or {}
    parts_json = load(os.path.join(E, "cad", "parts.json"))
    if isinstance(parts_json, dict):   # 2026-11-27: some CAD stages write {"parts": [...], "variants": [...]} (crash fix)
        parts_json = list(parts_json.get("parts", [])) + [dict(v, variant=True) for v in parts_json.get("variants", []) if isinstance(v, dict)]
    oracle = load(os.path.join(E, "cad", "oracle.json")) or {}
    figs = load(os.path.join(C, "illustrations", "figures.json"))
    py = sys.executable
    NPAGES, ADULT, INSTR = BF.page_count(item), BF.pages(item, "adult"), BF.pages(item, "instructions")
    CARD = BF.is_card(item)
    MAP, REVEAL = (0 if CARD else BF.first(item, "map")), BF.reveal_page(item)
    HELP = INSTR + (BF.pages(item, "result") if CARD else ())     # where the "If it doesn't work" rows are read
    APAGE = BF.label(item, "adult")        # "page 2" or "pages 2-3"
    ON_ADULT = "on " + APAGE
    # retro R1 checks (2026-11-27) run on contract episodes from batch 2 on; batch 1 keeps its passed baseline
    # (scratch/expansion_baseline/after_toolfix3/); MS-1 has a contract but was judged before these lessons
    try:
        R1 = bool(K) and int((load(os.path.join(E, "status.json")) or {}).get("batch", 99)) >= 2
    except (TypeError, ValueError):
        R1 = bool(K)

    # retrospective of 2026-11-30 (LESSONS 37, 39, 40): episodes built after it. The four passed before it keep their
    # baseline (scratch/proc_baseline/); their gaps against these checks are listed in release/GAPS.md
    R2 = R1 and item not in ("MA-2", "FL-1", "FL-2", "FL-3")

    # retro R6 (2026-12-05, LESSONS 75, 79): new checks FAIL only for episodes after run 6; earlier ones get NOTE lines
    # (printed, not counted), so their precheck result does not change (scratch/ALL/retro-r6/)
    R6 = "NOTE" if item in ("MS-1", "MC-1", "MC-2", "MA-1", "MC-3", "MA-2", "FL-1", "FL-2", "FL-3",
                            "FL-4", "OP-1", "OP-2", "FL-5") else "FAIL"

    def on(g):
        return only is None or g in only

    # ---------------------------------------------------------------- files
    if on("files"):
        need = [os.path.join(E, "spec.md"), os.path.join(E, "status.json"), os.path.join(E, "cad", "print_notes.md"),
                os.path.join(E, "cad", "check_mesh.json"), os.path.join(C, "premise.md"), story, pdf]
        for f in need:
            if CARD and f.endswith("premise.md"):
                continue
            if not os.path.exists(f) or os.path.getsize(f) == 0:
                say("FAIL", "files", "missing or empty: " + os.path.relpath(f, ROOT))
        if not K:
            say("WARN", "files", "no contract.json: contract groups (required, leak, need, bom, fixbox, oracle) are skipped")
        pngs = sorted(glob.glob(os.path.join(prev, "page-*.png")))
        if os.path.exists(pdf):
            if len(pngs) != NPAGES:
                say("FAIL", "files", f"{len(pngs)} preview PNGs in dist/preview/{item} (want {NPAGES}; delete stale pages)")
            old = [os.path.basename(p) for p in pngs if os.path.getmtime(p) < os.path.getmtime(pdf) - 1]
            if old:
                say("FAIL", "files", "previews older than the PDF (judges may read either): " + ", ".join(old))
        for stl in glob.glob(os.path.join(E, "cad", "out", "*.stl")):
            stem = os.path.splitext(stl)[0]
            if not os.path.exists(stem + ".3mf"):
                say("FAIL", "files", "no .3mf beside " + os.path.basename(stl))
            src = glob.glob(os.path.join(E, "cad", "*.py"))
            if src and os.path.getmtime(stl) < max(map(os.path.getmtime, src)) - 1:
                say("WARN", "files", os.path.basename(stl) + " is older than the CAD source: re-export")

    pages = pdf_pages(pdf) if os.path.exists(pdf) else []
    if not pages or len(ADULT) == 1:
        atext = pages[1] if len(pages) > 1 else ""
    else:
        atext = adult_text(pdf, ADULT)

    def on_pages(cand):
        """the text of these pages; on a 14-page booklet an adult page always brings the other adult page with it"""
        if len(ADULT) == 1 or not set(cand) & set(ADULT):
            return " ".join(pages[i - 1] for i in cand if 0 < i <= len(pages))
        return " ".join([atext] + [pages[i - 1] for i in cand if i not in ADULT and 0 < i <= len(pages)])

    fm, spages = story_pages(story) if os.path.exists(story) else ("", [])

    # ---------------------------------------------------------------- pdf
    if on("pdf") and pages:
        r = subprocess.run([py, os.path.join(ROOT, "tools", "check_pdf.py"), pdf, "--size", "210x297", "--id", item], capture_output=True, text=True)
        if r.returncode:
            say("FAIL", "pdf", "check_pdf: " + (r.stderr.strip() or r.stdout.strip())[:400])
        if len(pages) != NPAGES:
            say("FAIL", "pdf", f"{len(pages)} pages")

    # ---------------------------------------------------------------- flow (14-page episodes, HUMAN_DIRECTIVES 24)
    if on("flow") and not BF.legacy(item):
        import check_pointers
        for msg in check_pointers.check(item, story, pdf):
            say("FAIL", "flow", msg)
        if K.get("answer") and int(K["answer"].get("reveal_page", REVEAL)) != REVEAL:
            say("FAIL", "flow", f"contract.answer.reveal_page is {K['answer']['reveal_page']}; in a {NPAGES}-page booklet it is {REVEAL}")
        if K.get("story_need") and int(K["story_need"].get("resolution_page", BF.resolution_page(item))) not in BF.pages(item, "comic2"):
            say("FAIL", "flow", f"contract.story_need.resolution_page is {K['story_need']['resolution_page']}; comic part 2 is {BF.label(item, 'comic2')}")
        if spages and len(spages) != NPAGES:
            say("FAIL", "flow", f"story.md has {len(spages)} '+++ page' markers (want {NPAGES})")
        for n in ADULT:
            if len(spages) >= n and not re.search(r"^::: *grown-up\b", spages[n - 1], flags=re.M):
                say("FAIL", "flow", f"p{n} of story.md has no '::: grown-up' box: the Grown-up check runs on over {APAGE}")

    # ---------------------------------------------------------------- required lines (page budget guard)
    if on("required") and pages and K:
        for rl in K.get("required_lines", []):
            p = rl.get("page")
            cand = [p] if isinstance(p, int) else (p or list(range(1, len(pages) + 1)))
            txt = on_pages(cand)
            if not re.search(rl["regex"], txt):
                say("FAIL", "required", f"required line '{rl['id']}' is not on page {p} ({rl.get('why', '')}); never cut it for space: trim optional blocks")
        plan = K.get("page_plan", {})
        if not plan and not CARD:
            say("WARN", "required", "contract has no page_plan (required / optional blocks per page)")
        # 2026-11-27 retro R1 (LESSONS 16, 19): page 2 against judge F's page-2 checklist (F13, F16, F17)
        if R1:
            p2 = atext
            gu = p2.split("Grown-up check", 1)[1] if "Grown-up check" in p2 else p2
            sents = re.split(r"(?<=[.!?])\s+", gu)
            u3 = [i for i, s in enumerate(sents) if re.search(r"(?i)\bunder[- ]?3s?\b|\byounger (children|siblings|brothers|sisters|kids)\b|\btoddlers?\b", s)]
            if not u3:
                say("FAIL", "required", APAGE + " Grown-up check has no under-3s / younger-children line (judge F13, F17)")
            else:
                seg = sents[u3[0]]   # the under-3s sentence itself names both (judge F13)
                if not re.search(r"(?i)\bbroken\b|\bsnapped\b|\bcracked\b|\bfragments?\b", seg):
                    say("FAIL", "required", APAGE + " under-3s line does not name broken bits (judge F13): " + seg[:90])
                if not re.search(r"(?i)out of (their |its )?reach|\bup high\b|\b(closed|covered|lidded|shut)\b[^.;]{0,20}\b(pot|box|bag|tub|tin|jar)\b|\bstored?\b|\blocked\b", seg):
                    say("FAIL", "required", APAGE + " under-3s line does not say where the parts are stored out of reach (judge F13): " + seg[:90])
            if not (re.search(r"(?i)\byou do\b", gu) and re.search(r"(?i)\b(the )?child does\b|\bthe child\s*:", gu)):
                say("FAIL", "required", APAGE + " Grown-up check lacks the 'You do: … / The child does: …' split (judge F17)")
            if re.search(r"(?i)\bwater\b", json.dumps(K.get("home", {}))) and not re.search(r"(?i)\bspills?\b|\bspilt\b|\bwipe\b|\bwet floor\b|\btowel\b", gu):
                say("FAIL", "required", f"the episode uses water but {APAGE} has no spill / wet-floor line (judge F16)")
            if not re.search(r"(?i)\bstop\b[^.]{0,60}\b(if|when)\b|\bstop[;:!]|\bstop (drawing|using|the session|at once)\b", gu):
                say("FAIL", "required", APAGE + " Grown-up check has no explicit stop condition ('Stop if …', judge F17)")
        # 2026-11-30 (LESSONS 37, 39, 40): judge F failed round 1 of all four new episodes on these page-2 lines
        if R2:
            if u3:
                seg = sents[u3[0]]
                if not re.search(r"(?i)\bunder[- ]?3s?\b|\bunder three\b", seg):
                    say("FAIL", "required", APAGE + " younger-children line does not say 'under 3' (judge F13): " + seg[:90])
                if not re.search(r"(?i)out of (their |its )?reach|\bup high\b|\blocked\b", seg):
                    say("FAIL", "required", APAGE + " under-3s line does not say 'out of reach' (a closed pot is not enough, judge F13): " + seg[:90])
            if not re.search(r"(?i)(away from|not near|out of the room|far from)[^.]{0,40}\bprinter\b|\bprinter\b[^.]{0,60}\b(child|children)\b[^.]{0,40}\b(away|not|never)\b", gu):
                say("FAIL", "required", APAGE + " Grown-up check does not say children stay away from the running printer (judge F9)")
            # story-world hazards: what a scene of the script shows, page 2 names (judge F17 reads the comic as modelled behaviour)
            script = os.path.join(C, "script.md")
            HAZ = {"open water": r"bath(tub)?s?|rain barrels?|barrels?|ponds?|fountains?|rivers?|lakes?|pools?|the sea|canals?|buckets?",
                   "height": r"balcon(y|ies)|ladders?|(step )?stools?|roofs?|climb(s|ing)?",
                   "heat": r"stoves?|hobs?|ovens?|candles?|kettles?|flames?",
                   "sharp tool": r"kni(fe|ves)|scissors|saws?|drills?|hammers?|blades?",
                   "printer": r"printer"}
            if CARD:
                pass                       # a card has no story scenes
            elif os.path.exists(script):
                seen = {}
                for ln in open(script, encoding="utf-8"):
                    m = re.match(r"\s*scene:\s*(.*)", ln)
                    if not m:
                        continue
                    shown = re.split(r"(?i)\bhidden\s*:", m.group(1))[0]
                    shown = re.sub(r"(?i)\b(no|not|never|without)\b[^.;,]*", " ", shown)
                    for kind, rx in HAZ.items():
                        for w in re.finditer(r"(?i)\b(" + rx + r")\b", shown):
                            seen.setdefault((kind, w.group(1).lower()), shown.strip()[:70])
                for (kind, w), where in sorted(seen.items()):
                    stem = re.sub(r"(ies|y|s)$", "", w.split()[-1])
                    if kind == "printer":
                        continue   # covered by the stay-away line above
                    if not re.search(r"(?i)\b" + re.escape(stem), gu):
                        say("FAIL", "required", f"the script shows a story-world hazard ({kind}: '{w}', scene \"{where}…\") that the {APAGE.replace('page ', 'page-')} "
                            f"Grown-up check does not name with its rule (judge F17); name it {ON_ADULT} or take it out of the scene")
            else:
                say("WARN", "required", "no content/<id>/script.md: story-world hazards of the scenes are not checked against " + APAGE)

    # ---------------------------------------------------------------- answer leak
    if on("leak") and K.get("answer"):
        A = K["answer"]
        reveal = int(A.get("reveal_page", REVEAL))
        if NPAGES != 12:
            reveal = max(reveal, REVEAL)      # an old page number in a contract never shortens this check
        toks = [re.compile(t if t.startswith("(?") else "(?i)" + t) for t in A.get("tokens", [])]
        title = K.get("title", "")
        for t in toks:
            if t.search(title):
                say("FAIL", "leak", f"the title contains answer token /{t.pattern}/")
        for i, md in enumerate(spages, 1):
            if i >= reveal:
                break
            child = strip_adult(md)
            text_only = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?", " ", child)
            for t in toks:
                m = t.search(text_only)
                if m:
                    say("FAIL", "leak", f"p{i} child-facing text shows the answer before page {reveal}: '{m.group(0)}'")
            for img in re.findall(r"\(illustrations/([^)\s]+\.svg)\)", child):
                for sym in A.get("symbols", []):
                    if sym and sym in img:
                        say("FAIL", "leak", f"p{i} uses answer picture {img} before page {reveal}")
                st = svg_text(os.path.join(C, "illustrations", img))
                for t in toks:
                    m = t.search(st)
                    if m:
                        say("FAIL", "leak", f"p{i} {img}: text or alt text inside the picture shows the answer: '{m.group(0)}'")
        if figs:
            for f in figs:
                if f.get("shows_answer") and int(f.get("page", 99)) < reveal:
                    say("FAIL", "leak", f"figures.json: {f['file']} on p{f['page']} is marked shows_answer")
                if int(f.get("page", 99)) < reveal and "hides" not in f and f.get("kind") in ("device", "guess", "try"):
                    say("WARN", "leak", f"figures.json: {f['file']} (p{f['page']}, {f.get('kind')}) does not say what it hides")

    # ---------------------------------------------------------------- story need and recall
    if on("need") and CARD and K and pages:
        for g in K.get("guesses", []):
            if g.get("regex") and not any(re.search(g["regex"], t) for t in pages[:REVEAL - 1]):
                say("FAIL", "need", f"guess '{g.get('guess', '')[:40]}' is not stated before the answer page")
    if on("need") and K and pages and not CARD:
        sn = K.get("story_need", {})
        if sn.get("resolution_regex"):
            p = int(sn.get("resolution_page", BF.resolution_page(item)))
            if not re.search(sn["resolution_regex"], pages[p - 1] if p <= len(pages) else ""):
                say("FAIL", "need", f"page {p} does not use the experiment's result to solve the story problem (story_need.resolution_regex)")
        else:
            say("WARN", "need", "contract.story_need.resolution_regex missing: the story may not depend on the experiment")
        rc = K.get("recall", {})
        if rc.get("regex"):
            n = sum(len(re.findall(rc["regex"], t, flags=re.I)) for t in pages)
            if n == 0:
                say("FAIL", "need", "the recall sentence of the earlier idea is missing (judge H needs one)")
        child_all = " ".join(strip_adult(md) for md in spages)
        # 2026-11-27: the booklet's own number ("Adventure 7" on the cover, BOOKLET_TEMPLATE page 1) is not a back-reference
        own = "" if "+" in item else str(_station_no(item))     # an Optional episode has no number (tools/ids.py)
        m = next((x for x in re.finditer(r"\badventures?\s+(\d+|one|two|three|four|five|six)\b|\blike last time\b|\bremember (when|adventure)\b", child_all, flags=re.I)
                  if not (x.group(1) and x.group(1) == own)), None)
        if m:
            say("FAIL", "need", f"back-reference in child-facing text: '{m.group(0)}' (restate the idea in one sentence)")
        for g in K.get("guesses", []):
            if g.get("regex") and not any(re.search(g["regex"], pages[i]) for i in range(min(int(K.get("answer", {}).get("reveal_page", REVEAL)) - 1, len(pages)))):
                say("FAIL", "need", f"guess of {g.get('who')} is not stated before the test")
        # 2026-12-01 (Q-032, HUMAN_DIRECTIVES 24): EVERY Core episode, passed or new, sources, drawings and all editions
        import check_stations
        for msg in check_stations.check_sources(item) + (check_stations.check_pdf(item, pdf) if os.path.exists(pdf) else []) \
                if check_stations.ids.is_id(item) and check_stations.ids.is_core(item) else []:
            say("FAIL", "need", msg)
        # 2026-11-30 retro R2 (LESSONS 46): new episodes must also have both numbers in the contract
        if R2:
            sys.path.insert(0, os.path.join(ROOT, "tools")); import ids
            if not (ids.is_id(item) and ids.is_core(item)):
                say("WARN", "need", "not a Core episode: no station number, so the map circle and the trail are not checked")
            else:
                core = ids.core_ids()
                nxt = core[core.index(item) + 1] if core.index(item) + 1 < len(core) else None
                own_no, next_no = ids.station_no(item), (ids.station_no(nxt) if nxt else None)
                if K.get("station") != own_no:
                    say("FAIL", "need", f"contract.station is {K.get('station')} but tools/ids.py station_no({item}) is {own_no} (not the week)")
                if (K.get("next_station") or None) != next_no:
                    say("FAIL", "need", f"contract.next_station is {K.get('next_station')} but the next Core station ({nxt}) is {next_no} (not the week)")
                md_pages = [re.sub(r"<!--.*?-->|<[^>]+>|\*", "", md, flags=re.S) for md in spages]
                TRAIL = re.compile(r"(?i)\btrail\b[^.!?]{0,40}?\b(?:circle|station)\s+(\d+)")
                CIRCLE = re.compile(r"(?i)\bcircle\s+(\d+)")
                for where, texts in (("story.md", md_pages), ("the PDF", pages)):
                    for i, t in enumerate(texts, 1):
                        t = re.sub(r"\s+", " ", t)
                        trails = [int(m.group(1)) for m in TRAIL.finditer(t)]
                        rest = TRAIL.sub(" ", t)
                        # the map page marks the map; on other pages only a circle named next to the map is a station number
                        circles = [int(m.group(1)) for m in CIRCLE.finditer(rest)
                                   if i == MAP or re.search(r"(?i)\bmap\b", rest[max(0, m.start() - 60):m.end() + 60])]
                        for n in sorted({n for n in trails if n != next_no}):
                            say("FAIL", "need", f"p{i} of {where}: the trail goes to {n} but the next Core station is {next_no} (tools/ids.py, not the week)")
                        for n in sorted({n for n in circles if n != own_no}):
                            say("FAIL", "need", f"p{i} of {where}: map circle {n} but the station number is {own_no} (tools/ids.py, not the week)")
                        if i == MAP and not circles:
                            say("FAIL", "need", f"p{MAP} of {where} does not name the map circle as 'circle {own_no}'")
                        if i == MAP and next_no and not trails:
                            say("FAIL", "need", f"p{MAP} of {where} does not name the trail as 'trail to circle {next_no}'")

    # ---------------------------------------------------------------- run 7 retrospective (LESSONS 77, 78)
    # New checks FAIL only for episodes judged after build run 7; the ones passed before get NOTE lines (one gate:
    # tools/ids.py PASSED_BEFORE_R7 / strict_r7).
    import ids as _IDS
    R7 = "FAIL" if not _IDS.is_id(item) or _IDS.strict_r7(item) else "NOTE"
    if on("need") and os.path.exists(story) and _IDS.is_id(item) and _IDS.is_core(item):
        # LESSONS 77: story.md week and the cover's adventure number and place against content/map/stations.yaml
        import yaml as _yaml
        try:
            _fm = _yaml.safe_load(fm) or {}
        except Exception:
            _fm = {}
        wk, want_wk = _fm.get("week"), _IDS.week(item)
        if wk is not None and want_wk is not None and str(wk) != str(want_wk):
            say(R7, "need", f"story.md front matter week {wk} but content/map/stations.yaml has week {want_wk} for {item}")
        try:
            st_arc = next(x.get("arc") for x in (_yaml.safe_load(open(os.path.join(ROOT, "content", "map", "stations.yaml"), encoding="utf-8")) or {}).get("stations", []) if x.get("id") == item)
        except (StopIteration, OSError):
            st_arc = None
        places = {}
        try:
            for ln in open(os.path.join(ROOT, "design", "STORY_BIBLE.md"), encoding="utf-8"):
                mm = re.match(r"^\|\s*(\d)\s*\|\s*\*\*(.+?)\*\*", ln)
                if mm:
                    places[int(mm.group(1))] = mm.group(2).strip()
        except OSError:
            pass
        cover = spages[0] if spages else ""
        adv = re.search(r'<p class="adv"[^>]*>(.*?)</p>', cover, flags=re.S)
        if not adv:
            say(R7, "need", "the cover has no <p class=\"adv\"> line (Adventure N · place · id)")
        else:
            bits = [re.sub(r"<[^>]+>", "", b).strip() for b in adv.group(1).split("·")]
            mn = re.search(r"(?i)\b(?:adventure|station)\s+(\d+)", adv.group(1))
            own_no = None if _IDS.is_optional(item) else _IDS.station_no(item)
            if own_no is None:
                branch = _IDS.info(item).get("branches_from")
                if not re.search(rf"(?i)side-quest from station {_IDS.station_no(branch)}\b", adv.group(1)) or re.search(r"(?i)adventure\s+\d", adv.group(1)):
                    say("FAIL", "need", f"the cover line '{adv.group(1).strip()}' of an Optional episode says 'Side-quest from station {_IDS.station_no(branch)}' and no adventure number")
            elif not mn:
                say(R7, "need", f"the cover line '{adv.group(1).strip()}' has no 'Adventure {own_no}'")
            elif int(mn.group(1)) != own_no:
                say(R7, "need", f"the cover says '{mn.group(0)}' but the station number of {item} is {own_no} (tools/ids.py, not the week)")
            want_place = places.get(int(st_arc)) if st_arc else None
            if want_place and not any(b.lower() == want_place.lower() for b in bits):
                say(R7, "need", f"the cover line '{adv.group(1).strip()}' does not name the place of arc {st_arc}: '{want_place}' (design/STORY_BIBLE.md section 6, stations.yaml)")
    if on("steps") and spages:
        # LESSONS 78: Try this too is never essential: the page-2 Plan line must not put it inside 'Essential'
        TT = re.compile(r'(?im)class="tbubble|^#+ .*try this too|^::: *\S+ .*try this too|<h\d[^>]*>[^<]*try this too')
        tt_pages = [n for n, md in enumerate(spages, 1) if TT.search(md)]
        plan = next((mm.group(1) for md in spages for mm in [re.search(r"\*\*Plan\.?\*\*\.?\s*(.*)", md)] if mm), "")
        ess = re.search(r"(?is)essential\s*:\s*(.*?)(?=another day|pause\?|$)", plan)
        if ess and tt_pages:
            clause = ess.group(1)
            nums = [int(x) for x in re.findall(r"\bpages?\s+(?:\d+\s+to\s+)?(\d+)", clause)]
            upto = max(nums) if nums else None
            excluded = re.search(r"(?i)(except|without|not|apart from|minus)\b[^.;]{0,20}try this too", clause) or \
                re.search(r"(?i)another day\s*:[^.]*try this too", plan)
            names_tt = re.search(r"(?i)try this too", clause)
            if names_tt and not excluded:
                say(R7, "steps", f"page-2 Plan counts Try this too as essential: '{clause.strip()[:90]}' (Try this too is always another day)")
            elif upto and any(n <= upto for n in tt_pages) and not excluded:
                say(R7, "steps", f"page-2 Plan 'Essential: up to page {upto}' includes Try this too (page {', '.join(str(n) for n in tt_pages if n <= upto)}); say 'except Try this too' or name it under Another day")

    # ---------------------------------------------------------------- BOM consistency
    if on("bom") and K:
        qty_mesh = {os.path.splitext(os.path.basename(r["file"]))[0]: r.get("qty_in_episode", 0) for r in mesh.get("parts", [])}
        p2 = (pages[0] + " " + atext) if CARD and pages else atext     # a card lists its parts and home items on page 1
        notes = open(os.path.join(E, "cad", "print_notes.md"), encoding="utf-8").read() if os.path.exists(os.path.join(E, "cad", "print_notes.md")) else ""
        spec = open(os.path.join(E, "spec.md"), encoding="utf-8").read() if os.path.exists(os.path.join(E, "spec.md")) else ""
        total = 0
        for p in K.get("parts", []):
            total += int(p.get("qty", 0))
            if p.get("reused_from"):
                # a part reused from an earlier episode is not printed here: it must exist in that episode's meshes
                src_mesh = load(os.path.join(ROOT, "experiments", p["reused_from"], "cad", "check_mesh.json")) or {}
                src_ids = {os.path.splitext(os.path.basename(r["file"]))[0] for r in src_mesh.get("parts", [])}
                if p["id"] not in src_ids:
                    say("FAIL", "bom", f"part {p['id']}: reused_from {p['reused_from']} but experiments/{p['reused_from']}/cad/check_mesh.json has no such part")
            elif qty_mesh and p["id"] not in qty_mesh and sum(v for k, v in qty_mesh.items() if re.fullmatch(re.escape(p["id"]) + r"_\d+", k)) == p.get("qty"):
                pass    # numbered variants of one part (BI-2: clip_1 .. clip_7 for contract part 'clip' qty 7), Q-050
            elif qty_mesh and qty_mesh.get(p["id"]) != p.get("qty"):
                say("FAIL", "bom", f"part {p['id']}: contract qty {p.get('qty')} but check_mesh.json has {qty_mesh.get(p['id'])}")
            if p2 and not re.search(re.escape(p["name"]), p2, flags=re.I):
                say("FAIL", "bom", f"part name '{p['name']}' is not {ON_ADULT}")
            if notes and p["id"] not in notes and p["name"].lower() not in notes.lower():
                say("FAIL", "bom", f"part {p['id']} is not in print_notes.md")
            used = sum(1 for t in pages[INSTR[0] - 1:INSTR[-1]] if re.search(r"\b" + re.escape(p["name"]) + r"\b", t))
            if pages and not used:
                say("WARN", "bom", f"part '{p['name']}' is never named on the instruction {BF.label(item, 'instructions')}")
        if parts_json:
            pj = {p["id"]: p for p in parts_json if not p.get("variant")}
            for p in K.get("parts", []):
                if p["id"] in pj and (pj[p["id"]].get("name") != p["name"] or pj[p["id"]].get("qty") != p.get("qty")):
                    say("FAIL", "bom", f"parts.json and contract disagree on {p['id']}")
        for row, lab in (("needed", "Needed"), ("nice", "Nice to have")):
            for it in K.get("home", {}).get(row, []):
                key = re.split(r"[ (+,]", it["item"].strip())[0]
                if p2 and not re.search(re.escape(key), p2, flags=re.I):
                    say("FAIL", "bom", f"home item '{it['item']}' ({lab}) is not {ON_ADULT}")
                if spec and not re.search(re.escape(key), spec, flags=re.I):
                    say("FAIL", "bom", f"home item '{it['item']}' is not in spec.md")
        # retro R6 (LESSONS 79): item by item against spec section 8 and the first size/quantity of each contract row
        s8 = re.search(r"(?ms)^## 8\..*?(?=^## \d)", spec)
        s8 = s8.group(0) if s8 else ""
        SIZE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(ml|millilitres?|l|litres?|cm|mm|g)\b", re.I)
        for row in ("needed", "nice"):
            for it in K.get("home", {}).get(row, []):
                key = re.split(r"[ (+,]", re.sub(r"^(?:an?|the)\s+", "", it["item"].strip(), flags=re.I))[0]
                if s8 and not re.search(re.escape(key), s8, flags=re.I):
                    say(R6, "bom", f"home item '{it['item']}' is in contract.home but not in spec section 8")
                m = SIZE.search(str(it.get("qty", "")))
                if m and row == "needed":
                    tok = re.compile(re.escape(m.group(1)) + r"\s*" + re.escape(m.group(2)[0]), re.I)
                    for where, txt in ((APAGE, p2), ("spec section 8", s8)):
                        if txt and not tok.search(txt):
                            say(R6, "bom", f"home item '{it['item']}': size/quantity '{m.group(0)}' of contract.home is not on {where}")
        if p2 and K.get("home") is not None and not (re.search(r"Needed", p2) and re.search(r"Nice to have", p2)):
            say("FAIL", "bom", APAGE + " lacks the Needed / Nice to have rows (HUMAN_DIRECTIVES 12)")
        m = re.search(r"(\d+)\s+(?:printed )?(?:parts|pieces)\b", " ".join(pages))
        if m and int(m.group(1)) != total and total:
            say("WARN", "bom", f"the booklet says '{m.group(0)}' but the contract totals {total} pieces")
        tools = re.findall(r"\b(sandpaper|file|knife|pliers|screwdriver|hammer|drill|teaspoon|toothpick)\b", " ".join(pages), flags=re.I)
        if tools:
            say("FAIL", "bom", "tools or items outside the kit list are mentioned: " + ", ".join(sorted(set(t.lower() for t in tools))))

    # ---------------------------------------------------------------- premise drift (retro R6, LESSONS 75)
    if on("premise") and os.path.exists(os.path.join(C, "premise.md")) and os.path.exists(os.path.join(E, "spec.md")):
        pm_text = open(os.path.join(C, "premise.md"), encoding="utf-8").read().split("**Hook")[0]   # the planned-times header only
        spec_fm = re.search(r"(?s)^---\n(.*?)\n---", open(os.path.join(E, "spec.md"), encoding="utf-8").read())
        spec_fm = spec_fm.group(1) if spec_fm else ""
        def spec_num(k):
            m = re.search(r"(?m)^" + k + r":\s*([\d.]+)", spec_fm)
            return float(m.group(1)) if m else None
        pg, ph = spec_num("filament_grams"), spec_num("print_hours")
        for m in re.finditer(r"about\s+(\d+(?:\.\d+)?)\s*g\b", pm_text):
            if pg is not None and abs(float(m.group(1)) - pg) > 1.5:
                say(R6, "premise", f"premise.md says '{m.group(0)}' but spec filament_grams is {pg}")
        m = re.search(r"print about\s+(\d+(?:\.\d+)?)\s*h\b", pm_text)
        if m and ph is not None and abs(float(m.group(1)) - ph) > 0.15:
            say(R6, "premise", f"premise.md says '{m.group(0)}' but spec print_hours is {ph}")
        pm_sm = re.search(r"(?m)^session_minutes:\s*\{(.*?)\}", spec_fm)
        pm_mins = sorted(int(v) for v in re.findall(r":\s*(\d+)", pm_sm.group(1))) if pm_sm else []
        m = re.search(r"so\s+(\d+)(?:\s*(?:or|and)\s*(\d+))?\s*min in all", pm_text)
        if m and pm_mins and sorted(int(x) for x in m.groups() if x) != pm_mins[:len([x for x in m.groups() if x])]:
            say(R6, "premise", f"premise.md says '{m.group(0)}' but spec session_minutes is {pm_sm.group(1).strip()}")
        pm_og = oracle.get("printed_g_estimate")
        # 2026-12-22: a slicer's figures (make slice EP=<id> WRITE=1) replace the volume model in the spec's front matter
        sl = (load(os.path.join(ROOT, "release", "slicer.json")) or {}).get("episodes", {}).get(item) if "+" in item else None
        if sl:
            pm_og = None
            if pg is None or abs(pg - sl["grams"]) > 1.5 or ph is None or abs(ph - sl["hours"]) > 0.15:
                say("FAIL", "premise", f"spec front matter says {pg} g, {ph} h but release/slicer.json has {sl['grams']} g, {sl['hours']} h")
        if isinstance(pm_og, (int, float)) and pg is not None and abs(pm_og - pg) > 1.5:
            say(R6, "premise", f"oracle.json printed_g_estimate {pm_og} but spec filament_grams is {pg}")

    # ---------------------------------------------------------------- card (HUMAN_DIRECTIVES 34)
    if on("card") and CARD:
        allmd = "\n".join(spages)
        if not re.search(r"(?m)^format:\s*card\s*$", fm):
            say("FAIL", "card", "front matter lacks `format: card` (tools/render.py then leaves the card style out)")
        cover = re.sub(r"<[^>]+>", " ", spages[0]) if spages else ""
        st_no = _IDS_station(item)
        if not re.search(rf"Extra from station {st_no}\b[^\n]*{re.escape(item)}", cover):
            say("FAIL", "card", f"the cover line does not say 'Extra from station {st_no} · {item}'")
        if spages and not re.search(r"(?m)^::: *question\b", spages[0]):
            say("FAIL", "card", "page 1 has no '::: question' box")
        sl = (load(os.path.join(ROOT, "release", "slicer.json")) or {}).get("episodes", {}).get(item)
        if not sl:
            say("FAIL", "card", f"{item} is not in release/slicer.json: make slice EP={item} WRITE=1")
        else:
            head = re.sub(r"\*", "", cover)
            h, g = re.search(r"about (\d+(?:\.\d+)?)\s*h\b", head), re.search(r"about (\d+(?:\.\d+)?)\s*g\b", head)
            if not h or abs(float(h.group(1)) - sl["hours"]) > 0.15:
                say("FAIL", "card", f"page 1 says {h.group(0) if h else 'no print hours'}; the slicer says {sl['hours']} h")
            if not g or abs(float(g.group(1)) - sl["grams"]) > 1.5:
                say("FAIL", "card", f"page 1 says {g.group(0) if g else 'no grams'}; the slicer says {sl['grams']} g")
            if "slicer estimate" not in " ".join(pages[:1]):
                say("FAIL", "card", "page 1 does not call the hours and grams a 'slicer estimate'")
            sfm = re.search(r"(?s)^---\n(.*?)\n---", open(os.path.join(E, "spec.md"), encoding="utf-8").read())
            for key, tol, k in (("filament_grams", 1.5, "grams"), ("print_hours", 0.15, "hours")):
                m = re.search(rf"(?m)^{key}:\s*([\d.]+)", sfm.group(1) if sfm else "")
                if not m or abs(float(m.group(1)) - sl[k]) > tol:
                    say("FAIL", "card", f"spec front matter {key} is {m.group(1) if m else 'missing'}; release/slicer.json has {sl[k]}")
        svgs = "\n".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(C, "illustrations", "*.svg")))
        m = re.search(r"assets\.svg#(mira|teo|pia|ines|rosa|coil)[\w-]*|\bdata-char=", svgs)
        if m or glob.glob(os.path.join(C, "illustrations", "comic-*.svg")):
            say("FAIL", "card", f"a card has no comic and no characters: {m.group(0) if m else 'comic-*.svg'}")
        for rx, what in ((r"\b(Mira|Teo|Pia|Signora|Coil)\b", "a character of the story"), (r"(?i)\bmark (your|the) map\b|\bjourney map\b", "the map"),
                         (r"(?i)\b(we|I|was|were|been|is|are)( all| already)? (test-?printed|bench-tested|tested)\b|\b(we|I) printed\b", "a claim that something was printed or tested")):
            m = re.search(rx, re.sub(r"<!--.*?-->", " ", allmd, flags=re.S))
            if m:
                say("FAIL", "card", f"story.md names {what}: '{m.group(0)}'")

    # ---------------------------------------------------------------- fix box
    if on("fixbox") and K and pages:
        fixtxt = " ".join(pages[HELP[0] - 1:HELP[-1]])
        for fr in K.get("failure_rows", []):
            if fr.get("fix_regex") and not re.search(fr["fix_regex"], fixtxt):
                say("FAIL", "fixbox", f"failure row '{fr.get('id', fr.get('symptom', ''))[:40]}' has no line in the If-it-doesn't-work box")
        for v in K.get("variants", []):
            if v.get("fix_regex") and not re.search(v["fix_regex"], fixtxt + " " + atext):
                say("FAIL", "fixbox", f"variant '{v['name']}' exists in the CAD but no troubleshooting line names it")

    # ---------------------------------------------------------------- oracle
    if on("oracle") and K:
        for ms in K.get("measurements", []):
            if ms["id"] not in oracle:
                say("FAIL", "oracle", f"measurement '{ms['id']}' is not computed in cad/oracle.json")
                continue
            if "planned" in ms and abs(float(oracle[ms["id"]]) - float(ms["planned"])) > float(ms.get("tolerance", 0)):
                say("FAIL", "oracle", f"{ms['id']}: model gives {oracle[ms['id']]}, plan says {ms['planned']}")
            rx = ms.get("booklet_regex")
            if rx and pages:
                p = ms.get("page")
                txt = (on_pages([p]) if p in ADULT else pages[p - 1]) if isinstance(p, int) and p <= len(pages) else " ".join(pages)
                m = re.search(rx, txt)
                if not m:
                    say("WARN", "oracle", f"{ms['id']}: no sentence on page {p} matches booklet_regex")
                elif m.groups():
                    words = {"no": 0, "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "once": 1, "twice": 2}
                    g = m.group(1).lower()
                    val = words.get(g, None)
                    try:
                        val = float(g) if val is None else val
                    except ValueError:
                        val = None
                    if val is not None and abs(val - float(oracle[ms["id"]])) > float(ms.get("tolerance", 0)):
                        say("FAIL", "oracle", f"{ms['id']}: the booklet says {g} {ms.get('unit', '')}, the model gives {oracle[ms['id']]}")
        if "{{oracle:" in " ".join(spages):
            say("FAIL", "oracle", "story.md still contains an unfilled {{oracle:...}} placeholder")
        elif R1:   # 2026-11-27 retro R1 (LESSONS 3): any {{...}} placeholder ({{mesh:...}}, {{print:...}}), story.md or PDF
            m = re.search(r"\{\{[^}\n]{0,40}", " ".join(spages)) or re.search(r"\{\{[^}]{0,40}", " ".join(pages))
            if m:
                say("FAIL", "oracle", f"unfilled placeholder left in story.md or the PDF: '{m.group(0)}'")

    # ---------------------------------------------------------------- safety
    if on("safety") and pages:
        p2 = atext
        fixed = {"supervision": r"(?i)grown-up (stays|is) with|stay(s)? (with|for) the (child|whole)",
                 "bin broken": r"(?i)\bbin\b|throw (it|them|the (piece|bit)s?) away",
                 "printer is adult-only": r"(?i)print(er|ing)[^.]{0,80}(grown-up|adult)|(grown-up|adult)[^.]{0,80}print",
                 "younger children": r"(?i)under[- ]3|younger children|small children"}
        for k, rx in fixed.items():
            if not re.search(rx, p2):   # with a contract the exact wording is a required_line; without one this is a hint
                say("WARN" if not K else "FAIL", "safety", f"Grown-up check lacks the standard line: {k}")
        small = [r for r in mesh.get("parts", []) if r.get("qty_in_episode", 0) and max(r.get("bbox_mm", [99])) < 30]
        cap = {p["id"]: p for p in K.get("parts", [])}
        for r in small:
            pid = os.path.splitext(os.path.basename(r["file"]))[0]
            c = cap.get(pid, {})
            if not (c.get("captive_in") or re.search(r"(?i)small part|under 30 mm|smaller than 30", p2)):
                say("FAIL", "safety", f"part {pid} is under 30 mm ({max(r['bbox_mm'])} mm), not captive, and {APAGE} has no small-parts statement")
        for p in K.get("parts", []):
            if p.get("inspect_each_session"):
                key = p.get("inspect_what") or p["name"]
                last = re.sub(r"^\W+|\W+$", "", key.split()[-1]) or key.split()[-1]   # LESSONS 6: 'leaks)' -> 'leaks'
                if not re.search(re.escape(last), p2, flags=re.I):
                    say("FAIL", "safety", f"every-session inspection line does not name '{key}' ({p['name']})")
        child = " ".join(strip_adult(md) for md in spages)
        child = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?|<[^>]+>", " ", child)
        for sent in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", child)):
            if re.search(r"\b(cut|trim|snip|sand|scrape|file down|carve|slice)s?\b(?!-out)", sent, flags=re.I) and not re.search(r"grown-up|adult", sent, flags=re.I):
                say("FAIL", "safety", "cutting or sanding verb in child-facing text without a grown-up: " + sent[:90])
            if re.search(r"\bglass\b", sent, flags=re.I) and not re.search(r"never glass|not glass|no glass", sent, flags=re.I):
                say("WARN", "safety", "glass mentioned: " + sent[:90])
        if re.search(r"\b(bottle|jar|cup)\b", " ".join(pages), flags=re.I) and not re.search(r"(?i)plastic", " ".join(pages)):
            say("WARN", "safety", "a container is named without its material (write 'plastic bottle, never glass')")

    # ---------------------------------------------------------------- CAD source
    if on("cadsrc"):
        FIT = re.compile(r"(?i)bore|hole|slot|clear|gap|fit|pin|peg|socket|pocket|channel|slide")
        for src in glob.glob(os.path.join(E, "cad", "*.py")):
            code = open(src, encoding="utf-8").read()
            if re.search(r"(?<![A-Za-z_.])Text\(", re.sub(r"#.*", "", code)):
                say("FAIL", "cadsrc", os.path.basename(src) + " uses build123d Text() (system-font outlines; use cadlib.stroke_text)")
            if re.search(r"\b(80\s*g|cap\s*80|<=?\s*4\s*h\b)", code):
                say("WARN", "cadsrc", os.path.basename(src) + " quotes a cap in source; read caps from check_mesh.json")
            lines = code.splitlines()
            try:
                tree = ast.parse(code)
            except SyntaxError as e:
                say("FAIL", "cadsrc", f"{os.path.basename(src)} does not parse: {e}")
                continue
            bare = {}
            for fn in [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]:
                if re.search(r"check|assert|oracle|simulate|test|preview|stroke|export|main", fn.name):
                    continue
                for n in ast.walk(fn):
                    if isinstance(n, ast.Constant) and isinstance(n.value, float) and n.value not in (0.0, 0.5, 1.0, 2.0) and abs(n.value) < 500:
                        ln = lines[n.lineno - 1]
                        if "# ok" in ln or "assert" in ln:
                            continue
                        if FIT.search(ln) and round(n.value * 100) % 50 != 0:
                            bare.setdefault(n.lineno, (fn.name, ln.strip()[:90]))
            for ln, (fn, text) in sorted(bare.items())[:12]:
                say("WARN", "cadsrc", f"{os.path.basename(src)}:{ln} bare number on a fit line in {fn}(): {text}")
            if len(bare) > 12:
                say("WARN", "cadsrc", f"… and {len(bare) - 12} more bare numbers on fit lines")
            if "def assembly_checks" not in code:
                say("FAIL", "cadsrc", os.path.basename(src) + " has no assembly_checks()")
        s = mesh.get("summary", {})
        if s and not s.get("within_caps") and BF.legacy(item):
            say("FAIL", "cadsrc", f"over the design target: {s.get('total_grams')} g / {s.get('total_hours')} h (target 72 g / 3.6 h)")
        elif s and not s.get("within_caps"):
            # HUMAN_DIRECTIVES 25: weight and time are a penalized cost, not a stop; the FAIL is a missing record
            import capcheck
            miss = capcheck.tier_record_missing(item, s.get("total_grams"), s.get("total_hours"))
            pts, name = capcheck.tier(s.get("total_grams"), s.get("total_hours"))
            say("FAIL" if miss else "WARN", "cadsrc", miss or f"{name} print: {s.get('total_grams')} g / {s.get('total_hours')} h, {pts} penalty point(s), recorded in the spec")
        elif s and s.get("total_grams", 0) > 0.9 * 72:
            say("WARN", "cadsrc", f"less than 10 % headroom under 72 g ({s.get('total_grams')} g): a fix that adds material will need a shrink pass")

    # ---------------------------------------------------------------- stale strings
    if on("stale"):
        pats = [(r"\b80 ?g\b|cap 80\b|≤ ?4 ?h\b|cap 4\b|\b4 h cap", "old cap (now 72/3.6 target, 90/5 hard)"),
                (r"\bNadia\b|\bBea\b|Signora Pia\b", "old character name"),
                (r"/Users" r"/|/home/[a-z]", "absolute path"),
                (r"\b(LEGO|Lego|KiwiCo|M" r"EL Science|Bambu|Prusa|Creality|Thingiverse|Printables)\b", "brand name")]
        files = [f for f in glob.glob(os.path.join(E, "**", "*"), recursive=True) + glob.glob(os.path.join(C, "**", "*"), recursive=True)
                 if os.path.isfile(f) and f.endswith((".md", ".json", ".py", ".svg", ".csv")) and "/out/" not in f]
        for f in files:
            try:
                t = open(f, encoding="utf-8").read()
            except Exception:
                continue
            rel = os.path.relpath(f, ROOT)
            for rx, what in pats:
                if what == "brand name" and (rel.endswith(("print_notes.md", "spec.md", "contract.json")) or rel.endswith(".py")):
                    continue   # factual compatibility / provenance mentions are allowed there (rule 37)
                m = re.search(rx, t)
                if m:
                    say("FAIL" if what != "old cap (now 72/3.6 target, 90/5 hard)" else "WARN", "stale", f"{rel}: {what}: '{m.group(0)}'")
        if pages:
            m = re.search(r"\b(LEGO|Lego|KiwiCo|M" r"EL Science|Thingiverse|Printables)\b", " ".join(pages[ADULT[0]:]))
            if m:
                say("FAIL", "stale", f"brand name in the booklet story pages: {m.group(0)}")

    # ---------------------------------------------------------------- reading
    if on("reading") and os.path.exists(story):
        if "reading_scope: all-read-aloud" not in fm:
            say("FAIL", "reading", "front matter lacks `reading_scope: all-read-aloud`: per-page totals would skip blocks the child hears")
        r = subprocess.run([py, os.path.join(ROOT, "tools", "reading_check.py"), item, "--dry-run"], capture_output=True, text=True)
        out = r.stdout
        for ln in out.splitlines():
            if ln.startswith("NOTE ") and "LESSONS 76" in ln:
                say("NOTE", "reading", ln[5:].strip())
        if "FLAGS:" in out:
            for ln in out.split("FLAGS:")[1].strip().splitlines()[:15]:
                say("FAIL", "reading", ln.strip())
        elif "OK: no flags" not in out:
            say("FAIL", "reading", "reading_check did not run: " + (r.stderr.strip()[-200:] or out[-200:]))
        for i, md in enumerate(spages, 1):
            child = strip_adult(md)
            for m in re.finditer(r"\b(\d+(?:\.\d+)?)\s+(wide|long|high|tall|thick|deep|across)\b", child):
                say("WARN", "reading", f"p{i}: number without a unit: '{m.group(0)}'")

    # ---------------------------------------------------------------- figures
    if on("figures"):
        if figs is None:
            say("FAIL", "figures", "content/<ID>/illustrations/figures.json is missing (the figure manifest)")
        else:
            names = {p["id"] for p in K.get("parts", [])} | {v["id"] for v in K.get("variants", [])}
            steps = {}
            for f in figs:
                fp = os.path.join(C, "illustrations", f["file"])
                if not os.path.exists(fp):
                    say("FAIL", "figures", f"{f['file']} is in figures.json but not on disk")
                missing = set(f.get("parts_in_state", [])) - set(f.get("parts_drawn", [])) - set(f.get("omitted_named_in_caption", []))
                if missing:
                    say("FAIL", "figures", f"{f['file']}: parts in the assembly state but neither drawn nor named as not shown: {sorted(missing)}")
                extra = set(f.get("parts_drawn", [])) - set(f.get("parts_in_state", []))
                if extra:
                    say("FAIL", "figures", f"{f['file']}: draws parts that are not fitted at this step: {sorted(extra)}")
                unknown = (set(f.get("parts_drawn", [])) | set(f.get("parts_in_state", []))) - names if names else set()
                if unknown:
                    say("WARN", "figures", f"{f['file']}: part ids not in the contract: {sorted(unknown)}")
                for a in f.get("arrows", []):
                    if a.get("tip_gap_mm") is None or float(a["tip_gap_mm"]) > 3.0:
                        say("FAIL", "figures", f"{f['file']}: arrow to {a.get('target')} ends {a.get('tip_gap_mm')} mm from its target (limit 3 mm)")
                if f.get("kind") in ("build", "try"):
                    steps.setdefault((f["kind"], str(f.get("step"))), []).append(f)
                    if f.get("kind") == "build" and not f.get("arrows"):
                        say("FAIL", "figures", f"{f['file']}: build step {f.get('step')} has no motion arrow")
                    if f.get("kind") == "build" and not f.get("new_parts") and not f.get("no_new_parts_reason"):
                        say("FAIL", "figures", f"{f['file']}: build step {f.get('step')} has no 'parts for this step' strip (new_parts)")
                if f.get("min_text_pt") is not None and float(f["min_text_pt"]) < 11:
                    say("FAIL", "figures", f"{f['file']}: text {f['min_text_pt']} pt < 11 pt")
            used = " ".join(spages)
            for f in figs:
                if f["file"] not in used and f.get("kind") in ("build", "try", "guess", "science"):
                    say("WARN", "figures", f"{f['file']} is in the manifest but not placed in story.md")
            for md in spages[INSTR[0] - 1:INSTR[-1]]:
                for img in re.findall(r"\(illustrations/([^)\s]+\.svg)\)", md):
                    if img not in {f["file"] for f in figs}:
                        say("WARN", "figures", f"{img} is on an instruction page but not in figures.json")
        for cs in K.get("choice_sets", []):
            hs = {}
            for f in cs:
                fp = os.path.join(C, f) if not os.path.isabs(f) else f
                if not os.path.exists(fp):
                    say("FAIL", "figures", f"choice picture {f} is missing")
                    continue
                body = re.sub(r"<(title|desc|text)[^>]*>.*?</\1>", "", open(fp, encoding="utf-8").read(), flags=re.S)
                hs.setdefault(hashlib.md5(re.sub(r"\s+", "", body).encode()).hexdigest(), []).append(f)
            for h, fl in hs.items():
                if len(fl) > 1:
                    say("FAIL", "figures", "choice options with identical drawings (they differ only by label): " + ", ".join(fl))

    # ---------------------------------------------------------------- steps (added after TRIAL-003 round 1: D, R, E, G, K)
    if on("steps") and spages:
        CH = re.compile(r"assets\.svg#(mira|teo|pia|ines|rosa)-|data-char=")
        for i in INSTR:
            if i > len(spages):
                break
            md = spages[i - 1]
            for img in re.findall(r"\(illustrations/([^)\s]+\.svg)\)", md):
                if img.startswith(("comic", "whoswho", "mapmark", "cover")):
                    continue
                try:
                    svg = open(os.path.join(C, "illustrations", img), encoding="utf-8").read()
                except Exception:
                    continue
                m = CH.search(svg)
                if m:
                    say("FAIL", "steps", f"p{i} {img}: a character is drawn inside a step figure (STORY_BIBLE §7: characters only in story frames)")
            # one change per numbered step: count sentences that start with an action in each step caption
            for m in re.finditer(r"\*\*(\d+[a-z]?)\.?\*\*\s*([^\n]+)", md):
                body = re.sub(r"<[^>]+>", " ", m.group(2))
                sents = [x for x in re.split(r"(?<=[.!?;:])\s+", body) if len(x.split()) >= 2]
                acts = [x for x in sents if re.match(r"(?i)\s*(then\s+)?(push|pull|put|slide|drop|turn|lift|take|fit|press|hold|squeeze|set|place|swap|change|point|click|stand|seat|slot|move|draw|check|count|read|write|say)\b", x)]
                joined = len(re.findall(r"(?i)\b(then|and then|, and)\b", body))
                if len(acts) + joined > 1:   # 2 actions: WARN (passed booklets have such steps); 3 or more: FAIL
                    say("FAIL" if len(acts) + joined >= 3 else "WARN", "steps", f"p{i} step {m.group(1)}: {len(acts) + joined} actions in one numbered step (one change per step, one picture per change): {body[:80]}")
        allmd = "\n".join(spages)
        # 2026-11-27: "1" no longer matches the start of "1.35" (false FAIL); percentages under 135% now fail too
        for m in re.finditer(r"line-height\s*:\s*(1\.[0-2]\d*|1\.3[0-4]\d*|1(?![.\d%])|0\.\d+|(?:\d{1,2}|1[0-2]\d|13[0-4])(?:\.\d+)?%)", allmd):
            say("FAIL", "steps", f"story.md sets line-height {m.group(1)} in an inline style (minimum 1.35; make room by the page plan, not by tightening lines)")
        if re.search(r"font-size\s*:\s*(\d+(?:\.\d+)?)pt", allmd) and any(float(x) < 11 for x in re.findall(r"font-size\s*:\s*(\d+(?:\.\d+)?)pt", allmd)):
            say("FAIL", "steps", "story.md sets a font size under 11 pt in an inline style")
        if K:
            for g in K.get("guesses", []):
                if not g.get("regex"):
                    say("FAIL", "steps", f"contract.guesses[{g.get('who')}] has no regex: the guess cannot be checked as stated, as a guess, before the test")
            for t in K.get("answer", {}).get("mechanism_tokens", []):
                rx = re.compile(t if t.startswith("(?") else "(?i)" + t)
                for i, md in enumerate(spages, 1):
                    if i >= (int(K["answer"].get("reveal_page", REVEAL)) if BF.legacy(item) else max(int(K["answer"].get("reveal_page", REVEAL)), REVEAL)):
                        break
                    txt = strip_adult(md) + " " + " ".join(svg_text(os.path.join(C, "illustrations", im)) for im in re.findall(r"\(illustrations/([^)\s]+\.svg)\)", md))
                    mm = rx.search(txt)
                    if mm:
                        say("FAIL", "steps", f"p{i}: the mechanism is stated before the test (a guess may name an option, its reason may not explain how it works): '{mm.group(0)}'")
            for term, banned in (K.get("glossary") or {}).items():
                for b in banned:
                    for i, t in enumerate(pages, 1):
                        if i not in ADULT and re.search(r"(?i)\b" + re.escape(b) + r"\b", t):
                            say("FAIL", "steps", f"p{i}: '{b}' used for the idea the glossary calls '{term}' (one word per idea)")
            p2 = atext
            for ap in K.get("adult_prep", []):
                if not re.search(ap["regex"], p2):
                    say("FAIL", "steps", f"adult prep step '{ap['id']}' from the spec or print notes is not {ON_ADULT}")
            if "adult_prep" not in K:
                say("WARN", "steps", "contract has no adult_prep list (every adult action in spec §7 and print_notes 'After printing' must be " + ON_ADULT + ")")
            # LESSONS 94: the contract must not ban a word that its own headings, required lines or fix rows need
            own = [(h, h) for h in ("Try it", "Try this too", "Build it", "What you need", "Needed", "Nice to have", "My results",
                                    "Grown-up check", "If it doesn't work", "Who's who", "Print files")]
            own += [(f"required line '{r.get('id')}'", r.get("regex", "")) for r in K.get("required_lines") or [] if r.get("page") not in (2, 3)]
            own += [(f"failure row '{r.get('id')}'", r.get("fix_regex") or "") for r in K.get("failure_rows") or []]
            for term, banned in (K.get("glossary") or {}).items():
                for b in banned:
                    hit = [n for n, t in own if re.search(r"(?i)\b" + re.escape(b) + r"\b", t)]
                    if hit:
                        say("FAIL", "steps", f"the contract bans '{b}' (glossary '{term}') but needs it itself: {', '.join(hit[:3])}")
            if "glossary" not in K:
                say("WARN", "steps", "contract has no glossary (one word per idea; banned synonyms)")
            sn = K.get("story_need", {})
            for su in sn.get("setups", []):
                before = " ".join(pages[: int(K.get("answer", {}).get("reveal_page", REVEAL)) - 1])
                if not re.search(su["regex"], before):
                    say("FAIL", "steps", f"'{su['id']}' is used to resolve the story but is not set up before the test")

    # ---------------------------------------------------------------- A1 mini (HUMAN_DIRECTIVES 15 and 18, 2026-11-26)
    if on("a1mini") and os.path.isdir(os.path.join(E, "cad", "out")):
        a1 = mesh.get("summary", {}).get("a1mini")
        spec_txt = open(os.path.join(E, "spec.md")).read() if os.path.exists(os.path.join(E, "spec.md")) else ""
        m = re.search(r"A1 mini: (native fit|separate version, fits kept)", spec_txt)
        old_scaled = re.search(r"A1 mini: scaled ×[0-9.]+", spec_txt)
        _new, _old = os.path.join(E, "cad", "out", "bed_180mm"), os.path.join(E, "cad", "out", "a1mini")
        pj = load(os.path.join(_old if (os.path.isdir(_old) and not os.path.isdir(_new)) else _new, "plates.json")) or {}
        if not a1:
            say("FAIL", "a1mini", "check_mesh.json has no A1 mini check: re-run tools/cad_check.py")
        elif not pj:
            say("FAIL", "a1mini", "no A1 mini plate layouts: run tools/a1mini.py " + item)
        else:
            want = "A1 mini: native fit" if a1.get("all_parts_fit", True) else "A1 mini: separate version, fits kept"
            if old_scaled:
                say("FAIL", "a1mini", f"spec says '{old_scaled.group(0)}': scaled meshes are no longer allowed (HUMAN_DIRECTIVES 18)")
            if not a1.get("all_parts_fit", True) and not a1.get("version_ok"):
                say("FAIL", "a1mini", "the separate A1 mini version fails its check (a part over 180 mm or a fit off its native value): "
                    + "; ".join(a1.get("problems", [])))
            if pj.get("spec_line") != want:
                say("FAIL", "a1mini", f"plates in cad/out/a1mini/ say '{pj.get('spec_line')}' but the parts need '{want}': re-run tools/a1mini.py")
            if not m:
                say("FAIL", "a1mini", f"spec has no '{want}' line")
            elif m.group(0) != want:
                say("FAIL", "a1mini", f"spec says '{m.group(0)}' but the parts need '{want}'")
            note = re.search(r"A1 mini", open(story).read()) if os.path.exists(story) else None
            if os.path.exists(story) and not note:
                say("FAIL", "a1mini", "the booklet's printing note does not mention the A1 mini plates")

    # ---------------------------------------------------------------- comic (2026-11-27 retro R1, LESSONS 7 and 30; contract episodes)
    if on("comic") and not CARD and R1 and os.path.isdir(os.path.join(C, "illustrations")):
        mk = os.path.join(C, "illustrations", "make_comic.py")
        if os.path.exists(mk):
            try:
                tree = ast.parse(open(mk, encoding="utf-8").read())
            except SyntaxError as e:
                tree = None
                say("FAIL", "comic", f"make_comic.py does not parse: {e}")
            for n in ast.walk(tree) if tree else []:
                pairs = []
                if isinstance(n, ast.Assign):
                    for t in n.targets:
                        if isinstance(t, ast.Name):
                            pairs.append((t.id, n.value))
                        elif isinstance(t, (ast.Tuple, ast.List)) and isinstance(n.value, (ast.Tuple, ast.List)) and len(t.elts) == len(n.value.elts):
                            pairs += [(e.id, v) for e, v in zip(t.elts, n.value.elts) if isinstance(e, ast.Name)]
                        elif isinstance(t, (ast.Tuple, ast.List)) and any(isinstance(e, ast.Name) and e.id == "TAIL_MAX" for e in t.elts):
                            pairs.append(("TAIL_MAX", None))
                elif isinstance(n, (ast.AnnAssign, ast.AugAssign)) and isinstance(n.target, ast.Name):
                    pairs.append((n.target.id, n.value if isinstance(n, ast.AnnAssign) else None))
                for name, val in pairs:
                    if name != "TAIL_MAX":
                        continue
                    try:
                        v = float(ast.literal_eval(val)) if val is not None else None
                    except Exception:
                        v = None
                    if v is None or v > 0.9:
                        say("FAIL", "comic", f"make_comic.py:{n.lineno} sets TAIL_MAX to {v if v is not None else 'a value precheck cannot read'} (limit 0.9 face radii; never loosen the tail lint)")
        import xml.etree.ElementTree as ET

        def _num(s, d=0.0):
            m = re.match(r"\s*(-?[\d.]+)", str(s or ""))
            return float(m.group(1)) if m else d

        def _tscale(tf):
            k = 1.0
            for fn, a in re.findall(r"(\w+)\s*\(([^)]*)\)", tf or ""):
                v = [float(x) for x in re.findall(r"-?[\d.]+(?:e-?\d+)?", a)]
                if fn == "scale" and v:
                    k *= (abs(v[0] * (v[1] if len(v) > 1 else v[0]))) ** 0.5
                elif fn == "matrix" and len(v) >= 4:
                    k *= abs(v[0] * v[3] - v[1] * v[2]) ** 0.5
            return k

        MIN_PT = 12.8   # 10 pt at the lowest bilingual layout scale 0.78 (BUILDER 1.6)
        for fp in sorted(glob.glob(os.path.join(C, "illustrations", "comic-*.svg"))):
            try:
                root = ET.parse(fp).getroot()
            except Exception as e:
                say("FAIL", "comic", f"{os.path.basename(fp)} does not parse as XML: {e}")
                continue
            tag = lambda el: el.tag.split("}")[-1]
            vb = [float(x) for x in re.split(r"[\s,]+", root.get("viewBox", "").strip())] if root.get("viewBox") else None
            k0 = (_num(root.get("width")) / vb[2]) if vb and _num(root.get("width")) and str(root.get("width")).endswith("mm") else 1.0
            bad = []

            def walk(el, k):
                prev = None
                for ch in list(el):
                    t = tag(ch)
                    kk = k * _tscale(ch.get("transform"))
                    if t == "svg" and ch.get("viewBox") and ch.get("width"):
                        v = [float(x) for x in re.split(r"[\s,]+", ch.get("viewBox").strip())]
                        kk *= _num(ch.get("width")) / v[2] if v[2] else 1.0
                    if t == "text":
                        made = False
                        if prev is not None and tag(prev) == "rect" and prev.get("fill") in ("#ffffff", "#fff1c2") and ch.get("font-weight") == "600":
                            made = True    # bubble (white rect) or caption (yellow box) text, tools/comic.py
                        if ch.get("font-weight") == "900" and ch.get("paint-order") == "stroke" and (ch.get("transform") or "").startswith("rotate("):
                            made = True    # fx text, tools/comic.py
                        words = "".join(ch.itertext()).strip()
                        pt = _num(ch.get("font-size"), 0) * kk * 72 / 25.4
                        if not made and words and pt < MIN_PT - 0.005:
                            bad.append((round(pt, 1), words[:30]))
                        if made:
                            continue       # keep prev on the box so every line of a bubble or caption counts
                    else:
                        walk(ch, kk)
                    prev = ch

            walk(root, k0)
            for pt, w in bad[:6]:
                say("FAIL", "comic", f"{os.path.basename(fp)}: text drawn into the art (not a bubble, caption or fx) at {pt} pt < {MIN_PT} pt: '{w}' (BUILDER 1.6; 10 pt at the bilingual scale 0.78)")
            if len(bad) > 6:
                say("FAIL", "comic", f"{os.path.basename(fp)}: … and {len(bad) - 6} more in-art texts under {MIN_PT} pt")

    # ---------------------------------------------------------------- free (lesson 90, run 9)
    # English pages 2 and 3 (the grown-up check) leave at least 8 % of the 267 mm free: every unit there is a safety
    # unit with an 85 % floor and Italian runs about 10 % longer (BI-3, BI-4, CH-2 it page 3 overflowed).
    if on("free") and os.path.exists(pdf) and len(ADULT) == 2 and _IDS.strict_r9(item):
        try:
            import fitz, page_skeleton as PS
            doc = fitz.open(pdf)
            for n in ADULT:
                if n <= len(doc):
                    used = PS.ink(doc[n - 1])[0] - PS.TOP
                    free = 100 * (PS.USABLE - used) / PS.USABLE
                    if free < 8:
                        say("WARN", "free", f"page {n} has {free:.1f} % free height ({used:.1f} of 267 mm used): leave at least 8 % for the Italian edition (lesson 90)")
        except Exception as e:  # never stop the check on a measuring error
            say("WARN", "free", f"pages 2-3 free height not measured: {e}")

    # ---------------------------------------------------------------- status
    if on("status"):
        st = load(os.path.join(E, "status.json")) or {}
        steps = st.get("steps", {})
        def state(k):
            v = steps.get(k)
            return v.get("state") if isinstance(v, dict) else v
        if os.path.exists(pdf) and state("render") != "done":
            say("WARN", "status", "PDF exists but status.json render is not 'done'")
        ck = (st.get("checksums") or {}).get("pdf")
        if ck and os.path.exists(pdf) and ck != hashlib.sha256(open(pdf, "rb").read()).hexdigest():
            say("WARN", "status", "status.json checksum is not the current PDF")

    fails = [o for o in OUT if o[0] == "FAIL"]
    warns = [o for o in OUT if o[0] == "WARN"]
    if "--json" in sys.argv:
        print(json.dumps([{"level": l, "group": g, "msg": m} for l, g, m in OUT], indent=1))
    else:
        for l, g, m in OUT:
            print(f"{l:4} {g:9} {m}")
    print(f"PRECHECK {'FAIL' if fails else 'PASS'} — {len(fails)} fail, {len(warns)} warn")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
