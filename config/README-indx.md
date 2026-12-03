# A8: INDX config (draft 1, 2026-11-24)

Goes in `~/printer_data/config/` next to A7's `printer.cfg`. The `indx/` folder replaces the one the INDX install creates. `indx-tc-macros.cfg` and `indx-cal.cfg` come unchanged from the Bondtech wiki (commit 566e4d1) and are not copied here.

| File | What it is | Status |
|---|---|---|
| `indx/indx.cfg` | Bondtech's user file, set up for this printer: 8 docks, **front docks (`dock_dir: -1`, tentative)** with the rear variant kept as an alternative block, `clearance_y`, probe point 200,200, and T0–T9 macros. Changes are marked `[A8]`. | **Draft.** Every dock number is a `### PH` CAD estimate from A3. `docks_calibrated: False`, so INDX refuses to drive into a dock until the builder measures them in phase 7. |
| `indx/homing.cfg` | Bondtech's `homing.cfg` plus A9's one change (`G4 P1000` between `G28 Y` and `G28 X`, marked `# A9`). | **Final** for Kalico. |
| `macros/print_start.cfg` | `PRINT_START` / `PRINT_END`, using A11's OrcaSlicer parameters. | **Draft.** Purge position and soak time are placeholders. |

## Checked

I loaded A7's `printer.cfg` with these files in Kalico 122c70c batch mode. The MCU dictionaries were built from A6's H723 config and Kalico's `bondtech_indx_usb.config`, with klipper_tmc_autotune installed. `[beacon]` was left out because there is no Beacon dictionary to test against, the same as A7. Results:

- Every section and macro loads, and INDX builds 8 tools.
- `G28` runs Y (front), then X (right) at 1.0 A `home_current` and back to 1.6 A. The head stays at front Y for the X home with no move to `clearance_y`, because the docks are on the other side. It stops at the Z probe because the load cell is uncalibrated, which is expected in a simulation.
- `PRINT_START` refuses before heating anything if TOOL/TOOLS_USED names a tool with no dock (T8, T9), or if CHAMBER is over 60 °C.
- The T0-start path (no swap, heat only), the purge line and `PRINT_END` all run. A swap to another tool is refused while `docks_calibrated` is False, as INDX intends.

Not covered: anything that needs real probing or hardware (QGL, the Beacon scan, real tool changes).

## Decisions in these files

- **8 docks, not 10.** A3 found that only 8 fit on a 400 with the LDO AWD frames. `tool_count` is the number of docks, so 2 of the 10 tools sit on the shelf and get swapped in by hand. T8 and T9 macros exist only because A11's Orca profile has 10 slots. They stop with a clear error.
- **Front docks** (`dock_dir: -1`, 42 mm spacing). the builder picked this **tentatively** on 2026-11-24, pending a fit test on the real parts (A3 option B). The head stays in the stock orientation and **Y homes to the rear**, away from the docks. The rear-dock variant (A3 option A: `dock_dir: 1`, 41 mm, `t_x = 58.5 + 41n`, `dock_y` ≈ 485, `clearance_y` ≈ 459, Y homes to the front) is kept as the "OPTION A" block in `indx.cfg` until the builder finalizes.
- **Probe point 200,200** (`probe_x`/`probe_y`) equals A7's `[bed_mesh] zero_reference_position`, so the Beacon mesh is zeroed where the load cell set Z0. Beacon reads that ZRP in probe coordinates, which means the bed spot under the coil, so the two match (checked in beacon_klipper `_collect_zero_ref`). Change both together.
- **Beacon mesh call:** `BED_MESH_CALIBRATE PROBE_METHOD=proximity`. In Kalico (which has a multi-probe `ProbeList`), beacon_klipper turns `PROBE_METHOD=proximity` into its own scan. A plain `BED_MESH_CALIBRATE` goes to the default probe, the load cell, and taps every point. The INDX wiki's `PROBE=scanner METHOD=rapid_scan` is for Bondtech's own eddy coil, not Beacon. `register_as_probe: false` and `prefixed_probe_commands: true` are already in A7's `[beacon]`.
- **PRINT_START order:** bed heat and optional soak, `G28` (fetches T0 and homes Z on it), QGL with the load cell, `G28 Z`, cold Beacon scan (adaptive), pick the first tool, heat it, purge. No nozzle heat happens before a tool is on the head. If the job starts on T0, it only heats, so single-tool T0 test prints work before the docks are measured.
- **PRINT_END** parks the tool in its dock (heater off), then turns the motors off. Before the docks are measured, the tool stays on the head and the head moves to the bed centre (never toward the docks).
- **Camera keep-out** (CAD hub, 2026-11-28, head envelope): the nozzle must never be at X < 42 AND Y < 29. Checked: docks start at X 55, `clearance_y` raised to 35 for margin (INDX needs only 31), the purge line starts at X 30 / Y 41 and runs +X, `PRINT_END` parks at the bed centre, and homing goes Y to the rear and X to the right. None of them enter the box. Keep `t0_x` ≥ 50, `clearance_y` ≥ 35, and the purge at Y ≥ 29.
- **INDX board temperature watch** (2026-12-02): `print_start.cfg` checks `[temperature_sensor indx_board]` every 10 s. It warns at 85 °C and pauses a running print at 95 °C, before Klipper's 100 °C board trip (`max_temp_board`) shuts the printer down. Both thresholds are placeholders. Reason: one Voron INDX user saw about 90 °C on the board printing ABS and tripped at 100 °C (build/research/2026-12-02_indx-head-60C-cooling.md). The `indx_board` / `indx_bracket` sensor sections were already in A7's printer.cfg. Graph them in Mainsail from the first print.
- **Bed:** `PRINT_START` refuses BED above 120 °C (`bed_max`). the builder's installed bed thermal fuse is 150 °C, and printer.cfg `heater_bed` max_temp is 125 °C (2026-11-28). No INDX macro sets a bed temperature.
- **Chamber:** waits only if CHAMBER > 0 and a `[temperature_sensor chamber]` exists (it is commented out in A7). The wait goes in one-minute steps up to 30 minutes, then prints anyway with a console note. Anything over 60 °C is refused (INDX head ambient limit).

## Where the dock depth lives

All provisional dock-depth values are in one place: `TOOL_POSITIONS` in `indx/indx.cfg`. That covers the 8 `tN_dock_y` lines (INDX needs one per tool) and `clearance_y`. When the front-stop measurement at build stage 5b gives the real depth, change those 9 lines together, keeping `clearance_y` = highest `dock_y` + 26. Then move `purge_y` in `print_start.cfg` and A7's QGL and mesh front limits so they stay behind `clearance_y`.

## Placeholders

| Value | Where | Filled in by |
|---|---|---|
| `t0_x`…`t7_x`, `t*_dock_y` (front, tentative: X 55 + 42n, dock_y 5, provisional, A3 2026-11-27, confirmed at build stage 5b) | `indx.cfg` | the builder, phase 7: `CAL_SET_DOCK_Y` per tool, then `READ_DOCK_POSITION TOOL=n` (see note below) |
| `clearance_y` 35 (31 minimum + camera margin) | `indx.cfg` | Highest measured `dock_y` + 26 (INDX refuses anything closer) |
| `tool_count` 8, `dock_dir` −1 | `indx.cfg` | the builder's fit test (tentative front choice) |
| `docks_calibrated: False` | `indx.cfg` | Set True and `RESTART` after every dock is measured |
| `probe_x/probe_y` 200,200 | `indx.cfg` + A7 `[bed_mesh]` | Bed centre once A3/A7 set the real XY travel |
| `purge_x/purge_y` 30,41 | `print_start.cfg` | Front-left spot; must stay behind `clearance_y` |
| `soak_minutes` 0, `chamber_timeout` 30 | `print_start.cfg` | the builder's preference per material (A11 chamber guidance) |
| PRINT_END `M84` | `print_start.cfg` | the builder: motors off, or keep XY energised |

## Needed in A7's printer.cfg

**For the tentative front-dock layout, A7's `[stepper_y]` must change** (it is still set for rear docks: min/endstop 87, max 490, homes to the front):
- `homing_positive_dir: true` (Y homes to the REAR, away from the docks), `position_endstop` = Y max.
- `position_min` low enough for the head to reach `dock_y` ≈ 5, so `position_min` ≤ 0 (front hard stop ≈ Y −1; A3 2026-11-27; the earlier −3 estimate needed about −5).
- QGL points and the mesh must keep the nozzle behind `clearance_y` (35). The Beacon sits behind the nozzle, so mesh_min Y is set in probe coordinates accordingly.

Tested 2026-11-24 in Kalico batch mode with A7's file changed this way (min −5, endstop/max 404, home to max): Y homes to the rear, and X homes right there without moving to `clearance_y`. The purge line and `PRINT_END` run.

## Notes for A10 (commissioning)

- **Community leads checked 2026-11-27** (`build/research/2026-11-27_indx-on-voron24-builder-reports.md`, unverified). These change the procedure, not the config:
  - Tension both belts evenly and finish QGL before measuring any dock. Re-measure the docks after any belt change, because dock_x depends on the belt path.
  - If `CALIBRATE_DOCK_X` is used, hold the head against the dock until the XY motors energise. `READ_DOCK_POSITION` after `G28` avoids this, and is still the recommended way.
  - "Flying gantry" (dock height drifting as Z moves) does not apply to this layout. The front dock rail mounts on the LDO front drive frames, which ride on the gantry, so the docks move with the head in Z. It would apply only if the docks were mounted to the frame.
  - Check magnet polarity on every tool/dock pair before pressing the magnets in. Print the docks with 4+ perimeters and 25%+ infill. Keep the panels on for fast tool changes. (These were sent to the build thread.)

- **Dock X:** use `READ_DOCK_POSITION` (option B in the wiki) after a normal `G28`. `CALIBRATE_DOCK_X` calls `INDX_DOCK_MEASURE`, which homes Y then X straight from the dock. It does use Kalico's `home_current`, but it has no 1 s pause between the two homes. If you use it, watch for a false X stall.
- **First homing before the docks are measured:** put T0 on the head by hand, run `MANUAL_TOOL_SEAT TOOL=0`, then `G28`.
- **Re-home after a failed pickup** (`_INDX_REHOME_XY`) moves from rear Y to `clearance_y` between `G28 Y` and `G28 X`. That travel takes a few seconds and serves as the pause.
- The order is load cell calibration, then `G28`, then `BEACON_CALIBRATE` (the Beacon model), then the first `PRINT_START`.

## Open questions for the builder

1. **Tool map: FINAL** (the builder confirmed 2026-11-24, via the slicer thread). 8 docks: T0–T4 0.4 CHT, T5 1.0 CHT, T6 0.4 standard (TPU), T7 0.25. If the builder's fit test shows 9 docks fit, T8 is the 0.6 CHT. For 9 docks: set `tool_count: 9`, add `variable_t8_x` / `variable_t8_dock_y`, and re-space every dock from the fit test (A3: 9 at 41 mm only fits on paper). The T8 macro already exists. T0 stays a 0.4 CHT, because every `G28` homes Z on T0.
2. Dock layout: front picked tentatively, final after the builder's fit test. To go back to rear docks, use the OPTION A block and swap A7's Y homing back to the front.
