# Voron 2.4 400 INDX: physical build sequence

Starting point from the Progress tab of Voron sourcing.xlsx (read 2026-11-27). Page numbers are the Voron 2.4 R2 manual (build-docs/01-Voron-2.4R2/Manual) unless marked LDO (build-docs/04-LDO-CNC-AWD/Voron-V2.4r2/assembly_manual.pdf) or CL (ChaoticLab CNC guides in build-docs/03-Fysetc-CNC-kit-v2.0/ChaoticLab-...).

## Stage 1: finish the leftovers before the gantry

| Voron page | Task | Note |
|---|---|---|
| 28-30 | Deck: coroplast cut, feet, DIN rails | Coroplast already cut |
| 38, 41-47 | Z motor pulleys, Z drives to frame, feet | Fysetc CNC Z drives use the CL "Z Drive Kit" guide, not the printed-part pages |
| 49 | Z idler top tensioners | CL "Tool-free Tensioner for Z-Axis" |
| 54 | Bed magnet sheet | |
| 56 | 150C thermal fuse on the bed | |
| 57 | Bed ground (ring terminal) | |
| 84 | Z cable chain prep | JFLO 15x15 with printed ends in build/zchain |

## Stage 2: build the AWD drive frames on the bench (LDO pages 11-59) - DONE per the builder's photos 2026-11-27 (rear frames already on the rear extrusion)

1. Tensioner slides (LDO 11-14).
2. Rear B frame (LDO 15-24): pulley hub about 16.35 mm from the lower plate.
3. Rear A frame (LDO 25-34): pulley flange about 19.65 mm from the lower plate.
4. Front B and A frames (LDO 35-59): leave front pulleys loose until belts are tensioned.

## Stage 2b: dock rail bracket dry fit (do now, on the bench, before the front frames go on the Y extrusions)

From the A3 dock-layout thread (full text: build/A3/assembly-steps-for-build-thread.md). A check, not an install. Report results here; they go to A3.
1. Anchor screws (confirmed by A3 from the builder's photo): looking at a front frame from the top, with the bed side on the right and the front of the printer at the bottom, they are the bottom-right corner screw and the mid-right screw. Both are M3x32 FHCS into the motor and get swapped for M3x40 SHCS (bracket has 8 mm bosses under the heads). The upper-right corner screw is not used. Check: back one out and confirm the motor hole has at least 4 mm of spare thread below the current screw tip.
2. With a belt looped around those inner idlers, measure the free space inboard of the plate edge at beam height. The bracket leg needs about 9 mm.
3. Confirm the front-right frame mirrors the front-left. DONE (2026-11-27; screw/hole depth also measured OK). Only item 2 open; it can wait until the belts are on.
DO NOT PRINT the old S6_main_front-dock-rail-end-brackets_L-R.3mf (any version): it is replaced by S6_main_front-dock-rail-end-brackets-buffer27_L-R.3mf (in Voron400-3mf and build/3mf). Print that one only after the Stage 5b measurement confirms a 27 mm buffer. Anchor screws stay the same (M3x40 SHCS).

## Stage 3: Y axis and XY joints

1. Strip any Fysetc A/B drives and front idlers from the earlier start (kept as spares).
2. LDO 60-75: rear (E) extrusion and rear frames, Y (C) extrusions with MGN9 rails, front frames, slide together. Rails top or bottom is a choice to confirm.
3. Voron 96-100 / CL XY Joint guide: Fysetc CNC XY joints.
4. Voron 101-106: X extrusion with the MGN12H 450 rail, flip gantry.

## Stage 4: gantry into the frame (Voron 108-122)

Z joints (CL Z Joint guide), gantry install, Z belts, squaring.

## Stage 5: A/B belts (LDO 76-94)

Belts clamp to the Bondtech MGN12H X carriage instead of the Voron X carriage. About 10 lb tension. Skip Voron 124-145 (stock belts and carriage) and 146-175 (Stealthburner).

## Stage 5b: front clearance measurement (for the door buffer and final dock brackets)

Once the gantry is on the Y rails with XY joints and the INDX carriage fitted, before printing the door buffer or the final dock rail brackets:
1. Motors off. Push the gantry and toolhead fully forward by hand to the hard stop.
2. Lay a straightedge across the front faces of the two front vertical extrusions.
3. Measure from the straightedge back to the nozzle centre (or the carriage's nozzle position if no tool is fitted).
4. Report the number here; it goes to the dock layout thread. Buffer depth = 64 minus that number, capped at 27 mm (CAD predicts ~37 mm, giving 27).

## Stage 6: dock fit test and front dock rail

Step B, bench dock fit test (any time once printed): 2020 offcut ~150 mm clamped to the bench, 3 community 2020 dock bodies with Bondtech hardware, spacing strips 41/42/44 mm. Hold the INDX head with CPAP duct and a tool, pick and park by hand at each pitch. Report which spacing clears.

Step C, install the rail (after gantry install, Step B and Stage 5b). Brackets: S6_main_front-dock-rail-end-brackets-buffer27_L-R. The rail sits 27 mm further forward than the original design; check about 4 mm gap between the rail front and the closed doors once the doors are on.
1. On each front frame swap the 2 inner-corner M3x32 FHCS for M3x40 SHCS clamping the bracket top plate, one screw at a time.
2. Cut the 2020 to fit between brackets (~365 mm, measure). Tap both ends M6 (the builder's 2020 has the large centre bore).
3. Bolt rail ends through the vertical slots with M6x12 BHCS + washers, loose.
4. Fit 8 docks with the final spacing strips, centred on the bed (X ~202).
5. Set rail height with the INDX dock calibration jig (docked tool 2 mm above held tool, INDX wiki "Mount the Dock"), then tighten.
Hardware: 4x M3x40 SHCS, 2x M6x12 BHCS, 2x M6 washers, 2020 ~365 mm, 8 dock hardware kits.

## Stage 7: electronics build (E0-E10)

Full steps: build/A4/electronics-build-steps.md. Schematics: Sheet 1 build/A4/schematic-power.png (mains, PSUs, earth), Sheet 2 build/A4/schematic-octopus.png (every Octopus header and jumper). Pin map: build/A4/pin-map.md. Jumpers, thermistor slots and the HE1-after-flash rule cross-checked against build/A7/printer.cfg (2026-11-27): consistent.

| Step | What | Sheet |
|---|---|---|
| E0 | Octopus jumpers on the bench, no drivers | 2 |
| E1 | Deck layout; cover on the LOP. Pi 5 and INDX Link Board mount high on the rear at the umbilical anchor (not in the bay); see E1.2 for cable runs | 1 |
| E2 | Mains wiring, PE bonds, meter checks (plug pulled). Assumes Stage 1 fuse + bed ground done | 1 |
| E3 | First mains power-up, no DC loads: LRS 24.0 V, RS-25 5.1 V, LOP 52.0 V | 1 |
| E4 | DC feeds and the 0 V star (plug pulled) | 1, 2 |
| E5 | VM check per driver socket, still no drivers | 2 |
| E6 | Drivers and motors | 2 |
| E7 | Thermistors T0-T3 and bed (all plugged before first Kalico start) | 2 |
| E8 | Fans (recheck jumpers before each plug) | 2 |
| E9 | Pi, USB (Pi to Octopus ~1.5 m), screen (~1.5-2 m cables), INDX Link Cable (reach check before fixing) | 2 |
| E10 | SSR control only after Kalico is flashed, then the A10 commissioning runbook | 1, 2 |

Fan hardware to mount before E8 (from the fan thread, full plan build/A13/fans-exhaust-filtration-plan.md):
- Bay: 2x GDSTIME 6020 24V in the skirts, one in and one out, so air crosses the drivers then the SSR heatsink (fins in line with the airflow). T2 downstream of the drivers per E7.
- Driver duct: the builder's printed Octopus duct with 12V fan (FAN5); check it clears the 5160T Pro heatsinks once drivers are in (E6).
- Bed: 4x 24V 5015 blowers on the 2020 bed-support rails (one M5 bolt + T-nut each), two per rail, outlets outward; wire as 2 pairs, each with a plug (FAN4). Deck-to-bed gap 27.5 mm, they fit.
- CPAP: BTT Voron-Exhaust-UTK-without-fan hood in the stock top-rear spot; extend its power and signal leads to about 1.5 m.
- Bring-up: run the SSR soak (runbook C1a/C1b) with the bed fans on.

Bed circuit: L -> SSR -> Micro-Fit pin 1 -> 150C fuse -> heater -> pin 2 N; pin 3 PE to the plate.

## Stage 7a: 400 skirts (Voron manual 240-261; fit before E8 so the bay fans can be plugged)

Stock Voron skirts stretched for the 520 frame, same hardware and steps as the manual. Plates (ABS, no supports): build/3mf/S7_main_400-skirts_1-rear-center_front-a-b.3mf, S7_main_400-skirts_2-sides-x4.3mf, S7_main_400-skirts_3-side-fan-supports-x2.3mf. Details: build/skirts400/README.md.
1. Sides: each side is three pieces: side skirt a (corner), the middle side_fan_support (180 mm, plate S7_..._3), side skirt b (corner). Both fan stacks for that side (grill, GDSTIME 6020, retainer) mount on the middle fan support. One fan in, one out (FAN1).
2. Rear: rear centre, then the new keystone panel (1 jack + 1 in sleeve gland; plate S7_main_rear-keystone-panel_1-jack_sleeve-gland_B-mirrored only, skip A) at the LEFT rear corner where the Pi enclosure sleeve goes, and the power inlet panel at the RIGHT rear corner. Gland (collar and clamp sit on the OUTSIDE of the panel, in the skirt recess): melt 2x M3 heat inserts horizontally into the collar half; the braided sleeve comes down the left rear vertical into the collar from behind the printer, cables pass through the 26 mm hole into the bay; fit the clamp half with 2x M3x12 SHCS, tightened from behind the printer, until the sleeve is gripped. Keystone blank only needed if the jack stays empty. The inlet panel waits on the builder's caliper measurements of the KYDA DE-14 and Eaton HTB-82I-R; leave that bay open or use the temporary mount until then.
3. Front: front a and b, leaving the 117 mm centre slot for the 7 in screen mount (still being designed).

## Stage 8: INDX calibration (after software setup and motion bring-up, A10 runbook stages S and M)

From the INDX config thread (full details build/A8/README.md). Config assumes 8 front docks at 42 mm until the fit test. Tools: T0-T4 0.4 CHT, T5 1.0, T6 0.4 TPU, T7 0.25, T8 0.6 only if 9 docks fit.
1. Print the INDX dock calibration jig (INDX_Dock_calibration_tool.stl); it is also used to set rail height in Stage 6.
2. Load cell: CALIBRATE_LOAD_CELL with the head empty, seat a tool by hand, CALIBRATE_LOAD_CELL_APPLY GRAMS=1600, SAVE_CONFIG.
3. First home: T0 on the head by hand, MANUAL_TOOL_SEAT TOOL=0, then G28 (dock trips are refused while docks_calibrated is False).
4. dock_y per tool: seat it by hand, jog Y toward the dock in 0.1 mm steps until fully seated, CAL_SET_DOCK_Y, paste into indx.cfg. Hand on the e-stop; never jog Y toward a dock until X is right.
5. dock_x per tool: after G28, jog to the dock centre, READ_DOCK_POSITION TOOL=n (not CALIBRATE_DOCK_X).
6. clearance_y = highest dock_y + 26.
7. docks_calibrated: True, RESTART, then per tool: G28, Tn, heat and extrude, PARK_TOOL.
8. Beacon: G28, BEACON_CALIBRATE with a cold nozzle.
9. Tool offsets: CAL_Z for Z, then XY by print-and-adjust, Nudge or camera.
10. Load-cell z_offset (start -0.15) with a first-layer test.
Gates: XY homing repeatable within 0.05 mm; dock pickup within 0.2 mm.

## Stage 9: panels and exhaust port

Exhaust port (after the dock fit test and umbilical routing fix its final spot; assembly in build/A13/exhaust-port/README.md):
1. Upper back panel, side away from the umbilical, at least 30 mm from the CPAP hood: cut a 116 mm hole plus 4x 4.5 mm holes on a 105 mm square.
2. Clamp ring inside, then the Noctua NF-F12 iPPC 12V (airflow out) with 4x M4x40 + nylocs.
3. Foam tape, slide the printed box over. Top slotted tabs bolt through the ACM into M5 T-nuts in the top rear extrusion; bottom tabs take M4 + nut inside.
4. Fan lead through the side hole, 2-pin plug, to FAN2 (12V jumper).
5. 4 in duct on the collar, then backdraft damper and blast gate at or above the printer top, gate slide pointing sideways.

Door buffer (before hanging the doors; print only after Stage 5b confirms 27 mm, files S5_main_door-buffer-27mm_*: 4 corner plates + middles x4):
1. Fit 10 M3 heat inserts: 6 hinge spots on the front face of the vertical strips, 2 latch spots at the centre of the top and bottom strips, 2 in the underside of the bottom middle piece at X 160 and 245 (for the 7 in screen bracket; the screen mount itself, hanging from these inserts plus the 117 mm skirt slot, comes from the skirts thread).
2. Drop 24 M3 hammerhead T-nuts into the front frame slots: 6 per vertical, 6 across the top, 6 across the bottom.
3. Fit the four corners first, then the four middles (half-laps overlap the corners); slot ribs on the back locate each piece. M3x10 SHCS through the counterbored holes from the front, snug evenly.
4. Hang the stock printed hinges and latches on the inserts with their M3x8, then the doors. Check the ~4 mm rail-to-door gap.

## Then

Work list stage 4 (dock fit test), electronics (Voron 176-239 with the A4 wiring plan), panels.
