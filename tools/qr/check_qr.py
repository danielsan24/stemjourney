#!/usr/bin/env python3
"""Check the committed QR files against the single list. No network. Exit 1 on the first broken rule (all are reported).

    python tools/qr/check_qr.py [--root DIR]

Rules: every code file decodes (ZXing-C++ and OpenCV) to exactly its listed address; smallest version for the level;
black #000 on white #fff only; quiet zone >= 4 modules inside the image; SVG crispEdges; PNG 1-bit/grey, integer pixels per
module, no colour profile; PDFs vector with no embedded font; card is A6 and shows the address in clear text; redirect pages
follow the rules; the committed files equal what make_qr.py generates now; no stray files.

Origin rule (checked first, needs only PyYAML; --origin-only stops after it): base_url in site-src/qr_addresses.yaml
equals the site origin derived from `repo` in the protected file .github/protected.yaml
(https://<owner>.github.io/<name>/), `repo` in site-src/site.yaml equals it too, and every redirect target is a
relative folder of the site ("it/", letters, digits and "-" only) that exists as site/<target>index.html.
"""
import os
import sys

# Isolation (tools/gate.py): nothing of the checked tree may stand in for a module imported here.
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [p for p in sys.path if p not in ("", ".") and os.path.abspath(p) not in (_HERE, os.getcwd())]

import argparse  # noqa: E402
import importlib.util  # noqa: E402
import io  # noqa: E402
import re  # noqa: E402
from pathlib import Path  # noqa: E402

import yaml  # noqa: E402

cv2 = np = pdfium = segno = zxingcpp = Image = make_qr = None


def load_heavy():
    """the decoders and the generator, imported only when the codes themselves are checked"""
    global cv2, np, pdfium, segno, zxingcpp, Image, make_qr
    import cv2 as _cv2
    import numpy as _np
    import pypdfium2 as _pdfium
    import segno as _segno
    import zxingcpp as _zx
    from PIL import Image as _Image
    cv2, np, pdfium, segno, zxingcpp, Image = _cv2, _np, _pdfium, _segno, _zx, _Image
    spec = importlib.util.spec_from_file_location("stemjourney_make_qr", os.path.join(_HERE, "make_qr.py"))
    make_qr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(make_qr)

errors = []


def fail(msg):
    errors.append(msg)
    print("FAIL", msg)


def decode(img, address, label, need_cv=True):
    """img: uint8 grey. Both decoders must return exactly the address."""
    r = zxingcpp.read_barcodes(img, formats=zxingcpp.BarcodeFormat.QRCode)
    if not any(b.text == address for b in r):
        fail(f"{label}: ZXing-C++ did not decode to {address} (got {[b.text for b in r]})")
    if need_cv:
        try:
            t, _, _ = cv2.QRCodeDetector().detectAndDecode(img)
        except cv2.error:
            t = ""
        if t != address:
            fail(f"{label}: OpenCV did not decode to {address} (got {t!r})")


def border_ok(m, label, q=None):
    q = make_qr.QUIET if q is None else q
    n = m.shape[0]
    if m[:q].any() or m[-q:].any() or m[:, :q].any() or m[:, -q:].any():
        fail(f"{label}: quiet zone smaller than {q} modules")
    if not m[q:-q, q:-q].any():
        fail(f"{label}: empty code")


def check_svg(path, address, exp_n, exp_mat):
    t = path.read_text(encoding="ascii")
    if 'shape-rendering="crispEdges"' not in t:
        fail(f"{path.name}: no shape-rendering=crispEdges")
    cols = set(re.findall(r'#[0-9a-fA-F]{3,8}\b', t))
    if cols != {"#000000", "#ffffff"}:
        fail(f"{path.name}: colours are {sorted(cols)}, expected only #000000 and #ffffff")
    if re.search(r'<(image|script|linearGradient|radialGradient|filter|text)\b|rx=|stroke', t):
        fail(f"{path.name}: styled or non-geometric element")
    mv = re.search(r'viewBox="0 0 (\d+) (\d+)"', t)
    if not mv or int(mv.group(1)) != exp_n or mv.group(1) != mv.group(2):
        fail(f"{path.name}: viewBox is not {exp_n}x{exp_n}")
        return
    n = int(mv.group(1))
    m = np.zeros((n, n), np.uint8)
    d = re.search(r'<path fill="#000000" d="([^"]*)"', t).group(1)
    for x, y, w in re.findall(r"M(\d+) (\d+)h(\d+)v1h-\d+z", d):
        m[int(y), int(x):int(x) + int(w)] = 1
    if not np.array_equal(m, exp_mat):
        fail(f"{path.name}: drawn modules differ from the code of the address")
    border_ok(m, path.name)
    img = np.kron(1 - m, np.ones((10, 10), np.uint8)) * 255
    decode(img.astype(np.uint8), address, path.name)


def check_png(path, address, exp_n):
    im = Image.open(path)
    if im.mode not in ("1", "L"):
        fail(f"{path.name}: mode {im.mode}, expected 1-bit or grey")
    if any(k in im.info for k in ("icc_profile", "gamma", "srgb", "chromaticity")):
        fail(f"{path.name}: colour profile or gamma chunk present")
    a = np.array(im.convert("L"))
    if set(np.unique(a)) - {0, 255}:
        fail(f"{path.name}: grey levels other than 0 and 255")
    h, w = a.shape
    if h != w or h % exp_n:
        fail(f"{path.name}: {w}x{h} is not an integer multiple of {exp_n} modules")
        return
    s = h // exp_n
    if s % 3 or h < make_qr.PNG_MIN_PX:
        fail(f"{path.name}: {s} px per module (need a multiple of 3 and at least {make_qr.PNG_MIN_PX} px in all)")
    blocks = a.reshape(exp_n, s, exp_n, s)
    if not (blocks == blocks[:, :1, :, :1]).all():
        fail(f"{path.name}: modules are not uniform squares")
    m = (blocks[:, 0, :, 0] == 0).astype(np.uint8)
    border_ok(m, path.name)
    decode(a, address, path.name)


def render_pdf(path, scale):
    doc = pdfium.PdfDocument(str(path))
    if len(doc) != 1:
        fail(f"{path.name}: {len(doc)} pages, expected 1")
    page = doc[0]
    img = np.array(page.render(scale=scale, grayscale=True).to_pil().convert("L"))
    return doc, page, img


def check_pdf_common(path):
    raw = path.read_bytes()
    if b"/FontFile" in raw:
        fail(f"{path.name}: a font is embedded")
    for bf in re.findall(rb"/BaseFont\s*/(\S+)", raw):
        if not bf.startswith(b"Helvetica"):
            fail(f"{path.name}: font {bf!r} is not a PDF standard font")
    if b"/Subtype /Image" in raw or b"/Subtype/Image" in raw:
        fail(f"{path.name}: contains a raster image, expected vector only")
    for dt in re.findall(rb"/(?:Creation|Mod)Date\s*\(([^)]*)\)", raw):
        if dt != b"D:20000101000000+00'00'":      # reportlab invariant mode writes this fixed placeholder
            fail(f"{path.name}: contains a real date {dt!r}")


def check_pdf_code(path, address, exp_n):
    check_pdf_common(path)
    doc, page, _ = render_pdf(path, 1)
    w, h = page.get_size()
    exp = exp_n * make_qr.CODE_PDF_MODULE_MM * make_qr.MM
    if abs(w - exp) > 0.1 or abs(h - exp) > 0.1:
        fail(f"{path.name}: page {w:.2f}x{h:.2f} pt, expected {exp:.2f} (quiet zone inside the page)")
    scale = 10 * 25.4 / 72                         # 10 px per mm
    _, _, img = render_pdf(path, scale)
    n = exp_n
    cell = img.shape[0] / n
    mm = np.zeros((n, n), np.uint8)
    for y in range(n):
        for x in range(n):
            mm[y, x] = img[int((y + .5) * cell), int((x + .5) * cell)] < 128
    border_ok(mm, path.name)
    if set(np.unique(img[img < 255])) and img.min() != 0:
        fail(f"{path.name}: darkest rendered grey is {img.min()}, expected pure black")
    decode(img, address, path.name)


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def check_card(path, item, exp_n):
    check_pdf_common(path)
    doc, page, img = render_pdf(path, 4)
    w, h = page.get_size()
    if abs(w - make_qr.CARD_W_MM * make_qr.MM) > 0.5 or abs(h - make_qr.CARD_H_MM * make_qr.MM) > 0.5:
        fail(f"{path.name}: page {w:.1f}x{h:.1f} pt is not A6 portrait (297.6 x 419.5)")
    text = norm(page.get_textpage().get_text_range())
    addr = item["address"].split("://", 1)[1]
    if addr not in text:
        fail(f"{path.name}: address in clear text ({addr}) not found")
    if "https://" in text:
        fail(f"{path.name}: the clear-text address must not carry https://")
    if norm(item["card"]) not in text:
        fail(f"{path.name}: the line above the code is missing or changed")
    decode(img, item["address"], path.name)
    # the code must be big: find its bounding box of dark pixels in the middle band and check the width in mm
    r = zxingcpp.read_barcodes(img, formats=zxingcpp.BarcodeFormat.QRCode)
    if r:
        p = r[0].position
        xs = [p.top_left.x, p.top_right.x, p.bottom_left.x, p.bottom_right.x]
        side_mm = (max(xs) - min(xs)) / 4 / 72 * 25.4
        if side_mm < 60:
            fail(f"{path.name}: code only {side_mm:.0f} mm wide on the card")


def check_redirect(path, item):
    b = path.read_bytes()
    t = b.decode("utf-8")
    tgt = "../" + item["target"]
    if len(b) > 600:
        fail(f"{path.name}: {len(b)} bytes, expected a few hundred")
    if f'<meta http-equiv="refresh" content="0; url={tgt}">' not in t:
        fail(f"{path.name}: meta refresh to {tgt} missing")
    if f'<link rel="canonical" href="{tgt}">' not in t:
        fail(f"{path.name}: canonical link missing")
    if '<meta name="robots" content="noindex">' not in t:
        fail(f"{path.name}: noindex missing")
    if f'<a href="{tgt}">{item["link"]}</a>' not in t:
        fail(f"{path.name}: visible link missing")
    if "<script" in t.lower() or re.search(r"https?://", t):
        fail(f"{path.name}: script or absolute URL found (relative target, no tracking)")
    if f'lang="{item["lang"]}"' not in t:
        fail(f"{path.name}: lang attribute missing")


def check_origin(root):
    """the printed addresses stay on the project's site (the origin comes from a protected file)"""
    prot = yaml.safe_load((root / ".github" / "protected.yaml").read_text(encoding="utf-8"))
    owner, name = prot["repo"].split("/")
    origin = f"https://{owner}.github.io/{name}/"
    q = yaml.safe_load((root / "site-src" / "qr_addresses.yaml").read_text(encoding="utf-8"))
    if q.get("base_url") != origin:
        fail(f"base_url {q.get('base_url')!r} is not the site origin {origin} (repo in .github/protected.yaml)")
    sp = root / "site-src" / "site.yaml"
    if sp.is_file() and (yaml.safe_load(sp.read_text(encoding="utf-8")) or {}).get("repo") != prot["repo"]:
        fail(f"site-src/site.yaml repo differs from {prot['repo']} (.github/protected.yaml)")
    for code, c in (q.get("codes") or {}).items():
        t, r = str(c.get("target", "")), str(c.get("redirect", ""))
        if not re.fullmatch(r"[a-z0-9-]+/", t):
            fail(f"{code}: redirect target {t!r} must be a relative site folder like 'it/'")
        elif not (root / "site" / t / "index.html").is_file():
            fail(f"{code}: redirect target site/{t}index.html does not exist")
        if not re.fullmatch(r"q/[a-z0-9-]+", r):
            fail(f"{code}: redirect path {r!r} must be q/<code>")



def _same_pixels(a, b):
    """PNG files are compared by their pixels, not their bytes: the compressed stream that zlib writes differs
    between platforms and library builds (first seen on GitHub's Linux runner), while the image is the same."""
    from PIL import Image
    ia, ib = Image.open(io.BytesIO(a)), Image.open(io.BytesIO(b))
    return ia.mode == ib.mode and ia.size == ib.size and ia.tobytes() == ib.tobytes()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--origin-only", action="store_true")
    a = ap.parse_args()
    root = Path(a.root)
    check_origin(root)
    if a.origin_only:
        print(f"origin check: {'FAIL' if errors else 'PASS'}")
        return 1 if errors else 0
    load_heavy()
    cfg = make_qr.load_config(root)
    level = cfg["qr"]["level"]
    items = cfg["items"]
    if len({i["address"] for i in items}) != len(items):
        fail("duplicate addresses in the list")
    for it in items:
        if not it["address"].startswith(cfg["base_url"]):
            fail(f"{it['code']}: address does not start with base_url")
        c = it["code"]
        m, ver = make_qr.make_matrix(it["address"], level)
        small = segno.make(it["address"], error=level, micro=False, boost_error=False).version
        if ver != small:
            fail(f"{c}: not the smallest version")
        exp_mat = np.array(m, np.uint8)
        n = exp_mat.shape[0]
        d = root / "site" / "qr"
        for f in (d / f"{c}.svg", d / f"{c}.png", d / f"{c}.pdf", d / f"card-{c}.pdf", root / "site" / f"{it['redirect']}.html"):
            if not f.is_file():
                fail(f"missing {f.relative_to(root)}")
        if errors and any("missing" in e for e in errors):
            continue
        check_svg(d / f"{c}.svg", it["address"], n, exp_mat)
        check_png(d / f"{c}.png", it["address"], n)
        check_pdf_code(d / f"{c}.pdf", it["address"], n)
        check_card(d / f"card-{c}.pdf", it, n)
        check_redirect(root / "site" / f"{it['redirect']}.html", it)
        print(f"{c}: v{ver}-{level} {n} modules, address {it['address']}: checked")
    # committed files equal the generator output; no stray files
    gen = make_qr.generate(root)
    for rel, data in gen.items():
        p = root / rel
        if not p.is_file():
            fail(f"missing {rel}")
        elif p.read_bytes() != data and not (str(rel).endswith(".png") and _same_pixels(p.read_bytes(), data)):
            fail(f"{rel} differs from what make_qr.py generates (run it again)")
    have = {str(p.relative_to(root)) for sub in ("site/qr", "site/q") for p in (root / sub).glob("*") if p.is_file()}
    # site/qr/index.html is the family site's QR page (tools/site/build_site.py), not a generated code file
    for extra in sorted(have - set(gen) - {"site/qr/index.html"}):
        fail(f"stray file {extra}")
    if errors:
        print(f"\n{len(errors)} problem(s)")
        return 1
    print("\nall QR checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
