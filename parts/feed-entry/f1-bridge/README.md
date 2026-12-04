# F1 chain bridge (left XY joint), aluminium, rev A (2026-12-03)

Part of route B (CPAP umbilical in two R28 chains). F1 sits on the **left ChaoticLab V2.0 XY joint** and carries
**F2** (the Y chain's moving end, on the tower's outboard face) and **F3** (the X chain's fixed end, on the top flange).
The design is now two aluminium parts, because the tower wall stands right over joint screw A:

| Part | What it is | Fixing |
|---|---|---|
| **F1a base plate** | Flat 3.175 mm plate on the joint's top plate | The joint's own two beam screws A and B, swapped to **M5x12 flat heads**, countersunk flush |
| **F1b tower** | Z-bent 3.175 mm plate, 103.4 tall | Foot: **4x M3x6 SHCS** into tapped holes in the base. F2: **4x M3x8 flat heads** from the inboard face. F3: **2x M3x8 flat heads** from below |

The base also makes up the ~3 mm by which the real joint plate is thinner than the model's stand-in, so every chain
height stays as already checked in the Fusion model (v55).

**Status:** drawn and clearance-checked in the Fusion model (v55, read-only). Before ordering: the builder's paper-template
check on the real joint.

## Clearance check (12-03, v55, all poses, 2 mm rule)
- Top flange: 6.05 mm to the INDX strain relief at the left X limit; X chain 34.5; no X travel lost.
- Base plate vs the INDX PCB cover, which overhangs the joint arm at the far left: 2.0 mm from head X 2 upward,
  0.78 mm at X 0 (the stock M5 button heads alone would leave about 1.2 there). Inboard end trimmed to 28.0
  (0.15 past the joint plate's end), which moved the under-2 mm zone from X < 3.5 to X < 2. Check on the machine at
  the first slow X move: jog to X 0 and look under the PCB cover; if it is under about 1 mm, set X position_min 2.
- Tower rear edge: notched 5.5 mm between 29.7 and 63.2 mm above the foot bottom, because the CPAP rear-run tube
  passes just behind it at the rear Y stop (it overlapped the old F1 by 2.1 there too). Now 2.0 or more.
- Y chain 2.08, E bracket 2.07, left panel 3.8, webcam case 2.0 (at max height over the docks).

## Files (`out/`)
- `F1a_base_plate.step`, `F1b_tower.step`: order files (OSH Cut unfolds the tower itself).
- `F1a_base_plate.dxf`: flat outline of the base, mm (countersinks and taps are not in a DXF; see below).
- `F1_drawing.pdf` / `.png`: review drawing with dimensions and hole positions.
- `F1a_paper_template_ACTUAL_SIZE_letter.pdf`: print at 100%, cut out, lay on the joint (instructions on the sheet).
- `F1_on_joint_photo.jpg`: the parts drawn over the builder's 12-03 photo of the joint.
- `F1_assembly_v55_model_coords.step`: both parts placed in v55 model coordinates (for Fusion checks).
- Source: `f1_bridge.py` (OCP model), `f1_drawings.py` (drawings). `python f1_bridge.py out && python f1_drawings.py out <photo crop>`.

## Order spec (OSH Cut, with the panels' supplier)
- Material: **5052-H32 aluminium, 0.125 in (3.175 mm)**. Qty 1 of each (a second base is cheap insurance).
- Tower: two 90 degree bends; shop-standard inside radius is fine (model uses 3.2 mm). Flat length is about 135.5 mm.
- Base: 4 holes D2.5 to be **tapped M3x0.5**; 2 holes D5.5 to be **countersunk 90 degrees to D10.2** on the top face.
- Tower: 4 holes D3.4 **countersunk 90 degrees to D6.3 on the inboard face** (F2), 2 holes D3.4 **countersunk on the
  underside of the flange** (F3), 4 plain D3.4 in the foot.
- If the quote page doesn't offer tapping or countersinking on those holes, order them plain and do them by hand:
  M3 tap for the base, countersink bit for the rest (the builder is already countersinking the right panel).
- Finish: deburr. No coating needed.

## Hardware
- 2x M5x12 flat head, ISO 10642 (length includes the head). Replaces the joint's stock M5x10 button heads A and B.
  Tip ends about 5.9 mm below the beam top; the slot bottom is 6.7 mm down, so 0.8 mm to spare.
- 4x M3x6 socket head (tower foot to base). Medium threadlocker is fine.
- 4x M3x8 flat head + 4 heat-set inserts in F2 (web to F2).
- 2x M3x8 flat head + 2 heat-set inserts in F3 (flange to F3).

## Fit order (goes to the build thread when the parts arrive)
1. Base plate on the left joint, held by A and B (new M5x12 flat heads into the existing T-nuts). If the joint is
   already on the X beam, swap one screw at a time so the joint doesn't move on the beam.
2. Tower onto the base with the 4 M3x6. Screw A is under the tower afterwards, so do step 1 first.
3. F2 onto the tower's outboard face, F3 onto the flange.

## Printed-part changes this causes (F2 and F3 are not printed yet)
- F2: insert holes move to the tower's new hole spots (7 and 17.5 mm from the tower's rear edge, 68.0 and 80.0 mm
  above the foot bottom); F2's mounting face is 0.175 mm further outboard than in v55.
- F3: add 2 inserts over the flange holes (13.4 mm inboard of the tower's outside face, 5 and 24 mm from its rear edge).

## Joint facts used (beam frame: origin = X beam left end, beam top face, beam centre line; X' inboard, Y' rearward)
Screw A (6.3, 0), B (21.9, 0) from the builder's measurements (A-B 15.6, B to plate end 5.95, left B to right B 427 edge to
edge). Joint top plate 3.05-3.1 thick, top at Z' 3.1. Slot bottom 6.7 below beam top. The joint's 4 small M3 screws
are flush flat heads in the photo; the base still gets D8 clearance holes over the two under it and a notch at the
third, and the tower bend clears the fourth by more than 3 mm.
