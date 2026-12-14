# Fit-gauge coupon: print notes (Week 1, rule 28)

The coupon is three strips. Each one is a "find-your-fit ladder" of seven holes for one bought object.

| part | file | size (mm) | filament | orientation | layer | infill | est. time | est. grams |
|---|---|---|---|---|---|---|---|---|
| marble ladder | `out/coupon_marble.stl` / `.3mf` | 159 × 30 × 4 | PLA | flat, labels up | 0.20 mm | 15 % (stock) | 0.42 h | 11.5 g |
| straw ladder | `out/coupon_straw.stl` / `.3mf` | 110 × 30 × 4 | PLA | flat, labels up | 0.20 mm | 15 % | 0.37 h | 9.6 g |
| syringe ladder | `out/coupon_syringe.stl` / `.3mf` | 166 × 30 × 4 | PLA | flat, labels up | 0.20 mm | 15 % | 0.43 h | 11.8 g |
| **total** | | | | | | | **≈ 1.2 h** | **≈ 33 g** (volume model revised 2026-10-27, per-strip rows re-run with `tools/check_mesh.py` by fx1-13: 11.5 + 9.6 + 11.8 = 32.9 g, 1.22 h; the earlier model gave ≈ 1.0 h, 26 g) |

The times and grams are estimates from `tools/check_mesh.py` (volume-based). Your slicer's own estimate is the reference.

## Why ladders instead of three fixed holes
The nominal sizes of the household objects disagree between sources (rule 9). We do not build on any single figure:
- **Marbles:** usually sold as "5/8 in (16 mm)". One seller calls 5/8 in "15 mm nominal", with real marbles ranging from just over ½ in to just under ¾ in.
- **Straws:** 5 mm, 6 mm and 8 mm are each called "standard" by different retailers.
- **10 ml syringe barrels:** published outer diameters run from 15.96 mm (one plastic line) to 17.2 mm (a research supplement table), depending on brand.

The sources are in `research/url_ledger.csv` (U4.6 rows).

Each ladder measures the object **and** your printer at once.
- **Marble:** holes 15.0 to 16.8 mm in 0.3 mm steps.
- **Straw:** holes 4.5 to 9.0 mm in 0.75 mm steps.
- **10 ml syringe barrel:** holes 15.2 to 18.2 mm in 0.5 mm steps.

The fit classes of rule 25 come straight from your result. Find **the smallest hole the object slides through without pushing**. That hole is your *free fit* (+0.35 to +0.50 mm class). One hole smaller is your *location fit*. Two holes smaller is your *press fit*: push firmly, and use it only where the booklet says "press".

## How episodes use the result
Every printed part that holds a bought object comes in **S / M / L** variants of the receiving bore, one ladder step apart. The booklet's BOM box says which ladder number maps to which variant. Each such part also has an adjustable feature (a slot or a tape shim) for the in-between case.

Write your three numbers on the back of the Week 1 page: **marble #__, straw #__, syringe #__**.

## Grown-up check (the coupon is printed and tested by the grown-up)
- **Who handles what:** the grown-up prints the three strips and does the test. The marble, straw and syringe barrel are the grown-up's test objects: the marble is a small part (choking hazard), so it stays in the grown-up's hand and goes straight back into a closed container. Children may watch, and may hold the printed strips (each is 110–166 mm long).
- **Younger children in the house:** keep the marble and any cut straw pieces away from children under 3; put them away before the session.
- **Printer:** print in a ventilated room, away from children; the printer is the only mains device; remove any stringing or sharp first-layer lip before anyone handles the strips.
- **Syringe:** use only the empty barrel of a new 10 ml oral (needle-free) syringe; never a needle.
- **Session:** about 10 minutes; write the three numbers on the back of the Week 1 page.

## Printer notes
- Standard PLA profile on all four reference printers (`print/compatibility.md`).
- No supports, no brim, no overhang above 45°, no bridges.
- The labels are debossed 0.6 mm into the top face.
- Each strip fits the 170 mm envelope.

## Licence
Original design. Apache-2.0, The StemJourney contributors. No outside geometry was used.
