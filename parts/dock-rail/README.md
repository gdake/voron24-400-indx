# A3 CAD: front dock rail (2020)

Generated with CadQuery (`pip install cadquery`, then `python dock_spacing_strip.py`). All parts parametric; values at the top of each script.

| Part | Files | Status |
|---|---|---|
| Dock spacing strip, 3-dock test, pitch 41 / 42 / 44 mm | `dock_spacing_strip_test_3dock_pitch{41,42,44}.step/.stl` | **Ready to print** (PETG/ABS, 0.2 mm, flat side down; key into the 2020 top slot). |
| Dock spacing strip, final, 4 docks at 42 mm (print 2 for 8 docks) | `dock_spacing_strip_final_4dock_pitch42_x2.step/.stl` | Ready; re-run with the pitch the fit test picks. |
| Front rail end brackets v1, left + right | `front_rail_end_bracket_{left,right}.step/.stl`, `front_rail_end_bracket.py`, render `front_rail_end_bracket_v1.png` | **Draft, needs the builder's dry fit** (checks below). Print in ABS/ASA, 100% or 6 walls; top plate flat on the bed. |

How the strip works: it sits on the rail's top face with a key in the slot. Fences stick 3 mm past the rail's front face, where the dock bodies bolt on, so each dock's back plate drops between two fences at the exact pitch. Tighten the docks, then lift the strip off or leave it on as a number strip.

Dock fit test (bench, before the rail brackets exist): ~150 mm 2020 offcut clamped to the bench, 3 community 2020 dock bodies (`community/1_printer_agnostic/2020-dock`) with Bondtech hardware, one test strip. Hold the INDX head with the CPAP duct and a tool and do pick-up / park motions by hand at each pitch. Watch duct-to-neighbour-tool clearance. Front-corner reach is checked separately by moving the head by hand once the gantry is built.

Open question for the end brackets: the rail must sit between the LDO front drive frames at about beam height (the frames are level with the beam, and the motors hang underneath them). The CAD shows idler bearings and belts right at each frame's inner edge, and no spare mounting holes there except 3 tapped M3 holes on top of each upper plate, around the motor shaft. Need the builder to confirm whether those are free and to send photos of the frame's inner edge.

## Front rail end bracket v1 (2026-11-27)
Based on the LDO CAD and the builder's photo of his frames.
- Clamps on top of each LDO front frame's upper plate, under the two flush countersunk screws at the frame's inner corners. In the CAD those are M3x32 FHCS that go through the idler shim pin into the front motor. Swap each for an M3x40 SHCS (common Voron size; M3x40 SHCS is not standard). The bracket has 8 mm screw bosses, so the screw reaches as deep into the motor as the stock M3x32 (the builder measured: 3 mm engaged, hole bottom 36 mm below the plate top).
- A leg drops just inboard of the plate edge, 9 mm in from it, to clear the belt wrapping the inner idlers. The 2020 rail END bolts to it with one M6 into the rail end tap (the builder taps his 2020 M6). A vertical slot gives +/-10 mm of dock height (INDX needs the docked tool 2 mm above the held one; set it with the jig).
- Rail: 2020, about 365 mm between the legs on a 400 (measure after the brackets are on). Both ends tapped M6. 8 docks at 42 mm fill X 41.5..362.5, about 22 mm spare each side.
- Hardware per side: 2x M3x40 SHCS (replacing the M3x32), 1x M6x12 BHCS + washer.

Dry-fit checks for the builder:
1. Are the two flush screws at the inner corners (the edge that faces the bed) the long ones going down into the motor? Will an M3x36 still bottom out safely in the motor?
2. With a belt looped around the inner idlers, is there at least about 9 mm from the plate edge to where the leg sits (anything inboard of the edge at beam height)?
3. Is the front-right frame a mirror of the front-left (same two corner screws)?
4. The rail's Y position (front-back) and height are CAD estimates. The fit test with the head and a tool decides the final dock_y, and the slot covers height.
