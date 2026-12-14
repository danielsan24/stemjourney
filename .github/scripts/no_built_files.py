#!/usr/bin/env python3
"""Fail when a pull request adds a built or binary file, judged by its content as well as its name.

  no_built_files.py <base ref>        e.g. origin/main; compares the merge base with HEAD (committed files)

BUILT FILE (fails):
  - anything under dist/ or a cad/out/ folder;
  - a PDF (content starts with %PDF, whatever the name) outside site/qr/;
  - a zip container (PK..: .zip, .3mf, .docx, ...), an STL (ASCII "solid" with "facet", or binary: 84 + 50 n bytes),
    a STEP file (ISO-10303-21), an AMF or 3MF XML, a PLY, an OBJ mesh (.obj, or "v x y z" and "f a b c" lines),
    or a file named .stl .3mf .obj .step .stp .amf .ply .glb .gltf .fbx;
  - a font (TrueType 00 01 00 00, OpenType OTTO, true, ttcf, WOFF wOFF, WOFF2 wOF2, or named .ttf .otf .woff .woff2 .ttc);
  - an image (PNG, JPEG, GIF, WebP, TIFF, BMP) over 1 MB, or any file over 5 MB.
NOTICE (fails): an added font or raster image needs a NOTICE.md change in the same pull request (its source and
licence), whatever its size.
Paths that existed in the base are judged only when the pull request changes them; site/qr/ holds the generated QR
PDFs and PNGs (tools/qr/check_qr.py checks them). Standard library only; runs with python -I.
"""
import subprocess
import sys

LIMIT = 5 * 1000 * 1000
IMAGE_LIMIT = 1 * 1000 * 1000
QR_DIR = "site/qr/"
MESH_EXT = (".stl", ".3mf", ".obj", ".step", ".stp", ".amf", ".ply", ".glb", ".gltf", ".fbx")
FONT_EXT = (".ttf", ".otf", ".woff", ".woff2", ".ttc")
FONT_MAGIC = (b"\x00\x01\x00\x00", b"OTTO", b"true", b"ttcf", b"wOFF", b"wOF2")
IMAGE_MAGIC = ((b"\x89PNG", "PNG"), (b"\xff\xd8\xff", "JPEG"), (b"GIF8", "GIF"), (b"II*\x00", "TIFF"),
               (b"MM\x00*", "TIFF"), (b"BM", "BMP"))


def git(*a):
    return subprocess.run(["git", *a], check=True, capture_output=True).stdout


def kind(path, data):
    """-> (problem kind, text) or None"""
    low = path.lower()
    head = data[:16]
    if data.startswith(b"%PDF"):
        return ("BUILT", "a PDF (built booklets are release assets)") if not path.startswith(QR_DIR) else None
    if head.startswith(b"PK\x03\x04") or low.endswith((".zip", ".3mf")):
        return "BUILT", "a zip container (a print pack, a 3MF or an archive)"
    if low.endswith(MESH_EXT):
        return "BUILT", "a mesh or CAD export (meshes are built by make cad)"
    if data.startswith(b"ISO-10303-21"):
        return "BUILT", "a STEP file"
    text = data[:4096].decode("latin-1").lower()
    if data.startswith(b"ply\n") or data.startswith(b"ply\r\n") or "<amf" in text[:300]:
        return "BUILT", "a PLY or AMF mesh"
    if text.lstrip().startswith("solid") and "facet normal" in text:
        return "BUILT", "an ASCII STL mesh"
    if len(data) >= 84 and len(data) == 84 + 50 * int.from_bytes(data[80:84], "little") and not text.isprintable():
        return "BUILT", "a binary STL mesh"
    lines = data[:65536].decode("latin-1").splitlines()
    if sum(ln.startswith("v ") for ln in lines) >= 3 and sum(ln.startswith("f ") for ln in lines) >= 1:
        return "BUILT", "an OBJ mesh"
    if low.endswith(FONT_EXT) or (head[:4] in FONT_MAGIC and b"\x00" in data[:64]):
        return "FONT", "a font file"
    for magic, name in IMAGE_MAGIC:
        if data.startswith(magic):
            return "IMAGE", f"a {name} image"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return "IMAGE", "a WebP image"
    return None


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    mb = git("merge-base", argv[0], "HEAD").decode().strip()
    names = [x for x in git("diff", "--name-status", "--no-renames", "-z", mb, "HEAD").decode().split("\0") if x]
    changes = list(zip(names[0::2], names[1::2]))
    notice_changed = any(p == "NOTICE.md" for _, p in changes)
    bad = []
    for st, p in changes:
        if st == "D":
            continue
        if p.startswith("dist/") or "/cad/out/" in f"/{p}":
            bad.append(f"BUILT FILE  {p}: built files go to dist/ or cad/out/, never into the repository")
            continue
        data = git("cat-file", "blob", f"HEAD:{p}")
        k = kind(p, data)
        size = len(data)
        if k and k[0] == "BUILT":
            bad.append(f"BUILT FILE  {p}: {k[1]}")
        elif k and k[0] in ("FONT", "IMAGE"):
            if k[0] == "IMAGE" and size > IMAGE_LIMIT and not p.startswith(QR_DIR):
                bad.append(f"BUILT FILE  {p}: {k[1]} of {size / 1e6:.1f} MB, over the 1 MB image limit")
            if st == "A" and not p.startswith(QR_DIR) and not notice_changed:
                bad.append(f"NOTICE      {p}: {k[1]} added without a NOTICE.md change (state its source and licence)")
        if size > LIMIT:
            bad.append(f"BUILT FILE  {p}: {size / 1e6:.1f} MB, over the 5 MB limit")
    for b in bad:
        print(b)
    print(f"no-built-files: {'FAIL' if bad else 'PASS'} ({len(changes)} changed path(s), {len(bad)} problem(s))")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
