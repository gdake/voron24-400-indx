# Z chain ends for the builder's JFLO 15x15 chain

The Z chain is needed: on a 2.4 the gantry flies in Z and carries all four LDO AWD motors, so one chain (645 mm stock 400, 715 mm with 570 mm Z rails) runs from the frame to the gantry with the motor cables.

- `jflo15_end_female.stl`: takes the chain's pin end (6.15 mm holes, 19.3 mm inner gap).
- `jflo15_end_male.stl`: takes the chain's hole end (5.85 mm pins, 19.0 mm outer width).
- Each bolts flat to a 2020 extrusion face with 2x M5 + T-nuts, 14 mm apart along the slot.
- `jflo15_chain_ends.py`: CadQuery source, all sizes at the top.

Status: first draft from the builder's caliper readings (2026-11-24). Print one of each and test the snap-fit before relying on them. These replace the stock z_chain_bottom_anchor / z_chain_guide / LDO z_chain_upper_mount, whose pockets are sized for 10x15 chain.

## v2 (2026-11-28, CAD thread) — use these; v1 files above are superseded
Folder `v2/`: `jflo15_end_female_v2`, `jflo15_end_male_v2` (STL + STEP), source `jflo15_chain_ends_v2.py` (OCP, no CadQuery), comparison `v1_vs_v2_sections.png`.
Plate: `build/3mf/S7_main_zchain-jflo15-ends-v2_female-male_UPSIDE-DOWN.3mf` (unsliced).

Changes after the builder's test fit:
- **Rub fix:** the rounded end is now R9 about the pin/hole (v1 R10), so it's 1 mm shorter all round and clears the chain's internal rim. The floor starts at 11 mm from the joint (v1 10).
- **Tab notches (male end):** each side plate has a sector notch at the tip, cut through the plate from r 6.0 outward (3 mm in from the R9 edge, like the real link), +-52 deg about the chain direction, for the chain's internal travel-limit tabs. the builder's calipers: tab 2.97 wide, 1.75 high, inner edge 3.5-3.6 mm from the hole edge (r ~6.6); real notch 3 mm deep with a 9.48 mm chord (~61 deg), running from 11 deg on one side of the tip to 51 deg on the other (square-on photo). Ours is symmetric so either mounting orientation seats, which means the first link can tilt a little past straight at the end piece.
- **Stronger mounts:** flange 6 mm thick (v1 4) and 30 wide (v1 26). Ears join the side plates to the flange over their full height (v1 joined only through the 4 mm floor). Side gussets outside the plates, floor 5 mm, side plates 2.6 (female) / 2.5 (male). The centre gusset under the floor is kept between the bolt heads (v1's full-width gusset sat where the M5 heads go).
- **Bolts:** 2x M5 (BHCS, M5x10 into T-nuts) at 20 mm spacing (v1 14). The joint is 25 mm from the flange face (v1 24).
- **Print UPSIDE DOWN:** the side plates' top edges go on the bed (the plate is already oriented that way). Layers then run through the plates, floor and flange together, which is much stronger than v1's flange-down orientation (layer lines across the mount). No supports needed apart from maybe the underside of the round ends. ASA/ABS, 4+ walls, high infill (>= 40%).

## Gantry-side parts (2026-11-28, CAD thread). Placement: `placement.md`
The v2 ends' two M5s run along the chain's pin axis, so a v2 end only fits a slot running FRONT TO BACK. The chain folds left-right in the band behind the gantry, so:
- **Lower end:** v2 FEMALE end, as printed, on top of the right-hand bed-support extrusion (its slot runs front to back).
- **Upper end:** `gantry/jflo15_end_male_gantry` — the v2 male chain interface plus a 10 mm tab (28 mm along the extrusion, flush with the plate edges so it prints upside down like v2) that lies on TOP of the rear gantry extrusion, 2x M5x10 BHCS + T-nuts 14 mm apart ALONG that extrusion's slot. The chain points up, centred 24.5 mm in front of the slot centre. Two zip-tie slots on the tab for the motor leads. The v2 male end becomes a spare.
- **Fixed-leg guide:** `gantry/jflo15_fixed_leg_guide` — a 10 mm plate on top of the rear gantry extrusion (2x M5x10 + T-nuts along the slot) with a 21.5 x 24.5 mm window (0.75 / 0.5 mm clearance, chamfered entries; front edge trimmed for 3.5 mm to the X beam) that the fixed leg slides through. It replaces the stock z_chain_guide, which is for 10x15 chain.
- Source `gantry/jflo15_gantry_parts.py` (OCP; imports `v2/jflo15_chain_ends_v2.py`). Plate `build/3mf/S7_main_zchain-jflo15-gantry-end-male_fixed-leg-guide.3mf` (male end upside down like v2; guide flat). ABS/ASA, 4+ walls, >= 40% infill, project 10 mm merged brim.
