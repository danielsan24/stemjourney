#!/usr/bin/env python3
"""The print pack of a built episode: the only print files a family needs, in one folder, in one format.

  print_pack.py MC-1          write dist/print/MC-1/
  print_pack.py --all         every built episode (tools/ids.py built)
  print_pack.py --check       exit 1 if a built episode has no pack, an old pack, or an .stl in its pack

Why (HUMAN_DIRECTIVES 21): a helper who printed two episodes was handed every part twice, as .stl and as .3mf. The pack
holds .3mf only, ready plates first, in two folders by bed size:

  bed_220mm/   the normal case: plates for a bed of 220 x 220 mm or more. 220 mm is the smallest side among the
               reference printers (print/compatibility.md: A1 256 x 256, CORE One+ 250 x 220, P2S 256 x 256, K3 260 x 260).
               The larger bed is used to print the episode on as few plates as possible. Always the native parts.
  bed_180mm/   the exception: plates for a bed of 180 x 180 mm (A1 mini). More plates. If a native part is longer than
               180 mm, this folder holds the separate 180 mm design (HUMAN_DIRECTIVES 18: rebuilt from the source, every
               fit unchanged), and its own single_parts/.
  in each:     plate_1.3mf, plate_2.3mf ...   open, slice, print: every part of the episode, counted and placed
               fit_variants.3mf               tighter / looser versions, only if the fit test in the Grown-up check asks for one
  single_parts/<part>.3mf      one native part each, for a reprint
  HOW_TO_PRINT.md              which folder to use, the plates, grams and hours (estimates), settings

bed_180mm is a copy of experiments/<id>/cad/out/a1mini/ (tools/a1mini.py). bed_220mm is laid out here with the same
packer on a 220 x 220 mm bed, no edge margin, from the native meshes. The .stl files stay in experiments/<id>/cad/out/
as the input of the mesh checks; they are not in the pack.
"""
import json, math, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ids as IDS
import a1mini as A
import booklet_format as BF
import print_settings as PS

STD = {"name": "standard bed", "bed_mm": (220.0, 220.0), "height_mm": 220.0, "keep_free": []}   # smallest side of the reference beds


def counted(parts):
    names = [q["name"].split("#")[0] for q in parts]
    return ", ".join(f"{names.count(n)} x {n}" for n in dict.fromkeys(names))


def std_plates(i, out_dir, brim, dst):
    """Lay the native parts out on the standard bed and write the plates; returns [(file, kind, parts)]."""
    import trimesh
    qty = A.quantities(os.path.dirname(out_dir))
    meshes = {n: trimesh.load(os.path.join(out_dir, n + ".stl"), force="mesh") for n in qty}
    def items(nq):
        o = []
        for n, q in nq:
            e = meshes[n].bounds[1] - meshes[n].bounds[0]
            o += [{"name": n if q == 1 else f"{n}#{k + 1}", "part": n, "w": float(e[0]), "d": float(e[1]), "brim": n in brim} for k in range(q)]
        return o
    groups = [("plate", items([(n, q) for n, q in qty.items() if q > 0]))]
    vq = A.variant_qty(os.path.dirname(out_dir))   # LESSONS 50: optional print_qty per variant, default 1
    var = items([(n, vq.get(n, 1)) for n, q in qty.items() if q == 0])
    if var:
        groups.append(("variants", var))
    saved = {k: A.A1MINI[k] for k in STD}
    A.A1MINI.update(STD)
    res = []
    try:
        for kind, its in groups:
            by = {it["name"]: it for it in its}
            for k, pl in enumerate(A.pack(its), 1):
                tag = f"plate_{k}" if kind == "plate" else ("fit_variants" if k == 1 else f"fit_variants_{k}")
                sc = trimesh.Scene()
                for it in pl:
                    m = meshes[by[it["name"]]["part"]].copy()
                    if it["rot"]:
                        m.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [0, 0, 1]))
                    m.apply_translation([it["x"] - m.bounds[0][0], it["y"] - m.bounds[0][1], -m.bounds[0][2]])
                    assert m.bounds[0][0] >= -1e-6 and m.bounds[0][1] >= -1e-6 and m.bounds[1][0] <= STD["bed_mm"][0] + 1e-6 and m.bounds[1][1] <= STD["bed_mm"][1] + 1e-6, it["name"]
                    sc.add_geometry(m, node_name=it["name"], geom_name=it["name"])
                sc.export(os.path.join(dst, tag + ".3mf"))
                res.append((tag + ".3mf", kind, pl))
    finally:
        A.A1MINI.update(saved)
    return res


def clear_plates(i, dst):
    """take the parts of print/settings.yaml `off_plates` off every ready plate (DY-5's flow strip: a 0.45 mm wall has no
    first layer with the stock profile, and one such part stops the slicer for the whole plate)"""
    import glob
    import trimesh
    off = set(PS.off_plates(i))
    for f in glob.glob(os.path.join(dst, "bed_*", "plate_*.3mf")) if off else []:
        sc = trimesh.load(f)
        gone = [n for n in list(sc.graph.nodes_geometry) if str(n).split("#")[0] in off or str(sc.graph[n][1]).split("#")[0] in off]
        if gone:
            keep = trimesh.Scene()
            for n in sc.graph.nodes_geometry:
                if n not in gone:
                    T, g = sc.graph[n]
                    keep.add_geometry(sc.geometry[g], node_name=n, geom_name=g, transform=T)
            keep.export(f)
            print(f"{i}: {os.path.relpath(f, dst)}: {', '.join(gone)} left off the plate")


def title(i):
    try:
        m = re.search(r'^title:\s*"?(.*?)"?\s*$', open(os.path.join(ROOT, "content", i, "story.md"), encoding="utf-8").read(), re.M)
        t = m.group(1).strip() if m else ""
        return t[len(i):].lstrip(" :-—") if t.startswith(i) else t   # a title that already starts with the id
    except OSError:
        return ""   # before stage 3 there is no story.md: the heading is the id alone, never "FL-3 FL-3" (LESSONS 35)


SPECIAL = re.compile(r"\bpause\b|\bbrim\b|\binfill\b|\bwalls?\b|\bglue\b", re.I)


def part_instructions(i, brim=()):
    """Per-part print instructions (LESSONS 74): print pauses, brim, infill other than stock, from the parts table of
    experiments/<id>/cad/print_notes.md (orientation and infill cells) and from optional parts.json keys
    (print_pause, brim, infill, print_note). Returns [(part name, instruction)]."""
    cad = os.path.join(ROOT, "experiments", i, "cad")
    out = {}
    def add(name, txt):
        txt = txt.strip().rstrip(".")
        if txt and txt not in out.setdefault(name, []):
            out[name].append(txt)
    try:
        lines = open(os.path.join(cad, "print_notes.md"), encoding="utf-8").read().splitlines()
    except OSError:
        lines = []
    head = None
    for ln in lines:
        if not ln.startswith("|"):
            head = None if not ln.strip() else head
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if cells and cells[0] == "part" and "infill" in cells and "orientation" in cells:
            head = cells
            continue
        if head is None or set(ln.replace("|", "").strip()) <= set("-: "):
            continue
        row = dict(zip(head, cells))
        name = re.split(r"\s*[(:]", row.get("part", ""))[0].strip()
        inf, ori = row.get("infill", ""), row.get("orientation", "")
        if inf and not inf.lower().startswith(("stock", "default", "standard", "—", "-")):
            add(name, f"infill {inf}")
        for bit in re.split(r";\s*", ori):
            if SPECIAL.search(bit):
                add(name, bit)
    try:
        parts = json.load(open(os.path.join(cad, "parts.json"), encoding="utf-8"))
    except (OSError, ValueError):
        parts = []
    for q in parts if isinstance(parts, list) else []:
        if not isinstance(q, dict) or "name" not in q:
            continue
        if q.get("print_pause"):
            add(q["name"], q["print_pause"] if isinstance(q["print_pause"], str) else "print pause (see print_notes.md)")
        if q.get("brim"):
            add(q["name"], "brim" if q["brim"] is True else f"brim {q['brim']}")
        if q.get("infill"):
            add(q["name"], f"infill {q['infill']}")
        if q.get("print_note"):
            add(q["name"], q["print_note"])
    for n in brim:
        if not any("brim" in t.lower() for t in out.get(n, [])):
            add(n, "brim on (set on the plate)")
    return [(n, "; ".join(t)) for n, t in out.items() if t]


def pack(i):
    out_dir = os.path.join(ROOT, "experiments", i, "cad", "out")
    a1 = A.plates_dir(os.path.dirname(out_dir))
    pj = os.path.join(a1, "plates.json")
    if not os.path.exists(pj):
        sys.exit(f"{i}: no {os.path.relpath(pj, ROOT)}; run tools/a1mini.py {i} first")
    plates = json.load(open(pj))
    separate = plates.get("version") not in (None, "native")
    mesh = json.load(open(os.path.join(ROOT, "experiments", i, "cad", "check_mesh.json")))
    dst = os.path.join(ROOT, "dist", "print", i)
    shutil.rmtree(dst, ignore_errors=True)
    d220, d180 = os.path.join(dst, "bed_220mm"), os.path.join(dst, "bed_180mm")
    for d in (d220, d180, os.path.join(dst, "single_parts")):
        os.makedirs(d)
    brim = {q["name"].split("#")[0] for p in plates["plates"] for q in p["parts"] if q.get("brim")}
    big = std_plates(i, out_dir, brim, d220)
    small = []
    for p in plates["plates"]:
        name = p["file"].replace("variants", "fit_variants") if p["kind"] == "variants" else p["file"]
        shutil.copy(os.path.join(a1, p["file"]), os.path.join(d180, name))
        small.append((name, p["kind"], p["parts"]))
    clear_plates(i, dst)
    singles = sorted(f for f in os.listdir(out_dir) if f.endswith(".3mf"))
    for f in singles:
        shutil.copy(os.path.join(out_dir, f), os.path.join(dst, "single_parts", f))
    scr = os.path.join(ROOT, "experiments", i, "screens")   # pictures shown on a phone screen (OP-3), kept with the pack
    if os.path.isdir(scr):
        shutil.copytree(scr, os.path.join(dst, "screens"))
    if separate:
        os.makedirs(os.path.join(d180, "single_parts"))
        for f in sorted(os.listdir(os.path.join(a1, "parts"))):
            if f.endswith(".3mf"):
                shutil.copy(os.path.join(a1, "parts", f), os.path.join(d180, "single_parts", f))
    s = mesh.get("summary", {})
    def table(folder, rows):
        pl = [r for r in rows if r[1] == "plate"]
        o = ["| print this | what is on it |", "|---|---|"] + [f"| `{folder}/{f}` | {counted(p)} |" for f, _, p in pl]
        return o, len(pl), [r for r in rows if r[1] != "plate"]
    t220, n220, v220 = table("bed_220mm", big)
    t180, n180, v180 = table("bed_180mm", small)
    special = part_instructions(i, brim)
    notes_txt = ""
    try:
        notes_txt = open(os.path.join(ROOT, "experiments", i, "cad", "print_notes.md"), encoding="utf-8").read()
    except OSError:
        pass
    if re.search(r"print pause|add a pause|pause before", notes_txt, re.I) and not any("pause" in t.lower() for _, t in special):
        msg = f"{i}: print_notes.md names a print pause but no part row or parts.json carries it (LESSONS 74)"
        if IDS.strict_r7(i):
            sys.exit("FAIL " + msg)
        print("NOTE " + msg)
    per_part = (["**Parts with their own settings** (set these in the slicer for that part; everything else stock):", ""]
                + [f"- **{n}**: {t}" for n, t in special] + [""]) if special else []
    o = [f"# {i}{(' ' + title(i)) if title(i) else ''}: how to print", "",
         "All files are `.3mf`. Open a plate in your slicer (the printer's own program), choose your printer and PLA, and print.",
         "No supports, no raft. Layer 0.20 mm, 0.4 mm nozzle, the slicer's standard PLA profile.", "",
         ] + per_part + ["Pick the folder for your printer's bed:", "",
         f"## `bed_220mm/`: a bed of 220 x 220 mm or more (most printers): {n220} plate{'s' if n220 != 1 else ''}", "",
         "For example Bambu Lab A1, P1 and P2 series, Prusa CORE One, Creality K series and Ender-size printers.", ""] + t220 + ["",
         f"## `bed_180mm/`: a bed of 180 x 180 mm (Bambu Lab A1 mini and similar): {n180} plate{'s' if n180 != 1 else ''}", ""]
    if separate:
        o += ["At least one part of this episode is longer than 180 mm. This folder holds a separate 180 mm design of the "
              "parts: overall sizes are smaller, every fit is unchanged. Its single parts are in `bed_180mm/single_parts/`.", ""]
    o += t180 + ["", "Each folder holds the whole episode"
          + (f": about {s['total_grams']} g of filament and {s['total_hours']} h on the reference printer" if "total_grams" in s else "")
          + ". Grams and hours are estimates from a volume model, not from a slicer; more plates take a little longer."]
    if v220 or v180:
        o += ["", f"**Only if the fit test on {BF.label(i, 'adult')} of the booklet asks for it:** `fit_variants.3mf` in your folder "
              f"({counted([q for _, _, p in v220 for q in p])}). "
              + (f"Print every `fit_variants` file of that folder. {PS.variant_set(i)}" if PS.variant_set(i) else
                 ("It holds one of each tighter or looser version" if all(n == 1 for n in A.variant_qty(os.path.dirname(out_dir)).values())
                 else "It holds the tighter or looser versions in the counts above")
              + "; delete the ones you do not need before printing.")]
    o += ["", "**One part broke or went missing?** Print it alone from `single_parts/`.", "",
          f"The booklet, the safety page and the parametric source are in the project: `dist/pdf-a4/{i}.pdf`, `SAFETY.md`, "
          f"`experiments/{i}/cad/`.", ""]
    open(os.path.join(dst, "HOW_TO_PRINT.md"), "w", encoding="utf-8").write(PS.with_block("\n".join(o), i))
    print(f"{i}: dist/print/{i}/  bed_220mm {n220} plate(s), bed_180mm {n180} plate(s){' (separate 180 mm design)' if separate else ''}, {len(singles)} single parts")


def check():
    bad = []
    for i in IDS.built():
        d = os.path.join(ROOT, "dist", "print", i, "HOW_TO_PRINT.md")
        pj = os.path.join(A.plates_dir(os.path.join(ROOT, "experiments", i, "cad")), "plates.json")
        if not os.path.exists(d):
            bad.append(f"{i}: no print pack")
        elif not all(os.path.exists(os.path.join(os.path.dirname(d), b, "plate_1.3mf")) for b in ("bed_220mm", "bed_180mm")):
            bad.append(f"{i}: the pack lacks bed_220mm/ or bed_180mm/")
        elif os.path.exists(pj) and os.path.getmtime(pj) > os.path.getmtime(d):
            bad.append(f"{i}: print pack is older than its plates")
        elif any(f.endswith(".stl") for _, _, fs in os.walk(os.path.dirname(d)) for f in fs):
            bad.append(f"{i}: an .stl file is in the pack")
    print("\n".join(bad) if bad else f"print packs OK ({len(IDS.built())} built episodes)")
    return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
    elif a[0] == "--check":
        sys.exit(check())
    else:
        for i in (IDS.built() if a[0] == "--all" else a):
            msg = IDS.explain(i)
            if msg:
                sys.exit(msg)
            pack(i)
