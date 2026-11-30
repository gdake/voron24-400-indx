# Shopping list (Voron 2.4 400 + INDX)

Started 2026-11-24 from `shortfall.md`. Only items the builder has asked to order, or that are confirmed short. the builder orders; Claude does not buy anything.

## Left to order (2026-11-28)

| Item | Spec | Qty |
|---|---|---|
| Panels | Sides 533x603 x2 + back 533x603 in 3 mm black ACM; top 533x533 + doors 266.5x603 x2 in 3 mm clear acrylic or polycarbonate (section 2) | 6 pieces |
| Foam tape | 1.5 mm thick, **10 mm wide**, closed-cell, adhesive one side | **Ordered 2026-11-28, arriving Dec 6-9** (~13 m needed) |
| Door magnets | 6x3 mm round neodymium, N52 | **Ordered 2026-11-28, arriving Wed 12-02** |
| C13 power cord | 15 A, 14 AWG SJT, C13 to NEMA 5-15P; right-angle C13 if the skirt inlet needs it | **Ordered 2026-11-28, arriving Wed 12-02** |

| GT2 pulleys (restock) | 16T, 5 mm bore, for 9 mm belt | 8 (the builder asked 2026-11-29) |

**On order, not yet arrived (2026-11-29):**
- C14 inlet/switch: it was left off the Digikey order. the builder ordered **two options, arriving Thu 12-03**: (A) KYDA snap-in, no fuse, used with the Eaton fuse holder; (B) fused flange module, 2x M4 screws, claimed 15 A. The skirts/power-inlet thread checks the markings Thursday and picks one.
- N52 6x3 magnets and 15 A C13 cord: Wed 12-02.
- 14x18 silicone tube: 12-02. 12x16 silicone tube: 12-03.
- 2x 1 m R28 18x25 drag chain: 12-06.
- 1.5 mm x 10 mm foam tape: Dec 6-9.

Everything else is owned, arrived or printed.

## 1. Filament feed (order now)

**Order-ready.** the builder measured the tool input at 3.92 mm with calipers (2026-11-24), so 4 mm OD tube is confirmed.

Route assumed: drybox on the rack above the printer → fitting in the drybox wall → tube → pass-through fitting in the top panel → tube inside the chamber → top of the tool. Inside the chamber each tube must reach the head at the far front corner without pulling.

| Item | Spec | Qty | Notes |
|---|---|---|---|
| PTFE tube | **4 mm OD x 2.5 mm ID** (less drag on the long runs; fits the same 4 mm fittings) | **20 m** (2 x 10 m rolls). **In stock (the builder 2026-11-29).** | Per tool ~0.3–0.6 m drybox → top panel plus ~1.2–1.5 m inside = 1.5–2 m; 8 rigid-filament tools ≈ 12–16 m, plus spare. **TPU tool: use your existing ~2 m of 4x2 mm instead** (a tight bore stops flex filament buckling). |
| Push-fit fitting, drybox wall (**ECAS04 press-in fittings, 10-pack ordered 2026-11-24; checked OK; second pack ordered 2026-11-24; both in stock (the builder 2026-11-29)**) | PC4-M10, straight, for 4 mm OD tube, M10x1 thread; bulkhead type with lock nut if the drybox wall is thin | 10 (9 + 1 spare) | Get a decent brand; cheap collets let the tube creep. |
| Pass-through fitting, top panel | Same ECAS04 10-pack (replaces the PC4-M10 bulkhead), **ordered 2026-11-24** | 10 | Pressed into the printed holder plate on the top panel (row below). |
| PTFE tube cutter | Guillotine type | 1 | **In stock (arrived, the builder 2026-11-29).** Square cuts matter at the tool end. |
| Printed ECAS04 holders | 8 mm bore, ~7.5–8 mm deep (O-ring grip); one plate for 9 fittings on the top panel, one per drybox | — | ECAS04 can't grip a 3 mm panel on its own. Print list. |
| Tube clips | Printed multi-tube clips, or nylon spiral wrap | — | Bondtech: with 4+ tools the tubes must be bundled or fixed along the top of the frame. Printing them is fine (print list). |

TPU tool (0.4 standard): Bondtech says keep flex paths as short and straight as possible. Put the TPU spool in the drybox closest to that tool's dock.

## 2. Panels (Voron 2.4, 400 mm, 630 mm verticals)

Sizes from the configurator ("400" tab). **Measure the finished frame before ordering**; the configurator assumes stock panel clips.

| Panel | Qty | Size (mm) | Recommended material |
|---|---|---|---|
| Sides | 2 | 533 x 603 | 3 mm ACM (black) |
| Back | 1 | 533 x 603 | 3 mm ACM |
| Top | 1 | 533 x 533 | 3 mm clear acrylic or polycarbonate (+ 9 tube pass-through holes, drill on install) |
| Doors | 2 | 266.5 x 603 | 3 mm clear acrylic or polycarbonate |
| Bottom | 1 | 519 x 519 | coroplast: **owned, already cut (the builder, 2026-11-24)** |
| Deck | 1 | 519 x 519 | 4 mm coroplast with cutouts per the Voron deck panel drawing: **owned (the builder, 2026-11-28)** |

Where to get them (the builder asked for suppliers):
- **Voron panel kits:** West3D ([Voron 2.4 Acrylic / ACM / Polycarbonate Panels](https://west3d.com/products/voron-2-4-acrylic-panels)) and Printed Solid ([V2 ACM sheets](https://www.printedsolid.com/products/voron-v2-acm-sheets-for-sides-and-acm-doors-with-windows)). Kits are sold by printer size; most list 250/300/350, so check whether they do 400 or will cut custom.
- **ACM cut to size:** [SendCutSend](https://sendcutsend.com/acm/) (upload a DXF), or ACM sheet from [Piedmont Plastics](https://www.piedmontplastics.com/products/acm-sheet) / [Curbell](https://www.curbellplastics.com/materials/plastics/aluminum-composite-material/). A local sign shop is often cheapest and can cut it.
- **Acrylic / polycarbonate cut to size:** TAP Plastics (already in your Voron sourcing sheet).
- **Coroplast:** craft or hardware store (Michaels is in your sourcing sheet), cut by hand.
- Foam tape for panel seals: **1.5 mm** (the builder's choice, 2026-11-28; 3 mm ACM sides/back in the 4.1–4.2 mm clip gap). **Ordered 2026-11-28, arriving Dec 6-9** (10 mm wide).

## 3. Electrical (confirmed short)

| Item | Spec | Qty |
|---|---|---|
| C14 inlet with built-in rocker switch: **KYDA DE-14** (Legion SS11 switch), no fuse | Inlet UL/cUL 15 A 250V (marked on the back; front shows IEC 10 A). Switch marked 16 A and 12 A 125/250VAC, cURus. **Not in the Digikey order after all (2026-11-29). the builder ordered two inlet/switch options, arriving Thu 12-03.** | 1 |
| Panel-mount fuse holder | **Eaton BK/HTB-82I-R** (Digikey 283-2855-ND): snap-in, 20 A 250 V, 1/4" x 1-1/4". **Arrived 2026-11-29.** | 1 |
| Slow-blow fuse | **Eaton BK/MDA-15-R**: 15 A 250 V ceramic time-delay, 1/4" x 1-1/4" (Digikey 283-2724-ND). **Ordered from Digikey 2026-11-24.** | 5 |
| C13 power cord | 15 A, 14 AWG (SJT 14/3), C13 to NEMA 5-15P, ~6 ft; right-angle C13 if the skirt inlet needs it | **1, ordered 2026-11-28, arriving Wed 12-02** |
| Wire | 16 AWG, mains rated | **Owned (the builder, 2026-11-24)** |
| USB-C ↔ USB-A data cable | ≤ 22 cm, data-rated, reputable brand | **Owned (the builder, 2026-11-24)** |
| Chamber thermistor | the builder owns 100K thermistors (glass bead 102 kΩ, metal cartridge 101.9 kΩ at room temp). Use the glass bead (reads air faster). Extend the leads to reach the bay if needed; JST-XH 2-pin into T0. Klipper: Generic 3950, check at first power-up. | **Owned (the builder, 2026-11-24)** |

Wiring: inlet L → panel fuse holder → DE-14 switch → Wago L split (the ZF switch isn't needed); N straight to the Wago N split; PE to frame. 16 AWG. Temporary DIN mount and the future skirt mount need room for the separate fuse holder.

## 4. Dock rail (the builder chose 2020, 2026-11-24)

| Item | Spec | Qty | Notes |
|---|---|---|---|
| 2020 aluminium extrusion | 20x20 mm, slot 6 (match your frame's T-nuts) | 1 x ~400 mm (front docks); ~330 mm if the fit test moves you to rear | **Owned (the builder, 2026-11-28).** Final length from A3 after the dock fit test. Replaces the 1515 rail. |
| M5 T-nuts + M5 bolts for the rail brackets | to match the 2020 slot | per A3's bracket drawing | Covered (fasteners). |


## 5. Fans, exhaust and duct (A13, updated 2026-11-24 with the builder's fans)

Plan: `build/A13/fans-exhaust-filtration-plan.md`. Exhaust is now a right-side port with a hood and a 4" collar into the new house duct (2026-11-28). Everything past the 4" collar (damper, gate, duct, clamps, tape) belongs to the house-duct thread's parts list, not this one.

**Owned (the builder, 2026-11-24), no purchase:** 3x GDSTIME 6020 24V (2 skirt + 1 spare), 4x 24V 5015 blowers (bed fans), printed Octopus driver duct with its ~120 mm fan, 4+ Winsinn 4020 24V (spares; too small for the exhaust).

| Item | Spec | Qty | Status |
|---|---|---|---|
| Exhaust fan | Noctua NF-F12 industrialPPC, 12V 0.3 A (label read by the builder). FAN2 on the 12V jumper. | 1 | **Owned** (the builder, 2026-11-24) |
| Backdraft damper | 4-inch (100 mm), low cracking pressure (soft spring, or gravity flap in the vertical run) | 1 | Moved: house duct parts are listed by the "Design house exhaust duct system" thread |
| Blast gate | 4-inch slide gate (closes off the house suction for ABS/ASA) | 1 | Moved: house duct parts are listed by the "Design house exhaust duct system" thread |
| Duct | 4-inch semi-rigid aluminium duct, about 2 ft to the T in the 6-inch line, plus slack | ~1 m | Moved: house duct parts are listed by the "Design house exhaust duct system" thread |
| Duct clamps | 4-inch worm-gear or spring clamps | 3–4 | Owned (the builder, 2026-11-28) |
| Aluminium HVAC foil tape | 50 mm roll | 1 | Owned (the builder, 2026-11-28) |
| Fan wire | 22–24 AWG 2-conductor, about 4 m total | - | Covered (fasteners, the builder 2026-11-24) |
| JST-XH 2-pin housings + crimps, inline 2-pin plugs | Octopus fan headers, exhaust and bed-pair disconnects | ~10 | Covered (connectors, the builder 2026-11-24) |
| M5 T-nuts + M5x10 bolts | bed blower mounts (4) | ~4 | Covered (fasteners, the builder 2026-11-24) |
| M3 heat-set inserts (Voron M3x5x4) | side exhaust port v3 (fan 4, panel 4, hood 8) | 16 | Owned (the builder, 2026-11-28) |
| M3x30 SHCS + M3 washers | exhaust fan to plate | 4 | Covered (fasteners, the builder 2026-11-24) |
| M3x8 countersunk (FHCS) | exhaust plate to right side panel, from inside | 4 | Covered (fasteners, the builder 2026-11-24) |
| M3x8 SHCS | exhaust hood to plate | 8 | Covered (fasteners, the builder 2026-11-24) |
| M5x10 BHCS + M5 T-nuts | CPAP cradle to rear bottom 2020 | 2 | To verify (likely covered by fasteners) |
| Thin foam tape | under the exhaust hood floor + hood/plate gasket | ~0.6 m | Owned (1 mm foam tape, the builder 2026-11-28) |
| Later, optional: motorized 4-inch damper | 12V or 24V **DC** actuator (not 24V AC), to replace the blast gate under Klipper control | 1 | Later |
| Filter (Nevermore or newer) | Post-commissioning phase, chosen then | - | Later |
