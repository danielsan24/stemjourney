#!/usr/bin/env python3
"""Writes content/OP-2/story.md from story_src.md: every {{oracle:key}} from experiments/OP-2/cad/oracle.json and the
print estimate from oracle printed_h_estimate / printed_g_estimate (rounded as the facts strip says "about").
Nothing is typed twice. Run tools/reading_check.py OP-2 after it (it rewrites the reading_check: front matter)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
O = json.load(open(os.path.join(ROOT, "experiments", "OP-2", "cad", "oracle.json")))
src = open(os.path.join(HERE, "story_src.md"), encoding="utf-8").read()
fmt = lambda v: (f"{v:g}" if isinstance(v, (int, float)) else str(v))
out = re.sub(r"\{\{oracle:([\w]+)\}\}", lambda m: fmt(O[m.group(1)]), src)
out = out.replace("{{print_h}}", f"{O['printed_h_estimate']:.1f}").replace("{{print_g}}", f"{round(O['printed_g_estimate']):d}")
left = re.findall(r"\{\{[^}]*\}\}", out)
if left:
    sys.exit("unfilled: " + ", ".join(left))
dst = os.path.join(ROOT, "content", "OP-2", "story.md")
old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
m = re.search(r"^reading_check:.*?(?=^\w[\w_]*:|^---)", old, flags=re.S | re.M)
if m:   # keep the last generated reading_check block until reading_check.py rewrites it
    out = out.replace("\n---\n", "\n" + m.group(0).rstrip("\n") + "\n---\n", 1) if "reading_check:" not in out else out
open(dst, "w", encoding="utf-8").write(out)
print("wrote", os.path.relpath(dst, ROOT))
