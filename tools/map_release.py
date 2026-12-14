#!/usr/bin/env python3
"""Build the journey map files of one locale, or the English two-sheet version (closing-gaps Task 4, 2026-11-26).

  map_release.py it-IT | fr-FR | es-ES | de-DE | en-US      every file of that locale
  map_release.py en                                          only the English two-sheet version (the A3 map is untouched)

Per locale:  content/map/journey_map.<locale>.svg (tools/build_map.py --locale; en-US with --fs-pt 9.57 so it prints
             >= 9 pt on Tabloid), dist/<locale>/pdf-a3/journey_map.pdf (en-US: dist/en-US/pdf-tabloid/, 11 x 17 in),
             the two-sheet version dist/<locale>/pdf-a3/journey_map_2xA4.pdf (en-US: pdf-tabloid/journey_map_2xLetter.pdf)
             with its companion note (.md), and dist/<locale>/preview/journey_map.png.
English:     dist/pdf-a3/journey_map_2xA4.pdf (+ .md) from dist/pdf-a3/journey_map.pdf.
Exit 1 if the map build reports a CHECK line or the type is under 9 pt on the big sheet.
"""
import os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
EN_US_FS, TABLOID = 9.57, 279.4 / 297.0


def run(args):
    r = subprocess.run([PY] + args, cwd=ROOT, capture_output=True, text=True)
    sys.stdout.write(r.stdout); sys.stderr.write(r.stderr)
    return r.returncode


def main():
    loc = sys.argv[1]
    if loc == "en":
        sys.exit(run(["tools/map_split.py", "dist/pdf-a3/journey_map.pdf", "--paper", "a4", "--out", "dist/pdf-a3/journey_map_2xA4.pdf"]))
    us = loc == "en-US"
    svg = f"content/map/journey_map.{loc}.svg"
    fmt = "pdf-tabloid" if us else "pdf-a3"
    pdf = f"dist/{loc}/{fmt}/journey_map.pdf"
    args = ["tools/build_map.py", "--locale", loc, "--out", svg, "--png", f"dist/{loc}/preview/journey_map.png", "--min-pt", "9"]
    if us:
        args += ["--fs-pt", str(EN_US_FS), "--print-scale", f"{TABLOID:.4f}"]
    rc = run(args)
    rc |= run(["tools/render.py", "map", svg, "--format", fmt, "--out", pdf])
    rc |= run(["tools/map_split.py", pdf, "--paper", "letter" if us else "a4", "--locale", loc,
               "--fs-pt", str(EN_US_FS if us else 9.3),
               "--out", f"dist/{loc}/{fmt}/journey_map_2x{'Letter' if us else 'A4'}.pdf"])
    sys.exit(1 if rc else 0)


if __name__ == "__main__":
    main()
