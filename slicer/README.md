# A11: OrcaSlicer profiles for the Voron 2.4 400 + Bondtech INDX (8 or 9 docked tools)

Built for **OrcaSlicer 2.5.2** (the builder's version). Draft 3, 2026-11-26. Draft 1 assumed 10 docks; A3 found that only 8 fit (9 is possible if the dock fit test allows tighter spacing), so there are now two printer presets.

## What's here

| File | What it is |
|---|---|
| `INDX-OrcaSlicer-2.5.2-presets.zip` | All 23 presets in one file. Import this. |
| `orca/printer/Voron 2.4 400 INDX 8T.json` | Printer preset with 8 tools (current plan) |
| `orca/printer/Voron 2.4 400 INDX 9T.json` | Same, plus the 0.6 as T8, if 9 docks fit |
| `orca/process/*.json` | 5 process presets (layer heights per tool mix) |
| `orca/filament/*.json` | 16 filament presets (Bambu, eSUN, Generic) |
| `gen.py` | The script that generated them, so the set can be rebuilt when the tool map, filament list or bed size changes |

## How to import

1. OrcaSlicer → **File → Import → Import Configs…**
2. Pick `INDX-OrcaSlicer-2.5.2-presets.zip` (Orca imports every preset in the zip).
3. Select printer **Voron 2.4 400 INDX 8T** (or **9T** if the fit test gives you a ninth dock). The filaments and processes tagged `@INDX` work with both.
4. In the filament list on the Prepare tab you'll see 8 (or 9) slots, one per tool. Pick a filament for each tool you load.

The presets inherit from OrcaSlicer's own system presets (`Voron 2.4 350 0.4 nozzle`, the Voron processes, and the Bambu/eSUN/Generic filaments in Orca's filament library), so the files only hold what differs. They were checked against the 2.5.2 source: every key exists and sits in the right preset type, every inherited preset exists in 2.5.2, and every per-tool list matches the tool count. **Tested 2026-11-26 with OrcaSlicer 2.5.2's command-line slicer on the desktop PC** (headless, throwaway data folder in C:\c\orca-test). Not yet imported into the Orca app itself.

Test results (8T printer):
- Two-tool job (PLA on T0, PETG on T1, 0.20mm Standard) sliced cleanly: `PRINT_START BED=.. TOOL=0 TOOL_TEMP=220 CHAMBER=0 MATERIAL=PLA TOOLS_USED=0,1,`, then one `CHANGE_TOOL TOOL=1 TEMP=230` + `M400` + `T1` per change, plus a prime tower.
- A job using T7 (0.25) with 0.28mm Draft was refused ("Layer height cannot exceed nozzle diameter"), as intended. The same job sliced fine with 0.20mm Standard.

Two fixes came out of the test (draft 3):
1. Processes and filaments now attach to the printers by a condition on the printer notes (`printer_notes=~/.*Bondtech INDX.*/`; the 0.6-only process needs "9 docked tools") instead of a list of printer names. Orca's command line compares name lists against the printer's built-in parent, so the list never matched.
2. Bridge line width is 0 (auto, which follows each tool's solid-infill width). Orca rejects any % bridge width on a printer that has both the 1.0 and the 0.25 nozzle, because it scales the % by the largest nozzle and caps it at the smallest.

Also from the test: the bed temperature came out as the Cool Plate value (35°C for PLA), so the printers now enable plate types and default to **Textured PEI Plate**. You pick the plate per project in Orca.

## Tool map

**Final, confirmed by the builder 2026-11-24.** Drop order: the 0.6 goes first, then one 0.4 CHT. Tool numbers are the same on both printers, so a project sliced for 8T still lines up on 9T.

| Tool | Nozzle | Use | On 8T | On 9T | Layer range in Orca |
|---|---|---|---|---|---|
| T0 to T4 | 0.4 CHT | everyday colours and materials | yes | yes | 0.08 to 0.28 |
| T5 | 1.0 CHT | high flow / high volume | yes | yes | 0.25 to 0.70 |
| T6 | 0.4 standard (non-CHT) | flexibles (TPU) | yes | yes | 0.08 to 0.28 |
| T7 | 0.25 standard | fine detail | yes | yes | 0.06 to 0.18 |
| T8 | 0.6 CHT | stronger/faster parts | no | yes | 0.12 to 0.42 |

Not docked: one 0.4 CHT (and the 0.6 on 8T). T0 is the tool INDX fetches for homing and Z probing, so a 0.4 CHT sits there. Each tool number must match the dock the tool lives in (A8's `indx.cfg`). To change it later, edit the `TOOLS` list at the top of `gen.py` and re-run it.

## Settings that matter for INDX

**Printer preset**
- *Change filament G-code* is the INDX wiki snippet: `CHANGE_TOOL TOOL={next_extruder} TEMP={new_filament_temp}` then `M400`. `new_filament_temp` gives the incoming tool its own (first-layer-aware) temperature.
- OrcaSlicer adds a bare `T<n>` after that snippet. INDX's `T<n>` macros just call `CHANGE_TOOL`, which does nothing when that tool is already on the head. **So `indx.cfg` needs a `T<n>` macro for every tool** (the stock file only has T0 to T3). A8 has T0 to T9.
- *Single Extruder Multi Material* is **off** (it's for filament switchers; the wiki says it must be off for a tool changer).
- *Wait for temperature on wipe tower* is **off**, because `CHANGE_TOOL` already waits (M109) once the tool is seated.
- Tool offsets in Orca are **0** on purpose. INDX applies each tool's XY/Z offset in firmware (`SET_GCODE_OFFSET`) after pickup, so the slicer must not add them again.
- Retract on tool change is 0. The INDX macros do their own filament moves during a swap.
- Tool change time is 14 s (Bondtech's figure). It only affects the time estimate.
- Bed temperature uses the hottest filament in the job.

**Prime tower / purge (process presets)**
- Prime tower on, 30 mm wide, 15 mm³ prime per change, 3 mm brim. INDX barely oozes and each tool has its own filament, so there's no colour flush; the tower only re-primes the cold nozzle. The wiki says the tower is recommended but can be tried off for single-material-per-layer jobs.
- *Tower interface features* stays **off**. With it on, Orca heats interface-layer changes to the filament's max temperature (wiki warning). As a second guard, every filament also sets *Interface layer print temperature* to its normal print temperature.
- Ooze prevention / standby temperatures are off. Passive tools can't be preheated or held at standby.
- Line widths are a **percentage of each tool's nozzle**, so one process works across mixed nozzle sizes.

**Process presets**

| Preset | When to use |
|---|---|
| 0.20mm Standard | any mix of the 0.4 / 0.6 / 1.0 tools |
| 0.12mm Detail (0.25 tool) | any job that uses T7. Orca caps the layer height at the smallest nozzle in the job, so the 0.25 tool forces fine layers for the whole print |
| 0.28mm Draft | fast multi-material, 0.4 tools and up |
| 0.30mm Standard (0.6 tool only) | single-tool jobs on T8 (9T printer only) |
| 0.50mm Standard (1.0 tool only) | single-tool jobs on T5 |

**Filament presets**
- Bambu: PLA Basic, PLA Matte, PETG HF, ABS, ASA, PC, TPU 95A. eSUN: PLA+, PETG. Generic: PLA, PETG, ABS, ASA, PC, PA (nylon), TPU.
- All nozzle temperatures and the max of each temperature range are capped at **300°C** (INDX limit). The real enforcement is `max_temp: 300` in the Klipper `[extruder]`.
- Standby/idle temperature is 0 on every filament.
- Bed temperatures are capped at **120°C**, the heater's limit (the installed bed thermal fuse is 150°C, per the builder on 2026-11-28). None of the current 16 filaments goes above 110°C (PC is the highest); `gen.py` caps any filament added later.
- Max volumetric speed, flow ratio and pressure advance are left at Orca's library values for a standard direct-drive hotend. They are conservative for INDX CHT (Bondtech rates the head at 40 mm³/s), and should be tuned per tool with Orca's flow and max-volumetric calibrations once the printer runs.
- No carbon-fibre or glass-filled filaments yet: Bondtech lists CHT for non-abrasive filaments, and it isn't known yet whether any of your tools are hardened. Say if you want CF/GF profiles and which tool would run them.
- TPU goes in **T6** (the non-CHT 0.4). OrcaSlicer can't lock a filament to one tool, so that's on you when assigning filaments.

## Chamber setpoint guidance (from A12)

The INDX head's ambient limit is **60°C** (Bondtech spec). The INDX board raises an "ambient temperature too high" error above its limit. There is no chamber heater (deferred), so these are **passive heat-soak targets** from the 100–120°C bed. Each filament's *Chamber temperature* is passed to `PRINT_START` as `CHAMBER=` (the highest across the tools in the job). Orca's own chamber control (M141/M191) is off.

| Material | Chamber target | Why |
|---|---|---|
| PLA, PETG, PCTG, TPU | 0 (no soak, vent if it gets warm) | they don't need heat, and PLA softens in a warm chamber |
| ABS, ASA | 45°C | enough to cut warping on a 400 bed while leaving room under 60°C at the head |
| PA (nylon) | 45°C | same reasoning; dry the filament |
| PC | 50°C | PC benefits most from heat. 50°C is the highest target that still leaves roughly 10°C margin |

Why the margin: hot air collects at the top of the enclosure, where the gantry and INDX head run, so the head sees more than a thermistor lower in the chamber reads. How big that gap is on your printer is unknown. Measure it on the first ABS soak: compare the chamber reading with the head area, then raise or lower these targets. Never set a target that puts the head near 60°C.

What this needs from the printer side:
- A **chamber thermistor** for `PRINT_START` to soak against (A4 left a slot for one on T0/PF4 and is asking whether you have one).
- `PRINT_START` should wait for `CHAMBER` only when it's above 0, with a timeout.

## PRINT_START contract (for A8)

The start G-code sends:

```
SET_PRINT_STATS_INFO TOTAL_LAYER=[total_layer_count]
PRINT_START BED=<°C> TOOL=<first tool> TOOL_TEMP=<first-layer °C of that tool> CHAMBER=<°C, 0 = none> MATERIAL=<filament type> TOOLS_USED=<e.g. 0,3,5,>
G90
M83
```

`PRINT_START` must pick up `TOOL` before heating it (INDX rule), heat it to `TOOL_TEMP`, and leave that tool on the head. `TOOLS_USED` ends in a comma; it can be used to check those docks are loaded. `PRINT_END` takes no parameters. Each layer change sends `SET_PRINT_STATS_INFO CURRENT_LAYER=`.

## Still placeholders

| Item | Placeholder | Waiting on |
|---|---|---|
| Printable area | 0–400 × 0–400 | A3: with front docks (tentative) Y is about 380 mm; set once the dock fit test is done |
| Printable height | 350 mm (deliberately low) | Real Z travel after the build |
| Dock count | 8T, with 9T ready | the builder's dock fit test (tool order is final) |
| Plate type | Textured PEI (confirmed by the builder 2026-11-26) | done |
| Chamber targets | 45 / 50°C | the builder's chamber thermistor, then a measured chamber-to-head gap |
| Flow / PA / max volumetric speed | library defaults | per-tool calibration after commissioning |
| Filament list | Bambu + eSUN + Generic | the builder's full list (later) |
| Plate graphic | shows the 350 bed model | cosmetic only; the plate size follows the printable area |

## Check after import

1. Import finishes with no "incorrect keys" warning, and the 8T printer shows 8 filament slots with the right nozzle per slot (Printer settings → Extruder 1…8).
2. Slice a two-colour test with T0 + T1 using `0.20mm Standard`. In the G-code preview/file, each change should read `CHANGE_TOOL TOOL=1 TEMP=220`, then `M400`, then `T1`.
3. Slice a job that includes T7 (0.25) with `0.28mm Draft`. Orca should refuse with "Layer height cannot exceed nozzle diameter". `0.12mm Detail` should slice it.
4. Send me any error or warning text from the import and I'll fix the presets.
