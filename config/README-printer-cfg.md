# A7: printer.cfg (draft 1, 2026-11-24)

| File | What it is | Status |
|---|---|---|
| `printer.cfg` | The whole printer config for the Voron 2.4 400 + INDX on Kalico. Every unknown value is marked `### PH` in the file. | **Draft.** It loads in Kalico (see "Checked" below), but the placeholders must be filled before first power-up of motors and heaters. |
| `layout-front-docks.cfg` | Front-dock layout (A3 option B): Y homes to the **rear**, Y 0 to 395 (Fusion rear stop ~398.5, front stop ~-1; dock_y ~5, clearance_y ~31 with the 27 mm door buffer, provisional until the front stop is measured), QGL front points at Y 36, mesh_min Y 70, plus the mesh area and QGL points. **Active**, because it's the builder's tentative pick (2026-11-24), pending a fit test. | Placeholders (A3 estimates) |
| `layout-rear-docks.cfg` | Rear-dock layout (A3 option A): Y homes to the front, Y 87 to 490. Kept so either layout can be switched in. | Placeholders (A3 estimates) |

## Checked

The file was loaded by Kalico 122c70c in batch mode, using the Octopus H723 firmware built from A6's config and the INDX firmware from `board_configs/bondtech_indx_usb.config` (plus klipper_tmc_autotune and the INDX macro files from the wiki repo). Kalico accepted every section and option, and a test `G28 X` showed Kalico lowering all four AWD drivers to `home_current` 1.0 A, as A9 expected.

Re-checked 2026-11-24 with each layout file in turn (G28 Y lands at Y 404 for front docks and Y 87 for rear docks, as expected), together with A8's `indx/indx.cfg`, `indx/homing.cfg` and `macros/print_start.cfg` (now included): loads cleanly.

Not covered by that check: the `[beacon]` section (Beacon firmware has no build dictionary to test against, so it was left out of the test run), and anything that needs real hardware.

## What is final

- All Octopus pins, from A4's pin map (FINAL rows): AWD on MOTOR0/1/6/7, Z on MOTOR2_1 to 5, CPAP on FAN0 (PA8), bed SSR on HE1 (PA3), bed thermistor on TB (PF3).
- A9's sensorless settings (lines marked `[A9]`), unchanged.
- INDX sections copied from the Bondtech wiki (commit 566e4d1) and Kalico docs: `[indx]`, `[extruder]`, `[tmc2240 extruder]`, `[load_cell_probe]`, `[lis2dw]`, `[angle indx]`, `[neopixel indx]`, `[save_variables]`, `[respond]`, `[resonance_tester]` using the LIS2DW.
- CPAP `[fan]` uses `min_power` (not `off_below`) as INDX requires, `max_power: 0.8` from BTT. Calibration order is written in the file.
- Beacon: `register_as_probe: false`, `prefixed_probe_commands: true`. The load cell is the probe for Z homing and QGL.
- Z motors: YEJMKJ N17-P42-48 (1.8°, 2.3 A, 1.2 Ω, 2.0 mH, 0.60 N·m, from the builder's spec sheet). `run_current` 1.0 A to start, up to 1.2 A if QGL or Z skips. Z gearing is standard Voron 80:16.
- Temperatures (the builder, 2026-11-24): `chamber_top` on T0 (PF4), `chamber_low` on T1 (PF5), electronics bay on T2 (PF6), all Generic 3950. The bay thermistor drives the bay fans on FAN1 as `[temperature_fan electronics_bay]` (replaces the old `controller_fan`). **All three thermistors must be plugged in before Klipper starts.** An open one reads out of range and shuts Klipper down.
- SSR heatsink sensor `ssr_heatsink` on T3 (PF7), Generic 3950: console warning at 70 °C, bed off and print paused at 80 °C, Klipper shutdown at 90 °C. It is the measurement for the bed `max_power` 0.8 → 1.0 soak check (A10). Must be plugged in like the others.
- Fans (A13 plan): FAN1 skirt fans run by `temperature_fan electronics_bay`. FAN2 is the exhaust, a `temperature_fan` that reads chamber_top through a `temperature_combined` sensor, so chamber_top keeps its name. Its target is 55 °C, and the `EXHAUST MODE=print|purge|protect` macro changes it. FAN4 is the bed fans (`BED_FANS CHAMBER=`, with a loop that reads chamber_top). FAN5 is the driver fans (`controller_fan drivers`, all 8 steppers). Kalico has deprecated `off_below`, so these sections use `min_power` instead. Exhaust note: in watermark mode the fan is off below target, so `EXHAUST MODE=print SPEED>0` forces the target low and caps the speed at SPEED. A guard loop restores full speed at chamber_top ≥ 55 °C, and goes back to SPEED below 52 °C.
- Chamber lights: 24V LED strip on HE0 (PA0), `[output_pin chamber_lights]` PWM, 50% at boot. `LIGHTS S=0..100` sets the brightness (lighting thread, 2026-12-06).
- AWD motor model: `ldo-42sth48-2504ah`, confirmed from the builder's label photo (LDO-42STH48-2504AH(S35R), 1.8°). Klipper_tmc_autotune treats it as the 2504AC (1.2 Ω, 1.5 mH, 2.5 A). "(S35R)" is the longer AWD shaft per the builder (Fabreeko listing), not a different winding.

## Placeholders

| Value | Where | Who fills it in |
|---|---|---|
| Board serial paths (Octopus, INDX, Beacon) | `[mcu]`, `[mcu indxmcu]`, `[beacon]` | the builder, after flashing (G6, A6) |
| ~~Y homing direction~~ | `[stepper_y]` | Settled: the builder OK to home Y to the front (2026-11-24) |
| X/Y travel, `position_endstop`/`position_max` | `[stepper_x]`, layout files | Y limits, Y homing direction, mesh area and QGL points are in the two layout files. printer.cfg includes exactly one of them, at the very end so it overrides the sections above. To switch, swap the include line and the OPTION block in A8's `indx/indx.cfg`. X travel still waits on A3, and everything gets measured at bring-up |
| `dir_pin` inversions, all 8 motors | every stepper | Motion bring-up (A10, A9 prerequisite 3) |
| XY `run_current` 1.6 A | 4x `[tmc5160]` | Start value I chose (64% of the 2.5 A rating). Raise only if it skips; watch driver temperature at 52-54 V |
| Autotune `voltage` 52, `sgt` | `[autotune_tmc]` | Real LOP setpoint; sgt tuned per A9 section 5 |
| Z `position_max` 380 | `[stepper_z]` | Measured |
| Z homing speeds / `homing_retract_dist: 0` | `[stepper_z]` | Checked at bring-up (A10); INDX homes Z with the load cell |
| Load cell `z_offset` -0.15 | `[load_cell_probe]` | INDX starting value, tuned per machine |
| Bed PID values | `[heater_bed]` | `PID_CALIBRATE` at bring-up. Bed (Keenovo 1000 W 120V, 3950) and SSR (Omron G3NA-210B-UTU on an unrated heatsink) are final. `max_power: 0.8` to start, at the builder's request. Raise it to 1.0 after the A10 heatsink soak test (120 °C) passes. Bed `max_temp` is 125 °C, with a 150 °C thermal fuse installed |
| CPAP `min_power` 0.08 | `[fan]` | Measured: lowest duty where the blower reliably spins |
| Beacon `x_offset`/`y_offset` | `[beacon]` | From the INDX Beacon mount, measured or from CAD |
| Mesh area, `zero_reference_position`, QGL points and gantry corners | `[bed_mesh]`, `[quad_gantry_level]` | A3 travel; zero reference must match `probe_x/probe_y` in indx.cfg (A8) |
| `max_velocity` 300 / `max_accel` 3000 | `[printer]` | Raise after input shaper. INDX Sport mode uses these values |
| Filter fan (FAN3), house fan demand output (PG10/STOP2 + SET_PIN lines in EXHAUST), case lights, chamber heater | commented out at the end | After commissioning / the builder |
| Exhaust Noctua model, `min_power` 0.15 on exhaust and bed fans | FAN2, FAN4 | the builder (A13). Jumpers are final: FAN1 and FAN4 on VIN (24V), FAN2 and FAN5 on 12V |
| Bay fan `target_temp` 40 °C | `[temperature_fan electronics_bay]` | Starting value; fan thread / bring-up |

## Notes for A8 (INDX config)

- No `[safe_z_home]` and no other `[homing_override]` in printer.cfg. INDX `homing.cfg` is included and needs A9's `G4 P1000` patch.
- With Beacon not registered as the probe, scan the mesh with `BED_MESH_CALIBRATE PROBE_METHOD=proximity`. A plain `BED_MESH_CALIBRATE` taps every point with the load cell. Scan with the nozzle cold.
- `[extruder] nozzle_diameter` is T0's 0.4. Per-tool nozzles live in the slicer.
- `[indx] part_cooling_fan: fan` points the thermal model at the CPAP on the Octopus. The head's own part-cooling port is unused.

## Install notes for the Pi (A5)

- Needs `mainsail.cfg` from KIAUH, the INDX macros in `~/printer_data/config/indx/`, and klipper_tmc_autotune installed (A5 script 03 with `--autotune`). Without autotune, delete the four `[autotune_tmc]` sections and tune `driver_SGT` directly.
