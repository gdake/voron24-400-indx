# Voron 2.4 400 INDX: print-ready OrcaSlicer plates (draft 1, 2026-11-24)

17 OrcaSlicer 2.5.2 project files (18 plates), already sliced, for every "Print" row on the To print list of the build plan ((private build plan) They come to about **42 h and 0.98 kg of ABS** in total. That includes the Z belt covers.
`plates_preview.png` shows the first layer of every plate.

## Settings baked in
- **Printer:** Bambu Lab P1S 0.4 nozzle (your ObXidian HF 0.4), **Textured PEI** plate. Change the plate type in Orca if you use a different one.
- **Process:** "0.20mm Voron parts @P1S ABS", based on 0.20mm Standard @BBL X1C. 0.2 mm layers, 4 walls, 5 top and 5 bottom layers, 40% grid infill, auto brim, aligned seam, supports off. Prime tower is off because each plate uses one colour.
- **Filament:** "Bambu ABS @P1S Voron (CALIBRATE)", based on Bambu ABS @BBL P1S 0.4 nozzle. **Shrinkage XY 98.8%** (from your cube), Z 100%.
- **PLACEHOLDERS, update after your calibrations:** the flow ratio is **0.95** and the max volumetric speed is **16 mm³/s**. Both are Bambu's stock ABS values. Once Orca's flow and max-volumetric tests are done, enter your numbers in the filament settings, save it as a user preset, and **re-slice before sending**. For eSun ABS, swap the filament preset and keep the 98.8% shrinkage.
- **Colours:** files named `RED` are the [a] accent parts. The rest use the main colour, which isn't chosen yet and shows as grey.
- STL orientation: Voron and LDO parts as published. The custom parts follow their own READMEs: the JFLO chain ends lie flange-down and the exhaust clamp ring lies flat.

## Overnight job (print this first)
**Job1_main_FIRST_zchain_dock-fit-test_all-9-docks_INDX-head.3mf**: one plate, **8.9 h, 189 g**, no supports. It holds the pulley jig, karasgit Z_Chain_Mount, both JFLO chain ends, **all 9 dock bodies** (3 for the fit test + 6), the magnet jig top/bottom, the dock calibration tool, the 3 dock spacing test strips (41/42/44, standing on their flat back edge so they need no supports), and the INDX CPAP ducts L/R/top, part-cooling clips L/R and Beacon mount.
It replaces these single plates, so don't print them as well: S1-S3_main_pulley-jig_zchain, S6_main_DOCK-FIT-TEST_3-docks_jigs, S6_main_DOCK-FIT-TEST_spacing-strips_TREE-SUPPORTS, S6_main_INDX-CPAP-ducts_cooling-clips_Beacon-mount, S6_main_docks-remaining-6.
The red dock lids and magnet holders are still on their own two RED plates (S6_RED_...). Later jobs get combined as printing goes, to fit the time available.
Rebuild with `gen/build_jobs.py`.

## Plates in build order
| File | Plates | Time | ABS | Notes |
|---|---|---|---|---|
| S1-S3_main_pulley-jig_zchain | 1 | 1.0 h | 19 g | #2 pulley_jig, #5 karasgit Z_Chain_Mount, #6 JFLO chain ends (female + male). Orca says the male end's 6 mm pins "float": they're short horizontal pins on the side plates and print fine without supports, but check the preview. |
| S3_RED_LDO-cable-cover-anchors | 1 | 0.4 h | 7 g | #4 LDO cable_cover + 6 cable_anchors |
| S4_main_panel-clips-4mm_bottom-panel | 1 | 2.7 h | 60 g | #7 8 corner + 11 midspan clips (4 mm, for 3 mm panels + 1 mm tape; 7 stock + 4 extra for the longer 400 panels), 4 bottom panel clips, 2 bottom panel hinges |
| S4_main_deck-supports-4mm | 1 | 0.5 h | 8 g | #7 deck supports x8, 4 mm (the builder's coroplast deck measures 4.3 mm, compressible) |
| S5_main_doors_keystone | 1 | 3.1 h | 82 g | #16 6 hinges, 2+2 handles, 2 latches; #13 keystone panel |
| S5_RED_belt-guards_fan-grills_keystone-insert | 1 | 2.2 h | 47 g | #13 belt guards a/b x2, fan grills a/b x2, grill retainers x2, keystone blank |
| S5_main_z-belt-covers | 1 | 0.8 h | 23 g | #17 z_belt_cover a/b x2. Needed: not in the Fysetc kit (the builder checked 2026-11-24). They sit on top of the bottom extrusions at each corner (manual p.234-236). |
| S5_main_BTT-CPAP-exhaust-hood_1-housing | 1 | 2.5 h | 76 g | #18 BTT Voron-Exhaust-UTK-**without-fan** hood: housing, blower hose adaptor, CPAP wiring insert, PTFE collet |
| S5_main_BTT-CPAP-exhaust-hood_2-plate-bracket-grill | 1 | 2.4 h | 58 g | #18 back plate, mounting bracket, closed grill, filter adaptor. Every STL in BTT's folder is included, 1 of each. Check BTT's manual for whether you need 2 brackets. |
| S5_RED_BTT-hood-inserts | 1 | 0.2 h | 2 g | #18 BTT threaded insert + 4.25 mm filament insert plug |
| S5_main_exhaust-port-120mm-4in_TREE-SUPPORTS | 2 | 16.4 h | ~415 g | A13 exhaust port (plate 2: upright, tree supports, 25% infill per its README) + clamp ring (plate 1). Its README asks you to check the top-tab position on the real frame before printing. |
| S6_main_DOCK-FIT-TEST_3-docks_jigs | 1 | 2.5 h | 50 g | **Print early.** #25 3 dock bodies (2020), #23 magnet jig top/bottom + INDX dock calibration tool |
| S6_RED_DOCK-FIT-TEST_3-spring-lids_3-magnet-holders | 1 | 0.4 h | 2 g | #25 lids + magnet holders for the 3 test docks |
| S6_main_DOCK-FIT-TEST_spacing-strips_TREE-SUPPORTS | 1 | 1.5 h | 30 g | #24 test strips at 41/42/44 mm. The key underneath means supports under the strip wings. |
| ~~S6_main_front-dock-rail-end-brackets_L-R~~ SUPERSEDED, do not print (replaced by the buffer27 version below) | 1 | (slice) | ~40 g est. | Front dock rail end brackets v1 (A3), left + right. **Unsliced model file**: open in Orca, pick your ABS profile, use 6 walls and 40%+ infill. Laid on their side (flat face down) so no supports; the screw bosses and M6 slot print as horizontal holes. Hardware: 4x M3x40 SHCS, 2x M6x12 BHCS + washers. Print after the belt-clearance check in the build thread. |
| S6_main_INDX-CPAP-ducts_cooling-clips_Beacon-mount | 1 | 1.2 h | 23 g | #20 CPAP ducts L/R/top, #21 part cooling interfaces L/R, #22 Beacon/Cartographer mount (front docks). Printed as Bondtech oriented them, no supports. Look over the duct overhangs in the preview. |
| S6_main_docks-remaining-6 | 1 | 3.8 h | 71 g | #25 6 more dock bodies (8 + 1 spare in all) |
| S6_RED_docks-remaining-6-spring-lids_6-magnet-holders | 1 | 0.6 h | 4 g | #25 lids + magnet holders for those 6 |

## Not included
- Already printed, test prints (#1), the "Not printed" table.
- "Design or find" and "Choose version" rows (#3, #8-#12, #14, #15, #19, #26-#30), and the Voron exhaust filter (your CPAP lives in the BTT hood).
- The final dock spacing strips (x2): they wait for the fit test result.
- LDO z_chain_upper_mount: the JFLO ends replace it.

## Rebuild
`gen/build_plates.py` (plate list at the top) + the 4 preset JSONs in `gen/`. It runs the OrcaSlicer 2.5.2 Linux CLI: `python3 build_plates.py <path to orca-slicer AppRun> [plate ids]`, then `python3 preview.py` for the contact sheet.

## Door buffer + forward dock rail (A3, 2026-11-27, unsliced)
Print these only after build stage 5b confirms the 27 mm depth (buffer depth = 64 - the builder's front-stop number, max 27). Source: build/A3/cad/door_buffer.py and front_rail_end_bracket.py (both use one DEPTH/BUFFER_D value).
| File | Notes |
|---|---|
| S5_main_door-buffer-27mm_corner-bottom-left / -bottom-right / -top-left / -top-right | One corner L per plate (190 x 220, 28.5 tall). Door face down, rib up, no supports. No load: 4 walls, 15-20% infill is enough. Calibrate shrinkage first, because these are long parts. |
| S5_main_door-buffer-27mm_middles-x4 | The 4 straight middles side by side (230 long). Same settings. |
| S6_main_front-dock-rail-end-brackets-buffer27_L-R_M3x35-FHCS | the builder's version: 2x M3x35 FHCS per bracket in countersinks on a 3 mm floor (tip ends 32 mm below the LDO plate top, as stock). Replaces S6_main_front-dock-rail-end-brackets_L-R. Lies on the flat leg face (slot hole vertical), no supports. 6 walls, 40%+ infill. Snug the FHCS, don't crank them (plastic countersink). |
| S6_main_front-dock-rail-end-brackets-buffer27_L-R_M3x40-SHCS-alt | Same bracket for builders without M3x35 FHCS: 2x M3x40 SHCS per bracket on 3 mm bosses. Print one version, not both. |
Hardware for the buffer: 24x M3x10 SHCS + 24x M3 hammerhead T-nuts, 10x M3 heat inserts (6 hinges, 2 latches, 2 under the bottom strip for the 7in screen bracket). The stock printed hinges and latches screw into the inserts with their M3x8.
