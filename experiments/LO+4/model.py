#!/usr/bin/env python3
"""LO+4 The Five-and-One Bead Counter: what the card may claim (standard library only).

  .venv/bin/python experiments/LO+4/model.py

1. counting(): every state of the counter is listed, so "each number has one place pattern" and the three guesses are arithmetic.
2. homes(): simulated homes and children. Can each bead be put on, does it stay on, does it stay where it was put, and can
   counted and waiting beads be told apart? Three arrangements are compared. Every range is ASSUMED, not measured.
The result of the card (9 + 1) is arithmetic and the same in every home; only handling can go wrong.
"""
import itertools
import json
import math
import random

RODS = 3
ONES, FIVE = 4, 5                      # four 1-beads and one 5-bead on a rod
# from the CAD (cad/lo_plus_4.py asserts that they agree)
CAD = {"bead_len": 12.0, "travel": 14.0, "window": 13.0, "rail_w": 8.0, "throat": 5.4, "window_rail_w": 4.0, "roof_gap": 0.6}

ASSUMED = {
    "wall_error": (-0.15, 0.15),       # mm, each printed width or length
    "drag": (0.15, 0.45),              # friction of a bead on the table or on its rod
    "tilt": (0.0, 4.0),                # degrees, how far a home table (or the child's lap tray) leans
    "knock": (0.0, 1.2),               # m/s2, a sideways jolt of the table
    "stop_short": (0.0, 5.0),          # mm, how far from the bar a child leaves the bead it pushes
    "drag_along": (0.0, 4.0),          # mm, how far the next bead is pulled along by the finger
    "see": (1.5, 3.0),                 # mm, the gap a child needs to see at arm's length
}


def value(state):
    """state: per rod (highest place first, ones last) = (fives at the bar 0/1, ones at the bar 0..4)"""
    v = 0
    for f, o in state:
        v = 10 * v + FIVE * f + o
    return v


def show(n, rods=RODS):
    return tuple((int(d) // FIVE, int(d) % FIVE) for d in str(n).zfill(rods))


def add(a, b, rods=RODS):
    """written addition on the counter, ones first: (states after each rod, number of swaps)"""
    digits, extra, swaps = [], 0, []
    A, B = str(a).zfill(rods), str(b).zfill(rods)
    for x, y in zip(reversed(A), reversed(B)):
        t = int(x) + int(y) + extra
        extra = t // 10
        swaps.append(extra)
        digits.append(t % 10)
    assert extra == 0, "too big for the counter"
    return int("".join(map(str, reversed(digits)))), sum(swaps)


def counting():
    states = list(itertools.product(itertools.product(range(2), range(ONES + 1)), repeat=RODS))
    vals = sorted(value(s) for s in states)
    assert vals == list(range(10 ** RODS))                     # every number once, none missing
    assert max(value(((f, o),)) for f in range(2) for o in range(ONES + 1)) == 9
    guesses = {"more beads on the ones rod": value(((0, 0), (0, 0), (1, 4))),
               "one bead on the tens rod, nine stays": value(((0, 0), (0, 1), (1, 4))),
               "one bead on the tens rod, ones rod cleared": value(((0, 0), (0, 1), (0, 0)))}
    out = {"states": len(states), "numbers_shown": [vals[0], vals[-1]], "patterns_per_number": 1, "most_on_one_rod": 9,
           "guess_values": guesses, "sums": {}}
    for a, b in ((9, 1), (9, 3), (8, 5), (47, 38), (58, 67), (99, 1)):
        s, k = add(a, b)
        assert s == a + b
        out["sums"][f"{a} + {b}"] = {"sum": s, "swaps": k, "beads_at_bar_100_10_1": [f + o for f, o in show(s)]}
    return out


def homes(arr, n=20000, seed=20261229):
    """arr: travel (mm), hold ("table": bead lies on the table and on its rod; "rod": bead hangs on a round rod), window (mm) or None"""
    rng = random.Random(seed)
    U = lambda k: rng.uniform(*ASSUMED[k])
    ok = {"goes on": 0, "cannot lift off elsewhere": 0, "slides on its rod": 0, "stays put": 0, "seen apart": 0, "all": 0}
    gaps = []
    for _ in range(n):
        e = [U("wall_error") for _ in range(6)]
        L = CAD["bead_len"] + e[0]
        on = arr["window"] is None or (arr["window"] + e[1] - L > 0.3 and CAD["throat"] + e[2] - CAD["window_rail_w"] - e[3] > 0.2)
        keep = CAD["rail_w"] + e[4] - CAD["throat"] - e[2] > 1.0
        slides = CAD["rail_w"] + 1.0 + e[5] - CAD["rail_w"] - e[4] > 0.3 and CAD["roof_gap"] + e[5] - e[4] > 0.2
        lean = math.sin(math.radians(U("tilt"))) * 9.81 + U("knock")
        stays = lean < U("drag") * 9.81
        # gap that parts counted from waiting beads after the child's push, against the largest gap inside the counted group
        travel = arr["travel"] - 4 * e[0]
        short, along = U("stop_short"), U("drag_along")
        gap = travel - short - along
        seen = gap > U("see") and gap > short              # the waiting beads must be further off than the ones that count
        gaps.append(gap)
        res = (on, keep, slides, stays, seen)
        for k, r in zip(list(ok)[:5], res):
            ok[k] += r
        ok["all"] += all(res)
    gaps.sort()
    r = {k: round(100 * v / n, 1) for k, v in ok.items()}
    r["gap_mm_5_50_95"] = [round(gaps[int(q * n)], 1) for q in (.05, .5, .95)]
    return r


ARRANGEMENTS = {
    "short travel, 8 mm": {"travel": 8.0, "window": CAD["window"]},
    "middle travel, 11 mm": {"travel": 11.0, "window": CAD["window"]},
    "chosen: travel 14 mm": {"travel": CAD["travel"], "window": CAD["window"]},
}


def report():
    return {"counting": counting(), "homes_pct": {k: homes(a) for k, a in ARRANGEMENTS.items()}, "assumed_ranges": ASSUMED}


if __name__ == "__main__":
    print(json.dumps(report(), indent=1))
