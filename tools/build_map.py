#!/usr/bin/env python3
"""Build the A3 journey map (content/map/journey_map.svg) from content/map/stations.yaml.

  build_map.py [--stations content/map/stations.yaml] [--out content/map/journey_map.svg]
               [--png docs/preview/journey_map.png] [--grey scratch/mp/journey_map_grey.png]
               [--as-of YYYY-MM-DD]

Layout (all units mm, A3 landscape 420 x 297, >= 10 mm margins):
  * The year is a serpentine trail that climbs the page like Spindle Street itself: it starts in
    the bottom-left corner (the basement, where the cast and Coil stand) and ends on the top
    row (the rooftop). Four passes ("floors") of up to 10 stations; pass 1 leaves slot 0 to
    Coil, the top pass leaves slots 0-2 to the title block.
  * Between two passes runs a 37 mm "strip" with two lanes. Side-quest clusters (both lanes),
    rest stops (the lane next to their pass; the trail detours through them) and arc labels
    (either lane) are packed into the strips by a greedy 1-D placer.
  * Arc regions are the Voronoi cells of everything that belongs to an arc, merged per arc,
    smoothed and inset, then tinted lightly and hatched with a distinct pattern per arc.
Icons and characters are <use> references into design/style/assets.svg (inlined by render.py).
Re-run whenever stations.yaml changes (status, titles, side-quests): nothing is hand-placed.
"""
import argparse
import datetime as dt
import html
import math
import os
import re
import sys

import yaml
from shapely.geometry import MultiPoint, Point, Polygon, box
from shapely.ops import unary_union, voronoi_diagram

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSET = "../../design/style/assets.svg"   # relative to content/map/

W, H, M = 420.0, 297.0, 10.0
PT = 25.4 / 72                              # 1 pt in mm
FS = 9.3 * PT                               # smallest text on the map (>= 9 pt)
# --fs-pt N (closing-gaps Task 4, 2026-11-26): the en-US map prints on Tabloid, 0.9407 of A3, so 9.3 pt would print at
# 8.75 pt; its build raises the smallest size (here, before every default argument binds it) so it prints >= 9 pt.
# Every placement and check below measures the larger size. Without the option nothing changes.
if "--fs-pt" in sys.argv:
    FS = float(sys.argv[sys.argv.index("--fs-pt") + 1]) * PT
FONT = "Avenir Next, Helvetica Neue, Helvetica, Arial, sans-serif"

INK, PAPER, SKY, LEAF, SUN, CORAL, PLUM, MIST = (
    "#1f2328", "#ffffff", "#2f6fb0", "#2e8b57", "#e0a100", "#d4553a", "#7a4fa3", "#59636e")

# ---------- geometry constants ----------
R_STAMP = 16.0          # 32 mm stamp circle
R_TITLE = 17.9          # baseline radius of the curved station title
FOOT_TOP = 20.6         # station footprint above centre (curved title)
FOOT_BOT = 21.4         # station footprint below centre (band / difficulty / status row)
FOOT_SIDE = 19.6        # station footprint to the side
R_DOT = 6.0             # 12 mm side-quest dot
OVER_FILL = "#d9dbe0"    # grey fill: side-quest not shippable until re-planned (over 90 g / 5 h cap)
DOT_PITCH = 13.2
SLOTS = 10
PASS_CAP_FIRST, PASS_CAP = 9, 10      # pass 1 gives slot 0 to Coil
TITLE_SLOTS = 3                       # the top pass gives slots 0-2 to the title block
GAP = 2.0                             # min clearance between packed strip items
R_ORN = 18.0            # radius of the number badge / arc icon centres (nudged out of the drawing area)
BADGE_A, ICON_A = 220.0, 320.0        # default rim angles (deg, counter-clockwise from +x)
R_BADGE, R_ICON = 4.7, 3.8            # visual radii of the number badge and the arc-icon ring
TRAIL_HW = 2.5                        # half width of the trail band
R_TAG = 5.2                           # "from N" ownership tag on each side-quest cluster

ARC_COLOUR = {1: SUN, 2: SKY, 3: PLUM, 4: CORAL, 5: LEAF, 6: MIST}
STATUS = ("built", "passed", "prepared", "held")
# Every word tools/sync_stations.py may write (it copies experiments/<id>/status.json) maps to one of the four drawn
# statuses. "in progress" and its spellings mean work under way: drawn as "built" (build_index.py: built = in progress).
STATUS_ALIAS = {"in progress": "built", "in_progress": "built", "in-progress": "built", "building": "built",
                "judging": "built", "localizing": "built", "shipped": "passed", "draft": "prepared",
                "planned": "prepared"}


def norm_status(word):
    w = str(word or "prepared").strip().lower()
    w = STATUS_ALIAS.get(w, w)
    if w not in STATUS:
        sys.exit(f"build_map: unknown station status {word!r}; add it to STATUS_ALIAS")
    return w


def _norm_statuses(data):
    for s in data.get("stations") or []:
        s["status"] = norm_status(s.get("status"))
        for q in s.get("side_quests") or s.get("quests") or []:
            if isinstance(q, dict):
                q["status"] = norm_status(q.get("status"))
    for q in data.get("side_quests") or []:
        if isinstance(q, dict):
            q["status"] = norm_status(q.get("status"))
    return data

# Short titles only where the canonical title (stations.yaml, from the spec) is too long for the stamp rim;
# every other station shows its canonical title (whole-year judge H, round 3).
SHORT = {
    "MS-1": "Guess-then-Weigh Balance",
    "MC-2": "The Dancing Cam",
    "PL-2": "Telling Time by Sun",   # the canonical title fits the rim but runs under the title block's edge
}

# Season-flagged items (stations.yaml `season` != none) carry a sun-and-thermometer glyph; the one
# seasonal Core station also gets a short note beside it. PL-2 is 9-12 with a 6-8 shadow-stick
# walk-through (design/JOURNEY.md section 4), so it shows both band icons.
# each note line is a list of (text, main?) runs: main runs in Ink, the 6-8 aside in Mist
SEASON_NOTE = {"PL-2": [[("36: on a sunny, warm day,", True)], [("here or at the last rest stop", True)],
                           [("6–8: walk-through", False)]]}  # 3 lines: clear of the region edge (judge D, MAP r5)
EXTRA_BANDS = {"PL-2": ["6-8"]}
NOTE_DX, NOTE_DY, NOTE_LH = 21.4, 23.6, 3.5   # note start (mm from the station centre) and line pitch
NOTE_DX *= FS / (9.3 * PT)   # a larger --fs-pt widens the rest-stop label to the note's left: move the note with it


def seasonal(it):
    return str(it.get("season", "none")).strip().lower() not in ("none", "", "null")


# ---------- strings (closing-gaps Task 4, 2026-11-26) ----------
# Every visible string goes through tr(uid, src). With no locale it returns src unchanged, so the English SVG is
# byte-identical; it also records (uid, src) for the catalog locales/_catalog/map.yaml. With --locale it returns the
# target from locales/<lang>/map.yaml (id, src, tgt; matched by id AND the exact English src, as in the booklets) or,
# for en-US, the English through the en-US word table and locales/en-US/map.yaml overrides. Widths are measured on
# the string that is drawn, so a longer translation is placed like any other string.
TR = {"locale": None, "units": {}, "words": None, "used": {}, "missing": [], "problems": []}


def tr(uid, src):
    TR["used"].setdefault(uid, src)
    if not TR["locale"]:
        return src
    u = TR["units"].get(uid)
    if u and u.get("src") == src and u.get("tgt"):
        return u["tgt"]
    if TR["words"]:
        return TR["words"](src)
    TR["missing"].append(uid)
    return src


def problem(msg):
    """A layout failure: English builds stop (as before); a locale build collects them and fails at the end."""
    if not TR["locale"]:
        sys.exit(msg)
    TR["problems"].append(msg)


# ---------- text metrics ----------
_fonts = {}


def text_w(s, size, weight=400):
    """Width in mm of s at font size `size` (mm), measured with Avenir Next when available."""
    idx = {400: 7, 500: 5, 600: 2, 700: 0, 800: 8}.get(weight, 7)
    try:
        from PIL import ImageFont
        if idx not in _fonts:
            _fonts[idx] = ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", 200, index=idx)
        return _fonts[idx].getlength(s) / 200.0 * size
    except Exception:
        return len(s) * size * (0.56 if weight >= 600 else 0.52)


def esc(s):
    return html.escape(str(s), quote=True)


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def use(sym, x, y, w, h=None, extra=""):
    h = w if h is None else h
    return f'<use href="{ASSET}#{sym}" x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"{extra}/>'


def text(x, y, s, size=FS, weight=400, fill=INK, anchor="start", extra=""):
    return (f'<text x="{f(x)}" y="{f(y)}" font-size="{f(size)}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{esc(s)}</text>')


# ---------- data ----------
def load_arcs():
    """Place names and theme sentences from the story bible table (section 6)."""
    arcs = {}
    p = os.path.join(ROOT, "design", "STORY_BIBLE.md")
    for line in open(p, encoding="utf-8"):
        m = re.match(r'^\|\s*(\d)\s*\|\s*\*\*(.+?)\*\*\s*\((.*?)\)\s*\|\s*"(.+?)"\s*\|', line)
        if m:
            arcs[int(m.group(1))] = {"place": m.group(2), "where": m.group(3), "theme": m.group(4)}
    if len(arcs) != 6:
        sys.exit("could not read the six arcs from design/STORY_BIBLE.md section 6")
    return arcs


def short_title(st):
    t = tr(f"short.{st['id']}", SHORT[st["id"]]) if st["id"] in SHORT else tr(f"title.{st['id']}", st["title"])
    # a locale may give any station a rim-only short form, as the English map does for SHORT: a unit short.<id> whose
    # src is the canonical title (the booklet title stays the binding one, title.<id>)
    u = TR["units"].get(f"short.{st['id']}") if TR["locale"] and st["id"] not in SHORT else None
    if u and u.get("tgt") and u.get("src") == st["title"]:
        t = u["tgt"]
    if text_w(t, FS, 600) > R_TITLE * math.radians(138):
        if TR["locale"]:
            if f"{st['id']}: title" not in " ".join(TR["problems"]):
                TR["problems"].append(f"{st['id']}: title too long for the stamp rim: {t!r} "
                                      f"({text_w(t, FS, 600):.1f} mm, room {R_TITLE * math.radians(138):.1f} mm): shorten the title (short.{st['id']}), never the type")
        else:
            sys.exit(f"{st['id']}: title too long for the stamp rim: {t!r} (add a short title to SHORT)")
    return t


def held_subs(stations):
    """Held Core stations with a week substitute (stations.yaml `substitute`): {station id: side-quest id}."""
    return {s["id"]: s["substitute"] for s in stations if s.get("status") == "held" and s.get("substitute")}


# Topic codes (design/TOPIC_CODES.md, human-approved 2026-11-26): Core stations show their code in the row under
# the circle; side-quest dots show their "+" code. Since 2026-11-26 the code is the id itself (tools/ids.py).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ids as IDS
CODES = {e: e for e in IDS.all_ids()}


# The number in a station's badge is its station number, 1 to 36 (tools/ids.py station_no). A side-quest has no
# number: its pill prints its id.
def ep_no(st):
    return IDS.station_no(st["id"])


def ep_no_id(sid):
    return IDS.station_no(sid) if IDS.is_core(sid) else sid


def title_alpha(st):
    """Angle (deg above the horizontal) where the curved title ends on each side."""
    tl = min(text_w(short_title(st), FS, 600), R_TITLE * math.radians(138))
    return 90.0 - math.degrees(tl / 2 / R_TITLE)


def title_gx(st):
    """Horizontal reach (mm from the station centre) of the outermost title glyph."""
    return 20.3 * math.cos(math.radians(title_alpha(st)))


# ---------- layout ----------
class Layout:
    def __init__(self, data):
        self.st = sorted(data["stations"], key=lambda s: s["week"])
        self.subs = held_subs(self.st)
        self.subs_for = {q: sid for sid, q in self.subs.items()}
        self.sq = data.get("side_quests", [])
        self.buffers = sorted(data.get("buffer_weeks", []))
        n = len(self.st)
        top_cap = n - PASS_CAP_FIRST - 2 * PASS_CAP
        if not (1 <= top_cap <= SLOTS - TITLE_SLOTS):
            sys.exit(f"{n} stations do not fit the four-pass layout")
        self.caps = [PASS_CAP_FIRST, PASS_CAP, PASS_CAP, top_cap]
        self.x0 = M + FOOT_SIDE
        self.pitch = (W - 2 * M - 2 * FOOT_SIDE) / (SLOTS - 1)
        y_bot, y_top = H - M - FOOT_BOT, M + FOOT_TOP
        self.pass_y = [y_bot - i * (y_bot - y_top) / 3 for i in range(4)]
        # station positions, pass by pass, alternating direction
        self.pos = {}
        i = 0
        for p, cap in enumerate(self.caps):
            if p == 0:
                ks = list(range(1, 1 + cap))
            elif p % 2 == 1:
                ks = list(range(SLOTS - 1, SLOTS - 1 - cap, -1))
            else:
                ks = list(range(0, cap))
            for k in ks:
                s = self.st[i]
                self.pos[s["id"]] = (self.x0 + k * self.pitch, self.pass_y[p], p, k)
                i += 1
        # strips between pass p (below) and p+1 (above)
        self.strips = []
        for p in range(3):
            top = self.pass_y[p + 1] + FOOT_BOT
            bot = self.pass_y[p] - FOOT_TOP
            self.strips.append({"top": top, "bot": bot, "mid": (top + bot) / 2,
                                "occ": {"up": [], "lo": []}, "xmin": M, "xmax": W - M})
        # fixed blocks
        k_first_top = SLOTS - 1 - (top_cap - 1)
        self.title_box = (M, M, self.x0 + k_first_top * self.pitch - FOOT_SIDE - 3.0,
                          self.strips[2]["bot"] - 1.5)
        self.cast_box = (M, self.strips[0]["top"] + 2.0, M + 66.0, self.strips[0]["bot"])
        # obstacles in strips: title block, cast, vertical trail turns
        self.block(2, "both", M, self.title_box[2] + GAP)
        self.block(0, "both", M, self.cast_box[2] + GAP)
        right, left = self.x0 + (SLOTS - 1) * self.pitch, self.x0
        self.block(0, "both", right - 6, W - M)
        self.block(1, "both", M, left + 6)
        self.block(2, "both", right - 6, W - M)
        self.items = []
        self.orn = {}          # (station id, "badge"|"icon") -> (angle deg, radius)
        self.rests = []
        self.clusters = []
        self.labels = []

    def block(self, s, lane, a, b, tag=None):
        lanes = ["up", "lo"] if lane == "both" else [lane]
        for ln in lanes:
            self.strips[s]["occ"][ln].append((a, b))

    def fits(self, s, lanes, a, b):
        st = self.strips[s]
        if a < st["xmin"] or b > st["xmax"]:
            return False
        for ln in lanes:
            for (c, d) in st["occ"][ln]:
                if a < d + GAP and b > c - GAP:
                    return False
        return True

    def place(self, cands, w, pref_x, max_shift=1e9):
        """cands: list of (strip, lanes, penalty). Return (strip, lanes, x_centre) or None."""
        best = None
        for (s, lanes, pen) in cands:
            st = self.strips[s]
            xs = [pref_x]
            for ln in lanes:
                for (c, d) in st["occ"][ln]:
                    xs += [c - GAP - w / 2 - 0.01, d + GAP + w / 2 + 0.01]
            xs += [st["xmin"] + w / 2, st["xmax"] - w / 2]
            for x in xs:
                if abs(x - pref_x) > max_shift:
                    continue
                if self.fits(s, lanes, x - w / 2, x + w / 2):
                    cost = abs(x - pref_x) + pen
                    if best is None or cost < best[0]:
                        best = (cost, s, lanes, x)
        if best is None:
            return None
        _, s, lanes, x = best
        for ln in lanes:
            self.strips[s]["occ"][ln].append((x - w / 2, x + w / 2))
        return s, lanes, x

    def strips_of_pass(self, p):
        """(strip index, lane next to the pass) for the strips touching pass p."""
        out = []
        if p <= 2:
            out.append((p, "lo"))      # strip above pass p: its lower lane touches the pass
        if p >= 1:
            out.append((p - 1, "up"))  # strip below pass p: its upper lane touches the pass
        return out

    # ----- rest stops -----
    def plan_rests(self):
        st = self.st
        for a, b in zip(st, st[1:]):
            wk = [w for w in self.buffers if a["week"] < w < b["week"]]
            if wk:
                self.rests.append({"after": a["id"], "before": b["id"], "weeks": wk})
        last = st[-1]
        wk = [w for w in self.buffers if w > last["week"]]
        if wk:
            self.rests.append({"after": last["id"], "before": None, "weeks": wk})
        for r in self.rests:
            ax, ay, ap, _ = self.pos[r["after"]]
            if r["before"]:
                bx, by, bp, _ = self.pos[r["before"]]
                pref = (ax + bx) / 2
                passes = {ap, bp}
            else:
                pref, passes = ax - self.pitch * 0.6, {ap}
            wtxt = rest_weeks(r["weeks"])
            tw = text_w(tr("rest.label", "rest stop") + " · " + wtxt, FS, 700)
            w = max(24.0, tw + 2.0)
            r.update(w=w, wtxt=wtxt)
            cands = []
            for p in sorted(passes):
                for (s, ln) in self.strips_of_pass(p):
                    if len(passes) == 2 and s != min(passes):
                        continue  # a turn between passes: use the strip between them
                    cands.append((s, [ln], 0.0))
            # the bench sits 6 mm in from the item's left edge; aim the bench at pref
            res = self.place(cands, w, pref)
            if res is None:
                sys.exit(f"no room for the rest stop after {r['after']}")
            s, lanes, xc = res
            strip = self.strips[s]
            ly = (strip["top"] + strip["mid"]) / 2 if lanes[0] == "up" else (strip["mid"] + strip["bot"]) / 2
            lo = lanes[0] == "lo"   # lower lane: the trail comes from below, text goes above the bench
            # the last rest stop's label sits 2 mm higher, against its bench and above the region edge (judge D, MAP r5)
            r.update(strip=s, lane=lanes[0], x=xc - 2.0, y=ly + (2.6 if lo else -2.4),
                     ty=ly - 5.0 if lo else ly + (5.6 if r["before"] is None else 7.6), tx=xc, box=(xc - w / 2, ly - 8, xc + w / 2, ly + 8))

    # ----- trail detours through the rest stops -----
    def orn_pos(self, sid, kind):
        x, y, _, _ = self.pos[sid]
        a, r = self.orn.get((sid, kind), (BADGE_A if kind == "badge" else ICON_A, R_ORN))
        return x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))

    def plan_detours(self):
        """Each rest stop hangs on a single stalk that leaves the trail in the corridor between two
        stations (between the curved titles for a bench above the pass, between the badge and the arc
        icon for a bench below it), so no title, badge or icon sits on the trail."""
        byid = {s["id"]: s for s in self.st}
        for r in self.rests:
            ax, ay, ap, _ = self.pos[r["after"]]
            if r["before"] is None:
                # the last rest stop: leave the last station on the side away from the previous one
                prev = self.st[-2]["id"]
                side = 1 if self.pos[prev][0] < ax else -1
                xm = ax + side * 17.6
                self.orn[(r["after"], "badge" if side < 0 else "icon")] = (155.0 if side < 0 else 25.0, R_ORN)
                r.update(kind="end", xm=xm, side=side, x=xm - 8.0 * side)
                continue
            bx, by, bp, _ = self.pos[r["before"]]
            if ap != bp:
                r.update(kind="turn")
                continue
            (lid, lx), (rid, rx) = sorted([(r["after"], ax), (r["before"], bx)], key=lambda t: t[1])
            up = r["y"] < ay
            if up:
                lo = lx + title_gx(byid[lid]) + TRAIL_HW + 0.4
                hi = rx - title_gx(byid[rid]) - TRAIL_HW - 0.4
                if lo > hi:
                    print(f"CHECK detour {r['after']}->{r['before']}: corridor between titles is {hi - lo + 2 * TRAIL_HW:.1f} mm")
                xm = (lo + hi) / 2
            else:
                # bench below the pass: lift the right station's badge above the corridor, pull the
                # left station's icon in a little, and run the stalk between them
                a = min(165.0, max(150.0, 180.0 - title_alpha(byid[rid]) + 15.5))
                self.orn[(rid, "badge")] = (a, R_ORN)
                self.orn[(lid, "icon")] = (ICON_A, 17.0)
                ix, _ = self.orn_pos(lid, "icon")
                xm = ix + R_ICON + 0.6 + TRAIL_HW
                if rx - 16.0 - (xm + TRAIL_HW) < 0.2:
                    print(f"CHECK detour {r['after']}->{r['before']}: stalk touches the circle")
            r.update(kind="up" if up else "down", xm=xm, x=xm)

    # ----- side-quest clusters -----
    def plan_clusters(self, constrained):
        by = {}
        for q in self.sq:
            if (len(self.strips_of_pass(self.pos[q['branches_from']][2])) == 1) != constrained:
                continue
            by.setdefault(q["branches_from"], []).append(q)
        idx = {s["id"]: i for i, s in enumerate(self.st)}
        # stations on the bottom or top pass have only one strip: place those first
        order = sorted(by.items(), key=lambda kv: (len(self.strips_of_pass(self.pos[kv[0]][2])), -len(kv[1]), idx[kv[0]]))
        for sid, qs in order:
            qs = sorted(qs, key=lambda q: IDS.journey_key(q["id"]))   # was: sorted by id string (id rename, 2026-11-26)
            n = len(qs)
            if n <= 3:
                rows = [n]
            elif n == 4:
                rows = [2, 2]
            else:
                outer = (n + 1) // 3
                rows = [outer, n - 2 * outer, outer]
            w = (max(rows) - 1) * DOT_PITCH + 2 * R_DOT
            sx, sy, p, k = self.pos[sid]
            cands = [(s, ["up", "lo"], 0.0 if s == p else 4.0) for (s, _) in self.strips_of_pass(p)]
            res = self.place(cands, w + 1.2, sx)
            if res is None:
                sys.exit(f"no room for the side-quests of {sid}")
            s, _, xc = res
            strip = self.strips[s]
            above = s == p  # strip above the station
            vpitch = DOT_PITCH * math.sqrt(3) / 2
            dots = []
            nr = len(rows)
            # rows run from the one nearest the station outwards
            ys = [strip["mid"] + ((nr - 1) / 2 - ri) * vpitch * (1 if above else -1) for ri in range(nr)]
            y_near = ys[0]
            for ri, cnt in enumerate(rows):
                x_start = xc - (cnt - 1) * DOT_PITCH / 2
                for j in range(cnt):
                    dots.append((x_start + j * DOT_PITCH, ys[ri]))
            for q, (x, y) in zip(qs, dots):
                q["_xy"] = (x, y)
            arc = next(t["arc"] for t in self.st if t["id"] == sid)
            self.clusters.append({"station": sid, "arc": arc, "quests": qs, "x": xc, "y": strip["mid"],
                                  "near_y": y_near, "above": above, "strip": s, "w": w})

    # ----- arc labels -----
    def plan_labels(self, arcs):
        for a in range(1, 7):
            ids = [s["id"] for s in self.st if s["arc"] == a]
            if not ids:
                continue
            name = tr(f"place.{a}", arcs[a]["place"])
            passes = {}
            for i in ids:
                x, y, p, k = self.pos[i]
                passes.setdefault(p, []).append(x)
            cands = []
            for p, xs in passes.items():
                for (s, ln) in self.strips_of_pass(p):
                    for lane in ("up", "lo"):
                        pen = (0 if lane == ln else 3) + (0 if len(xs) >= 3 else 25)
                        cands.append((s, [lane], pen))
            main = max(passes, key=lambda p: len(passes[p]))
            pref = sum(passes[main]) / len(passes[main])
            res = None
            for nl in (2, 3):
                lines = splitn(tr(f"theme.{a}", arcs[a]["theme"]), nl)
                w = max(6.6 + text_w(name, FS * 1.12, 800), *(text_w(l, FS, 500) for l in lines))
                res = self.place(cands, w + 2.8, pref, max_shift=self.pitch * 2.5)
                if res:
                    break
            if res is None:
                problem(f"no room for the label of arc {a}")
                lines = splitn(tr(f"theme.{a}", arcs[a]["theme"]), 3)
                w = max(6.6 + text_w(name, FS * 1.12, 800), *(text_w(l, FS, 500) for l in lines))
                res = self.place(cands, 0.1, pref, max_shift=1e9) or (self.labels and 0) or (0, ["up"], pref)
            s, lanes, xc = res
            strip = self.strips[s]
            ly = (strip["top"] + strip["mid"]) / 2 if lanes[0] == "up" else (strip["mid"] + strip["bot"]) / 2
            self.labels.append({"arc": a, "name": name, "lines": lines, "x": xc - w / 2, "y": ly - (1.7 if len(lines) == 3 else 0), "w": w,
                                "strip": s, "lane": lanes[0]})


def splitn(s, n):
    """Split s into n lines of balanced width."""
    words = s.split()
    best = None

    def rec(start, k):
        if k == 1:
            return [[" ".join(words[start:])]]
        out = []
        for i in range(start + 1, len(words) - k + 2):
            for rest in rec(i, k - 1):
                out.append([" ".join(words[start:i])] + rest)
        return out
    for cand in rec(0, n):
        d = max(text_w(l, FS, 500) for l in cand)
        if best is None or d < best[0]:
            best = (d, cand)
    return best[1]


def rest_weeks(wk):
    runs, start, prev = [], wk[0], wk[0]
    for w in wk[1:]:
        if w == prev + 1:
            prev = w
            continue
        runs.append((start, prev))
        start = prev = w
    runs.append((start, prev))
    parts = [f"{a}" if a == b else f"{a}–{b}" for a, b in runs]
    return (tr("rest.week", "week") if len(wk) == 1 else tr("rest.weeks", "weeks")) + " " + ", ".join(parts)


# ---------- trail ----------
def trail_segments(L):
    """One path per segment (Coil -> station 1, then station i -> station i+1, then -> last rest)."""
    segs = []
    rest_after = {r["after"]: r for r in L.rests}
    sx, sy, _, _ = L.pos[L.st[0]["id"]]
    coil = (L.x0 + 4.0, L.pass_y[0] + 4.0)
    segs.append(("start", f"M{f(coil[0])},{f(coil[1])} C{f(coil[0] + 10)},{f(coil[1])} {f(sx - 12)},{f(sy)} {f(sx)},{f(sy)}"))
    for a, b in zip(L.st, L.st[1:]):
        ax, ay, ap, _ = L.pos[a["id"]]
        bx, by, bp, _ = L.pos[b["id"]]
        r = rest_after.get(a["id"])
        if r and r["kind"] in ("up", "down"):
            xm, top, k = r["xm"], r["y"] + 1.5, 4.0
            sa = 1 if xm > ax else -1
            sb = 1 if bx > xm else -1
            v = -k if r["kind"] == "up" else k
            d = (f"M{f(ax)},{f(ay)} H{f(xm - sa * k)} Q{f(xm)},{f(ay)} {f(xm)},{f(ay + v)} V{f(top)} "
                 f"V{f(ay + v)} Q{f(xm)},{f(ay)} {f(xm + sb * k)},{f(ay)} H{f(bx)}")
        elif r and abs(bx - ax) < 5.0 and (r["x"] - ax) * (1 if ax > W / 2 else -1) < -6.0:
            # a straight-up turn whose bench had to sit inward of the stations (e.g. the week-11 rest stop
            # between stations 9 and 10): keep the outer bulge of a plain turn and reach the bench on a
            # short level spur, so the trail does not cut across the lower station's curved title
            side = 1 if ax > W / 2 else -1
            bulge = ax + side * 15
            ry = r["y"] + 1.5
            d = (f"M{f(ax)},{f(ay)} C{f(bulge)},{f(ay)} {f(bulge)},{f(ay)} {f(bulge)},{f(ry + (4.0 if ry < ay else -4.0))} "
                 f"Q{f(bulge)},{f(ry)} {f(bulge - side * 4.0)},{f(ry)} H{f(r['x'])} H{f(bulge - side * 4.0)} "
                 f"Q{f(bulge)},{f(ry)} {f(bulge)},{f(ry - (4.0 if ry < ay else -4.0))} C{f(bulge)},{f(by)} {f(bulge)},{f(by)} {f(bx)},{f(by)}")
        elif r:
            rx, ry = r["x"], r["y"] + 1.5
            sgn = 1 if bx >= ax else -1
            d = (f"M{f(ax)},{f(ay)} C{f(ax + sgn * 17)},{f(ay)} {f(rx - sgn * 10)},{f(ry)} {f(rx)},{f(ry)} "
                 f"C{f(rx + sgn * 10)},{f(ry)} {f(bx - sgn * 17)},{f(by)} {f(bx)},{f(by)}")
        elif ap != bp:
            side = 1 if ax > W / 2 else -1
            bulge = ax + side * 21
            d = f"M{f(ax)},{f(ay)} C{f(bulge)},{f(ay)} {f(bulge)},{f(by)} {f(bx)},{f(by)}"
        else:
            # gentle alternate bulge so the line reads as a meandering trail
            sgn = 1 if (L.st.index(a) % 2) else -1
            mx = (ax + bx) / 2
            d = f"M{f(ax)},{f(ay)} Q{f(mx)},{f(ay + sgn * 4.0)} {f(bx)},{f(by)}"
        segs.append((a["id"], d))
    last = L.st[-1]
    r = rest_after.get(last["id"])
    if r:
        ax, ay, _, _ = L.pos[last["id"]]
        xm, sd, ry, k = r["xm"], r["side"], r["y"] + 1.5, 4.0
        segs.append((last["id"], f"M{f(ax)},{f(ay)} H{f(xm - sd * k)} Q{f(xm)},{f(ay)} {f(xm)},{f(ay + k)} "
                                  f"V{f(ry - k)} Q{f(xm)},{f(ry)} {f(xm - sd * k)},{f(ry)} H{f(r['x'])}"))
    return segs


def path_points(d, step=0.8):
    """Sample an SVG path made of M/H/V/L/Q/C commands (absolute) into points."""
    toks = re.findall(r"[MHVLQC]|-?[\d.]+", d)
    pts, i, cur, cmd = [], 0, (0.0, 0.0), None
    while i < len(toks):
        if toks[i] in "MHVLQC":
            cmd = toks[i]
            i += 1
        if cmd == "M":
            cur = (float(toks[i]), float(toks[i + 1])); i += 2; pts.append(cur); cmd = "L"; continue
        if cmd in "HVL":
            if cmd == "H":
                nxt = (float(toks[i]), cur[1]); i += 1
            elif cmd == "V":
                nxt = (cur[0], float(toks[i])); i += 1
            else:
                nxt = (float(toks[i]), float(toks[i + 1])); i += 2
            ctrl = [cur, nxt]
        elif cmd == "Q":
            ctrl = [cur] + [(float(toks[i + k]), float(toks[i + k + 1])) for k in (0, 2)]; i += 4
        else:
            ctrl = [cur] + [(float(toks[i + k]), float(toks[i + k + 1])) for k in (0, 2, 4)]; i += 6
        ln = sum(math.dist(ctrl[k], ctrl[k + 1]) for k in range(len(ctrl) - 1))
        n = max(2, int(ln / step) + 1)
        for t in (j / n for j in range(1, n + 1)):
            pp = ctrl
            while len(pp) > 1:
                pp = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(pp, pp[1:])]
            pts.append(pp[0])
        cur = ctrl[-1]
    return pts


def line_geom(d, hw):
    from shapely.geometry import LineString
    return LineString(path_points(d)).buffer(hw, cap_style=1)


def station_geom(L, s):
    x, y, _, _ = L.pos[s["id"]]
    g = [Point(x, y).buffer(R_TITLE + 2.6), box(x - 11.8, y + 15.2, x + 11.8, y + 22.6)]
    bx, by = L.orn_pos(s["id"], "badge")
    ix, iy = L.orn_pos(s["id"], "icon")
    g += [Point(bx, by).buffer(R_BADGE), Point(ix, iy).buffer(R_ICON)]
    return unary_union(g)


def plan_stems_tags(L, segs):
    """Route each cluster's stem and pick a free hex pocket for its "from N" tag."""
    rest_up = [r for r in L.rests if r.get("kind") == "up"]
    for c in L.clusters:
        sx, sy, _, _ = L.pos[c["station"]]
        near = [q["_xy"] for q in c["quests"] if abs(q["_xy"][1] - c["near_y"]) < 0.1]
        nx, ny = min(near, key=lambda d: abs(d[0] - sx))
        sgn = 1 if nx >= sx else -1
        if c["above"] and abs(nx - sx) > 0.8 * L.pitch:
            # far cluster: leave the rim below the title end, climb the corridor beside the rest-stop
            # stalk, then run just above the neighbouring title to the cluster
            a = math.radians(18)
            p0 = (sx + sgn * R_STAMP * math.cos(a), sy - R_STAMP * math.sin(a))
            xs = sx + sgn * L.pitch / 2
            for r in rest_up:
                if abs(r["xm"] - (sx + sgn * L.pitch / 2)) < L.pitch / 2 and abs(r["y"] - sy) < 40:
                    xs = r["xm"] + sgn * (TRAIL_HW + 1.3)
            yh = sy - 22.6
            d = (f"M{f(p0[0])},{f(p0[1])} H{f(xs - sgn * 2)} Q{f(xs)},{f(p0[1])} {f(xs)},{f(p0[1] - 2)} "
                 f"V{f(yh + 2)} Q{f(xs)},{f(yh)} {f(xs + sgn * 2)},{f(yh)} H{f(nx - sgn * 4)} "
                 f"Q{f(nx)},{f(yh)} {f(nx)},{f(ny)}")
        else:
            y0 = sy - R_STAMP if c["above"] else sy + R_STAMP
            d = f"M{f(sx)},{f(y0)} C{f(sx)},{f((y0 + ny) / 2)} {f(nx)},{f((y0 + ny) / 2)} {f(nx)},{f(ny)}"
        c["stem"] = d
    # obstacles for the tags
    obst = [station_geom(L, s) for s in L.st]
    obst += [line_geom(dd, TRAIL_HW + 0.6) for _, dd in segs]
    obst += [line_geom(c["stem"], 1.0) for c in L.clusters]
    obst += [box(*r["box"]) for r in L.rests]
    obst += [box(lb["x"] - 1.4, lb["y"] - 6.3, lb["x"] + lb["w"] + 1.4, lb["y"] - 6.3 + 6.6 + 3.5 * len(lb["lines"]))
             for lb in L.labels]
    obst += [box(*L.title_box), box(*L.cast_box), box(L.x0 - 21, L.pass_y[0] - 13.5, L.x0 + 15, L.pass_y[0] + 13)]
    inner = box(M, M, W - M, H - M)
    tags = []
    for c in L.clusters:
        sx, sy, _, _ = L.pos[c["station"]]
        dots = [q["_xy"] for q in c["quests"]]
        others = [Point(*q["_xy"]).buffer(R_DOT + 1.3) for cc in L.clusters if cc is not c for q in cc["quests"]]
        blocked = unary_union(obst + others + tags)
        best = None
        for (x, y) in dots:
            for k in range(6):
                a = math.radians(k * 60)
                tx, ty = x + 12.6 * math.cos(a), y + 12.6 * math.sin(a)
                if min(math.dist((tx, ty), dd) for dd in dots) < R_DOT + R_TAG + 0.6:
                    continue
                g = Point(tx, ty).buffer(R_TAG + 0.6)
                if not inner.contains(g):
                    continue
                ov = g.intersection(blocked).area
                cost = math.dist((tx, ty), (sx, sy)) + 1000 * ov
                if best is None or cost < best[0]:
                    best = (cost, tx, ty, ov)
        if best is None:
            sys.exit(f"no room for the ownership tag of {c['station']}")
        if best[3] > 0.05:
            print(f"CHECK tag of {c['station']} overlaps by {best[3]:.2f} mm2 at {best[1]:.1f},{best[2]:.1f}")
        c["tag"] = (best[1], best[2])
        tags.append(Point(best[1], best[2]).buffer(R_TAG + 1.3))
        hull = unary_union([Point(*q).buffer(R_DOT + 1.3) for q in dots] + [Point(*c["tag"]).buffer(R_TAG + 1.0)])
        c["hull"] = hull.buffer(1.5).buffer(-1.5)


# ---------- regions ----------
def regions(L):
    sites, arcs_of = [], []

    def add(x, y, a):
        sites.append((round(x, 3), round(y, 3)))
        arcs_of.append(a)
    arc_of_station = {s["id"]: s["arc"] for s in L.st}
    for s in L.st:
        x, y, _, _ = L.pos[s["id"]]
        add(x, y, s["arc"])
        for t in range(12):
            ang = t * math.pi / 6
            add(x + 22 * math.cos(ang), y + 22 * math.sin(ang), s["arc"])
    for c in L.clusters:
        a = arc_of_station[c["station"]]
        for q in c["quests"]:
            add(*q["_xy"], a)
    for lb in L.labels:
        for dx in (0, 0.25, 0.5, 0.75, 1):
            add(lb["x"] + dx * lb["w"], lb["y"], lb["arc"])
    # the cast stands in the Hum Room; the title block sits in the sky (rooftop)
    cx0, cy0, cx1, cy1 = L.cast_box
    for x in (cx0 + 5, (cx0 + cx1) / 2, cx1 - 5):
        add(x, (cy0 + cy1) / 2, L.st[0]["arc"])
    add(L.x0, L.pass_y[0], L.st[0]["arc"])
    tx0, ty0, tx1, ty1 = L.title_box
    for x in (tx0 + 10, (tx0 + tx1) / 2, tx1 - 10):
        for y in (ty0 + 10, (ty0 + ty1) / 2, ty1 - 6):
            add(x, y, L.st[-1]["arc"])
    # dedupe
    seen, pts, arcs = set(), [], []
    for p, a in zip(sites, arcs_of):
        if p in seen:
            continue
        seen.add(p)
        pts.append(p)
        arcs.append(a)
    env = box(M, M, W - M, H - M)
    vd = voronoi_diagram(MultiPoint(pts), envelope=env.buffer(40))
    cells = {a: [] for a in range(1, 7)}
    lookup = {p: a for p, a in zip(pts, arcs)}
    for cell in vd.geoms:
        cells_site = None
        minx, miny, maxx, maxy = cell.bounds
        for q in pts:
            if minx <= q[0] <= maxx and miny <= q[1] <= maxy and cell.contains(Point(q)):
                cells_site = q
                break
        if cells_site is None:
            continue
        cells[lookup[cells_site]].append(cell)
    out = {}
    frame = box(M, M, W - M, H - M)
    U = {a: unary_union(cs).intersection(frame) for a, cs in cells.items() if cs}
    for a, cs in cells.items():
        if not cs:
            continue
        g = U[a]
        g = g.buffer(-5, join_style=1).buffer(5, join_style=1)   # round convex corners
        g = g.buffer(7, join_style=1).buffer(-7, join_style=1)   # round concave corners, close notches
        g = g.intersection(frame.buffer(-0.01))
        g = g.difference(unary_union([U[b] for b in U if b != a]))  # the closing must not spill over
        g = g.buffer(-1.1, join_style=1)                         # white gutter between regions
        g = g.buffer(-3.5, join_style=1).buffer(3.5, join_style=1)  # drop knots and necks at the detours
        g = g.simplify(0.3)
        parts = [g] if isinstance(g, Polygon) else list(getattr(g, "geoms", []))
        g = unary_union([q for q in parts if q.area > 60.0])   # drop slivers along the trail
        out[a] = g
    return out


def poly_path(g):
    polys = [g] if isinstance(g, Polygon) else list(getattr(g, "geoms", []))
    d = []
    for p in polys:
        if p.is_empty:
            continue
        for ring in [p.exterior, *p.interiors]:
            cs = list(ring.coords)
            d.append("M" + " L".join(f"{f(x)},{f(y)}" for x, y in cs[:-1]) + " Z")
    return " ".join(d)


# ---------- drawing ----------
def defs():
    o = ['<defs>']
    o.append(f'<pattern id="hatch-1" patternUnits="userSpaceOnUse" width="6" height="2.8">'
             f'<path d="M0,1.4 H6" stroke="{SUN}" stroke-width="0.32" stroke-opacity="0.75"/></pattern>')
    o.append(f'<pattern id="hatch-2" patternUnits="userSpaceOnUse" width="6" height="3.4">'
             f'<path d="M0,1.7 Q1.5,0.5 3,1.7 T6,1.7" fill="none" stroke="{SKY}" stroke-width="0.32" stroke-opacity="0.7"/></pattern>')
    o.append(f'<pattern id="hatch-3" patternUnits="userSpaceOnUse" width="3" height="3" patternTransform="rotate(45)">'
             f'<path d="M1.5,0 V3" stroke="{PLUM}" stroke-width="0.32" stroke-opacity="0.65"/></pattern>')
    o.append(f'<pattern id="hatch-4" patternUnits="userSpaceOnUse" width="3.2" height="3.2">'
             f'<circle cx="1.6" cy="1.6" r="0.42" fill="{CORAL}" fill-opacity="0.75"/></pattern>')
    o.append(f'<pattern id="hatch-5" patternUnits="userSpaceOnUse" width="4" height="4" patternTransform="rotate(45)">'
             f'<path d="M2,0 V4 M0,2 H4" stroke="{LEAF}" stroke-width="0.3" stroke-opacity="0.6"/></pattern>')
    o.append(f'<pattern id="hatch-6" patternUnits="userSpaceOnUse" width="5.2" height="5.2">'
             f'<path d="M2.6,1.6 V3.6 M1.6,2.6 H3.6" stroke="{MIST}" stroke-width="0.32" stroke-opacity="0.75"/></pattern>')
    o.append('</defs>')
    return "".join(o)


SUB_H = 4.6      # height of the side-quest pill in a held station's row (its week substitute)
ROW_HALF = 15.5  # half width of the band / difficulty / status row at most (clear of the number badge, lower left)


def sub_w(qid):
    return text_w(str(ep_no_id(qid)), FS, 700) + 2.4


def draw_sub_dot(x, y, qid, sid):
    """A held station's week substitute: a small pill with the side-quest number and the same Sun ring
    as that side-quest's dot."""
    w = sub_w(qid)
    return (f'<g class="substitute"><title>{qid}: do this side-quest in week {ep_no_id(sid)} while station '
            f'{ep_no_id(sid)} is held</title>'
            f'<rect x="{f(x - w / 2)}" y="{f(y - SUB_H / 2)}" width="{f(w)}" height="{f(SUB_H)}" rx="{f(SUB_H / 2)}" '
            f'fill="{SUN}" fill-opacity="0.35" stroke="{INK}" stroke-width="0.5"/>'
            f'{text(x, y + 1.15, str(ep_no_id(qid)), size=FS, weight=700, anchor="middle")}</g>')


def draw_status(x, y, status, r=1.75):
    if status == "built":
        return (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{INK}"/>'
                f'<path d="M{f(x - 0.9)},{f(y)} l0.65,0.7 l1.2,-1.35" fill="none" stroke="#fff" stroke-width="0.4" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    if status == "passed":
        # passed (shipped): Leaf disc with a white tick inside an Ink ring (reads apart from "built" in greyscale)
        return (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{LEAF}" stroke="{INK}" stroke-width="0.3"/>'
                f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r * 0.62)}" fill="none" stroke="#fff" stroke-width="0.22"/>'
                f'<path d="M{f(x - 0.6)},{f(y)} l0.45,0.5 l0.85,-0.95" fill="none" stroke="#fff" stroke-width="0.38" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    if status == "held":
        return (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="#fff" stroke="{MIST}" stroke-width="0.35"/>'
                f'<path d="M{f(x - 0.55)},{f(y - 0.8)} v1.6 M{f(x + 0.55)},{f(y - 0.8)} v1.6" stroke="{MIST}" '
                f'stroke-width="0.45" stroke-linecap="round"/>')
    # prepared: half-filled circle
    return (f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="#fff" stroke="{MIST}" stroke-width="0.35"/>'
            f'<path d="M{f(x)},{f(y - r)} A{f(r)},{f(r)} 0 0 0 {f(x)},{f(y + r)} Z" fill="{MIST}"/>')


def draw_season(x, y, s=1.0, bg=True):
    """Season glyph: a small sun (disc + rays) with a thermometer, centred on (x, y); about 5.6 x 4.4 mm."""
    o = [f'<g class="season" transform="translate({f(x)},{f(y)}) scale({f(s)})" stroke="{INK}" '
         f'stroke-linecap="round" stroke-linejoin="round">']
    if bg:
        o.append(f'<rect x="-2.95" y="-2.35" width="5.9" height="4.7" rx="1.2" fill="#fff" stroke="none"/>')
    sx, sy = -1.05, -0.15
    rays = []
    for i in range(8):
        a = math.radians(i * 45)
        rays.append(f"M{f(sx + 1.05 * math.cos(a))},{f(sy + 1.05 * math.sin(a))} "
                    f"L{f(sx + 1.75 * math.cos(a))},{f(sy + 1.75 * math.sin(a))}")
    o.append(f'<path d="{" ".join(rays)}" fill="none" stroke-width="0.32"/>')
    o.append(f'<circle cx="{f(sx)}" cy="{f(sy)}" r="0.78" fill="{SUN}" stroke-width="0.3"/>')
    # thermometer: tube and bulb, with a dark mercury column (reads in greyscale)
    o.append(f'<rect x="1.55" y="-2.05" width="0.95" height="3.0" rx="0.47" fill="#fff" stroke-width="0.3"/>')
    o.append(f'<circle cx="2.02" cy="1.25" r="0.82" fill="{CORAL}" stroke-width="0.3"/>')
    o.append(f'<path d="M2.02,-0.9 V0.9" fill="none" stroke="{INK}" stroke-width="0.42"/>')
    o.append('</g>')
    return "".join(o)


def draw_bench(x, y, scale=1.0):
    s = scale
    o = [f'<g transform="translate({f(x)},{f(y)}) scale({f(s)})" stroke="{INK}" stroke-width="0.35" '
         f'stroke-linecap="round" stroke-linejoin="round">']
    o.append(f'<path d="M-3.8,1.2 V3.6 M3.8,1.2 V3.6 M-3.2,-1.2 V0.4 M3.2,-1.2 V0.4" fill="none"/>')
    o.append(f'<rect x="-4.8" y="-2.6" width="9.6" height="1.4" rx="0.4" fill="{SUN}"/>')
    o.append(f'<rect x="-5.2" y="0.2" width="10.4" height="1.3" rx="0.4" fill="{SUN}"/>')
    o.append(f'<path d="M6.4,3.6 V-6.2" fill="none"/>')
    o.append(f'<path d="M6.4,-6.2 L10.4,-5 L6.4,-3.8 Z" fill="{CORAL}"/>')
    o.append('</g>')
    return "".join(o)


def draw_station(L, s):
    x, y, p, k = L.pos[s["id"]]
    n = ep_no(s)
    o = [f'<g id="st-{s["id"]}" class="station">']
    o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(R_STAMP)}" fill="#fff"/>')
    sz = R_STAMP / 0.46 * 1.0
    o.append(use("icon-stamp-circle", x - sz / 2, y - sz / 2, sz))
    # curved title over the top rim
    t = short_title(s)
    r = R_TITLE
    pid = f"arc-{s['id']}"
    o.append(f'<path id="{pid}" d="M{f(x - r)},{f(y)} A{f(r)},{f(r)} 0 0 1 {f(x + r)},{f(y)}" fill="none"/>')
    maxlen = r * math.radians(138)
    tl = text_w(t, FS, 600)
    fit = f' textLength="{f(maxlen)}" lengthAdjust="spacingAndGlyphs"' if tl > maxlen else ""
    o.append(f'<text font-size="{f(FS)}" font-weight="600" fill="{INK}" stroke="#fff" stroke-width="0.9" '
             f'paint-order="stroke" stroke-linejoin="round"><textPath href="#{pid}" startOffset="50%" '
             f'text-anchor="middle"{fit}>{esc(t)}</textPath></text>')
    # episode number badge, lower left, nudged outward so it stays off the drawing area
    bx, by = L.orn_pos(s["id"], "badge")
    if TR["locale"]:   # a (translated) title must not run under the number badge or the arc icon (locale builds)
        al = math.radians(min(90.0, max(0.0, 90.0 - math.degrees(min(tl, maxlen) / 2 / r))))
        for ox_, oy_, rr in ((bx, by, R_BADGE), (*L.orn_pos(s["id"], "icon"), R_ICON)):
            for i in range(41):
                a = al + (math.pi - 2 * al) * i / 40
                px_, py_ = x + r * math.cos(a), y - r * math.sin(a)
                # 0.5 mm from the badge or icon edge at the title's baseline (the English map's closest, BI-4 and
                # PL-2, clear theirs by 0.9-1.0 mm and read well)
                if math.hypot(px_ - ox_, py_ - oy_) < rr + 0.5:
                    problem(f"{s['id']}: title {t!r} runs under its number badge or arc icon: shorten it (short.{s['id']})")
                    break
    o.append(f'<circle cx="{f(bx)}" cy="{f(by)}" r="{f(R_BADGE)}" fill="{SUN}" stroke="{INK}" stroke-width="0.5"/>')
    o.append(text(bx, by + 1.55, str(n), size=12 * PT if n < 10 else 11 * PT, weight=800, anchor="middle"))
    # arc icon, lower right, nudged outward like the badge
    ix, iy = L.orn_pos(s["id"], "icon")
    o.append(use(f"arc-{s['arc']}", ix - 4.2, iy - 4.2, 8.4))
    # band, difficulty and status row under the circle
    row_y = y + 18.9
    bands = sorted(set(s.get("bands", [])) | set(EXTRA_BANDS.get(s["id"], [])), key=lambda b: int(b.split("-")[0]))
    items = [("code", CODES[s["id"]])] + [("band", b) for b in bands] + [("diff", s.get("difficulty", 1))]
    if seasonal(s):
        items.append(("season", s["season"]))
    items.append(("status", s.get("status", "prepared")))
    if s["id"] in L.subs:
        items.append(("sub", L.subs[s["id"]]))
    widths = {"band": 4.6, "diff": 7.6, "season": 5.6, "status": 3.5, "code": text_w(CODES[s["id"]], FS, 700) + 0.6}
    if s["id"] in L.subs:
        widths["sub"] = sub_w(L.subs[s["id"]])
    total = sum(widths[t] for t, _ in items) + 0.8 * (len(items) - 1)
    # centred; a row wider than 2 x ROW_HALF grows to the right only, so it stays clear of the number badge
    cx = x - min(total / 2, ROW_HALF)
    for t, v in items:
        w = widths[t]
        if t == "code":
            o.append(text(cx + w / 2, row_y + 1.1, v, size=FS, weight=700, fill=INK, anchor="middle"))
        elif t == "band":
            o.append(use(f"icon-band-{v}", cx + w / 2 - 3.0, row_y - 3.3, 6.0))
        elif t == "diff":
            o.append(use(f"icon-difficulty-{v}", cx + w / 2 - 4.9, row_y - 4.9, 9.8))
        elif t == "season":
            o.append(draw_season(cx + w / 2, row_y - 0.1, bg=False))
        elif t == "sub":
            # the week substitute while this station is held: a mini side-quest dot with the same Sun ring
            o.append(draw_sub_dot(cx + w / 2, row_y - 0.3, v, s["id"]))
        else:
            o.append(draw_status(cx + w / 2, row_y, v))
        cx += w + 0.8
    if s["id"] in SEASON_NOTE:
        nx, ny = x + NOTE_DX, y + NOTE_DY
        # leader line from this station's rim to the note, so the note is not read as belonging to a neighbour
        import math as _m
        a = _m.atan2(ny - 3 - y, nx - 1 - x)
        rx, ry = x + 16.6 * _m.cos(a), y + 16.6 * _m.sin(a)
        o.append(f'<path d="M{f(rx)},{f(ry)} L{f(nx - 1.2)},{f(ny - 3.2)}" stroke="{INK}" stroke-width="0.5" '
                 f'stroke-dasharray="1 0.8" fill="none"/>')
        for i, ln in enumerate(season_note(s["id"])):
            runs = "".join(f'<tspan font-weight="{600 if m else 500}" fill="{INK if m else MIST}">{esc(t)}</tspan>'
                           for t, m in ln)
            o.append(f'<text class="season-note" x="{f(nx)}" y="{f(ny + i * NOTE_LH)}" font-size="{f(FS)}" '
                     f'stroke="#fff" stroke-width="0.9" paint-order="stroke" stroke-linejoin="round">{runs}</text>')
    o.append('</g>')
    return "".join(o)


def season_note(sid):
    return [[(tr(f"season.{sid}.{i}.{j}", t), m) for j, (t, m) in enumerate(ln)] for i, ln in enumerate(SEASON_NOTE[sid])]


def note_box(L, sid):
    x, y, _, _ = L.pos[sid]
    lines = season_note(sid)
    w = max(text_w("".join(t for t, _ in ln), FS, 600) for ln in lines)
    nx, ny = x + NOTE_DX, y + NOTE_DY
    return (nx, ny - 2.6, nx + w, ny + (len(lines) - 1) * NOTE_LH + 0.9)


def draw_cluster(L, c):
    o = [f'<g class="side-quests" id="sq-{c["station"]}">']
    # stem from the station rim to the near row of dots: a bold dashed line above the region hatch
    o.append(f'<path d="{c["stem"]}" fill="none" stroke="{MIST}" stroke-width="0.8" stroke-dasharray="1.2 1.0" '
             f'stroke-linecap="butt"/>')
    # cluster background: white wash, then a light tint and the hatch of the OWNING station's arc
    a = c["arc"]
    hull = poly_path(c["hull"])
    o.append(f'<path d="{hull}" fill="#fff" fill-opacity="0.85"/>')
    o.append(f'<path d="{hull}" fill="{ARC_COLOUR[a]}" fill-opacity="0.10"/>')
    o.append(f'<path d="{hull}" fill="url(#hatch-{a})"/>')
    o.append(f'<path d="{hull}" fill="none" stroke="{ARC_COLOUR[a]}" stroke-width="0.4"/>')
    for q in c["quests"]:
        x, y = q["_xy"]
        if q.get("over_cap"):
            # not shippable until re-planned (over 90 g / 5 h cap; judge K, SET round 3): grey dot, explained in the key
            o.append(f'<circle id="{q["id"]}" cx="{f(x)}" cy="{f(y)}" r="{f(R_DOT)}" fill="{OVER_FILL}" stroke="{MIST}" '
                     f'stroke-width="0.45" stroke-dasharray="1.3 0.9"><title>{q["id"]} side-quest: not shippable until '
                     f're-planned (over 90 g / 5 h cap)</title></circle>')
        elif q["id"] in L.subs_for:
            # week substitute: a solid Ink rim (a plain dot is dashed), so it reads apart in greyscale too
            o.append(f'<circle id="{q["id"]}" cx="{f(x)}" cy="{f(y)}" r="{f(R_DOT)}" fill="#fff" stroke="{INK}" '
                     f'stroke-width="0.7"><title>{q["id"]} side-quest</title></circle>')
        else:
            o.append(f'<circle id="{q["id"]}" cx="{f(x)}" cy="{f(y)}" r="{f(R_DOT)}" fill="#fff" stroke="{MIST}" '
                     f'stroke-width="0.45" stroke-dasharray="1.3 0.9"><title>{q["id"]} side-quest</title></circle>')
        if q["id"] in L.subs_for:
            # week substitute for a held station: a solid Sun ring inside the dot (explained in the map key)
            o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(R_DOT - 0.9)}" fill="{SUN}" fill-opacity="0.22" '
                     f'stroke="{SUN}" stroke-width="0.9"><title>{q["id"]}: week substitute for station '
                     f'{ep_no_id(L.subs_for[q["id"]])} while it is held</title></circle>')
        if seasonal(q):
            # season glyph inside the dot, under the number
            o.append(text(x, y + 0.15, CODES[q["id"]], size=FS, weight=600, fill=MIST, anchor="middle"))
            o.append(draw_season(x, y + 2.75, 0.82, bg=False))
        else:
            o.append(text(x, y + 1.15, CODES[q["id"]], size=FS, weight=600, fill=MIST, anchor="middle"))
        if q.get("status", "prepared") != "prepared":
            o.append(draw_status(x + 4.3, y - 4.3, q["status"], r=1.4))
    # ownership tag: "from N" in a small Sun disc, the colour of the station's number badge
    tx, ty = c["tag"]
    o.append(f'<circle cx="{f(tx)}" cy="{f(ty)}" r="{f(R_TAG)}" fill="{SUN}" fill-opacity="0.3" stroke="{INK}" '
             f'stroke-width="0.4"><title>side-quests of station {ep_no_id(c["station"])}</title></circle>')
    o.append(text(tx, ty - 0.75, tr("tag.from", "from"), size=FS, weight=500, anchor="middle"))
    o.append(text(tx, ty + 3.05, str(ep_no_id(c["station"])), size=FS * 1.1, weight=800, anchor="middle"))
    o.append('</g>')
    return "".join(o)


def draw_rest(r):
    o = ['<g class="rest-stop">']
    o.append(draw_bench(r["x"], r["y"]))
    if r["before"] is None:
        # Coil waits at the last rest stop: the trail it started ends with it (closes the story loop)
        cw = 13.5
        side = -r["side"]
        cx = r["x"] + (12.0 if side > 0 else -12.0 - cw)
        o.append(use("coil-wait", cx, r["y"] + 3.6 - cw * 80 / 120 + 0.6, cw, cw * 80 / 120))
    o.append(f'<text x="{f(r["tx"])}" y="{f(r["ty"])}" font-size="{f(FS)}" text-anchor="middle" stroke="#fff" '
             f'stroke-width="0.9" paint-order="stroke" stroke-linejoin="round">'
             f'<tspan font-weight="700" fill="{INK}">{esc(tr("rest.label", "rest stop"))}</tspan>'
             f'<tspan font-weight="500" fill="{MIST}"> · {esc(r["wtxt"])}</tspan></text>')
    o.append('</g>')
    return "".join(o)


def draw_label(lb):
    x, y = lb["x"], lb["y"]
    col = ARC_COLOUR[lb["arc"]]
    n = len(lb["lines"])
    h = 5.8 + 3.5 * n + 1.4
    top = y - 6.3
    o = ['<g class="arc-label">']
    o.append(f'<rect x="{f(x - 1.4)}" y="{f(top)}" width="{f(lb["w"] + 2.8)}" height="{f(h)}" rx="2.2" '
             f'fill="#fff" fill-opacity="0.92" stroke="{col}" stroke-width="0.4"/>')
    o.append(use(f"arc-{lb['arc']}", x - 0.4, top + 0.6, 6.0))
    o.append(text(x + 6.6, top + 4.9, lb["name"], size=FS * 1.12, weight=800, fill=PLUM))
    for i, ln in enumerate(lb["lines"]):
        o.append(text(x, top + 8.8 + 3.5 * i, ln, weight=500))
    o.append('</g>')
    return "".join(o)


def draw_cast(L):
    x0, y0, x1, y1 = L.cast_box
    ground = y1
    size = min(40.0, (y1 - y0) / 0.93)
    names = ["ines-stand", "mira-stand", "pia-stand", "teo-point"]
    o = ['<g class="cast">']
    o.append(f'<ellipse cx="{f((x0 + x1) / 2)}" cy="{f(ground - 0.8)}" rx="{f((x1 - x0) / 2)}" ry="1.6" fill="{MIST}" fill-opacity="0.12"/>')
    step = (x1 - x0 - size * 0.42) / (len(names) - 1)
    for i, n in enumerate(names):
        cx = x0 + size * 0.21 + i * step
        o.append(use(n, cx - size / 2, ground - size * 0.985, size))
    o.append('</g>')
    # Coil at the trail start (pass 1, slot 0)
    cw = 34.0
    ch = cw * 80 / 120
    cx, cy = L.x0, L.pass_y[0]
    o.append(use("coil-trail", cx - cw / 2 - 2, cy - ch / 2 - 2, cw, ch))
    o.append(text(cx - 6, cy + ch / 2 + 2.5, tr("cast.start", "start here"), weight=700, fill=INK, anchor="middle"))
    return "".join(o)


def draw_title(L, as_of, counts):
    x0, y0, x1, y1 = L.title_box
    w = x1 - x0
    o = ['<g class="title-block">']
    o.append(f'<rect x="{f(x0)}" y="{f(y0)}" width="{f(w)}" height="{f(y1 - y0)}" rx="3" fill="#fff" '
             f'stroke="{INK}" stroke-width="0.6"/>')
    px = x0 + 4.5
    over = any(q.get("over_cap") for q in L.sq)
    if over and L.subs:
        problem("map key: only one extra row fits (over-cap and held-substitute rows both needed)")
    oc = over or bool(L.subs)  # extra key row: tighten the rhythm above it by 2.9 mm
    y = y0 + 10.2
    big = 8.6
    t1, t2 = tr("block.title1", "The Spindle Street"), tr("block.title2", "Discovery Trail")
    if TR["locale"] and max(text_w(t1, big, 800), text_w(t2, big, 800)) > x1 - 1.5 - px:
        problem("title block: the map title runs out of the box")
    o.append(text(px, y, tr("block.title1", "The Spindle Street"), size=big, weight=800, fill=INK))
    y += big * 1.05
    o.append(text(px, y, tr("block.title2", "Discovery Trail"), size=big, weight=800, fill=PLUM))
    y += 5.6
    sub = tr("block.subtitle", "One year, 36 adventures: from the Hum Room up to the rooftop.")
    if text_w(sub, FS, 500) > x1 - px - 1.5:
        problem("title block: subtitle overflows the box")
    o.append(text(px, y, sub, size=FS, weight=500, fill=MIST))
    # instruction in a Sun-edged box
    y += 2.7 if oc else 3.0
    lines = wrap(tr("block.instruction", "After each adventure, draw what you found in its circle, then colour the trail to the next one."),
                 w - 13, 10.5 * PT, 700)
    bh = 3.0 + 4.6 * len(lines)
    o.append(f'<rect x="{f(px - 1.5)}" y="{f(y)}" width="{f(w - 6)}" height="{f(bh)}" rx="2" fill="{SUN}" '
             f'fill-opacity="0.16" stroke="{SUN}" stroke-width="0.5"/>')
    o.append(use("prop-pencil", px - 0.5, y + bh / 2 - 3.8, 7.6))  # a blunt drawing pencil (judge F: no sharp-tool imagery)
    ty = y + 5.0
    for ln in lines:
        o.append(text(px + 7.5, ty, ln, size=10.5 * PT, weight=700))
        ty += 4.6
    y += bh + (3.4 if oc else 4.4)
    # legend
    o.append(text(px, y, tr("key.head", "MAP KEY"), size=FS, weight=800, fill=PLUM, extra=' letter-spacing="0.4"'))
    y += 4.7 if oc else 5.2
    col2 = px + w / 2 - 2
    # row 1: bands
    o.append(use("icon-band-6-8", px - 0.6, y - 4.6, 6.6))
    a68, a912 = tr("key.ages68", "ages 6–8"), tr("key.ages912", "ages 9–12")
    o.append(text(px + 6.6, y, a68))
    if px + 6.6 + text_w(a68, FS) > px + 21 - 0.6:
        problem("map key: 'ages 6–8' runs into the 9–12 icon")
    o.append(use("icon-band-9-12", px + 21, y - 4.6, 6.6))
    o.append(text(px + 28.0, y, a912))
    # four statuses packed left to right after the bands, measured so they stay inside the box
    sx = px + 28.0 + text_w(a912, FS) + 2.6
    for st in STATUS:
        lab = tr(f"status.{st}", st)
        o.append(draw_status(sx + 1.75, y - 1.1, st))
        o.append(text(sx + 4.3, y, lab))
        sx += 4.3 + text_w(lab, FS) + 2.0
    if sx - 2.0 > x1 - 1.5:
        problem("map key: status row overflows the title block")
    y += 6.3 if oc else 6.8
    # row 2: difficulty
    o.append(use("icon-difficulty-1", px - 0.6, y - 5.8, 9.4))
    easy = tr("key.easy", "easy")
    o.append(text(px + 9.4, y, easy))
    if px + 9.4 + text_w(easy, FS) > px + 17.5 + 0.8:
        problem("map key: 'easy' runs into the next difficulty icon")
    o.append(use("icon-difficulty-2", px + 17.5, y - 5.8, 9.4))
    o.append(use("icon-difficulty-3", px + 27, y - 5.8, 9.4))
    o.append(text(px + 36.8, y, tr("key.harder", "harder")))
    if px + 36.8 + text_w(tr("key.harder", "harder"), FS) > col2 - 0.6:
        problem("map key: 'harder' runs into the season key")
    # season glyph (moved here; "held" now sits with built / prepared in row 1)
    o.append(draw_season(col2 + 2.2, y - 2.4, 1.05, bg=False))
    s1, s2, s3 = tr("key.season", "season:"), tr("key.season2", " do it when the weather"), tr("key.season3", "fits (or at a later rest stop)")
    o.append(f'<text x="{f(col2 + 5.8)}" y="{f(y - 2.6)}" font-size="{f(FS)}"><tspan font-weight="700" fill="{INK}">{esc(s1)}</tspan>'
             f'<tspan font-weight="500" fill="{INK}">{esc(s2)}</tspan></text>')
    o.append(text(col2 + 5.8, y + 1.1, s3, weight=500, fill=MIST))
    if TR["locale"] and max(text_w(s1, FS, 700) + text_w(s2, FS, 500), text_w(s3, FS, 500)) > x1 - 1.5 - (col2 + 5.8):
        problem("map key: the season key overflows the title block")
    y += 8.6 if oc else 9.6
    # row 3: side-quest dot and rest stop
    kr = R_DOT - 0.9 if oc else R_DOT  # a slightly smaller key dot leaves room for the extra row below
    o.append(f'<circle cx="{f(px + 5)}" cy="{f(y - 1.2)}" r="{f(kr)}" fill="#fff" stroke="{MIST}" '
             f'stroke-width="0.45" stroke-dasharray="1.3 0.9"/>')
    o.append(text(px + 5, y, "MS+1", weight=600, fill=MIST, anchor="middle"))
    k1, k2 = tr("key.sidequest", "side-quest"), tr("key.from", "“from 1”: its station")
    o.append(text(px + 12.5, y - 1.8, k1, weight=700))
    o.append(text(px + 12.5, y + 1.9, k2, weight=500, fill=MIST))
    if TR["locale"] and max(text_w(k1, FS, 700), text_w(k2, FS, 500)) > col2 - 3.5 - (px + 12.5):
        problem("map key: the side-quest key runs into the rest-stop key")
    o.append(draw_bench(col2 + 2.0, y - 0.6, 0.85))
    r1, r2, r3 = tr("rest.label", "rest stop"), tr("key.rest2", "(catch up, repeat,"), tr("key.rest3", "side-quest or seasonal stop)")
    o.append(text(col2 + 11.5, y - 3.2, r1, weight=700))
    o.append(text(col2 + 11.5, y + 0.4, r2, weight=500, fill=MIST))
    o.append(text(col2 + 11.5, y + 4.0, r3, weight=500, fill=MIST))
    if TR["locale"] and max(text_w(r1, FS, 700), text_w(r2, FS, 500), text_w(r3, FS, 500)) > x1 - 1.5 - (col2 + 11.5):
        problem("map key: the rest-stop key overflows the title block")
    y += 9.2
    # row 4: side-quest not shippable until re-planned (judge K, SET round 3): one compact line
    if L.subs:
        # row 4: a held station's week substitute (judges D/H, MAP round 5): held badge + Sun pill, one line
        y = y1 - 1.6 - 4.0
        sid = sorted(L.subs, key=IDS.journey_key)[0]   # was: the first id as a string (id rename, 2026-11-26)
        qn = str(ep_no_id(L.subs[sid]))
        o.append(draw_status(px + 1.75, y - 1.1, "held"))
        sw = sub_w(L.subs[sid])
        o.append(draw_sub_dot(px + 4.3 + sw / 2, y - 1.4, L.subs[sid], sid))
        lab = tr("key.held", "held:")
        rest = tr("key.held2", " do side-quest {n} that week instead (solid-rim dot)").replace("{n}", qn)
        tx = px + 4.3 + sw + 1.4
        o.append(f'<text x="{f(tx)}" y="{f(y)}" font-size="{f(FS)}"><tspan font-weight="700" fill="{INK}">{lab}</tspan>'
                 f'<tspan font-weight="500" fill="{INK}">{esc(rest)}</tspan></text>')
        if tx + text_w(lab, FS, 700) + text_w(rest, FS, 500) > x1 - 1.5:
            problem("map key: substitute row overflows the title block")
        y += 4.0
    elif oc:
        # baseline 4 mm above the status line, which sits 1.6 mm above the box edge in this layout
        y = y1 - 1.6 - 4.0
        o.append(f'<circle cx="{f(px + 1.8)}" cy="{f(y - 1.1)}" r="1.7" fill="{OVER_FILL}" stroke="{MIST}" '
                 f'stroke-width="0.4" stroke-dasharray="0.8 0.6"/>')
        lab = tr("key.grey", "grey:")
        rest = tr("key.grey2", " side-quest not shippable until re-planned (over 90 g / 5 h cap)")
        o.append(f'<text x="{f(px + 4.6)}" y="{f(y)}" font-size="{f(FS)}"><tspan font-weight="700" fill="{INK}">{lab}</tspan>'
                 f'<tspan font-weight="500" fill="{MIST}">{esc(rest) if TR["locale"] else rest}</tspan></text>')
        if px + 4.6 + text_w(lab, FS, 700) + text_w(rest, FS, 500) > x1 - 1.5:
            problem("map key: over-cap row overflows the title block")
        y += 4.0
    built = counts.get("built", 0)
    line = (tr("block.status", "Status {date}: {built} built, {passed} passed, {prepared} prepared, {held} held. Messy is fine!")
            .replace("{date}", as_of).replace("{built}", str(built)).replace("{passed}", str(counts.get('passed', 0)))
            .replace("{prepared}", str(counts.get('prepared', 0))).replace("{held}", str(counts.get('held', 0))))
    if text_w(line, FS, 500) > x1 - px - 1.5:
        problem("status line overflows the title block")
    if sum(counts.values()) != 36 or set(counts) - set(STATUS):
        sys.exit(f"station status counts must cover 36 stations with known statuses: {counts}")
    o.append(text(px, min(y, y1 - (1.6 if oc else 2.3)), line, weight=500, fill=MIST))
    o.append('</g>')
    return "".join(o), y


def draw_code_legend():
    """Topic codes (design/TOPIC_CODES.md, human-approved 2026-11-26): one line in the bottom page margin."""
    TOP = [("MC", "machines"), ("FL", "water"), ("OP", "light"), ("AC", "sound"), ("EM", "magnets"), ("DY", "motion"),
           ("CH", "kitchen chemistry"), ("BI", "living things"), ("PL", "earth and sky"), ("MA", "shapes and chance"),
           ("MS", "measuring"), ("LO", "logic and codes")]
    TOP = [(a, tr(f"topic.{a}", b)) for a, b in TOP]
    head, tail = tr("legend.head", "TOPIC CODES"), tr("legend.tail", "(MC-1: adventure; MC+1: side-quest)")
    runs = (f'<tspan font-weight="800" fill="{PLUM}">{esc(head)} </tspan>' + " · ".join(
        f'<tspan font-weight="800" fill="{INK}">{a}</tspan><tspan font-weight="500" fill="{INK}"> {esc(b)}</tspan>' for a, b in TOP)
        + f'<tspan font-weight="500" fill="{MIST}">  {esc(tail)}</tspan>')
    plain = head + " " + " · ".join(f"{a} {b}" for a, b in TOP) + "  " + tail
    if text_w(plain, FS, 600) > W - 2 * M and TR["locale"]:
        # a locale whose topic names (glossary rows topic.*) do not fit one line: two lines in the bottom margin, the
        # second where the English line is, the first 3.6 mm above it (clear of the bottom row of stations)
        def tsp(pairs):
            return " · ".join(f'<tspan font-weight="800" fill="{INK}">{a}</tspan><tspan font-weight="500" fill="{INK}"> {esc(b)}</tspan>'
                              for a, b in pairs)
        l1 = f'<tspan font-weight="800" fill="{PLUM}">{esc(head)} </tspan>' + tsp(TOP[:6])
        l2 = tsp(TOP[6:]) + f'<tspan font-weight="500" fill="{MIST}">  {esc(tail)}</tspan>'
        p1 = head + " " + " · ".join(f"{a} {b}" for a, b in TOP[:6])
        p2 = " · ".join(f"{a} {b}" for a, b in TOP[6:]) + "  " + tail
        for p in (p1, p2):
            if text_w(p, FS, 600) > W - 2 * M:
                problem("topic-code legend overflows the page width (two lines)")
        return (f'<text class="code-legend" x="{f(W / 2)}" y="{f(H - 7.8)}" font-size="{f(FS)}" text-anchor="middle">{l1}</text>'
                f'<text class="code-legend" x="{f(W / 2)}" y="{f(H - 4.2)}" font-size="{f(FS)}" text-anchor="middle">{l2}</text>')
    if text_w(plain, FS, 600) > W - 2 * M:
        problem("topic-code legend overflows the page width")
    return f'<text class="code-legend" x="{f(W / 2)}" y="{f(H - 4.2)}" font-size="{f(FS)}" text-anchor="middle">{runs}</text>'


def wrap(s, width, size, weight):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if text_w(t, size, weight) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    return lines


# ---------- checks ----------
def check(L, title_bottom):
    probs = []
    shapes = []  # (kind, id, geometry)
    for s in L.st:
        x, y, _, _ = L.pos[s["id"]]
        g = Point(x, y).buffer(R_STAMP + 3.0)
        shapes.append(("station", s["id"], g))
    for c in L.clusters:
        for q in c["quests"]:
            shapes.append(("dot", q["id"], Point(*q["_xy"]).buffer(R_DOT)))
    for r in L.rests:
        shapes.append(("rest", r["after"], box(*r["box"])))
    for lb in L.labels:
        shapes.append(("label", lb["arc"], box(lb["x"] - 1.4, lb["y"] - 6.3, lb["x"] + lb["w"] + 1.4, lb["y"] - 6.3 + 6.6 + 3.5 * len(lb["lines"]))))
    for sid in SEASON_NOTE:
        if sid in L.pos:
            shapes.append(("note", sid, box(*note_box(L, sid))))
    shapes.append(("title", "title", box(*L.title_box)))
    shapes.append(("cast", "cast", box(*L.cast_box)))
    frame = box(M, M, W - M, H - M)
    for k, i, g in shapes:
        if not frame.contains(g):
            probs.append(f"outside margins: {k} {i}")
    for a in range(len(shapes)):
        for b in range(a + 1, len(shapes)):
            ka, ia, ga = shapes[a]
            kb, ib, gb = shapes[b]
            if ga.intersection(gb).area > 0.05:
                probs.append(f"overlap: {ka} {ia} / {kb} {ib}")
    if title_bottom > L.title_box[3] + 0.5:
        probs.append("title block content overflows")
    ids = {s["id"] for s in L.st} | {q["id"] for q in L.sq}
    if len(L.st) != 36 or len(L.sq) != 62:
        probs.append(f"expected 36 core + 62 side-quests, got {len(L.st)} + {len(L.sq)}")
    return probs


# ---------- main ----------
def build(stations_path, out_path, as_of):
    data = _norm_statuses(yaml.safe_load(open(stations_path, encoding="utf-8")))
    arcs = load_arcs()
    L = Layout(data)
    L.plan_rests()
    L.plan_detours()
    L.plan_clusters(True)
    L.plan_clusters(False)
    L.plan_labels(arcs)
    plan_stems_tags(L, trail_segments(L))
    regs = regions(L)
    counts = {}
    for s in L.st:
        counts[s.get("status", "prepared")] = counts.get(s.get("status", "prepared"), 0) + 1
    o = [f'<?xml version="1.0" encoding="UTF-8"?>\n'
         f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
         f'width="420mm" height="297mm" viewBox="0 0 420 297" font-family="{FONT}">']
    o.append(f'<title>{esc(tr("doc.title", "The Spindle Street Discovery Trail"))}</title>')
    o.append(f'<desc>Journey map, generated by tools/build_map.py from content/map/stations.yaml ({as_of}).</desc>')
    o.append(defs())
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{PAPER}"/>')
    # regions
    o.append('<g class="regions">')
    for a, g in sorted(regs.items()):
        d = poly_path(g)
        col = ARC_COLOUR[a]
        o.append(f'<path d="{d}" fill="{col}" fill-opacity="0.07" fill-rule="evenodd"/>')
        o.append(f'<path d="{d}" fill="url(#hatch-{a})" fill-rule="evenodd"/>')
        o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="0.5" stroke-opacity="0.8" '
                 f'stroke-dasharray="2.2 1.2"/>')
    o.append('</g>')
    # trail (each segment its own path, so the child colours one at a time)
    o.append('<g class="trail" fill="none" stroke-linecap="round">')
    segs = trail_segments(L)
    for sid, d in segs:
        o.append(f'<path d="{d}" stroke="{MIST}" stroke-width="5.0"/>')
    for sid, d in segs:
        o.append(f'<path class="segment" data-from="{sid}" d="{d}" stroke="#f3f4f6" stroke-width="4.1"/>')
    for sid, d in segs:
        o.append(f'<path d="{d}" stroke="#fff" stroke-width="0.6" stroke-dasharray="0.1 2.6" stroke-opacity="0.9"/>')
    o.append('</g>')
    for lb in L.labels:
        o.append(draw_label(lb))
    for c in L.clusters:
        o.append(draw_cluster(L, c))
    for r in L.rests:
        o.append(draw_rest(r))
    for s in L.st:
        o.append(draw_station(L, s))
    o.append(draw_cast(L))
    o.append(draw_code_legend())
    tb, tb_bottom = draw_title(L, as_of, counts)
    o.append(tb)
    o.append('</svg>\n')
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    open(out_path, "w", encoding="utf-8").write("\n".join(o))
    return L, check(L, tb_bottom)


def load_locale(locale):
    reg = yaml.safe_load(open(os.path.join(ROOT, "locales", "locales.yaml"), encoding="utf-8"))["locales"]
    if locale not in reg:
        sys.exit(f"unknown locale {locale}")
    lang = reg[locale]["lang"]
    TR["locale"] = locale
    p = os.path.join(ROOT, "locales", lang, "map.yaml")
    d = yaml.safe_load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    TR["units"] = {u["id"]: u for u in (d or {}).get("units", [])}
    if reg[locale].get("edition") == "variant":   # en-US: the English master through the word table
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import l10n
        TR["words"] = l10n.word_table((yaml.safe_load(open(os.path.join(ROOT, "locales", lang, "shared.yaml"), encoding="utf-8")) or {}).get("words"))


SPLIT_STRINGS = {   # the two-sheet version's marks (tools/map_split.py)
    "split.cut": "cut here",
    "split.tape": "tape here: lay the other sheet on this strip",
    "split.sheet1": "sheet 1 of 2: left half",
    "split.sheet2": "sheet 2 of 2: right half",
}


def write_catalog(L):
    """locales/_catalog/map.yaml: every visible string of the English map (generated; never edited). Station and
    side-quest titles of all 98 experiments are included, so a language file can fix every title in advance."""
    data = yaml.safe_load(open(os.path.join(ROOT, "content", "map", "stations.yaml"), encoding="utf-8"))
    for q in data["stations"] + data["side_quests"]:
        t = q.get("title")
        if not t:   # side-quests: the title in the spec's front matter
            m = re.search(r'^title:\s*"?(.*?)"?\s*$', open(os.path.join(ROOT, "experiments", q["id"], "spec.md"), encoding="utf-8").read(), re.M)
            t = m.group(1)
        TR["used"].setdefault(f"title.{q['id']}", t)
    for uid, src in SPLIT_STRINGS.items():   # printed by tools/map_split.py on the two-sheet version
        TR["used"].setdefault(uid, src)
    def kind(uid):
        return uid.split(".")[0]
    order = lambda uid: (["doc", "block", "key", "status", "legend", "topic", "place", "theme", "rest", "tag", "cast",
                          "season", "split", "short", "title"].index(kind(uid)) if kind(uid) in ("doc", "block", "key", "status", "legend", "topic", "place", "theme", "rest", "tag", "cast", "season", "split", "short", "title") else 99,
                         IDS.journey_key(uid.split(".", 1)[1]) if kind(uid) in ("title", "short") else (0, uid), uid)
    units = [{"id": u, "kind": kind(u), "src": TR["used"][u]} for u in sorted(TR["used"], key=order)]
    out = os.path.join(ROOT, "locales", "_catalog", "map.yaml")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("# GENERATED by tools/build_map.py --catalog: every visible string of the English journey map, with its id.\n"
                 "# Never edit; translate in locales/<lang>/map.yaml (id, src, tgt). title.<id>: all 98 titles (the map shows\n"
                 "# the 36 Core ones on the station rims; short.<id> replaces a title that is too long for the rim).\n")
        yaml.safe_dump({"units": units}, fh, allow_unicode=True, sort_keys=False, width=200)
    print(f"catalog {os.path.relpath(out, ROOT)}: {len(units)} strings")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stations", default=os.path.join(ROOT, "content", "map", "stations.yaml"))
    ap.add_argument("--out", default=os.path.join(ROOT, "content", "map", "journey_map.svg"))
    ap.add_argument("--png", default="")
    ap.add_argument("--grey", default="")
    ap.add_argument("--width-px", type=int, default=3300)
    ap.add_argument("--as-of", default=dt.date.today().isoformat())
    ap.add_argument("--locale", default="", help="it-IT, fr-FR, es-ES, de-DE or en-US: every visible string from locales/<lang>/map.yaml")
    ap.add_argument("--catalog", action="store_true", help="also write locales/_catalog/map.yaml (every visible English string, with its id)")
    ap.add_argument("--min-pt", type=float, default=0.0, help="report text that prints under this size (pt) at --print-scale")
    ap.add_argument("--print-scale", type=float, default=1.0, help="scale of the printed sheet against the A3 SVG (tabloid: 0.94)")
    ap.add_argument("--fs-pt", type=float, default=0.0, help="smallest text size in pt (default 9.3; read at import, see FS)")
    a = ap.parse_args()
    if a.locale:
        load_locale(a.locale)
    L, probs = build(a.stations, a.out, a.as_of)
    if a.catalog:
        write_catalog(L)
    if a.locale:
        probs = probs + TR["problems"]
        miss = sorted(set(TR["missing"]))
        if miss:
            probs.append(f"untranslated map strings (English shown): {len(miss)}: " + ", ".join(miss[:15]) + (" …" if len(miss) > 15 else ""))
    print(f"wrote {a.out}: {len(L.st)} stations, {len(L.sq)} side-quests, {len(L.rests)} rest stops")
    if a.min_pt:   # smallest visible text as printed (font-size in mm in the SVG, x the sheet scale)
        svg = re.sub(r"<title>.*?</title>|<desc>.*?</desc>", "", open(a.out, encoding="utf-8").read(), flags=re.S)
        sizes = [float(v) for v in re.findall(r'<text\b[^>]*font-size="([\d.]+)"', svg)]
        small = min(sizes) / PT * a.print_scale
        print(f"smallest text: {small:.2f} pt printed (scale {a.print_scale:g})")
        if small < a.min_pt - 1e-6:
            probs.append(f"smallest text {small:.2f} pt is under {a.min_pt:g} pt at scale {a.print_scale:g}")
    for p in probs:
        print("CHECK", p)
    if a.png:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import render
        os.makedirs(os.path.dirname(os.path.abspath(a.png)), exist_ok=True)
        render.svg_to_png(a.out, a.png, a.width_px)
        print("png", a.png)
        if a.grey:
            from PIL import Image
            Image.open(a.png).convert("L").save(a.grey)
            print("grey", a.grey)
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
