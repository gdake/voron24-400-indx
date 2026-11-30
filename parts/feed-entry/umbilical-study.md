# PTFE + umbilical study (Fusion stage 4 v29/v30), 2026-11-29, CAD hub

Model coords unless marked (printer = model + 75 in X/Y). Head poses: nozzle printer X 0/400 x Y 31/395, bed centre, dock pickups T0/T7, at nozzle Z 0/100/200/300/340/380. Full tables on the desktop PC: C:\c\voron-cad\checks\feed_umbilical_v29.md and umbilical_options_v30.md.

## What's in the model (v30)
- Top panel: 80 x 14 slot + 2x 3.4 holes at printer X 202, Y 200; entry plate (two printed plates).
- 9 PTFE tubes (4 mm), 8 docked-tool placeholders, CPAP hose 19 mm on a provisional spigot (pointing up on top of the head, axis model Y 143, top Z 175), Link Cable.
- Static Link Cable route: side hole -> straight in to X -92 -> up to Z 560 -> back to the top rear 2020's front face -> along it (Y 423, Z 562) -> down onto the riser elbow tab. 314 mm. Clear of the rear-left Z idler (>30 mm), Pi box 2.8, strain relief 4.6, foam 7.0, elbow 7.8.

## Headroom is the limit
At max Z (nozzle 380) the head top is about 46 to 56 mm under the top panel acrylic (Z 572.9).
- **PTFE bends.** Each tube runs straight through the plate, so it has to turn between the plate (Z 568.9) and the tool inlet. Best possible radius = drop / 2:

| Nozzle Z | 300 | 340 | 354 | 380 |
|---|---|---|---|---|
| Min R, parked and active (centre slot) | 77 | 57 | 50 | 37 |

  R 50 holds up to nozzle Z ~354. (The first pass reported R 56 at Z 380; that was wrong.)
- **Hose bends.** With an R 40 target, the hose fits cleanly only up to about Z 200. It reaches R 35-36 at Z 300-340 and R 25-28 at Z 380. The hose's real bend limit is unknown: a bend test would settle it.
- **Hose slack.** The hose must reach the front corners at Z 0 (676 mm with 2% spare). At Z 380 with the head at the rear, 400-490 mm of it is left over and lies flat under the panel (top at Z 552-554).

## Tube layout: centre slot vs entry above the docks

| | Centre slot (now) | A: one hole above each dock |
|---|---|---|
| Parked tubes | fan from Y 125 down to the docks at Y -70; R 37 at Z 380 | hang straight down, no bend |
| Hose vs parked tubes | **pushes through 5-7 of them from Z 200 up** with the head forward | never touch |
| Active tube | rubs its parked neighbours (front-left) | crosses parked neighbours at the front (to -1.5 mm) and the hose at the rear |
| Tube sliding per tube | ~490 mm | ~710 mm (173..881 inside) |
| Drybox side | as designed (but the buffer was sized for ~280 mm) | entry spreads to a ~300 mm row at the front (T0 shifted right for the deck channel); wider buffer, may block box 1's lane |
| Parked tubes vs head at dock pickups / camera | >= 13 mm | > 15 mm / 7.8 mm |

Either way the buffer box needs to take more travel than its 280 mm design.

## Other options tested (centre slot)
- S2 forward drop (hose clipped under the panel to model X 125, Y 250): a shorter hose (549 + 170 fixed), 302 mm excess, but it rubs parked tubes at the docks from Z 100.
- S3 rear-pointing spigot: only works if the real spigot sits behind the strain relief (behind model Y ~190).

## the builder's idea: CPAP hose in cable chains on the gantry (study, 2026-11-29)
Route: frame -> Z chain (rear band) -> Y chain (gantry side) -> X chain (over the head, along the X beam) -> head. All numbers at the nozzle Z 380 cap (gantry top Z 430.3). Full table on the desktop PC: C:\c\voron-cad\checks\hose_chain_study.md.

| Leg | Room | Max bend R | Notes |
|---|---|---|---|
| Z (rear band, riser removed) | 33 mm front-back, so the chain is at most 27 mm wide (hose only, the Link Cable doesn't fit beside it); X -34..148 | 53 (fixed leg on the left bed support), 78 (fixed leg on the deck at far left) | loop top under the panel for R 30-60; needs a deck pass-through near the fixed leg; the static Link run must be re-planned |
| Y (gantry side) | 45 mm wide on the right (X 353..398.5), 41 on the left | 46 over the extrusion, 56 inboard of it | hose + Link chain (33 x 27) fits; clear of the docks, AWD frames and doors |
| X (along the X beam) | the head's PCB cover and strain relief sit over the beam, so the chain needs a tray above the head; 80 mm under the panel at Z 380 | 26 at Z 380; R 40 up to nozzle Z ~352, R 50 up to ~332 | new printed anchor on the head top; ~90-110 g moves with the head; with the CENTRE slot the chain stack meets the parked-tube fan above nozzle Z ~270-300 (none with holes above the docks) |
| Middle option: Y chain + free hose to the head | loop ~150 mm tall | - | fits only up to nozzle Z ~280 |

Takeaway: chains keep the hose at R 40+ up to nozzle Z ~350 with no loose hose, at the cost of 3 chains, ~100 g on the head and an X-chain tray over the head. The umbilical is lighter and simpler but only clean to Z ~200, with 400-490 mm of loose hose under the panel at Z 380. Both routes favour the tube entry above the docks. The hose bend test decides how much the R limits matter.

## Route B draft in the model (v31, 2026-11-29)
Tube: silicone 14 ID x 18 OD (2 mm spare in igus 14-2; stretches over the 15 mm spigot). Total about 2.0 m from riser top to spigot (buy >= 2.2 m): elbow 40 + hanging loop 631 + rear run 167 + Y chain 477 + transition 60 + X chain 533 + drop 98.
- Vertical: a hanging loop (festoon) from a down-facing riser elbow, U below the gantry, R 40 (max ~41 before the moving leg reaches the left AWD frame), with a floating U-saddle. U bottom Z -13 (lowest) to 179 (nozzle Z 380). No clash in any pose.
- Rear run along the rear gantry extrusion top to the left corner: 167 mm, clear.
- Y chain, left side, igus 14-2 R 28: clear at Z 380 (28 mm under the top-left 2020); R 38 fails at the front (front-left AWD frame hardware).
- X chain over the head, R 28: clean only to about nozzle Z 200 with the CENTRE slot (correction from ~330: above Z 200 its upper run passes within 3 mm of parked T2-T4 at the dock pickups). Other limits: top-right 2020 / right idler ~333, camera ~346, panel 378. At Z 380 the stack top is 1.2 mm under the acrylic; with the head far right its loop hits the top-right 2020 / right Z idler (above Z ~333); it touches the camera at the dock pickups; the joint transition hits the rear-left Z idler at the rear poses; centre-slot parked tubes T5/T6 -2 mm at front-left. About 90-105 g on the head.
- The static Link run needs re-routing (the elbow tab is gone in this option).
- Tested and rejected: X chain fixed mid-beam (the tray must clear the strain relief at Z 193, so it runs into the parked fan from Z ~5 and is 44 mm over the panel at Z 380); chain on its side above the head (needs 82 mm deep, only 58 available).
- **Route B + Layout A (holes above the docks): clean to nozzle Z 315** (whole route, 7 XY poses, 5 mm Z steps, 3 mm rule). Parked tubes never touch any chain part; the active tube never crosses the X chain or head drop. Limits: camera placeholder vs the X chain's upper run at the dock pickups (Z 320; keep the camera out of model Y > -33, Z > 510), right-rear Z idler (335), top-right 2020 (360), panel / top-left 2020 at the joint (380), Y chain vs front-left Z idler (385). v31 is already the shortest X chain (the anchor sits 25 mm right of the head centre to clear the strain relief). Lifting it further: anchor on top of the strain relief, ~25 mm less right-hand X travel at high Z, or move the right-rear Z idler/tensioner -> ~355-375.

## Decision (the builder, 2026-11-29)
Chains for the CPAP tube (route B) + the CENTRE slot for the PTFE. The Link Cable stays an umbilical.
- Chains + centre slot: printing clean to nozzle Z ~275, tool changes to ~195; above that the X chain's top run brushes parked tubes by ~2 mm near the front (a smooth cover on the chain's top run is planned).
- Chain length: v31 used 34 links (16 Y + 18 X, ~1.04 m). Moving each chain's fixed end ~35 mm inward gives 32 links, exactly a 1 m piece. The model uses 32 links.

## Tube and chain sizing (2026-11-29)
- Blower WS7040-24-V200: 6.6 kPa max static, 14.7 CFM (~416 L/min) max flow (BTT wiki). Head spigot 15.0 OD x 12.6 ID.
- Tube loss over ~2.8 m (turbulent): 14 mm 0.13 kPa at 50 L/min, 0.44 at 100; 15 mm 0.10 / 0.32; 12 mm 0.27 / 0.92.
- Flow kept vs a stock 15 mm x 2 m hose (linear fan curve, duct as an orifice set so the stock setup runs at 100-250 L/min): 14 mm 90-98%, 13 mm 83-97%, 12 mm 75-94%.
- Bondtech's own INDX CPAP duct kit lists its hose as ID 14.75 / OD 18.22 (bondtech.se product page), so 14x18 silicone is their design size. Their dual-4010 kit (2x 24 V 4010 blowers) has no published flow; a typical 4010 blower is ~3 CFM free air, ~0.07 kPa max static (SOFASCO sDB4010 V24H), so the pair probably delivers ~2-4 CFM through ducts.
- Chain: inside >= 1 mm more than the tube OD (no squashing; a PET sleeve adds ~1 mm). igus 14-2: 25 x 20 inside, 36 x 25 outside, R28. Generic 18 x 25 chains fit outside (~33-35 x 23-25) only with a 16-17 mm OD tube (12x16 or 13x17 silicone, printed reducer to the 15 mm spigot) and only if R28 is offered.

## Chain and tube chosen (the builder, 2026-11-29)
Generic 18 x 25 mm drag chain, R28, outside-open type: outside 23.5 H x 35 W; end brackets with D 5.3 / E 7.3 holes (A1 14.5, B1 7.5, C1 10; A2 19.5, B2 7.5, C2 10). Spec drawing: chain/generic_18x25_R28_outside-open_spec.png. About 0.98 m needed (Y + X legs), so 2 m bought for margin. Tube: 12 x 16 silicone (2 mm play in the 18 mm inside height), >= 3.5 m. The 14 x 18 silicone stays as fallback/test piece. Head end: 12 ID onto the 15 mm spigot (try first) or a printed reducer; blower end: reprint the printed outlet elbow with a 12 mm spigot.

## Open
- the builder: spigot photo (where the CPAP hose meets the head, which way it points); which chain he buys; silicone bend/fit test (arrives Wed 12-02).
- v32: 32-link layout, riser down-elbow, festoon saddle, rear-run clips, X-chain cover, Link umbilical reroute. Chain end mounts and head anchor after the chain choice and photo.
