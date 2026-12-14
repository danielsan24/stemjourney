#!/usr/bin/env python3
"""Tests for tools/check_stations.py: the Q-032 bug and the gaps an independent reviewer found (2026-12-01).
  P=.venv/bin/python; $P tools/test_check_stations.py      exits 1 if any check fails.
Every example is for FL-4 (circle 10, trail to 11). A new way to get a number wrong goes here first."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_stations as c  # noqa: E402

GOOD = "In circle 10 on your map, draw a pump. Then colour Coil's trail to circle 11. "
WRONG = [GOOD + x for x in (
    "Circle no. 12 is next.", "Circle number 12 is next.", "Kreis Nr. 12.", "Dans le cercle n° 12.", "The 12th circle.",
    "Im 12. Kreis.", "Circles 12 and 13.", "Circles 10 and 13.", "Station 12 is complete.", "¡El 12 es tuyo!", "Circle twelve is yours!",
    "Look at cir­cle 12.", "Look at cir-\ncle 12.", "Follow the path to 13.", "Segui il percorso fino al 13.",
    "Suis le sentier jusqu'au 13.", "Sigue el sendero hasta el 13.", "Der Weg bis 13.", "Colour the trail to 11 and then 13.",
    "Colour the trail, all the way past the bridge, the river, the garden and the old stone tower, up to 13.",
    "11 is yours!")] + [
    "In circle 12 on your map, draw a pump. Then colour Coil's trail to circle 13.",       # week numbers, as in Q-032
    "In circle 10 on your map, draw a pump.",                                                # no trail
    "Colour Coil's trail to circle 11.",                                                     # no circle
    "In circle 10 draw a pump. Then colour the trail from circle 11 to circle 10."]          # backwards
RIGHT = [GOOD, GOOD + "Kreis Nummer 10.", GOOD + "Cerchio n. 10.", GOOD + "Draw a circle 60 mm wide.", GOOD + "Ein Kreis 5 cm.",
    GOOD + "Leave a trail 30 cm long.",
    "In circle 10 draw a pump. Colour the trail from circle 10 to circle 11.",
    "In circle 10 draw a pump. Colour to circle 11 along Coil's trail.", "In circle 10 draw a pump. Follow the path to circle 11.",
    "In circle 10 draw a pump. Colour Coil's trail (9–12: in blue) to circle 11.",
    "In circle 10 draw a pump. Colour the trail on Spindle St. to circle 11.",
    "Coil's trail is ready, so draw in circle 10. Then follow it to circle 11.",
    "Mal in Kreis 10 deiner Karte. Dann Coils Spur bis Kreis 11 ausmalen.",
    "Nel cerchio 10 della mappa disegna. Colora la scia di Coil fino al cerchio 11.",
    "Dans le cercle 10 de ta carte. Colorie le chemin de Coil jusqu'au 11.",
    "En el círculo 10 de tu mapa. Colorea el rastro de Coil hasta el círculo 11."]
bad = 0


def expect(name, failures, want_fail):
    global bad
    if bool(failures) != want_fail:
        bad += 1
        print(f"WRONG: {'missed' if want_fail else 'false alarm'}: {name!r} {failures}")


assert c.wanted("FL-4") == (10, 11)
for t in WRONG:
    expect(t, c.check_text("FL-4", t, "t"), True)
for t in RIGHT:
    expect(t, c.check_text("FL-4", t, "t"), False)
expect("other page, wrong circle by the map", c.check_text("FL-4", "Find circle 12 on your map.", "t", need=False, earlier=True, map_page=False), True)
expect("other page, not the map", c.check_text("FL-4", "Circle 3 things that float.", "t", need=False, earlier=True, map_page=False), False)
expect("plan: only the trail", c.check_text("FL-4", "Coil's trail goes to circle 11.", "t", need=False), False)
expect("plan: wrong trail", c.check_text("FL-4", "mark the map: circle 10, then Coil's trail to 12", "t", need=False), True)
expect("description: an earlier circle", c.check_text("FL-4", "The map: circle 9 is marked; circle 10 shows a pump.", "t", need=False, earlier=True), False)


def svg(nums, wrap="{}"):
    return "".join(f"<text x='1'>{wrap.format(n)}</text>" for n in nums)


expect("drawing 8 to 11", c.check_drawing("FL-4", svg([8, 9, 10, 11]), "d"), False)
expect("drawing up to 13", c.check_drawing("FL-4", svg(range(1, 14)), "d"), True)
expect("drawing with a gap", c.check_drawing("FL-4", svg([6, 8, 9, 10, 11]), "d"), True)
expect("drawing with 13 in a tspan", c.check_drawing("FL-4", svg([10, 11, 13], "<tspan>{}</tspan>"), "d"), True)
total = len(WRONG) + len(RIGHT) + 9
print(f"{total - bad}/{total} checks passed")
sys.exit(1 if bad else 0)
