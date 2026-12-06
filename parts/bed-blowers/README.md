# Bed blowers (chamber heating), rev B (2026-12-05, CAD thread)

the builder's 4x Usongshine 24V brushless 5015 blowers are the chamber heater for now (a real chamber heater needs a second
circuit). Each blower lies flat, inlet UP, on the END of a bed support beside the bed, and a printed hood turns its air
into a 40 x 4.5 mm slot at deck level, 2 mm from the bed edge. The air sweeps the gap between the heater and the deck
(only 7.5 to 9.3 mm): it carries the heater's underside heat into the chamber and keeps the coroplast near chamber
temperature. The heater stays uninsulated; foil tape (shiny side up) goes on the deck under the bed.

**Rev B vs rev A:** fitted to the builder's real blower (photos + calipers 12-05). It is a volute body with two diagonal ear
holes, lead out of one side, and all of the builder's are RIGHT-handed (nozzle at the right end, inlet up, outlet away), so all
four units use the same tray and there are just two hoods. The blower drops onto two pins through its ear holes, its
nozzle goes into a socket in the hood's back wall (the body face stops on the wall), the hood's roof lip holds its
outlet end down, and the lead runs down a lane to a notch in the back rim. No RTV. The hood now
screws on from the top, so a blower can be swapped without touching the deck. Rev A files are in `revA_superseded/`.

**Status:** modelled 12-05 and updated the same day for the builder's 51.4 depth (nozzle tip to back), solid STLs, no
overlaps between blower, tray and hood. Not yet re-checked in Fusion (off
limits until the builder frees it). Rev B is 2.1 mm wider than rev A on the outer side of FR and RL: the FR unit's outer edge
(X 384.3) is 2.5 mm from the right XY joint's M3x30 heads at the gantry's hard bottom (rev A 4.6, rule 2.0), RL is
4.65 from the left XY joint. Unit top -19.3 (rev A -19.4): nozzle tool over the right units about 4.6.

## Blower (the builder's, 12-05)
Calipers: 51.34 side to side, 51.4 nozzle tip to back, 15.1-15.2 thick; the nozzle sticks out about 1.3-1.5 past the
rest of that end (body face to back about 50.1, matching the photo). Ear holes D4.6, 52.5 inside edge to inside edge
(57.1 centres, diagonal), flush with the bottom face; the near one about 6.0-6.5 from the body face (the builder ~5 from the
nozzle tip to its edge, photo 6.5); the pins are flatted to take 6.0-6.9. Nozzle 19.1 wide flush with the right side,
inside 15.75 x 12.8. Lead leaves the left side at bottom level, about 25 from the outlet end.

## Parts (`out/`, ABS/ASA, 4 walls)
| Part | Qty | Print |
|---|---|---|
| `BB_revB_tray_x4.stl` | 4 | flat side down (pins and posts up), ~14 g |
| `BB_revB_hood_FL_RR_x2.stl` | 2 | roof down, no supports, ~9 g (front-left + rear-right) |
| `BB_revB_hood_FR_RL_x2.stl` | 2 | roof down, no supports, ~9 g (front-right + rear-left) |

## Hardware per unit
- 2x M3x8 flat head + 2x M3 T-nuts: tray down into the bed support's TOP slot (countersunk flush, under the blower).
- 2x M3x10 flat head: down through the hood roof (countersunk flush) into the tray's two posts (self-tapping, 2.6 pilot).

## Assembly
1. Screw the tray to the end of the support.
2. Drop the blower on, inlet up, ear holes over the two pins. Lead down the lane on the blower's left side and out of
   the back notch.
3. Hood on: nozzle into the socket in its back wall, lip over the outlet end. Screw down snug only.
4. Lead along the deck to its D6 hole, taped down (about 39 mm on FL/RR, 14 mm on FR/RL), then as below.
If a pin binds, sand it (the pins only locate). If a blower ever buzzes, a dab of RTV under its back ear.

## Where (model coords; printer = model + 75)
- Trays: FL X -141.54..-84.2, Y -45.65..53.95; FR X 327.0..384.34 (same Y); RL / RR the same X at Y 277.8..377.4.
  Tray tops -36.1, rims -33.1, posts -22.9, hoods -19.3.
- FR = FL tray moved right (not mirrored); RR = FL turned 180 deg about (121.4, 165.875); RL = FR turned 180 deg.
- Left units overhang the left frame rail's top by 8.5 mm (the strip beside the bed is only 50.8 wide).
- KEEP CLEAR: nothing new under the right XY joint lower than model Z -17.5 (an X endstop there would hit the right units).

## Wiring
FAN4 (PD14), jumper VIN, blowers as 2 pairs. Leads drop through four D6 holes in the deck (deck v3, unchanged:
uv (33, 42), (475.8, 42), (33, 475.75), (475.8, 475.75)), just inboard of the Z-belt covers. The Z drive sits
~15 mm under each hole, so run the leads sideways under the deck along the nearest Z-motor lead to the Octopus.
Label both ends of every lead.

## Commissioning
Run the SSR soak tests with the blowers ON (worst case for the SSR and bed power). Watch chamber_low vs chamber_top
for mixing. Re-run bed PID with the blowers at their normal print speed.

## Files
`bed_blowers.py` (OCP model, `python bed_blowers.py out`), `bb_drawing.py` (review drawing, run from this folder),
`out/bed_blowers_revB_placed_v55_model_coords.step` (4 units + blower envelopes in model coords),
`out/bed_blowers_revB_drawing.png/.pdf`, `out/bed_blowers_revB_report.json`.
Deck ledge clip: `build/cad-model/deck/clip/`. Deck cut plan: `build/cad-model/deck/deck_3piece_v3.*`.
DIN rail spacers: `build/cad-model/deck/spacers/`.
