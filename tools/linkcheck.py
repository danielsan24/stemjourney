#!/usr/bin/env python3
"""Check every relative link and image in every Markdown and HTML file of the repository.

  linkcheck.py                  relative links, images and #anchors; no network; exit 1 on a broken one
  linkcheck.py --mentions       also list repository paths named in `code spans` that do not exist (information only)
  linkcheck.py --external       also fetch http(s) links (HEAD, then GET), 10 s timeout; needs a network
  linkcheck.py --allow FILE     allow-list (default tools/linkcheck_allow.txt)
  linkcheck.py --root DIR       repository root (default: the folder above tools/)
  linkcheck.py --show-allowed   print the findings the allow-list covered

Allow-list: one rule per line, `file-glob | target-glob | reason` (glob = fnmatch on the path relative to the root;
`*` matches everything, including `/`). The reason is required. Blank lines and lines starting with # are ignored.
A rule that matches nothing is reported as unused (a warning, not a failure).

Story templates (content/<id>/illustrations/story_*.md) are copied to content/<id>/story.md: their links are also tried
from that folder.

Not checked: mailto:, tel:, javascript:, data:, links inside code fences and `code spans`, root-relative links in HTML
(they depend on where a site is served). Root-relative links in Markdown (`/docs/x.md`) are read from the repository root.
"""
import argparse
import fnmatch
import html
import os
import re
import sys
import urllib.parse
import urllib.request

SKIP_DIRS = {".git", ".venv", "venv", "dist", "scratch", "node_modules", "__pycache__", ".cache"}
MD_EXT = {".md", ".markdown"}
HTML_EXT = {".html", ".htm"}
SKIP_SCHEMES = ("mailto:", "tel:", "javascript:", "data:", "sms:")

INLINE = re.compile(r"(!?)\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*(<[^>]*>|[^()\s]*(?:\([^()\s]*\)[^()\s]*)*)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)")
REFDEF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)", re.M)
HTML_ATTR = re.compile(r"""\b(?:href|src|poster|data-src)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
HTML_ID = re.compile(r"""\b(?:id|name)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
CODE_SPAN = re.compile(r"`+[^`\n]+`+")
MENTION = re.compile(r"`((?:[A-Za-z0-9_.+-]+/)+[A-Za-z0-9_.+-]*\.[A-Za-z0-9]{1,5})`")
PATH_ROOTS = ("content", "experiments", "tools", "design", "judges", "locales", "templates", "print", "docs", "examples",
              "map", "release", "research", "traces", "skills", "site", "scripts", ".github")


def walk(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        for f in sorted(files):
            ext = os.path.splitext(f)[1].lower()
            if ext in MD_EXT | HTML_EXT:
                yield os.path.join(d, f), ext


def strip_code(text):
    """Markdown text with fenced blocks and code spans blanked out (line count kept)."""
    out, fence = [], None
    for line in text.split("\n"):
        m = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = None
            out.append("")
            continue
        if m:
            fence = m.group(1)
            out.append("")
            continue
        out.append(CODE_SPAN.sub(lambda x: " " * len(x.group(0)), line))
    return "\n".join(out)


def slug(h):
    h = re.sub(r"<[^>]+>", "", h)
    h = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", h)
    h = re.sub(r"[*_`~]", lambda m: "_" if m.group(0) == "_" else "", h)
    h = html.unescape(h).strip().lower()
    h = re.sub(r"[^\w\- ]", "", h, flags=re.U)
    return h.replace(" ", "-")


_anchor_cache = {}


def anchors(path):
    if path in _anchor_cache:
        return _anchor_cache[path]
    a = set()
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        text = ""
    if os.path.splitext(path)[1].lower() in MD_EXT:
        seen = {}
        for line in strip_code(text).split("\n"):
            m = re.match(r"^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
            if m:
                s = slug(m.group(1))
                n = seen.get(s, 0)
                seen[s] = n + 1
                a.add(s if n == 0 else f"{s}-{n}")
        for m in HTML_ID.finditer(text):
            a.add(m.group(1) or m.group(2))
    else:
        for m in HTML_ID.finditer(text):
            a.add(m.group(1) or m.group(2))
    _anchor_cache[path] = a
    return a


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def extract(path, ext):
    """[(line, kind, target)] for the links and images of one file."""
    text = open(path, encoding="utf-8", errors="replace").read()
    found = []
    if ext in MD_EXT:
        body = strip_code(text)
        for m in INLINE.finditer(body):
            t = m.group(2).strip()
            if t.startswith("<") and t.endswith(">"):
                t = t[1:-1]
            found.append((line_of(body, m.start()), "image" if m.group(1) else "link", t))
        for m in REFDEF.finditer(body):
            t = m.group(1).strip("<>")
            found.append((line_of(body, m.start()), "link", t))
        for m in HTML_ATTR.finditer(body):      # raw HTML inside Markdown
            found.append((line_of(body, m.start()), "html", html.unescape(m.group(1) or m.group(2) or "")))
    else:
        text2 = re.sub(r"(?is)<!--.*?-->", lambda x: re.sub(r"[^\n]", " ", x.group(0)), text)
        text2 = re.sub(r"(?is)<(script|style)\b.*?</\1>", lambda x: re.sub(r"[^\n]", " ", x.group(0)), text2)
        for m in HTML_ATTR.finditer(text2):
            found.append((line_of(text2, m.start()), "html", html.unescape(m.group(1) or m.group(2) or "")))
    return found


def load_allow(path):
    rules = []
    if not os.path.exists(path):
        return rules
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = [p.strip() for p in s.split("|", 2)]
        if len(parts) != 3 or not parts[2]:
            sys.exit(f"{path}:{n}: a rule is `file-glob | target-glob | reason`, and the reason is required")
        rules.append({"file": parts[0], "target": parts[1], "reason": parts[2], "used": 0, "line": n})
    return rules


def allowed(rules, rel, target):
    for r in rules:
        if fnmatch.fnmatchcase(rel, r["file"]) and fnmatch.fnmatchcase(target, r["target"]):
            r["used"] += 1
            return r
    return None


def check_target(root, path, ext, target):
    """None when fine, else a short reason."""
    t = target.strip()
    if not t or t.lower().startswith(SKIP_SCHEMES):
        return None
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", t) or t.startswith("//"):
        return None                                   # http(s): only with --external
    base, _, frag = t.partition("#")
    base = base.partition("?")[0]
    frag = urllib.parse.unquote(frag)
    if base == "":
        dest = path
    elif base.startswith("/"):
        if ext in HTML_EXT:
            return None
        dest = os.path.join(root, urllib.parse.unquote(base).lstrip("/"))
    else:
        dest = os.path.normpath(os.path.join(os.path.dirname(path), urllib.parse.unquote(base)))
    if not os.path.exists(dest) and base and re.search(r"(^|/)content/[^/]+/illustrations/story_[a-z_]+\.md$", path.replace(os.sep, "/")):
        # a story template in illustrations/ is copied to content/<id>/story.md: its links are read from that folder
        alt = os.path.normpath(os.path.join(os.path.dirname(os.path.dirname(path)), urllib.parse.unquote(base)))
        if os.path.exists(alt):
            dest = alt
    if not os.path.exists(dest):
        return "missing file" if base else "missing"
    if frag and os.path.isfile(dest) and os.path.splitext(dest)[1].lower() in MD_EXT | HTML_EXT:
        if frag.lower() not in {a.lower() for a in anchors(dest)} and not re.fullmatch(r"L\d+(C\d+)?(-L\d+(C\d+)?)?", frag):
            return f"no anchor #{frag}"
    return None


def fetch(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": "stemjourney-linkcheck"})
            with urllib.request.urlopen(req, timeout=10) as r:
                return None if r.status < 400 else f"HTTP {r.status}"
        except urllib.error.HTTPError as e:
            if method == "GET" or e.code not in (403, 405, 501):
                return f"HTTP {e.code}"
        except Exception as e:
            if method == "GET":
                return type(e).__name__
    return None


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=here)
    ap.add_argument("--allow", default=None)
    ap.add_argument("--external", action="store_true")
    ap.add_argument("--mentions", action="store_true")
    ap.add_argument("--show-allowed", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    rules = load_allow(a.allow or os.path.join(root, "tools", "linkcheck_allow.txt"))
    broken, ok_allowed, n_links, n_files, mentions = [], [], 0, 0, []
    ext_seen = {}
    for path, ext in walk(root):
        rel = os.path.relpath(path, root)
        n_files += 1
        for line, kind, target in extract(path, ext):
            n_links += 1
            why = check_target(root, path, ext, target)
            if why is None and a.external and re.match(r"^https?://", target):
                if target not in ext_seen:
                    ext_seen[target] = fetch(target.partition("#")[0])
                why = ext_seen[target]
            if why:
                (ok_allowed if allowed(rules, rel, target) else broken).append((rel, line, kind, target, why))
        if a.mentions and ext in MD_EXT:
            body = open(path, encoding="utf-8", errors="replace").read()
            for m in MENTION.finditer(body):
                p = m.group(1)
                if p.split("/")[0] not in PATH_ROOTS or any(c in p for c in "*<>{}"):
                    continue
                if not (os.path.exists(os.path.join(root, p)) or os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), p)))):
                    if not allowed(rules, rel, p):
                        mentions.append((rel, line_of(body, m.start()), "mention", p, "left out or not found"))
    for rel, line, kind, target, why in broken:
        print(f"BROKEN {rel}:{line}: {kind} {target} ({why})")
    if a.show_allowed:
        for rel, line, kind, target, why in ok_allowed:
            print(f"allowed {rel}:{line}: {kind} {target} ({why})")
    for rel, line, kind, target, why in mentions:
        print(f"mention {rel}:{line}: {target}")
    for r in rules:
        if not r["used"] and a.mentions:     # rules for mentions can only be judged when mentions are scanned
            print(f"WARN unused allow rule (line {r['line']}): {r['file']} | {r['target']}")
    print(f"linkcheck: {n_files} files, {n_links} links, {len(broken)} broken, {len(ok_allowed)} allowed"
          + (f", {len(mentions)} unlisted mentions" if a.mentions else ""))
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
