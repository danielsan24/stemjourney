#!/usr/bin/env python3
"""Who's who strip for booklet page 2 (HUMAN_DIRECTIVES 12; how-to: design/COMIC_HOWTO.md §3).

A compact band across the page width (182 mm, about 22-28 mm high): for each character in the booklet, a small
on-model head in a round frame (a cropped <use> of the character's front-facing symbol in design/style/assets.svg:
never redrawn, never mirrored), the name and a 2-3-word role (STORY_BIBLE §3; comic.ROLES). Text is >= 11 pt
(name 4.2 mm bold = 11.9 pt, role 3.9 mm = 11.06 pt).

    import sys; sys.path.insert(0, "<root>/tools")
    from whoswho import whoswho
    whoswho(["mira", "teo", "pia", "ines", "rosa", "coil"], F("whoswho.svg"))        # order = the order you want
    whoswho(cast, F("whoswho.svg"), roles={"rosa": "lost her bird"})               # override a role (2-3 words)

    # or take the cast from the name lint, so the strip lists exactly who is drawn in the comic:
    cast = comic.check_names([(3, pg1), (4, pg2), (5, pg3), (9, pg4), (10, pg5)])
    whoswho(cast, F("whoswho.svg"))

story.md (page 2, under "## What you need" or above the Grown-up check):
    ![](illustrations/whoswho.svg){.comic}
Layout: "auto" puts the name and role beside the head when everything fits on one row (up to about 5 characters),
otherwise under the head (6 characters). The SVG carries its own <title> ("Who's who: Mira, measures; ...").

CLI demo: .venv/bin/python tools/whoswho.py out.svg mira teo pia ines rosa coil
"""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comic import ASSETS, DISPLAY, FONT, HEADS, INK, PAPER, ROLES, cap_w, viewbox  # noqa: E402
from stable_id import stable_id  # noqa: E402

NAME_MM = 4.2     # 11.9 pt bold
ROLE_MM = 3.9     # 11.06 pt
HEAD_TINT = "#fff1c2"
# crop of each front-facing symbol (symbol units): centre and half-size of the square shown in the round frame
CROP = {
    "mira": ("mira-stand", 100, 68, 46),
    "teo": ("teo-stand", 100, 82, 50),
    "pia": ("pia-stand", 100, 70, 46),
    "ines": ("ines-stand", 100, 54, 40),
    "rosa": ("rosa-stand", 100, 60, 42),
    "coil": ("coil-idle", 64, 44, 52),
}


def _head(rel, who, cx, cy, r, uid):
    sid, sx, sy, s = CROP[who]
    vb = viewbox(sid)
    cid = f"{uid}-{who}"
    return (f'<clipPath id="{cid}"><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}"/></clipPath>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{HEAD_TINT}"/>'
            f'<g clip-path="url(#{cid})"><svg x="{cx - r:.2f}" y="{cy - r:.2f}" width="{2 * r:.2f}" height="{2 * r:.2f}" '
            f'viewBox="{sx - s:g} {sy - s:g} {2 * s:g} {2 * s:g}">'
            f'<use href="{rel}#{sid}" x="{vb[0]:g}" y="{vb[1]:g}" width="{vb[2]:g}" height="{vb[3]:g}"/></svg></g>'
            f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="none" stroke="{INK}" stroke-width="0.6"/>')


def _text(x, y, s, size, bold, anchor="start"):
    return (f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="{FONT}" font-size="{size:.2f}" '
            f'font-weight="{700 if bold else 500}" fill="{INK}">{html.escape(s)}</text>')


def _lines(role, width):
    """role on one line, or split into two balanced lines when it is wider than width"""
    if cap_w(role, ROLE_MM) <= width or " " not in role:
        return [role]
    ws = role.split()
    best = min(range(1, len(ws)), key=lambda k: max(cap_w(" ".join(ws[:k]), ROLE_MM), cap_w(" ".join(ws[k:]), ROLE_MM)))
    return [" ".join(ws[:best]), " ".join(ws[best:])]


def whoswho(cast, out, roles=None, names=None, w=182.0, layout="auto", title="Who's who"):
    """Write the strip to out (SVG, 1 unit = 1 mm). cast: comic character keys (mira teo pia ines rosa coil).
    Returns (out, height_mm)."""
    roles = {**ROLES, **(roles or {})}
    names = {**DISPLAY, **(names or {})}
    for who in cast:
        if who not in CROP:
            raise KeyError(f"who's who: unknown character {who!r} (known: {', '.join(CROP)})")
    rel = os.path.relpath(ASSETS, os.path.dirname(os.path.abspath(out))).replace(os.sep, "/")
    uid = stable_id("ww", out, 8)   # was hash(path): different in every Python run
    n = len(cast)
    tl = title.split(" ", 1) if " " in title else [title]       # label stacked on two lines: "Who's" / "who"
    lbl_w = max(cap_w(t, NAME_MM) for t in tl) + 3.5
    avail = w - lbl_w - 1.5
    gap = 3.0
    # side layout: head r 9.5 + text beside
    r_side = 9.5
    side_w = [2 * r_side + 2 + max(cap_w(names[c], NAME_MM), max(cap_w(l, ROLE_MM) for l in _lines(roles[c], 26)))
              for c in cast]
    if layout == "auto":
        layout = "side" if sum(side_w) + gap * (n - 1) <= avail else "below"
    o = []
    if layout == "side":
        h = 2 * r_side + 4
        extra = (avail - sum(side_w) - gap * (n - 1)) / max(1, n)
        x = lbl_w + 1.5
        for c, cw in zip(cast, side_w):
            x += extra / 2
            cy = h / 2
            o.append(_head(rel, c, x + r_side, cy, r_side, uid))
            tx = x + 2 * r_side + 2
            rl = _lines(roles[c], 26)
            block = NAME_MM * 1.2 + len(rl) * ROLE_MM * 1.2
            ty = cy - block / 2 + NAME_MM * 0.95
            o.append(_text(tx, ty, names[c], NAME_MM, True))
            for i, l in enumerate(rl):
                o.append(_text(tx, ty + NAME_MM * 1.2 + i * ROLE_MM * 1.2, l, ROLE_MM, False))
            x += cw + extra / 2 + gap
    else:
        r = 6.6
        lim = 99.0                         # roles on one line when they fit, else wrap the widest at 22 mm
        cell = [max(2 * r, cap_w(names[c], NAME_MM), max(cap_w(l, ROLE_MM) for l in _lines(roles[c], lim))) for c in cast]
        if sum(cell) + 1.5 * n > avail:
            lim = 22.0
            cell = [max(2 * r, cap_w(names[c], NAME_MM), max(cap_w(l, ROLE_MM) for l in _lines(roles[c], lim)))
                    for c in cast]
        nlines = max(len(_lines(roles[c], lim)) for c in cast)
        h = 1 + 2 * r + 1.4 + NAME_MM * 1.15 + nlines * ROLE_MM * 1.18 + 0.6
        extra = (avail - sum(cell)) / n
        if extra < 1.5:
            raise SystemExit(f"who's who: {n} characters do not fit in {w} mm (short the roles or split the strip)")
        x = lbl_w + 1.5
        for c, cw in zip(cast, cell):
            cx = x + (cw + extra) / 2
            o.append(_head(rel, c, cx, 1 + r, r, uid))
            ty = 1 + 2 * r + 1.4 + NAME_MM * 0.9
            o.append(_text(cx, ty, names[c], NAME_MM, True, "middle"))
            for i, l in enumerate(_lines(roles[c], lim)):
                o.append(_text(cx, ty + NAME_MM * 1.12 + i * ROLE_MM * 1.18, l, ROLE_MM, False, "middle"))
            x += cw + extra
    # label, rotated-free: "Who's who" in bold on the left, vertically centred
    lab = "".join(_text(0, h / 2 + NAME_MM * (0.35 + 1.15 * (i - (len(tl) - 1) / 2)), t, NAME_MM, True)
                  for i, t in enumerate(tl))
    sep = f'<path d="M{lbl_w - 1.5:.2f},1.5 L{lbl_w - 1.5:.2f},{h - 1.5:.2f}" stroke="{INK}" stroke-width="0.4"/>'
    desc = html.escape(f"{title}: " + "; ".join(f"{names[c]}, {roles[c]}" for c in cast))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.1f}mm" height="{h:.1f}mm" '
           f'role="img" aria-label="{desc}"><title>{desc}</title>{lab}{sep}{"".join(o)}</svg>')
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, "w", encoding="utf-8").write(svg)
    print(f"{out}: who's who, {n} characters, {layout} layout, {h:.1f} mm high")
    return out, h


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    whoswho(sys.argv[2:], sys.argv[1])
