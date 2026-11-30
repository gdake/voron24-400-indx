# Commissioning runbook: Voron 2.4 400 + Bondtech INDX

Task A10, draft 1, 2026-11-24. This takes the printer from "wired and flashed" to "every tool picks and parks, offsets set, ready for slicer test prints".

Phase numbers match the build plan ((private build plan) which counts from 0:

| Plan phase | In this runbook |
|---|---|
| 3 → 4 (new step) | **Stage F**: dock fit test, motors off, decides front or rear docks |
| 4 Electronics (gate only) | **Stage P**: first power-up checks before any driver or motor is fitted |
| 5 Software | **Stage S**: config onto the Pi, all three MCUs connect |
| 6 Motion bring-up | **Stage M**: drivers, directions, sensorless, head basics, load cell, G28, QGL |
| 7 INDX commissioning | **Stage T**: docks, heater model, CPAP model, tool changes |
| 8 Calibration | **Stage C**: Beacon, Z offsets, input shaper, XY offsets, PA |

One change from the plan's order: **load cell calibration moves from phase 7 into phase 6**, because the load cell is the Z endstop and the phase 6 gate (repeatable G28 and QGL) can't pass without it. This follows the INDX wiki ("do this before your first Z homing").

**How to use it.** Every step has a command and an **Expect**. If you see anything else, stop and send me the console output (and `~/printer_data/logs/klippy.log` if Kalico shut down). Each stage ends in a **Gate**: don't start the next stage until every line of the gate passes. Steps that need an answer from you first are marked **[BUILDER]**. Keep Mainsail's emergency stop (or `M112`) in reach for every step from Stage M on.

Detailed procedures this runbook calls into, rather than repeats:
- A5 `build/A5/pi5-host-setup.md` (Pi), A6 `build/A6/flash-checklist.md` (firmware), A9 `build/A9/sensorless-homing-procedure.md` (sensorless tuning), A4 `build/A4/wiring-plan.md` (wiring, jumpers).
- Config: A7 `build/A7/printer.cfg`, A8 `build/A8/indx/indx.cfg`, `indx/homing.cfg`, `macros/print_start.cfg`.

---

## Before you start: open decisions and what they block

Nothing here is settled by this runbook. Each row says the latest step you can reach without the answer.

| Open item | Why it matters | Blocks from |
|---|---|---|
| **Front or rear docks** (A3) | **Tentative: front docks** (the builder, 2026-11-24), final after the dock fit test (Stage F). Front: Y homes to the **rear**, `dock_dir: -1`, 8 docks at 42 mm (OPTION B in `indx.cfg`), Y limits per A3 option B. Rear (what the A7/A8 files still hold today): Y homes to the **front**, `dock_dir: 1`. This runbook keeps both variants until the builder decides. | M3 (hard stop check) and anything that moves Y under power. The config files must match the final choice by S4. |
| **Which 8 tools go in the docks** (asked in the slicer thread) | Tool number = dock number. T0 must be a 0.4 CHT, because every `G28` homes Z on T0. | T4 (dock measurement). Docks are measured by number, so the map has to be fixed before you label them. |
| **Z motor model** | Sets Z `run_current` and step angle (`full_steps_per_rotation`). 0.8 A in A7 is a stand-in. | M5 (any Z motion). |
| Z gear ratio 80:16 | Confirm the CNC Z drives use the 80T gear and 16T motor pulleys. | M5 |
| Bed heater (answered) | Answered in the wiring thread: Keenovo 400x400, 1000 W, 120 V AC, NTC100K B3950. Thermal fuse: **150 °C as installed** (the builder, 2026-11-28; it replaced the 135 °C plan), so `[heater_bed] max_temp` goes back to 125 and 120 °C bed targets are OK. Its current rating should be 10 A or more (bed draws 8.3 A). SSR is the Omron G3NA-210B-UTU on a finned heatsink (A4), so `max_power` starts at 0.8 (heatsink unrated) and goes to 1.0 only after the C1a/C1b soak checks pass. | C1 (bed heating). Bed SSR control wires stay off HE1 until then. |
| Pi → Link Board USB cable | Answered: umbilical to the head, Link Cable is 178 cm, so the Pi → Link Board USB cable must be **22 cm or shorter**, with the Link Board beside the Pi (2 m total, A4 §5). | S2 (INDX flash/connect) |
| Octopus first flash: SD card or DFU; Katapult yes or no | A6 is written for SD card, no Katapult. | S2 |
| Chamber thermistor on T0 (PF4) | Answered: you have one for T0. Its type is still needed to uncomment `[temperature_sensor chamber]` in A7 (watches the 60 °C head-ambient limit, used by PRINT_START). | Only heat-soak work in phase 9 |
| How many of the INDX heater calibrations to run (see T2) | Wiki says "once per tool type", but `SAVE_CONFIG` writes one `[indx]` section. Not documented in our copy of the wiki. | T2 for the 0.6, 1.0, 0.25 and 0.4 standard tools |

---

## Stage F: Dock fit test (between plan phases 3 and 4)  [BUILDER]

Right after the gantry, X carriage and INDX head are on, **before final wiring and panels**. Motors off throughout; everything is moved by hand. Details: `build/A3/README.md` and `layout.md` section 7 (checks G-A3-1 to 6).

| # | Step | Expect |
|---|---|---|
| F1 | I design and send a short test rail bracket with slotted dock positions at 41, 42 and 44 mm spacing (CadQuery, STEP/STL). Print it. | Bracket fits the 1515 rail at the chosen end (front for the tentative layout). |
| F2 | Fit 3 docks on it. Head on the carriage with a tool seated and the **CPAP duct fitted**. | — |
| F3 | Push the head by hand into each front corner, to the outermost dock position, and into each dock. | Head reaches the outer dock and the front corners. Duct clears the tools in the neighbouring docks at the spacing you'd use. Note the smallest spacing that clears. |
| F4 | Set dock height with the `INDX_Dock_calibration_tool.stl` jig. | Jig sits correctly; the dock height can be reached on the rail. |
| F5 | Measure the A3 checks (layout.md §7) while it's all assembled. Send me the numbers and photos. | — |

**Gate F:** the builder confirms front or rear docks and the dock spacing. Then I (and the A3/A7/A8 threads) switch the config files to that layout before S4. If the result is rear, Y homes to the front; if front, Y homes to the rear and the M3/M6 hard-stop checks are at the rear.

---

## Stage P: First power-up (end of plan phase 4)

Do all of this with **no stepper drivers in their sockets, no motors plugged in, bed SSR control wires off HE1, and the INDX Link Board disconnected**.

| # | Step | Expect |
|---|---|---|
| P0 | Mains side per A4 §10: IEC inlet with switch and fuse rated 15 A (UL) with a 12–15 A slow-blow fuse, 16 AWG from the inlet to the Wago L/N split and on the bed circuit, 18 AWG to each PSU. Plug into its own 15 A wall circuit, not a shared power strip. | Matches A4. |
| P1 | Mains off and unplugged. Meter on continuity/ohms: inlet PE pin to each of LRS-350 FG, RS-25-5 FG, LOP-600 marked mounting hole, DIN rail, bed plate, frame lug. | Every reading under 1 Ω (A4 §4). |
| P2 | Check DC polarity of every supply lead into the Octopus (POWER and MOTOR-POWER), the Link Board leads and the CPAP adapter. Check all three PSU −V terminals are tied at one point. | Red/+ to +V everywhere. Single common 0V point. |
| P3 | Octopus jumpers per A4 §8: MOTOR0/1/6/7 on **HV**, MOTOR2–5 on **VIN**; SPI mode jumpers under 0/1/6/7, UART under 2–5; DIAG on **M0 and M1 only**; USB 5V jumper **off**; FAN0 jumper VIN. Photograph the board. | Matches A4 §8. Send me the photo if unsure. A TMC2209 on an HV slot is destroyed at power-on. |
| P4 | **LOP-600-54 alone.** Disconnect its output from the Octopus MOTOR-POWER input. Power it on, meter on its output terminals, turn the trimpot to **52.0 V**. Power off. | 52.0 V ±0.2 V. Never above ~54 V: the LOP's own over-voltage protection (59.4 V+) does **not** protect the 56 V drivers. Leave the trimpot alone after this. |
| P5 | RS-25-5 alone: set its output so the Pi's GPIO 5V pin will see about 5.1 V under load. Start at 5.15 V at the terminals. | 5.1–5.2 V. Re-check at the Pi pins in S1 under load. |
| P6 | LRS-350-24 alone: measure output. | 24.0 V ±0.5 V. |
| P7 | Reconnect LOP → Octopus MOTOR-POWER. With the P3 jumpers set and drivers still out, power everything and meter VM at each driver socket (A4 §8). | MOTOR0/1/6/7 about 52 V. MOTOR2–5 about 24 V. Octopus power LED on. Nothing hot, no smell. |
| P8 | Power off, wait for the LEDs to go out. Fit the four TMC5160T Pro in M0/1/6/7 and the TMC2209s in M2–5 (check orientation against BTT's silkscreen). **Motors still unplugged.** | — |

**Gate P:** P1–P8 pass. Wiring and jumper photo agrees with A4.

---

## Stage S: Software (plan phase 5)

| # | Step | Expect |
|---|---|---|
| S1 | Pi set up per A5 steps 1–10. Then under load (screen on, all USB devices plugged): `vcgencmd get_throttled` and meter the GPIO 5V pin. | `throttled=0x0`. 5.0–5.2 V at the pins. |
| S2 | **[BUILDER]** Flash per A6 Stage 0–4 (Octopus, INDX head, Beacon). The LOP can stay off while flashing (A6 0.4). | A6 4.1: exactly three `/dev/serial/by-id/` entries (`usb-Klipper_stm32h723xx_…`, `usb-Bondtech_INDX_…`, `usb-Beacon_Beacon_RevH_…`). |
| S3 | Copy config to the Pi: A7 `printer.cfg` → `~/printer_data/config/printer.cfg`; A8 `indx/indx.cfg` and `indx/homing.cfg` → `~/printer_data/config/indx/` (replacing the copies A5 made; keep `indx-tc-macros.cfg` and `indx-cal.cfg` from A5); A8 `macros/print_start.cfg` → `~/printer_data/config/macros/`. Paste the three serial paths into `[mcu]`, `[mcu indxmcu]`, `[beacon]`. Send me the three paths too, so A7 gets them. | `bash ~/A5/scripts/04-check-usb.sh` prints `serial:` lines that match printer.cfg character for character. |
| S4 | **[BUILDER] layout check before restart:** confirm `indx.cfg` (`dock_dir`, spacing, `clearance_y`) and `printer.cfg [stepper_y]` (homing direction, limits) match the layout fixed at Gate F. Front docks: `dock_dir: -1`, `homing_positive_dir: true`. Rear docks: `dock_dir: 1`, `homing_positive_dir: false`. | Layout in both files matches your choice. |
| S5 | LOP **on** (TMC5160s need motor voltage, or Kalico can't talk to them over SPI and shuts down with a TMC error). Motors still unplugged. `FIRMWARE_RESTART`. | Mainsail shows Kalico ready, or only a TMC "open load" or similar warning from drivers with no motor attached. **Send me any error before going on.** `indxmcu` and `mcu` both listed as connected (Machine tab → System Loads / MCU info). |
| S6 | `QUERY_ENDSTOPS` | `x: open`, `y: open`, `z: open` (z is the load cell; it may also read open with no tool). If x or y says TRIGGERED, the `!` on that `diag1_pin` is wrong (A9 §4.2). |
| S7 | Temperatures panel. | `extruder` (INDX IR sensor), `indx_board`, `indx_bracket`, `octopus`, `raspberry_pi`, `heater_bed`, `chamber_top` (T0), `chamber_low` (T1), `electronics_bay` (T2) and `ssr_heatsink` (T3) all show plausible room temperature. **All four T0–T3 thermistors must be plugged in before the first Kalico start**, or it shuts down on an open sensor. Bed reads room temperature with the SSR wires still off HE1. A bed reading of −14 °C or 0 °C means an open or wrong thermistor. |
| S8 | Beacon: `BEACON_QUERY` (prefixed because `prefixed_probe_commands: true`). | A frequency/distance reading, no error. |
| S9 | `ACCELEROMETER_QUERY CHIP=lis2dw` | One line of X/Y/Z values. One axis reads roughly ±9800 (gravity), depending on how the board sits. |

**Gate S:** all three MCUs connected in Mainsail, no errors in the console after a `FIRMWARE_RESTART`, all temperatures plausible. (This is the plan's phase 5 gate.)

---

## Stage M: Motion bring-up (plan phase 6)

Power off before plugging or unplugging any motor, every time. A stepper unplugged under power can kill its driver.

### M1. Drivers report correctly

| # | Step | Expect |
|---|---|---|
| M1.1 | Power off. Plug in the 4 XY motors (M0 B-rear, M6 B-front, M1 A-rear, M7 A-front per A4). Leave Z unplugged unless the Z motor model is known. Power on, `FIRMWARE_RESTART`. | Kalico ready, no TMC errors. |
| M1.2 | `DUMP_TMC STEPPER=stepper_x`, then `stepper_x1`, `stepper_y`, `stepper_y1`. | Each prints registers with no error. `GSTAT` shows no `uv_cp` or `drv_err`. |
| M1.3 | `grep -i "autotune_tmc set stepper_x thigh" ~/printer_data/logs/klippy.log \| tail -2` | A `thigh` line whose velocity in brackets is well above 80 mm/s (A9 §1.7). Note the number in the A9 tuning record. |

### M2. Belts, gantry and AWD sync (power off)

| # | Step | Expect |
|---|---|---|
| M2.1 | Belts at about 10 lb, AWD front pulleys synced per the LDO AWD README (motors off, loosen front pulley grubs, tension, enable, re-tighten). To enable all four motors for the re-tighten: `SET_STEPPER_ENABLE STEPPER=stepper_x ENABLE=1` for each of x, x1, y, y1. | Gantry moves freely by hand across the whole XY range with no tight spot. |

### M3. Hard stops and travel by hand  [BUILDER: needs the dock layout answer]

| # | Step | Expect |
|---|---|---|
| M3.1 | `M84`. Seat a tool on the head by hand (any tool, empty). Push the gantry slowly to the **homing end of Y** (front for rear docks, rear for front docks) and the carriage to the **right X** end. | Only rigid metal touches: XY joints against the AWD drive frames for Y, carriage against the right XY joint for X. Head, tool, Beacon, CPAP hose and cable chains clear. Nothing mounted on the front face of the X beam (A3/A9). |
| M3.2 | Same push to the other three limits. At the dock end, stop well short of the docks if they're mounted. | Note roughly how far each end is from where you expect; A7's limits are CAD estimates ±10 mm. |

### M4. XY motor directions

Do every buzz check with the head near the bed centre. `STEPPER_BUZZ` moves one motor 1 mm forward then back, 10 times, with the others unpowered.

| # | Step | Expect |
|---|---|---|
| M4.1 | `STEPPER_BUZZ STEPPER=stepper_x`. Watch which way the head moves first on each buzz. Then `STEPPER_BUZZ STEPPER=stepper_x1`. | **The head's first move is the same direction for both.** If x1 is opposite, add or remove `!` on `[stepper_x1] dir_pin`, `FIRMWARE_RESTART`, re-check. |
| M4.2 | Same for `stepper_y` then `stepper_y1`. | Same rule: y1 first move matches y. |
| M4.3 | Only after M4.1 and M4.2 pass (a reversed partner fights its pair on the first real move): `SET_KINEMATIC_POSITION X=200 Y=250 Z=50`, then `G91`, `G1 X10 F1200`, `G1 Y10 F1200`, `G90`. | `G1 X10` moves the head **right**, `G1 Y10` moves it **toward the rear**. |
| M4.4 | If M4.3 is wrong, fix by the table below, re-run M4.3. **Always flip a primary and its partner together.** | |

| `G1 X10` moved the head… | `G1 Y10` moved it… | Fix |
|---|---|---|
| right | rear | Correct |
| left | front | Flip `dir_pin` on all four: x, x1, y, y1 |
| front or rear | left or right | One belt is reversed. Flip `stepper_x` + `stepper_x1`, re-test. If it's now "left/front", flip those two back and flip `stepper_y` + `stepper_y1` instead |
| right | front | The A and B motor pairs are swapped. **Stop and send me this**; the fix is swapping the two pin blocks in printer.cfg (and keeping the DIAG pins with the right motor), not a dir flip |

### M5. Z motors  [BUILDER: needs the Z motor model]

| # | Step | Expect |
|---|---|---|
| M5.1 | I update Z `run_current` and `full_steps_per_rotation` from the motor model. Power off, plug in the four Z motors. Power on, `FIRMWARE_RESTART`. `DUMP_TMC STEPPER=stepper_z` (and z1, z2, z3). | No TMC errors. |
| M5.2 | `STEPPER_BUZZ STEPPER=stepper_z`, then `stepper_z1`, `stepper_z2`, `stepper_z3`. | Each corner's **first move is up**. Flip `!` on any that move down first. Z0 front-left, Z1 rear-left, Z2 rear-right, Z3 front-right (A4/A7). Check the right corner moves for each name. |

### M6. Sensorless X/Y homing (A9)

Follow A9 sections 2–6 in full. In short:

| # | Step | Expect |
|---|---|---|
| M6.1 | Docks **empty** (or not yet mounted) for all sensorless tuning (A9 prereq 7). | — |
| M6.2 | A9 §4 kill-switch test: `AUTOTUNE_TMC STEPPER=stepper_y SGT=-64`, then `G28 Y`. Hand on `M112`. Repeat for X. The INDX override lifts Z first; with Z unhomed, that hop is expected. | The head barely moves before homing reports done or errors. If it keeps travelling: `M112` at once, DIAG path is wrong. |
| M6.3 | A9 §5: find `max_sens` and `min_sens` for Y, then X, pick `sgt`, write it into `[autotune_tmc stepper_y]` / `[autotune_tmc stepper_x]` `sgt:`, `RESTART`. Fill in the A9 tuning record (date, LOP 52 V, values). | Window `min_sens − max_sens` of 5 or more. |
| M6.4 | A9 §6 tests 1, 2 and 5 (10× G28 Y, 10× G28 X, current logging). | All pass. |

If the LOP is ever changed from 52 V: update all four `[autotune_tmc] voltage:` lines and redo M6.3.

### M7. INDX head basics (no heat yet)

| # | Step | Expect |
|---|---|---|
| M7.1 | Head LEDs: `SET_LED LED=indx RED=0 GREEN=0.3 BLUE=0` then `SET_LED LED=indx RED=0 GREEN=0 BLUE=0`. | Head LEDs go green, then off. |
| M7.2 | Extruder direction, no filament, no tool or an empty tool: `M302 P1`, `G91`, `G1 E10 F300`, `G90`, `M302 P0`. | The DX gear turns the way that feeds filament down through a tool. If not, flip to `dir_pin: !indxmcu:motor_dir` in `[extruder]`, `RESTART`. |
| M7.3 | CPAP: hose and duct fitted in their final position. `M106 S255`, then `M106 S20`, `M106 S5`, `M107`. | Blower runs at full, then visibly slower, still turning at S5. If it stops at low settings, raise `[fan] min_power` until it just turns at `M106 S3`. Write down the value; it goes in before T3. |

### M8. Load cell calibration (INDX wiki "Load cell calibration")

| # | Step | Expect |
|---|---|---|
| M8.1 | **Head empty.** `CALIBRATE_LOAD_CELL` | Homes X and Y (sensorless), opens the latch, tares the empty head. No error. |
| M8.2 | Seat an **empty** tool (no filament in it) on the head by hand. `CALIBRATE_LOAD_CELL_APPLY GRAMS=1600` | Latch locks, samples, unlocks again. Console reports the result. |
| M8.3 | Lift the tool off. `SAVE_CONFIG` | Kalico restarts, `[load_cell_probe]` has `counts_per_gram` and `reference_tare_counts` in the SAVE_CONFIG block at the bottom of printer.cfg. |
| M8.4 | `M84`. Seat **T0** (the 0.4 CHT that will live in dock 0) by hand. `MANUAL_TOOL_SEAT TOOL=0` | Console confirms T0 recorded as on the head. |

### M9. First full G28, Z and QGL

| # | Step | Expect |
|---|---|---|
| M9.1 | Bed clear. Nozzle cold. `G28` | Z hop, Y homes (front for rear docks), 1 s pause, X homes right, head moves to probe_x/probe_y (200, 200 placeholder), Z homes on the load cell with a gentle touch, lifts to 10 mm. No dock trip (T0 is already recorded). |
| M9.2 | Tune Z homing only if M9.1 shows a problem: A7 left `homing_retract_dist: 0` and speed 2 for the load cell. | Report what you see; I'll adjust. |
| M9.3 | Measure travel. Jog in small steps to each XY limit you noted in M3 and read the position. | Send me X min/max, Y min/max reached without anything touching. I update `position_min/max`, mesh and QGL points, and `probe_x/probe_y` = bed centre (it must stay equal to `[bed_mesh] zero_reference_position`). |
| M9.4 | Paper or feeler test: `G0 Z0.2` at the probe point. | Nozzle is close to 0.2 mm off the bed. If it's far off, adjust `[load_cell_probe] z_offset` (start −0.15) and re-test. |
| M9.5 | `QUAD_GANTRY_LEVEL` | Four corners probed with the load cell, converges under `retry_tolerance` 0.0075 within 5 retries. |
| M9.6 | `G28 Z`, then `QUAD_GANTRY_LEVEL` again. | Converges on the first or second pass. |
| M9.7 | A9 §6 tests 3 and 4 (full G28 ×5 with T0, repeatability loop). For the "heaviest tool" half of test 3, seat that tool by hand (`MANUAL_TOOL_REMOVE`, swap, `MANUAL_TOOL_SEAT TOOL=<n>`) and run `G28 X Y` only: a full `G28` would try to swap it for T0, which INDX refuses until the docks are measured. Put T0 back afterwards. | Repeatability ≤ 0.05 mm on X and Y. |
| M9.8 | Max Z: jog up to the top and read Z. | Send me the value for `[stepper_z] position_max` (380 placeholder). |

**Gate M (plan phase 6):** repeatable G28 (A9 tests 1–5 pass, repeatability ≤ 0.05 mm) and QGL converges, with no dock contact. A9 test 6 (hot) waits until the bed can heat (C1).

---

## Stage T: INDX commissioning (plan phase 7)

### T1. Docks on the rail

| # | Step | Expect |
|---|---|---|
| T1.1 | **[BUILDER]** Tool map settled (which tool in which dock, T0 = 0.4 CHT). Label each dock with its number. | Map recorded in A11's `gen.py` list and the A8 README. |
| T1.2 | Mount the docks per INDX wiki "2. Mount the Dock", using the printed `INDX_Dock_calibration_tool.stl` jig on a tool in the head to set height (2 mm offset between docked and picked-up position). Printer can be off. Optional: use the jig with the head jogged to each planned X to align X. | Every dock at the same height, square to the rail, fixed. |
| T1.3 | Tools go into docks only after T2 for that tool. | — |

### T2. Heater model (`INDX_CALIBRATE`)

The heater refuses to heat until this has run.

| # | Step | Expect |
|---|---|---|
| T2.1 | T0 on the head (recorded with `MANUAL_TOOL_SEAT TOOL=0`), no filament, nozzle cold, CPAP off (`M107`), printer idle. Head lifted well clear of the bed. Nothing flammable near the head. | — |
| T2.2 | `INDX_CALIBRATE` | Tunes the coil drive timings, then a heat/hold/cool cycle. Completes without `ErrorTempDiff` or `ErrorHeatMax`. |
| T2.3 | `SAVE_CONFIG` | Restarts; `[indx]` coil and `model_*` values appear in the SAVE_CONFIG block. Never edit them by hand. |
| T2.4 | `M104 S200`, wait, then `M104 S0`. Watch `indx_board` and `indx_bracket`. | Reaches 200 °C within ±5 °C and holds. Head board and bracket temperatures stay well under 60 °C. |
| T2.5 | **[BUILDER / open]** Other tool types (0.6 CHT, 1.0 CHT, 0.4 standard, 0.25). The wiki says run it "once per tool type", but the result is one `[indx]` section. I don't know yet whether re-running it for the 1.0 CHT overwrites T0's model. I'll find out before you need it; don't run a second `INDX_CALIBRATE` until then. | — |

### T3. CPAP fan model (`INDX_FAN_CALIBRATE`)

| # | Step | Expect |
|---|---|---|
| T3.1 | `[fan] min_power` set to the value from M7.3, `RESTART`. Hose and duct in final position. | — |
| T3.2 | `G28`, then `G0 X200 Y200 Z0.2` (bed centre, about print height over a **clean** bed). | Nozzle about 0.2 mm off the bed. |
| T3.3 | `INDX_FAN_CALIBRATE BREAKS=50 MIN_SPEED=0.01 HOLD_TIME=20` | **Watch the blower change speed at every step.** If it stops changing at the low end, `min_power` is still too low: abort, fix, re-run. |
| T3.4 | `SAVE_CONFIG` | `part_cooling_fan_a` / `_k` saved. |
| T3.5 | Never raise `max_model_error` to stop a model shutdown later. The fix is always the fan calibration (wiki). | — |

### T4. Dock positions (per tool, in tool order)

Smallest jog step (0.1 mm). Never jog toward the docks in Y before X is right. Hand on the emergency stop. **Re-home before recording anything, and after any bump.**

| # | Step | Expect |
|---|---|---|
| T4.1 | `G28` (T0 still recorded on the head). | Normal home. |
| T4.2 | Pick dock **n** (start with 0). Put tool n on the head by hand: `MANUAL_TOOL_REMOVE` for the current one, lift it off, seat tool n, `MANUAL_TOOL_SEAT TOOL=n`. | Tool n recorded. |
| T4.3 | Jog in X to line the tool up with dock n. `READ_DOCK_POSITION TOOL=n` (A8 recommends this over `CALIBRATE_DOCK_X`, which homes Y then X with no pause and can false-stall X). | Console reports `t{n}_x`. Write it down. |
| T4.4 | Jog Y toward the dock in 0.1 mm steps until the tool is fully seated in it. `CAL_SET_DOCK_Y` | Console reports `t{n}_dock_y`. Write it down. |
| T4.5 | Jog Y back out toward the bed by about 40 mm. The latch is still locked, so the tool comes out of the dock with the head. That's expected. | Tool still on the head, clear of the dock. |
| T4.6 | Repeat T4.2–T4.5 for every dock. Re-seat T0 and `G28` between tools if anything bumped. | 8 pairs of numbers. |
| T4.7 | Put all 16 values in `indx.cfg`. Set `clearance_y` = lowest `dock_y` − 26 (rear docks) or highest + 26 (front docks). Send me the numbers too and I'll check spacing and limits against `[stepper_y] position_max`. | `position_max` at least 2 mm beyond the deepest dock_y (rear) or `position_min` 2 mm beyond the shallowest (front). |
| T4.8 | Set `variable_docks_calibrated: True`. `RESTART`. Put each tool in its own dock, T0 on the head (`MANUAL_TOOL_SEAT TOOL=0`). | Kalico loads; no "clearance_y" refusal. |

### T5. First tool changes

| # | Step | Expect |
|---|---|---|
| T5.1 | `G28` | Normal home, no dock trip. |
| T5.2 | `PARK_TOOL` | Head moves to clearance_y, along to dock 0, drops T0 in it, backs out. Park seat check passes (`park_min_change_g`). |
| T5.3 | `T0` | Picks T0 back up. Pickup seat check passes. Nozzle heats only if a temperature was asked. |
| T5.4 | `T1`, `T2` … `T7`, then `T0`. One at a time, watching each. | Every pickup and park clean. Load-cell readings for seated tools roughly 1100–1900 g (wiki). |
| T5.5 | If any pickup or park fails: don't retry at speed. Re-check that dock's `t{n}_x` and `dock_y` (T4). | — |
| T5.6 | Heated test: `T0`, `M109 S220`, `G1 E5 F120` with filament loaded via `LOAD_FILAMENT TOOL=0 TYPE=PLA` (or the material you'll load), `PARK_TOOL`. | Heats, extrudes, heater turns off before park. |
| T5.7 | **20× pick and park per tool** (plan's gate). Send me the console text from one cycle and I'll give you a macro that loops it and counts failures. | 160 changes, every seat check passes, no re-home triggered. |
| T5.8 | `T9` (and `T8`) | Clear "not configured" error, nothing moves. |
| T5.9 | `G28` with T3 on the head. | Parks T3, fetches T0, homes Z on T0. |

**Gate T (plan phase 7):** every docked tool picks and parks 20 times with seat checks passing; `G28` from any tool returns to T0; heater and fan model calibrated with no model shutdowns.

---

## Stage C: Calibration (plan phase 8)

| # | Step | Expect |
|---|---|---|
| C1 | Bed: Keenovo 1000 W, 120 V (8.3 A), NTC100K B3950 = `sensor_type: Generic 3950`. SSR: **Omron G3NA-210B-UTU on a finned heatsink** (A4). Before connecting: **150 °C** thermal fuse (as installed, the builder 2026-11-28; current rating 10 A or more) fixed to the bed plate in series on the switched leg, bed circuit in 16 AWG, bed plate bonded to PE (A4 §10). `[heater_bed] max_power` starts at **0.8** (the builder 2026-11-24: the heatsink has no visible rating, so be cautious until the C1a soak proves it). It goes to 1.0 only after C1a passes (C1b). **Kalico must already be flashed on the Octopus (S2) before the SSR control wires touch HE1**: factory firmware can switch heaters on (Voron warning). Power off, connect SSR + to HE1 +, SSR − to HE1 −. Power on, `M140 S40`: the SSR LED should follow the heater and the bed should warm. Then `PID_CALIBRATE HEATER=heater_bed TARGET=110`, `SAVE_CONFIG`. | SSR LED switching on `M140 S40`, bed warms. PID completes with no `verify_heater` error. |
| C1a | **SSR heat gate, at max_power 0.8.** Run it with the **bed fans on**, the worst case for bed heater duty (A13): `M190 S120`, then `BED_FANS CHAMBER=50`, then hold 30 minutes at 120 °C (your highest bed target, so the worst case). (The bed fans only run once the bed is within 3 °C of target and stop when `chamber_top` reaches the CHAMBER value.) Watch `ssr_heatsink` (T3, PF7, thermistor on the SSR heatsink) in Mainsail. A7's `_SSR_HEATSINK_CHECK` warns at 70 °C and turns the bed off (pausing any print) at 80 °C; Kalico shuts down at 90 °C. | `ssr_heatsink` stays under about 60–70 °C for the whole 30 minutes, with no 70 °C warning. **If hotter:** stay at 0.8 (or lower), improve airflow over the heatsink, repeat the soak, and tell me. |
| C1b | Only if C1a passed: set `max_power: 1.0`, `RESTART`, re-run `PID_CALIBRATE HEATER=heater_bed TARGET=110` and `SAVE_CONFIG` (the PID values depend on max_power), then repeat the C1a 30-minute soak at 1.0 with `BED_FANS CHAMBER=50`. Afterwards `BED_FANS CHAMBER=0`. | `ssr_heatsink` still under about 60–70 °C at 1.0, no warning. If not, go back to 0.8 and keep it there. |
| C2 | A9 §6 test 6 (hot sensorless, bed 110 °C, chamber soaked). | Still passes; if not, re-tune `sgt` hot (A9). |
| C3 | Beacon offsets: **[BUILDER]** Beacon `x_offset`/`y_offset` from the INDX Beacon mount (CAD or measured). Then, nozzle cold, T0 on head, after `G28` and `QUAD_GANTRY_LEVEL`: `BEACON_CALIBRATE` | Beacon model saved (`SAVE_CONFIG`). |
| C4 | `BED_MESH_CALIBRATE PROBE_METHOD=proximity` (never plain `BED_MESH_CALIBRATE`, which taps every point with the load cell). | Fast scan, no errors, mesh shown in Mainsail. Send me the range. |
| C5 | Z offsets: all tools empty of filament (wiki prerequisite). `CAL_Z`, then `CAL_CHECK_OFFSETS`. Optional hot version: `CAL_Z NOZZLE_TEMP=150 SOAK=10` with clean nozzles. | T0 sets the global Z; T1–T7 offsets reported, each repeatable to a few hundredths. |
| C6 | Input shaper with the head accelerometer: `G28`, `QUAD_GANTRY_LEVEL`, `SHAPER_CALIBRATE` (uses `[resonance_tester]` probe point, bed centre). | Recommended shaper for X and Y; `SAVE_CONFIG`. Watch `klippy.log` for "Timer too close" or lost-communication lines: Beacon on the head USB port shares the Link Board link (A5). |
| C7 | Raise `max_velocity`/`max_accel` in `[printer]` to the shaper's suggested accel. | No skipped steps on a speed test. |
| C8 | XY tool offsets **[BUILDER: which method]**: print-and-adjust (wiki Method 1, T0+T1, T0+T2 … always against T0), Nudge, or nozzle camera (`CAL_ONE` → `CAL_TWO` → `CAL_THREE`). | Offsets saved as `t{n}_offset_x/y`. |
| C9 | Pressure advance per nozzle size (0.25, 0.4 CHT, 0.4 std, 0.6, 1.0). Values go in the A11 filament/process profiles. | One PA per nozzle size and material. |
| C10 | `PRINT_START` dry run from the console, single tool: `PRINT_START BED=60 TOOL=0 TOOL_TEMP=210 CHAMBER=0 MATERIAL=PLA TOOLS_USED=0,`. Then `PRINT_END`. | Bed heats, G28, QGL, G28 Z, Beacon scan, heats T0, purge line at the A8 purge position (placeholder: check it's reachable after M9.3), then parks. |

**Gate C (plan phase 8):** single-tool test prints within tolerance on every nozzle. Then phase 9 (A11 slicer profiles and the first multi-tool print).

---

## Values to send back to me as you go

| From step | Value | Goes into |
|---|---|---|
| S2/S3 | Three serial paths | A7 printer.cfg |
| M1.3 | autotune `thigh` velocity | A9 record |
| M4/M5 | Which `dir_pin`s you flipped | A7 |
| M6.3 | `sgt` X and Y, window, LOP volts | A7 + A9 record |
| M7.3 | CPAP `min_power` | A7 |
| M9.3, M9.8 | XY limits, Z max | A7 + A8 (probe point, purge, mesh, QGL) |
| M9.4 | Load cell `z_offset` | A7 |
| T4.7 | 8× `t{n}_x`, `t{n}_dock_y` | A8 |
| C3 | Beacon offsets | A7 |
