#!/usr/bin/env python3
"""Print-size and degradation test of the QR codes (simulation, no network).

    python tools/qr/test_qr.py candidates   # compare (version, level) pairs on one code, write results + REPORT tables
    python tools/qr/test_qr.py final        # test the level chosen in site-src/qr_addresses.yaml on all codes
    python tools/qr/test_qr.py quick        # small smoke run (a few trials)

Decoders (independent code bases): ZXing-C++ (zxing-cpp) and OpenCV QRCodeDetector (opencv-python-headless).
Fixed random seeds (crc32 of the cell name). Success = decoded text equals the address exactly.
"""
import json
import sys
import zlib
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_qr  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
TRIALS = 40
SIZES_MM = (25, 35, 50)
HI = 16          # hi-res pixels per module in the master image
PAD = 6          # modules of white card around the code (the quiet zone is inside the code image)
SURFACE = 90     # grey table around the card
CANDIDATES = [(3, "L"), (4, "L"), (4, "M"), (4, "Q")]
EC_PCT = {"L": 7, "M": 15, "Q": 25, "H": 30}

# degradation cells: (name, dict). blur in module units, noise in grey levels (0..255), contrast ratio black:white
CELLS = [
    ("clean", {}),
    ("blur 0.20 mod", {"blur": 0.20}),
    ("blur 0.35 mod", {"blur": 0.35}),
    ("blur 0.50 mod", {"blur": 0.50}),
    ("contrast 4:1", {"contrast": 4}),
    ("contrast 2:1", {"contrast": 2}),
    ("noise sd 15", {"noise": 15}),
    ("noise sd 35", {"noise": 35}),
    ("tilt 30 deg in plane", {"rot": 30}),
    ("perspective 30 deg", {"persp": 30}),
    ("dim light", {"dim": True}),
    ("combo A: tilt30+blur.35+noise15", {"rot": 30, "blur": 0.35, "noise": 15}),
    ("combo B: persp30+contrast4+blur.20", {"persp": 30, "contrast": 4, "blur": 0.20}),
    ("combo C: persp30+dim+blur.35", {"persp": 30, "dim": True, "blur": 0.35}),
]
COMBOS = [n for n, _ in CELLS if n.startswith("combo")]
MODES = ["print300", "phone", "fill20"]   # fill20 has no print size


def seed(*parts):
    return zlib.crc32("|".join(map(str, parts)).encode())


@lru_cache(maxsize=None)
def matrix(address, level, version):
    m, v = make_qr.make_matrix(address, level, version)
    return np.array(m, dtype=np.uint8), v


@lru_cache(maxsize=None)
def master(address, level, version):
    """Hi-res float master: white card with the code (quiet zone inside) in the middle."""
    m, _ = matrix(address, level, version)
    n = m.shape[0]
    big = np.kron(1 - m, np.ones((HI, HI), dtype=np.uint8)).astype(np.float32) * 255
    p = PAD * HI
    return np.pad(big, p, constant_values=255), n


def geometry(hi, n, m_px, frame, rng, rot=0, persp=0):
    """Warp the master to a camera frame: module size m_px (dst px), random phase, optional tilt/perspective."""
    fw, fh = frame
    h, w = hi.shape
    s = m_px / HI                                    # dst px per hi px
    if s < 1:
        hi = cv2.GaussianBlur(hi, (0, 0), 0.35 / s)  # area-like prefilter
    cx = fw / 2 + rng.uniform(-0.5, 0.5) * m_px * 3
    cy = fh / 2 + rng.uniform(-0.5, 0.5) * m_px * 3
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    X = (src[:, 0] - w / 2) * s
    Y = (src[:, 1] - h / 2) * s
    pts = np.stack([X, Y, np.zeros(4)], 1)
    if rot:
        a = np.deg2rad(rot * rng.choice([-1, 1]))
        R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
        q = pts @ R.T
        dst = q[:, :2] + [cx, cy]
    elif persp:
        al = rng.uniform(0, 2 * np.pi)
        axis = np.array([np.cos(al), np.sin(al), 0.0]) * np.deg2rad(persp)
        R, _ = cv2.Rodrigues(axis)
        q = pts @ R.T
        f = 5.5 * w * s                              # camera distance 5.5 card widths
        dst = np.stack([f * q[:, 0] / (f + q[:, 2]) + cx, f * q[:, 1] / (f + q[:, 2]) + cy], 1)
    else:
        dst = pts[:, :2] + [cx, cy]
    H = cv2.getPerspectiveTransform(src, dst.astype(np.float32))
    return cv2.warpPerspective(hi, H, (fw, fh), flags=cv2.INTER_LINEAR,
                               borderMode=cv2.BORDER_CONSTANT, borderValue=SURFACE)


def sensor(img, cell, m_px, base_blur, rng):
    """Blur, tone, noise, quantise."""
    sig = (cell.get("blur", 0) * m_px) ** 2 + base_blur ** 2
    if sig > 0:
        img = cv2.GaussianBlur(img, (0, 0), float(np.sqrt(sig)))
    if "contrast" in cell:
        white = 200.0
        black = white / cell["contrast"]
        img = black + img / 255.0 * (white - black)
    if cell.get("dim"):
        W = 30.0                                     # photons at white; 4 % stray light at black
        lam = W * (0.04 + 0.96 * np.clip(img, 0, 255) / 255.0)
        img = (rng.poisson(lam) + rng.normal(0, 1.5, img.shape)) / W * 255.0
    if cell.get("noise"):
        img = img + rng.normal(0, cell["noise"], img.shape)
    return np.clip(np.rint(img), 0, 255).astype(np.uint8)


def render(address, level, version, mode, size_mm, cell, trial, tag):
    rng = np.random.default_rng(seed(tag, address, level, version, mode, size_mm, cell["name"], trial))
    hi, n = master(address, level, version)
    if mode == "print300":
        m_px = size_mm / n * 300 / 25.4
        L = (n + 2 * PAD) * m_px
        f = int(L * 1.7)
        frame, base = (f, f), 0.0
    elif mode == "phone":                            # 12 MP camera, 25 cm, frame 344 mm wide, preview at half resolution
        m_px = size_mm / n * (2000 / 344)
        frame, base = (1280, 960), 0.5
    else:                                            # code (with quiet zone) = 20 % of the height of a 3000 px frame, preview /3.125
        m_px = 0.2 * 3000 / n / 3.125
        frame, base = (1280, 960), 0.5
    img = geometry(hi, n, m_px, frame, rng, cell.get("rot", 0), cell.get("persp", 0))
    return sensor(img, cell, m_px, base, rng)


def decode_both(img, address):
    import zxingcpp
    r = zxingcpp.read_barcodes(img, formats=zxingcpp.BarcodeFormat.QRCode)
    zx = any(b.text == address for b in r)
    try:
        t, _, _ = cv2.QRCodeDetector().detectAndDecode(img)
    except cv2.error:
        t = ""
    return zx, t == address


def job(a):
    kind = a[0]
    cv2.setNumThreads(1)
    if kind == "print":
        _, address, level, version, mode, size_mm, cname, trial = a
        cell = dict(CELLS)[cname]; cell = dict(cell, name=cname)
        img = render(address, level, version, mode, size_mm, cell, trial, "t")
        return (a[:-1], *decode_both(img, address))
    _, address, level, version, size_mm, cname, trial = a   # screen
    img = render_screen(address, level, version, cname, trial)
    return (a[:-1], *decode_both(img, address))


# ---- screen test: PNG shown at 240+ CSS px on a second screen, photographed ----
SCREEN_CELLS = [(f"{sur} / {d}x / {cam} / blur {b}", {"sur": sur, "dpr": d, "ppm": pp, "blur": b})
                for sur in ("light", "dark") for d in (1, 2, 3) for cam, pp in (("near 7px/mod", 7.0), ("far 4.5px/mod", 4.5))
                for b in (0.7, 1.3)]


def render_screen(address, level, version, cname, trial):
    cell = dict(SCREEN_CELLS)[cname]
    rng = np.random.default_rng(seed("screen", address, level, version, cname, trial))
    m, _ = matrix(address, level, version)
    n = m.shape[0]
    s_png = make_qr.png_scale(n)
    ppm = s_png // 3 * cell["dpr"]                   # device pixels per module
    disp = np.kron(1 - m, np.ones((ppm, ppm), dtype=np.uint8)).astype(np.float32) * 255
    # LCD pixel grid: 12 % darkening on the last device row / column of each pixel
    yy, xx = np.indices(disp.shape)
    grid = np.where(((yy % 2) == 1) | ((xx % 2) == 1), 0.88, 1.0)
    disp = disp * np.where(disp > 0, grid, 1.0)
    fh, fw = 960, 1280
    page = 250.0 if cell["sur"] == "light" else 12.0
    pad = int(ppm * 10)
    big = np.full((disp.shape[0] + 2 * pad, disp.shape[1] + 2 * pad), page, np.float32)
    big[pad:-pad, pad:-pad] = disp
    if cell["sur"] == "dark":                        # bloom of the bright panel into the dark surround + veiling glare
        glow = cv2.GaussianBlur(big, (0, 0), ppm * 1.2)
        big = np.clip(0.93 * big + 0.12 * glow, 0, 255)
    sc = cell["ppm"] / ppm * rng.uniform(0.92, 1.08)  # non-integer ratio: moire
    a = np.deg2rad(rng.uniform(-8, 8))
    h, w = big.shape
    M = np.array([[sc * np.cos(a), -sc * np.sin(a), 0], [sc * np.sin(a), sc * np.cos(a), 0]], np.float32)
    M[:, 2] = np.array([fw / 2, fh / 2]) - M[:, :2] @ np.array([w / 2, h / 2]) + rng.uniform(-3, 3, 2)
    img = cv2.warpAffine(big, M, (fw, fh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=page)
    img = cv2.GaussianBlur(img, (0, 0), cell["blur"])
    img = img + rng.normal(0, 6, img.shape)
    return np.clip(np.rint(img), 0, 255).astype(np.uint8)


def run(cands, codes, trials, pool):
    """Returns {key: [zx_ok, cv_ok, n]} with key = 'level-version|code|mode|size|cell'."""
    tasks = []
    for ver, lvl in cands:
        for code, addr in codes:
            for cname, _ in CELLS:
                for mode in MODES:
                    for size in ((0,) if mode == "fill20" else SIZES_MM):
                        for t in range(trials):
                            tasks.append(("print", addr, lvl, ver, mode, size, cname, t))
            for cname, _ in SCREEN_CELLS:
                for t in range(trials):
                    tasks.append(("screen", addr, lvl, ver, 0, cname, t))
    res = {}
    addr2code = {addr: code for code, addr in codes}
    for r in pool.imap_unordered(job, tasks, chunksize=8):
        a, zx, cvok = r
        if a[0] == "print":
            _, addr, lvl, ver, mode, size, cname = a
            key = f"{ver}{lvl}|{addr2code[addr]}|{mode}|{size}|{cname}"
        else:
            _, addr, lvl, ver, _, cname = a
            key = f"{ver}{lvl}|{addr2code[addr]}|screen|0|{cname}"
        v = res.setdefault(key, [0, 0, 0])
        v[0] += zx; v[1] += cvok; v[2] += 1
    return res


def pct(v):
    return f"{100 * v[0] // v[2]}/{100 * v[1] // v[2]}"


def agg(res, cand, codes, mode, size, cname):
    t = [0, 0, 0]
    for c in codes:
        v = res.get(f"{cand}|{c}|{mode}|{size}|{cname}")
        if v:
            for i in range(3):
                t[i] += v[i]
    return t


MILD = ["clean", "blur 0.20 mod", "contrast 4:1", "contrast 2:1", "noise sd 15", "tilt 30 deg in plane", "perspective 30 deg"]
SCOPES = [("mild set (" + ", ".join(MILD) + ")", MILD),
          ("all single degradations", [n for n, _ in CELLS if n not in COMBOS]),
          ("all cells incl. combinations", [n for n, _ in CELLS])]


def smallest(res, cand, codes, mode, cells, di):
    """Smallest of 25/35/50 mm where every cell succeeds in 100 % of trials (di 0 zxing, 1 opencv, None both)."""
    for size in SIZES_MM:
        good = True
        for cn in cells:
            t = agg(res, cand, codes, mode, size, cn)
            if di is None:
                good &= t[0] == t[2] and t[1] == t[2]
            else:
                good &= t[di] == t[2]
        if good:
            return size
    return None


def mean_rate(res, cand, codes, modes, cells, di):
    num = den = 0
    for mode in modes:
        for size in ((0,) if mode == "fill20" else SIZES_MM):
            for cn in cells:
                t = agg(res, cand, codes, mode, size, cn)
                num += t[di]; den += t[2]
    return 100 * num / den


def weakest(res, cand, codes):
    worst = None
    for k, v in res.items():
        if not k.startswith(cand + "|") or k.split("|")[1] not in codes:
            continue
        for di, dn in ((0, "zxing"), (1, "opencv")):
            r = v[di] / v[2]
            if worst is None or r < worst[0]:
                worst = (r, k, dn)
    return worst


def tables_md(res, cands, codes, final):
    L = ["| candidate | modules (with quiet zone) | module mm at 25 / 35 / 50 mm | EC capacity | mean success ZXing, all cells | mean success OpenCV, all cells | ZXing, harsh cells only | OpenCV, harsh cells only |",
         "|---|---|---|---|---|---|---|---|"]
    harsh = [n for n, _ in CELLS if n not in MILD]
    for ver, lvl in cands:
        cand = f"{ver}{lvl}"
        n = matrix(next(iter(ADDR.values())), lvl, ver)[0].shape[0]
        allc = [c for c, _ in CELLS]
        L.append(f"| v{ver}-{lvl} | {n} | " + " / ".join(f"{s / n:.3f}" for s in SIZES_MM) + f" | {EC_PCT[lvl]} % | "
                 + " | ".join(f"{mean_rate(res, cand, codes, ('print300', 'phone', 'fill20'), cl, d):.1f} %" for cl in (allc, harsh) for d in (0, 1)).replace("|", "|") + " |")
    L = L[:2] + [L[2 + i] for i in range(len(cands))]
    for ver, lvl in cands:
        cand = f"{ver}{lvl}"
        n = matrix(next(iter(ADDR.values())), lvl, ver)[0].shape[0]
        L.append(f"\n### Candidate version {ver}, level {lvl} ({n} modules with quiet zone; module size at 25/35/50 mm: "
                 + " / ".join(f"{s / n:.3f}" for s in SIZES_MM) + " mm)\n")
        L.append("Cells are `ZXing % / OpenCV %` over " + f"{TRIALS * len(codes)} trials "
                 + ("(all six codes pooled)" if len(codes) > 1 else "(code `it`)") + ". Print size = side of the code including its quiet zone.\n")
        hdr = ["degradation"] + [f"{m} {s}mm" for m in ("print300", "phone") for s in SIZES_MM] + ["fill20"]
        L.append("| " + " | ".join(hdr) + " |")
        L.append("|" + "---|" * len(hdr))
        for cn, _ in CELLS:
            row = [cn]
            for mode in ("print300", "phone"):
                for s in SIZES_MM:
                    row.append(pct(agg(res, cand, codes, mode, s, cn)))
            row.append(pct(agg(res, cand, codes, "fill20", 0, cn)))
            L.append("| " + " | ".join(row) + " |")
        L.append("\nScreen PNG shown at >= 240 CSS px, photographed from a second screen (`ZXing % / OpenCV %`):\n")
        L.append("| screen cell | result |\n|---|---|")
        for cn, _ in SCREEN_CELLS:
            L.append(f"| {cn} | {pct(agg(res, cand, codes, 'screen', 0, cn))} |")
        L.append("\nSmallest print size (mm) at which every cell of the set decodes in 100 % of trials (none = not even at 50 mm):\n")
        L.append("| set | sampling | ZXing | OpenCV | both |\n|---|---|---|---|---|")
        for sn, cells in SCOPES:
            for mode in ("print300", "phone"):
                r = [smallest(res, cand, codes, mode, cells, d) for d in (0, 1, None)]
                L.append(f"| {sn} | {mode} | " + " | ".join(str(x) if x else "none" for x in r) + " |")
        w = weakest(res, cand, codes)
        L.append(f"\nWeakest cell: `{w[1]}` with {w[2]}: {100 * w[0]:.0f} %.\n")
    return "\n".join(L)


def main():
    global ADDR, TRIALS
    mode = sys.argv[1] if len(sys.argv) > 1 else "final"
    cfg = make_qr.load_config(ROOT)
    ADDR = {i["code"]: i["address"] for i in cfg["items"]}
    trials = 3 if mode == "quick" else TRIALS
    TRIALS = trials
    if mode == "candidates":
        cands, codes = CANDIDATES, [("it", ADDR["it"])]
    elif mode == "quick":
        cands, codes = [(4, "M")], [("it", ADDR["it"])]
    else:
        lvl = cfg["qr"]["level"]
        ver = matrix(ADDR["it"], lvl, None)[1]
        cands, codes = [(ver, lvl)], list(ADDR.items())
    with Pool() as pool:
        res = run(cands, codes, trials, pool)
    md = tables_md(res, cands, [c for c, _ in codes], mode != "candidates")
    (HERE / f"results_{mode}.json").write_text(json.dumps(res, sort_keys=True, indent=0))
    (HERE / f"tables_{mode}.md").write_text(md)
    print(md)


if __name__ == "__main__":
    main()
