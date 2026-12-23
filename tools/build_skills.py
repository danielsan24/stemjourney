#!/usr/bin/env python3
"""Build the agent skills in skills/ and their harness links (publish decisions 9, 15, 16).

  build_skills.py            write the generated judge skills and the links .agents/skills/<name>, .claude/skills/<name>
  build_skills.py --check    write nothing; exit 1 when a generated file differs from what the sources give, a rubric
                             block is not byte for byte its source section, a SKILL.md has invalid front matter, a path
                             a skill names does not exist (and is not marked as built by a named command), a relative
                             link does not resolve, or a harness link is missing or broken

Generated (never edit by hand; change the source in a change of its own and run `make skills`):
  skills/judge-<letter>-<dimension>/SKILL.md            one per judge of judges/JUDGES.md (15)
  skills/judge-<letter>-<dimension>/references/scoring.md  the general rules of judges/JUDGES.md, the same in every judge skill
  skills/judge-l10n-delta/SKILL.md                      judges/JUDGES_L10N.md, whole
  skills/judge-l10n-delta/references/scoring.md, references/english-rubrics.md (D, E, F, N, Q, R)
Hand-written (validated only): every other skills/<name>/SKILL.md.

Sources: judges/JUDGES.md, judges/JUDGES_L10N.md, judges/pass_lines.yaml, locales/locales.yaml; the input lists below
follow judges/JUDGES.md "Which judges see what" and tools/judge_prompt.py, with the paths of this repository.
Python 3.12, PyYAML. No network.
"""
import glob
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
LINK_DIRS = (".agents/skills", ".claude/skills")
OPEN = "<!-- generated from {src}: do not edit -->"
CLOSE = "<!-- end of generated text -->"
EXAMPLE = {"<id>": "LO-2", "<ID>": "LO-2", "<locale>": "it-IT", "<lang>": "it", "<n>": "1", "<N>": "1",
           "<letter>": "F", "<name>": "run-judging", "<paper>": "pdf-a4"}


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8", newline="") as f:
        return f.read()


def sections(rel):
    """[(heading line without '## ', exact text from the heading to the line before the next '## ' heading)]"""
    text = read(rel)
    starts = [m.start() for m in re.finditer(r"(?m)^## ", text)]
    out = []
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else len(text)
        out.append((text[s + 3:text.index("\n", s)], text[s:e]))
    return out


def block(src, text):
    return f"{OPEN.format(src=src)}\n{text.rstrip(chr(10))}\n{CLOSE}\n"


# ----------------------------------------------------------------------------------------------------- the judges
JUDGES_MD = "judges/JUDGES.md"
JUDGE_RX = re.compile(r"^([A-Z]) — (.+)$")
GENERAL = ("0. How to use this file", "Added checks", "Gate", "Pass rule", "Rounds", "Cards", "Which judges see what")
VIEW_ALL = set("FDQR")          # tools/gate.py VIEW_ALL: pages_viewed must name every page image
VIEW_HARD = set("DQR")          # "✓ viewed" in the table; tools/judge_prompt.py: a verdict that names no PNG is invalid

B_PDF = ("dist/pdf-a4/<id>.pdf", "the rendered booklet", "make build EP=<id>", False)
B_PNG = ("dist/preview/<id>/page-*.png", "the page images, one PNG per page", "make build EP=<id>", True)
PARTS = ("experiments/<id>/cad/out/preview/*.png", "the part previews rendered from the CAD", "make cad EP=<id>", True)
SPEC = ("experiments/<id>/spec.md", "the spec", None, False)
STORY = ("content/<id>/story.md", "the booklet source", None, False)
PREMISE = ("content/<id>/premise.md", "the premise", None, False)
BIBLE = ("design/STORY_BIBLE.md", "the cast and the world", None, False)
COMP = ("design/comparison_set.md", "the distinctiveness comparison set", None, False)
JOURNEY = ("design/JOURNEY.md", "the year's journey", None, False)
STATIONS = ("content/map/stations.yaml", "the map stations", None, False)
CAD = ("experiments/<id>/cad/", "CAD sources (`*.py`), `parts.json`, `features.json`, `check_mesh.json`, `print_notes.md`", None, False)
NOTES = ("experiments/<id>/cad/print_notes.md", "print settings, time, grams, orientation", None, False)
EXPECTED = ("experiments/<id>/expected.md", "expected-result model, when the episode has one", None, False)
INPUTS = {
    "A": [SPEC, CAD, ("experiments/<id>/cad/out/", "the exported meshes and the A1 mini plates `cad/out/a1mini/`", "make cad EP=<id>", False),
          ("make cad-check EP=<id>", "its printed output: the mesh checks of every part (run it, read what it prints)", "make cad-check EP=<id>", False),
          ("print/compatibility.md", "the target printers", None, False), ("print/a1mini.md", "the 180 mm bed", None, False),
          ("tools/a1mini.py", "the A1 mini figures", None, False), ("print/fit_coupon/print_notes.md", "the fit-gauge coupon", None, False)],
    "B": [SPEC, ("experiments/<id>/topups.csv", "the episode's top-ups, when the file exists", None, False),
          ("release/topup_ledger.csv", "the year's top-up ledger", None, False), B_PDF, B_PNG],
    "C": [SPEC, PREMISE, B_PDF, B_PNG],
    "D": [B_PDF, B_PNG, BIBLE, COMP, ("design/style/assets.svg", "the style assets", None, False),
          ("design/style/contact_sheet.png", "the style contact sheet", None, True), ("design/style/style_test.md", "the style test", None, False)],
    "E": [B_PDF, B_PNG, STORY, BIBLE, COMP],
    "F": [SPEC, CAD, STORY, B_PDF, B_PNG, ("experiments/<id>/bom.md", "the BOM, when the file exists", None, False)],
    "G": [SPEC, STORY, B_PDF, B_PNG],
    "H": [SPEC, PREMISE, STORY, B_PDF, B_PNG, JOURNEY, STATIONS, ("content/map/journey_map.svg", "the map", None, False)],
    "K": [SPEC, CAD, PARTS, B_PDF, EXPECTED],
    "L": [("experiments/<id>/", "every file of the episode", None, False), ("content/<id>/", "every file of the episode", None, False),
          B_PDF, BIBLE, COMP, ("NOTICE.md", "third-party items", None, False), ("research/url_ledger.csv", "the sources fetched", None, False),
          ("LICENSE", "the licence", None, False), (".gitignore", "what is never published", None, False)],
    "M": [SPEC, STORY, PREMISE, B_PNG, EXPECTED],
    "N": [SPEC, NOTES, B_PDF, STORY, B_PNG],
    "P": [SPEC, STORY, PREMISE, B_PDF, B_PNG, JOURNEY, STATIONS, ("experiments/selection.json", "the Core and Optional selection", None, False),
          ("release/INDEX.md", "the index of episodes", None, False)],
    "Q": [PARTS, B_PNG, SPEC, CAD, STORY, ("content/<id>/illustrations/*.svg", "the figure sources", None, False),
          ("design/style/assets.svg", "the style assets", None, False)],
    "R": [B_PDF, B_PNG, SPEC, STORY, BIBLE, ("templates/booklet-*.css", "the booklet templates (read only)", None, False)],
}
COMMON = [("design/GUIDANCE.md", "the project guidance (every judge)", None, False),
          ("design/BOOKLET_TEMPLATE.md", "the booklet page plan (you may read it)", None, False),
          ("design/PAGE12_ROTATION.md", "the activity-page rotation (you may read it)", None, False)]


def slug(title):
    t = re.sub(r"\(.*?\)", "", title)
    t = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    return "-".join(w for w in t.split("-") if w and not w.isdigit())


def judges():
    out = []
    for head, text in sections(JUDGES_MD):
        m = JUDGE_RX.match(head)
        if m:
            out.append((m.group(1), m.group(2), text))
    return out


def pass_block(key):
    """the raw lines of the `key:` block of judges/pass_lines.yaml"""
    lines, out, on = read("judges/pass_lines.yaml").splitlines(), [], False
    for ln in lines:
        if re.match(rf"^{key}:", ln):
            on = True
        elif on and re.match(r"^\S", ln):
            break
        if on:
            out.append(ln)
    while out and not out[-1].strip():
        out.pop()
    return "\n".join(out)


def english_line(letter):
    e = yaml.safe_load(read("judges/pass_lines.yaml"))["english"]
    if letter in e["checklist"]:
        return f"{e['checklist'][letter]} (a checklist: 5 when every item passes, else 1; never waived)"
    if letter in e["advisory"]:
        return (f"{e['advisory'][letter]} or more (`advisory`); {e['default']} for the booklets listed in `legacy_all_at_4`. "
                "A row of yours about safety or a wrong instruction is blocking whatever the score")
    return f"{e['default']} or more (`default`); a 3 passes only through the closing check (`closing_check`), never for the booklets in `legacy_all_at_4`"


def card_line(letter):
    """the line of a judge of the card panel (pass_lines.yaml `cards`); nothing for a judge that is not on it"""
    c = yaml.safe_load(read("judges/pass_lines.yaml"))["cards"]
    if letter not in c["panel"]:
        return "You do not judge cards (Optional episodes, `cards:` in the same file).\n"
    return (f"On a card (Optional episode, block `cards:`) your line is {c['checklist'].get(letter, c['default'])}, and an input that a card "
            "does not have (`premise.md`, the cast) is not missing.\n")


def fmt_inputs(items):
    out = []
    for path, what, built, view in items:
        p = f"`{path}`" if not path.startswith("make ") else f"the output of `{path}`"
        s = f"- {p}: {what}."
        if built and not path.startswith("make "):
            s += f" Built by `{built}` (not in the repository)."
        if view:
            s += " **View every image.**"
        out.append(s)
    return "\n".join(out)


def builds(items):
    cmds = []
    for _, _, b, _ in items:
        if b and b not in cmds:
            cmds.append(b)
    return cmds


def judge_skill(letter, title, text):
    name = f"judge-{letter.lower()}-{slug(title)}"
    short = re.sub(r"\s*\(.*?\)", "", title)
    items = COMMON + INPUTS[letter]
    cmds = builds(items)
    view = [p for p, _, _, v in items if v]
    checklist = letter in "FL"
    desc = (f"Judge {letter} ({short}) of the StemJourney English judging panel: scores one episode on {short.lower()} "
            f"against its rubric in judges/JUDGES.md and writes one verdict JSON with its judged_hash. Use when a judging "
            f"round, tools/judge_plan.py or the run-judging skill calls for judge {letter} on an episode, or when asked for "
            f"an independent {short.lower()} review of a booklet. It judges only; it never fixes.")
    view_rule = ("Open every image listed below as an image, with your image-reading tool, and name each file you looked at "
                 "in `evidence`. Never infer what a page or a part looks like from `story.md`, an SVG source, a file name "
                 "or a caption. If you cannot view images, stop and report that judge " + letter + " cannot run here.")
    if letter in VIEW_HARD:
        view_rule += " A verdict of yours that does not name every image it compared is invalid."
    if letter in VIEW_ALL:
        view_rule += (" Open **every** page image `dist/preview/<id>/page-<n>.png`, page 1 to the last, one by one, as an "
                      "image (reading the PDF's text is not viewing), and list each file in `pages_viewed`. `make gate` "
                      "reports MALFORMED when `pages_viewed` names fewer page images than the booklet has pages. The list "
                      "is your own statement: list only images you opened.")
    example = ('{"judge": "%s", "item": "<id>", "round": <n>, "score": %s,\n'
               ' "evidence": ["what you saw, with file and page or section"],\n'
               ' "blocking_fixes": ["file + section or page + the exact change"],\n'
               ' "non_blocking": [],\n'
               ' "judged_hash": "<the 64 hex characters printed by tools/gate.py hash <id>>",%s\n'
               ' "confidence": "high|med|low"%s}') % (letter, "5" if checklist else "4",
                                                    '\n "pages_viewed": ["dist/preview/<id>/page-1.png", "...", "dist/preview/<id>/page-<last>.png"],' if letter in VIEW_ALL else "",
                                                    ',\n "checklist": [{"item": "%s1", "result": "PASS"}]' % letter if checklist else "")
    body = f"""---
name: {name}
description: {json.dumps(desc, ensure_ascii=False)}
metadata:
  generated-by: tools/build_skills.py
  source: judges/JUDGES.md
---
# Judge {letter}: {title}

Generated by `tools/build_skills.py` from `judges/JUDGES.md` and `judges/pass_lines.yaml`. Do not edit this file:
change a source in a change of its own (never in the same change as a booklet) and run `make skills`.

You are judge {letter}, one of 15 independent judges of an episode. You score one dimension, {short.lower()}, of one
episode `<id>` (for example `MS-1`) in one round `<n>`. Run every command from the repository root.

## Rules you never break

1. **Independent.** Read only the inputs listed below and `references/scoring.md`. Never open another judge's verdict
   (`judges/verdicts/`, any round, your own earlier rounds included), `examples/judged-episode/`, the fixer's logs or
   reasoning (`judges/logs/`), the history of the episode's files, or anyone's account of an earlier round. If such
   text reaches you in your instructions, do not use it, and say so in `evidence`.
2. **You never fix.** You write exactly one file, your verdict. You change no other file, not even a typo.
3. **Images are viewed, not inferred.** {view_rule}
4. **Never invent a score.** The score is this rubric applied to these inputs. If an input cannot be built or opened,
   stop and report it: a judge that could not read its inputs is "not run", never a pass and never a guess.
5. **Conservative is correct.** When unsure, the lower anchor applies, with the reason in `evidence`.

Rule references in the rubric (`rule N`, `HUMAN_DIRECTIVES N`, `MASTER_PROMPT §N`, `LESSONS N`, `Q-NNN`, `U4.x`) are
resolved in `docs/how-this-was-made.md`. Files they name that are not in this repository (`MASTER_PROMPT.md`,
`HUMAN_DIRECTIVES.md`, `QUESTIONS.md`) are not needed: the rule you apply is the text below.

## Steps

1. Take `<id>` and `<n>` from whoever dispatched you. Working alone: `<n>` is the round on the first line of
   `make judge-plan EP=<id>`, and you judge only if `{letter}` is on its `run:` line.
2. If `.venv/` does not exist, run `make setup` once. Build what you read: {", ".join(f"`{c}`" for c in cmds) if cmds else "nothing (every input is a source file)"}.
   Then `.venv/bin/python tools/booklet_format.py <id>` prints the page plan (12, 14 or 16 pages; where the comic,
   the steps and the answer are). An Optional episode (`+` in the id) is a 4- or 6-page card: the tool prints what the
   rubric's page numbers mean there, and `references/scoring.md` "Cards" says which criteria do not apply.
3. Record the hash of what you judge: `.venv/bin/python tools/gate.py hash <id>`. Keep the 64-character line.
4. Read `references/scoring.md` (scores, the pass rule, the rounds), then your rubric at the end of this file: it is
   your letter's section of `judges/JUDGES.md`, verbatim, so you do not need to open that file.
5. Read every input below{", and view every image" if view else ""}. Answer the rubric's Questions.
6. Check every {"checklist item: one FAIL scores 1, all PASS scores 5" if checklist else "anchor criterion (5, 3, 1); the score is set by the lowest criterion reached (4 and 2 as defined in `references/scoring.md`)"}.
7. Run the hash command again. If the line changed, the files changed while you judged: start again from step 2.
8. Write the verdict (below). Reply in one line: score and number of blocking fixes.

## Inputs for episode `<id>`

{fmt_inputs(items)}

Nothing else of the repository. Paths with `*` mean every matching file.

## Pass line

Pass lines live in `judges/pass_lines.yaml` (read by `tools/gate.py`; a protected file). Its English block today:

```yaml
{pass_block("english")}
```

{card_line(letter)}For judge {letter} this gives: {english_line(letter)}. Your score follows the rubric, never the pass line.

## Verdict

Write `judges/verdicts/<id>/round-<n>/{letter}.json` (create the folder if needed). UTF-8 JSON:

```json
{example}
```

- `score`: an integer 1 to 5{"; for judge " + letter + " only 5 (every checklist item PASS) or 1 (any FAIL), with every item in `checklist`" if checklist else ""}.
- `evidence`: specific observations, each with its file and page or section{"; name every image you viewed" if view else ""}.
- `blocking_fixes`: every change needed for a 5; each names a file, a section or page, and the exact change.
  "Make it more engaging" is not a fix. `non_blocking`: minor polish (a 4 lists it here).
- `judged_hash`: the line from step 3, as printed. Never copy a hash from another verdict.
- Do not set `carried_from_round`: only `tools/judge_plan.py --write` sets it, on copies of verdicts that did not run.
- `make gate` reads this file (`docs/quality-gate.md`): it rejects a missing field, a wrong path, a stale hash or a
  score under the pass line.

## Rubric of judge {letter} (verbatim from `judges/JUDGES.md`)

{block(JUDGES_MD, text)}"""
    return name, body


def scoring_md():
    secs = dict(sections(JUDGES_MD))
    parts = ["# General rules for every judge\n",
             "Generated by `tools/build_skills.py` from `judges/JUDGES.md`; the same file is in every judge skill. Do not\n"
             "edit: change `judges/JUDGES.md` and run `make skills`. Sections: " + ", ".join(f'\"{g}\"' for g in GENERAL) + ".\n"]
    for g in GENERAL:
        head = next(h for h in secs if h == g or h.startswith(g))
        parts.append(block(JUDGES_MD, secs[head]))
    return "\n".join(parts)


# ---------------------------------------------------------------------------------------------------- the l10n panel
L10N_MD = "judges/JUDGES_L10N.md"
L10N_LETTERS = "DEFNQR"


def l10n_rubrics():
    js = {l: (t, x) for l, t, x in judges()}
    parts = ["# The English rubrics the delta panel re-uses (D, E, F, N, Q, R)\n",
             "Generated by `tools/build_skills.py` from `judges/JUDGES.md`. Do not edit. In a localized edition apply\n"
             "each one to the translated booklet and only to what the localization changed (`judges/L10N_JUDGE_BRIEF.md`).\n"]
    for l in L10N_LETTERS:
        parts.append(block(JUDGES_MD, js[l][1]))
    return "\n".join(parts)


def l10n_skill():
    text = read(L10N_MD)
    loc = yaml.safe_load(read("locales/locales.yaml"))["locales"]
    rows = "\n".join(f"| `{k}` | `{v['lang']}` | {v['edition']} | `{'pdf-letter' if v.get('paper') == 'letter' else 'pdf-a4'}` |"
                     for k, v in loc.items())
    desc = ("The StemJourney localization judging panel (judges/JUDGES_L10N.md): judge T (translation) and the English "
            "judges that re-run on a localized edition (E, F, N, R, and D, Q when the bilingual layout changed) score one "
            "episode in one locale (it-IT, fr-FR, es-ES, de-DE, en-US) and write one verdict JSON per judge. Use when a "
            "translated or revised booklet needs judging, when the gate asks for verdicts on <id>@<locale>, or when asked "
            "to review a translation. It judges only; it never fixes.")
    body = f"""---
name: judge-l10n-delta
description: {json.dumps(desc, ensure_ascii=False)}
metadata:
  generated-by: tools/build_skills.py
  source: judges/JUDGES_L10N.md
---
# Localization panel: one episode in one locale

Generated by `tools/build_skills.py` from `judges/JUDGES_L10N.md`, `judges/JUDGES.md`, `judges/pass_lines.yaml` and
`locales/locales.yaml`. Do not edit: change a source in a change of its own and run `make skills`.

One skill for the whole delta panel, because every judge in it reads the same pair of booklets and follows the same
procedure; only the rubric differs. You are given an episode `<id>`, a locale `<locale>`, a round `<n>` and one or more
judge letters. Each letter is a separate, independent verdict: when you are given several, judge them one after the
other and never let one letter's verdict decide another's. Run every command from the repository root.

## Rules you never break

1. **Independent.** Never open another judge's verdict (`judges/verdicts/`, any locale, any round),
   `examples/judged-episode/`, `judges/logs/`, or the translator's or reviser's reasoning beyond the `note` fields of
   the language file. Never change the English verdict.
2. **You never fix.** You write only your verdict files.
3. **Images are viewed, not inferred.** For F, R, D and Q open **every** page image
   `dist/<locale>/preview/<id>/page-<n>.png`, page 1 to the last, one by one, as an image (reading the PDF's text is
   not viewing), and list each file in `pages_viewed`; `make gate` reports MALFORMED when that list names fewer page
   images than the booklet has pages (the list is your own statement: list only images you opened). For T, E and N
   open every page your letter covers. Clipped labels, bubbles over faces and lost glosses show only on the image.
   Name each image you viewed in `evidence`. If you cannot view images, stop and report it.
4. **Never invent a score.** An input you cannot build or open makes the judge "not run", never a guess.
5. **Every safety finding is critical**; a weaker safety sentence makes F score 1 (rubric below).

## Before judging (the panel runs only when all hold)

- The English episode is passed (`release/INDEX.md`, status `passed`).
- `make build-locale LOCALE=<locale> EP=<id>` ends with `RESULT: OK` in `dist/<locale>/<id>.report.txt`.
- The language file `locales/<lang>/<id>.yaml` has `meta.revised: true` (not required for en-US, which has no reviser).
If one fails, stop and report it: there is nothing to judge yet.

## Steps

1. `<lang>` and the paper folder `<paper>` come from `locales/locales.yaml`:

| locale | lang | edition | paper folder |
|---|---|---|---|
{rows}

2. Which letters run. Round 1: T, E, F, N, R (bilingual and full editions), plus D and Q when
   `locales/bilingual/<id>.yaml` is new or changed; T, R and F for the en-US variant. Later rounds: the letters under
   their pass line plus F. For a pull request, `.venv/bin/python tools/gate.py check --base origin/main` prints the
   letters it requires for `<id>@<locale>`. `<n>` is one more than the highest `round-<n>` folder in
   `judges/verdicts/<locale>/<id>/` (1 when there is none).
3. If `.venv/` does not exist, run `make setup` once. Build: `make build EP=<id>` (the English booklet) and `make build-locale LOCALE=<locale> EP=<id>`.
4. Hash: `.venv/bin/python tools/gate.py hash <id> --locale <locale>`. Keep the 64-character line.
5. Read `judges/L10N_JUDGE_BRIEF.md` (what each letter reads), the rubric below, and for D, E, F, N, Q, R their English
   rubric in `references/english-rubrics.md` with the rules in `references/scoring.md`.
6. Judge, then run the hash command again; if it changed, start again from step 3.
7. Write one verdict per letter (below). Reply in one line per letter: score and number of blocking fixes.

## Inputs

- `dist/pdf-a4/<id>.pdf`: the English booklet. Built by `make build EP=<id>` (not in the repository).
- `dist/<locale>/<paper>/<id>.pdf`, the page images `dist/<locale>/preview/<id>/page-*.png` and the report
  `dist/<locale>/<id>.report.txt`. Built by `make build-locale LOCALE=<locale> EP=<id>` (not in the repository).
  **View every image your letter covers.**
- `locales/<lang>/<id>.yaml` (the language file) and `locales/_catalog/<id>.yaml` (the English units).
- `locales/glossary.csv`, `design/L10N.md`, `locales/locales.yaml`.
- `locales/bilingual/<id>.yaml` (bilingual layout; D and Q).
- `SAFETY.md` (F).
- en-US only: `locales/en-US/shared.yaml` (the word table) and `locales/en-US/<id>.yaml` (the overrides).

## Pass line

From `judges/pass_lines.yaml` (read by `tools/gate.py`; a protected file):

```yaml
{pass_block("localized")}
```

The edition of a locale is the `edition` column above. Your score follows the rubric, never the pass line.

## Verdict

Each judge writes one file per letter: `judges/verdicts/<locale>/<id>/round-<n>/<letter>.json`, for every locale,
en-US included.

**Superseded sentences (the one place this is stated).** The rubric below and the brief still name the older
Markdown form; for a pull request the JSON file above replaces them, because `make gate` reads only that file and
checks its `judged_hash` (`docs/quality-gate.md`, verdict format). The sentences it supersedes:
- `judges/JUDGES_L10N.md`, "Variant editions (en-US)": "Verdicts go to `judges/verdicts/en-US/<id>/<letter>_r<n>.md`"
  (that file is no longer written).
- `judges/JUDGES_L10N.md`, "The journey map in a locale": "verdicts `judges/verdicts/<locale>/MAP/<letter>_r<n>.md`"
  (map verdicts are not read by the gate; write them as `judges/verdicts/<locale>/MAP/round-<n>/<letter>.json` in the
  same JSON form).
- `judges/L10N_JUDGE_BRIEF.md`, "What to write": its file name and layout. Its content stays: put `SCORE` in `score`,
  `Coverage` and the findings in `evidence`, `blocking_fixes` and `non_blocking`.
The rubrics are not edited for this (they are protected and change only in their own pull request). The
`<letter>_r<n>.md` files in `examples/judged-episode/LO-2/` are history in the older form.

```json
{{"judge": "T", "item": "<id>", "locale": "<locale>", "round": <n>, "score": 4,
 "evidence": ["Coverage: pages viewed ...; units compared ...", "unit id, page, what you saw"],
 "blocking_fixes": ["unit id or page + severity + what is wrong + the target text + the fix"],
 "non_blocking": [],
 "judged_hash": "<the 64 hex characters printed by tools/gate.py hash <id> --locale <locale>>",
 "pages_viewed": ["dist/<locale>/preview/<id>/page-1.png", "...", "dist/<locale>/preview/<id>/page-<last>.png"]}}
```

`score` is an integer 1 to 5 (F: 5 or 1). `pages_viewed` is required for F, R, D and Q (every page image).
Do not set `carried_from_round` on a verdict you ran.

## Rubric (verbatim from `judges/JUDGES_L10N.md`)

{block(L10N_MD, text)}"""
    return body


# ---------------------------------------------------------------------------------------------------- generation
def generated():
    """{path relative to ROOT: content}"""
    out, sc = {}, scoring_md()
    for letter, title, text in judges():
        name, body = judge_skill(letter, title, text)
        out[f"skills/{name}/SKILL.md"] = body
        out[f"skills/{name}/references/scoring.md"] = sc
    out["skills/judge-l10n-delta/SKILL.md"] = l10n_skill()
    out["skills/judge-l10n-delta/references/scoring.md"] = sc
    out["skills/judge-l10n-delta/references/english-rubrics.md"] = l10n_rubrics()
    return out


def skill_names():
    return sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, "SKILL.md")))


def write_links():
    for ld in LINK_DIRS:
        d = os.path.join(ROOT, ld)
        os.makedirs(d, exist_ok=True)
        names = set(skill_names())
        for e in os.listdir(d):
            p = os.path.join(d, e)
            if os.path.islink(p) and e not in names:
                os.remove(p)
        for n in names:
            p = os.path.join(d, n)
            if os.path.lexists(p) and not os.path.islink(p):
                sys.exit(f"{ld}/{n} exists and is not a link: remove it (never commit a copy of a skill)")
            if os.path.islink(p) and os.readlink(p) == f"../../skills/{n}":
                continue
            if os.path.lexists(p):
                os.remove(p)
            os.symlink(f"../../skills/{n}", p)


# ---------------------------------------------------------------------------------------------------- checks
NAME_RX = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TOP = ("content/", "experiments/", "judges/", "tools/", "design/", "locales/", "templates/", "print/", "release/",
       "research/", "docs/", "examples/", "skills/", "dist/", "site/", "map/", "traces/", ".github/", "references/")
TOP_FILES = ("AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "SAFETY.md", "NOTICE.md", "LICENSE", "Makefile", ".gitignore",
             "requirements.txt", "README.md", "CHANGELOG.md")
BUILT = ("dist/", "judges/verdicts/", "judges/logs/", "scratch/", "experiments/<id>/cad/out", "experiments/LO-2/cad/out")
# Files named only as history or as not present here (the line says so); never required to exist.
# Files written after this script whose links would be a NOTE until they exist (none now: CONTRIBUTING.md exists).
PENDING = ()
ABSENT_OK = ("MASTER_PROMPT.md", "HUMAN_DIRECTIVES.md", "QUESTIONS.md", "PROGRESS.md", "workers/")


def front_matter(text):
    if not text.startswith("---\n"):
        return None, "no front matter (the file must start with '---')"
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, "front matter not closed"
    try:
        fm = yaml.safe_load(text[4:end])
    except yaml.YAMLError as e:
        return None, f"front matter is not YAML: {e}"
    if not isinstance(fm, dict):
        return None, "front matter is not a mapping"
    return fm, None


def check_front(name, text):
    errs = []
    fm, err = front_matter(text)
    if err:
        return [err]
    allowed = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
    for k in fm:
        if k not in allowed:
            errs.append(f"front matter key '{k}' is not in the open specification")
    n = fm.get("name")
    if not isinstance(n, str) or not NAME_RX.match(n) or len(n) > 64:
        errs.append(f"name {n!r}: 1-64 characters a-z, 0-9 and single hyphens")
    elif n != name:
        errs.append(f"name {n!r} differs from the folder name {name!r}")
    d = fm.get("description")
    if not isinstance(d, str) or not 1 <= len(d) <= 1024:
        errs.append("description: 1-1024 characters")
    elif not re.search(r"\bUse (only )?(when|after|it|this|for|to)\b", d):
        errs.append("description must say when to use the skill ('Use when ...')")
    if "metadata" in fm and not (isinstance(fm["metadata"], dict) and all(isinstance(v, str) for v in fm["metadata"].values())):
        errs.append("metadata must map strings to strings")
    lines = text.count("\n")
    if lines > 500:
        errs.append(f"{lines} lines: the specification asks for under 500 (move text to references/)")
    return errs


def subst(p):
    for k, v in EXAMPLE.items():
        p = p.replace(k, v)
    return p


def check_paths(rel, text, skill_dir):
    """every repository path in backticks exists (with <id> = LO-2 ...), or is built/written and the line says by what"""
    errs = []
    for ln in re.split(r"\n(?=[ \t]*(?:- |\d+\. |\|)|\n)", text):    # one list item, numbered step, table row or paragraph
        for raw in re.findall(r"`([^`\s]+)`", ln):
            p = raw.rstrip(".,:;)")
            if p.startswith("make ") or "://" in p:
                continue
            if not (p.startswith(TOP) or p in TOP_FILES or p.rstrip("/") in TOP_FILES):
                continue
            if any(p.startswith(a) or p == a for a in ABSENT_OK):
                continue
            if p.startswith(BUILT) or "/cad/out" in p:
                if not re.search(r"make |[Bb]uilt|[Ww]rite|[Ww]rote|written|tools/\S+\.py|create|[Nn]ever (open|read)|[Dd]o not (open|read)", ln):
                    errs.append(f"{rel}: `{raw}` is a built or written path, but the line names no command that makes it")
                continue
            q = subst(p)
            base = skill_dir if q.startswith("references/") else ROOT
            if q.endswith("/") and "*" not in q:
                ok = os.path.isdir(os.path.join(base, q))
            else:
                ok = bool(glob.glob(os.path.join(base, q)))
            if not ok and q in PENDING:
                print(f"NOTE {rel}: `{q}` does not exist yet (pending file)")
                continue
            if not ok and ("when the file exists" in ln or "when the episode has one" in ln or "when present" in ln):
                continue
            if not ok:
                errs.append(f"{rel}: `{raw}` does not exist (checked as {q})")
    return errs


def check_links(rel, text):
    errs = []
    base = os.path.dirname(os.path.join(ROOT, rel))
    for m in re.finditer(r"\]\(([^)\s]+)\)", text):
        t = m.group(1).split("#")[0]
        if not t or "://" in t or t.startswith("mailto:"):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(base, t))):
            if os.path.basename(t) in PENDING:
                print(f"NOTE {rel}: link ({t}) does not resolve yet (pending file)")
                continue
            errs.append(f"{rel}: link ({m.group(1)}) does not resolve")
    return errs


def check_blocks(rel, text):
    """every generated block is byte for byte a section of its source"""
    errs, n = [], 0
    for m in re.finditer(r"<!-- generated from (\S+): do not edit -->\n(.*?)\n" + re.escape(CLOSE), text, re.S):
        src, got = m.group(1), m.group(2)
        # a block is the source section exactly; only the trailing newlines before the end marker are dropped
        if src == L10N_MD:
            want = [read(src).rstrip("\n")]
        else:
            want = [t.rstrip("\n") for _, t in sections(src)]
        if got not in want:
            errs.append(f"{rel}: a generated block is not byte for byte a section of {src}")
        else:
            n += 1
    return errs, n


def check():
    errs, blocks = [], 0
    for rel, want in generated().items():
        p = os.path.join(ROOT, rel)
        if not os.path.isfile(p):
            errs.append(f"{rel}: missing (run make skills)")
        elif open(p, encoding="utf-8", newline="").read() != want:
            errs.append(f"{rel}: differs from what the sources give (run make skills; never edit it by hand)")
    names = skill_names()
    for d in sorted(os.listdir(SKILLS)):
        if os.path.isdir(os.path.join(SKILLS, d)) and d not in names:
            errs.append(f"skills/{d}: no SKILL.md")
    for n in names:
        sd = os.path.join(SKILLS, n)
        for f in sorted(glob.glob(os.path.join(sd, "**", "*.md"), recursive=True)):
            rel = os.path.relpath(f, ROOT)
            text = open(f, encoding="utf-8").read()
            if f.endswith("SKILL.md") and os.path.dirname(f) == sd:
                errs += [f"{rel}: {e}" for e in check_front(n, text)]
            own = re.sub(r"<!-- generated from \S+: do not edit -->\n.*?\n" + re.escape(CLOSE), "", text, flags=re.S)
            errs += check_paths(rel, own, sd)      # the rubric text is the source's own; its paths are the source's
            errs += check_links(rel, own)
            e, k = check_blocks(rel, text)
            errs += e
            blocks += k
        for ld in LINK_DIRS:
            lp = os.path.join(ROOT, ld, n)
            if not os.path.islink(lp):
                errs.append(f"{ld}/{n}: missing link (run make skills)")
            elif os.readlink(lp) != f"../../skills/{n}" or not os.path.isfile(os.path.join(lp, "SKILL.md")):
                errs.append(f"{ld}/{n}: broken link (must be ../../skills/{n})")
    for ld in LINK_DIRS:
        d = os.path.join(ROOT, ld)
        for e in (os.listdir(d) if os.path.isdir(d) else []):
            if e not in names:
                errs.append(f"{ld}/{e}: not a skill in skills/ (remove it)")
    for f in ("AGENTS.md", "CLAUDE.md"):
        if os.path.isfile(os.path.join(ROOT, f)):
            text = read(f)
            errs += check_paths(f, text, ROOT) + check_links(f, text)
    if os.path.isfile(os.path.join(ROOT, "AGENTS.md")) and os.path.getsize(os.path.join(ROOT, "AGENTS.md")) >= 32 * 1024:
        errs.append("AGENTS.md: 32 KiB or more (Codex stops reading there; docs/harnesses.md)")
    return errs, blocks, names


def main(argv):
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if "--check" not in argv:
        for rel, body in generated().items():
            p = os.path.join(ROOT, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(body)
        write_links()
    errs, blocks, names = check()
    for e in errs:
        print("FAIL " + e)
    print(f"{len(names)} skills, {blocks} generated blocks equal to their source, "
          f"{'links in ' + ' and '.join(LINK_DIRS)}: {'OK' if not errs else f'{len(errs)} problem(s)'}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
