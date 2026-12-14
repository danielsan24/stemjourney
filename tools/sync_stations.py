#!/usr/bin/env python3
"""Copy each experiment's status (experiments/<id>/status.json) into content/map/stations.yaml.
The status word may hold spaces ("in progress"); tools/build_map.py STATUS_ALIAS accepts every word written here."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "content", "map", "stations.yaml"); s = open(p).read()
def st(e):
    try:
        return json.load(open(os.path.join(ROOT, "experiments", e, "status.json"))).get("status", "prepared")
    except Exception:
        return "prepared"
# Changed by hand in the id rename (2026-11-26): ids are matched with tools/ids.py (Core MC-1, Optional MC+1).
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ids as IDS
s = re.sub(r"\{id: (" + IDS.pattern() + r")(.*?)status: [\w -]+?\}", lambda m: "{id: %s%sstatus: %s}" % (m.group(1), m.group(2), st(m.group(1))), s)
open(p, "w").write(s); print("stations synced")
