"""MA-1 drawn hands (d12-4, judge D r12): a child's hand pinching the pencil end, for the step figures 7 and 11.

Replaces the two beige 'fingertips' cylinders. The hand is drawn in the flat-fill figure style of the pushing hand
in steps 3, 5 and 6 (pale fill, Ink outline, one darker shade for the parts turned away): thumb and index finger pinch
the pencil end, the other three fingers are curled, the forearm comes from the reader's side, so the pencil points
away from the body.

pinch_svg(pe, pd, k) returns the SVG: pe = the projected pinch point on the pencil axis, pd = a projected point
further along the pencil (towards the wheel), k = figure units per real mm.
"""
import math

from shapely.affinity import affine_transform
from shapely.geometry import LineString, Point
from shapely.ops import unary_union

INK = "#1f2328"
PALE = "#f2e3b3"      # tools/figure.py PALETTE['pale']: the pushing hand of steps 3, 5, 6
SHADE = "#dcc795"
LEAF = "#2e8b57"      # the pencil (figure palette)
WOOD = "#e8c99a"      # its cut end     # the same skin, turned away from the light (curled fingers, under the thumb)


def _d(g):
    """polygon -> svg path d"""
    polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
    out = []
    for p in polys:
        c = list(p.exterior.coords)
        out.append("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in c[:-1]) + " Z")
    return " ".join(out)


def _cap(pts, r):
    return LineString(pts).buffer(r, quad_segs=10, cap_style=1, join_style=1)


def parts(thumb_side=1):
    """the hand in local real-mm coordinates: u along the pencil (towards the wheel), v across it (thumb side +)
    origin = the pinch point on the pencil axis. Returns [(name, geometry, fill)] back to front, and detail lines."""
    s = thumb_side
    fore = _cap([(-50, 14 * s), (-92, 40 * s)], 16)                  # forearm, from the reader's side
    palm = unary_union([Point(-38, 2 * s).buffer(20, quad_segs=12), _cap([(-50, 12 * s), (-36, -4 * s)], 18)])
    curled = [("little", _cap([(-34, 18 * s), (-24, 19 * s), (-22, 13 * s)], 5.4)),   # three fingers curled into the palm
              ("ring", _cap([(-32, 9 * s), (-19, 10 * s), (-17, 4 * s)], 5.9)),
              ("middle", _cap([(-31, -1 * s), (-16, 0 * s), (-13, -5 * s)], 6.2))]
    thumb = _cap([(-30, 20 * s), (-11, 17 * s), (-1, 7.5 * s)], 6.8)  # thumb: under the pencil, tip up onto it
    index = _cap([(-34, -12 * s), (-17, -22 * s), (-4, -18 * s), (0, -7.5 * s)], 6.4)  # index: over the top, tip down
    # the pencil's end, redrawn on top of the curled fingers so it shows between thumb and index (13 mm behind the pinch)
    from shapely.geometry import box as _box
    stub = _box(-13, -3.6, 6, 3.6)
    endcap = _box(-13, -3.6, -11.6, 3.6)
    shapes = [("fore", fore, PALE), ("palm", palm, PALE)] + [(n, g, SHADE) for n, g in curled] + \
             [("pencil", stub, LEAF), ("pencil end", endcap, WOOD), ("thumb", thumb, PALE), ("index", index, PALE)]
    details = [  # nails and knuckle creases (thin Ink)
        [(-5.2, 10.0 * s), (-1.2, 12.4 * s)],        # thumb nail
        [(-4.4, -10.6 * s), (-0.2, -12.6 * s)],      # index nail
        [(-17.5, -16.0 * s), (-15.5, -27.0 * s)],    # index middle knuckle crease
        [(-14.5, 11.5 * s), (-12.5, 22.5 * s)],      # thumb knuckle crease
    ]
    return shapes, details


def pinch_svg(pe, pd, k, sw=0.6, thumb_down=True, scale=1.0):
    """the pinching hand placed on a projected pencil. pe: pinch point; pd: a point further along the pencil.
    The thumb goes on the screen-lower side of the pencil (thumb_down) and the forearm towards -u."""
    ux, uy = pd[0] - pe[0], pd[1] - pe[1]
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    vx, vy = -uy, ux                      # +90 deg on screen
    if (vy < 0) == thumb_down:            # make +v point down the screen (thumb side)
        vx, vy = -vx, -vy
    kk = k * scale
    M = [kk * ux, kk * vx, kk * uy, kk * vy, pe[0], pe[1]]
    shapes, details = parts(1)
    o = ['<g stroke-linejoin="round" stroke-linecap="round">']
    for _, g, fill in shapes:
        o.append(f'<path d="{_d(affine_transform(g, M))}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>')
    for ln in details:
        g = affine_transform(LineString(ln), M)
        c = list(g.coords)
        o.append(f'<path d="M{c[0][0]:.2f},{c[0][1]:.2f} L{c[1][0]:.2f},{c[1][1]:.2f}" stroke="{INK}" '
                 f'stroke-width="{sw * 0.7:.2f}" fill="none"/>')
    o.append("</g>")
    allg = unary_union([affine_transform(g, M) for _, g, _ in shapes])
    return "".join(o), allg.bounds
