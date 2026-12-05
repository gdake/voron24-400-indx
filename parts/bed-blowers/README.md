# Bed blowers (chamber heating), rev A (2026-12-04, CAD thread)

the builder's 4x 24V 5015 blowers are the chamber heater for now (a real chamber heater needs a second circuit). With the
3-piece deck flush with the bed-support tops, the old plan (blowers on the supports' inner faces) no longer fits, and
the gap from the deck to the heater is only 7.5 to 9.3 mm. So each blower lies flat, inlet UP, on the END of a bed
support beside the bed, and a printed hood turns its air into a 40 x 4.5 mm slot at deck level, 2 mm from the bed edge.
The air sweeps the gap between the heater and the deck: it carries the heater's underside heat into the chamber and
keeps the coroplast near chamber temperature. The heater stays uninsulated; foil tape (shiny side up) goes on the deck
under the bed.

**Status:** drawn and clearance-checked in the model 12-04, all four pass (2 mm to moving parts, 1 mm to fixed), at the
gantry's real hard-bottom pose and normal poses: nozzle tool 4.75 over the right units at head X 400, right XY joint
M3x30 heads 4.55, left XY joint 6.85, bay parts under the deck 4.2+. Jet paths clear in the model (the builder's bed spacers
are not modelled; they sit on the supports, beside the jets). Before printing: the builder checks one blower with calipers
(body about 51 x 51 x 15, outlet about 20 x 15, flush with the end of its side) and does the handedness test below.

## Parts (`out/`, ABS/ASA, 4 walls)
| Part | Qty | Print |
|---|---|---|
| `BB_tray_x4.stl` | 4 | flat side down, ~12 g |
| hoods, set R or set L (below) | 2 + 2 | roof down, no supports, ~9 g |

Which hoods: lay one blower flat, inlet up, outlet pointing away from you.
- Outlet at the RIGHT end of that side: **set R** = `BB_set_R_hood_FL_RR_x2` (x2) + `BB_set_R_hood_RL_FR_x2` (x2).
- Outlet at the LEFT end: **set L** = `BB_set_L_hood_FL_RR_x2` (x2) + `BB_set_L_hood_RL_FR_x2` (x2).

## Hardware per unit
- 2x M3x8 flat head + 2x M3 T-nuts: tray down into the bed support's TOP slot (countersunk flush, under the blower).
- 2x M3x8 flat head: up through the tray into the hood's two bosses (self-tapping, 2.6 pilot).
- A few dabs of high-temp RTV silicone to hold the blower in its pocket, outlet pushed against the hood opening.

## Where (model coords; printer = model + 75)
- FL X -139.4..-84.2, Y -46.35..53.95; FR = mirror at X 327..382.2; RL / RR = mirrors at Y 277.8..378.1. Top Z -19.4.
- Left units overhang the left frame rail's top by 6.4 mm (the strip beside the bed is only 50.8 wide).
- KEEP CLEAR: nothing new under the right XY joint lower than model Z -17.5 (an X endstop there would hit the right units).

## Wiring
FAN4 (PD14), jumper VIN, blowers as 2 pairs. Leads drop through four D6 holes in the deck beside the trays (deck v3:
uv (33, 42), (475.8, 42), (33, 475.75), (475.8, 475.75)), just inboard of the Z-belt covers. The Z drive sits
~15 mm under each hole, so run the leads sideways under the deck along the nearest Z-motor lead to the Octopus.
Label both ends of every lead.

## Commissioning
Run the SSR soak tests with the blowers ON (worst case for the SSR and bed power). Watch chamber_low vs chamber_top
for mixing. Re-run bed PID with the blowers at their normal print speed.

## Files
`bed_blowers.py` (OCP model, `python bed_blowers.py out`), `bb_drawing.py` (review drawing),
`out/bed_blowers_placed_v55_model_coords.step` (4 units + blower envelopes in model coords, set R shown),
`out/bed_blowers_drawing.png/.pdf`, `out/bed_blowers_report.json`.
Deck ledge clip: `build/cad-model/deck/clip/`. Deck cut plan: `build/cad-model/deck/deck_3piece_v3.*`.
