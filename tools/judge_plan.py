#!/usr/bin/env python3
"""Which judges run in the next round of an English episode, and which scores are carried (the carry rule).

  judge_plan.py <id>                         print the plan for the next round
  judge_plan.py <id> --touched D,Q           add the judges the fixer's regression table names (FIXER_BRIEF_TEMPLATE 4)
  judge_plan.py <id> --touched D,Q --write   also create round-N/ and write the carried verdicts into it
  judge_plan.py <id> --audit                 list every past verdict that was run although the rule carried it
  judge_plan.py <id> --decide                what happens after the round on file: PASSED, PASSED WITH ROWS, CLOSING CHECK, ROUND or HELD

Short judging (HUMAN_DIRECTIVES 26, episodes judged from 2026-12-05): round 1 is the full panel; round 2 runs the
judges under their pass line plus F and L; then --decide. CLOSING CHECK = F and L at 5, no judge under 3 and at most
4 judges at 3: one fixer on their rows, F and L run again, one closing checker (experiments/CLOSING_CHECK_BRIEF.md)
confirms every blocking row is closed, and the episode is passed with its notes. Otherwise one more round (3 at
most), then the closing check or HELD. --touched takes at most 2 letters: a fixer that "touches" every judge re-ran
all 15 in every round of run 5, and the passed judges gave the same score again.

Cards (Optional episodes, HUMAN_DIRECTIVES 34): seven judges, F and L at 5, K M Q A R at 4. Every round runs all seven on
the same files (the gate accepts only verdicts on the final files, so a carried one is useless). At most 2 rounds,
then one closing round: all seven once more and a closing checker.

The rule (judges/JUDGES.md "Rounds", MASTER_PROMPT U4.6c step 4): round 1 is the full panel. After a fix, the next
round runs every judge under its pass line, every judge the fixer's regression table names, plus F and L. Every other
judge is NOT dispatched: its verdict is copied with carried_from_round set. A judge that has not run yet runs.

Why a tool (traces of 2026-11-27 to 30): the rule was written down and not followed. Rounds 2 and 3 of MA-2, FL-1,
FL-2 and FL-3 re-ran all 15 judges; judges that had passed then failed on text nobody had changed (FL-3 B in round 7,
FL-2 R in round 6), and each such score cost a fixer pass and a round. The orchestrator dispatches exactly the "run"
line of this tool. A judge it wants to add needs a reason that is a changed page, and goes in --touched.
"""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PANEL = ["F", "L", "K", "D", "M", "Q", "A", "R", "B", "E", "H", "G", "C", "N", "P"]   # fail-fast order
CHECKLIST = {"F", "L"}                                                               # need 5; always re-run
MAX_ROUNDS, MAX_AT_3, MAX_TOUCHED = 3, 4, 2                                          # HUMAN_DIRECTIVES 26
ADVISORY = {"C", "D", "E", "H", "P"}   # HUMAN_DIRECTIVES 27: engagement, visual and written story, journey, pathway pass at 3
CARD_PANEL, CARD_MAX_AT_3 = ["F", "L", "K", "M", "Q", "A", "R"], 2                    # judges/JUDGES.md "Cards" (HUMAN_DIRECTIVES 34)
CARD = False                           # set in main() for an Optional episode in the card format (tools/booklet_format.py)
LEGACY = False                         # set in main() for the nine booklets passed under the old rule


def rounds(i):
    d = os.path.join(ROOT, "judges", "verdicts", i)
    return sorted(int(p.rsplit("-", 1)[1]) for p in glob.glob(os.path.join(d, "round-*")) if p.rsplit("-", 1)[1].isdigit())


def verdicts(i, r):
    out = {}
    for j in PANEL:
        p = os.path.join(ROOT, "judges", "verdicts", i, f"round-{r}", j + ".json")
        try:
            v = json.load(open(p, encoding="utf-8"))
            if isinstance(v.get("score"), (int, float)):
                out[j] = v
        except (OSError, ValueError):
            pass
    return out


def passed(j, v):
    return v["score"] >= (5 if j in CHECKLIST else 3 if j in ADVISORY and v.get("round", 0) and not LEGACY else 4)


def plan(i, touched):
    rs = rounds(i)
    if not rs:
        return 1, PANEL, {}, "round 1: the full panel"
    if CARD:
        return rs[-1] + 1, PANEL, {}, "a card: every round runs all seven judges on the same files"
    last = {}
    for r in rs:                       # the latest verdict of each judge, whatever round it is in
        last.update(verdicts(i, r))
    run = [j for j in PANEL if j not in last or not passed(j, last[j]) or j in CHECKLIST or j in touched]
    carry = {j: last[j] for j in PANEL if j not in run}
    why = []
    for j in run:
        why.append(f"{j} " + ("not run yet" if j not in last else f"scored {last[j]['score']:g}" if not passed(j, last[j])
                              else "always" if j in CHECKLIST else "named by the fixer"))
    return rs[-1] + 1, run, carry, "; ".join(why)


def unfinished(i, rs):
    """judges of the latest round whose verdict is not final (LESSONS 95: MA-3 and LO-1 were decided while K and Q were
    still writing): a verdict marked provisional or without evidence, or no verdict from a judge that was under its
    line when the round began while others of its kind have reported (its older score would be used silently). A round
    of F and L alone is the normal step before a closing check: nothing is missing from it."""
    cur, before = verdicts(i, rs[-1]), {}
    for r in rs[:-1]:
        before.update(verdicts(i, r))
    out = [f"{j} (provisional)" for j, v in cur.items() if v.get("provisional")]
    out += [f"{j} (no evidence yet)" for j, v in cur.items() if not v.get("provisional") and v.get("carried_from_round") is None and not v.get("evidence")]
    if any(j not in CHECKLIST and v.get("carried_from_round") is None for j, v in cur.items()):
        out += [f"{j} (no verdict in round {rs[-1]})" for j in PANEL
                if j in before and j not in cur and j not in CHECKLIST and not passed(j, before[j])]
    return out


def decide(i):
    rs = rounds(i)
    if not rs:
        print(f"{i}: ROUND 1: the full panel")
        return 0
    wait = unfinished(i, rs)
    if wait:
        print(f"{i} round {rs[-1]}: WAIT: not decided, these judges are not finished: " + ", ".join(wait))
        return 1
    last = {}
    for r in rs:
        last.update(verdicts(i, r))
    missing = [j for j in PANEL if j not in last]
    under = [j for j in PANEL if j in last and not passed(j, last[j])]
    print(f"{i} after round {rs[-1]}: " + " ".join(f"{j}{last[j]['score']:g}" for j in PANEL if j in last))
    if missing:
        print("ROUND: not run yet: " + " ".join(missing))
    elif not under:
        # lesson (run 7 retrospective): a judge at its line can still list blocking rows; those are not dropped
        rows = [j for j, v in verdicts(i, rs[-1]).items() if v.get("blocking_fixes")]
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import ids as IDS
        if rows and not IDS.strict_r7(i):
            print("PASSED: F and L at 5, every other judge at its pass line (4; 3 for C D E H P from HUMAN_DIRECTIVES 27)")
            print(f"NOTE: {' '.join(rows)} in round {rs[-1]} list blocking rows (passed before the run 7 rule, tools/ids.py PASSED_BEFORE_R7)")
        elif rows:
            print(f"PASSED WITH ROWS: one fixer, then one closing checker. Every judge at its line, but {' '.join(rows)} "
                  f"in round {rs[-1]} list blocking rows (experiments/CLOSING_CHECK_BRIEF.md).")
        else:
            print("PASSED: F and L at 5, every other judge at its pass line (4; 3 for C D E H P from HUMAN_DIRECTIVES 27)")
    else:
        low = [j for j in under if j not in CHECKLIST and last[j]["score"] < 3]
        chk = [j for j in under if j in CHECKLIST]
        at3 = [j for j in under if j not in CHECKLIST and j not in low]
        if CARD and rs[-1] >= MAX_ROUNDS:
            ok = not low and not chk and len(at3) <= MAX_AT_3
            print((f"CLOSING CHECK: {' '.join(at3)} at 3 on the final files: closing checker (closing.json). A row left open: HELD.") if ok
                  else f"HELD: after round {MAX_ROUNDS}: {' '.join(chk + low + at3)} under the line")
        elif CARD:
            last_one = rs[-1] == MAX_ROUNDS - 1
            print(f"{'CLOSING ROUND' if last_one else 'ROUND'} {rs[-1] + 1}: fixer on every blocking row ({' '.join(under)} under the line), "
                  f"then all seven again" + (" and one closing checker (experiments/CLOSING_CHECK_BRIEF.md)" if last_one else ""))
        elif rs[-1] >= 2 and not low and not chk and len(at3) <= MAX_AT_3:
            print(f"CLOSING CHECK: {' '.join(at3)} at 3. One fixer on their blocking rows, then F and L "
                  f"(judge_plan.py {i} --write), then one closing checker (experiments/CLOSING_CHECK_BRIEF.md).")
        elif rs[-1] < MAX_ROUNDS:
            print(f"ROUND {rs[-1] + 1}: fixer, then judge_plan.py {i} --write"
                  + (f" (F or L under 5: {' '.join(chk)})" if chk else "") + (f" (under 3: {' '.join(low)})" if low else ""))
        elif chk and not low and rs[-1] == MAX_ROUNDS:
            print(f"CHECKLIST RETRY: only {' '.join(chk)} under 5 (and {' '.join(at3) or 'no judge'} at 3). One fixer on every open blocking row, "
                  f"then judge_plan.py {i} --write once more; then --decide. No retry after that.")
        elif not low and not chk:
            print(f"CLOSING CHECK (last): {' '.join(at3)} at 3 after round {MAX_ROUNDS}. Fixer, F and L, closing checker. If the checker leaves a blocking row open: HELD.")
        else:
            print(f"HELD: after round {MAX_ROUNDS}, {' '.join(chk + low)} below the floor. Open rows to release/GAPS.md; next episode.")
    return 0


def audit(i):
    last, bad = {}, []
    for r in rounds(i):
        cur = verdicts(i, r)
        for j, v in cur.items():
            if v.get("carried_from_round") is None and j in last and passed(j, last[j]) and j not in CHECKLIST:
                bad.append((r, j, last[j]["score"], v["score"]))
        last.update(cur)
    print(f"{i}: {len(bad)} verdicts were run although the judge had passed (a fixer's regression table may explain some):")
    for r, j, a, b in bad:
        print(f"  round {r} {j}: was {a:g}, re-run gave {b:g}" + ("   <- a passed judge failed on the re-run" if b < 4 else ""))
    return 0


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    i = a[0]
    if not os.path.isdir(os.path.join(ROOT, "experiments", i)):
        sys.exit(f"no experiments/{i}")
    global LEGACY, CARD, PANEL, MAX_AT_3
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import booklet_format
    CARD = booklet_format.is_card(i)
    if CARD:
        PANEL, MAX_AT_3 = CARD_PANEL, CARD_MAX_AT_3
    LEGACY = i in ("MS-1", "MC-1", "MC-2", "MA-1", "MC-3", "MA-2", "FL-1", "FL-2", "FL-3")
    if "--audit" in a:
        return audit(i)
    if "--decide" in a:
        return decide(i)
    touched = set()
    if "--touched" in a:
        touched = {x.strip().upper() for x in a[a.index("--touched") + 1].split(",") if x.strip()}
        if touched - set(PANEL):
            sys.exit(f"--touched: unknown judge letters {sorted(touched - set(PANEL))}")
        if len(touched - CHECKLIST) > MAX_TOUCHED:
            sys.exit(f"--touched: at most {MAX_TOUCHED} letters besides F and L (HUMAN_DIRECTIVES 26). Name the {MAX_TOUCHED} judges whose "
                     "pages changed most; the closing checker reads every changed page against the others.")
    n, run, carry, why = plan(i, touched)
    print(f"{i} round {n}")
    print("run:   " + " ".join(run))
    print("carry: " + (" ".join(f"{j}={v['score']:g}" for j, v in carry.items()) or "none"))
    print("why:   " + why)
    if n > 1 and len(run) == 2 and all(j in CHECKLIST for j in run):
        print("note:  only F and L run: every other judge has passed")
    if "--write" in a and carry:
        d = os.path.join(ROOT, "judges", "verdicts", i, f"round-{n}")
        os.makedirs(d, exist_ok=True)
        for j, v in carry.items():
            w = dict(v, round=n, carried_from_round=v.get("carried_from_round") or v["round"])
            json.dump(w, open(os.path.join(d, j + ".json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(f"wrote {len(carry)} carried verdicts to judges/verdicts/{i}/round-{n}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
