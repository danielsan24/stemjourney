#!/usr/bin/env python3
"""Slice the print packs with a real slicer: do the plates open, is anything unprintable, how many grams and hours?

  slice_check.py MC-1 [MA-2 ...] | --all        every plate of dist/print/<id>/ on three printers, then the episode's
                                                grams and hours with its own settings (print/settings.yaml `slicer`)
  --write                                       also update release/slicer.json (the measured figures of each episode)
  --keep                                        keep the G-code in scratch/slice/

Needs OrcaSlicer 2.5 or later (not in the repository): ORCA=/path/to/OrcaSlicer, else /Applications/OrcaSlicer.app. The
printer profiles (AGPL, never committed) are read from Orca's own repository at the tag in PROFILE_TAG into
scratch/slice/profiles/. Needs the network once. `make print-pack EP=<id>` builds a missing pack.

What it proves: a plate loads, every part is on the bed, the slicer finds nothing floating or colliding, and the grams
and hours are a slicer's, not the volume model's. What it does not prove: that the print works, fits or holds water.
"""
import concurrent.futures as cf
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ids as IDS  # noqa: E402
import print_settings as PS  # noqa: E402

WORK = os.path.join(ROOT, "scratch", "slice")
PROFILE_TAG = "v2.5.4"
RAW = "https://raw.githubusercontent.com/OrcaSlicer/OrcaSlicer/" + PROFILE_TAG + "/resources/profiles/"
# printer: (vendor, machine, process, filament, bed folder of the pack)
PRINTERS = {
    "a1": ("BBL", "Bambu Lab A1 0.4 nozzle", "0.20mm Standard @BBL A1", "Generic PLA @BBL A1", "bed_220mm"),
    "p2s": ("BBL", "Bambu Lab P2S 0.4 nozzle", "0.20mm Standard @BBL P2S", "Generic PLA @BBL P2S", "bed_220mm"),
    "a1mini": ("BBL", "Bambu Lab A1 mini 0.4 nozzle", "0.20mm Standard @BBL A1M", "Generic PLA @BBL A1M", "bed_180mm"),
}
REFERENCE = "a1"


def orca():
    for p in (os.environ.get("ORCA"), "/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer", shutil.which("orca-slicer")):
        if p and os.path.exists(p):
            return p
    sys.exit("OrcaSlicer not found: install it (https://github.com/OrcaSlicer/OrcaSlicer/releases) or set ORCA=<program>")


def profile(vendor, kind, name):
    """a stock profile with everything it inherits, as one flat dict"""
    f = os.path.join(WORK, "profiles", vendor, kind, name + ".json")
    if not os.path.exists(f):
        os.makedirs(os.path.dirname(f), exist_ok=True)
        urllib.request.urlretrieve(RAW + urllib.parse.quote(f"{vendor}/{kind}/{name}.json"), f)
    d, out = json.load(open(f, encoding="utf-8")), {}
    for base in [d.get("inherits")] + list(d.get("include") or []):
        if base:
            out.update({k: v for k, v in profile(vendor, kind, base).items() if k != "name"})
    out.update(d)
    return out


def flat(printer, kind, over=None):
    vendor, machine, process, filament, _ = PRINTERS[printer]
    d = profile(vendor, kind, {"machine": machine, "process": process, "filament": filament}[kind])
    d = {k: v for k, v in d.items() if k not in ("inherits", "include")}
    d["from"] = "system"
    d.update(over or {})
    tag = re.sub(r"\W+", "-", json.dumps(over, sort_keys=True)) if over else "stock"
    p = os.path.join(WORK, "flat", f"{printer}_{kind}_{tag[:120]}.json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, "w", encoding="utf-8"), indent=1)
    return p


def overrides(g):
    o = {}
    for k, key in (("walls", "wall_loops"), ("top", "top_shell_layers"), ("bottom", "bottom_shell_layers"), ("layer", "layer_height"), ("seam", "seam_position")):
        if k in g:
            o[key] = str(g[k])
    if "infill" in g:
        o["sparse_infill_density"] = f"{g['infill']}%"
    if "brim" in g:
        o.update(brim_type="outer_only", brim_width=str(g["brim"]))
    if "first_line" in g:
        o["initial_layer_line_width"] = str(g["first_line"])
    return o


def run(printer, files, out, over=None, arrange=False, strict=True):
    """-> dict(ok, grams, hours, plates, message)"""
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    cmd = [orca(), "--datadir", os.path.join(WORK, "data", os.path.basename(out)),
           "--load-settings", flat(printer, "machine") + ";" + flat(printer, "process", over), "--load-filaments", flat(printer, "filament"),
           "--arrange", "1" if arrange else "0", "--slice", "0", "--export-statistics", "--outputdir", out] + (["--strict"] if strict else []) + [os.path.abspath(f) for f in files]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=900, cwd=out)      # Orca drops a log in the working folder
    stats = [json.load(open(p))["summary"] for p in glob.glob(os.path.join(out, "plate_*.statistics.json"))]
    msg = [l for l in (r.stdout + r.stderr).splitlines() if re.search(r"error|warning|float|support|collision|conflict|outside|empty|exceed|fail", l, re.I)]
    return dict(ok=r.returncode == 0 and bool(stats), code=r.returncode, grams=sum(s["weight"] for s in stats), hours=sum(s["time"] for s in stats) / 3600,
                plates=len(stats), message=" / ".join(m.strip()[:240] for m in msg[-3:]))


def quantities(i):
    d = json.load(open(os.path.join(ROOT, "experiments", i, "cad", "check_mesh.json"), encoding="utf-8"))
    return {os.path.splitext(os.path.basename(p["file"]))[0]: int(p.get("qty_in_episode", 1)) for p in d["parts"]}, d["summary"]


def groups(i):
    """[(overrides, [part, ...])]: the parts an episode needs, by the settings they print with"""
    qty, _ = quantities(i)
    e = PS.load().get(i) or {}
    want = {n: 1 for n in e["print_files"]} if e.get("print_files") else {n: q for n, q in qty.items() if q > 0}
    gs = e.get("slicer") or []
    out = {}
    for n, q in want.items():
        g = next((g for g in gs if n in g.get("parts", [n])), {})
        o = overrides(g)
        out.setdefault(json.dumps(o, sort_keys=True), (o, []))[1].extend([n] * q)
    return list(out.values())


def episode(i, keep=False):
    pack = os.path.join(ROOT, "dist", "print", i)
    if not os.path.isdir(pack):
        return dict(id=i, problems=[f"no dist/print/{i}/ (make print-pack EP={i})"], plates=[])
    res, problems = [], []
    for pr, spec in PRINTERS.items():
        for f in sorted(glob.glob(os.path.join(pack, spec[4], "*.3mf"))):
            name = f"{spec[4]}/{os.path.basename(f)}"
            out = os.path.join(WORK, "out", f"{i}_{pr}_{os.path.basename(f)[:-4]}")
            r = run(pr, [f], out)
            if not r["ok"]:                      # what is it: a warning (slices without --strict) or an error?
                r2 = run(pr, [f], out, strict=False)
                problems.append(f"{'WARNING' if r2['ok'] else 'ERROR'} {pr} {name}: {r['message'] or 'exit ' + str(r['code'])}")
            res.append(dict(printer=pr, plate=name, ok=r["ok"]))
            if not keep:
                shutil.rmtree(out, ignore_errors=True)
    grams = hours = 0.0
    for k, (o, parts) in enumerate(groups(i)):
        out = os.path.join(WORK, "out", f"{i}_own_{k}")
        r = run(REFERENCE, [os.path.join(pack, "single_parts", n + ".3mf") for n in parts], out, o, arrange=True)
        if not r["ok"]:
            r2 = run(REFERENCE, [os.path.join(pack, "single_parts", n + ".3mf") for n in parts], out, o, arrange=True, strict=False)
            problems.append(f"{'WARNING' if r2['ok'] else 'ERROR'} own settings {o or 'stock'} on {sorted(set(parts))}: {r['message'] or 'exit ' + str(r['code'])}")
            r = r2
        grams, hours = grams + r["grams"], hours + r["hours"]
        if not keep:
            shutil.rmtree(out, ignore_errors=True)
    s = quantities(i)[1]
    why = (PS.load().get(i) or {}).get("slicer_note")
    if why and problems and all(p.startswith("WARNING") for p in problems):      # looked at and explained; an ERROR never is
        problems, explained = [], why
    else:
        explained = None
    return dict(id=i, explained=explained, grams=round(grams, 1), hours=round(hours, 2), est_grams=s.get("total_grams"), est_hours=s.get("total_hours"), plates=res, problems=problems)


def main():
    a = sys.argv[1:]
    eps = IDS.built() if "--all" in a else [x for x in a if not x.startswith("-")]
    if not eps:
        print(__doc__)
        return 0
    for pr in PRINTERS:                          # fetch the profiles once, before the parallel part
        for kind in ("machine", "process", "filament"):
            flat(pr, kind)
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(lambda i: episode(i, "--keep" in a), eps))
    bad = 0
    for r in res:
        n = len(r["plates"]) if r.get("explained") else sum(p["ok"] for p in r["plates"])
        print(f"{r['id']}: {n}/{len(r['plates'])} plates clean; {r.get('grams')} g, {r.get('hours')} h (volume model {r.get('est_grams')} g, {r.get('est_hours')} h)")
        for p in r["problems"]:
            print("   " + p)
        if r.get("explained"):
            print("   explained: " + r["explained"])
        bad += bool(r["problems"])
    if "--write" in a:
        f = os.path.join(ROOT, "release", "slicer.json")
        old = json.load(open(f, encoding="utf-8"))["episodes"] if os.path.exists(f) else {}
        old.update({r["id"]: {k: r[k] for k in ("grams", "hours", "est_grams", "est_hours", "problems", "explained") if r.get(k) not in (None, [])} for r in res if "grams" in r})
        json.dump({"slicer": "OrcaSlicer " + PROFILE_TAG, "printer": PRINTERS[REFERENCE][1], "process": PRINTERS[REFERENCE][2],
                   "note": "sliced, not printed; grams and hours of all parts of the episode with its own settings",
                   "episodes": {i: old[i] for i in IDS.ordered(old)}}, open(f, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"{len(res)} episodes, {bad} with something to look at")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
