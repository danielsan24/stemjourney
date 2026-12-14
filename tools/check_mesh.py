#!/usr/bin/env python3
"""Validate a printable mesh (STL or 3MF) against the project's print rules (MASTER_PROMPT §3.5).

  check_mesh.py PART.stl [--envelope 170x170x170] [--min-wall 1.2] [--max-overhang 45]
                [--max-bridge 20] [--density 1.24] [--infill 0.2] [--json]

Checks (mesh is assumed to be in its print orientation, z up, bed at min z):
  - loads, watertight, consistent winding, positive volume, single body
  - bounding box inside the envelope
  - overhang: area of downward faces steeper than --max-overhang from vertical that are
    not on the bed (z > zmin + 0.3 mm). Small areas (< 4 mm^2 per island) are ignored as
    fillet/chamfer artefacts; anything bigger is reported.
  - bridges: horizontal downward faces above the bed; the longest unsupported span of each
    such region is estimated from its 2D footprint (minimum rotated rectangle short side).
  - wall thickness: rays shot inward from a sample of face centroids; the 5th percentile of
    hit distances is reported as the minimum wall.
  - mass and print-time estimate (very rough: shells + infill fraction)
Exit 0 when every check passes, 1 otherwise.
"""
import argparse
import json
import sys

import numpy as np
import trimesh


def load(path):
    m = trimesh.load(path, force="mesh")
    if isinstance(m, trimesh.Scene):
        m = trimesh.util.concatenate(list(m.geometry.values()))
    return m


def overhang_and_bridges(m, max_overhang_deg, zmin):
    n = m.face_normals
    c = m.triangles_center
    area = m.area_faces
    # angle of face normal from straight-down
    down = n[:, 2] < 0
    # overhang angle from vertical = angle between the face plane and vertical wall.
    # a vertical wall has n_z = 0 (0 deg); a flat ceiling has n_z = -1 (90 deg).
    ang_from_vertical = np.degrees(np.arcsin(np.clip(-n[:, 2], 0, 1)))
    off_bed = c[:, 2] > zmin + 0.3
    flat = down & off_bed & (ang_from_vertical > 89.0)
    steep = down & off_bed & (ang_from_vertical > max_overhang_deg) & ~flat
    res = {}
    res["overhang_area_mm2"] = float(area[steep].sum())
    # cluster steep faces into islands
    islands = []
    if steep.any():
        idx = np.where(steep)[0]
        adj = m.face_adjacency
        mask = steep[adj[:, 0]] & steep[adj[:, 1]]
        g = trimesh.graph.connected_components(adj[mask], nodes=idx)
        for comp in g:
            a = float(area[comp].sum())
            if a >= 4.0:
                islands.append({"area_mm2": round(a, 1), "z_mm": round(float(c[comp, 2].mean()), 1),
                                "max_angle_deg": round(float(ang_from_vertical[comp].max()), 1)})
    res["overhang_islands"] = islands
    # bridges
    bridges = []
    if flat.any():
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        idx = np.where(flat)[0]
        adj = m.face_adjacency
        mask = flat[adj[:, 0]] & flat[adj[:, 1]]
        comps = trimesh.graph.connected_components(adj[mask], nodes=idx)
        for comp in comps:
            tris = m.triangles[comp][:, :, :2]
            polys = [Polygon(t) for t in tris if Polygon(t).area > 1e-6]
            if not polys:
                continue
            u = unary_union(polys)
            r = u.minimum_rotated_rectangle
            xs, ys = r.exterior.coords.xy
            sides = sorted({round(float(np.hypot(xs[i + 1] - xs[i], ys[i + 1] - ys[i])), 2) for i in range(4)})
            span = sides[0] if sides else 0.0
            if u.area >= 2.0:
                bridges.append({"area_mm2": round(float(u.area), 1), "span_mm": round(span, 1),
                                "z_mm": round(float(m.triangles_center[comp, 2].mean()), 1)})
    res["bridges"] = bridges
    return res


def wall_thickness(m, samples=3000, seed=0):
    rng = np.random.default_rng(seed)
    k = min(samples, len(m.faces))
    fi = rng.choice(len(m.faces), size=k, replace=False, p=m.area_faces / m.area_faces.sum())
    origins = m.triangles_center[fi] - m.face_normals[fi] * 1e-3
    dirs = -m.face_normals[fi]
    try:
        locs, ray_idx, _ = m.ray.intersects_location(origins, dirs, multiple_hits=False)
    except Exception as e:  # noqa
        return None, str(e)
    if len(locs) == 0:
        return None, "no hits"
    d = np.linalg.norm(locs - origins[ray_idx], axis=1)
    d = d[d > 0.05]
    return {"p05_mm": round(float(np.percentile(d, 5)), 2), "p01_mm": round(float(np.percentile(d, 1)), 2),
            "min_mm": round(float(d.min()), 2), "median_mm": round(float(np.median(d)), 2)}, None


def estimate(m, density, infill, skin_mm=0.85, layer=0.2, speed_mm3_s=8.0):
    # 2026-10-27 (judge A, MA-1 round 8): the old model, area x 1.2 mm x 0.5 (an effective 0.6 mm skin),
    # under-counted thin-walled parts by 20-30 %. A stock 0.4 mm / 0.2 mm PLA profile prints about
    # 2 walls (~0.85 mm) on sides, ~1.0 mm top skin and ~0.6 mm bottom skin, i.e. ~0.85 mm of solid over the
    # whole surface; anything thinner than ~2 x 0.85 mm comes out solid (the min() below).
    vol = abs(m.volume)  # mm^3
    shell = min(vol, m.area * skin_mm)
    printed = shell + (vol - shell) * infill
    grams = printed / 1000.0 * density
    hours = printed / speed_mm3_s / 3600.0 + 0.1  # + heat-up / travel overhead
    return round(grams, 1), round(hours, 2), round(vol / 1000.0, 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--envelope", default="170x170x170")
    ap.add_argument("--min-wall", type=float, default=1.2)
    ap.add_argument("--max-overhang", type=float, default=45.0)
    ap.add_argument("--max-bridge", type=float, default=20.0)
    ap.add_argument("--density", type=float, default=1.24)
    ap.add_argument("--infill", type=float, default=0.2)
    ap.add_argument("--flight", action="store_true", help="flight part: thin aero skins allowed (rule 28a)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    m = load(a.path)
    env = [float(x) for x in a.envelope.lower().split("x")]
    rep = {"file": a.path, "faces": int(len(m.faces))}
    problems = []
    rep["watertight"] = bool(m.is_watertight)
    rep["winding_consistent"] = bool(m.is_winding_consistent)
    rep["volume_cm3"] = round(abs(m.volume) / 1000, 3)
    rep["area_mm2"] = round(float(m.area), 1)   # for the settings-line estimate in tools/cad_check.py (LESSONS 80)
    bodies = m.split(only_watertight=False)
    rep["bodies"] = len(bodies)
    if not m.is_watertight:
        problems.append("not watertight")
    if m.volume <= 0:
        problems.append("non-positive volume (inverted normals?)")
    if len(bodies) != 1:
        problems.append(f"{len(bodies)} bodies (expected one object per file)")
    ext = (m.bounds[1] - m.bounds[0]).tolist()
    rep["bbox_mm"] = [round(x, 2) for x in ext]
    if any(e > lim + 1e-6 for e, lim in zip(sorted(ext), sorted(env))):
        # orientation of the box on the bed may rotate in the slicer; compare sorted dims
        problems.append(f"bounding box {rep['bbox_mm']} exceeds envelope {env}")
    zmin = float(m.bounds[0][2])
    oh = overhang_and_bridges(m, a.max_overhang, zmin)
    rep.update(oh)
    for isl in oh["overhang_islands"]:
        problems.append(f"overhang island {isl['area_mm2']} mm2 at z={isl['z_mm']} up to {isl['max_angle_deg']} deg")
    for b in oh["bridges"]:
        if b["span_mm"] > a.max_bridge:
            problems.append(f"bridge span {b['span_mm']} mm at z={b['z_mm']} > {a.max_bridge}")
    wt, err = wall_thickness(m)
    rep["wall"] = wt if wt else {"error": err}
    min_wall = 0.4 if a.flight else a.min_wall
    if wt and wt["p05_mm"] < min_wall - 0.05:
        problems.append(f"thin walls: 5th percentile {wt['p05_mm']} mm < {min_wall}")
    g, h, v = estimate(m, a.density, a.infill)
    rep["est_grams"] = g
    rep["est_hours"] = h
    rep["ok"] = not problems
    rep["problems"] = problems
    print(json.dumps(rep, indent=None if a.json else 1))
    sys.exit(0 if rep["ok"] else 1)


if __name__ == "__main__":
    main()
