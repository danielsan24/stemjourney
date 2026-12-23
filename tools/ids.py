#!/usr/bin/env python3
"""Experiment ids (design/TOPIC_CODES.md). Since 2026-11-26 the topic code is the only id of an experiment:
Core "MC-1", Optional "MC+1" (design/topic_codes.yaml). Every tool asks this module, never the shape of a string,
for: the ids in journey order, the tier of an id, the CAD module name of an id and "is this string an id".

  P=.venv/bin/python; $P tools/ids.py list        all 98 ids in journey order (Core by week, then Optional)
  $P tools/ids.py core | optional | built           one tier, or the built episodes (status built or passed)
  $P tools/ids.py tier MC+1 | module MC+1 | old MC+1 | new <old id> | check STRING

Journey order: Core by the week of its station in content/map/stations.yaml; Optional by the week of the station it
branches from, then by the number in its code. Old ids ("EXP-" and three digits) appear only in the `was:` fields of
design/topic_codes.yaml and in design/ID_MAP.md; old() and new() translate them for reading old records."""
import json, os, re, sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODES_FILE = os.path.join(ROOT, "design", "topic_codes.yaml")
STATIONS_FILE = os.path.join(ROOT, "content", "map", "stations.yaml")
_D = {}


def _data():
    if not _D:
        d = yaml.safe_load(open(CODES_FILE, encoding="utf-8"))
        _D["topics"] = d.get("topics") or {}
        _D["ex"] = d.get("experiments") or {}
        _D["retired"] = d.get("retired") or {}
        try:
            st = yaml.safe_load(open(STATIONS_FILE, encoding="utf-8")) or {}
        except OSError:
            st = {}
        _D["week"] = {s["id"]: s.get("week") for s in st.get("stations") or []}
    return _D


# Gate for checks added at the build run 7 retrospective (2026-12-10, lessons 74 76 77 78 80 81 and the judge_plan
# PASSED WITH ROWS rule): they FAIL only for episodes judged after that run; the episodes already passed in English on
# that date get a NOTE instead. The one place for this list: every tool asks strict_r7().
# OP-3 is in the list too (orchestrator, 2026-12-10): its English judge round 1 started before the retrospective.
PASSED_BEFORE_R7 = frozenset("AC-1 AC-2 AC-3 DY-2 FL-1 FL-2 FL-3 FL-4 FL-5 MA-1 MA-2 MC-1 MC-2 MC-3 MS-1 MS-2 OP-1 OP-2 OP-3".split())


def strict_r7(i):
    """True: a run-7 retrospective check FAILs for episode i. False: it only prints a NOTE (passed before, or judged from round 1 before, 2026-12-10)."""
    return i not in PASSED_BEFORE_R7


# The same gate for the localization checks of the retrospective after run 7 (2026-12-11, lessons 82 83 85 and the
# clipped-label check in tools/l10n.py): the episodes whose locales were already passed on that day get a NOTE.
L10N_PASSED_BEFORE_R7B = PASSED_BEFORE_R7 | frozenset("BI-1 CH-1 DY-3 DY-4 DY-5 EM-1".split())


def strict_l10n_r7b(i):
    return i not in L10N_PASSED_BEFORE_R7B


# Lesson 90 (retrospective of build run 9, 2026-12-13): English pages 2 and 3 leave at least 8 % free height for the
# Italian edition. A WARN for episodes not passed in English on that day; the 29 passed keep their precheck lines.
PASSED_BEFORE_R9 = L10N_PASSED_BEFORE_R7B | frozenset("BI-2 BI-3 BI-4 CH-2".split())


def strict_r9(i):   # an Optional episode has no localized edition to leave room for (HUMAN_DIRECTIVES 33)
    return i not in PASSED_BEFORE_R9 and "+" not in i


def topics():
    return list(_data()["topics"])


def pattern():
    """Regex source (no groups) matching one well-formed id: a known topic, '-' or '+', a number from 1.
    Use it inside a larger regex; for a whole string use is_id()."""
    return r"(?:%s)[-+][1-9][0-9]*" % "|".join(map(re.escape, topics()))


def find_all(text):
    """Every id-shaped token in text (not inside a longer word or number)."""
    return re.findall(r"(?<![A-Za-z0-9])(%s)(?![0-9])" % pattern(), text)


def is_id(s, known=True):
    """True if s is an id: well formed and (known=True) listed in design/topic_codes.yaml."""
    if not isinstance(s, str) or not re.fullmatch(pattern(), s):
        return False
    return (s in _data()["ex"]) if known else True


def info(i):
    return _data()["ex"][i]


def tier(i):
    """'core' or 'optional', from design/topic_codes.yaml (never from the id's shape)."""
    return info(i)["tier"]


def is_core(i):
    return tier(i) == "core"


def is_optional(i):
    return tier(i) == "optional"


def topic(i):
    return info(i)["topic"]


def number(i):
    """The number in the code (MC+3 -> 3)."""
    return int(re.split(r"[-+]", i)[-1])


def branches_from(i):
    return info(i).get("branches_from")


def module(i):
    """CAD module name of an id: lower case, '-' -> '_', '+' -> '_plus_' (MC-1 -> mc_1, MC+1 -> mc_plus_1)."""
    return i.lower().replace("+", "_plus_").replace("-", "_")


def week(i):
    """Week of a Core station (content/map/stations.yaml; design/topic_codes.yaml station if the map lacks it)."""
    w = _data()["week"].get(i)
    return w if w is not None else info(i).get("station")


def journey_key(i):
    """Sort key for journey order: Core by its station's week; Optional by its branch station's week, then the number."""
    if is_core(i):
        return (0, week(i) or 99, 0)
    b = branches_from(i)
    return (1, (week(b) if b else None) or 99, number(i))


def ordered(ids):
    """ids sorted in journey order; strings that are not known ids go last, in their given order."""
    ids = list(ids)
    known = [i for i in ids if is_id(i)]
    return sorted(known, key=journey_key) + [i for i in ids if not is_id(i)]


def all_ids():
    return ordered(_data()["ex"])


def core_ids():
    return [i for i in all_ids() if is_core(i)]


def optional_ids():
    return [i for i in all_ids() if is_optional(i)]


def status(i):
    try:
        return json.load(open(os.path.join(ROOT, "experiments", i, "status.json"))).get("status", "prepared")
    except (OSError, ValueError):
        return "prepared"


def built():
    """The built episodes (status built or passed) in journey order: the list shell loops use."""
    return [i for i in all_ids() if status(i) in ("built", "passed")]


def old(i):
    """The id this experiment had before 2026-11-26 ("EXP-" and three digits), for reading old records (design/ID_MAP.md)."""
    return info(i).get("was")


def new(old_id):
    """The id of the experiment that had old_id before 2026-11-26, or None."""
    for k, v in _data()["ex"].items():
        if v.get("was") == old_id:
            return k
    return None


def station_no(i):
    """The station number (1 to 36) of a Core experiment: its position on the journey, as printed in the journey
    map's number badge. From design/topic_codes.yaml; equal to its place in content/map/stations.yaml."""
    if is_optional(i):
        raise ValueError(f"{i} is an Optional episode: it has no station (contract.station is null); it branches from {info(i).get('branches_from')}")
    return info(i)["station"]


def explain(s):
    """A one-line message for a string that is not a known id (used by command-line tools)."""
    if is_id(s):
        return None
    if re.fullmatch(r"EXP-\d{3}", s or ""):
        n = new(s)
        return f"{s} is an old id (before 2026-11-26); its id is now {n} (design/ID_MAP.md)" if n else f"{s} is not an old id"
    if is_id(s, known=False):
        return f"{s} is well formed but not in design/topic_codes.yaml"
    return f"{s!r} is not an experiment id (Core like MC-1, Optional like MC+1; list: tools/ids.py list)"


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    lists = {"list": all_ids, "core": core_ids, "optional": optional_ids, "built": built}
    if cmd in lists:
        print(" ".join(lists[cmd]()))
        return 0
    if cmd == "new":
        n = new(rest[0])
        print(n or f"{rest[0]}: not an old id")
        return 0 if n else 1
    if cmd == "check":
        m = explain(rest[0])
        print(m or f"{rest[0]}: {tier(rest[0])} id")
        return 1 if m else 0
    if cmd in ("tier", "module", "old"):
        m = explain(rest[0])
        if m:
            print(m)
            return 1
        print({"tier": tier, "module": module, "old": old}[cmd](rest[0]))
        return 0
    print(f"unknown command {cmd!r}\n{__doc__}")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
