# Front dock rail: the builder's hands-on steps (A3, 2026-11-27)
Design lives in the A3 thread; these steps go into the builder's build sequence. Files: build/A3/cad/ (README.md, front_rail_end_bracket_left/right.stl, dock_spacing_strip_*.stl, render front_rail_end_bracket_v1.png). Front docks are TENTATIVE until Step B.

## Step A: dry fit of the rail brackets (now; LDO front frames are built). A check, not a final install.
1. On each front frame, find the two flush countersunk screws at the corners on the edge that faces the bed (per the LDO CAD: M3x32 FHCS through the idler shim pin into the front motor). Confirm that, and that an M3x35 would still thread in without bottoming out.
2. With a belt looped around those inner idlers, measure the free space inboard of the plate edge at beam height. The bracket leg needs about 9 mm.
3. Confirm the front-right frame mirrors the front-left.
Report to the A3 thread. Print the brackets only after A3 confirms (ABS/ASA, 6 walls, top plate flat on the bed).

## Step B: dock fit test (bench, anytime once printed)
2020 offcut about 150 mm long clamped to the bench, 3 community 2020 dock bodies with Bondtech hardware, spacing test strips at 41, 42 and 44 mm. Hold the INDX head with the CPAP duct and a tool, and pick up and park by hand at each pitch. Report the spacing that clears to A3.

## Step C: install the front dock rail (after the gantry install and Step B)
1. On each front frame, swap the 2 inner-corner M3x32 FHCS for M3x40 SHCS, clamping the bracket's top plate. Swap one screw at a time so the motor stays located.
2. Cut the 2020 to fit between the brackets (about 365 mm on the 400; measure). Tap both ends M6.
3. Bolt the rail ends through the vertical slots with M6x12 BHCS and washers. Leave them loose.
4. Fit 8 docks with the final spacing strips (2 printed), centred on the bed (X about 202).
5. Set the rail height with the INDX dock calibration jig: the docked tool sits 2 mm above the held tool (INDX wiki, "Mount the Dock"). Then tighten.
Hardware: 4x M3x40 SHCS, 2x M6x12 BHCS, 2x M6 washers, 2020 about 365 mm, 8 dock hardware kits (the builder has 11).
Config afterwards: dock_dir -1; dock_y and t*_x are measured in commissioning (runbook).
