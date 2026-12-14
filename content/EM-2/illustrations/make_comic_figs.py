#!/usr/bin/env python3
"""EM-2 CAD renders used inside the story and on the cover (stage 3, s3-r8-EM-2). The same solids and poses as the
step figures (make_figs.py / cadfig.py), so the props in the comic are the child's real parts (judge Q).

  cad-tray.svg          the bowl of water on its tray, float A and float B lying on the tray beside it (cover, panel 7)
  cad-tray-wand.svg     the same, the wand held over float A on the tray (panel 8: drawn with the wand separately)
  cad-wand.svg          the wand, slanted, three dots shown (held by Ines / Teo)
  cad-wand-side.svg     the wand edge-on (on a shelf, far away)
  cad-float-a.svg       float A alone, slanted (held flat on the tray)
  cad-float-b.svg       float B alone, slanted
  cad-bowl-a-wand.svg   float A on the water, the wand on the tray right beside the bowl, dot end turned to it (p11)
  cad-bowl-a-nudge.svg  float A on the water mid-nudge (p11 panel 15)
  cad-bowl-a-north.svg  float A on the water, back on its line (dot end at N) (p11 panel 16, p12)
  cad-bowl-b-turned.svg float B on the water, left turned round (p11 panel 16)
  cad-bowl-water.svg    the bowl of water on its tray, no float on the water (p12 panel 20; ripples drawn in the comic)

Run: .venv/bin/python content/EM-2/illustrations/make_comic_figs.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402
import make_figs as M  # noqa: E402

F = M.F
I = M.I
VIEW = (24, 0)          # the comic's view of the table: from the front, a little above; N at the back

TITLES = {"cad-tray.svg": "The bowl of water on a tray; float A and float B lie on the tray beside it.",
          "cad-wand.svg": "The wand: a round head and a handle, three dots on its face.",
          "cad-wand-side.svg": "The wand seen edge-on.",
          "cad-float-a.svg": "Float A with its letter A, the clip taped in its channel.",
          "cad-float-b.svg": "Float B with its letter B, the clip taped in its channel.",
          "cad-bowl-a-wand.svg": "Float A on the water; the wand lies on the tray right beside the bowl; float A's dot end is turned to the wand.",
          "cad-bowl-a-nudge.svg": "Float A on the water, turned half round.",
          "cad-bowl-a-north.svg": "Float A on the water, back on its line, its dot end at the rim letter N.",
          "cad-bowl-b-turned.svg": "Float B on the water, left turned round where it was pushed.",
          "cad-bowl-water.svg": "The bowl of water on its tray."}


def out(name, w, h, body):
    open(F(name), "w").write(C.svg(w, h, body, title=TITLES[name]))


def scene(name, floats=(), loose=(), wand=None, w=70.0, water_on=True, letters="", tx=78.0, ty=76.0):
    """bowl on tray (VIEW), water, floats on the water, loose parts on the tray"""
    b = M.bowl_item()
    its = [b] + list(floats) + list(loose) + ([wand] if wand else [])
    P = C.Proj(its, VIEW)
    pts = [(-tx, -ty, -3), (tx, -ty, -3), (tx, ty, 0), (-tx, ty, 0)]
    x0, y0, x1, y1 = C.auto_region(P, pad=0.02)
    for p in pts:
        px, py = P.p(p)
        x0, y0, x1, y1 = min(x0, px), min(y0, py), max(x1, px), max(y1, py)
    y1 += 8.0
    h = w * (y1 - y0) / (x1 - x0)
    Fr = C.Frame(P, (x0, y0, x1, y1), (0, 0, w, h))
    body = (M.poly(Fr, [(-tx, -ty, -3), (tx, -ty, -3), (tx, -ty, 0), (-tx, -ty, 0)], "#a9845c", sw=0.3)
            + M.poly(Fr, [(-tx, -ty, 0), (tx, -ty, 0), (tx, ty, 0), (-tx, ty, 0)], C.TRAY, sw=0.4))
    body += M.draw_layers(Fr, between={1: M.water(Fr) if water_on else ""})
    for f in list(floats) + list(loose):
        body += M.clip_tape(Fr, f) + M.dot_overlay(Fr, f)
    out(name, w, h, body)


def single(name, its, view, w, extra=None):
    P = C.Proj(its, view)
    x0, y0, x1, y1 = C.auto_region(P, pad=0.03)
    h = w * (y1 - y0) / (x1 - x0)
    Fr = C.Frame(P, (x0, y0, x1, y1), (0, 0, w, h))
    body = Fr.draw(lw=0.3) + (extra(Fr) if extra else "")
    out(name, w, h, body)


def main():
    fa_t = C.Item("float_a", dx=-94, dy=-44, dz=0, rot_z=M.bearing_rot(300), layer=2, colour=C.SUN)
    fb_t = C.Item("float_b", dx=94, dy=-44, dz=0, rot_z=M.bearing_rot(60), layer=2, colour=C.LEAF)
    scene("cad-tray.svg", loose=[fa_t, fb_t], tx=130.0)
    scene("cad-bowl-water.svg")
    wd_near = M.wand_item(x=92.0, y=-45.0, z=0.0, ang=-20.0, layer=4)
    scene("cad-bowl-a-wand.svg", floats=[M.float_item("float_a", b=116.0)], wand=wd_near, tx=125.0)
    scene("cad-bowl-a-nudge.svg", floats=[M.float_item("float_a", b=150.0)])
    scene("cad-bowl-a-north.svg", floats=[M.float_item("float_a", b=0.0)], letters="N")
    scene("cad-bowl-b-turned.svg", floats=[M.float_item("float_b", b=125.0)])
    wd = M.wand_item(flip=True, layer=0)

    def dots(Fr):
        o = ""
        for dx in I["wdot_x"]:
            x, y = Fr.w(wd.pt((dx, 0, 0)))
            o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.9" fill="{C.INK}"/>'
        return o
    single("cad-wand.svg", [wd], (55, -15), 40, extra=dots)
    single("cad-wand-side.svg", [M.wand_item(layer=0)], (0, 0), 40)
    fa = C.Item("float_a", colour=C.SUN)
    single("cad-float-a.svg", [fa], (55, 0), 30, extra=lambda Fr: M.clip_tape(Fr, fa) + M.dot_overlay(Fr, fa))
    fb = C.Item("float_b", colour=C.LEAF)
    single("cad-float-b.svg", [fb], (55, 0), 30, extra=lambda Fr: M.clip_tape(Fr, fb) + M.dot_overlay(Fr, fb))
    print("comic CAD renders written")


if __name__ == "__main__":
    main()
