"""An id for the SVG a generator writes at path <out>, the same in every checkout.

The comic and panel generators need an id that is unique per file (a booklet inlines many SVGs into one page). It used to
be a hash of the absolute path, so a regenerated file got new ids in any other folder. Now:
  1. the file already exists with an id of this kind (the committed one): keep it, so regenerating changes nothing;
  2. otherwise a hash of the path relative to the repository root (the same in every checkout).
"""
import hashlib
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def stable_id(prefix, out, n):
    """prefix + up to n hex digits: the one already in file <out> (id="<prefix>…"), else n digits of a hash of its path under the repository"""
    d, base = os.path.split(out)
    # a generator may draw into a hidden helper file (.whoswho-base.svg) and assemble the real file (whoswho.svg) from it
    for path in (out, os.path.join(d, base.lstrip(".").replace("-base", ""))):
        try:
            m = re.search(r'id="(%s[0-9a-f]{1,%d})["-]' % (re.escape(prefix), n), open(path, encoding="utf-8").read())
        except OSError:
            continue
        if m:
            return m.group(1)
    p = os.path.abspath(out)
    rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
    return prefix + hashlib.sha1((p if rel.startswith("..") else rel).encode()).hexdigest()[:n]
