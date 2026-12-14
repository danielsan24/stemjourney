#!/usr/bin/env python3
"""EM-1 CAD renders used inside the story and on the cover (stage 3, s3-r7-EM-1). The same solids and poses as the
build steps (make_figs.py / cadfig.py), so the props in the comic are the child's real parts (judge Q).

  cad-maze.svg         the maze: rim frame, card, six card walls, the path; nothing on it
  cad-maze-r.svg       the same, capsule R at the start (cover)
  cad-wand.svg         the wand from above at a slant, three dots up (Ines holds it)
  cad-wand-side.svg    the wand edge-on (held flat under the card)
  cad-caps.svg         the five capsules in a row, letters up
  cad-cap-<L>.svg      one capsule, letter up
  cad-stacks.svg       three stacks: 1, 2 and 4 tiles (no runner)
  cad-tiles4.svg       four tiles in a pile

Run: .venv/bin/python content/EM-1/illustrations/make_comic_figs.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = M.F
I = M.I


TITLES = {"cad-maze.svg": "The maze: the rim frame with the card on top and six card walls along a pencil path.",
          "cad-maze-r.svg": "The maze with capsule R at the start of the path.",
          "cad-wand.svg": "The wand: a round head and a handle with three dots on its top face.",
          "cad-wand-side.svg": "The wand seen edge-on.",
          "cad-caps.svg": "Five round capsules with the letters R, P, C, F and K on top.",
          "cad-stacks.svg": "Three stacks of tiles: 1 tile, 2 tiles and 4 tiles.",
          "cad-tiles4.svg": "Four tiles in a pile.",
          "cad-stack4-r.svg": "Capsule R on a stack of 4 tiles.",
          "cad-stack1-r.svg": "Capsule R on 1 tile."}


def out(name, w, h, body):
    t = TITLES.get(name) or f"Capsule {name[-5]} with its letter on top."
    open(F(name), "w").write(C.svg(w, h, body, title=t))


def maze(name, caps=()):
    its = [M.frame_item()] + [M.capsule_item(L, x=x, y=y) for L, x, y in caps]
    P = C.Proj(its, M.ISO)
    reg = C.auto_region(P, pad=0.02)
    x0, y0, x1, y1 = reg
    _, wy = P.p((0, 0, M.CZ + M.WALL_H + 12))
    y1 = max(y1, wy)
    w = 80.0
    h = w * (y1 - y0) / (x1 - x0)
    Fr = C.Frame(P, (x0, y0, x1, y1), (0, 0, w, h))
    recs = sorted(P.recs, key=lambda r: (r["it"].layer, r["depth"]))
    o = []
    Fr._part(recs[0], 0.3, o)
    body = "".join(o) + M.card(Fr) + M.corner_tapes(Fr) + M.path_line(Fr) + M.walls(Fr)
    o = []
    for r in recs[1:]:
        Fr._part(r, 0.3, o)
    body += "".join(o) + M.letters(Fr, its, size=5.2)
    out(name, w, h, body)


def single(name, its, view, w, lw=0.3, extra=None):
    P = C.Proj(its, view)
    x0, y0, x1, y1 = C.auto_region(P, pad=0.03)
    h = w * (y1 - y0) / (x1 - x0)
    Fr = C.Frame(P, (x0, y0, x1, y1), (0, 0, w, h))
    body = Fr.draw(lw=lw) + (extra(Fr) if extra else "")
    out(name, w, h, body)


def main():
    maze("cad-maze.svg")
    maze("cad-maze-r.svg", caps=[("R", -48, -58)])
    wd = C.Item("wand", mesh="wand")
    single("cad-wand.svg", [wd], (55, -15), 40, extra=lambda Fr: M.dots_2d(Fr, wd))
    single("cad-wand-side.svg", [wd], (0, 0), 40)
    caps = [C.Item(f"capsule_{L}", mesh=f"capsule_{L}", colour=C.SUN, dx=40 * k) for k, L in enumerate("RPCFK")]
    single("cad-caps.svg", caps, (40, 0), 60, extra=lambda Fr: M.letters(Fr, caps, size=9.8))
    for L in "RPCFK":
        it = C.Item(f"capsule_{L}", mesh=f"capsule_{L}", colour=C.SUN)
        single(f"cad-cap-{L}.svg", [it], (40, 0), 12, extra=lambda Fr, it=it: M.letters(Fr, [it], size=9.8))
    st = []
    for k, n in enumerate((1, 2, 4)):
        for j in range(n):
            st.append(C.Item("tile", mesh="tile", dx=(k - 1) * 75.0, dz=j * I["tile_h"], layer=j))
    single("cad-stacks.svg", st, (22, -10), 50)
    pile = [C.Item("tile", mesh="tile", dz=j * I["tile_h"], layer=j) for j in range(4)]
    single("cad-tiles4.svg", pile, (22, -10), 20)
    st4 = pile + [C.Item("capsule_R", mesh="capsule_R", colour=C.SUN, dz=4 * I["tile_h"], dx=-12, layer=5)]
    single("cad-stack4-r.svg", st4, (22, -10), 22, extra=lambda Fr: M.letters(Fr, st4, size=4.8))
    st1 = [C.Item("tile", mesh="tile"), C.Item("capsule_R", mesh="capsule_R", colour=C.SUN, dz=I["tile_h"], dx=-12, layer=5)]
    single("cad-stack1-r.svg", st1, (22, -10), 22, extra=lambda Fr: M.letters(Fr, st1, size=4.8))
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
