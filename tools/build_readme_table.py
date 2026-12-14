#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Write the table of the 36 Core episodes into README.md, between the two marker comments.

  .venv/bin/python tools/build_readme_table.py           # rewrite the table in README.md
  .venv/bin/python tools/build_readme_table.py --check   # exit 1 if README.md is not what the sources give
  .venv/bin/python tools/build_readme_table.py --print   # print the table only

Sources: site-src/episodes.json (journey order, week, place, English title, age bands) and release/assets.json
(which booklet exists in which edition; asset names exactly as released). Nothing is typed by hand.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
BEGIN = "<!-- episode-table:begin"
END = "<!-- episode-table:end -->"
# (asset locale, column label) in the order of the README's language list
EDITIONS = [("en", "EN"), ("en-US", "US"), ("it-IT", "IT"), ("fr-FR", "FR"), ("es-ES", "ES"), ("de-DE", "DE")]


def load(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return json.load(f)


def ages(bands):
    lo = min(int(b.split("-")[0]) for b in bands)
    hi = max(int(b.split("-")[1]) for b in bands)
    return f"{lo}–{hi}"


def table():
    eps = load("site-src/episodes.json")["languages"]["en"]
    assets = load("release/assets.json")
    pattern = assets["url_pattern"]
    names = {a["name"] for a in assets["assets"]}
    rows = ["| # | week | place | episode | ages | booklet |", "|---:|---:|---|---|---|---|"]
    for n, e in enumerate(eps["episodes"], 1):
        place = eps["places"][str(e["arc"])]["place"]
        links = []
        for loc, label in EDITIONS:
            name = f"{e['id']}-booklet-{loc}.pdf"
            if name in names:
                links.append(f"[{label}]({pattern.replace('<name>', name)})")
        title = e["fields"]["title"].replace("|", "\\|")
        rows.append(f"| {n} | {e['week']} | {place} | **{e['id']}** {title} | {ages(e['bands'])} | {' · '.join(links)} |")
    return "\n".join(rows) + "\n"


def main(argv):
    t = table()
    if "--print" in argv:
        sys.stdout.write(t)
        return 0
    text = open(README, encoding="utf-8").read()
    i, j = text.find(BEGIN), text.find(END)
    if i < 0 or j < i:
        sys.exit("README.md has no episode-table markers")
    head_end = text.index("-->", i) + 3
    new = text[:head_end] + "\n" + t + text[j:]
    if "--check" in argv:
        if new != text:
            print("README.md episode table is out of date: run .venv/bin/python tools/build_readme_table.py")
            return 1
        print("README.md episode table: up to date")
        return 0
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
    print("README.md episode table written (36 rows)" if t.count("\n") == 38 else "README.md episode table written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
