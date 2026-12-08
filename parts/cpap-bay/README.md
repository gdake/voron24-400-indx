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
7. Mount the driver and adapter boards on the printed board carrier under the rear bed support (see "Board carrier" below). Connect the blower to the driver, and the adapter to FAN0 PA8 and the LRS as in the wiring plan.
8. Keep at least ~15 mm free under the inlet (nothing stored right below it).


## Update 2026-11-29 (CAD hub): 12 mm silicone tube
The CPAP air now runs in one continuous 12 mm ID x 16 mm OD silicone tube from this elbow, up inside the riser, and through cable chains to the head (route B, see `../../feed-entry/umbilical-study.md`). Print **`cpap_outlet_elbow_12mm`** instead of `cpap_outlet_elbow`: same socket, bend and position, but the hose spigot is 12.8 mm OD with a 13.8 mm ridge and a 10 mm bore. Push the silicone on past the ridge (soapy water helps). The original 15 mm spigot version is kept for the 14 x 18 tube fallback. Source: `cpap_outlet_elbow_12mm.py` (runs `cpap_bay_mount.py` with the spigot changed). The cradle is unchanged.


## Board carrier (2026-12-05, CAD hub)
`cpap_board_carrier.stl`: print 1, ABS/ASA, 4 walls, standoffs up as exported, about 14 g. Drawing: `cpap_board_carrier_drawing.png`.
A 3 mm plate screwed up into the rear bed support's BOTTOM slot (2x M3x8 flat head + 2x M3 T-nuts, heads flush on the
underside). Both boards hang under it on 5 mm standoffs, component side DOWN: the adapter (black, M3 holes on 29.9
square, 4x M3x6) at the front, the driver (blue, M2 holes on 35.95 x 45.88, 4x M2x6) at the back, with a 16.7 mm gap
between them. Turn the driver so its right-angle 8-pin (the blower lead) faces FORWARD into that gap: the blower lead
(195 mm) leaves the cradle's lip gap on the +X side and runs round the front of the blower to it, about 175 mm. The
driver's other end (6-pin and the unused 2-pin) and the adapter take the kit's two short leads between the boards
(195 and 235 mm). The 24V (spade) and FAN0 (pin) leads, just under 2 m each, arrive from the front along the LV channel.
Raised arrow on the underside points to the front of the printer. Zip-tie slots on both long edges.
Space (model): X -51.4..-11.4 (3.0 from the cradle ring), Y 320..424, plate top -58.1, lowest point about -84 (adapter
levers), driver parts to -77.3. Checked offline against the bay layout only: re-check below -77 and the blower lead
route in Fusion once it is free. Source: `cpap_board_carrier.py` (`python cpap_board_carrier.py .`).

## Update 2026-12-06 (CAD hub): 10 mm silicone tube (replaces the 12 mm)
The 12 x 16 tube kinked even in the R34 test channel, so the CPAP line is now Feelers 10 mm ID x 16 mm OD thick-wall silicone (ordered 12-06, due Wed 12-09). Print **`cpap_outlet_elbow_10mm`** instead of `cpap_outlet_elbow_12mm`: same socket, bend and position (spigot axis X 157, Y 481.45, top Z -34.3), but the hose spigot is 10.7 mm OD (about 7% stretch) with an 11.6 mm ridge and an 8.2 mm bore. Push the tube on past the ridge (soapy water helps). Print 1 in ABS/ASA with the socket face flat on the bed (the hose spigot then points sideways, which prints fine, as the 12 mm elbow did); the spigot wall is 1.25 mm, so the slicer fits fewer than 4 walls there. Outside diameter is unchanged at 16, so the deck hole, riser, chains and clips stay as they are. Source: `cpap_outlet_elbow_10mm.py` (runs `cpap_bay_mount.py` with the spigot changed). If you already printed `cpap_outlet_elbow_12mm`, it is no longer used.

## Rev B of the 10 mm elbow (2026-12-07, CAD hub) - replaces the 12-06 file of the same name
the builder's first print showed two faults, both now fixed in `cpap_outlet_elbow_10mm` (same name, same position):
- A solid dome closed the socket (wide end). The bend was built from cylinders and spheres, and its first sphere poked 6 mm back into the socket. That was in every elbow version since 11-28 (`cpap_outlet_elbow`, `_12mm` too). The bend is now one exact 90 degree torus, so the air path is open from the socket's 11 mm end-wall hole through the bend.
- The spigot snapped: at 10.7 mm OD it sat inside the 11 mm bend bore and was joined by almost nothing. Now there is a 15 mm OD neck (1.5 long) on top of the bend, an R2 fillet into the 10.7 barrel, and the bore steps 11 -> 8.2 through a 45 degree cone inside the neck. Spigot top still Z -34.3; the tube slides on about 8.5 mm to the fillet (ridge 2.5 above it).
Print 1, ABS/ASA, socket face on the bed. Source `cpap_outlet_elbow_10mm.py` is now standalone (no longer patches `cpap_bay_mount.py`). Before/after picture: `../../feed-entry/head-cpap/remix/cpap_10mm_revB_fixes.png`. Do not print the old `cpap_outlet_elbow` or `_12mm` files: they have the same dome.
