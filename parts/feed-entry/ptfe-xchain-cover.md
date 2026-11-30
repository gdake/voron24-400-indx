# PTFE over the X chain (centre slot): contact map and cover

CAD hub, 2026-11-30, Fusion v55, +20 bed. Heights h are above the PEI (h = model dz + 28.4). the builder kept the centre slot (card 2026-11-30 03:07Z).

## Tube model
The active tube is the docked tool's own entry-plate hole (model X 95..151, Y 125). It runs down from the plate underside (model Z 568.9) to the head inlet, OD 4. It is vertical out of the plate, then an S of two equal arcs (90 deg max each), then vertical into the inlet. "Wrap" means the bend the tube takes over the chain when it rests on it taut.

Grid: X 0/100/200/300/400 by Y 31/80/150/250/320/395, all 8 tools, plus tool changes at all 8 docks.

## Contact map
| h | 220 | 240 | 260 | 280 | 300 | 320 | 340 |
|---|---|---|---|---|---|---|---|
| Active, printing: wrap (free S radius) | none | 28 deg (R103) | 33 (93) | 38 (83) | 43 (73) | 50 (63) | 58 (53) |
| Active, tool change | 27 (T3) | 32 | 36 | 41 | 46 | 52 | 59 |
| Parked, printing | none | none | none | none | 28 | 35 | 42 |
| Parked, tool changes | none | 31 | 36 | 41 | 46 | 52 | 59 |

T0, T3 and T7 are within 1 deg of each other.

Where the tube touches:
- About 90% of contacts are on the front top edge of the chain's upper run, at the head (model X 108..213).
- Fixed-end guide/connector (X -60..-18): only with the head far left (X 0..100, Y 31), from h 260.
- U-bend: parked T5-T7, and a few contacts at h 300 and above.
- Head-end clip: never.

On the bare chain the tube bends over a sharp link corner (R 1-3). Above h of about 345, the free S itself drops below R50 at the front poses, because the plate is too close above. From about h 350 the chain top reaches the plate level.

## Why R50 isn't reachable as built
The tube drops vertically into the inlet 31.3 mm in front of the chain's front face (inlet Y = beam -56.3, chain front = beam -25). A rounded edge has to fit in that gap, leaving 2 mm to the tube, so about 27 mm. At a 58 deg wrap that caps the contact radius at about R30. R50 needs about 46 mm of forward room, which means moving the chain band 15-20 mm rearward. R100 would need about 89 mm, which runs into the head.

## Options
- **(a) Snap-on link caps, R28 bullnose (recommended).** Flat 1.5 mm cap on the link top with a front bullnose, R28 inside and R29.5 outside, faced with UHMW or PTFE tape.
  - Contact radius about R30.
  - Clearances: the nose is 22.7 mm forward of the chain front, so 4.6 mm to the active tube's inlet column. It is 28.6 mm above the head top. Docks and parked tools are 64 mm or more below. The camera is 15.8 mm or more away in X; leave caps off the fixed connector (X -60..-33).
  - No XY travel lost. Every height limit drops 1.5 mm: ceiling 372.4 to 370.9, rear-right Z idler 327.6 to 326.1, top-right 2020 351.4 to 349.9.
  - Leave the caps off the first 2 links at the head end (about 45 mm). In the lower run the nose would hit the remix duct leg, and link 2 is where the hose leaves through the bottom crossbars. The top-exit variant's cut links are the same.
- (b) Guide on the head: limited to about R29 by the same gap, costs 4-5 mm of Z, and the tube still S-bends tightly at high Z. Worse than (a).
- (c) Rounded skid at the fixed end: covers only about 10% of contact poses. It could be added to (a).
- (d) Move the X chain band 15-20 mm rearward, for a bullnose up to R50. This needs a new end clip, the remix clip plate/spigot interface, and F3/the fixed end. The rear-right Z idler fix grows from about 4 to about 24 mm, and the rear stop needs re-checking.

## Draft cap (one link)
- Axes: X along the chain, Y = 0 at the chain front face, Z = 0 at the chain top.
- 30 mm long (pitch 33 assumed; PROVISIONAL until the chain arrives Dec 6).
- 35 wide top plate, 1.5 thick, with a front bullnose R28/29.5 to 58 deg.
- Front and rear snap legs 8 mm down with 0.8 mm hooks. The side-plate interface is to be taken from the real links.
- Bbox X 0..30, Y -36.5..22.7, Z -9.2..1.5.
- File on the desktop PC: OneDrive\Downloads\voron-cad\ptfe-cover\xchain_link_cap_R28_bullnose_DRAFT.smt (Fusion imports SMT). Make a STEP only once it is final.

## Rear-right Z idler (the part at h 326)
- In Fusion it is "Z Assembly > Z Idlers > Z Idler A (1)". The part hit is "Z Tensioner 9mm (1)": a tensioner block plus a GT2 20T 9 mm idler on an M5x30 axle.
- It stands in for the stock printed Voron 2.4 R2 top Z idler. the builder's real part is unknown, so a photo was asked for via the to-do list on 2026-11-30.
- Printer coords: tensioner X 444.0..462.7, Y 460.2..493.0, model Z 528.1..564.1. Whole idler X 434..467, Y 454..507, Z 528..572.

## Mockups (2026-11-30)
- ptfe-xchain-cover-mockups.png: side views for today's chain, the caps (R30) and the chain moved back (R50), at 300 mm with the head at the front of the bed, plus the rear-right corner and a 3D sketch of the caps.
- It is drawn from the real head parts and the remix v3 duct. The tube shapes are approximate (taut-tube sketch), so take the bend angles from the table above, not from the picture.
- Scripts: head-cpap/scripts/fig.py, fig3d.py, heads.py (they need ~/cad/remix head breps).
