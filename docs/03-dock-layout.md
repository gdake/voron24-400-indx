# A3: INDX gantry and dock rail layout (Voron 2.4 R2 400, LDO CNC AWD, Fysetc CNC joints)

Written 2026-11-24. Status: **analysis done, layout choice waiting on the builder.** Every number here comes from CAD in the docs library, scaled from 250/350 to 400. Treat them as plus or minus 10 mm until the builder fit-checks the real parts.

Sketch: [dock-layout-options.png](dock-layout-options.png) (SVG next to it; script `sketch.py`).

## 1. Sources and how the numbers were taken

| Source | What I took from it |
|---|---|
| `04-LDO-CNC-AWD/Voron-V2.4r2/CAD/Voron_2_CNC_AWD_Assembly.step` (full 2.4 **250** with AWD) | Drive frame footprints, Y rail ends, XY joint and beam offsets, stock nozzle reach. Parsed with OpenCascade, bounding boxes per named part. |
| `02-Bondtech-INDX/Voron-2.4-reverse-gantry-hartk-printables-1762005/voron2_indx_reverse_gantry.step` (2.4 **350**, printed drives) | Reverse joint shape, nozzle-behind-beam offset for INDX, dock rail position, 6 docks at 41 mm. |
| karasgit README | Field data: 350 printer, 7 tools at 41 mm fit between the A/B drives, 352 mm X, 18 mm Y loss **with slim front idlers**. |
| INDX wiki README | Dock 70 x 28.5 x 25 mm; spacing 34 mm bare, 41 mm with Bondtech part cooling (CPAP duct counts); `clearance_y` at least 26 mm from the most protruding dock. |

Scaling to 400: the frame grows 150 mm over the 250 model (520 mm extrusions, 520 mm inside the side extrusions). Drive frames, joints and head keep their size; only the gaps between them grow.

## 2. Key dimensions on a 400 (Voron coords, bed approx X 0..404, Y 0..404)

| Item | Value | From |
|---|---|---|
| LDO **rear** drive frame, reach inboard from gantry side extrusion | 96 mm | AWD 250 model (plates X -78..38, side inner face -58) |
| Printed stock / hartk rear drive, same measure | ~87 mm | hartk 350 model |
| **Gap between LDO rear frames** | **328 mm** (X 38..366) | 520 - 2 x 96 |
| LDO **front** drive frame reach inboard | 60 mm (front frames end at Y 17) | AWD model |
| Gap between LDO front frames | ~400 mm (X 2..402) | 520 - 2 x 60 |
| X beam ends | 20 mm inboard of side extrusions | AWD model (beam 330 on a 250, 480 on a 400) |
| INDX nozzle behind beam centre (rear mount) | ~60 mm (57 to 63) | hartk model, Bondtech MGN12H carriage |
| Stock head: nozzle in front of beam centre | ~59 mm | AWD model, Stealthburner |
| CNC/stock XY joint depth | 49 mm: 38.6 mm in front of beam centre, flush with beam back face | AWD model |

## 3. Questions from the brief

### 3.1 Can the Fysetc CNC XY joints be used rear-mounted?

**Probably yes, by swapping them side to side and turning each 180 degrees.** Reasoning from the stock joint geometry (the Fysetc joints are a ChaoticLab V2.0 clone, a drop-in for the stock printed joints):

- A rear mount needs each joint mirrored front-to-back. Turning the left joint 180 degrees about Z and fitting it on the right gives exactly that mirror of the right joint.
- Belt levels stay right. Stock left has the smooth F695 stack on the upper level and the toothed idler on the lower; stock right is the reverse. Mirroring front-to-back flips which side of the belt touches each idler. So a rear right joint needs smooth upper / toothed lower, which is what a turned left joint has. The same works for the left side.
- The turned joint ends flush with the beam's front face and sticks out 38.6 mm behind beam centre. hartk's printed reverse joints have the same shape (flush front, about 53 mm behind), which supports this.
- The MGN9H block's 4-hole pattern is symmetric, so the joint still bolts to the Y carriage.

What could break it, and only the builder can check on the parts: (a) the beam clamp or beam bolt holes not being symmetric, (b) the endstop pod or cable bridge bosses hitting something once turned, (c) the Bondtech MGN12 X carriage expecting stock Voron belt positions. If (c) holds in stock orientation it holds rear-mounted too, because the turned joints mirror the belts about the beam exactly. **Fit-check G-A3-1 below.** If the turn fails, fall back to karasgit V2 or hartk printed reverse joints. Joints don't depend on printer size, so either set prints as is.

### 3.2 Which A/B drive arrangement works with the AWD?

The LDO kit **is** the A/B drive arrangement: rear A/B frames plus front A1/B1 frames, motor layout A rear-left, B rear-right, B1 front-left, A1 front-right. The Fysetc/ChaoticLab CNC A/B drive set is not needed alongside it (the builder: confirm whether your Fysetc kit even includes A/B drives). hartk's printed A/B drives are not needed either.

**The conflict: the LDO front drive frames block a rear-mounted head from the front of the bed.** With a rear mount the head sits *behind* the X beam. To print at the front edge, the beam has to travel forward past the front frames. karasgit and hartk both say to swap the front idlers for slim ones (Other-V2-Idlers or BFI) so the beam can pass between them. The LDO front frames are motors, reach 60 mm inboard, and sit in the beam's plane (plates at the same height as the beam). The beam ends are only 20 mm inboard, so the beam stops when it touches the front frames, at about Y 17.

Result: nozzle min Y = 17 + 10 (half beam) + ~60 = **about Y 87. That is roughly 87 mm of Y lost at the front**, versus 18 mm for karasgit with slim idlers. The rear is the opposite: the nozzle can reach about Y 488, well past the bed, so there is slack there.

### 3.3 How much X travel is left?

- Rear mount with turned CNC joints: about the stock 400 mm, because the joints are unchanged and the head never gets near the front frames (the beam stops first). The unknown is the Bondtech carriage width against the joints; expect 395 to 400. the builder can measure it once the gantry is built (G-A3-3).
- Front-dock option (section 4, option B): stock X across the bed, but the head loses about 36 mm at each **front corner** (LDO's own table for Stealthburner: 35.9 mm X, 48.6 mm Y, at the front motors only).

## 4. Options

| | A. Rear mount, keep AWD | B. Docks at the front, keep AWD | C. Rear mount, front motors off (2WD + slim idlers) |
|---|---|---|---|
| Head direction | Behind beam (turned CNC joints) | Stock, in front of beam | Behind beam (turned CNC joints) |
| Docks | Rear, on a 1515 rail between the LDO rear frames (328 mm gap) | Front, on a 1515 rail between the LDO front frames (~400 mm gap) | Rear, same as A |
| Dock count | **8 at 41 mm** (315.5 mm wide, 6 mm spare per side: tight) or **7 at 42 mm** (karasgit's recommended spacing, 24 mm spare per side) | **8 at 42 mm** (tool centres X 55..349, inside the head's front reach). 9 at 41 mm fits only on paper. | Same as A |
| Y print area | Bed where it is: ~317 mm (Y 87..404). If the bed can move back ~55 mm on its support extrusions: ~370 mm. | ~380 mm (Y ~23..404). Front edge = dock_y (~-3) + 26. | ~380 mm (karasgit: -18 mm) |
| New parts | Dock rail + brackets, Link Board mount, CPAP routing. No new joints if the turn works. | Front dock rail brackets that bolt to the LDO front frames or the side extrusions. No joint changes at all. | As A, plus slim front idlers (BFI) |
| Uses all 4 AWD motors | Yes | Yes | No (2 motors and 2 TMC5160s idle) |
| Risks | 87 mm Y loss unless the bed moves; moving the bed back may hit the bed cable chain, exhaust or rear Z parts. | Front-dock Y numbers are an estimate. Tools hang inside the door. Dock rail is close to the frame's front top extrusion, so check Z max. | Gives up half the AWD purchase |

**My recommendation: B (front docks).** It keeps all four AWD motors and the CNC joints exactly as designed, needs no reversed joints, and gives the most Y with the most docks. It is also the INDX default (`dock_dir: -1`). It reverses the earlier rear-mount choice, so it is the builder's call. If the builder prefers to stay rear-mounted, A with the bed moved back is next best, and it needs fit-check G-A3-4.

**None of the options fits 10 docks.** 10 at 41 mm needs 397.5 mm of rail between the frames. Even bare 34 mm spacing (no ducts, not possible with the CPAP duct) needs 334.5 mm, more than the 328 mm rear gap. With 8 docks, 2 of the 10 tools stay on the shelf and get swapped by hand. INDX allows that: `tool_count` is the number of dock positions, and any tool can sit in any dock.

## 5. Z max (applies to every option)

The docks hang about 70 mm tall and stick up about 31 mm above the beam (hartk model). At the top of Z travel, the dock rail and docks come up under the frame's top extrusion on that side (front for B, rear for A/C). karasgit reports 300 mm Z on a 350 for its rear rail. Expect to lose some Z unless the rail sits inboard of the top extrusion. the builder measures at build time (G-A3-5).

## 6. Notes for A9 (sensorless homing)

- **Y to the front works for A and C:** what stops the gantry is the beam (and the turned joints' flush front faces) against the LDO front drive frames. That is rigid metal. The INDX head is ~60 mm behind the beam and cannot touch anything at the front. Watch that nothing is mounted on the beam's front face (cable chain, CPAP hose clip).
- **X to the right:** carriage against the right XY joint, as stock. At front Y the head is ~380 mm from the rear dock line, so X homing at front Y clears the docks with a large margin.
- **For option B (front docks)** both rules flip. Y must home to the **rear** (away from the front docks), with the XY joints against the LDO rear frames, and X homes where `clearance_y` puts it. the builder confirmed Y-to-front homing on 2026-11-24 (A9 thread). That fits A and C. If he picks B, Y homing has to move to the rear.

## 7. Fit-checks only the builder can do

- **G-A3-1** (needed for A and C): Take one Fysetc CNC XY joint, turn it 180 degrees, and check it would sit on the opposite side: the beam clamp holes line up with the beam end, the idler stacks match (smooth upper on the new right, toothed upper on the new left), and nothing hits the MGN9 block or the Y extrusion.
- **G-A3-2:** Does your Fysetc kit include CNC A/B drives as well as the LDO AWD? (If so they are spare.)
- **G-A3-3:** After gantry assembly, X travel with the Bondtech carriage.
- **G-A3-4** (option A only): Can the bed move ~55 mm towards the rear on its support extrusions without hitting the bed cable chain, exhaust, thermal fuse wiring or rear Z parts?
- **G-A3-5:** Gap between the top of the docks and the frame's top extrusion at max Z.
- **G-A3-6:** Which part cooling duct goes on the head: Bondtech's `INDX_CPAP_Duct_*` (then 41 mm spacing is the minimum) or something else?

## 8. Correction from the full chassis model (2026-11-27)
The CAD thread put the real INDX head (Bondtech MGN12H carriage), community 2020 docks, my end brackets and a 365.6 mm rail into its 400 model. Rail at printer Y -37..-17, Z 73.8..93.9.
- **Front print area is smaller than I estimated.** When docking, the nozzle sits at about printer Y 29 (dock_y). With clearance_y = dock_y + 26, the print area starts at about Y 55, so **about 349 mm of Y, not ~380**. My earlier figure assumed dock_y about -3. The model's dock-to-head geometry comes from Bondtech's reference (±5 mm on the 2020 body offset).
- Head reach is not the limit at the front: the head never reaches the front frames while docking. The rail and brackets limit the dock span: tool centres can sit at printer X 42..380. **8 docks at 42 mm fit** (T0 55, T7 349, ~15 mm head-to-bracket gap). 9 at 42 doesn't.
- Z: dock tops sit 1.6 mm below the front frame tops. No extra Z loss.
- Brackets clear the LDO wiring by 45/51 mm. The LDO CAD has no XY belts, so belt clearance at the idlers still needs the builder's dry fit.
Updated comparison: front docks about 349 mm Y with all 4 AWD motors; rear + AWD about 317 mm (about 370 only if the bed can move back, unverified); rear on 2WD about 380 mm.

## 9. Door clearance (2026-11-27)
CAD hub sweep: hinges, latches and handles are clear through the full Z travel. The door panel inner faces were only 1 mm from the rail and bracket fronts, so the bracket now sits 3 mm further back. The leg and rail front face is at printer Y -34 (4 mm behind the doors) and the plate front at -35. That costs about 3 mm of print Y: dock_y about 32, print front about 58, **about 346 mm Y**.

## 10. Bearing-retainer BHCS relief (2026-11-27)
CAD hub v3 found that the rigidly shifted old bracket bodies sat on the LDO front frame M3x5 BHCS (head ~5.7 dia, 1.65 proud, centre ~X -12.1 / Y -20.5 left, mirrored on the right). The real v1 STEP already had an r4.5 notch at (-12.1, -19.0), which cleared by only ~0.2 mm. The notch is now r5.5 at (-12.1, -20.0), so a head plus 1.5 mm margin clears at Y -19..-21. STEP, STL and S6 3MF regenerated. The hands-on steps are unchanged.

## 11. Door buffer to win back Y (the builder ask 2026-11-27, design only)
Source: DraftShift/DoorBuffer V2 (github.com/DraftShift/DoorBuffer, "claw back 15-20mm without upgrading the front frame"). It is a printed picture frame of 20x20-section pieces bolted to the front face of the front extrusions (M3x8 + T-nuts, about 20 of each). Doors rehang on it with heat inserts (8 for stock hinges), 20 mm further out. Parametric Fusion file (defaults 250/300/350; a 400 needs new Frame_X/Frame_Z). There is a user mod for ChaoticLab 2-hinge CNC doors (UserMods/Dumplap). Note that on StealthChanger the crossbar is frame-mounted inside the buffer depth. Our INDX rail rides on the gantry, so for us the buffer only gives door room for moving the gantry rail forward.
Estimate: rail +20 mm forward gives dock_y ~12, clearance_y ~38, usable Y ~366 (from ~346). This is within the ~29 mm spare gantry front travel (CAD hub). Checks requested from the CAD hub: front extrusion face Y, Z-travel clash with the top/bottom front extrusions + buffer, head reach, door gap.
Trade-offs: printer 20 mm deeper; big long prints (shrinkage-critical); door hinges/latches/handles move onto the buffer; 7in screen mount + any front-mounted parts move 20 mm; bracket cantilevers ~20 mm past the LDO frame front (stiffness); a 400 frame size needs re-parameterising.
CAD hub result (2026-11-27): front extrusion face at Y -38 (doors at -58 with a buffer). The rail/bracket Z sweep clears the top/bottom front extrusions by 30.6/55 mm, so no Z loss. Head front limit is nozzle Y ~-1, which leaves 13 mm spare at dock_y 12. Door gap 4 mm. Usable Y ~340 -> ~360 by the model. The door limits the shift (20 mm with a 4 mm gap); travel alone would allow ~30.
the builder 2026-11-27: doors will use printed stock-style hinges, so if the buffer goes ahead, use the stock-door DoorBuffer variant re-parameterised for the 400 frame (560 wide).

## 12. Custom 27 mm door buffer + forward dock rail (the builder decided 2026-11-27)
- door_buffer.py (DEPTH 27): picture frame 20 wide x 27 deep over the front extrusions, 8 pieces (4 corner Ls 180x210 arms + 10 mm in-plane half-laps, 4 middles). Joints at X 102/302 and Z 151.9/361.9. Back face has 5.6 x 1.5 slot ribs and a 1 mm relief for the Z belt covers (X -79..-31 / 435..483, Z -43..-34). 24 mount holes (M3x10 SHCS + T-nut, counterbored from the front, 5 mm seat + rib): verticals Z 20/110/190/330/410/500 at X -68/472; top/bottom X -20/70/130/274/334/424. Heat inserts Ø4.0x6: hinges X -68/472, Z -25/256.9/539; latches X 202, Z -48/562; screen inserts under the bottom strip at X 160/245, Y -51.5 (skirt thread). STEP door_buffer_27_assembly.step, render door_buffer_27_render.png.
- front_rail_end_bracket.py BUFFER_D 27: Y_RANGE (-62, 8), leg Y -61..-9, rail centre Y -51 (rail -61..-41, 4 mm to the doors at -65), gussets all in front of the LDO frame (Y < -37, out of the belt path). Files front_rail_end_bracket_buffer27_{left,right}.step.
- Docking: dock_y ~5, clearance_y ~31, usable Y ~31..398. Front stop margin ~6 mm (CAD ±5), so the final depth = 64 - m (build stage 5b). If D changes: set DEPTH/BUFFER_D, run both scripts + make_3mf.py.
- 3MFs: build/3mf/S5_main_door-buffer-27mm_* (5 files), S6_main_front-dock-rail-end-brackets-buffer27_L-R; copied to the builder's Voron400-3mf. The old S6 bracket 3MF is superseded.
CAD hub 2026-11-27: buffer27 brackets pass the exact BRep check (BHCS 1.70, screws 1.0, flush), door gaps 4/3 mm, Z sweep clear. Buffer-vs-Z-belt-cover solid check still to run. Goes into Fusion stage 4.
Skirts 2026-11-27 19:14Z: the screen mount no longer uses the 2 underside inserts (the screen top tucks 1.5 mm under the buffer at Z -59.6). Inserts kept as optional. Constraint: buffer underside flat, nothing below Z -58.1 at X 116..288.
2026-11-27 21:50Z: added key pockets for the stock hardware (hinge 2x 6.4x6.4 at +/-9.9; latch 2x 6.4x13 at +/-16.7 along the slot, 6.3 deep). Hinge/latch inserts now 8 deep (M3x8 gives 4 mm engagement, M3x10 gives 6). No front groove exists in the buffer (verified by probing the STEP). Delete the 8 hammerhead T-nuts on the buffer in the CAD. 3MFs re-made and re-copied to Voron400-3mf.
2026-11-27 23:20Z: the builder has M3x35 FHCS, so the default bracket is now the FHCS version: front_rail_end_bracket.py SCREW="fhcs35", with a 7 mm pocket down to a 3 mm floor and a 90 deg countersink, head flush with the floor, tip 32 below the LDO plate top (= stock). SCREW="shcs40" (bosses) is kept for others. Files are front_rail_end_bracket_buffer27_{fhcs35,shcs40}_{left,right}.step/stl, and the 3MFs are ..._L-R_M3x35-FHCS / _M3x40-SHCS-alt.
