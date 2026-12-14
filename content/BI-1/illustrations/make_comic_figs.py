#!/usr/bin/env python3
"""BI-1: CAD renders used INSIDE the story (comic pages and cover), through cadfig.py and the posing functions of
experiments/BI-1/cad/bi_1.py. Before page 11 the comic uses only cad-stick.svg and cad-scope-dark.svg (screen dark) and
cad-scope-blur.svg (the designed blur, panel 13); the screens with grains are used on pages 11-12 only.

Run: .venv/bin/python content/BI-1/illustrations/make_comic_figs.py   (then make_comic.py)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = lambda n: os.path.join(HERE, n)


def scope(name, p, kind, screen, title, w=60.0):
    its = [C.phone(layer=-1), C.stage(), C.slider_at(p), C.frame_at(kind, p)]
    P = C.Proj(its, M.VIEW)
    x0, y0, x1, y1 = C.auto_region(P, only={"stage", "slider", kind}, pad=0.02)
    reg = (x0, y0 - 26.0, x1, y1)
    h = w * (reg[3] - reg[1]) / (reg[2] - reg[0])
    Fr = C.Frame(P, reg, (0, 0, w, h))
    body = Fr.draw(lw=0.3, extra=lambda n: screen(Fr) if n == "phone" else "")
    open(F(name), "w").write(C.svg(w, h, body, title=title))


def grains(size, chunks=False):
    def f(Fr):
        pts = M.lower_screen(Fr)
        o = M.poly(pts, "none", 0.1, fill="#2b3138", close=True)
        cx, cy = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
        for dx, dy in ((-1.0, -0.6), (0.9, -0.2), (-0.1, 0.8)):
            x, y = cx + dx * size * 1.5, cy + dy * size * 1.2
            o += M.salt_box(x - size / 2, y + size / 2, size) if not chunks else \
                M.poly([(x - size / 2, y), (x - size / 4, y - size / 2), (x + size / 3, y - size / 3), (x + size / 2, y + size / 4),
                        (x, y + size / 2)], C.INK, 0.3, fill="#eef4f8", close=True)
        return o
    return f


def main():
    fr = C.frame([C.Item("stick")], "top", (0, 0, 90.0, 8.0), pad=0.01)
    open(F("cad-stick.svg"), "w").write(C.svg(90.0, 8.0, fr.draw(lw=0.5), title="The drop stick (CAD render): end 1 with one dot, end 2 with two dots."))
    scope("cad-scope-dark.svg", M.T, "frame_1", M.flat_screen("#2b3138") if False else (lambda Fr: M.poly(M.lower_screen(Fr), "none", 0.1, fill="#2b3138", close=True)),
          "The stage on the phone with frame 1 and the focus slider (CAD render); the screen is dark.")
    scope("cad-scope-blur.svg", M.T, "frame_1", M.blur_screen, "The stage on the phone, slider all the way in; the screen is a grey blur (CAD render).")
    scope("cad-scope-small.svg", M.P1, "frame_1", grains(1.4), "The stage on the phone, end 1: small sharp salt boxes on the screen (CAD render).")
    scope("cad-scope-big.svg", M.P2, "frame_1", grains(3.6), "The stage on the phone, end 2: bigger salt boxes on the screen (CAD render).")
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
