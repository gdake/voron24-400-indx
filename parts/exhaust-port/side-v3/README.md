# Side exhaust port v3 (rev D2: rev C approved by the builder 2026-11-27 + built-in backdraft damper + project-standard 4in spigot)

Right side panel exhaust for the Voron 400 INDX. The Noctua NF-F12 iPPC 12V sits flat against the side panel. A low hood (55 mm proud) carries the air back to the rear corner, where a 4 in collar points right (+X) into the space behind the Qidi. From there the shared 4 in house run goes along the wall.

## Parts (ABS/ASA)
| Part | File | Qty | Print notes |
|---|---|---|---|
| A panel plate | side_port_v3_A_panel_plate.stl | 1 | Grille face (panel side) down, no supports. 160 x 192 x 5 mm. |
| B hood | side_port_v3_B_hood.stl | 1 | Flange (panel side) down, collar up. Tree supports inside the cavity ceiling only. 232 x 192 x 55 mm (105 mm with collar). Rev D: D-shaped damper seat in the collar base + 1.9 mm hinge-pin holes across the collar. |
| C damper flap | side_port_v3_C_damper_flap.stl | 1 | Flat face down, knuckle up, no supports. ~10 g. Print 2-3 perimeters, 15% infill or solid; keep it light. |

The parts are mirror-specific: the collar must face the rear when the hood is on the RIGHT panel.

## Hardware
- 16x M3 heat-set inserts (standard Voron M3x5x4): 4 fan, 4 panel, 8 hood.
- 4x M3x30 SHCS + 4x M3 washers: fan to plate.
- 4x M3x6 countersunk (DIN 7991 FHCS): plate to panel, from inside the chamber through the 2 mm aluminium panel (rev E; was M3x8 through 3 mm ACM + foam).
- 8x M3x8 SHCS: hood to plate.
- Foam tape (thin): a strip under the hood floor where it rests on the panel behind the plate, and optionally a gasket between the hood flange and the plate.
- ~60 mm of 1.75 mm filament (ABS/PETG) as the damper hinge pin.
- 4 in round duct + clamp on the collar. The flow-control butterfly valve is the house duct thread's part.

## Placement (printer coordinates)
Fan centre at printer Y 380, Z 420 on the right side panel. Plate outer face at X 486.2 (3 mm ACM side panel on 1.5 mm foam tape, the builder 2026-11-27). Plate Y 300..460, Z 324..516. Hood to Y 532, X 541.2. Collar = project-standard 4in male spigot (OD 105.3 at base tapering to 101.8 at tip, ID 94, 37 long, no bead), centre Y 479, Z 420, tip at X 578.2. The damper flap swings up to ~23 mm past the tip (to X ~601).

## Rev E (2026-12-01): 2 mm aluminium side panel
The side panels are now 2.0 mm 5052 aluminium bolted straight to the frame (no foam), so the plate sits on the panel face at printer X 484.0 (was 486.2) and everything moves 2.2 mm inward. The panel's rear bolt row (Y 512) has M3 BHCS heads + washers on the outside at Z 333.15, 409.4 and 485.65, right under the hood floor. **Hood rev E** adds three D9 x 2.5 relief pockets in the hood floor at those spots, with a D12 x 2 boss inside the cavity over each so the floor skin stays 2.5 mm; the bottom one breaks out of the hood's lower edge as a notch. Plate (A) and flap (C) are unchanged. Panel cutouts are cut by the panel maker from build/cad-model/notes/panel-cutouts-al2.md (90 deg countersinks, D6.2, chamber side).

## Panel cutouts (original 3 mm ACM plan, superseded by rev E)
- 116 mm round hole centred at Y 380, Z 420. Chamfer or round the chamber-side edge.
- 4x 3.4 mm holes, countersunk on the chamber side, at (dY, dZ) = (0, +72), (0, -72), (+72, 0), (-72, 0) from the hole centre. Use a drilling template: lay the printed plate on the panel and mark through.

## Assembly
1. Press all 16 M3 inserts: the fan inserts from the fan side (the side opposite the grille), the panel inserts from the panel (grille) side, and the hood inserts into the 8 blind holes on the fan side.
2. Cut the 116 mm hole and drill the 4 countersunk holes in the right side panel (and foam). Chamfer the chamber-side edge of the big hole.
3. Fix the plate to the outside of the panel with 4x M3x8 countersunk screws from inside. The heads must be flush or below flush.
4. Screw the fan to the plate with 4x M3x30 + washers. Airflow arrow pointing AWAY from the panel (blowing out of the chamber). Lead toward the front-bottom corner.
5. Route the fan lead out through the slot in the hood's front wall, then down to the bay (FAN2, 12V jumper).
6. Put foam tape under the hood floor behind the plate. Fit the hood (collar facing rear and outward) and fix it with 8x M3x8.
7. Damper: hold the flap inside the collar with its flat face against the D-shaped seat and the knuckle at the top. Push the 1.75 mm filament pin through one collar wall, the knuckle, and the other wall. Melt or bend the pin ends so it can't walk out. Check that the flap swings open freely (about 45 degrees) and drops shut on its own.
8. Fit the 4 in duct to the collar with a clamp, and run it along the wall behind the Qidi and P1S.
9. Once the gantry is in: lay a straightedge across the right frame face at a couple of gantry heights and check that nothing on the gantry ends rubs the panel plane.

## Backdraft damper (rev D)
A gravity flap inside the collar, hinged at the top on a filament pin. Fan flow pushes it open (up to ~45 degrees, limited by the collar). When the fan stops it drops shut against a D-shaped seat, so house-line air can't blow back into the chamber. It does NOT stop the house suction from pulling air out when the Voron's fan is off; that's the job of the butterfly valve in the house duct (house duct thread). Seat opening ~5200 mm2 (about 75% of a 4 in duct), fine for the Noctua iPPC.
