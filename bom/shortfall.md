# A2: Hardware shortfall, Voron 2.4 R2 400 + INDX

Draft, updated 2026-11-24 with the builder's answers. Sized for 8 docks (maybe 9 after the builder's fit test); front docks are tentative, rear-mount extras stay conditional. Sources: the builder's `Voron sourcing.xlsx` (OneDrive\Documents; tab "400" = owned, tab "Progress" = done steps; file last saved 2026-01-20, so about 10 months old), the Voron BOM CSVs in `build-docs/11`, the INDX wiki (`02`), karasgit and hartk BOMs (`02`), the LDO AWD manual (`04`), ChaoticLab packing lists (`03`), BTT Turbo Kit manual (`12`), and the A3/A4 outputs in `build/`.

**Nothing here is a purchase list.** Rows marked SHORT or ASK stay listed as needed until the builder checks his stock ("the builder to verify stock"); nothing is counted as owned until he confirms it.

Phases follow the build plan: 0 Decide · 1 Print · 2 Frame and bed · 3 Z, gantry and AWD · 4 Dock fit test · 5 Electronics · 6 Software · 7 Motion · 8 INDX commissioning · 9 Calibration · 10 Slicer and first prints.

## What the spreadsheet already settles

- The "400" tab is the Voron configurator BOM for a 400 build (520 mm TPW extrusions, 630 mm verticals, MGN9H 450 x2 and 500 x4, MGN12H 450, 16" MIC6). the builder marks all rails, extrusions, pulleys, idlers, bearings, shafts, 9 mm and 6 mm belts, the Octopus, drivers, PSUs, SSR, Pi, Beacon, build plate and bed heater as owned.
- "Progress" shows Voron manual pages 1–83 mostly done (frame, Z drives, bed, deck). Still open in that range: deck coroplast and DIN rail (28–30), pulleys on motors (38), feet and motors (41–47), top tensioners (49), magnet (54), thermal fuses (56), bed ground (57). Everything from the XY gantry (page 85) onward is not started, except DIN mounts, SSR and board intro.
- Items that no longer apply with INDX: BMG kit, NEMA14, hotend kit, 40x10 and 50x15 toolhead fans, D2F switches, inductive probe, BAT85 diode, X/Y cable chains (already marked these n/a or alternate).

## Shortfall table

Qty owned "?" means the spreadsheet is blank or out of date for that row.

| # | Phase | Item | Qty needed | Qty owned | Status | Source |
|---|---|---|---|---|---|---|
| 1 | 5 | **IEC inlet + fuse sized for the 1000 W 120V bed** (15 A inlet, 12–15 A slow-blow fuse) | 1 inlet, 2 fuses | 10EGG1-1 inlet (10 A part), 8 A fuse | **SHORT** if the bed is 1000 W. Wall supply: one dedicated 20 A circuit is enough (see Power below). **the builder to verify stock.** | A4 wiring-plan §inlet fuse; "400" tab rows Power Inlet, Fuse 8A |
| 2 | 5 | **16 AWG wire** for inlet → Wago and the bed circuit | ~2 m | Owned (2026-11-24) | Covered | A4 wiring-plan |
| 3 | 5 | SSR heatsink | 1 | the builder has one (photos 2026-11-24); SSR confirmed Omron G3NA-210B-UTU | **Closed.** Heatsink unrated (no markings), so the bed starts at max_power 0.8 until the 30-minute soak passes. Bolts straight to the deck, fins in the bay fan's airflow. |
| 3a | 5 | M4 bolts + nuts for the SSR heatsink (slots ~65 mm apart, measure before drilling) | 2 each | ? | the builder to verify stock (his screw stock lists M4 bolts and nuts) | Planning thread |
| 4 | 2 | Bed thermal fuse, 140–150°C | 1 | arrived (2026-11-24) | Covered | "400" tab; A4 |
| 5 | 5 | **Short USB-C ↔ USB-A data cable, Pi → Link Board, ≤ 22 cm** | 1 | Owned (2026-11-24) | Covered | INDX wiki (cable not included); A4 Q3 |
| 6 | 5 | Micro-USB 5V power pigtail for the 7" screen (ZC070I-C) from the RS-25-5 | 1 | ? | ASK **the builder to verify stock.** | A4 §screen |
| 7 | 5 | Micro-USB data cable, screen TOUCH → Pi | 1 | ? | ASK (often comes with the screen) **the builder to verify stock.** | A4 §screen |
| 8 | 5 | USB-C cable to cut for the Beacon → INDX head USB pigtail (crimps come in the INDX kit) | 1 | ? | ASK (Beacon RevH may ship with a cable) **the builder to verify stock.** | A4 §Beacon option A |
| 9 | 5 | USB webcam | 1 | ? | ASK (wants one; not in the sheet) **the builder to verify stock.** | A4 |
| 10 | 3/5 | 15 mm CPAP hose, blower → head | ~1.5–2 m | the builder has it | Covered (check the length once the umbilical route is set) | BTT Turbo Kit manual (`12`) |
| 11 | 5 | 20 AWG extension for the Turbo Kit power and signal leads (1 m included, ~1.5 m needed) | ~1 m each | wire arrived | Covered | A4 Q9 |
| 12 | 4/8 | Dock rail: **2020 (chose 2020, 2026-11-24)**, with the community 2020 dock body | 1 x ~400 mm (front docks, option B) or ~330 mm (rear) | 2020: the builder has some? **the builder to verify stock.** | Was 1515 or 2020; now 2020, so no 1515 needed. Bondtech's repo has a 2020 dock (`community/1_printer_agnostic/2020-dock`): same hardware, body 5 mm thicker, all other dimensions the same. A3: 2020 costs ~5 mm more front-Y (~28 vs ~23 mm) and maybe a few mm of Z max; count (8) and spacing unchanged; A3 leans 1515 but brackets will take either. Final length from A3 after the dock fit test. | A3 layout.md; INDX community 2020 dock |
| 13 | 4/8 | Fasteners for the dock bodies | 1 screw + square nut per dock | in each Bondtech dock kit | Covered by the kits. Rail brackets use the builder's stock. | the builder; INDX wiki |
| 14 | 8 | Dock activator spring + magnets | per dock | spring and 3 magnets (2 small, 1 larger) per kit | Covered by the kits | the builder; INDX wiki |
| 15 | 1 | **Printed dock bodies, spring lids, magnet holders** | 8–9 sets (11 if printing spares) | 0. The Bondtech kits are hardware only | **PRINT** (sent to the print list). 2020 body (community 2020-dock) to match the 2020 rail. | the builder; INDX CAD/STL |
| 16 | 2/10 | 6x3 mm round magnets (Voron doors, page 54) | 8 | blank | ASK **the builder to verify stock.** | "400" tab |
| 17 | 10 | **PTFE for 8–9 tool feeds** (4x2.5 mm for rigid filaments, 4x2 mm for the TPU tool), drybox rack above the printer → through the top panel → tool | ~1.5–2 m per tool (drybox → top panel → tool) ≈ 14–18 m | ~2 m | **SHORT by about 12–16 m** (order 20 m, see shopping-list.md). Each tube has to reach the head at the far front corner without pulling. **the builder to verify stock.** | INDX wiki "Filament path"; the builder |
| 18 | 10 | PTFE couplers at the drybox end, top-panel pass-throughs, clips to bundle tubes | 8–9 of each | 0 | **SHORT** **the builder to verify stock.** | INDX wiki "PTFE tube management" |
| 19 | 10 | Dryboxes for 8–9 spools on the rack above the printer | 8–9 positions | rack exists; the builder will make dryboxes | the builder's own build | the builder |
| 20 | 5 | Chamber thermistor (to watch the 60°C head-ambient limit) | 1 | Owned: 100K glass bead (102 kΩ) and metal cartridge (101.9 kΩ) | Covered. Use the glass bead; Generic 3950, check at first power-up. | "400" tab; INDX limits |
| 21 | 3/5 | Z cable chain, frame to the flying gantry (carries the 4 AWD motor cables; on a 2.4 the A/B motors ride the gantry). One chain, 645 mm (stock 400) or 715 mm (570 mm Z rails). the builder has 2 m JFLO 15x15; printed ends in build/zchain | 1 chain + ends | IGUS rows blank | ASK. Sheet has IGUS E2-15 645 mm on order list but not marked owned; 630 mm verticals may need more links. **the builder to verify stock.** | "400" tab; Voron 2.4 BOM |
| 22 | 3/5 | Umbilical support for Link Cable + CPAP hose (+ PTFE) | 1 | 0 | ASK: depends on A3/A4 route decision **the builder to verify stock.** | A3, A4 §5 |
| 23 | 5 | Motor wiring: Micro-Fit 3 plugs/receptacles/pins, JST-XH kit, MLX 3-pin for bed | per Voron BOM (4/1/2 plugs, 40+40 pins, MLX set) | blank | Covered (2026-11-24). 8 motors now (4 AWD + 4 Z), so more Micro-Fit 4-pin sets than the stock BOM's 4. | "400" tab; A4 |
| 24 | 5 | 22–24 AWG high-flex wire (motor runs, 22 AWG for 54V AWD) | 76 m spool | "eta 1/21" | Covered (arrived) | "400" tab; A4 |
| 25 | 2/10 | Panels | Voron 400 set | none ("metal sides") | Bottom panel owned (coroplast, cut). Other panels not sourced. Recommendation below. Progress p28–30 partial. | "400" tab |
| 26 | 10 | Foam tape 1 mm and 3 mm, VHB tape | 1 each | blank | ASK **the builder to verify stock.** | "400" tab |
| 27 | 2 | Rubber feet | 4 | "eta 1/20" | Covered (arrived) (Progress p41–47 still open) | "400" tab |
| 28 | all | **Fasteners (Voron 400 BOM)** | see BOM, e.g. M3x8 SHCS 202, M3 T-nut 118, M5 T-nut 68 | blank on almost every row | Covered (2026-11-24). The frame is built, so the builder clearly has stock; the sheet just isn't updated. the builder's general screw stock (Screws.xlsx) has M3/M4/M5 SHCS/BHCS/FHCS in most lengths but no T-nuts or heat-set inserts. CNC kits bring their own screws for joints and drives (ChaoticLab packing lists). | "400" tab; Screws.xlsx; `03` |
| 29 | 9 | Nudge tool-offset probe hardware | optional | 0 | Optional; only if the builder picks Nudge over print-and-adjust | INDX wiki Method 2 |

### Power (the builder's question, 2026-11-24)

The 950 W is what the three PSUs *can* deliver, not what they draw. A4's load estimate is about 9 A on the 24V supply, a few A on the 54V motor supply during hard moves, and about 2–3 A on the 5V supply. That is roughly 450–500 W from the wall at peak, about 4 A at 120V. With the 1000 W bed (8.3 A) the realistic peak is about 12–13 A. Even if every PSU ran flat out at its nameplate (about 8.8 A from the wall) on top of the bed, the total would be about 17 A, and that can't happen in practice.

- **One dedicated 20 A circuit is enough.** 13 A is well under the 16 A continuous limit (80% of 20 A). Nothing else should be on it.
- The printer's own limit is the inlet and cord: 15 A inlet, 12–15 A slow-blow fuse, and a C13 cord rated 15 A (14 AWG).
- A second circuit only becomes necessary if a mains chamber heater is added later, or if heated dryboxes (8–9 heaters) run from the same outlet. Plug the dryboxes into another circuit, or count them.

**15 A circuit (asked 2026-11-24):** workable but no headroom. The 12–13 A peak only happens while the bed is switched on during a print; the average is lower (bed ~8.3 A during warm-up with motors idle, then cycling). Conditions: dedicated circuit with nothing else on it (no dryboxes, lights or tools), no chamber heater, and optionally cap the bed at `max_power: 0.8` (~6.7 A) for margin at the cost of slower warm-up. 20 A is the better choice if one is available. Check the breaker rating; don't assume it from the outlet.

## Panel recommendation (asked, 2026-11-24)

Panel sizes for the 630 mm verticals, from the "400" tab: sides 533x603 x2, top 533x533, doors 266.5x603 x2, back 533x603, bottom/deck 519x519 (check against the finished frame before ordering).

- **Sides and back: 3 mm ACM (aluminium composite, "Dibond").** It gives the metal look he wanted, is stiff, and its plastic core insulates better than sheet aluminium. It also fits the stock Voron panel clips the same way 3 mm acrylic does. Black ACM keeps light off the bed scanner.
- **Doors and top: 3 mm clear acrylic** (or polycarbonate for impact resistance). Both are fine with the 60°C INDX head-ambient cap.
- **Bottom and deck: coroplast** as in the Voron BOM, or ACM if he wants it stiffer.
- Use 1 mm or 3 mm foam tape between the panels and the frame as in the Voron manual. Optional: foil-faced insulation on the inside of the ACM to help the chamber heat up.

## Only if the builder goes back to the rear mount (A3 options A/C)

Front docks (B) are the tentative choice, so these are not shortfalls yet.

| Item | Qty | Source |
|---|---|---|
| 5x30 mm pins | 4 | hartk BOM |
| 3x25 mm pins (hartk carriage; not needed with Bondtech's carriage) | 2 | hartk BOM |
| F695 bearings (double shear) | 2 | hartk BOM |
| M3x40 SHCS | 4 | hartk BOM |
| M3x8 SHCS, M3x16 SHCS, M3 heat-sets | 8, 2, 6 | hartk BOM |
| M5x10 BHCS (XY joints) | 2 | karasgit BOM |
| BFI / slim front idlers hardware: M3 heat-set, M3x16, M3 T-nut | 2 each | karasgit BOM |

## Covered, no action

- 6 mm belt: LDO AWD kit includes 6 m, plus 2x 2200 mm owned. Enough for two A/B paths on a 400.
- MGN12H 450 X rail (owned) fits the 480 mm X beam. Bondtech MGN12H carriage is in the INDX kit (6 mm belts).
- Drivers: 4x TMC5160T Pro + 7x TMC2209 owned; 8 slots needed (4 AWD + 4 Z). Extruder is inside the INDX head.
- Link Board 24V leads (330 mm, 18 AWG) come with the kit; extend with 18 AWG if the Link Board sits more than 0.3 m from the LRS.
- Micro-HDMI to HDMI cable: the builder has one (A4).
