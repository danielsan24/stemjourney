#!/usr/bin/env python3
"""Writes content/AC-3/story.md from story_src.md: every number from experiments/AC-3/cad/oracle.json (nothing typed twice).

  {{oracle:key}}   the oracle value as it is (int-like floats without .0)
  {{r:key}}        the oracle value rounded to a whole number ("about" numbers: ten1 7.14 -> 7)
  {{eye_low}} / {{eye_high}}   the eye height above the table when reading gauge line 6 / line 1, in whole cm:
                   oracle 'gauge_eye' (stage 2A) when present, else beam_h_mm - L6 and beam_h_mm - L1
  {{len_ratio}}    oracle len_ratio to one decimal; {{swings_list}} the six counts of swings_10s, rounded

  --skeleton OUT   also write a skeleton copy (missing pictures -> [[box WxH]] from their <!-- box WxH --> comment)
Run tools/reading_check.py AC-3 after it (it rewrites the reading_check: front matter)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
O = json.load(open(os.path.join(ROOT, "experiments", "AC-3", "cad", "oracle.json")))
src = open(os.path.join(HERE, "story_src.md"), encoding="utf-8").read()


def fmt(v):
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return f"{v:g}" if isinstance(v, (int, float)) else str(v)


def eye(which):
    g = O.get("gauge_eye")
    if isinstance(g, dict):
        for k in ((f"{which}_cm", which, f"eye_{which}_cm") ):
            if k in g:
                return fmt(round(float(g[k])))
        if which + "_mm" in g:
            return fmt(round(float(g[which + "_mm"]) / 10))
    for k in (f"gauge_eye_{which}_cm", f"gauge_eye_{which}"):
        if k in O:
            v = float(O[k])
            return fmt(round(v / 10) if v > 20 else round(v))
    L = O["L6"] if which == "low" else O["L1"]
    print(f"NOTE: oracle has no gauge_eye yet; {{{{eye_{which}}}}} from beam_h_mm - L = {(O['beam_h_mm'] - L) / 10:.1f} cm")
    return fmt(round((O["beam_h_mm"] - L) / 10))


out = re.sub(r"\{\{oracle:(\w+)\}\}", lambda m: fmt(O[m.group(1)]), src)
out = re.sub(r"\{\{r:(\w+)\}\}", lambda m: fmt(int(round(float(O[m.group(1)])))), out)
out = out.replace("{{eye_low}}", eye("low")).replace("{{eye_high}}", eye("high"))
PARTS = json.load(open(os.path.join(ROOT, "experiments", "AC-3", "cad", "parts.json")))
out = out.replace("{{parts_list}}", "<br>".join(f"{p['name']} ×{p['qty']}" for p in PARTS))
out = out.replace("{{len_ratio}}", f"{O['len_ratio']:.1f}")
sw = [str(int(round(v))) for v in O["swings_10s"].values()]
out = out.replace("{{swings_list}}", ", ".join(sw[:-1]) + " and " + sw[-1])
left = re.findall(r"\{\{[^}]*\}\}", out)
if left:
    sys.exit("unfilled: " + ", ".join(left))

dst = os.path.join(ROOT, "content", "AC-3", "story.md")
if "--skeleton" in sys.argv:
    skel = sys.argv[sys.argv.index("--skeleton") + 1]

    def box(m):
        path, size = m.group(1), m.group(3)
        if os.path.exists(os.path.join(ROOT, "content", "AC-3", path)):
            return os.path.relpath(os.path.join(ROOT, "content", "AC-3", path), os.path.dirname(os.path.abspath(skel))).join(
                ("![](", ")" + (m.group(2) or "")))
        return f"[[box {size}{' | comic' if (m.group(2) or '') == '{.comic}' else ''}]]"
    s = re.sub(r"!\[\]\(([^)]+)\)(\{[^}]*\})? <!-- box ([\d.]+x[\d.]+) -->", box, out)
    # a box inside an inline grid cell needs its own line
    s = re.sub(r'(<div markdown="1">)(\[\[box [^\]]+\]\])', r"\1\n\n\2\n\n", s)
    open(skel, "w", encoding="utf-8").write(s)
    print("wrote", skel)
else:
    old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
    m = re.search(r"^reading_check:.*?(?=^\w[\w_]*:|^---)", old, flags=re.S | re.M)
    if m and "reading_check:" not in out:
        out = out.replace("\n---\n", "\n" + m.group(0).rstrip("\n") + "\n---\n", 1)
    out = re.sub(r" <!-- box [\d.]+x[\d.]+ -->", "", out)
    open(dst, "w", encoding="utf-8").write(out)
    print("wrote", os.path.relpath(dst, ROOT))
