# PTFE entry plate (top panel), 2026-11-29, CAD hub

The 9 PTFE tubes (4 mm OD, one per tool) come down from the drybox buffer box on the wire deck and pass through the top panel here. They **slide** through the plate as the gantry moves (about 280 mm of travel), so the holes are plain 5.0 mm with 45° flares on both outer faces and small chamfers where the plates meet.

![section](ptfe_entry_section.png)

## Position (settled with the drybox thread)
- Slot centre: **printer X 202, Y 200** (model X 127, Y 125), i.e. centred over the 8 docks (nozzle X 55..349) and under the buffer box's entry comb (rack x 352.5, deck depth 276).
- Hole i feeds tool Ti, T0 on the left: printer X 170, 178, 186, 194, 202, 210, 218, 226, 234. Hole 8 (X 234) is the spare for T8. The small dimple on the top plate marks the T0 end.
- From the frame: the slot centre is **280 mm from the left frame outer face** (X -78) and **238 mm from the front frame outer face** (Y -38). Measure from the frame, not the panel edge, because the top panel isn't sourced yet.
- The buffer's comb sits about 82 mm above the panel, over one wire opening. The wire grid's phase isn't measured, so the tubes may lean up to about 15 mm in X across that gap. That's fine.

## Panel cut (3 mm acrylic)
- Obround slot **80 x 14 mm**, long side left-right, centred on the slot centre.
- 2x **3.4 mm** holes, 46 mm each side of the centre along the slot axis (92 mm apart).
- `ptfe_entry_acrylic_cut_volume.step` is the cut as a solid, in the local frame below.

## Parts
| Part | Size | Print | Notes |
|---|---|---|---|
| `ptfe_entry_top_plate` | 104 x 28 x 5 | top face down | sits on the acrylic outside |
| `ptfe_entry_bottom_plate` | 104 x 28 x 4 + 2.8 tongue | flat face down, tongue up | inside the chamber; the tongue fills the slot and lines the holes up; M3 nuts drop into the hex pockets underneath |
Plate: `build/3mf/S7_main_ptfe-entry-plate_top-bottom.3mf` (ABS/ASA, 10 mm merged brim per the project rule).

Hardware: 2x M3x12 SHCS (heads on top), 2x M3 hex nuts. If the panel is thicker than 3 mm, use M3x14.

Local frame of the STEP/STL files: X along the hole row, Y front-back, Z up, Z0 = acrylic top face (printer Z 575.9). Top plate Z 0..5, acrylic -3..0, bottom plate -7..-3, tongue to -0.2. Source: `ptfe_entry_plate.py` (OCP).

## Fit
1. Cut the slot and drill the 2 holes in the top panel.
2. Bottom plate under the panel, tongue up into the slot; top plate on top; 2x M3x12 into the trapped nuts. Snug only (acrylic).
3. Feed each tube up through its hole from inside, in tool order (T0 at the dimple end), before the tubes go into the buffer comb.
4. Check that each tube slides freely by hand.
