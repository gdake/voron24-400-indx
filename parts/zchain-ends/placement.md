# Z chain placement (JFLO 15x15), 2026-11-28 (CAD thread)

Printer coordinates (model + 75 in X and Y). Modelled in Fusion stage 4 v28 (stock Z chain parts hidden; JFLO lower end, swept zone, guide and upper end added) and clash-checked over the full sweep: clear apart from the stock gantry wiring bundle 'Wiring B Rear', which must be re-routed on top of the rear gantry extrusion. the builder's bend measurement (2026-11-28): a full U is 73 mm across the outside of both legs, so the centreline R is 26.5 and the legs are 53 mm apart. Pitch (the builder, 2026-11-29): 198 mm per 10 links, so 19.8 mm.

## How it runs (stock Voron 2.4 layout)
- The chain stands up from a fixed lower end at the rear, forms an upside-down U above the gantry, and comes back down to an end on top of the rear gantry extrusion.
- Both legs sit side by side, left to right, in the band between the X beam's back face at rear-most Y (Y 464.9) and the rear gantry extrusion's front face (Y 498). The chain occupies Y 471.75..495.25 (23.5 wide), so it folds LEFT-RIGHT with the pins front to back.
- A printed guide on top of the rear gantry extrusion wraps the fixed leg; the leg slides through it as the gantry moves.
- Don't fit the stock z_chain_bottom_anchor, z_chain_guide, chain_retainer_bracket or the LDO z_chain_upper_mount. They're for 10x15 chain and sit where this chain goes.

## Parts
| Part | Where | Fixings |
|---|---|---|
| v2 FEMALE end (already printed) | Lower end: on top of the RIGHT-hand bed-support extrusion, at its rear end | 2x M5x10 BHCS + drop-in T-nuts in its top slot |
| `gantry/jflo15_end_male_gantry` (new print) | Upper end: on top of the rear gantry extrusion | 2x M5x10 BHCS + T-nuts, 14 mm apart along the slot |
| `gantry/jflo15_fixed_leg_guide` (new print) | On top of the rear gantry extrusion, around the fixed leg | 2x M5x10 BHCS + T-nuts, 20 mm apart along the slot |
| v2 male end | Spare | |
Plate: `build/3mf/S7_main_zchain-jflo15-gantry-end-male_fixed-leg-guide.3mf`

## 1. Lower end (fixed leg)
- Right-hand bed-support extrusion: X 267..287, top face Z -18.1, rear end at Y 502 (it stops at the rear bottom frame extrusion's front face). Nothing else sits on its top face at the rear.
- The female end's flange lies on that top face. The chain body is just to the RIGHT of the extrusion (X 287..307), pointing up. The bolts sit in the slot at Y 473.5 and 493.5, and the flange spans Y 468.5..498.5.
- So the chain's back face is 2.75 mm in front of where the rear gantry extrusion's front face will be (Y 498). Front-back can be fine-tuned after the gantry is in: the guide must slide freely over full Z.
- First pin about Z 12.9.
- Motor cables leave the end downward through its open window (X 292..307, Y 474..493). They go straight into the planned AWD deck hole: D25, centred at X 306, Y 489, i.e. 156 mm from the right inside frame face and 13 mm forward of the rear frame inner face (marker "Z CHAIN AWD deck drop" in the bay study). The bed-lead hole is 84 mm to the left.

## 2. Fixed-leg guide
- On the rear gantry extrusion's top face, window centred on the fixed leg (X 297). The plate spans X 282..312 and Y 468.25..518, 10 mm tall.
- Bolts at X 287 and 307. The window is 21.5 (X) x 24.5 (Y): 0.75 / 0.5 mm clearance, with 1.5 mm chamfered entries.
- Front edge trimmed to Y 468.25 after the v28 check, so it has about 3.5 mm to the X beam at rear-most Y (the envelope had 2.8).

## 3. Upper end (moving leg)
- On the rear gantry extrusion's top face, to the LEFT of the fixed leg. **Moving-leg centre X 244**: 53 mm left of the fixed leg (X 297), which is 218 mm from the right inside frame face (X 462). The chain body is at X 234..254. Put the tab's extra 8 mm on the LEFT (away from the guide), so the end spans X 226..254: 28 mm to the guide, and about 55 mm to the riser elbow. Final position is wherever both legs hang plumb (it slides).
- The right side is blocked: the AWD B rear drive frame plates reach into the band from X 366, and the cable cover from X 384.
- The tab spans 28 mm along X (8 mm beyond the chain on its floor side). The chain is centred 24.5 mm in front of the slot centre.
- First pin 31 mm above the extrusion top: Z 500.8 at max Z (extrusion top 469.8).
- Motor leads run along the TOP of the rear gantry extrusion (over the guide) into the chain from the side, tied in the two zip-tie slots on the tab. Nothing hangs in front of the rear gantry extrusion between X ~200 and 320.

## Clearances (Fusion v28, full sweep, head and X beam at rear-most Y)
- Chain zone: X beam 6.85, INDX head 11.15, rear gantry extrusion 2.76 (constant), top rear 2020 6.75, top panel acrylic 15.7.
- Upper end: X beam 3.78, head 7.9, guide 28.3, riser elbow 55. Guide: X beam ~3.5 after the trim, head 6.9, AWD drive frame 54.
- Lower end: right bed-support corner bracket 3.5.

## 4. Length
- Gantry travel dz -37.7..381.8 (position_max 380). Pin-to-pin length L = (500.8 - 12.9) + pi x R + 2s, where s is the straight run left above the upper end at max Z.
- With R 26.5: L = 571.2 + 2s. **Target L ~610 mm** (s ~20: loop top Z ~557, 16 mm under the top panel acrylic at 572.9). Usable range is 575..625 mm.
- At the lowest gantry, the bend sits around Z 311 (loop top ~347).
- **31 links** (613.8 mm pin to pin): s 21, loop top Z ~558.6 at max, 14 mm under the acrylic. 30 links (594 mm) also works, and 29 (574 mm, s 1.5) is the minimum. Don't use 32: the loop top would be about 4 mm from the top panel.
- Final trim with the gantry at max Z: at least one straight link above the upper end before the bend, and the loop top at least 8 mm under the top panel.

## 5. Order and cables
- Fit the lower end now (snug). Fit the chain after the gantry is installed, the guide and upper end are on, and the chain passes through the guide. Remove links only then. JFLO links come apart by flexing the side plates; no cutting.
- The chain carries only the 4 AWD motor cables (A1, A2, B1, B2). Beacon plugs into the INDX head's USB, the head runs through the umbilical, and X/Y are sensorless. If the lids open, lay the cables in after the length is set; if not, thread them before the second end goes on. Label both ends of each lead.

## the builder's chain measurements
- Bend: a full U is 73 mm across the outside of both legs, so R 26.5 centreline. Pitch: 19.8 mm (198 per 10 links). Both 2026-11-28/29.
