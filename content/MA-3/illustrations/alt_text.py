#!/usr/bin/env python3
"""MA-3 alt text (pattern of content/MS-2/illustrations/alt_text.py). The technical figures written by make_figs.py and
make_comic_figs.py carry their alt text as their <title>; this adds role="img" and aria-label from that title, and
prefixes every id defined in the file (clip paths) with the file's name, so figures inlined in one page never share an
id (COMIC_HOWTO §7.4). Comic pages, cover, strips, tiles and the activity carry their own <title> from tools/comic.py /
make_comic.py (OWN_TITLE) and are not changed. Run after make_figs.py and make_comic.py."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OWN_TITLE = {"cover.svg", "facts.svg", "whoswho.svg", "mapmark.svg", "activity.svg", "stamp.svg", "comic-1.svg", "comic-2.svg",
             "comic-3.svg", "comic-4.svg", "comic-5.svg", "life-dice.svg", "life-coin.svg", "life-heights.svg",
             "cad-board.svg", "cad-board-bare.svg", "cad-board-book.svg", "cad-board-hill.svg", "cad-board-lie.svg", "cad-board-hill-2.svg", "cad-board-hill-6.svg", "cad-board-hill-4.svg", "cad-board-paths.svg"}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def apply(folder=HERE):
    missing = []
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".svg") or name in OWN_TITLE or name.startswith("."):
            continue
        p = os.path.join(folder, name)
        t = open(p, encoding="utf-8").read()
        m = re.search(r"<title>(.*?)</title>", t, re.S)
        if not m or not m.group(1).strip():
            missing.append(name)
            continue
        alt = m.group(1).strip()
        alt = alt.replace("&amp;", "&").replace("&lt;", "<").replace("&quot;", '"').replace("&#x27;", "'")
        s = re.search(r"<svg\b[^>]*>", t)
        tag = re.sub(r'\s(role|aria-label)="[^"]*"', "", s.group(0))
        tag = tag[:-1] + f' role="img" aria-label="{esc(alt)}">'
        t = t[:s.start()] + tag + t[s.end():]
        pre = re.sub(r"[^a-z0-9]", "", name[:-4].lower()) + "-"
        for i in set(re.findall(r'\sid="([^"]+)"', t)):
            if i.startswith(pre):
                continue
            t = t.replace(f'id="{i}"', f'id="{pre}{i}"').replace(f"url(#{i})", f"url(#{pre}{i})").replace(f'href="#{i}"', f'href="#{pre}{i}"')
        open(p, "w", encoding="utf-8").write(t)
    assert not missing, f"no alt text (<title>) in {missing}"


if __name__ == "__main__":
    apply()
    print("alt text written")
