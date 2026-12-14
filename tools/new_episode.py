#!/usr/bin/env python3
"""Start a new episode: write the skeleton a contributor fills in. Never invents content.

  P=.venv/bin/python; $P tools/new_episode.py <ID> --title "<title>" [--week N --place "<place>"]
  make new-episode EP=<ID> TITLE="<title>"

The id must already be listed in design/topic_codes.yaml (add it there first; codes are frozen once used) and must
not exist yet (no experiments/<ID>/ and no content/<ID>/). Writes:
  experiments/<ID>/spec.md            from experiments/SPEC_TEMPLATE.md (id, code, title, tier, week filled in)
  experiments/<ID>/status.json        status "planned" (a skeleton: nothing written yet; tools read it as not built)
  experiments/<ID>/cad/<module>.py    stub: module name from tools/ids.py, functions that raise NotImplementedError
  content/<ID>/premise.md             stub with TODO lines
  content/<ID>/story.md               stub with the 14 page markers of design/BOOKLET_TEMPLATE.md and TODO lines
It does NOT register the episode in the journey map or the index; it prints what to do instead.
"""
import argparse, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import ids  # noqa: E402

# The stages of a new episode. CONTRIBUTING.md section 5 has the same table; tools/test_gate.py fails when they differ.
STAGES = [
    ("1. spec, premise, contract", "`experiments/STAGE1_SPEC_CONTRACT_BRIEF.md` (template `experiments/SPEC_TEMPLATE.md`)"),
    ("2A. CAD and print notes", "`experiments/STAGE2A_CAD_BRIEF.md`"),
    ("2B. story script, parallel to 2A", "`experiments/STAGE2B_STORY_BRIEF.md`"),
    ("2C. script review", "`experiments/SCRIPT_REVIEW_BRIEF.md`"),
    ("3. illustrations, layout, render", "`experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md`"),
    ("4. pre-review", "`experiments/PREREVIEW_BRIEF.md`"),
    ("5. judging", "skill `run-judging`"),
]


def stage_table():
    return "| stage | brief |\n|---|---|\n" + "".join(f"| {a} | {b} |\n" for a, b in STAGES)


# page markers of a 14-page booklet (tools/booklet_format.py: DEFAULT_PAGES 14; design/BOOKLET_TEMPLATE.md)
PAGES = [
    ("cover", "cover: adventure line, title, cover picture, Explorer's Question, facts"),
    ("bom adult", "What you need (who's who, printed parts, Needed / Nice to have) + Grown-up check, start"),
    ("bom adult adult2", "Grown-up check, continued, ending with Ask, don't tell"),
    ("comic", "comic part 1, panels 1-4"),
    ("comic", "comic part 1, panels 5-8"),
    ("comic", "comic part 1, panels 9-12 + Guess first!"),
    ("build", "Build it"),
    ("build", "Try it"),
    ("build", "Keep going / If it doesn't work"),
    ("build", "What did you find? + Logbook 9-12 + What to expect (grown-up)"),
    ("comic", "comic part 2, panels 13-16"),
    ("comic", "comic part 2, panels 17-20 + Next Pull"),
    ("finish", "Well done + mark the map; the science"),
    ("life", "Everyday life (4 tiles) + the activity"),
]

CAD_STUB = '''#!/usr/bin/env python3
"""{id} {title}: parametric parts (build123d). SKELETON: nothing is designed yet.

Follow experiments/STAGE2A_CAD_BRIEF.md and CONTRIBUTING.md (section 5, stage 2A), read experiments/MC-1/cad/mc_1.py as the
reference. Every dimension that sets a fit, a clearance, a wall or a travel is a named module-level constant with its
fit class in a comment. Run:  .venv/bin/python experiments/{id}/cad/{mod}.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools"))
# from cadlib import export_part, stroke_text   # noqa: E402  (export every part with export_part; never Text())

# ---------------- parameters (mm) ----------------
# TODO: one named constant per fit (press -0.05..+0.10, location +0.15..+0.25, free +0.35..+0.50), one adjustable
# feature per fit (S/M/L variants 0.15 mm apart), the variant letter cut with stroke_text().


def parts():
    """Return {{part name: build123d shape}}, each modelled in its print orientation (flat on the bed, no supports)."""
    raise NotImplementedError("TODO: build every printed part; names and counts equal contract.json (STAGE2A_CAD_BRIEF section 1)")


def assembly_checks():
    """Asserts that the parts assemble, at nominal and at +/-0.15 mm; return the numbers the booklet quotes."""
    raise NotImplementedError("TODO: assert every mating pair, hole, snap strain and household-item range (STAGE2A_CAD_BRIEF section 2)")


# Only if a part is longer than 180 mm (STAGE2A_CAD_BRIEF section 3, 'A1 mini version'); otherwise delete both:
# A1MINI_FITS = [{{"name": "...", "native_mm": 0.0, "meets": "bought: ...", "measure": None}}]
# def a1mini_build(target_mm=180.0): ...


if __name__ == "__main__":
    checks = assembly_checks()
    print("assembly checks:", checks)
    # TODO: write cad/oracle.json (every number the booklet tells the adult to expect) and export every part:
    #   for name, shape in parts().items(): export_part(shape, os.path.join(HERE, "out"), name)
'''


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("id")
    ap.add_argument("--title", required=True, help="child-facing title, no trademarks")
    ap.add_argument("--week", type=int, help="Core only: the week of the station")
    ap.add_argument("--place", help="the place of the adventure (cover line), e.g. 'The Rooftop'")
    a = ap.parse_args()
    i = a.id
    if not ids.is_id(i, known=False):
        sys.exit(f"new_episode: '{i}' is not an id shape (topic code, '-' or '+', number: MC-9, MC+7)")
    if not ids.is_id(i):
        sys.exit(f"new_episode: '{i}' is not in design/topic_codes.yaml. Add it there first, under `experiments:`, as "
                 f"`{i}: {{was: null, topic: {i[:2]}, tier: core|optional, station: <n> or branches_from: <core id>, row: R..}}` "
                 "(codes are frozen once used; see design/TOPIC_CODES.md), then run this again.")
    E, C = os.path.join(ROOT, "experiments", i), os.path.join(ROOT, "content", i)
    for p in (E, C):
        if os.path.exists(p):
            sys.exit(f"new_episode: {os.path.relpath(p, ROOT)} already exists; nothing written")
    if not a.title.strip():
        sys.exit("new_episode: --title must not be empty")
    tier = ids.tier(i)
    week = a.week if a.week is not None else (ids.week(i) if tier == "core" else None)
    mod = ids.module(i)
    title = a.title.strip().replace('"', "'")

    spec = open(os.path.join(ROOT, "experiments", "SPEC_TEMPLATE.md"), encoding="utf-8").read()
    spec = spec.replace("exp_id: <id>", f"exp_id: {i}").replace("code: XX-n ", f"code: {i} ")
    spec = spec.replace('title: ""   ', f'title: "{title}"', 1) if 'title: ""   ' in spec else spec.replace('title: ""', f'title: "{title}"', 1)
    spec = spec.replace("tier: core | optional", f"tier: {tier}")
    if tier == "core" and week is not None:
        spec = spec.replace("week: 0 ", f"week: {week} ", 1)
    elif tier == "optional":
        spec = spec.replace("week: 0 ", "week: null ", 1)
        if ids.branches_from(i):
            spec = spec.replace("branches_from: <id>", f"branches_from: {ids.branches_from(i)}", 1)
    if tier == "core":
        spec = spec.replace("branches_from: <id>", "branches_from: null", 1)
    spec = spec.replace("<id>", i)

    status = {"exp": i, "tier": tier, "batch": None, "status": "planned",
              "steps": {k: "pending" for k in ("spec", "premise", "cad", "content", "render", "gate", "panel")},
              "checksums": {}}
    place = a.place or "TODO: place"
    premise = (f"# {i} — {title} · premise\n\n"
               f"**TODO: arc, place ({place}), week {week if week is not None else '-'}, band, difficulty, tier {tier}**\n\n"
               "<!-- TODO: write every section by experiments/STAGE1_SPEC_CONTRACT_BRIEF.md (model: "
               "content/MS-1/premise.md): Hook, Explorer's Question, Prediction Moment, Build, Expected failure and retry, "
               "Why it works, Try this too, Story Return, Stamp Moment, Next Pull. Nothing here is written yet. -->\n\n"
               "**Hook.** TODO\n\n**Explorer's Question:** TODO\n")
    front = (f'---\nreading_scope: all-read-aloud\nexp_id: {i}\ntitle: "{title}"\nband: [6-8, 9-12]\ntier: {tier}\n'
             + (f"week: {week}\n" if week is not None else "")
             + "difficulty: 1\nsession_minutes: {6-8: 45, 9-12: 60}\npages:\n"
             + "".join(f'  {n}: "{d}"\n' for n, (_, d) in enumerate(PAGES, 1)) + "---\n\n")
    adv = ids.info(i).get("station") or "TODO"   # the station ordinal of design/topic_codes.yaml (cover 'Adventure N')
    body = ""
    for n, (mk, desc) in enumerate(PAGES, 1):
        body += f"+++ page {mk}\n\n"
        if n == 1:
            body += f'<p class="adv">Adventure {adv} · {place} · {i}</p>\n\n# {title}\n\n'
        body += (f"<!-- TODO page {n}: {desc}. Follow design/BOOKLET_TEMPLATE.md and experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md "
                 "(after the script of experiments/STAGE2B_STORY_BRIEF.md). -->\n\n")
    os.makedirs(os.path.join(E, "cad"))
    os.makedirs(C)
    w = lambda p, t: open(p, "w", encoding="utf-8").write(t)
    w(os.path.join(E, "spec.md"), spec)
    w(os.path.join(E, "status.json"), json.dumps(status, indent=1) + "\n")
    w(os.path.join(E, "cad", mod + ".py"), CAD_STUB.format(id=i, title=title, mod=mod))
    w(os.path.join(C, "premise.md"), premise)
    w(os.path.join(C, "story.md"), front + body)

    print(f"created {i} ({tier}{', week %s' % week if week is not None else ''}):")
    for p in ("experiments/%s/spec.md", "experiments/%s/status.json", "experiments/%s/cad/" + mod + ".py",
              "content/%s/premise.md", "content/%s/story.md"):
        print("  " + p % i)
    print("\nNext steps: the stages of CONTRIBUTING.md section 5, in order (one agent or fresh context per stage):")
    for a, b in STAGES:
        print(f"  {a}: {b.replace('`', '')}")
    print(f"""Between stages: make cad EP={i} and make cad-check EP={i} after 2A; make build EP={i} then make check EP={i}
after 3; make judge-plan EP={i} before each round. Status stays "planned" until the spec and premise are written
(then "prepared"). Not done by this tool (register by hand, in a reviewed change):
  - content/map/stations.yaml (Core: the station with week and arc) or experiments/selection.json (journey order)
  - the index: .venv/bin/python tools/build_index.py, and tools/journey.py / tools/build_map.py for the map""")

if __name__ == "__main__":
    checks = assembly_checks()
    print("assembly checks:", checks)
    # TODO: write cad/oracle.json (every number the booklet tells the adult to expect) and export every part:
    #   for name, shape in parts().items(): export_part(shape, os.path.join(HERE, "out"), name)
'''


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("id")
    ap.add_argument("--title", required=True, help="child-facing title, no trademarks")
    ap.add_argument("--week", type=int, help="Core only: the week of the station")
    ap.add_argument("--place", help="the place of the adventure (cover line), e.g. 'The Rooftop'")
    a = ap.parse_args()
    i = a.id
    if not ids.is_id(i, known=False):
        sys.exit(f"new_episode: '{i}' is not an id shape (topic code, '-' or '+', number: MC-9, MC+7)")
    if not ids.is_id(i):
        sys.exit(f"new_episode: '{i}' is not in design/topic_codes.yaml. Add it there first, under `experiments:`, as "
                 f"`{i}: {{was: null, topic: {i[:2]}, tier: core|optional, station: <n> or branches_from: <core id>, row: R..}}` "
                 "(codes are frozen once used; see design/TOPIC_CODES.md), then run this again.")
    E, C = os.path.join(ROOT, "experiments", i), os.path.join(ROOT, "content", i)
    for p in (E, C):
        if os.path.exists(p):
            sys.exit(f"new_episode: {os.path.relpath(p, ROOT)} already exists; nothing written")
    if not a.title.strip():
        sys.exit("new_episode: --title must not be empty")
    tier = ids.tier(i)
    week = a.week if a.week is not None else (ids.week(i) if tier == "core" else None)
    mod = ids.module(i)
    title = a.title.strip().replace('"', "'")

    spec = open(os.path.join(ROOT, "experiments", "SPEC_TEMPLATE.md"), encoding="utf-8").read()
    spec = spec.replace("exp_id: <id>", f"exp_id: {i}").replace("code: XX-n ", f"code: {i} ")
    spec = spec.replace('title: ""   ', f'title: "{title}"', 1) if 'title: ""   ' in spec else spec.replace('title: ""', f'title: "{title}"', 1)
    spec = spec.replace("tier: core | optional", f"tier: {tier}")
    if tier == "core" and week is not None:
        spec = spec.replace("week: 0 ", f"week: {week} ", 1)
    elif tier == "optional":
        spec = spec.replace("week: 0 ", "week: null ", 1)
        if ids.branches_from(i):
            spec = spec.replace("branches_from: <id>", f"branches_from: {ids.branches_from(i)}", 1)
    if tier == "core":
        spec = spec.replace("branches_from: <id>", "branches_from: null", 1)
    spec = spec.replace("<id>", i)

    status = {"exp": i, "tier": tier, "batch": None, "status": "planned",
              "steps": {k: "pending" for k in ("spec", "premise", "cad", "content", "render", "gate", "panel")},
              "checksums": {}}
    place = a.place or "TODO: place"
    premise = (f"# {i} — {title} · premise\n\n"
               f"**TODO: arc, place ({place}), week {week if week is not None else '-'}, band, difficulty, tier {tier}**\n\n"
               "<!-- TODO: write every section by experiments/STAGE1_SPEC_CONTRACT_BRIEF.md (model: "
               "content/MS-1/premise.md): Hook, Explorer's Question, Prediction Moment, Build, Expected failure and retry, "
               "Why it works, Try this too, Story Return, Stamp Moment, Next Pull. Nothing here is written yet. -->\n\n"
               "**Hook.** TODO\n\n**Explorer's Question:** TODO\n")
    front = (f'---\nreading_scope: all-read-aloud\nexp_id: {i}\ntitle: "{title}"\nband: [6-8, 9-12]\ntier: {tier}\n'
             + (f"week: {week}\n" if week is not None else "")
             + "difficulty: 1\nsession_minutes: {6-8: 45, 9-12: 60}\npages:\n"
             + "".join(f'  {n}: "{d}"\n' for n, (_, d) in enumerate(PAGES, 1)) + "---\n\n")
    adv = ids.info(i).get("station") or "TODO"   # the station ordinal of design/topic_codes.yaml (cover 'Adventure N')
    body = ""
    for n, (mk, desc) in enumerate(PAGES, 1):
        body += f"+++ page {mk}\n\n"
        if n == 1:
            body += f'<p class="adv">Adventure {adv} · {place} · {i}</p>\n\n# {title}\n\n'
        body += (f"<!-- TODO page {n}: {desc}. Follow design/BOOKLET_TEMPLATE.md and experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md "
                 "(after the script of experiments/STAGE2B_STORY_BRIEF.md). -->\n\n")
    os.makedirs(os.path.join(E, "cad"))
    os.makedirs(C)
    w = lambda p, t: open(p, "w", encoding="utf-8").write(t)
    w(os.path.join(E, "spec.md"), spec)
    w(os.path.join(E, "status.json"), json.dumps(status, indent=1) + "\n")
    w(os.path.join(E, "cad", mod + ".py"), CAD_STUB.format(id=i, title=title, mod=mod))
    w(os.path.join(C, "premise.md"), premise)
    w(os.path.join(C, "story.md"), front + body)

    print(f"created {i} ({tier}{', week %s' % week if week is not None else ''}):")
    for p in ("experiments/%s/spec.md", "experiments/%s/status.json", "experiments/%s/cad/" + mod + ".py",
              "content/%s/premise.md", "content/%s/story.md"):
        print("  " + p % i)
    print(f"""
Next steps, in this order (each brief names the checks):
  1. experiments/{i}/spec.md: fill every section (experiments/SPEC_TEMPLATE.md, design/GUIDANCE.md, experiments/BUILDER_BRIEF.md)
  2. content/{i}/premise.md and experiments/{i}/contract.json (experiments/STAGE1_SPEC_CONTRACT_BRIEF.md)
  3. CAD: experiments/{i}/cad/{mod}.py (experiments/STAGE2A_CAD_BRIEF.md, CONTRIBUTING.md section 5, stage 2A); then
       make cad EP={i}; make cad-check EP={i}
  4. script content/{i}/script.md (experiments/STAGE2B_STORY_BRIEF.md), then story.md and figures
     (design/BOOKLET_TEMPLATE.md, experiments/STAGE3_ILLUSTRATION_LAYOUT_BRIEF.md)
  5. make build EP={i}; make check EP={i}; make judge-plan EP={i}
Not done by this tool (register by hand, in a reviewed change):
  - content/map/stations.yaml (Core: the station with week and arc) or experiments/selection.json (journey order)
  - the index: .venv/bin/python tools/build_index.py, and tools/journey.py / tools/build_map.py for the map""")


if __name__ == "__main__":
    main()
