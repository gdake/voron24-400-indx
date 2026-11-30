# CPAP blower in the electronics bay (updated 2026-11-28)

The BIQU/BTT WS7040-24-V200 CPAP blower hangs in the electronics bay, rear centre, just under the deck. Its inlet faces DOWN and draws bay/room air from below. A printed elbow on its outlet turns the hose straight up into the printed riser (see `../cpap-riser/printed/README.md` for the riser, the 28 mm deck hole and the elbow at the top). The aluminium-tube riser in the earlier version of this file is dropped (the builder chose the printed riser).

Real blower size, from BTT's own model (`ref_WS7040-24-v200N_BTT.step`): 70 mm round body, 38 mm tall (79 mm across including the outlet spigot), outlet spigot 17.4 mm OD. Earlier notes said 124 x 124 mm; that was a bad bounding box.

## Printed parts (ASA/ABS)
| Part | File | Qty | Print notes |
|---|---|---|---|
| Cradle | cpap_cradle.stl | 1 | Print with the rear plate flat on the bed (rotate so the plate's back face is down). Ring and lip print vertically. ~17 cm3. |
| Outlet elbow | cpap_outlet_elbow.stl | 1 | Socket end down, spigot up. Supports only under the bend if your slicer wants them. ~4 cm3. |

Preview: cpap_bay_mount_preview.png. Placed CAD files (printer coordinates): cpap_cradle.step, cpap_outlet_elbow.step, cpap_blower_placed_REF.step (blower, reference only).

## Placement (printer coordinates; Z values to be confirmed by CAD)
- Blower axis at X 106.6, Y 459.0, vertical. Motor face (top) at Z -45, inlet face (bottom) at Z -82.9. Outlet points +X at Z -58.3.
- Elbow: socket on the outlet spigot, 90 degree bend (R12), then a 15 mm hose spigot pointing up on the riser axis (X 157, Y 481.45), top at Z -34.3, under and just into the 28 mm deck hole.
- Cradle: a ring under the blower's 6 rim lugs (the blower sits on it), a 6 mm lip around the lugs, and a rear plate (top at Z -43, under the deck edge) bolted to the front slot of the rear bottom 2020 (Y 502) with 2x M5 at X 82.6 and 112.6, Z -48.1.

## Hardware
- 2x M5x10 BHCS + 2x M5 T-nuts (rear bottom 2020, front slot).
- 1-2 zip ties around the blower and cradle (keeps it from lifting).
- Optional: a dab of RTV or a small hose clamp where the elbow socket meets the blower outlet, if it leaks.

## Steps
1. Check the front slot of the rear bottom 2020 between printer X ~65 and ~150: if a printed deck support sits there, slide it along the slot to make room for the cradle plate. Drop 2 M5 T-nuts into the slot near X 83 and X 113.
2. Bolt the cradle to them with 2x M5x10 BHCS (heads on the plate's front face). Leave them slightly loose.
3. Push the outlet elbow onto the blower's outlet spigot (snug slip fit), hose spigot pointing up.
4. Set the blower into the cradle, inlet down and motor face up, with its rim lugs resting on the ring, the outlet and elbow in the open sector, and the ribbon cable in the lip gap. Zip-tie it.
5. Slide the cradle sideways until the elbow's hose spigot is centred under the deck hole, then tighten the M5s.
6. BEFORE seating the riser base: push the bare CPAP hose (cuff cut off) down through the 28 mm deck hole and onto the elbow spigot, past the barb. Then feed it up through the riser base and segments as in the riser README.
7. Mount the BLDC driver board just under the deck, at least 3 mm left of the cradle ring (CAD: printer X 23.6..63.6). Connect the blower to it, and the driver to FAN0 PA8 as in the wiring plan.
8. Keep at least ~15 mm free under the inlet (nothing stored right below it).


## Update 2026-11-29 (CAD hub): 12 mm silicone tube
The CPAP air now runs in one continuous 12 mm ID x 16 mm OD silicone tube from this elbow, up inside the riser, and through cable chains to the head (route B, see `../../feed-entry/umbilical-study.md`). Print **`cpap_outlet_elbow_12mm`** instead of `cpap_outlet_elbow`: same socket, bend and position, but the hose spigot is 12.8 mm OD with a 13.8 mm ridge and a 10 mm bore. Push the silicone on past the ridge (soapy water helps). The original 15 mm spigot version is kept for the 14 x 18 tube fallback. Source: `cpap_outlet_elbow_12mm.py` (runs `cpap_bay_mount.py` with the spigot changed). The cradle is unchanged.
