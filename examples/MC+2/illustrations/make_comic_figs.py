#!/usr/bin/env python3
"""MC+2: CAD renders used INSIDE the story (comic pages, cover, map page). Every printed part is the CAD solid in the CAD's
pose (cadfig.py); the device is always seen from the pointer's side. Beside each picture, cad-anchors.json keeps the place
of the points a hand or an arrow must reach (knob, back edge, pointer, bar ends), in the picture's own mm.

Run: .venv/bin/python content/MC+2/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
I, TOP = C.I, C.TOP
H15, H30 = I["h15"], I["h30"]
BENCH = (36, 0)            # the device on the bench, seen from the front and above
ANCH = {}


def render(name, items, view, k, title, anchors=None, pad=1.0, lw=0.35, reg=None):
    P = C.Proj(items, view)
    r = reg or C.region(P, pad)
    w, h = (r[2] - r[0]) * k, (r[3] - r[1]) * k
    Fr = C.Frame(P, r, (0, 0, w, h))
    open(F(name), "w", encoding="utf-8").write(C.svg(w, h, Fr.draw(lw=lw), title=title))
    ANCH[name] = {"_size": [round(w, 2), round(h, 2)], **{n: [round(v, 2) for v in Fr.w(p)] for n, p in (anchors or {}).items()}}


def knob_top(hole, rot, big=False):
    r, loc, z = (I["big_knob_r"], -90, I["gear_t"]) if big else (I["knob_r"], 180, I["gear_t"] + I["handle_t"])
    a = math.radians(rot + loc)
    return (hole[0] + r * math.cos(a), hole[1] + r * math.sin(a), TOP + z + I["body_l"])


def dev(s, gear=None, hole=None, rot=None):
    big = gear == 30
    an = {"back_l": (-46, 76, TOP), "back_r": (46, 76, TOP), "pointer": tuple(C.feat("board", "pointer: tip")), "read": (0, I["y_back"], TOP + 5.2),
          "bar_l": (I["travel"] / 2 - s - I["bar_l"] / 2, -11, TOP + 5), "bar_r": (I["travel"] / 2 - s + I["bar_l"] / 2, -11, TOP + 5),
          "bar_mid": (I["travel"] / 2 - s, -11, TOP + 5)}
    it = C.board() + C.bar(s) + C.guides(2)
    if gear:
        h = I[hole]
        r = rot if rot is not None else I["st15" if hole == "h15" else "st30"] + (C.turn(gear, s) if s else 0)
        it += C.gear(gear, h, r)
        if not big:
            it += C.handle(h, r)
        it += C.knob(h, r, big=big)
        an["knob"] = knob_top(h, r, big)
        an["axis"] = (h[0], h[1], TOP + 8)
        an["mesh"] = (0, 0.5, TOP + 5)
    return it, an


def main():
    k = 0.4
    for name, a, t in (("cad-dev-0.svg", (0,), "The board with the bar at 0 on its two pins; no gear (CAD render)."),
                       ("cad-dev-pushed.svg", (112,), "The bar pushed far to the left along its two pins; no gear (CAD render)."),
                       ("cad-dev-h30.svg", (0, 15, "h30", 90 - 150), "The small gear in hole 30 with the handle and the knob; the bar at 0 (CAD render)."),
                       ("cad-dev-h15.svg", (94.04, 15, "h15"), "The small gear in hole 15; the bar has slid to the left, a little past mark 3 (CAD render)."),
                       ("cad-dev-big.svg", (119.9, 30, "h30"), "The big gear in hole 30; the bar at its end stop, mark 4 (CAD render).")):
        it, an = dev(*a)
        render(name, it, BENCH, k, t, an)
    # single parts, as they lie or are held
    render("cad-board.svg", C.board(), BENCH, k, "The board alone (CAD render).")
    up = lambda n, **q: [C.Item(n, **q)]
    render("cad-bar-back.svg", up("bar", tilt=[("x", 180)], marks=False), (68, 0), k, "The bar from behind: its numbers face away (CAD render).")
    render("cad-handle.svg", up("handle", rz=20), (40, 0), k, "The handle alone (CAD render).")
    render("cad-g15.svg", up("gear15", rz=90), (72, 0), k, "The small gear (CAD render).")
    render("cad-g30.svg", up("gear30", rz=90), (72, 0), k, "The big gear (CAD render).")
    render("cad-g15-flat.svg", up("gear15", rz=90), (36, 0), k, "The small gear lying flat (CAD render).")
    render("cad-g30-flat.svg", up("gear30", rz=90), (36, 0), k, "The big gear lying flat (CAD render).")
    # two gears that touch, flat on the bench: centres 45 mm apart, the teeth between each other (MC-1's pair)
    a15 = 180.0
    pair = [C.Item("gear30", at=(0, 0, 0), rz=0), C.Item("gear15", at=(45, 0, 0), rz=a15 + 12)]
    render("cad-pair.svg", pair, (50, 0), k, "The big gear and the small gear flat on the bench, teeth touching (CAD render).", {"c30": (0, 0, 6), "c15": (45, 0, 6)})
    # close-ups for the comic's round pictures
    it, _ = dev(0, 15, "h30", 90 - 150)
    P = C.Proj([i for i in it if i.name in ("board", "bar", "gear15")], (62, 0))
    c = P.p((0, 7.6, TOP + 6))
    render("cad-gap.svg", [i for i in it if i.name in ("board", "bar", "gear15")], (62, 0), 0.9, "Close-up: the tips of the small gear's teeth and the tips of the bar's teeth do not touch (CAD render).",
           {"gear_tip": (0, H30[1] - 16.6, TOP + 6), "bar_tip": (0, 1.6, TOP + 5.2)}, reg=(c[0] - 21, c[1] - 21, c[0] + 21, c[1] + 21))
    it, _ = dev(94.04, 15, "h15")
    its = [i for i in it if i.name in ("board", "bar", "gear15")]
    P = C.Proj(its, (75, 0))
    c = P.p((0, 0.5, TOP + 6))
    render("cad-mesh.svg", its, (75, 0), 0.9, "Close-up: the small gear's teeth between the bar's teeth (CAD render).", reg=(c[0] - 15, c[1] - 15, c[0] + 15, c[1] + 15))
    its = [i for i in it if i.name in ("board", "bar")]
    P = C.Proj(its, (90, 0))
    c = P.p((0, I["y_back"] + 1, TOP))
    render("cad-read-94.svg", its, (90, 0), 0.9, "Close-up: the pointer a little past mark 3 (CAD render).", reg=(c[0] - 13, c[1] - 13, c[0] + 13, c[1] + 13))
    P = C.Proj(C.board() + C.bar(0), (90, 0))
    render("cad-read-0.svg", C.board() + C.bar(0), (90, 0), 0.9, "Close-up: the pointer at mark 0 (CAD render).", reg=(c[0] - 13, c[1] - 13, c[0] + 13, c[1] + 13))
    it, _ = dev(119.9, 30, "h30")
    its = [i for i in it if i.name in ("board", "bar")]
    P = C.Proj(its, (90, 0))
    render("cad-read-120.svg", its, (90, 0), 0.9, "Close-up: the pointer at mark 4 (CAD render).", reg=(c[0] - 13, c[1] - 13, c[0] + 13, c[1] + 13))
    json.dump(ANCH, open(F("cad-anchors.json"), "w"), indent=1)
    print(len(ANCH), "comic CAD renders written")


if __name__ == "__main__":
    main()
