#!/usr/bin/env python3
"""Check that this machine can run the tools: Python 3.12, the packages of requirements.txt, a Chrome.

  setup_check.py          exit 0 when everything is there, 1 otherwise (a missing Chrome is a warning)
  setup_check.py --passed it-IT
                          print the episodes whose edition in locales/STATUS.md is not a draft (for make build-locale)
  setup_check.py --cad-qty MS-1
                          print the part quantities recorded in experiments/<id>/cad/check_mesh.json as JSON (for make cad-check)
  setup_check.py --cad-opts MS-1
                          print the cad_check.py options the judged check_mesh.json was produced with: --brim (summary.a1mini.brim_parts),
                          --minwall (min_wall_override_mm of a part), --flight (a part that passes with a 5th-percentile wall under
                          1.15 mm and no recorded override: only --flight allows it)
"""
import json
import re
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MODULES = ["markdown", "yaml", "PIL", "odf", "pymupdf", "pypdf", "reportlab", "svgelements", "svgpathtools",
           "shapely", "numpy", "build123d", "trimesh", "scipy", "networkx", "rtree", "lxml"]


def passed(locale):
    """Episode ids of locales/STATUS.md whose cell for this locale has a PDF mark and is not only 'translated'."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    rows = open(os.path.join(root, "locales", "STATUS.md"), encoding="utf-8").read().splitlines()
    head = next(r for r in rows if r.startswith("| episode"))
    cols = [c.strip() for c in head.strip("|").split("|")]
    if locale not in cols:
        sys.exit(f"unknown locale {locale}: one of {', '.join(cols[1:])}")
    i = cols.index(locale)
    out = []
    for r in rows:
        c = [x.strip() for x in r.strip("|").split("|")]
        if len(c) == len(cols) and re.fullmatch(r"[A-Z]{2}[+-]\d", c[0]) and "\u2714" in c[i] and "translated" not in c[i]:
            out.append(c[0])
    return out


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cad-qty":
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        d = json.load(open(os.path.join(root, "experiments", sys.argv[2], "cad", "check_mesh.json"), encoding="utf-8"))
        print(json.dumps({os.path.splitext(os.path.basename(p["file"]))[0]: p.get("qty_in_episode", 0) for p in d["parts"]}))
        return 0
    if len(sys.argv) == 3 and sys.argv[1] == "--cad-opts":
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        d = json.load(open(os.path.join(root, "experiments", sys.argv[2], "cad", "check_mesh.json"), encoding="utf-8"))
        nm = lambda p: os.path.splitext(os.path.basename(p["file"]))[0]
        brim = d["summary"].get("a1mini", {}).get("brim_parts") or []
        mw = [f"{nm(p)}={p['min_wall_override_mm']}" for p in d["parts"] if "min_wall_override_mm" in p]
        fl = [nm(p) for p in d["parts"] if "min_wall_override_mm" not in p and p.get("ok")
              and (p.get("wall", {}).get("p05_mm") or 9) < 1.15]
        print(" ".join((["--brim", ",".join(brim)] if brim else []) + (["--minwall", ",".join(mw)] if mw else [])
                       + (["--flight", ",".join(fl)] if fl else [])))
        return 0
    if len(sys.argv) == 3 and sys.argv[1] == "--passed":
        print(" ".join(passed(sys.argv[2])))
        return 0
    bad = 0
    if sys.version_info[:2] != (3, 12):
        print(f"WARN python: {sys.version.split()[0]}, the tools were built with 3.12")
    for m in MODULES:
        try:
            importlib.import_module(m)
        except Exception as e:
            print(f"FAIL import {m}: {e}")
            bad += 1
    import render
    if os.path.exists(render.CHROME) or render.CHROME.count(os.sep) == 0:
        print(f"ok chrome: {render.CHROME}")
    else:
        print(f"WARN chrome not found ({render.CHROME}): install Google Chrome or Chromium, or set CHROME_BIN")
    if sys.platform != "darwin":
        print("WARN fonts: booklets are laid out with macOS system fonts; on this system a build uses other fonts and its layout checks are not the judged ones")
    print("setup:", "FAIL" if bad else "ok")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
