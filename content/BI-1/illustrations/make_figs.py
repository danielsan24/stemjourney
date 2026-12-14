#!/usr/bin/env python3
"""BI-1 technical figures (stage 3, s3-r7-BI-1): the parts tray (page 2), the three guess cards (pages 6 and 8), set-up
steps 1-7 (page 7), Try it 1 steps 8-12 and the stripe-gap diagram (page 8), Try it 2 steps 14-17 (page 9) and the
science contrast (page 13, after the reveal). Writes figures.json.

Every printed part is the CAD solid (experiments/BI-1/cad/bi_1.py) posed by the CAD's own posing functions (cadfig.py):
stage() on the phone glass, slider_placed(p), frame_placed(kind, p), drop_stick(). Arrows and labels take their points
from cad/features.json, and each arrow records its tip gap. The phone, the yoghurt pot, the kitchen paper and the ruler
are bought items, drawn flat. Cells are drawn at print size (1 unit = 1 mm), text 3.9 mm = 11.06 pt.
No characters; a hand is cadfig.hand(), cut at the wrist. Before page 11 no screen shows a magnified picture: the screen
is dark, plain grey, the designed blur, or hidden by a "?" card.

Run: .venv/bin/python content/BI-1/illustrations/make_figs.py
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadfig as C  # noqa: E402

F = lambda n: os.path.join(HERE, n)
LAB = C.LAB
PTS = round(LAB * C.PT, 2)
MAN = []
I = C.info()
T = I["TRAVEL"]           # slider all the way in (52 mm of push): film 15 mm, the designed blur
P1 = 28.0                 # slider pulled out to the end-1 sharp height (oracle: film 9.0 mm)
P2 = 6.8                  # end-2 sharp height (oracle: film 3.7 mm)
VIEW = (40, -25)          # the phone's bottom end towards the reader, a little from the right (rule 9: same in every figure)
WATERC = "#cfe6f7"
SCREEN = "#59626d"
HAZE = "#b9c2cc"
PAPERC = "#f7f4ec"

# ---------------------------------------------------------------- localization (opt-in hook of tools/l10n.py)
L10N_LABELS = True
_TR = json.loads(os.environ.get("L10N_LABELS") or "{}")


def tr(s):
    t = _TR.get(s)
    return t if t and t != s else s


def lab_w(s, size=LAB):
    sys.path.insert(0, os.path.join(C.ROOT, "tools"))
    import comic
    return comic.cap_w(s, size) * 1.05


def label(x, y, s, anchor="middle", size=LAB, weight=700, halo=True, colour=C.INK):
    t = tr(s)
    if "|" in t:   # a translation's '|' is a line break; the label grows upward (the last line stays at y)
        ls = [q.strip() for q in t.split("|")]
        return "".join(label(x, y - (len(ls) - 1 - i) * size * 1.15, q, anchor, size, weight, halo, colour)
                       for i, q in enumerate(ls))
    o = ""
    if halo:
        w = lab_w(t, size)
        x0 = x - w if anchor == "end" else (x - w / 2 if anchor == "middle" else x)
        o = f'<rect x="{x0 - 0.5:.2f}" y="{y - size * 0.92:.2f}" width="{w + 1:.2f}" height="{size * 1.18:.2f}" rx="0.8" fill="#ffffff" fill-opacity="0.9"/>'
    return o + C.text(x, y, t, size=size, anchor=anchor, weight=weight, colour=colour)


def save(name, w, h, body, alt, **man):
    open(F(name), "w").write(C.svg(w, h, body, title=alt))
    e = {"file": name, "min_text_pt": PTS}
    e.update(man)
    MAN.append(e)


def poly(pts, col, w, fill="none", close=False, dash=None):
    d = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + (" Z" if close else "")
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="round" stroke-linecap="round"{da}/>'


def tipgap(Fr, tip, xyz):
    tx, ty = Fr.w(xyz)
    return round(math.hypot(tip[0] - tx, tip[1] - ty), 2)


def dots(x, y, n, r=0.9, gap=2.6, col=C.INK):
    return "".join(f'<circle cx="{x + (i - (n - 1) / 2) * gap:.2f}" cy="{y:.2f}" r="{r}" fill="{col}"/>' for i in range(n))


# ---------------------------------------------------------------- bought items, drawn flat
def pot(x, base, w=9.0, h=10.0):
    """a yoghurt pot of water seen from the front"""
    o = poly([(x - w / 2, base - h), (x + w / 2, base - h), (x + w * 0.38, base), (x - w * 0.38, base)], C.INK, 0.4, fill="#ffffff", close=True)
    o += poly([(x - w * 0.47, base - h * 0.62), (x + w * 0.47, base - h * 0.62), (x + w * 0.38, base - 0.3), (x - w * 0.38, base - 0.3)], "none", 0.1, fill=WATERC, close=True)
    o += f'<ellipse cx="{x:.2f}" cy="{base - h:.2f}" rx="{w / 2:.2f}" ry="{w * 0.12:.2f}" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    return o


def phone_top(x, y, w, h, screen=SCREEN, top="up"):
    """the phone from straight above, its top edge (camera end) at the top; returns (svg, camera dot xy)"""
    o = f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{w * 0.12:.2f}" fill="{C.PHONEC}" stroke="{C.INK}" stroke-width="0.5"/>'
    o += f'<rect x="{x + w * 0.07:.2f}" y="{y + w * 0.16:.2f}" width="{w * 0.86:.2f}" height="{h - w * 0.26:.2f}" rx="{w * 0.05:.2f}" fill="{screen}"/>'
    cam = (x + w / 2, y + w * 0.085)
    o += f'<circle cx="{cam[0]:.2f}" cy="{cam[1]:.2f}" r="{max(0.7, w * 0.035):.2f}" fill="#111418" stroke="#8a939e" stroke-width="0.25"/>'
    return o, cam


def paper_sheet(x, y, w, h):
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{PAPERC}" stroke="#c9c2b0" stroke-width="0.4"/>'


def drop_side(x, y, w, h):
    """a drop sitting on a surface at (x, y), seen from the side: w wide, h high"""
    return (f'<path d="M{x - w / 2:.2f},{y:.2f} C{x - w / 2:.2f},{y - h * 1.1:.2f} {x + w / 2:.2f},{y - h * 1.1:.2f} {x + w / 2:.2f},{y:.2f} Z" '
            f'fill="{WATERC}" stroke="{C.INK}" stroke-width="0.4"/>'
            f'<path d="M{x - w * 0.2:.2f},{y - h * 0.55:.2f} q{w * 0.08:.2f},{-h * 0.2:.2f} {w * 0.2:.2f},{-h * 0.22:.2f}" fill="none" stroke="#ffffff" stroke-width="0.5"/>')


def drop_top(x, y, r):
    return (f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{WATERC}" stroke="{C.INK}" stroke-width="0.35" fill-opacity="0.9"/>'
            f'<circle cx="{x - r * 0.35:.2f}" cy="{y - r * 0.35:.2f}" r="{r * 0.22:.2f}" fill="#ffffff"/>')


def qcard(x, y, w=11.0, h=9.0):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="1.2" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.45"/>'
            + C.text(x + w / 2, y + h * 0.78, "?", size=max(LAB, h * 0.8), weight=800, colour=C.PLUM))


def haze(x, y, w, h, uid):
    """the designed blur: soft grey patches, no grain shapes"""
    o = (f'<defs><filter id="{uid}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.2"/></filter></defs>'
         f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{HAZE}"/><g filter="url(#{uid})">')
    for i, (fx, fy, fr) in enumerate(((0.3, 0.35, 0.18), (0.62, 0.5, 0.22), (0.45, 0.75, 0.14), (0.8, 0.25, 0.12))):
        o += f'<circle cx="{x + w * fx:.2f}" cy="{y + h * fy:.2f}" r="{min(w, h) * fr:.2f}" fill="#e3e8ee"/>'
    return o + "</g>"


# ---------------------------------------------------------------- the stick (CAD) drawn tip down / sideways
_STK = {}


def stick_svg(length, ang, x, y, end=1):
    """the drop stick (CAD, seen from above, dots up) scaled to `length` mm, the tip of `end` at (x, y), the stick along ang
    (deg, 90 = the tip points down)"""
    if "fr" not in _STK:
        _STK["fr"] = C.frame([C.Item("stick")], "top", (0, 0, 90.0, 8.0), pad=0.0)
        _STK["body"] = _STK["fr"].draw(lw=0.5)
    Fr = _STK["fr"]
    s = length / 90.0
    tip = C.feat("drop_stick", "end_1_tip" if end == 1 else "end_2_tip")
    tx, ty = Fr.w(tip)
    tipx = Fr.w((-45.0, 0, 2.0))[0] if end == 1 else Fr.w((45.0, 0, 0.75))[0]
    rot = ang + (180 if end == 2 else 0)
    # the svg's own tip is at (tipx, ty); rotate so that the stick body lies opposite to ang from the tip
    return (f'<g transform="translate({x:.2f},{y:.2f}) rotate({rot - 180:.1f}) scale({s:.3f}) translate({-tipx:.2f},{-ty:.2f})">'
            f'{_STK["body"]}</g>')


# ================================================================ page 2: the parts tray
def bom():
    W, H = 182.0, 50.0
    body = ""
    cells = [("stage", [C.stage()], 34.0, "×1 stage", (55, -25)),
             ("slider", [C.Item("slider")], 34.0, "×1 focus slider", (55, -25)),
             ("frame_1", [C.Item("frame_1")], 27.0, "×1 frame 1", (60, -15)),
             ("frame_2", [C.Item("frame_2")], 27.0, "×1 frame 2", (60, -15)),
             ("stripe_frame", [C.Item("stripe_frame")], 27.0, "×1 stripe frame", (60, -15))]
    x = 0.5
    for nm, its, cw, tag, view in cells:
        Fr = C.frame(its, view, (x, 0.5, cw, 28.0), pad=0.03)
        body += Fr.draw(lw=0.3)
        body += label(x + cw / 2, 33.5, tag, halo=False)
        x += cw + 2.0
    # the drop stick: both ends side by side, the same size of picture, no drop on either
    Fr = C.frame([C.Item("stick")], "top", (2.0, 38.0, 74.0, 7.0), pad=0.01)
    body += Fr.draw(lw=0.35)
    e1, e2 = Fr.w(C.feat("drop_stick", "end_1_tip")), Fr.w(C.feat("drop_stick", "end_2_tip"))
    body += label(78.0, 43.5, "×1 drop stick", anchor="start", halo=False)
    body += label(e1[0] + 1.0, 49.4, "end 1 ●", anchor="start", halo=False, weight=600)
    body += label(e2[0], 49.4, "end 2 ●●", anchor="end", halo=False, weight=600)
    # B r2: the parts box shows the filament (model estimate, spec §8 and print_notes) and the top-up line
    body += label(116.0, 39.6, "Filament: about 41 g PLA", anchor="start", halo=False)
    body += label(116.0, 44.5, "(model estimate)", anchor="start", halo=False, weight=600)
    body += label(116.0, 49.4, "Top-up: none (EUR 0)", anchor="start", halo=False)
    save("bom.svg", W, H, body, "What you need: the six printed parts from the CAD. The stage (yellow, a deck with a square window, "
         "rails, two end walls and two posts), the focus slider (blue, a U with ramps and the letter M), frame 1 (one dot), "
         "frame 2 (two dots), the stripe frame, and the drop stick: end 1 with one dot and a wide round tip, end 2 with two dots "
         "and a thin tip. No drop on either end. Filament: about 41 g PLA (model estimate). Top-up: none (EUR 0).", page=2, kind="bom",
         parts_in_state=["stage", "focus_slider", "frame_1", "frame_2", "stripe_frame", "drop_stick"],
         parts_drawn=["stage", "focus_slider", "frame_1", "frame_2", "stripe_frame", "drop_stick"],
         new_parts=[{"id": p, "qty": 1} for p in ("stage", "focus_slider", "frame_1", "frame_2", "stripe_frame", "drop_stick")],
         arrows=[], shows_answer=False, hides="no drop and no screen")


# ================================================================ page 6 (and 8): guess cards
CW, CH = 56.0, 30.0


def card_frame(word):
    return (f'<rect x="0.4" y="0.4" width="{CW - 0.8}" height="{CH - 0.8}" rx="2.4" fill="#fff8e1" stroke="{C.INK}" stroke-width="0.5"/>'
            + C.text(CW / 2, CH - 2.6, tr(word), size=LAB, weight=800))


def cards():
    # end 1: the wide round tip (one dot) over a wide drop on a line
    b = card_frame("end 1")
    b += f'<clipPath id="ce1"><rect x="0.6" y="0.6" width="{CW - 1.2}" height="{CH - 1.2}" rx="2.3"/></clipPath>'
    b += f'<g clip-path="url(#ce1)">{stick_svg(34.0, 90, 30.0, 15.0, end=1)}</g>'
    b += poly([(6.0, 21.0), (50.0, 21.0)], C.INK, 0.6) + drop_side(30.0, 21.0, 14.0, 5.0)
    b += dots(43.0, 6.0, 1, r=1.3)
    save("card-end1.svg", CW, CH, b, "Guess card end 1: the drop stick's wide round tip, one dot, and under it a wide drop on a "
         "line.", page=6, kind="guess", parts_in_state=["drop_stick"], parts_drawn=["drop_stick"], arrows=[], shows_answer=False,
         hides="one option of three; no screen and no grain drawn")
    b = card_frame("end 2")
    b += f'<clipPath id="ce2"><rect x="0.6" y="0.6" width="{CW - 1.2}" height="{CH - 1.2}" rx="2.3"/></clipPath>'
    b += f'<g clip-path="url(#ce2)">{stick_svg(34.0, 90, 28.0, 16.6, end=2)}</g>'
    b += poly([(6.0, 21.0), (50.0, 21.0)], C.INK, 0.6) + drop_side(28.0, 21.0, 5.0, 4.0)
    b += dots(43.0, 6.0, 2, r=1.3)
    save("card-end2.svg", CW, CH, b, "Guess card end 2: the drop stick's thin tip, two dots, and under it a small drop on a line.",
         page=6, kind="guess", parts_in_state=["drop_stick"], parts_drawn=["drop_stick"], arrows=[], shows_answer=False,
         hides="one option of three; no screen and no grain drawn")
    b = card_frame("the same")
    b += poly([(6.0, 19.0), (50.0, 19.0)], C.INK, 0.6) + drop_side(16.0, 19.0, 12.0, 5.0) + drop_side(41.0, 19.0, 5.0, 4.0)
    b += C.text(28.0, 16.5, "=", size=LAB * 2.0, weight=800)
    save("card-same.svg", CW, CH, b, "Guess card the same: a wide drop and a small drop on a line with an equals sign between them.",
         page=6, kind="guess", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=False,
         hides="one option of three; no screen and no grain drawn")


# ================================================================ CAD scenes on the phone
SW, SH = 56.0, 36.0


def scene(items, box, only=("stage", "slider", "frame_1", "frame_2", "stripe_frame"), pad=0.06, screen=None):
    """the phone (layer -1) with the parts on it; screen(Fr) may draw on the visible screen below the stage"""
    its = [C.phone(layer=-1)] + items
    P = C.Proj(its, VIEW)
    reg = C.auto_region(P, pad=pad, only=set(only))
    Fr = C.Frame(P, reg, box)
    extra = (lambda n: screen(Fr) if n == "phone" else "") if screen else None
    return Fr, Fr.draw(lw=0.3, extra=extra)


def screen_poly(Fr, y0=-60.0, y1=-130.0, inset=4.0):
    xs = C.PHONE_W / 2 - inset
    return [Fr.w((-xs, y0, 0.05)), Fr.w((xs, y0, 0.05)), Fr.w((xs, y1, 0.05)), Fr.w((-xs, y1, 0.05))]


def flat_screen(col=SCREEN):
    def f(Fr):
        return poly(screen_poly(Fr), "none", 0.1, fill=col, close=True)
    return f


def step1():
    body, cam = phone_top(8.0, 1.0, 26.0, 46.0)
    body += f'<circle cx="21.0" cy="24.0" r="3.0" fill="none" stroke="#ffffff" stroke-width="0.6"/>'
    body += poly([(18.6, 23.0), (19.8, 21.6), (22.4, 21.6), (23.6, 23.0)], "#ffffff", 0.5)
    body += poly([(23.4, 25.0), (22.2, 26.4), (19.6, 26.4), (18.4, 25.0)], "#ffffff", 0.5)
    body += C.hand(23.0, 30.0, s=0.62, ang=-60, press=True)
    W, H = SW, SH
    o = f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="-4 0 50 48">{body}</svg>'
    save("step-1.svg", W, H, o, "Step 1: the phone from above, screen dark; a finger taps the switch-camera icon (two curved "
         "arrows). Nothing shows on the screen.", page=7, kind="try", step="1", parts_in_state=[], parts_drawn=[],
         new_parts=[], arrows=[], shows_answer=False, hides="the screen shows no picture")


def step2():
    body, cam = phone_top(4.0, 4.0, 20.0, 36.0)
    body += f'<circle cx="{cam[0]:.2f}" cy="{cam[1]:.2f}" r="2.4" fill="none" stroke="{C.CORAL}" stroke-width="0.6"/>'
    inner = (f'<rect x="0" y="0" width="80" height="80" fill="{C.PHONEC}"/>'
             f'<circle cx="31" cy="14" r="5" fill="#111418" stroke="#8a939e" stroke-width="0.6"/>')
    body += C.zoom(32.0, 11.5, 8.5, inner, src=(cam[0] + 2.2, cam[1]), uid="z2")
    body += label(41.4, 27.5, "camera dot", anchor="end", halo=True)
    save("step-2.svg", SW, SH, body, "Step 2: the phone from above; the camera dot at the top is circled and shown big in a zoom "
         "circle, labelled camera dot.", page=7, kind="try", step="2", parts_in_state=[], parts_drawn=[], new_parts=[],
         arrows=[], shows_answer=False, hides="the screen is dark")


def step3():
    body = pot(26.0, 31.0, w=16.0, h=14.0)
    body += stick_svg(30.0, 90, 26.0, 24.0, end=1)
    body += C.arrow(34.5, 4.0, 34.5, 13.0, w=0.6, hs=1.8)
    body += label(8.0, 30.0, "end 1 ●", anchor="start", halo=True, weight=600) if False else ""
    body += C.text(9.0, 8.0, "●", size=LAB, weight=800) + C.text(9.0, 13.0, "1", size=LAB, weight=800)
    save("step-3.svg", SW, SH, body, "Step 3: the drop stick, end 1 (one dot, the wide round tip) pointing down, dips into the "
         "yoghurt pot of water; an arrow down.", page=7, kind="try", step="3", parts_in_state=["drop_stick"],
         parts_drawn=["drop_stick"], new_parts=[{"id": "drop_stick", "qty": 1}], arrows=[], shows_answer=False,
         hides="no drop on the phone yet")


def step4():
    body, cam = phone_top(10.0, 10.0, 22.0, 40.0)
    W, H = SW, SH
    body += drop_top(cam[0], cam[1], 1.8)
    body += stick_svg(26.0, 90, cam[0], cam[1] - 3.0, end=1)
    o = f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="-4 -2 50 36">{body}</svg>'
    o += C.arrow(44.0, 3.0, 44.0, 13.0, w=0.7, hs=2.0)
    save("step-4.svg", W, H, o, "Step 4: the phone from above; end 1 of the drop stick touches one round drop onto the camera dot; "
         "an arrow down.", page=7, kind="try", step="4", parts_in_state=["drop_stick"], parts_drawn=["drop_stick"], new_parts=[],
         arrows=[], shows_answer=False, hides="the screen is dark; one drop only")


def step5():
    lift = 14.0
    Fr, body = scene([C.stage(dz=lift)], (0.5, 0.5, SW - 1.0, SH - 1.0), only=("stage", "phone"), pad=0.0,
                     screen=None) if False else (None, None)
    its = [C.phone(layer=-1), C.stage(dz=lift)]
    P = C.Proj(its, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, only={"stage"}, pad=0.05)
    reg = (x0, y0 - 18, x1, y1)
    Fr = C.Frame(P, reg, (0.5, 0.5, SW - 1.0, SH - 1.0))

    def scr(n):
        if n != "phone":
            return ""
        c = Fr.w((0, 0, 0.1))
        return drop_top(c[0], c[1], 1.0)
    body = Fr.draw(lw=0.28, extra=scr)
    a = Fr.w((24.86, -24.0, lift))
    b = Fr.w(C.feat("stage", "foot_right") + [0, -24.0, 0.5])
    body += C.arrow(a[0] + 1.0, a[1] - 2.0, b[0] + 1.0, b[1] - 1.0, w=0.6, hs=1.8)
    ar = {"target": "stage.foot_right", "tip_gap_mm": round(math.hypot((b[0] + 1.0) - Fr.w(C.feat("stage", "foot_right") + [0, -24.0, 0])[0],
                                                                    (b[1] - 1.0) - Fr.w(C.feat("stage", "foot_right") + [0, -24.0, 0])[1]), 2)}
    save("step-5.svg", SW, SH, body, "Step 5: the stage (CAD) comes down onto the phone, feet down, its window over the drop on the "
         "camera dot; its rails point to the phone's bottom end (towards you); an arrow down.", page=7, kind="try", step="5",
         parts_in_state=["stage"], parts_drawn=["stage"], new_parts=[{"id": "stage", "qty": 1}], arrows=[ar], shows_answer=False,
         hides="the screen is dark; the drop is under the window")


def step6():
    """K r1: the slider goes in first, all the way, so frame 1 is laid on the lanes at the designed blur height"""
    its = [C.phone(layer=-1), C.stage(), C.slider_at(T)]
    P = C.Proj(its, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, only={"stage", "slider"}, pad=0.04)
    Fr = C.Frame(P, (x0, y0, x1, y1), (0.5, 0.5, SW - 1.0, SH - 1.0))
    body = Fr.draw(lw=0.26)
    yb = I["yb"][T]
    a = Fr.w((0, yb - 22.0, 4.0))
    b = Fr.w((0, yb - 7.0, 4.0))
    body += C.arrow(a[0], a[1], b[0], b[1], w=0.7, hs=2.0, colour=C.CORAL)
    tgt = Fr.w(C.feat("focus_slider", "bridge_push_tab_in"))
    save("step-6.svg", SW, SH, body, "Step 6: the focus slider (CAD, letter M up) pushed into the empty stage from the phone's bottom "
         "end, all the way, until its bridge stops at the stage's post; a red arrow along the push.", page=7, kind="try", step="6",
         parts_in_state=["stage", "focus_slider"], parts_drawn=["stage", "focus_slider"],
         new_parts=[{"id": "focus_slider", "qty": 1}],
         arrows=[{"target": "focus_slider.bridge_push_tab_in", "tip_gap_mm": round(math.hypot(b[0] - tgt[0], b[1] - tgt[1]) - 0.0, 2)}],
         shows_answer=False, hides="the screen is dark")


def step7():
    lift = 12.0
    its = [C.phone(layer=-1), C.stage(), C.slider_at(T), C.frame_at("frame_1", T, lift=lift)]
    P = C.Proj(its, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, only={"stage", "slider", "frame_1"}, pad=0.04)
    Fr = C.Frame(P, (x0, y0 - 6, x1, y1), (0.5, 0.5, SW - 1.0, SH - 1.0))
    body = Fr.draw(lw=0.26)
    d = Fr.w(C.feat("frame_1", "dots") + [0, 0, I["zf"][T] + lift])
    top = Fr.w((0, 0, I["zf"][T] + lift + 6.0))
    body += C.arrow(top[0] - 10.0, top[1] - 1.0, top[0] - 10.0, top[1] + 7.0, w=0.6, hs=1.8)
    body += f'<circle cx="{d[0]:.2f}" cy="{d[1]:.2f}" r="2.2" fill="none" stroke="{C.CORAL}" stroke-width="0.5"/>'
    save("step-7.svg", SW, SH, body, "Step 7: frame 1 (CAD, one dot on top, the dot circled; the film side down) comes down into the "
         "stage onto the focus slider, which is already in all the way; an arrow down.", page=7, kind="try", step="7",
         parts_in_state=["stage", "focus_slider", "frame_1"], parts_drawn=["stage", "focus_slider", "frame_1"],
         new_parts=[{"id": "frame_1", "qty": 1}],
         arrows=[{"target": "frame_1.dots", "tip_gap_mm": 0.0}], shows_answer=False, hides="the screen is dark")


# ================================================================ page 8: Try it 1, steps 8-12 (56 x 40 mm)
BW, BH = 56.0, 40.0


def assembled(name, p, frame_kind, alt, step, screen, extra_fn=None, arrows=(), new=(), hide="", lifts=None, size=None):
    bw, bh = size or (BW, BH)
    its = [C.phone(layer=-1), C.stage(), C.slider_at(p)]
    if lifts:
        its += lifts
    else:
        its.append(C.frame_at(frame_kind, p))
    P = C.Proj(its, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, only={"stage", "slider", "frame_1", "frame_2", "stripe_frame"}, pad=0.03)
    Fr = C.Frame(P, (x0, y0 - 22.0, x1, y1), (0.5, 0.5, bw - 1.0, bh - 1.0))
    body = Fr.draw(lw=0.26, extra=(lambda n: screen(Fr) if n == "phone" else "") if screen else None)
    arr = []
    if extra_fn:
        b2, arr = extra_fn(Fr)
        body += b2
    parts = ["stage", "focus_slider"] + [it.name for it in its if it.name in ("frame_1", "frame_2", "stripe_frame")]
    save(name, bw, bh, body, alt, page=8 if int(step) <= 12 else 9, kind="try", step=str(step), parts_in_state=parts,
         parts_drawn=parts, new_parts=list(new), arrows=list(arrows) + arr, shows_answer=False, hides=hide)


def lower_screen(Fr):
    """the part of the screen below the stage, nearest the reader"""
    return screen_poly(Fr, y0=-74.0, y1=-132.0)


def blur_screen(Fr):
    pts = lower_screen(Fr)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    clip = "M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + " Z"
    inner = haze(min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys), "hz8")
    return f'<clipPath id="cs8"><path d="{clip}"/></clipPath><g clip-path="url(#cs8)">{inner}</g>'


def grey_screen(Fr):
    return poly(lower_screen(Fr), "none", 0.1, fill="#9aa3ad", close=True)


def qscreen(Fr):
    pts = lower_screen(Fr)
    cx, cy = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
    return poly(pts, "none", 0.1, fill=SCREEN, close=True) + qcard(cx - 14.0, cy - 3.0, 11.0, 9.0)


def step8():
    def ex(Fr):
        pts = lower_screen(Fr)
        cx, cy = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
        return C.text(cx + 1.0, cy + 2.0, "?", size=LAB * 2.0, weight=800, colour=C.PLUM), []
    assembled("step-8.svg", T, "frame_1", "Step 8: the stage on the phone with frame 1 in it and the focus slider all the way in; "
              "the screen below is a soft grey blur with no shapes, and a question mark.", 8, blur_screen, ex,
              hide="the screen is the designed blur: no grains, no size")


def step9():
    def ex(Fr):
        yb = I["yb"][P1]
        a = Fr.w((0, yb - 1.0, 4.0))
        b = Fr.w((0, yb - 15.0, 4.0))
        h = Fr.w((0, yb - 5.5, 4.0))
        return C.arrow(a[0], a[1] + 1.0, b[0], b[1] + 1.0, w=0.7, hs=2.0, colour=C.CORAL) + C.hand(h[0] + 3.0, h[1] + 3.0, s=0.5, ang=60), []
    assembled("step-9.svg", P1, "frame_1", "Step 9: a hand (cut at the wrist) pulls the focus slider out towards the phone's bottom "
              "end, a little at a time; a red arrow out. The screen is hidden by a question-mark card.", 9, qscreen, ex,
              hide="the screen is covered by a ? card")


def badge(x, y, kind, pale=False):
    """a round tag naming a frame by its dots: frame 1 one dot, frame 2 two dots, stripe frame three bars"""
    col = "#9aa3ad" if pale else C.INK
    o = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.6" fill="#ffffff" stroke="{col}" stroke-width="0.45"/>'
    if kind == "frame_1":
        o += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.1" fill="{col}"/>'
    elif kind == "frame_2":
        o += f'<circle cx="{x - 1.4:.2f}" cy="{y:.2f}" r="1.0" fill="{col}"/><circle cx="{x + 1.4:.2f}" cy="{y:.2f}" r="1.0" fill="{col}"/>'
    else:
        for dx in (-1.5, 0.0, 1.5):
            o += f'<rect x="{x + dx - 0.45:.2f}" y="{y - 1.8:.2f}" width="0.9" height="3.6" fill="{col}"/>'
    return o


def swap(name, step, out_kind, in_kind, alt, p=P1, size=None, screen=None):
    def ex(Fr):
        zf = I["zf"][p]
        # one action per picture: only the new frame moves (red arrow down); the old frame already lies aside
        c = Fr.w((0, 0, zf + 16.0))
        o = C.arrow(c[0] + 12.0, c[1] - 2.0, c[0] + 12.0, c[1] + 6.0, w=0.6, hs=1.8, colour=C.CORAL)
        # D r2: a badge names each frame (dots as printed on the frame; three bars for the stripe frame): "in" solid, "out" pale
        g = Fr.w((-40.0, 0, zf))
        o += badge(min(c[0] + 17.0, Fr.box_r - 4.2) if hasattr(Fr, "box_r") else c[0] + 6.0, c[1] + 3.0, in_kind) + badge(g[0], g[1] - 7.0, out_kind, pale=True)
        return o, []
    lifts = [C.frame_at(out_kind, p, lift=0.0, ghost=True), C.frame_at(in_kind, p, lift=8.0)]
    lifts[0].dx = -40.0
    assembled(name, p, None, alt, step, screen or grey_screen, ex, lifts=lifts, new=[{"id": in_kind, "qty": 1}],
              hide="the screen is plain grey" if screen is None else "the screen is covered by a ? card", size=size)


def step10():
    swap("step-10.svg", 10, "frame_1", "frame_2", "Step 10: frame 1 (one dot, pale) already set down beside the stage; frame 2 (two dots) "
         "comes down into the stage; a red arrow down. The screen is plain grey.")


def step11():
    swap("step-11.svg", 11, "frame_2", "stripe_frame", "Step 11: frame 2 (two dots, pale) already set down beside the stage; the stripe frame comes down into "
         "the stage; a red arrow down. The screen is plain grey.")


def ruler_on_stripes(name, step, end, page, alt_end, mm=True, size=None):
    """D r1: three dark stripes on the screen (an example spacing, the same drawing for both drops: no size is shown),
    the ruler laid across them, the stripe-gap arrow from one stripe middle to the next"""
    body, cam = phone_top(4.0, 2.0, 30.0, 52.0, screen="#9aa3ad")
    for x in (11.0, 19.0, 27.0):
        body += f'<rect x="{x - 1.6:.2f}" y="9" width="3.2" height="17" fill="{C.INK}"/>'
    body += C.arrow(15.0, 24.0, 11.4, 24.0, w=0.45, hs=1.4, colour=C.CORAL) + C.arrow(15.0, 24.0, 18.6, 24.0, w=0.45, hs=1.4, colour=C.CORAL)
    o = f'<g transform="translate(5,28)"><rect x="0" y="0" width="38" height="7" fill="#fbf3cf" stroke="{C.INK}" stroke-width="0.4"/>'
    for i in range(0, 37):
        h = 3.0 if i % 10 == 0 else (2.0 if i % 5 == 0 else 1.2)
        o += f'<path d="M{1 + i:.2f},0 v{h}" stroke="{C.INK}" stroke-width="0.2"/>'
    o += "</g>"
    body += o
    W, H = size or (BW, BH)
    s = f'<svg x="{W * 8 / 56:.2f}" y="0" width="{W - W * 8 / 56:.2f}" height="{H}" viewBox="0 0 48 40">{body}</svg>'
    if mm:
        s += C.text(4.0, 8.0, "mm", size=LAB, anchor="start", weight=700)
    save(name, W, H, s, f"Step {step}: three dark stripes on the phone screen, a ruler with millimetre marks laid flat across them, "
         f"and a red double arrow from the middle of one stripe to the middle of the next ({alt_end}). No number is shown.",
         page=page, kind="try", step=str(step), parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[], shows_answer=False,
         hides="the same example stripes for both drops; no number")


def ruler_on_stage(name, step, end, page, alt_end, p, size=None, mm=True):
    """D r2: the stage and the stripe frame stay on the phone (as in step 11); three example dark stripes show on the open
    screen below the stage, and the ruler lies flat across them there (the same drawing for both drops: no size is shown)"""
    def scr(Fr):
        o = grey_screen(Fr)
        for x in (-11.0, 0.0, 11.0):
            o += poly([Fr.w((x - 2.6, -72.0, 0.06)), Fr.w((x + 2.6, -72.0, 0.06)), Fr.w((x + 2.6, -115.0, 0.06)),
                       Fr.w((x - 2.6, -115.0, 0.06))], "none", 0.1, fill=C.INK, close=True)
        r = [Fr.w((-20.0, -81.0, 0.3)), Fr.w((20.0, -81.0, 0.3)), Fr.w((20.0, -89.0, 0.3)), Fr.w((-20.0, -89.0, 0.3))]
        o += poly(r, C.INK, 0.3, fill="#fbf3cf", close=True)
        for i in range(0, 39):
            h = 3.0 if i % 10 == 0 else (2.0 if i % 5 == 0 else 1.2)
            a, b = Fr.w((-19.0 + i, -81.0, 0.3)), Fr.w((-19.0 + i, -81.0 - h, 0.3))
            o += f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" stroke="{C.INK}" stroke-width="0.15"/>'
        a, m, b = Fr.w((-11.0, -76.0, 0.3)), Fr.w((-5.5, -76.0, 0.3)), Fr.w((0.0, -76.0, 0.3))
        o += C.arrow(m[0], m[1], a[0], a[1], w=0.45, hs=1.2, colour=C.CORAL) + C.arrow(m[0], m[1], b[0], b[1], w=0.45, hs=1.2, colour=C.CORAL)
        return o

    def ex(Fr):
        o = C.text(2.5, 6.0, "mm", size=LAB, anchor="start", weight=700) if mm else ""
        return o, []
    assembled(name, p, "stripe_frame", f"Step {step}: the stage stays on the phone with the stripe frame in it. On the open "
              f"screen below the stage three dark stripes show, a ruler with millimetre marks lies flat across them, and a red "
              f"double arrow runs from the middle of one stripe to the middle of the next ({alt_end}). No number is shown.",
              step, scr, ex, hide="the same example stripes for both drops; no number", size=size)


def step12():
    ruler_on_stage("step-12.svg", 12, 1, 8, "the drop from end 1", P1)


def gapdiag():
    W, H = BW, BH
    body = f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="2" fill="#ffffff" stroke="{C.INK}" stroke-width="0.4"/>'
    xs = [14.0, 28.0, 42.0]
    for x in xs:
        body += f'<rect x="{x - 3.0:.2f}" y="4" width="6" height="22" fill="{C.INK}"/>'
    body += C.arrow(21.0, 30.0, 14.4, 30.0, w=0.5, hs=1.6, halo=False) + C.arrow(21.0, 30.0, 27.6, 30.0, w=0.5, hs=1.6, halo=False)
    body += poly([(14.0, 26.5), (14.0, 32.0)], C.CORAL, 0.4) + poly([(28.0, 26.5), (28.0, 32.0)], C.CORAL, 0.4)
    body += label(W / 2, 37.0, "stripe gap", halo=False)
    save("stripe-gap.svg", W, H, body, "The stripe gap: three dark stripes on the screen; a double arrow runs from the middle of one "
         "stripe to the middle of the next. Drawn as an example, not to scale.", page=8, kind="science", parts_in_state=[],
         parts_drawn=[], arrows=[], shows_answer=False, hides="an example drawing, no drop named, no number")


def card_strip():
    W, H = 182.0, 30.0
    body = ""
    for i, n in enumerate(("card-end1.svg", "card-same.svg", "card-end2.svg")):
        t = open(F(n)).read()
        inner = t[t.index(">", t.index("<svg")) + 1:t.rindex("</svg>")]
        inner = inner.split("</title>", 1)[-1]
        body += f'<svg x="{1 + i * 62.5:.2f}" y="0" width="{CW:.2f}" height="{CH:.2f}" viewBox="0 0 {CW} {CH}">{inner}</svg>'
    save("cards-strip.svg", W, H, body, "Your guess cards again: end 1 (wide tip, one dot, a wide drop), the same (two drops with an "
         "equals sign), end 2 (thin tip, two dots, a small drop).", page=8, kind="guess", parts_in_state=["drop_stick"],
         parts_drawn=["drop_stick"], arrows=[], shows_answer=False, hides="the same three options; no result")


# ================================================================ page 9: steps 14-17 (42 x 28 mm)
DW, DH = 42.0, 28.0


def step14():
    body, cam = phone_top(6.0, 4.0, 18.0, 32.0)
    body += drop_top(cam[0], cam[1], 1.4)
    body += f'<g transform="translate({cam[0] + 1:.2f},{cam[1] - 1:.2f}) rotate(-15)"><rect x="-4" y="-3" width="13" height="9" fill="{PAPERC}" stroke="{C.INK}" stroke-width="0.35"/></g>'
    body += C.hand(cam[0] + 10.0, cam[1] + 3.0, s=0.6, ang=-20, press=True)
    body += label(41.6, cam[1] + 12.5, "grown-up", anchor="end", halo=True, weight=600, size=LAB)  # D r2: beside the hand, off the phone  # page 9 cells are 33.6 mm: drawn 1.25x so it prints at LAB
    save("step-14.svg", DW, DH, body, "Step 14: a grown-up's hand (cut at the wrist) wipes the drop off the camera dot with a piece of "
         "kitchen paper.", page=9, kind="try", step="14", parts_in_state=[], parts_drawn=[], new_parts=[], arrows=[],
         shows_answer=False, hides="the screen is dark")


def step15():
    body = pot(21.0, 27.0, w=14.0, h=12.0)
    body += stick_svg(26.0, 90, 21.0, 20.0, end=2)
    body += C.arrow(30.0, 2.0, 30.0, 10.0, w=0.6, hs=1.8)
    body += dots(8.0, 6.0, 2, r=0.9) + C.text(8.0, 12.5, "2", size=LAB / 0.8, weight=800)
    save("step-15.svg", DW, DH, body, "Step 15: the drop stick, end 2 (two dots, the thin tip) pointing down, dips into the pot of "
         "water; an arrow down.", page=9, kind="try", step="15", parts_in_state=["drop_stick"], parts_drawn=["drop_stick"],
         new_parts=[], arrows=[], shows_answer=False, hides="no screen")


def step16():
    body, cam = phone_top(8.0, 8.0, 18.0, 34.0)
    body += drop_top(cam[0], cam[1], 0.9)
    body += stick_svg(22.0, 90, cam[0], cam[1] - 1.6, end=2)
    body += C.arrow(32.0, 2.0, 32.0, 10.0, w=0.6, hs=1.8)
    save("step-16.svg", DW, DH, body, "Step 16: the phone from above; end 2 of the drop stick touches one small drop onto the camera "
         "dot; an arrow down.", page=9, kind="try", step="16", parts_in_state=["drop_stick"], parts_drawn=["drop_stick"],
         new_parts=[], arrows=[], shows_answer=False, hides="the screen is dark; one drop only")


def step17():
    lift = 14.0
    its = [C.phone(layer=-1), C.Item("stage", dz=lift), C.Item("slider", dy=I["yb"][P1], dz=I["PLATE_T"] + lift),
           C.Item("stripe_frame", dz=I["zf"][P1] + 0.01 + lift)]
    P = C.Proj(its, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, only={"stage", "slider", "stripe_frame"}, pad=0.03)
    Fr = C.Frame(P, (x0, y0 - 16.0, x1, y1), (0.5, 0.5, DW - 1.0, DH - 1.0))
    body = Fr.draw(lw=0.24)
    a = Fr.w((34.0, -24.0, lift - 1.0))
    b = Fr.w((34.0, -24.0, 1.0))
    body += C.arrow(a[0] + 1.5, a[1], b[0] + 1.5, b[1], w=0.6, hs=1.8, colour=C.CORAL)
    save("step-17.svg", DW, DH, body, "Step 17: the stage, with the stripe frame and the focus slider in it, comes back down onto the "
         "phone the same way round, rails and slider towards the phone's bottom end; a red arrow down.", page=9, kind="try",
         step="17", parts_in_state=["stage", "focus_slider", "stripe_frame"], parts_drawn=["stage", "focus_slider", "stripe_frame"],
         new_parts=[], arrows=[{"target": "stage.foot_right", "tip_gap_mm": 1.5}], shows_answer=False, hides="the screen is dark")


def step13():
    lift = 12.0
    its = [C.phone(layer=-1), C.Item("stage", dz=lift), C.Item("slider", dy=I["yb"][P1], dz=I["PLATE_T"] + lift),
           C.Item("stripe_frame", dz=I["zf"][P1] + 0.01 + lift)]
    P = C.Proj(its, VIEW)
    x0, y0, x1, y1 = C.auto_region(P, only={"stage", "slider", "stripe_frame"}, pad=0.03)
    Fr = C.Frame(P, (x0, y0 - 16.0, x1, y1), (0.5, 0.5, DW - 1.0, DH - 1.0))
    body = Fr.draw(lw=0.24)
    a = Fr.w((34.0, -24.0, 1.0))
    b = Fr.w((34.0, -24.0, lift - 1.0))
    body += C.arrow(a[0] + 1.5, a[1], b[0] + 1.5, b[1], w=0.6, hs=1.8, colour=C.CORAL)
    for side in (-1, 1):
        h = Fr.w((side * 36.0, 4.0, lift + 3.0))
        body += C.hand(h[0] + side * 1.5, h[1], s=0.3, ang=180 if side < 0 else 0)
    save("step-13.svg", DW, DH, body, "Step 13: two hands (cut at the wrist) lift the stage, with the frame and the focus slider in it, "
         "straight up off the phone; a red arrow up.", page=9, kind="try", step="13",
         parts_in_state=["stage", "focus_slider", "stripe_frame"], parts_drawn=["stage", "focus_slider", "stripe_frame"],
         new_parts=[], arrows=[], shows_answer=False, hides="the screen is dark")


def step18():
    def ex(Fr):
        yb = I["yb"][P2]
        a = Fr.w((22.0, yb - 1.0, 6.0))
        b = Fr.w((22.0, yb - 22.0, 6.0))
        return C.arrow(a[0], a[1] + 1.0, b[0], b[1] + 1.0, w=0.6, hs=1.8, colour=C.CORAL), []
    assembled("step-18.svg", P2, "stripe_frame", "Step 18: the stage on the phone with the stripe frame in it; the focus slider is "
              "pulled out towards the phone's bottom end, a red arrow out. The screen is hidden by a question-mark card.", 18,
              qscreen, ex, hide="the screen is covered by a ? card", size=(DW, DH))


def step19():
    ruler_on_stripes("step-19.svg", 19, 2, 9, "the drop from end 2", mm=False, size=(DW, DH))


def step20():
    swap("step-20.svg", 20, "stripe_frame", "frame_1", "Step 20: the stripe frame (pale) already set down beside the stage; frame 1 "
         "(one dot) comes down into the stage; a red arrow down. The screen is plain grey.", p=P2, size=(DW, DH))


def step21():
    swap("step-21.svg", 21, "frame_1", "frame_2", "Step 21: frame 1 (one dot, pale) already set down beside the stage; frame 2 "
         "(two dots) comes down into the stage; a red arrow down. The screen is plain grey.", p=P2, size=(DW, DH))


# ================================================================ page 13: the science contrast (after the reveal)
def salt_box(x, y, s):
    """a little clear box (a salt grain) seen at a slant, s mm wide"""
    d = s * 0.35
    return (poly([(x, y), (x + s, y), (x + s, y - s), (x, y - s)], C.INK, 0.4, fill="#eef4f8", close=True)
            + poly([(x, y - s), (x + d, y - s - d), (x + s + d, y - s - d), (x + s, y - s)], C.INK, 0.4, fill="#ffffff", close=True)
            + poly([(x + s, y), (x + s + d, y - d), (x + s + d, y - s - d), (x + s, y - s)], C.INK, 0.4, fill="#dce6ee", close=True))


def contrast():
    """M r1: the rays are straight in the air above the drop and change direction at the water surface: a slight bend
    under the flat drop (end 1), a clearly stronger bend towards the camera dot under the round drop (end 2)"""
    W, H = 170.0, 46.0
    body = ""
    for x0, word, dw, dh, box, focus in ((10.0, "end 1 ●", 22.0, 5.0, 5.0, 58.0), (95.0, "end 2 ●●", 7.0, 5.0, 12.5, 4.5)):
        cx = x0 + 20.0
        body += poly([(x0, 34.0), (x0 + 60.0, 34.0)], C.INK, 0.6)
        body += f'<rect x="{cx - 1.6:.2f}" y="34.3" width="3.2" height="1.4" rx="0.5" fill="{C.INK}"/>'
        body += drop_side(cx, 34.0, dw, dh)
        body += salt_box(x0 + 40.0, 30.0, box)
        body += label(cx + 14.0, 44.6, word, halo=False)
        for sgn in (-1, 1):
            dx = sgn * dw * 0.3
            ys = 34.0 - dh * math.sqrt(1 - (dx / (dw / 2)) ** 2)
            # straight in air down to the surface, then bent towards the focus below the line
            fx, fy = cx, 34.0 + focus
            t = (40.5 - ys) / (fy - ys)
            ex, ey = cx + dx + (fx - (cx + dx)) * t, 40.5
            body += poly([(cx + dx, 4.0), (cx + dx, ys)], C.SUN, 0.55)
            body += poly([(cx + dx, ys), (ex, ey)], C.SUN, 0.55, dash="1.2 0.6")
            body += C.arrow(cx + dx, 6.0, cx + dx, 10.0, w=0.4, hs=1.2, colour=C.SUN, halo=False)
    body += label(83.0, 20.0, "→", halo=False, size=LAB * 1.4)
    save("contrast-drops.svg", W, H, body, "Two drops on a line over the camera dot, seen from the side. Light comes straight down "
         "through the air and changes direction where it enters the water. Left, end 1: a wide drop with a flat top bends the "
         "light only a little, and a small salt box beside it, the size it looked on the screen. Right, end 2: a small round "
         "drop bends the light much more, towards the camera dot, and a salt box about 2 to 3 times bigger.", page=13,
         kind="science", parts_in_state=[], parts_drawn=[], arrows=[], shows_answer=True, hides="after the reveal page")


ALL = ["bom", "cards", "step1", "step2", "step3", "step4", "step5", "step6", "step7", "step8", "step9", "step10", "step11",
       "step12", "gapdiag", "card_strip", "step14", "step15", "step16", "step17", "step18", "step19", "step20", "step21", "contrast"]


def main():
    only = sys.argv[1:]
    for n in ALL:
        if not only or n in only:
            globals()[n]()
    if only and os.path.exists(F("figures.json")):
        old = [e for e in json.load(open(F("figures.json"))) if e["file"] not in {m["file"] for m in MAN}]
        man = sorted(old + MAN, key=lambda e: e.get("page") or 0)
    else:
        man = MAN
    json.dump(man, open(F("figures.json"), "w"), indent=1, ensure_ascii=False)
    print(f"{len(MAN)} figures written")


if __name__ == "__main__":
    main()
