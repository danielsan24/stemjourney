#!/usr/bin/env python3
"""Stage 1's own check: is experiments/<id>/contract.json consistent, before any PDF exists?

  contract_check.py MC+2                  the contract against itself, the ids and the reused parts
  contract_check.py MC+2 draft.md         also against a draft booklet (one `+++ page ...` line per page, as in story.md)
  contract_check.py MC+2 draft.md --pages 2,3,7,8,9,10      the draft holds only these pages, in this order

For stage 1 drafts only: once the booklet is built, tools/precheck.py is the authority (it reads the PDF, figures and
exceptions this tool does not know). At stage 1 all of precheck's FAILs are files of later stages. (Written by the
contributor test of 2026-12-22, MC+2.)
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import booklet_format as BF  # noqa: E402  (which pages are the Grown-up check: 2-3, or 2 on a card)
import ids as IDS  # noqa: E402


def clean(t):
    return re.sub(r"\s+", " ", re.sub(r"<style>.*?</style>|<[^>]+>|\[\[.*?\]\]|\*|`", "", t, flags=re.S))


def check(i, draft=None, numbers=None):
    bad = []
    K = json.load(open(os.path.join(ROOT, "experiments", i, "contract.json"), encoding="utf-8"))
    if IDS.is_optional(i):
        if K.get("station") is not None:
            bad.append(f"station is {K['station']}: an Optional episode has none (null)")
    elif K.get("station") != IDS.station_no(i):
        bad.append(f"station is {K.get('station')}, tools/ids.py says {IDS.station_no(i)}")
    if len((K.get("explorers_question") or "").split()) > 15:
        bad.append("the Explorer's Question has more than 15 words")
    ans = K.get("answer") or {}
    tokens = (ans.get("tokens") or []) + (ans.get("mechanism_tokens") or [])
    front = [("title", K.get("title") or ""), ("question", K.get("explorers_question") or "")]
    front += [(f"part {p.get('name')}", p.get("name") or "") for p in K.get("parts") or []]
    for t in tokens:
        bad += [f"answer leak: {n} matches {t!r}" for n, x in front if re.search(t, x)]
    for p in K.get("parts") or []:
        src = p.get("reused_from")
        if src:
            f = os.path.join(ROOT, "experiments", src, "cad", "check_mesh.json")
            have = {os.path.splitext(os.path.basename(x["file"]))[0] for x in json.load(open(f, encoding="utf-8"))["parts"]} if os.path.exists(f) else set()
            if p.get("id") not in have:
                bad.append(f"part {p.get('id')} is not among {src}'s parts: {', '.join(sorted(have)) or 'none'}")
    own = " ".join([g.get("guess") or "" for g in K.get("guesses") or []] + [(K.get("recall") or {}).get("sentence") or ""]
                   + [s.get("text") or "" for s in K.get("science_statements") or [] if isinstance(s, dict)])
    pages, AP = {}, BF.pages(i, "adult")
    LAB = BF.label(i, "adult")
    if draft:
        if numbers and len(numbers) != len(re.findall(r"^\+\+\+\s*page\b", open(draft, encoding="utf-8").read(), flags=re.M)):
            sys.exit(f"--pages names {len(numbers)} pages, {draft} has another number of `+++ page` lines")
        chunks = re.split(r"^\+\+\+\s*page\b([^\n]*)\n", open(draft, encoding="utf-8").read(), flags=re.M)[1:]
        for k in range(0, len(chunks), 2):
            pages[numbers[k // 2] if numbers else k // 2 + 1] = clean(chunks[k + 1])
        adult = " ".join(t for n, t in pages.items() if n in AP)
        steps = " ".join(t for n, t in pages.items() if n not in AP)
        for r in K.get("required_lines") or []:
            want = r["page"] if isinstance(r.get("page"), list) else [r.get("page")]
            texts = [adult if n in AP else pages[n] for n in want if n in pages]
            if len(texts) == len(want) and not any(re.search(r["regex"], t) for t in texts):
                bad.append(f"required line {r.get('id')!r} is not on page {'/'.join(map(str, want))}")
        bad += [f"adult prep {r.get('id')!r} is not on {LAB}" for r in K.get("adult_prep") or [] if not re.search(r["regex"], adult)]
        bad += [f"no help line for {r.get('id') or r.get('name')!r}" for r in (K.get("failure_rows") or []) + (K.get("variants") or [])
                if r.get("fix_regex") and not re.search(r["fix_regex"], steps + " " + adult)]
        bad += [f"part {p.get('name')!r} is not named on {'page 1' if BF.is_card(i) else LAB}" for p in K.get("parts") or []
                if p.get("name") and p["name"] not in (pages.get(1, "") if BF.is_card(i) else adult)]
        before = {n: t for n, t in pages.items() if n not in AP}
        res = ans.get("reveal_page")
        bad += [f"answer leak on page {n}: {re.search(t, x).group(0)!r}" for t in tokens for n, x in before.items()
                if (not isinstance(res, int) or n < res) and re.search(t, x)]
        own += " " + adult + " " + steps
    for term, banned in (K.get("glossary") or {}).items():
        bad += [f"glossary: '{b}' is used for '{term}'" for b in banned if re.search(r"\b" + re.escape(b) + r"\b", own, re.I)]
    return bad


def main():
    a, numbers = sys.argv[1:], None
    if "--pages" in a:
        k = a.index("--pages")
        numbers = [int(x) for x in a[k + 1].split(",")]
        del a[k:k + 2]
    a = [x for x in a if not x.startswith("-")]
    if not a:
        print(__doc__)
        return 0
    why = IDS.explain(a[0])
    if why:
        sys.exit(why)
    bad = check(*a[:2], *([numbers] if len(a) > 1 else []))
    for b in bad:
        print("FAIL", b)
    print(f"contract {a[0]}: {len(bad)} problem(s)" + ("" if len(a) > 1 else " (no draft pages given)"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
