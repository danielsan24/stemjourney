#!/usr/bin/env python3
"""Traces: what each build step cost and why judges failed it, so the next episodes get faster and better.

Written by the orchestrator (never by a builder, fixer or judge), one command per fact:

  trace.py start   <id> <stage> [--locale it-IT] [--agent ID]
  trace.py end     <id> <stage> [--locale it-IT] [--result ok|fail|held] [--note "..."]     minutes come from the start
  trace.py finding <id> --judge D --round 1 --score 3 --cause CAUSE [--caught-by none|precheck|prereview]
                        [--locale it-IT] --note "one sentence: what was wrong"
  trace.py lesson  --cause CAUSE --from "<id> r1 D" --change "file or tool: the rule or check to add"
  trace.py applied <lesson number> --note "what was changed, and the proof that old outputs did not change"
  trace.py retro   --note "which lessons were applied, which were left and why"      one per retrospective
  trace.py report                                   write traces/REPORT.md (also reads every verdict in judges/verdicts/)

A finding's note says what was wrong, in words a brief or a check could be written from. "see K.json", "3 blocking"
or "round-2 blocking fixes" is refused: in FL-3, 22 of 34 findings were filed that way and nothing could be learned
from them. One finding per blocking row that names a different defect, not one per judge.
A retrospective is due after every episode that passes or is held in English (rule of 2026-11-30; before, it was
after the first and the fifth episode, and the second one never ran). The report says when one is due.

Stages: stage1, stage2a, stage2b, stage2c (script review), stage2c-fix, stage3, stage4, judge-rN, fix-rN, l10n-translate, l10n-layout, l10n-revise,
        l10n-judge-rN, l10n-fix-rN, en-US, release.
Causes (pick one; it says where the repair belongs):
  brief-gap       a brief did not say it                -> add a rule to the brief
  tool-gap        a script could have caught it         -> add a check to tools/precheck.py or tools/l10n.py
  contract-gap    the contract did not hold the fact    -> add a field to the contract
  spec-gap        the prepared spec was wrong or thin   -> fix the spec template or the prepare brief
  fix-regression  a fixer broke something that passed   -> fixer brief or a regression check
  judge-conflict  two judges asked for opposite things  -> a tie-break rule in the builder brief, section 1.2
  judge-noise     the judge was wrong or inconsistent   -> the judge's rubric or calibration
  one-off         none of the above

Files: traces/events.jsonl (append-only), traces/LESSONS.md (the backlog of changes), traces/REPORT.md (generated).
A finding with --caught-by none and cause tool-gap is a check that does not exist yet: the report lists those first.
"""
import argparse, collections, datetime, glob, json, os, re, statistics, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.environ.get("TRACE_DIR", os.path.join(ROOT, "traces"))
EV, LES, REP = (os.path.join(DIR, f) for f in ("events.jsonl", "LESSONS.md", "REPORT.md"))
CAUSES = ["brief-gap", "tool-gap", "contract-gap", "spec-gap", "fix-regression", "judge-conflict", "judge-noise", "one-off"]


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)


def events():
    if not os.path.exists(EV):
        return []
    return [json.loads(l) for l in open(EV, encoding="utf-8") if l.strip()]


def add(**e):
    os.makedirs(DIR, exist_ok=True)
    e = {"utc": now().isoformat().replace("+00:00", "Z"), **{k: v for k, v in e.items() if v is not None}}
    with open(EV, "a", encoding="utf-8") as f:
        f.write(json.dumps(e, ensure_ascii=False) + "\n")
    return e


def t(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def lessons():
    if not os.path.exists(LES):
        return []
    return [l for l in open(LES, encoding="utf-8") if re.match(r"\| \d+ \|", l)]


def verdict_scores():
    """Every English verdict on disk: (item, round, judge, score). The ground truth, whatever was traced."""
    out = []
    for p in glob.glob(os.path.join(ROOT, "judges", "verdicts", "*", "round-*", "*.json")):
        try:
            v = json.load(open(p, encoding="utf-8"))
            if v.get("carried_from_round") is None and isinstance(v.get("score"), (int, float)):
                out.append((v.get("item") or p.split(os.sep)[-3], int(v["round"]), v["judge"], v["score"]))
        except (ValueError, KeyError, TypeError):
            pass
    return out


def report():
    ev = events()
    o = ["# Trace report", "", f"Generated {now().isoformat()} by `tools/trace.py report` from `traces/events.jsonl` "
         f"({len(ev)} events) and the verdict files. How to use it: `tools/trace.py --help`.", ""]
    ends = [e for e in ev if e["event"] == "end" and "minutes" in e]
    o += ["## Minutes per stage", "", "| stage | runs | median | longest | failed or held |", "|---|---|---|---|---|"]
    by = collections.defaultdict(list)
    for e in ends:
        by[re.sub(r"-r\d+$", "", e["stage"])].append(e)
    for s, L in sorted(by.items()):
        m = [e["minutes"] for e in L]
        o.append(f"| {s} | {len(L)} | {statistics.median(m):.0f} | {max(m):.0f} | {sum(e.get('result') in ('fail', 'held') for e in L)} |")
    o += ["", "## Per episode (traced)", "", "| id | edition | first start | last end | wall hours | agent minutes | judge rounds | result |", "|---|---|---|---|---|---|---|---|"]
    ep = collections.defaultdict(list)
    for e in ev:
        if e["event"] in ("start", "end"):
            ep[(e["id"], e.get("locale", "en"))].append(e)
    for (i, loc), L in ep.items():
        a, b = t(L[0]["utc"]), t(L[-1]["utc"])
        rounds = {e["stage"] for e in L if re.search(r"judge-r\d+$", e["stage"])}
        last = [e.get("result") for e in L if e["event"] == "end" and e.get("result")]
        o.append(f"| {i} | {loc} | {L[0]['utc']} | {L[-1]['utc']} | {(b - a).total_seconds() / 3600:.1f} | "
                 f"{sum(e.get('minutes', 0) for e in L):.0f} | {len(rounds)} | {last[-1] if last else ''} |")
    f = [e for e in ev if e["event"] == "finding"]
    o += ["", "## Findings by cause", "", "| cause | findings | not caught before the judge | judges |", "|---|---|---|---|"]
    for c in CAUSES:
        L = [e for e in f if e.get("cause") == c]
        if L:
            o.append(f"| {c} | {len(L)} | {sum(e.get('caught_by', 'none') == 'none' for e in L)} | "
                     + ", ".join(f"{j} {n}" for j, n in collections.Counter(e["judge"] for e in L).most_common()) + " |")
    o += ["", "## Checks that do not exist yet (cause tool-gap, not caught before the judge)", ""]
    o += [f"- {e['id']} r{e.get('round')} {e['judge']} ({e.get('locale', 'en')}): {e.get('note', '')}" for e in f
          if e.get("cause") == "tool-gap" and e.get("caught_by", "none") == "none"] or ["- none traced"]
    sc = verdict_scores()
    o += ["", "## Scores under 4 per judge, from the verdict files (English panel, all rounds on disk)", "",
          "| judge | verdicts | under 4 | share | in round 1 |", "|---|---|---|---|---|"]
    for j in sorted({s[2] for s in sc}):
        L = [s for s in sc if s[2] == j]
        bad = [s for s in L if s[3] < 4]
        o.append(f"| {j} | {len(L)} | {len(bad)} | {100 * len(bad) / len(L):.0f} % | {sum(s[1] == 1 for s in bad)} |")
    r1 = collections.defaultdict(list)
    for i, r, j, s in sc:
        r1[i].append(r)
    o += ["", "## Rounds on disk per item (English panel)", "", ", ".join(f"{i} {max(r)}" for i, r in sorted(r1.items())) or "none", ""]
    ls = lessons()
    o += ["## Lessons", "", f"{len(ls)} in `traces/LESSONS.md`; {sum('| applied' in l for l in ls)} applied, "
          f"{sum('| proposed' in l for l in ls)} proposed.", ""]
    # a retrospective is due after every episode whose English judging ended ok or held since the last one
    last = max([k for k, e in enumerate(ev) if e["event"] in ("retro", "applied")] or [-1])
    due = list(dict.fromkeys(e["id"] for e in ev[last + 1:] if e["event"] == "end" and e.get("locale") in (None, "en")
                             and re.match(r"judge-r\d+$", e.get("stage", "")) and e.get("result") in ("ok", "pass", "held")))
    one = sum(e.get("cause") == "one-off" for e in f)
    o += ["## Retrospective", "", (f"**DUE**: {', '.join(due)} finished English judging since the last retrospective. "
          "Run it before the next episode starts stage 1." if due else "Not due: no episode finished English judging since the last one."),
          f"Findings filed as one-off: {one} of {len(f)}" + (" (over a third: check that causes are really being assigned)." if f and one * 3 > len(f) else "."), ""]
    os.makedirs(DIR, exist_ok=True)
    open(REP, "w", encoding="utf-8").write("\n".join(o))
    print(f"traces/REPORT.md written: {len(ev)} events, {len(f)} findings, {len(sc)} verdicts, {len(ls)} lessons")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = sys.argv[1]
    ap = argparse.ArgumentParser(prog="trace.py " + cmd)
    if cmd in ("start", "end", "finding"):
        ap.add_argument("id")
    if cmd in ("start", "end"):
        ap.add_argument("stage")
    if cmd == "applied":
        ap.add_argument("number", type=int)
    for a in ("locale", "agent", "result", "note", "judge", "cause", "caught-by", "from", "change"):
        ap.add_argument("--" + a)
    ap.add_argument("--round", type=int)
    ap.add_argument("--score", type=float)
    a = ap.parse_args(sys.argv[2:])
    if a.cause and a.cause not in CAUSES:
        sys.exit(f"cause must be one of: {', '.join(CAUSES)}")
    if cmd == "start":
        add(event="start", id=a.id, stage=a.stage, locale=a.locale, agent=a.agent)
    elif cmd == "end":
        st = [e for e in events() if e["event"] == "start" and e["id"] == a.id and e["stage"] == a.stage and e.get("locale") == a.locale]
        mins = round((now() - t(st[-1]["utc"])).total_seconds() / 60, 1) if st else None
        if mins is None:
            print(f"warning: no start traced for {a.id} {a.stage}; the end is recorded without minutes", file=sys.stderr)
        add(event="end", id=a.id, stage=a.stage, locale=a.locale, result=a.result or "ok", minutes=mins, note=a.note)
    elif cmd == "finding":
        if not (a.judge and a.cause and a.note and a.round is not None and a.score is not None):
            sys.exit("finding needs --judge --round --score --cause --note")
        if (re.search(r"(?i)\bsee\b[^.]*\.json|\bsee (the )?verdict", a.note) or len(re.findall(r"[A-Za-z]{3,}", re.sub(r"(?i)\b(round|blocking|fix(es)?|rows?|picture|see|json)\b|\b[A-Z]\.json\b", "", a.note))) < 5):
            sys.exit("finding refused: the note must say what was wrong (the defect itself, at least a short sentence), "
                     "not point to the verdict file. One finding per distinct defect.")
        add(event="finding", id=a.id, locale=a.locale, judge=a.judge, round=a.round, score=a.score, cause=a.cause,
            caught_by=getattr(a, "caught_by") or "none", note=a.note)
    elif cmd == "lesson":
        if not (a.cause and a.change and getattr(a, "from")):
            sys.exit("lesson needs --cause --from --change")
        os.makedirs(DIR, exist_ok=True)
        if not os.path.exists(LES):
            open(LES, "w", encoding="utf-8").write("# Lessons: changes the traces ask for\n\nOne row per change to a brief, a tool, the contract or a judge's rubric. Added with `tools/trace.py lesson`, closed with `tools/trace.py applied <n>`.\nA lesson is applied only at a retrospective, by one agent, with proof that outputs already passed did not change.\n\n| # | date | cause | from | change | status |\n|---|---|---|---|---|---|\n")
        n = len(lessons()) + 1
        cell = lambda s: s.replace("|", "/").replace("\n", " ")
        open(LES, "a", encoding="utf-8").write(f"| {n} | {now().date()} | {a.cause} | {cell(getattr(a, 'from'))} | {cell(a.change)} | proposed |\n")
        add(event="lesson", number=n, cause=a.cause, note=a.change)
        print(f"lesson {n} recorded")
    elif cmd == "applied":
        L = open(LES, encoding="utf-8").read().split("\n")
        hit = [k for k, l in enumerate(L) if l.startswith(f"| {a.number} |")]
        if not hit or not a.note:
            sys.exit("applied needs an existing lesson number and --note")
        L[hit[0]] = re.sub(r"\| proposed \|$", f"| applied {now().date()}: {a.note.replace('|', '/')} |", L[hit[0]])
        open(LES, "w", encoding="utf-8").write("\n".join(L))
        add(event="applied", number=a.number, note=a.note)
    elif cmd == "retro":
        if not a.note:
            sys.exit("retro needs --note")
        add(event="retro", note=a.note)
    elif cmd == "report":
        report()
    else:
        sys.exit(f"unknown command {cmd!r}; see --help")
    return 0


if __name__ == "__main__":
    sys.exit(main())
