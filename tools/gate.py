#!/usr/bin/env python3
"""The quality gate for pull requests (docs/quality-gate.md). No model, no secret, no network.

  gate.py files <id> [--locale L]          the files a verdict on that booklet judges, one per line
  gate.py hash <id> [--locale L]           SHA-256 over those files: the `judged_hash` of a verdict
  gate.py touched --base <ref>             the booklets whose files differ from <ref> (LO-2, LO-2@it-IT, ...)
  gate.py check --base <ref> [--maintainer]
                                           every changed booklet needs current, passing verdicts from the
                                           required judges; a protected file needs --maintainer
  gate.py codeowners [--check|--write]     .github/CODEOWNERS made from .github/protected.yaml (--check: CI)
  gate.py addresses                        the site origin and download prefix derived from .github/protected.yaml

"What changed" is what the pull request holds relative to the merge base with <ref> in git: committed or staged
files. Untracked and unstaged files are not counted; the gate names them in one WARNING line.
Run it isolated: `python -I tools/gate.py ...` (make gate does). It also removes its own folder and the working
directory from sys.path before importing anything, so a file of the pull request cannot stand in for a module.

A booklet is one episode in one edition: `<id>` (the English master) or `<id>@<locale>`. An episode is a booklet
when `content/<id>/story.md` exists. Its editions: English always; en-US (the variant edition, made from the
word table) always; every other locale of `locales/locales.yaml` when `locales/<lang>/<id>.yaml` exists.

Verdict files (publish decision 16): judges/verdicts/<id>/round-<n>/<letter>.json (English) and
judges/verdicts/<locale>/<id>/round-<n>/<letter>.json (a locale). Fields: judge, item, round, score, evidence,
blocking_fixes, non_blocking, judged_hash, optional carried_from_round, optional locale. An English closing check
(experiments/CLOSING_CHECK_BRIEF.md) is round-<n>/closing.json: judge "closing", item, round, result "PASS" or
"FAIL", judged_hash, rows. Pass lines come from judges/pass_lines.yaml only.

Exit status: 0 when every check passes, 1 when one fails, 2 on a usage error.
"""
import os
import sys

# Isolation (before any other import): drop the script's folder, "" and the working directory from the module path,
# so a tools/yaml.py, tools/json.py or ./hashlib.py in a pull request cannot replace a module the gate imports.
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [p for p in sys.path if p not in ("", ".") and os.path.abspath(p) not in (_HERE, os.getcwd())]

import hashlib  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import subprocess  # noqa: E402

import yaml  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_NAMES = {"__pycache__", ".DS_Store"}
# experiments/<id>/ files the build does not read and no judge judges: run state written by the orchestrator
# (steps, times, the PDF checksum) and the archived run-5 version of DY-1.
# cad/out/ holds built meshes: git-ignored, absent in CI, so a hash that counted them made every verdict stale there
SKIP_EXPERIMENT = (re.compile(r"^status\.json$"), re.compile(r"^superseded_[^/]*/"), re.compile(r"^cad/out/"))
HASH_VERSION = b"stemjourney-gate-v1"

# ----------------------------------------------------------------------------------------------------------------
# Which judges a changed file sends back (English panel). Source: judges/JUDGES.md "Which judges see what".
# A file a judge sees changes what that judge judged, so its score cannot be carried (MASTER_PROMPT §7 as quoted in
# docs/how-this-was-made.md: "no score is carried across a change to what that judge reads"). The rendered booklet
# and its page images change whenever story.md or an illustration changes, so those rows add the "booklet" and
# "pages" columns of the table. F and L always run again (judges/JUDGES.md "Rounds"; tools/judge_plan.py CHECKLIST).
# Files the table does not name (script.md, contract.json, pages.json, model.py, topups.csv, alt_text.py, any new
# file): the table gives no rule, so the stricter reading applies and the full panel runs.
FULL = "FLKDMQARBEHGCNP"
BOOKLET = "BCDEFKNR"          # the "booklet" row
PAGES = "CDMNQR"              # the "pages" row
ENGLISH_RULES = [             # (regex on the path inside the episode, letters, the row of the table)
    (r"^content/[^/]+/story\.md$", BOOKLET + PAGES + "EFGMNPQR", "content/<id>/story.md + booklet + pages"),
    (r"^content/[^/]+/premise\.md$", "CHMP", "content/<id>/premise.md"),
    (r"^content/[^/]+/illustrations/[^/]+\.svg$", BOOKLET + PAGES + "Q", "illustrations/*.svg + booklet + pages"),
    (r"^experiments/[^/]+/spec\.md$", "ABCFGHKMNPQR", "experiments/<id>/spec.md"),
    (r"^experiments/[^/]+/cad/print_notes\.md$", "AFKNQ", "cad/print_notes.md"),
    (r"^experiments/[^/]+/cad/preview/", "KQ", "cad/preview/*.png"),
    (r"^experiments/[^/]+/cad/", "AFKLQ", "cad/ source, meshes, check_mesh output"),
    (r"^experiments/[^/]+/expected\.md$", "KM", "experiments/<id>/expected.md"),
]
# Localized booklets. Source: judges/JUDGES_L10N.md "Who judges" and "Variant editions (en-US)".
# D and Q run "only when locales/bilingual/<id>.yaml is new or changed". A change to the English sources of a
# localized booklet is not named there: the comic pages and figure labels are drawn again from those sources, so the
# stricter reading sends it to the whole delta panel, D and Q included.
LOCALE_RULES = {
    "bilingual": {"lang": "TEFNR", "layout": "TEFNRDQ", "english": "TEFNRDQ"},
    "full": {"lang": "TEFNR", "layout": "TEFNRDQ", "english": "TEFNRDQ"},
    "variant": {"lang": "TRF", "layout": "TRF", "english": "TRF"},
}
# Protected files: one list, in .github/protected.yaml (itself protected). The gate reads the pull request's copy AND
# the base branch's copy: a path protected in either is protected, so a pull request cannot remove a line and pass.
PROTECTED_FILE = ".github/protected.yaml"
CODEOWNERS_FILE = ".github/CODEOWNERS"
# Names a pull request may not add at the repository root or directly under tools/: they would stand in for a module
# a CI tool imports (besides the whole standard library, sys.stdlib_module_names).
SHADOW_MODULES = {"yaml", "json", "hashlib", "subprocess", "pymupdf", "fitz", "markdown", "PIL", "numpy", "odf",
                  "pypdf", "reportlab", "svgelements", "svgpathtools", "shapely", "build123d", "trimesh", "scipy",
                  "networkx", "rtree", "lxml", "segno", "zxingcpp", "cv2", "pypdfium2", "OCP", "pip", "setuptools",
                  "_yaml", "pkg_resources", "importlib_metadata", "typing_extensions"}
SHADOW_ANYWHERE = re.compile(r"(^|/)(sitecustomize\.py|usercustomize\.py|conftest\.py|[^/]*\.pth)$")


def pattern_rx(pat):
    """a CODEOWNERS pattern of .github/protected.yaml -> regex on a repository path"""
    body = re.escape(pat.strip("/")).replace(r"\*", "[^/]*")
    return re.compile("^" + body + ("/" if pat.endswith("/") else "$"))


def load_protected(text):
    data = yaml.safe_load(text) or {}
    return data, [(pattern_rx(e["path"]), e["path"], not e.get("unowned"), e.get("why", "")) for e in data.get("paths", [])]


def protected_lists(base=None):
    out = [load_protected(open(os.path.join(ROOT, PROTECTED_FILE), encoding="utf-8").read())[1]]
    if base:
        r = subprocess.run(["git", "-C", ROOT, "show", f"{base}:{PROTECTED_FILE}"], capture_output=True)
        if r.returncode == 0:
            out.append(load_protected(r.stdout.decode())[1])
    return out


def protected_by(path, entries):
    """CODEOWNERS rule: the last matching pattern decides"""
    hit = None
    for rx, pat, owned, why in entries:
        if rx.match(path):
            hit = (pat, owned, why)
    return hit if hit and hit[1] else None


def public_addresses():
    data, _ = load_protected(open(os.path.join(ROOT, PROTECTED_FILE), encoding="utf-8").read())
    owner, name = data["repo"].split("/")
    return {"repo": data["repo"], "site_origin": f"https://{owner}.github.io/{name}/",
            "download_prefix": f"https://github.com/{data['repo']}/releases/latest/download/"}


def codeowners_text():
    data, entries = load_protected(open(os.path.join(ROOT, PROTECTED_FILE), encoding="utf-8").read())
    out = ["# Generated by `tools/gate.py codeowners --write` from .github/protected.yaml. Do not edit: CI runs",
           "# `tools/gate.py codeowners --check` and fails when this file and that list differ.",
           "# A review from the owner is required only when the branch protection of main has \"Require review from",
           "# Code Owners\" switched on. Paths not listed here have no code owner.", ""]
    for _, pat, owned, why in entries:
        out.append(f"# {why}")
        out.append(f"{pat:<36}{data['owner']}" if owned else pat)
    return "\n".join(out) + "\n"


# Paths that cannot change what a reader gets: not judged per booklet and not a "shared" build input.
NOT_BUILD_INPUT = re.compile(r"^(judges/verdicts/|examples/|docs/|site/|site-src/|skills/|\.github/|\.agents/|"
                             r"\.claude/|\.gemini/|traces/|release/|research/|README|AGENTS\.md$|CLAUDE\.md$|"
                             r"CHANGELOG|CONTRIBUTING|SECURITY\.md$|NOTICE\.md$|LICENSE$|CODEOWNERS$|\.gitignore$|\.gitattributes$|"
                             r"locales/_first_pass/|tools/gate\.py$|tools/unchanged\.py$|tools/test_gate\.py$|tools/qr/|tools/site/)")
REQUIRED_FIELDS = ("judge", "item", "round", "score", "evidence", "blocking_fixes", "non_blocking", "judged_hash")


# ---------------------------------------------------------------------------------------------------- the file sets
def lines():
    return yaml.safe_load(open(os.path.join(ROOT, "judges", "pass_lines.yaml"), encoding="utf-8"))


def registry():
    return yaml.safe_load(open(os.path.join(ROOT, "locales", "locales.yaml"), encoding="utf-8"))["locales"]


def is_booklet(i):
    return os.path.isfile(os.path.join(ROOT, "content", i, "story.md"))


def booklet_ids():
    d = os.path.join(ROOT, "content")
    return sorted(i for i in os.listdir(d) if is_booklet(i))


def english_only(i):
    """HUMAN_DIRECTIVES 33: an Optional episode (its id has '+', tools/ids.py) has the English master and no other edition
    until the owner says otherwise. Lifting the rule: return False here and in tools/l10n.py english_only()."""
    return "+" in i


def is_card(i):
    """an Optional episode in the card format (judges/JUDGES.md "Cards"): '+' in the id, unless pages.json records a long
    booklet (12, 14 or 16 pages), which gets the full panel. The same rule as tools/booklet_format.py is_card()."""
    if "+" not in i:
        return False
    try:
        n = json.load(open(os.path.join(ROOT, "experiments", i, "pages.json"), encoding="utf-8"))["pages"]
    except (OSError, ValueError, KeyError, TypeError):
        return True
    return n not in (12, 14, 16)


def english_lines(i):
    """the block of judges/pass_lines.yaml an English booklet is judged by"""
    return lines()["cards" if is_card(i) else "english"]


def editions(i):
    """[None, 'en-US', 'it-IT', ...]: None is the English master"""
    out = [None]
    if english_only(i):
        return out
    for loc, cfg in registry().items():
        if cfg["edition"] == "variant" or os.path.isfile(os.path.join(ROOT, "locales", cfg["lang"], f"{i}.yaml")):
            out.append(loc)
    return out


def _walk(top):
    out = []
    for dp, dns, fns in os.walk(os.path.join(ROOT, top)):
        dns[:] = sorted(d for d in dns if d not in SKIP_NAMES)
        for f in fns:
            if f not in SKIP_NAMES:
                out.append(os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/"))
    return out


def episode_file(path):
    """True when a path under content/<id>/ or experiments/<id>/ belongs to the episode's judged set"""
    m = re.match(r"^experiments/[^/]+/(.*)$", path)
    if m and any(rx.search(m.group(1)) for rx in SKIP_EXPERIMENT):
        return False
    return not any(part in SKIP_NAMES for part in path.split("/"))


def files(i, locale=None):
    if not is_booklet(i):
        raise SystemExit(f"{i}: not a booklet (no content/{i}/story.md)")
    out = [p for p in _walk(f"content/{i}") + _walk(f"experiments/{i}") if episode_file(p)]
    if locale:
        reg = registry()
        if locale not in reg:
            raise SystemExit(f"unknown locale {locale} (locales/locales.yaml)")
        cfg = reg[locale]
        cand = [f"locales/{cfg['lang']}/{i}.yaml"]
        if locale != cfg["lang"]:
            cand.append(f"locales/{locale}/{i}.yaml")          # single-unit overrides of a locale
        if cfg["edition"] == "bilingual":
            cand.append(f"locales/bilingual/{i}.yaml")         # the bilingual layout (scale, bubble boxes)
        out += [p for p in cand if os.path.isfile(os.path.join(ROOT, p))]
    return sorted(set(out))


def booklet_hash(i, locale=None):
    """paths and bytes as stored, in a fixed order; the id and the edition are part of what is hashed"""
    h = hashlib.sha256()
    h.update(HASH_VERSION + b"\0" + i.encode() + b"\0" + (locale or "en").encode() + b"\0")
    for p in files(i, locale):
        data = open(os.path.join(ROOT, p), "rb").read()
        h.update(p.encode("utf-8") + b"\0" + str(len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def key(i, locale):
    return f"{i}@{locale}" if locale else i


# ---------------------------------------------------------------------------------------------------- what changed
def git(*a):
    r = subprocess.run(["git", "-C", ROOT, *a], capture_output=True)
    if r.returncode:
        raise SystemExit("git " + " ".join(a) + ": " + r.stderr.decode(errors="replace").strip())
    return r.stdout


def merge_base(base):
    return git("merge-base", base, "HEAD").decode().strip()


def changed_paths(base):
    """every path the pull request holds: differs between the merge base with <base> and the index (committed or
    staged). Untracked and unstaged files are not counted (not_counted() names them)."""
    mb = merge_base(base)
    return sorted(p for p in git("diff", "--cached", "--name-only", "--no-renames", "-z", mb).decode().split("\0") if p)


def not_counted():
    """untracked (not ignored) and unstaged-modified files: they would count once committed"""
    out = [p for p in git("ls-files", "--others", "--exclude-standard", "-z").decode().split("\0") if p]
    out += [p for p in git("diff", "--name-only", "-z").decode().split("\0") if p]
    return sorted(set(out))


def raw_changes(base):
    """[(old mode, new mode, status, path)] from the merge base to the index"""
    out, parts = [], git("diff", "--cached", "--raw", "--no-renames", "-z", merge_base(base)).decode().split("\0")
    k = 0
    while k + 1 < len(parts):
        head, path = parts[k], parts[k + 1]
        k += 2
        if not head.startswith(":"):
            break
        f = head[1:].split()
        out.append((f[0], f[1], f[4], path))
    return out


def shadow_problems(base, probs):
    """SHADOW: a name that would stand in for a module, an interpreter hook, or a new executable or symlink"""
    mb = merge_base(base)

    def names_at(d):
        r = subprocess.run(["git", "-C", ROOT, "ls-tree", "--name-only", mb, d + "/" if d else "."], capture_output=True)
        return {os.path.basename(x.rstrip("/")) for x in r.stdout.decode().splitlines()}
    mods = set(sys.stdlib_module_names) | SHADOW_MODULES
    known = {"": names_at(""), "tools": names_at("tools")}
    for old, new, st, p in raw_changes(base):
        if st == "D":
            continue
        if SHADOW_ANYWHERE.search(p):
            probs.add("SHADOW", p, "an interpreter or test hook (sitecustomize, usercustomize, conftest, .pth) is not allowed")
        segs = p.split("/")
        for d, name in (("", segs[0]), ("tools", segs[1] if len(segs) > 1 and segs[0] == "tools" else None)):
            if name is None or (d == "" and len(segs) == 1 and not name.endswith(".py")):
                continue
            stem = name[:-3] if name.endswith(".py") and (d == "tools" and len(segs) == 2 or d == "" and len(segs) == 1) else name
            if stem in mods and name not in known[d]:
                probs.add("SHADOW", p, f"'{stem}' at {d or 'the root'}/ has the name of a module the tools import")
        if new in ("120000", "100755") and old != new:
            probs.add("SHADOW", p, "a new " + ("symlink" if new == "120000" else "executable file") + " (only the maintainer adds one)")


def classify(paths):
    """-> ({booklet key: {path: kind}}, [shared paths]); kind: 'english' | 'lang' | 'layout'"""
    reg = registry()
    langs = {}
    for loc, cfg in reg.items():
        langs.setdefault(cfg["lang"], []).append(loc)
    hit, shared = {}, []
    ids = set(booklet_ids())
    for p in paths:
        m = re.match(r"^(content|experiments)/([^/]+)/", p)
        if m:
            i = m.group(2)
            if i in ids:
                if episode_file(p):
                    for loc in editions(i):
                        hit.setdefault(key(i, loc), {})[p] = "english"
                continue
            if m.group(1) == "experiments" or os.path.isdir(os.path.join(ROOT, "experiments", i)):
                continue      # a prepared episode (no booklet): nothing a reader gets
        m = re.match(r"^locales/([^/]+)/([^/]+)\.yaml$", p)
        if m and m.group(2) in ids:
            d, i = m.groups()
            if d == "bilingual":
                for loc in editions(i):
                    if loc and reg[loc]["edition"] == "bilingual":
                        hit.setdefault(key(i, loc), {})[p] = "layout"
            else:
                for loc in set(langs.get(d, [])) | ({d} if d in reg else set()):
                    if loc in editions(i):
                        hit.setdefault(key(i, loc), {})[p] = "lang"
            continue
        if not NOT_BUILD_INPUT.match(p):
            shared.append(p)
    return hit, shared


def required(i, locale, changes):
    """-> {letter: [reason, ...]} for one booklet and its changed files"""
    pl = dict(lines(), english=english_lines(i))
    req = {}
    if locale is None:
        for p in changes:
            for rx, letters, row in ENGLISH_RULES:
                if re.match(rx, p):
                    break
            else:
                letters, row = FULL, "not in the table: full panel (stricter reading)"
            for j in letters:
                if j in pl["english"]["panel"]:
                    req.setdefault(j, set()).add(f"{p} ({row})")
        for j in pl["english"]["always_rerun"]:
            req.setdefault(j, set()).add("always runs again")
    else:
        ed = registry()[locale]["edition"]
        for p, kind in changes.items():
            for j in LOCALE_RULES[ed][kind]:
                req.setdefault(j, set()).add(f"{p} ({kind})")
        for j in pl["localized"]["always_rerun"]:
            req.setdefault(j, set()).add("always runs again")
    order = pl["english"]["panel"] if locale is None else "TEFNRDQ"
    return {j: sorted(req[j]) for j in order if j in req}


def protected(paths, base=None):
    lists = protected_lists(merge_base(base) if base else None)
    out = []
    for p in paths:
        for entries in lists:
            hit = protected_by(p, entries)
            if hit:
                out.append((p, hit[2] or hit[0]))
                break
    return out


# ---------------------------------------------------------------------------------------------------- the verdicts
def verdict_dir(i, locale):
    return os.path.join(ROOT, "judges", "verdicts", *( [locale, i] if locale else [i] ))


def line_of(i, locale, j):
    pl = lines()
    if locale:
        ed = registry()[locale]["edition"]
        return pl["localized"][ed].get(j)
    e = english_lines(i)
    if j in e["checklist"]:
        return e["checklist"][j]
    if i in e.get("legacy_all_at_4", ()):
        return e["default"]
    return e.get("advisory", {}).get(j, e["default"])


class Problems(list):
    def add(self, kind, where, msg):
        self.append(f"{kind:<10} {where}: {msg}")


def load_rounds(i, locale, cur, probs):
    """-> (rounds {n: {letter: verdict}}, closing {n: verdict}); structural problems go to probs"""
    d = verdict_dir(i, locale)
    k = key(i, locale)
    rel = os.path.relpath(d, ROOT).replace(os.sep, "/")
    rounds, closing = {}, {}
    if not os.path.isdir(d):
        return rounds, closing
    panel = set(english_lines(i)["panel"]) if locale is None else set(LOCALE_RULES[registry()[locale]["edition"]]["layout"])
    nums = []
    for name in sorted(os.listdir(d)):
        if name in SKIP_NAMES:
            continue
        m = re.match(r"^round-([1-9]\d*)$", name)
        if not m or not os.path.isdir(os.path.join(d, name)):
            probs.add("MALFORMED", f"{rel}/{name}", "only round-<n>/ folders belong here")
            continue
        nums.append(int(m.group(1)))
    nums.sort()
    if nums and nums != list(range(1, nums[-1] + 1)):
        miss = sorted(set(range(1, nums[-1] + 1)) - set(nums))
        probs.add("MALFORMED", rel, f"round folders skip round {', '.join(map(str, miss))} (rounds are numbered 1, 2, 3 ...)")
    pl = english_lines(i)
    maxr = lines()["localized"]["max_rounds"] if locale else (
        pl["max_rounds_legacy"] if i in pl.get("legacy_all_at_4", ()) else pl["max_rounds"])
    if nums and nums[-1] > maxr:
        probs.add("MALFORMED", rel, f"round {nums[-1]} is over the limit of {maxr} rounds: the booklet is HELD")
    for n in nums:
        rd = os.path.join(d, f"round-{n}")
        rounds[n] = {}
        for f in sorted(os.listdir(rd)):
            if not f.endswith(".json"):
                continue            # prompts, briefs and notes may sit beside the verdicts
            where = f"{rel}/round-{n}/{f}"
            try:
                v = json.load(open(os.path.join(rd, f), encoding="utf-8"))
            except (OSError, ValueError) as e:
                probs.add("MALFORMED", where, f"not valid JSON ({e.__class__.__name__})")
                continue
            if not isinstance(v, dict):
                probs.add("MALFORMED", where, "not a JSON object")
                continue
            if f == "closing.json" and locale is None:
                bad = check_closing(v, i, n)
                if bad:
                    probs.add("MALFORMED", where, bad)
                else:
                    closing[n] = v
                continue
            letter = f[:-5]
            if letter not in panel:
                probs.add("MALFORMED", where, f"'{letter}' is not a judge of this panel ({''.join(sorted(panel))})")
                continue
            bad = check_verdict(v, i, locale, n, letter)
            if bad:
                probs.add("MALFORMED", where, bad)
                continue
            rounds[n][letter] = v
    # carried verdicts: the round they point to must hold the same judge's verdict on the same files
    for n in nums:
        for j, v in list(rounds[n].items()):
            c = v.get("carried_from_round")
            if c is None:
                continue
            where = f"{rel}/round-{n}/{j}.json"
            src = rounds.get(c, {}).get(j) if isinstance(c, int) and not isinstance(c, bool) else None
            if not isinstance(c, int) or isinstance(c, bool) or not 1 <= c < n:
                probs.add("MALFORMED", where, f"carried_from_round {c!r} must be an earlier round number")
            elif src is None:
                probs.add("MALFORMED", where, f"carried_from_round {c}: round-{c}/{j}.json is missing or malformed")
            elif src.get("carried_from_round") is not None:
                probs.add("MALFORMED", where, f"carried_from_round {c}: that verdict is itself carried; point to the round that ran")
            elif src["score"] != v["score"] or src["judged_hash"] != v["judged_hash"]:
                probs.add("MALFORMED", where, f"carried_from_round {c}: score or judged_hash differ from round-{c}/{j}.json")
            elif src["judged_hash"] != cur:
                probs.add("STALE", where, f"carried from round {c}, which judged other files than the ones in this pull request")
            else:
                continue
            del rounds[n][j]       # a bad carry counts as no verdict
    return rounds, closing


def check_verdict(v, i, locale, n, letter):
    miss = [f for f in REQUIRED_FIELDS if f not in v]
    if miss:
        return "missing field(s) " + ", ".join(miss)
    if v["judge"] != letter:
        return f"judge {v['judge']!r} does not match the file name {letter}.json"
    if v["item"] != i:
        return f"item {v['item']!r} does not match the folder {i} (a verdict copied from another booklet?)"
    if v["round"] != n or isinstance(v["round"], bool):
        return f"round {v['round']!r} does not match the folder round-{n}"
    if locale and v.get("locale", locale) != locale:
        return f"locale {v.get('locale')!r} does not match the folder {locale}"
    if not locale and v.get("locale") not in (None, "en"):
        return f"locale {v.get('locale')!r} in an English verdict"
    s = v["score"]
    if not isinstance(s, int) or isinstance(s, bool) or not 1 <= s <= 5:
        return f"score {s!r} is not an integer from 1 to 5"
    if not isinstance(v["judged_hash"], str) or not re.fullmatch(r"[0-9a-f]{64}", v["judged_hash"]):
        return "judged_hash is not a SHA-256 in lower-case hex (tools/gate.py hash)"
    for f in ("blocking_fixes", "non_blocking"):
        if not isinstance(v[f], list):
            return f"{f} is not a list"
    if not v["evidence"]:
        return "evidence is empty"
    if letter in VIEW_ALL:
        n = page_count(i)
        pv = v.get("pages_viewed")
        if not isinstance(pv, list) or not all(isinstance(x, str) for x in pv):
            return f"pages_viewed is missing: judge {letter} lists every page image it opened (docs/quality-gate.md)"
        seen = {int(m.group(1)) for x in pv for m in [re.search(r"page-(\d+)\.png$", x)] if m}
        if n and not set(range(1, n + 1)) <= seen:
            miss = sorted(set(range(1, n + 1)) - seen)
            return f"pages_viewed lists {len(seen)} of the {n} page images (missing page {', '.join(map(str, miss))})"
    return None


VIEW_ALL = set("FDQR")     # judges that must open every page image (AGENTS.md rule 5)


def page_count(i):
    """pages of the booklet without building it: the '+++ page' lines of content/<id>/story.md (tools/render.py
    starts one printed page per line). A localized edition has the same pages."""
    try:
        return sum(1 for ln in open(os.path.join(ROOT, "content", i, "story.md"), encoding="utf-8") if re.match(r"^\+\+\+[ \t]*page\b", ln))
    except OSError:
        return 0


def check_closing(v, i, n):
    for f in ("judge", "item", "round", "result", "judged_hash"):
        if f not in v:
            return f"missing field {f}"
    if v["judge"] != "closing" or v["item"] != i or v["round"] != n:
        return "judge must be 'closing', item and round must match the path"
    if v["result"] not in ("PASS", "FAIL"):
        return "result must be PASS or FAIL"
    if not isinstance(v["judged_hash"], str) or not re.fullmatch(r"[0-9a-f]{64}", v["judged_hash"]):
        return "judged_hash is not a SHA-256 in lower-case hex"
    return None


def closing_allows(i, rounds, closing, latest, cur):
    """the closing-check rule of judges/JUDGES.md "Rounds" and tools/judge_plan.py --decide"""
    cc = english_lines(i)["closing_check"]
    if i in lines()["english"]["legacy_all_at_4"] or not rounds:
        return False, "the closing check does not apply to the nine booklets passed under the old rule"
    last = max(rounds)
    c = closing.get(last)
    if not c:
        return False, f"no closing check (round-{last}/closing.json)"
    if c["result"] != "PASS":
        return False, f"round-{last}/closing.json says {c['result']}"
    if c["judged_hash"] != cur:
        return False, f"round-{last}/closing.json judged other files (STALE)"
    if last < cc["min_round"] + 1:
        return False, f"a closing check comes after round {cc['min_round']}, with F and L run once more"
    for j in ("F", "L"):
        v = rounds[last].get(j)
        if not v or v.get("carried_from_round") is not None or v["score"] < cc["checklist_must_be"] or v["judged_hash"] != cur:
            return False, f"{j} must run again at {cc['checklist_must_be']} in round {last}, with the closing check"
    at3 = [j for j, v in latest.items() if v["score"] < line_of(i, None, j)]
    if any(latest[j]["score"] < cc["floor"] for j in at3):
        return False, f"a judge is under {cc['floor']}"
    if len(at3) > cc["max_judges_at_3"]:
        return False, f"{len(at3)} judges under their line; the closing check allows at most {cc['max_judges_at_3']} at 3"
    return True, ""


def check_booklet(i, locale, changes, probs):
    k = key(i, locale)
    cur = booklet_hash(i, locale)
    req = required(i, locale, changes)
    rounds, closing = load_rounds(i, locale, cur, probs)
    latest = {}
    for n in sorted(rounds):
        latest.update(rounds[n])
    rel = os.path.relpath(verdict_dir(i, locale), ROOT).replace(os.sep, "/")
    others = None
    for j, why in req.items():
        line = line_of(i, locale, j)
        v = latest.get(j)
        if v is None:
            probs.add("MISSING", k, f"judge {j} has no verdict in {rel}/round-<n>/{j}.json (needed: {why[0]}"
                      + (f" and {len(why) - 1} more" if len(why) > 1 else "") + ")")
            continue
        where = f"{rel}/round-{v['round']}/{j}.json"
        if v["judged_hash"] != cur:
            if others is None:
                others = {}
                for oi in booklet_ids():
                    for ol in editions(oi):
                        if key(oi, ol) != k:
                            others[booklet_hash(oi, ol)] = key(oi, ol)
            src = others.get(v["judged_hash"])
            probs.add("STALE", where, f"judged_hash is not the current hash {cur[:12]}…"
                      + (f"; it is the hash of {src}: a verdict copied from another booklet" if src
                         else "; the files changed after judging. Judge again"))
            continue
        if v["score"] < line:
            ok, why_not = (False, "")
            if locale is None and v["score"] == 3:
                ok, why_not = closing_allows(i, rounds, closing, {j2: latest[j2] for j2 in latest if latest[j2]["judged_hash"] == cur}, cur)
            if not ok:
                probs.add("UNDER LINE", where, f"{j} scored {v['score']}, its pass line is {line} (judges/pass_lines.yaml)"
                          + (f"; {why_not}" if why_not and locale is None and v["score"] == 3 else ""))
    return req


# ---------------------------------------------------------------------------------------------------- commands
def cmd_check(base, maintainer):
    paths = changed_paths(base)
    hit, shared = classify(paths)
    probs = Problems()
    # the baseline of the 85 % safety-length floor (tools/l10n.py first_pass): a new file comes with a new translation,
    # but changing or deleting a tracked one would lower the floor, so it is the maintainer's (red team a50)
    fp = [(st, p) for _, _, st, p in raw_changes(base) if p.startswith("locales/_first_pass/") and st in ("M", "D", "T")]
    for st, p in fp:
        if maintainer:
            print(f"NOTE       {p}: safety-floor baseline {'deleted' if st == 'D' else 'changed'}; accepted with --maintainer")
        else:
            probs.add("PROTECTED", p, "the baseline of the 85 % safety-length floor: a tracked file is never changed or deleted "
                      "(a new one with a new translation is fine)")
    for p, what in protected(paths, base):
        if maintainer:
            print(f"NOTE       {p}: protected ({what}); accepted with --maintainer")
        else:
            probs.add("PROTECTED", p, f"{what}: only the maintainer can change it (merge with review; docs/quality-gate.md)")
    for p in paths:
        m = re.match(r"^locales/(?!_catalog/)(?:_first_pass/)?[^/]+/([^/]+)\.(?:yaml|json)$", p)
        if m and english_only(m.group(1)) and os.path.exists(os.path.join(ROOT, p)):
            probs.add("ENGLISH ONLY", p, "Optional episodes are developed in English only for now (HUMAN_DIRECTIVES 33): leave this file out")
    for k in sorted(hit):
        i, _, loc = k.partition("@")
        req = check_booklet(i, loc or None, hit[k], probs)
        print(f"BOOKLET    {k}: {len(hit[k])} changed file(s); required judges {''.join(req)}")
    for p in shared:
        print(f"SHARED     {p}: a shared build input; tools/unchanged.py must prove the untouched booklets unchanged")
    shadow_problems(base, probs)
    if open(os.path.join(ROOT, CODEOWNERS_FILE), encoding="utf-8").read() != codeowners_text() if os.path.exists(
            os.path.join(ROOT, CODEOWNERS_FILE)) else True:
        probs.add("PROTECTED", CODEOWNERS_FILE, f"differs from {PROTECTED_FILE} (python -I tools/gate.py codeowners --write)")
    nc = [p for p in not_counted() if not p.startswith(("dist/", "scratch/"))]
    if nc:
        print(f"WARNING    not counted (untracked or not staged; they count once committed): {' '.join(nc[:12])}"
              + (f" … and {len(nc) - 12} more" if len(nc) > 12 else ""))
    for line in probs:
        print(line)
    print(f"GATE: {'FAIL' if probs else 'PASS'} ({len(hit)} booklet(s) changed, {len(probs)} problem(s)"
          + (f", {len(shared)} shared file(s) changed: run the full unchanged-proof" if shared else "") + ")")
    return 1 if probs else 0


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]

    def opt(name):
        if name in rest:
            ix = rest.index(name)
            if ix + 1 >= len(rest):
                raise SystemExit(f"{name} needs a value")
            v = rest[ix + 1]
            del rest[ix:ix + 2]
            return v
        return None
    locale, base = opt("--locale"), opt("--base")
    maintainer = "--maintainer" in rest
    rest = [a for a in rest if a != "--maintainer"]
    if cmd in ("files", "hash"):
        if len(rest) != 1:
            print(__doc__)
            return 2
        if cmd == "files":
            print("\n".join(files(rest[0], locale)))
        else:
            print(booklet_hash(rest[0], locale))
        return 0
    if cmd == "codeowners":
        want = codeowners_text()
        path = os.path.join(ROOT, CODEOWNERS_FILE)
        if "--write" in rest:
            open(path, "w", encoding="utf-8").write(want)
            print(f"wrote {CODEOWNERS_FILE}")
            return 0
        have = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        ok = have == want
        print(f"CODEOWNERS: {'PASS' if ok else 'FAIL'}: {CODEOWNERS_FILE} {'equals' if ok else 'differs from'} {PROTECTED_FILE}")
        return 0 if ok else 1
    if cmd == "addresses":
        print(json.dumps(public_addresses(), indent=1))
        return 0
    if cmd in ("touched", "check"):
        if not base:
            raise SystemExit(f"{cmd} needs --base <git ref>")
        if cmd == "touched":
            hit, _ = classify(changed_paths(base))
            print("\n".join(sorted(hit)))
            return 0
        return cmd_check(base, maintainer)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
