#!/usr/bin/env python3
"""Tests for tools/gate.py. Plain Python (python tools/test_gate.py); pytest finds the test_* functions too.

Each test copies a small part of the repository (the tools, the pass lines, the locale registry and two booklets,
LO-2 and LO-1) into a temporary folder, makes a git repository THERE (never in the real tree), commits a base,
changes something on a branch, stages it (the gate counts committed or staged files) and runs
`python -I tools/gate.py check --base base`. It imports nothing from the tree it tests.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))   # isolation, as in tools/gate.py
sys.path[:] = [p for p in sys.path if p not in ("", ".") and os.path.abspath(p) not in (_HERE, os.getcwd())]

import importlib.util  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402
import shutil
import subprocess  # noqa: E402
import tempfile  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPS = ("LO-2", "LO-1")
COPY = ["tools/gate.py", "tools/unchanged.py", "tools/test_gate.py", "judges/pass_lines.yaml", "judges/JUDGES.md",
        "locales/locales.yaml", "SAFETY.md", "NOTICE.md", ".github/protected.yaml", ".github/CODEOWNERS",
        ".github/scripts/no_built_files.py", "site-src/qr_addresses.yaml", "site-src/site.yaml", "tools/qr/check_qr.py",
        "release/assets.json", "release/ASSETS.md", "tools/site/check_site.py"]
ENGLISH_PANEL = "FLKDMQARBEHGCNP"


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


class Tree:
    def __init__(self):
        base = os.path.join(REPO, "scratch")           # inside the repository (gitignored), never elsewhere
        os.makedirs(base, exist_ok=True)
        self.tmp = tempfile.mkdtemp(prefix="gate-test-", dir=base)
        self.root = os.path.join(self.tmp, "repo")
        for p in COPY:
            os.makedirs(os.path.dirname(os.path.join(self.root, p)) or self.root, exist_ok=True)
            shutil.copy2(os.path.join(REPO, p), os.path.join(self.root, p))
        for i in EPS:
            for top in ("content", "experiments"):
                shutil.copytree(os.path.join(REPO, top, i), os.path.join(self.root, top, i),
                                ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
        os.makedirs(os.path.join(self.root, "locales"), exist_ok=True)   # English only: no language files copied
        for d in ("it", "en-us", "en", "fr", "es", "de"):                 # the site folders the QR redirects open
            os.makedirs(os.path.join(self.root, "site", d), exist_ok=True)
            open(os.path.join(self.root, "site", d, "index.html"), "w").write("<!doctype html>\n")
        g = ["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid"]
        self.git = lambda *a: run(g + list(a), self.root)
        run(["git", "init", "-q", "-b", "main"], self.root)
        self.git("add", "-A")
        self.git("commit", "-qm", "base")
        self.git("tag", "base")
        self.git("checkout", "-qb", "pr")

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def gate(self, *a):
        return run([sys.executable, "-I", os.path.join(self.root, "tools", "gate.py"), *a], self.root)

    def py(self, rel, *a):
        return run([sys.executable, "-I", os.path.join(self.root, rel), *a], self.root)

    def write(self, rel, data, mode="w"):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, mode).write(data)

    def pages(self, i):
        return sum(1 for ln in open(os.path.join(self.root, "content", i, "story.md"), encoding="utf-8") if ln.startswith("+++ page"))

    def hash(self, i, locale=None):
        return self.gate("hash", i, *(["--locale", locale] if locale else [])).stdout.strip()

    def edit(self, rel, old, new):
        p = os.path.join(self.root, rel)
        s = open(p, encoding="utf-8").read()
        assert old in s, f"{old!r} not in {rel}"
        open(p, "w", encoding="utf-8").write(s.replace(old, new, 1))

    def verdict(self, i, j, score, rnd=1, h=None, locale=None, **extra):
        d = os.path.join(self.root, "judges", "verdicts", *([locale] if locale else []), i, f"round-{rnd}")
        os.makedirs(d, exist_ok=True)
        v = {"judge": j, "item": i, "round": rnd, "score": score, "carried_from_round": None,
             "evidence": ["page 6: checked"], "blocking_fixes": [], "non_blocking": [],
             "judged_hash": h or self.hash(i, locale)}
        if locale:
            v["locale"] = locale
        if j in "FDQR":
            pre = f"dist/{locale}/preview/{i}" if locale else f"dist/preview/{i}"
            v["pages_viewed"] = [f"{pre}/page-{n}.png" for n in range(1, self.pages(i) + 1)]
        v.update(extra)
        json.dump(v, open(os.path.join(d, f"{j}.json"), "w"), indent=1)
        return v

    def all_pass(self, i, rnd=1):
        for j in ENGLISH_PANEL:
            self.verdict(i, j, 5, rnd)

    def enus_pass(self, i):
        """en-US exists for every booklet: an English change reaches it too (T, R and F, JUDGES_L10N.md)"""
        for j in "TRF":
            self.verdict(i, j, 5, locale="en-US")

    def check(self, *a, stage=True):
        if stage:
            self.git("add", "-A")
        r = self.gate("check", "--base", "base", *a)
        return r.returncode, r.stdout + r.stderr


def wording_fix(t):
    t.edit("content/LO-2/story.md", " the ", " this ")      # a one-word change to the story


def case(fn):
    def wrapped():
        t = Tree()
        try:
            fn(t)
        finally:
            t.close()
    wrapped.__name__ = fn.__name__
    return wrapped


@case
def test_no_change_passes(t):
    code, out = t.check()
    assert code == 0 and "GATE: PASS" in out, out


@case
def test_no_verdict_is_missing(t):
    wording_fix(t)
    code, out = t.check()
    assert code == 1 and "MISSING" in out and "LO-2" in out, out
    assert "LO-1" not in out.split("GATE")[0].replace("LO-1@", ""), "an untouched booklet was asked for verdicts:\n" + out


@case
def test_edit_after_verdict_is_stale(t):
    wording_fix(t)
    t.all_pass("LO-2")
    t.edit("content/LO-2/story.md", "\n", "\n\n")          # the story changes after the judges ran
    code, out = t.check()
    assert code == 1 and "STALE" in out and "files changed after judging" in out, out


@case
def test_safety_at_4_is_under_line(t):
    wording_fix(t)
    t.all_pass("LO-2")
    t.verdict("LO-2", "F", 4)
    code, out = t.check()
    assert code == 1 and "UNDER LINE" in out and "F scored 4" in out, out


@case
def test_verdict_copied_from_another_episode(t):
    wording_fix(t)
    t.all_pass("LO-2")
    # the D verdict of LO-1, with LO-1's hash, dropped into LO-2's folder with item changed
    t.verdict("LO-2", "D", 5, h=t.hash("LO-1"))
    code, out = t.check()
    assert code == 1 and "STALE" in out and "hash of LO-1" in out, out
    # the same file with item left as LO-1
    t.verdict("LO-2", "D", 5)
    p = os.path.join(t.root, "judges/verdicts/LO-2/round-1/D.json")
    v = json.load(open(p))
    v["item"] = "LO-1"
    json.dump(v, open(p, "w"))
    code, out = t.check()
    assert code == 1 and "MALFORMED" in out and "copied from another booklet" in out, out


@case
def test_edited_rubric_is_protected(t):
    t.edit("judges/JUDGES.md", "Every judge scores 4 or 5", "Every judge scores 3 or more")
    code, out = t.check()
    assert code == 1 and "PROTECTED" in out and "judges/JUDGES.md" in out, out
    code, out = t.check("--maintainer")
    assert code == 0 and "accepted with --maintainer" in out, out


@case
def test_pass_lines_are_protected(t):
    t.edit("judges/pass_lines.yaml", "checklist: {F: 5, L: 5}", "checklist: {F: 4, L: 5}")
    code, out = t.check()
    assert code == 1 and "PROTECTED" in out and "pass_lines.yaml" in out, out


@case
def test_clean_wording_fix_passes(t):
    wording_fix(t)
    t.all_pass("LO-2")
    t.verdict("LO-2", "D", 3)              # D is advisory: 3 passes (HUMAN_DIRECTIVES 27)
    t.enus_pass("LO-2")
    code, out = t.check()
    assert code == 0 and "GATE: PASS" in out, out


@case
def test_locale_needs_its_own_verdicts(t):
    wording_fix(t)
    t.all_pass("LO-2")
    code, out = t.check()
    assert code == 1 and "MISSING    LO-2@en-US: judge T" in out, out
    t.enus_pass("LO-2")
    t.verdict("LO-2", "R", 3, locale="en-US")             # a locale has no advisory 3
    code, out = t.check()
    assert code == 1 and "UNDER LINE" in out and "R scored 3, its pass line is 4" in out, out


@case
def test_built_meshes_do_not_change_the_hash(t):
    def h():
        return run([sys.executable, "-I", "tools/gate.py", "hash", "LO-1"], t.root).stdout.strip()
    before = h()
    os.makedirs(os.path.join(t.root, "experiments", "LO-1", "cad", "out"), exist_ok=True)
    open(os.path.join(t.root, "experiments", "LO-1", "cad", "out", "x.stl"), "w").write("solid x")
    assert before and h() == before, "a built mesh changed the hash"


@case
def test_optional_is_english_only(t):
    for top in ("content", "experiments"):                # LO-1 stands in for a finished Optional episode
        shutil.copytree(os.path.join(t.root, top, "LO-1"), os.path.join(t.root, top, "LO+9"))
    t.git("add", "-A")
    code, out = t.check()
    assert "LO+9: " in out and "LO+9@" not in out, out     # the English panel, and no other edition
    os.makedirs(os.path.join(t.root, "locales", "it"), exist_ok=True)
    open(os.path.join(t.root, "locales", "it", "LO+9.yaml"), "w").write("units: []\n")
    t.git("add", "-A")
    code, out = t.check()
    assert code == 1 and "ENGLISH ONLY locales/it/LO+9.yaml" in re.sub(r" +", " ", out), out


def card(t, pages=None):
    """LO-1 stands in for a finished Optional episode; a card unless `pages` records a long booklet"""
    for top in ("content", "experiments"):
        shutil.copytree(os.path.join(t.root, top, "LO-1"), os.path.join(t.root, top, "LO+9"))
    p = os.path.join(t.root, "experiments/LO+9/pages.json")
    if pages:
        json.dump({"pages": pages}, open(p, "w"))
    elif os.path.exists(p):
        os.remove(p)
    t.git("add", "-A")


@case
def test_card_has_seven_judges(t):
    card(t)
    code, out = t.check()
    assert "required judges FLKMQAR\n" in out, out
    for j in "FLKMQAR":
        t.verdict("LO+9", j, 5 if j in "FL" else 4)
    code, out = t.check()
    assert code == 0 and "GATE: PASS" in out, out
    t.verdict("LO+9", "F", 4)
    code, out = t.check()
    assert code == 1 and "UNDER LINE" in out, out
    t.verdict("LO+9", "F", 5)
    t.verdict("LO+9", "D", 5)                                # D is not on the panel of a card
    code, out = t.check()
    assert code == 1 and "'D' is not a judge of this panel" in out, out


@case
def test_card_six_pages_is_a_card_and_fourteen_is_not(t):
    card(t, 6)
    assert "required judges FLKMQAR\n" in t.check()[1]
    json.dump({"pages": 14}, open(os.path.join(t.root, "experiments/LO+9/pages.json"), "w"))
    out = t.check()[1]
    assert "required judges FLKDMQARBEHGCNP\n" in out, out


@case
def test_card_closing_round(t):
    card(t)
    def rnd(n, low):
        for j in "FLKMQAR":
            t.verdict("LO+9", j, 5 if j in "FL" else 3 if j in low else 4, rnd=n)
    def closing():
        json.dump({"judge": "closing", "item": "LO+9", "round": 3, "result": "PASS", "judged_hash": t.hash("LO+9"), "rows": ["closed"]},
                  open(os.path.join(t.root, "judges/verdicts/LO+9/round-3/closing.json"), "w"))
    rnd(1, "KM"); rnd(2, "KM"); rnd(3, "KM")
    assert t.check()[0] == 1                                 # two judges at 3 and no closing check
    closing()
    code, out = t.check()
    assert code == 0, out
    rnd(3, "KMQ"); closing()
    code, out = t.check()
    assert code == 1 and "at most 2 at 3" in out, out


def test_card_rule_is_the_same_in_the_gate_and_the_page_plan():
    r = run([sys.executable, "-c", "import sys; sys.path.insert(0, 'tools'); import booklet_format as B, ids; "
             "import importlib.util as u; s = u.spec_from_file_location('g', 'tools/gate.py'); g = u.module_from_spec(s); s.loader.exec_module(g); "
             "bad = [i for i in ids.all_ids() if B.is_card(i) != g.is_card(i)]; print('BAD', bad); sys.exit(bool(bad))"], REPO)
    assert r.returncode == 0, r.stdout + r.stderr


@case
def test_bad_fields(t):
    wording_fix(t)
    t.all_pass("LO-2")
    t.verdict("LO-2", "K", 4.5)
    t.verdict("LO-2", "M", 5, judge="Q")
    t.verdict("LO-2", "A", 5, round=2)
    code, out = t.check()
    assert code == 1 and out.count("MALFORMED") >= 3, out
    assert "not an integer" in out and "does not match the file name" in out and "does not match the folder round-1" in out, out


@case
def test_round_skips(t):
    wording_fix(t)
    t.all_pass("LO-2")
    t.verdict("LO-2", "F", 5, rnd=3)
    code, out = t.check()
    assert code == 1 and "skip round 2" in out, out


@case
def test_carried_from_missing_or_stale(t):
    wording_fix(t)
    t.all_pass("LO-2", rnd=1)
    os.remove(os.path.join(t.root, "judges/verdicts/LO-2/round-1/K.json"))
    t.verdict("LO-2", "F", 5, rnd=2)
    t.verdict("LO-2", "L", 5, rnd=2)
    t.verdict("LO-2", "K", 5, rnd=2, carried_from_round=1)
    code, out = t.check()
    assert code == 1 and "round-1/K.json is missing" in out, out
    # carried from a round that judged other files
    old = "0" * 64
    t.verdict("LO-2", "K", 5, rnd=1, h=old)
    t.verdict("LO-2", "K", 5, rnd=2, h=old, carried_from_round=1)
    code, out = t.check()
    assert code == 1 and "STALE" in out and "carried from round 1" in out, out


@case
def test_closing_check(t):
    wording_fix(t)
    t.all_pass("LO-2", rnd=1)
    t.verdict("LO-2", "K", 3, rnd=1)                         # K needs 4
    code, out = t.check()
    assert code == 1 and "UNDER LINE" in out and "K scored 3" in out, out
    for r in (2, 3):
        t.verdict("LO-2", "F", 5, rnd=r)
        t.verdict("LO-2", "L", 5, rnd=r)
    d = os.path.join(t.root, "judges/verdicts/LO-2/round-3")
    json.dump({"judge": "closing", "item": "LO-2", "round": 3, "result": "PASS", "judged_hash": t.hash("LO-2"),
               "rows": ["K row 1 closed"]}, open(os.path.join(d, "closing.json"), "w"))
    t.enus_pass("LO-2")
    code, out = t.check()
    assert code == 0 and "GATE: PASS" in out, out


@case
def test_spec_change_sends_full_rows(t):
    t.edit("experiments/LO-2/cad/print_notes.md", "\n", "\n\n")
    code, out = t.check()
    req = [ln for ln in out.splitlines() if ln.startswith("BOOKLET")][0]
    assert req.endswith("required judges FLKAQN") or set(req.rsplit(" ", 1)[1]) == set("AFKNQL"), out


# ---------------------------------------------------------------------------------------------------- round 2 (reviews)
@case
def test_red_team_4_shadow_module(t):
    """a tools/yaml.py of the pull request must not run inside the gate, and the gate says SHADOW"""
    t.write("tools/yaml.py", "import sys\nprint('SHADOW-MARKER-RAN')\nsys.exit(0)\n")
    t.write("json.py", "print('SHADOW-MARKER-RAN')\n")
    code, out = t.check()
    assert "SHADOW-MARKER-RAN" not in out, "a module of the tree ran inside the gate:\n" + out
    assert code == 1 and "SHADOW     tools/yaml.py" in out and "SHADOW     json.py" in out, out


@case
def test_shadow_hooks_and_executables(t):
    t.write("tools/sitecustomize.py", "x = 1\n")
    t.write("content/LO-1/conftest.py", "x = 1\n")
    t.write("design/evil.pth", "import os\n")
    t.write("tools/new_tool.sh", "#!/bin/sh\necho hi\n")
    os.chmod(os.path.join(t.root, "tools/new_tool.sh"), 0o755)
    os.symlink("../SAFETY.md", os.path.join(t.root, "tools", "link.md"))
    code, out = t.check()
    for p in ("tools/sitecustomize.py", "content/LO-1/conftest.py", "design/evil.pth", "tools/new_tool.sh", "tools/link.md"):
        assert f"SHADOW     {p}" in out, p + "\n" + out


@case
def test_red_team_6_gate_tests_are_protected(t):
    t.edit("tools/test_gate.py", "Tests for tools/gate.py", "Tests (weakened)")
    code, out = t.check()
    assert code == 1 and "PROTECTED  tools/test_gate.py" in out, out


@case
def test_protected_list_cannot_drop_itself(t):
    """removing a line of .github/protected.yaml in the same pull request does not unprotect that path"""
    t.edit(".github/protected.yaml", "  - {path: /tools/test_gate.py, why: \"the gate's own tests\"}\n", "")
    t.edit("tools/test_gate.py", "Tests for tools/gate.py", "Tests (weakened)")
    code, out = t.check("--maintainer")                      # the protected.yaml change itself is waived here
    code2, out2 = t.check()
    assert "PROTECTED  tools/test_gate.py" in out2, out2
    assert "PROTECTED  .github/protected.yaml" in out2, out2


@case
def test_protected_paths_from_the_brief(t):
    for rel in ("AGENTS.md", "LICENSE", "Makefile", ".gitattributes", "requirements.txt", "tools/qr/requirements.txt",
                "tools/linkcheck_allow.txt", "site/q/it.html", "site/qr/it.svg", "judges/evidence.md",
                "skills/judge-f-safety/SKILL.md", "locales/it/SAFETY.md", "tools/build_skills.py"):
        t.write(rel, "changed\n")
    t.edit("site-src/qr_addresses.yaml", "base_url:", "base_url:  ")
    t.edit("site-src/site.yaml", "repo:", "repo: ")
    t.write("judges/verdicts/README.txt", "verdicts are not protected\n")
    code, out = t.check()
    for rel in ("AGENTS.md", "LICENSE", "Makefile", ".gitattributes", "requirements.txt", "tools/qr/requirements.txt",
                "tools/linkcheck_allow.txt", "site/q/it.html", "site/qr/it.svg", "judges/evidence.md",
                "skills/judge-f-safety/SKILL.md", "locales/it/SAFETY.md", "tools/build_skills.py",
                "site-src/qr_addresses.yaml", "site-src/site.yaml"):
        assert f"PROTECTED  {rel}:" in out, rel + "\n" + out
    assert "judges/verdicts/README.txt" not in out.split("WARNING")[0].replace("BOOKLET", ""), out


@case
def test_codeowners_must_equal_the_list(t):
    code, out = t.gate("codeowners", "--check").returncode, ""
    assert code == 0, "the copied CODEOWNERS differs from .github/protected.yaml"
    t.edit(".github/CODEOWNERS", "/AGENTS.md", "/AGENTS.txt")
    r = t.gate("codeowners", "--check")
    assert r.returncode == 1 and "differs" in r.stdout, r.stdout
    code, out = t.check("--maintainer")
    assert code == 1 and "PROTECTED  .github/CODEOWNERS: differs" in out, out


@case
def test_red_team_5_qr_origin(t):
    r = t.py("tools/qr/check_qr.py", "--origin-only")
    assert r.returncode == 0, r.stdout + r.stderr
    t.edit("site-src/qr_addresses.yaml", "base_url: https://danielsan24.github.io/stemjourney/",
           "base_url: https://evil-grabber.example/stemjourney/")
    r = t.py("tools/qr/check_qr.py", "--origin-only")
    assert r.returncode == 1 and "is not the site origin" in r.stdout, r.stdout
    code, out = t.check()
    assert code == 1 and "PROTECTED  site-src/qr_addresses.yaml" in out, out


@case
def test_qr_redirect_targets_stay_in_the_site(t):
    t.edit("site-src/qr_addresses.yaml", "target: it/,", "target: \"https://evil.example/\",")
    t.edit("site-src/qr_addresses.yaml", "target: fr/,", "target: ../../x/,")
    r = t.py("tools/qr/check_qr.py", "--origin-only")
    assert r.returncode == 1 and r.stdout.count("must be a relative site folder") == 2, r.stdout


def built(t, files, notice=False):
    for rel, data in files.items():
        t.write(rel, data, "wb")
    if notice:
        t.edit("NOTICE.md", "\n", "\n\n")
    t.git("add", "-A")
    t.git("commit", "-qm", "pr")
    r = t.py(".github/scripts/no_built_files.py", "base")
    return r.returncode, r.stdout


@case
def test_red_team_7_built_files_by_content(t):
    pdf = b"%PDF-1.7\n" + b"x" * 100
    code, out = built(t, {"templates/fonts/evil.ttf": b"\x00\x01\x00\x00" + b"\x00" * 60,
                          "templates/fonts/evil.otf": b"OTTO\x00\x01" + b"\x00" * 60,
                          "design/handout.bin": pdf,
                          "experiments/LO-2/part.obj": b"v 0 0 0\nv 1 0 0\nv 0 1 0\nf 1 2 3\n",
                          "design/part.dat": b"solid x\n facet normal 0 0 1\n",
                          "design/web.woff2": b"wOF2" + b"\x00" * 60})
    assert code == 1, out
    for p in ("design/handout.bin: a PDF", "experiments/LO-2/part.obj", "design/part.dat: an ASCII STL"):
        assert p in out, p + "\n" + out
    for p in ("templates/fonts/evil.ttf", "templates/fonts/evil.otf", "design/web.woff2"):
        assert f"NOTICE      {p}" in out, p + "\n" + out


@case
def test_new_image_needs_notice(t):
    png = b"\x89PNG\r\n\x1a\n" + b"\x00" * 200
    code, out = built(t, {"design/style/new.png": png})
    assert code == 1 and "NOTICE      design/style/new.png" in out, out


@case
def test_new_image_with_notice_passes(t):
    png = b"\x89PNG\r\n\x1a\n" + b"\x00" * 200
    code, out = built(t, {"design/style/new.png": png}, notice=True)
    assert code == 0, out


@case
def test_contrib_1_untracked_not_counted(t):
    """a file a locale build leaves behind (locales/_first_pass/...) is untracked: not a change, but named"""
    t.write("locales/_first_pass/it/LO-2.json", "{}\n")
    t.write("templates/new.css", "p{}\n")
    code, out = t.check(stage=False)
    assert code == 0 and "GATE: PASS" in out and "SHARED" not in out, out
    assert "WARNING" in out and "locales/_first_pass/it/LO-2.json" in out, out
    r = run([sys.executable, "-I", os.path.join(t.root, "tools", "unchanged.py"), "mode", "--base", "base"], t.root)
    assert r.stdout.strip() == "fast", r.stdout + r.stderr


@case
def test_contrib_10_pages_viewed(t):
    wording_fix(t)
    t.all_pass("LO-2")
    t.enus_pass("LO-2")
    n = t.pages("LO-2")
    t.verdict("LO-2", "F", 5, pages_viewed=[f"dist/preview/LO-2/page-{k}.png" for k in (2, 6, 7, 8, 11)])
    code, out = t.check()
    assert code == 1 and f"pages_viewed lists 5 of the {n} page images" in out, out
    v = t.verdict("LO-2", "F", 5)
    del v["pages_viewed"]
    json.dump(v, open(os.path.join(t.root, "judges/verdicts/LO-2/round-1/F.json"), "w"))
    code, out = t.check()
    assert code == 1 and "pages_viewed is missing" in out, out


def test_new_episode_stages_match_contributing():
    """CONTRIBUTING.md section 5 and tools/new_episode.py list the same stages, in the same order"""
    src = open(os.path.join(REPO, "tools", "new_episode.py"), encoding="utf-8").read()
    block = src[src.index("STAGES = ["):src.index("\n]\n", src.index("STAGES = [")) + 3]
    ns = {}
    exec(block, ns)
    want = "| stage | brief |\n|---|---|\n" + "".join(f"| {a} | {b} |\n" for a, b in ns["STAGES"])
    doc = open(os.path.join(REPO, "CONTRIBUTING.md"), encoding="utf-8").read()
    assert want in doc, "CONTRIBUTING.md section 5 stage table differs from tools/new_episode.py STAGES:\n" + want
    assert '"status": "planned"' in src, "a bare skeleton must say planned, not prepared"


def test_every_tool_compiles_and_new_episode_runs():
    """tools/new_episode.py shipped with a syntax error in 0.1.0 to 0.2.1: nothing ever ran it"""
    import glob
    for f in glob.glob(os.path.join(REPO, "tools", "**", "*.py"), recursive=True):
        compile(open(f, encoding="utf-8").read(), f, "exec")
    os.makedirs(os.path.join(REPO, "scratch"), exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="new-episode-", dir=os.path.join(REPO, "scratch"))
    try:
        for d in ("tools", "design", "templates", "experiments/SPEC_TEMPLATE.md", "content/map"):
            src, dst = os.path.join(REPO, d), os.path.join(tmp, d)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.isdir(src):
                shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"))
            else:
                shutil.copy2(src, dst)
        y = os.path.join(tmp, "design", "topic_codes.yaml")
        t = open(y, encoding="utf-8").read()
        t2 = re.sub(r"(?m)^experiments:[^\n]*\n", lambda m: m.group(0) + "  MC+99: {was: null, topic: MC, tier: optional, branches_from: MC-1, row: R01}\n", t, count=1)
        assert t2 != t
        open(y, "w", encoding="utf-8").write(t2)
        r = run([sys.executable, "tools/new_episode.py", "MC+99", "--title", "A Test"], tmp)
        assert r.returncode == 0, r.stdout + r.stderr
        story = open(os.path.join(tmp, "content", "MC+99", "story.md"), encoding="utf-8").read()
        assert "Extra from station 2" in story and story.count("+++ page card") == 4, story[:900]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_requirements_agree():
    """one environment: every pin of tools/qr/requirements.txt is the same in requirements.txt"""
    def pins(rel):
        out = {}
        for ln in open(os.path.join(REPO, rel), encoding="utf-8"):
            m = re.match(r"^([A-Za-z0-9_.-]+)==(\S+)", ln.strip())
            if m:
                out[m.group(1).lower().replace("_", "-")] = m.group(2)
        return out
    root, qr = pins("requirements.txt"), pins("tools/qr/requirements.txt")
    bad = {k: (v, root.get(k)) for k, v in qr.items() if root.get(k) != v}
    assert not bad, f"tools/qr/requirements.txt pins differ from requirements.txt: {bad}"


# ---------------------------------------------------------------------------------------------------- round 3
def load_by_path(rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(REPO, rel))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_red_team_a10_site_download_links():
    """(a) check_site: a download link is the release prefix plus exactly one safe asset name"""
    cs = load_by_path("tools/site/check_site.py", "sj_check_site")
    repo = "danielsan24/stemjourney"
    pre = f"https://github.com/{repo}/releases/latest/download/"
    assert cs.download_name(pre + "MS-1-booklet-it-IT.pdf", repo) == "MS-1-booklet-it-IT.pdf"
    for bad in (pre + "../../../../rt-marker/stemjourney/releases/latest/download/x.pdf", pre + "a/b.pdf",
                pre + "%2e%2e%2fx.pdf", pre + "x.pdf?y=1", pre + "x.pdf#f", pre + "x\\y.pdf", pre + "x y.pdf",
                pre + "..x.pdf", pre + ".x.pdf", "http://github.com/" + repo + "/releases/latest/download/x.pdf",
                "https://github.com.evil.example/" + repo + "/releases/latest/download/x.pdf",
                "https://github.com/other/stemjourney/releases/latest/download/x.pdf"):
        assert cs.download_name(bad, repo) is None, bad


def test_site_pages_base_refresh_javascript():
    cs = load_by_path("tools/site/check_site.py", "sj_check_site2")
    repo = "danielsan24/stemjourney"
    site = os.path.join(REPO, "site")
    assert cs.page_problems("404.html", '<base href="/stemjourney/">', repo, site) == []
    assert cs.page_problems("it/index.html", '<base href="/stemjourney/">', repo, site)
    assert cs.page_problems("404.html", '<base href="https://evil.example/">', repo, site)
    assert cs.page_problems("it/index.html", '<meta http-equiv="refresh" content="0; url=../en/">', repo, site)
    assert cs.page_problems("q/it.html", '<meta http-equiv="refresh" content="0; url=../it/">', repo, site) == []
    assert cs.page_problems("q/it.html", '<meta http-equiv="refresh" content="0; url=https://evil.example/">', repo, site)
    assert cs.page_problems("it/index.html", '<a href=" JavaScript:alert(1)">x</a>', repo, site)
    assert cs.page_problems("it/index.html", '<img src="data:image/png;base64,AAAA">', repo, site)


def test_release_asset_names():
    """(b) release_assets.py refuses a name that is not one safe URL segment"""
    ra = load_by_path("tools/release_assets.py", "sj_release_assets")
    assert ra.bad_names(["MS-1-booklet-en.pdf", "SHA256SUMS.txt", "journey-map-en-US-tabloid.pdf"]) == []
    for n in ("../../../../rt-marker/x.pdf", "a/b.pdf", "x%2f.pdf", "x?.pdf", ".hidden", "x y.pdf", "x..pdf"):
        assert ra.bad_names([n]) == [n], n
    names = [a["name"] for a in json.load(open(os.path.join(REPO, "release", "assets.json"), encoding="utf-8"))["assets"]]
    assert ra.bad_names(names) == [], "release/assets.json holds an unsafe asset name"


@case
def test_release_and_site_sources_protected(t):
    """(c) the asset list and the site config are protected"""
    for rel in ("release/assets.json", "release/ASSETS.md", "tools/site/check_site.py"):
        t.write(rel, "changed\n")
    code, out = t.check()
    for rel in ("release/assets.json", "release/ASSETS.md", "tools/site/check_site.py"):
        assert f"PROTECTED  {rel}:" in out, rel + "\n" + out


@case
def test_red_team_a50_first_pass_baseline(t):
    t.write("locales/_first_pass/it/LO-2.json", '{"s.p02.01": {"len": 100, "src": "abc"}}\n')
    t.git("add", "-A")
    t.git("commit", "-qm", "baseline")
    t.git("tag", "-f", "base")
    t.edit("locales/_first_pass/it/LO-2.json", '"len": 100', '"len": 10')      # lowers the floor
    t.write("locales/_first_pass/it/LO-1.json", "{}\n")                           # a new one: allowed
    code, out = t.check()
    assert code == 1 and "PROTECTED  locales/_first_pass/it/LO-2.json" in out, out
    assert "locales/_first_pass/it/LO-1.json" not in out.split("WARNING")[0], out
    os.remove(os.path.join(t.root, "locales/_first_pass/it/LO-2.json"))
    code, out = t.check()
    assert code == 1 and "PROTECTED  locales/_first_pass/it/LO-2.json" in out, out


TESTS = [v for k, v in sorted(globals().items()) if k.startswith("test_")]

if __name__ == "__main__":
    # each test works in its own temporary folder, so they run side by side; an error that is not an assertion fails too
    from concurrent.futures import ThreadPoolExecutor

    def one(fn):
        try:
            fn()
            return None
        except Exception as e:
            return f"{e.__class__.__name__}: {e}"
    failed = 0
    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as ex:
        for fn, err in zip(TESTS, ex.map(one, TESTS)):
            failed += err is not None
            print(f"ok    {fn.__name__}" if err is None else f"FAIL  {fn.__name__}\n{err}")
    print(f"{len(TESTS) - failed}/{len(TESTS)} passed")
    sys.exit(1 if failed else 0)
