#!/usr/bin/env python3
"""A1 mini printable area: the one constant, the fit check and the plate layouts (HUMAN_DIRECTIVES 15).

  a1mini.py MS-1 [--brim pan]        lay out the episode's parts on A1 mini plates
  a1mini.py print/fit_coupon            same for the fit coupon (every strip once)

Writes <cad>/out/a1mini/plate_<n>.3mf (one object per part, bed at z = 0, plate coordinates
0..180 mm), plate_<n>.svg (top view) and plates.json. The layouts use the whole 180 mm: no edge margin
(human, 2026-11-26: "at 180mm we really use all of it").
A1 mini version (human, 2026-11-26, HUMAN_DIRECTIVES 18): "An A1 mini version is never made by scaling meshes. It is
rebuilt from the parametric source: overall sizes may shrink so that the longest part just fits 180 mm, but every fit
keeps its native value." If any part is longer than the printable area, the parts laid out are the ones that
tools/cad_check.py rebuilt through the CAD module's a1mini_build() into <cad>/out/a1mini/parts/ (with version.json); the
fits in the module's A1MINI_FITS are checked there. Without that version this tool stops with the rule; it never scales.
A smaller bed may need more plates and more print time than the reference printers: that is accepted.
Quantities come from the episode's
cad/check_mesh.json (qty_in_episode); parts with qty 0 (the S/L variants) go on an extra
"variants" plate, one of each, printed only if the fit test asks for one.
Nothing is sliced here: no slicer is installed (QUESTIONS Q-004).
"""
import glob, json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The single source for the A1 mini figures. Verified 2026-11-26 (read in the in-app browser):
# - build volume "180mm*180mm*180mm": https://bambulab.com/en/a1-mini/tech-specs
# - printer profile "A1 mini 0.4 nozzle" in the vendor's slicer repository: printable_area 0..180 x 0..180,
#   printable_height 180, bed_exclude_area [] (no excluded area); head_wrap_detect_zone x 156-180, y 152-180
#   (nozzle-clumping detection corner: not excluded, kept free where possible):
#   https://raw.githubusercontent.com/bambulab/BambuStudio/master/resources/profiles/BBL/machine/Bambu%20Lab%20A1%20mini%200.4%20nozzle.json
# - start G-code: the purge / load line runs at y = -4 and -2.5 mm and the nozzle wipe at x <= 0,
#   both outside the printable area:
#   https://raw.githubusercontent.com/bambulab/BambuStudio/master/resources/profiles/BBL/machine/Bambu%20Lab%20A1%20mini%200.4%20nozzle%20template%20machine_start_gcode.json
# - default brim 5 mm, brim-object gap 0.1 mm, skirt off (the A1 mini 0.20 mm process inherits it):
#   https://raw.githubusercontent.com/bambulab/BambuStudio/master/resources/profiles/BBL/process/fdm_process_common.json
# - wiki: nozzle wiper and purge wiper on the heatbed, magnetic flexible plate (no clips):
#   https://wiki.bambulab.com/en/a1-mini/manual/intro-a1-mini
A1MINI = {
    "name": "A1 mini",
    "bed_mm": (180.0, 180.0),       # printable area x, y
    "height_mm": 180.0,             # printable height
    "excluded": [],                 # no excluded area inside the printable area
    "keep_free": [(156.0, 152.0, 180.0, 180.0)],  # x0, y0, x1, y1: detection corner, left free when the parts allow
    "brim_mm": 5.0, "brim_gap_mm": 0.1,
    "edge_margin_mm": 0.0,          # none: on the A1 mini the whole 180 mm is used (human, 2026-11-26)
    "part_gap_mm": 6.0,             # spacing between parts on a layout
    "checked": "2026-11-26",
    "source": "https://bambulab.com/en/a1-mini/tech-specs",
}



def plates_dir(cad):
    """Folder of the 180 mm bed plates for a CAD folder. New episodes: <cad>/out/bed_180mm/ (judge L5: no trademark in a
    file name, MA-2 r1 2026-11-27). Episodes built before 2026-11-27 keep their legacy <cad>/out/a1mini/ until reconciled."""
    new, old = os.path.join(cad, "out", "bed_180mm"), os.path.join(cad, "out", "a1mini")
    return old if (os.path.isdir(old) and not os.path.isdir(new)) else new


def brim_of(brim):
    return (A1MINI["brim_mm"] + A1MINI["brim_gap_mm"]) if brim else 0.0


def fit(bbox, brim=False):
    """bbox = [x, y, z] in print orientation (z up). The part may turn about z on the bed, not tip over.
    Returns {"fits", "footprint_mm", "margin_mm": {"x", "y", "z"} per side, "overshoot_mm", "rotated"}."""
    b = brim_of(brim)
    W, D = A1MINI["bed_mm"]; H = A1MINI["height_mm"]
    x, y, z = bbox[0] + 2 * b, bbox[1] + 2 * b, bbox[2]
    opts = [(x, y, False), (y, x, True)]
    best = max(opts, key=lambda o: min(W - o[0], D - o[1]))
    fx, fy, rot = best
    over = {"x": round(max(0.0, fx - W), 2), "y": round(max(0.0, fy - D), 2), "z": round(max(0.0, z - H), 2)}
    return {"fits": fx <= W + 1e-6 and fy <= D + 1e-6 and z <= H + 1e-6,
            "footprint_mm": [round(fx, 2), round(fy, 2)], "height_mm": round(z, 2), "brim": bool(brim), "rotated": rot,
            "margin_mm": {"x": round((W - fx) / 2, 2), "y": round((D - fy) / 2, 2), "z": round(H - z, 2)},
            "overshoot_mm": over}


# ---------------------------------------------------------------- packing (max-rects, bottom-left)
def _split(free, r):
    out = []
    for f in free:
        if r[0] >= f[2] or r[2] <= f[0] or r[1] >= f[3] or r[3] <= f[1]:
            out.append(f); continue
        if r[0] > f[0]: out.append((f[0], f[1], r[0], f[3]))
        if r[2] < f[2]: out.append((r[2], f[1], f[2], f[3]))
        if r[1] > f[1]: out.append((f[0], f[1], f[2], r[1]))
        if r[3] < f[3]: out.append((f[0], r[3], f[2], f[3]))
    out = [f for f in out if f[2] - f[0] > 1e-6 and f[3] - f[1] > 1e-6]
    return [f for i, f in enumerate(out)
            if not any(j != i and g[0] <= f[0] and g[1] <= f[1] and g[2] >= f[2] and g[3] >= f[3] and (g != f or j < i)
                       for j, g in enumerate(out))]


def _new_plate(keep_free=True):
    W, D = A1MINI["bed_mm"]; m = A1MINI["edge_margin_mm"] - A1MINI["part_gap_mm"] / 2
    free = [(m, m, W - m, D - m)]
    for k in (A1MINI["keep_free"] if keep_free else []):
        free = _split(free, k)
    return {"free": free, "items": []}


RULE = ("An A1 mini version is never made by scaling meshes. It is rebuilt from the parametric source: overall sizes may "
        "shrink so that the longest part just fits 180 mm, but every fit keeps its native value: every hole, peg, slot, snap "
        "and clearance, and every dimension that meets an object we do not print. The full 180 mm is still used, with no edge "
        "margin, and more plates or more print time on the smaller bed are accepted. Wherever possible the native design itself "
        "fits 180 mm, so that no separate version is needed. (human, 2026-11-26; HUMAN_DIRECTIVES 18)")


def episode_scale(bboxes, brim=()):
    """1.0 if every part fits the printable area, else the factor the longest part would need. Information only (it says
    how far the native design is from 180 mm); since 2026-11-26 nothing is ever scaled by it (RULE)."""
    W, D = A1MINI["bed_mm"]; H = A1MINI["height_mm"]
    f = 1.0
    for n, b in bboxes.items():
        br = 2 * brim_of(n in brim)
        f = min(f, (min(W, D) - br) / max(b[0], b[1]), (max(W, D) - br) / max(min(b[0], b[1]), 1e-9), H / b[2])
    return 1.0 if f >= 1.0 else math.floor(f * 1000) / 1000


def scale_meshes(*_a, **_k):
    """The old path that wrote scaled copies of an episode's meshes. Disabled on 2026-11-26: it stops with the rule."""
    raise SystemExit("A1 mini: scaled meshes are no longer made. " + RULE +
                     " Offer a1mini_build() and A1MINI_FITS in the CAD module (experiments/STAGE2A_CAD_BRIEF.md §3) and run tools/cad_check.py.")


# ---------------------------------------------------------------- separate A1 mini version (rebuilt, fits kept)
FIT_TOL_MM = 0.01


def find_module(cad, target):
    """The episode's CAD module: tools/ids.py module <id>, else the only .py file in the cad folder."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import ids as IDS
    if IDS.is_id(target):
        p = os.path.join(cad, IDS.module(target) + ".py")
        if os.path.exists(p):
            return p
    cands = sorted(glob.glob(os.path.join(cad, "*.py")))
    return cands[0] if len(cands) == 1 else None


def _to_mesh(shape, path_stl):
    import trimesh
    if isinstance(shape, trimesh.Trimesh):
        shape.export(path_stl)
    else:
        from build123d import export_stl
        export_stl(shape, path_stl, tolerance=0.01, angular_tolerance=0.2)
    return trimesh.load(path_stl, force="mesh")


def build_version(target, brim=(), native_qty=None):
    """Build the separate A1 mini version through the module's a1mini_build(target_mm) and check it.
    Writes <cad>/out/a1mini/parts/<name>.stl/.3mf and version.json. Returns
    {"ok", "problems": [...], "parts": {name: {"bbox_mm", "qty", "a1mini": fit()}}, "fits": [...], "module"}."""
    import importlib.util
    cad = cad_dir(target); res = {"ok": False, "problems": [], "parts": {}, "fits": [], "module": None}
    mp = find_module(cad, target)
    if not mp:
        res["problems"].append("A1 mini: no CAD module found to rebuild the A1 mini version from"); return res
    res["module"] = os.path.relpath(mp, ROOT)
    spec = importlib.util.spec_from_file_location("a1mini_module", mp); mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(mp)); spec.loader.exec_module(mod)
    if not hasattr(mod, "a1mini_build") or not hasattr(mod, "A1MINI_FITS"):
        res["problems"].append(f"A1 mini: {res['module']} offers no A1 mini version (needs a1mini_build(target_mm) and "
                               "A1MINI_FITS; experiments/STAGE2A_CAD_BRIEF.md §3). " + RULE); return res
    out = mod.a1mini_build(A1MINI["bed_mm"][0])
    parts, reported = (out if isinstance(out, tuple) else (out, {}))
    pdir = os.path.join(plates_dir(cad), "parts"); os.makedirs(pdir, exist_ok=True)
    for f in glob.glob(os.path.join(pdir, "*")):
        os.remove(f)
    qty_tab = getattr(mod, "A1MINI_QTY", {})
    ok = True
    for n, shp in parts.items():
        m = _to_mesh(shp, os.path.join(pdir, n + ".stl")); m.export(os.path.join(pdir, n + ".3mf"))
        bb = [round(float(v), 3) for v in (m.bounds[1] - m.bounds[0])]
        q = qty_tab.get(n, (native_qty or {}).get(n, 1))
        a = fit(bb, n in brim)
        res["parts"][n] = {"bbox_mm": bb, "qty": q, "a1mini": a, "file": os.path.relpath(os.path.join(pdir, n + ".stl"), ROOT)}
        if not a["fits"]:
            o = a["overshoot_mm"]; ok = False
            res["problems"].append(f"A1 mini version: {n} footprint {a['footprint_mm'][0]} x {a['footprint_mm'][1]} x {a['height_mm']} mm "
                                   f"exceeds 180 x 180 x 180 by x {o['x']} / y {o['y']} / z {o['z']} mm")
    for e in mod.A1MINI_FITS:
        nat = float(e["native_mm"]); vals = {}
        if e["name"] in reported:
            vals["reported"] = float(reported[e["name"]])
        if callable(e.get("measure")):
            vals["measured"] = float(e["measure"](parts))
        row = {"name": e["name"], "native_mm": nat, "meets": e["meets"], **{k + "_mm": round(v, 3) for k, v in vals.items()}}
        if not vals:
            row["ok"] = False; ok = False
            res["problems"].append(f"A1 mini version: fit '{e['name']}' has no value in the A1 mini build (report it or give a measure)")
        else:
            bad = {k: v for k, v in vals.items() if abs(v - nat) > FIT_TOL_MM}
            row["ok"] = not bad
            for k, v in bad.items():
                ok = False
                res["problems"].append(f"A1 mini version: fit '{e['name']}' is {v:.3f} mm ({k}) but its native value is {nat:.3f} mm "
                                       f"(meets {e['meets']}); every fit keeps its native value (HUMAN_DIRECTIVES 18)")
        res["fits"].append(row)
    res["ok"] = ok
    json.dump({"version": "separate", "module": res["module"], "ok": ok, "problems": res["problems"], "fits": res["fits"],
               "parts": res["parts"], "rule": RULE}, open(os.path.join(pdir, "version.json"), "w"), indent=1)
    return res


def pack(items):
    """items: [{"name", "w", "d", "brim"}] (one entry per printed copy). Each is placed with its brim and half the part gap
    around it. Returns plates: [[{"name", "x", "y", "rot", "w", "d"}]] where x, y is the lower-left corner of the part."""
    g = A1MINI["part_gap_mm"] / 2
    order = sorted(items, key=lambda it: (-(max(it["w"], it["d"])), -(it["w"] * it["d"]), it["name"]))
    plates = []
    for it in order:
        b = brim_of(it.get("brim"))
        placed = False
        for pl in plates + [None, "bare"]:
            if pl is None or pl == "bare":
                pl = _new_plate(keep_free=pl is None); plates.append(pl)
            best = None
            for rot in (False, True):
                w, d = (it["d"], it["w"]) if rot else (it["w"], it["d"])
                W, D = w + 2 * (b + g), d + 2 * (b + g)
                for f in pl["free"]:
                    if W <= f[2] - f[0] + 1e-6 and D <= f[3] - f[1] + 1e-6:
                        key = (f[1], f[0])
                        if best is None or key < best[0]:
                            best = (key, f[0], f[1], W, D, rot, w, d)
            if best:
                _, x0, y0, W, D, rot, w, d = best
                pl["free"] = _split(pl["free"], (x0, y0, x0 + W, y0 + D))
                pl["items"].append({"name": it["name"], "x": round(x0 + b + g, 2), "y": round(y0 + b + g, 2),
                                    "rot": rot, "w": round(w, 2), "d": round(d, 2), "brim": bool(it.get("brim"))})
                placed = True
                break
            if not pl["items"]:
                plates.pop()
                if pl["free"] and len(pl["free"]) == 1:   # already tried the bare plate
                    raise ValueError(f"{it['name']} does not fit an empty A1 mini plate")
        assert placed
    return [pl["items"] for pl in plates]


# ---------------------------------------------------------------- export
def _svg(items, title):
    W, D = A1MINI["bed_mm"]; s = 3
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*s+20}" height="{D*s+40}" viewBox="-10 -30 {W*s+20} {D*s+40}">',
         f'<text x="0" y="-12" font-family="sans-serif" font-size="13">{title} (A1 mini 180 x 180 mm; not sliced)</text>',
         f'<rect x="0" y="0" width="{W*s}" height="{D*s}" fill="#f4f4f4" stroke="#333"/>']
    for k in A1MINI["keep_free"]:
        o.append(f'<rect x="{k[0]*s}" y="{(D-k[3])*s}" width="{(k[2]-k[0])*s}" height="{(k[3]-k[1])*s}" fill="none" stroke="#c00" stroke-dasharray="4 3"/>')
    for it in items:
        b = brim_of(it["brim"])
        if b:
            o.append(f'<rect x="{(it["x"]-b)*s}" y="{(D-it["y"]-it["d"]-b)*s}" width="{(it["w"]+2*b)*s}" height="{(it["d"]+2*b)*s}" fill="none" stroke="#888" stroke-dasharray="2 2"/>')
        o.append(f'<rect x="{it["x"]*s}" y="{(D-it["y"]-it["d"])*s}" width="{it["w"]*s}" height="{it["d"]*s}" fill="#9cc3e6" stroke="#245"/>')
        o.append(f'<text x="{(it["x"]+1)*s}" y="{(D-it["y"]-it["d"]/2)*s+4}" font-family="sans-serif" font-size="11">{it["name"]}</text>')
    o.append("</svg>")
    return "\n".join(o)


def cad_dir(target):
    if os.path.isdir(os.path.join(ROOT, target, "out")):
        return os.path.join(ROOT, target)
    return os.path.join(ROOT, "experiments", target, "cad")


def quantities(cad):
    """qty per part name from check_mesh.json; the fit coupon (no check_mesh.json) prints every strip once."""
    f = os.path.join(cad, "check_mesh.json")
    names = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(cad, "out", "*.stl")))
    if os.path.exists(f):
        d = json.load(open(f))
        q = {os.path.splitext(os.path.basename(p["file"]))[0]: p.get("qty_in_episode", 0) for p in d["parts"]}
        return {n: q.get(n, 0) for n in names}
    return {n: 1 for n in names}


def variant_qty(cad):
    """print_qty per fit variant from cad/parts.json (LESSONS 50): an optional "print_qty" on a part entry puts that many
    copies on the variants plate (FL-4: six pins). Matched by the part's id, or its name with spaces as underscores.
    Default 1, so a parts.json without print_qty lays out exactly as before."""
    f = os.path.join(cad, "parts.json")
    if not os.path.exists(f):
        return {}
    d = json.load(open(f))
    d = d.get("parts", d) if isinstance(d, dict) else d
    out = {}
    for e in d if isinstance(d, list) else []:
        if isinstance(e, dict) and "print_qty" in e:
            q = int(e["print_qty"])
            if q < 1:
                raise SystemExit(f"{f}: print_qty of {e.get('id') or e.get('name')} must be 1 or more")
            for k in (e.get("id"), str(e.get("name", "")).replace(" ", "_")):
                if k:
                    out[k] = q
    return out


def layout(target, brim=()):
    import trimesh
    cad = cad_dir(target); qty = quantities(cad)
    meshes = {n: trimesh.load(os.path.join(cad, "out", n + ".stl"), force="mesh") for n in qty}
    native = all(fit(list(m.bounds[1] - m.bounds[0]), n in brim)["fits"] for n, m in meshes.items())
    scale = 1.0
    if not native:
        vj = os.path.join(plates_dir(cad), "parts", "version.json")
        v = json.load(open(vj)) if os.path.exists(vj) else None
        if not v or not v.get("ok"):
            scale_meshes()
        meshes = {n: trimesh.load(os.path.join(ROOT, p["file"]), force="mesh") for n, p in v["parts"].items()}
        qty = {n: p["qty"] for n, p in v["parts"].items()}
    def items(names_q):
        out = []
        for n, q in names_q:
            e = meshes[n].bounds[1] - meshes[n].bounds[0]
            for i in range(q):
                out.append({"name": n if q == 1 else f"{n}#{i+1}", "part": n, "w": float(e[0]), "d": float(e[1]), "brim": n in brim})
        return out
    groups = [("plate", items([(n, q) for n, q in qty.items() if q > 0]))]
    vq = variant_qty(cad)
    var = items([(n, vq.get(n, 1)) for n, q in qty.items() if q == 0])
    if var:
        groups.append(("variants", var))
    od = plates_dir(cad); os.makedirs(od, exist_ok=True)
    import shutil
    for f in glob.glob(os.path.join(od, "*")):
        if os.path.basename(f) == "parts" and not native:
            continue   # the rebuilt A1 mini version written by tools/cad_check.py
        shutil.rmtree(f) if os.path.isdir(f) else os.remove(f)
    summary = {"printer": A1MINI["name"], "bed_mm": list(A1MINI["bed_mm"]), "height_mm": A1MINI["height_mm"],
               "edge_margin_mm": A1MINI["edge_margin_mm"], "part_gap_mm": A1MINI["part_gap_mm"],
               "keep_free": A1MINI["keep_free"], "source": A1MINI["source"], "checked": A1MINI["checked"],
               "version": "native" if native else "separate", "scale": scale,
               "spec_line": "A1 mini: native fit" if native else "A1 mini: separate version, fits kept",
               "sliced": False, "plates": []}
    for kind, its in groups:
        byname = {it["name"]: it for it in its}
        for i, pl in enumerate(pack(its), 1):
            tag = f"plate_{i}" if kind == "plate" else (f"variants_{i}" if i > 1 else "variants")
            sc = trimesh.Scene()
            for it in pl:
                m = meshes[byname[it["name"]]["part"]].copy()
                if it["rot"]:
                    m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [0, 0, 1]))
                m.apply_translation([it["x"] - m.bounds[0][0], it["y"] - m.bounds[0][1], -m.bounds[0][2]])
                assert m.bounds[1][0] <= A1MINI["bed_mm"][0] and m.bounds[1][1] <= A1MINI["bed_mm"][1]
                sc.add_geometry(m, node_name=it["name"], geom_name=it["name"])
            sc.export(os.path.join(od, tag + ".3mf"))
            open(os.path.join(od, tag + ".svg"), "w").write(_svg(pl, f"{os.path.relpath(cad, ROOT)} {tag}"))
            summary["plates"].append({"file": tag + ".3mf", "kind": kind, "parts": pl})
    json.dump(summary, open(os.path.join(od, "plates.json"), "w"), indent=1)
    return summary


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__ or "a1mini.py <id> [--brim part,part]")
    t = sys.argv[1]
    br = set(sys.argv[sys.argv.index("--brim") + 1].split(",")) if "--brim" in sys.argv else set()
    s = layout(t, br)
    print(s["spec_line"])
    for p in s["plates"]:
        print(p["file"], p["kind"], ", ".join(it["name"] for it in p["parts"]))
