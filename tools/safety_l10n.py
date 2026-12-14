#!/usr/bin/env python3
"""SAFETY.md in every locale (closing-gaps Task 5, 2026-11-26).

  safety_l10n.py en-US      write locales/en-US/SAFETY.md: the English SAFETY.md through the en-US word table
                            (locales/en-US/shared.yaml; never inside paths or `code`)
  safety_l10n.py publish    copy each locales/<lang>/SAFETY.md to dist/<locale>/SAFETY.md and render a PDF beside it
                            with tools/render.py (A4; en-US Letter), unchanged booklet templates
  safety_l10n.py check      report each localized SAFETY.md as OK or STALE: stale when the English SAFETY.md is newer
                            (git commit time, or file time when uncommitted) or when it differs from the English in
                            the number of headings, list items or numbers. Exit 1 if any is stale or missing.

The localized file starts with a comment line `<!-- source: SAFETY.md sha256 <hash> -->` naming the English text it
was made from; `check` also reports STALE when the English text has changed since (hash differs).
"""
import hashlib, os, re, subprocess, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN = os.path.join(ROOT, "SAFETY.md")


def registry():
    return yaml.safe_load(open(os.path.join(ROOT, "locales", "locales.yaml"), encoding="utf-8"))["locales"]


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def body(text):
    return re.sub(r"^<!--.*?-->\n", "", text, flags=re.S)


def shape(text):
    t = body(text)
    t_nocode = re.sub(r"`[^`]*`", "", t)
    return {"headings": len(re.findall(r"(?m)^#{1,6} ", t)),
            "list items": len(re.findall(r"(?m)^\s*[-*] ", t)),
            "numbers": sorted(re.findall(r"\d+(?:[.,]\d+)?", t_nocode.replace(" ", " ")))}


def norm_numbers(ns):
    return sorted(n.replace(",", ".") for n in ns)


def mtime_git(path):
    r = subprocess.run(["git", "log", "-1", "--format=%ct", "--", os.path.relpath(path, ROOT)], cwd=ROOT, capture_output=True, text=True)
    dirty = subprocess.run(["git", "status", "--porcelain", "--", os.path.relpath(path, ROOT)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if r.stdout.strip() and not dirty:
        return int(r.stdout.strip())
    return int(os.path.getmtime(path))


def en_us_text():
    """the English SAFETY.md through the en-US table (also used by tools/l10n.py enus-check)"""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import l10n
    words = l10n.word_table((yaml.safe_load(open(os.path.join(ROOT, "locales", "en-US", "shared.yaml"), encoding="utf-8")) or {}).get("words"))
    text = open(EN, encoding="utf-8").read()
    # line by line, so headings and list markers are never touched by a table entry
    return "\n".join(words(l) for l in text.split("\n"))


def make_en_us():
    out = os.path.join(ROOT, "locales", "en-US", "SAFETY.md")
    res = en_us_text()
    open(out, "w", encoding="utf-8").write(f"<!-- source: SAFETY.md sha256 {sha(EN)} (en-US: the English through locales/en-US/shared.yaml) -->\n" + res)
    print(os.path.relpath(out, ROOT))


def publish():
    for loc, cfg in registry().items():
        src = os.path.join(ROOT, "locales", cfg["lang"], "SAFETY.md")
        if not os.path.exists(src):
            print(f"{loc}: no locales/{cfg['lang']}/SAFETY.md"); continue
        d = os.path.join(ROOT, "dist", loc); os.makedirs(d, exist_ok=True)
        md = os.path.join(d, "SAFETY.md")
        open(md, "w", encoding="utf-8").write(body(open(src, encoding="utf-8").read()))
        fmt = "pdf-letter" if cfg.get("paper") == "letter" else "pdf-a4"
        pdf = os.path.join(d, fmt, "SAFETY.pdf")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), "booklet", md, "--format", fmt, "--out", pdf],
                           capture_output=True, text=True)
        print(f"{loc}: {os.path.relpath(md, ROOT)}" + (f", {os.path.relpath(pdf, ROOT)}" if r.returncode == 0 else f"; PDF failed: {r.stderr[-200:]}"))


def check():
    en_text = open(EN, encoding="utf-8").read(); en_shape = shape(en_text); en_t = mtime_git(EN); bad = 0
    rows = []
    for loc, cfg in registry().items():
        p = os.path.join(ROOT, "locales", cfg["lang"], "SAFETY.md")
        if not os.path.exists(p):
            rows.append((loc, "MISSING", "")); bad += 1; continue
        t = open(p, encoding="utf-8").read(); s = shape(t); why = []
        m = re.match(r"<!-- source: SAFETY.md sha256 ([0-9a-f]{64})", t)
        if not m or m.group(1) != sha(EN):
            why.append("the English SAFETY.md changed since this was made" if m else "no source line")
        if en_t > mtime_git(p):
            why.append("the English SAFETY.md is newer")
        for k in ("headings", "list items"):
            if s[k] != en_shape[k]:
                why.append(f"{k}: {s[k]} here, {en_shape[k]} in English")
        if norm_numbers(s["numbers"]) != norm_numbers(en_shape["numbers"]):
            why.append(f"numbers differ: {norm_numbers(s['numbers'])} vs {norm_numbers(en_shape['numbers'])}")
        rows.append((loc, "STALE" if why else "OK", "; ".join(why))); bad += bool(why)
    for loc, st, why in rows:
        print(f"SAFETY {loc}: {st}" + (f" — {why}" if why else ""))
    return bad


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "en-US":
        make_en_us()
    elif cmd == "publish":
        publish()
    else:
        sys.exit(1 if check() else 0)
