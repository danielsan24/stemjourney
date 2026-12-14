#!/usr/bin/env python3
"""FL-4 alt text (judge R): every non-comic SVG gets role="img" and an aria-label from its <title> (the figure scripts
write each title from what is drawn; ALT below overrides). Before the result page (page 11) no alt text says which
syringe lifts the box higher. Also prefixes every id in a file with the file's name, so figures inlined on one page
never share a clip-path id (COMIC_HOWTO 7.4). Safe to re-run."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ALT = {
    "bom.svg": "Parts to print: one stand (two rails for the jug, the holder for the lift syringe, the box channel with its top bar, and the tube clip; letter M on its base) and one box.",
    "parts-7.svg": "Parts for the build: printed, one stand and one box; from home, the thin, wide and lift syringes, the tube and paper.",
    "life-brakes.svg": "A car's brake pedal; a thin tube of liquid runs from it to a brake beside the wheel (cut away). No person.",
    "life-digger.svg": "A digger on a building site lifts its arm; a shiny cylinder pushes the arm up.",
    "life-chair.svg": "A hairdresser's chair; a foot pumps the pedal beside its base, and the seat goes up.",
    "life-spider.svg": "A jumping spider straightens its back legs to jump.",
}
OWN_TITLE = {"cover.svg", "facts.svg", "kit.svg", "mapmark.svg", "whoswho.svg", "activity.svg", "comic-1.svg", "comic-2.svg",
             "comic-3.svg", "comic-4.svg", "comic-5.svg"}
SKIP = re.compile(r"^cad-")      # the CAD renders are only nested inside other figures


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def prefix_ids(t, stem):
    ids = set(re.findall(r'\bid="([^"]+)"', t))
    ids = {i for i in ids if not i.startswith(stem + "-")}
    for i in sorted(ids, key=len, reverse=True):
        n = f"{stem}-{i}"
        t = t.replace(f'id="{i}"', f'id="{n}"').replace(f"url(#{i})", f"url(#{n})").replace(f'href="#{i}"', f'href="#{n}"')
    return t


def apply(folder=HERE):
    missing = []
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".svg") or SKIP.match(name):
            continue
        p = os.path.join(folder, name)
        t = open(p, encoding="utf-8").read()
        stem = name[:-4]
        t = prefix_ids(t, stem)
        if name not in OWN_TITLE:
            m0 = re.search(r"<title>(.*?)</title>", t, flags=re.S)
            alt = ALT.get(name) or (m0.group(1) if m0 else None)
            if not alt:
                missing.append(name)
            else:
                alt = alt.replace("&amp;", "&").replace("&lt;", "<").replace("&quot;", '"')
                t = re.sub(r"<title>.*?</title>", "", t, flags=re.S)
                m = re.search(r"<svg\b[^>]*>", t)
                tag = re.sub(r'\s(role|aria-label)="[^"]*"', "", m.group(0))
                tag = tag[:-1] + f' role="img" aria-label="{esc(alt)}">'
                t = t[:m.start()] + tag + f"<title>{esc(alt)}</title>" + t[m.end():]
        open(p, "w", encoding="utf-8").write(t)
    if missing:
        print("WARN no alt text for", missing)


if __name__ == "__main__":
    apply()
