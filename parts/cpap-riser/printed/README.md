# Printed CPAP riser (ASA/ABS), 2026-11-28

Replaces the aluminium-tube riser (old socket and clamp files are in `../obsolete-aluminium-tube/`).
the builder chose a printed riser so both hose exits can have rounded edges that won't wear the hose.

The CPAP hose (19 mm OD over the wire) rises from the blower in the electronics bay, through the deck, up the rear of the chamber in a rigid printed tube. At the top, a split elbow turns it forward under the top panel, and it leaves through a rounded bell mouth into the umbilical. The tube sits in the ~33 mm gap that the X beam (at rear-most Y) and the rear gantry extrusion move through, with ~3.9 mm each side, so it must be straight and plumb.

## Parts (plate `build/3mf/S7_main_cpap-riser_3-tube-segments_elbow-L-R.3mf`, unsliced)
| Part | File | Print | Notes |
|---|---|---|---|
| Base segment | `riser_seg1_base_deck-flange` | flange down, 203 mm tall | deck flange + rear tab (same footprint as the old socket), R3.5 rounded inlet at the bottom |
| Middle segment | `riser_seg2_middle` | recess end down, 202 mm | |
| Top segment | `riser_seg3_top` | recess end down, 187 mm | top end goes into the elbow socket |
| Elbow left half | `riser_elbow_left_half` | split face down | hex nut traps + Link Cable tie tab |
| Elbow right half | `riser_elbow_right_half` | split face down | M3 head counterbores |

ASA or ABS (the builder's tuned Sunlu ABS profile is fine: chamber max is 60C). Project rule: 10 mm brim, merged. 4+ walls; the tube wall is 2.3 mm. Total about 160 cm3.

Tube: 25.4 mm OD, 20.8 mm bore. Lap joints: 15 mm long, flush inside and out (male 23.0 / female 23.2). Elbow: hose channel 21 mm, bend radius 21 mm to the hose centreline, bell mouth with an R4 rounded lip.

## Hardware
- 1x M5x10 BHCS + 1x M5 drop-in T-nut: base tab into the top slot of the rear bottom extrusion.
- 2x M5x16 BHCS + 2x M5 drop-in T-nuts: elbow arms into the bottom slot of the top rear extrusion (one per half, 14 mm apart).
- 3x M3x25 SHCS + 3x M3 nuts: through the elbow halves (heads in the right-half counterbores, nuts in the left-half traps).
- 1x M3x30 (or M3x35) SHCS + M3 nut + washer: front-lower elbow bolt, nut and washer on the outside face (no trap there, to stay clear of the head).
- 1 small zip tie (3.6 mm or narrower): Link Cable on the elbow tab.
- Optional: thin CA, or ABS/ASA slurry, for the two lap joints.

## Positions (printer coordinates)
- Riser axis: X 157, Y 481.45, exactly vertical. Deck hole 28 mm at the same centre.
- Base flange on the deck top (Z -38.1); column top at Z 524 (nominal).
- Elbow: socket Z 489..529 (the tube goes 30-40 mm in, about 5 mm of play either way for print length). Arms under the top rear extrusion (bottom face Z 551.9), M5s at Y 512. Bell mouth faces forward (toward the doors) at Z 552, its front face at Y 456.45. Top of the elbow Z 568.6 (top panel foam at 571.9).

## Mounting steps
1. Print the plate. Check that the hose slides through each segment by hand. Dry-fit the two lap joints: they should push together snugly. If one is tight, sand the male stub lightly.
2. Cut the 28 mm deck hole at X 157, Y 481.45 and deburr it.
3. Drop one M5 T-nut into the top slot of the rear bottom extrusion near X 157, and two into the bottom slot of the top rear extrusion around X 157.
4. Feed the hose's top end up from the blower through the deck hole. Thread the segments onto it in order: base (hose enters the flange end), middle (recess end down), top (recess end down). Push the joints together. If gluing, put thin CA on the stubs and hold the column straight against a level or straight edge until it sets.
5. Seat the flange on the deck over the hole with the tab on the extrusion. Fit the M5x10 into the T-nut, snug only.
6. Lay the hose into the right elbow half, up through the socket, around the bend and out of the bell mouth. Close the left half over it. Fit the four M3 bolts finger-tight.
7. Slide the elbow down over the tube top and swing its arms under the top rear extrusion. Fit the two M5x16 bolts up into the T-nuts, finger-tight.
8. Check the column is plumb in BOTH directions (front-back and left-right) with a level. Then tighten the M5s, then the M3s.
9. Move the gantry by hand through full Z, with the toolhead at the rear-most Y, across all of X. Nothing may touch. Tight spots: the X beam and rear gantry extrusion (~3.9 mm each side of the tube), and the head's strain relief below the mouth at full rear and full height (~3.7 mm).
10. Link Cable: run it along the rear band to the elbow at about Y 486, Z 552. Turn it forward just left of the elbow, keeping at least a 30 mm bend radius. Lay it on the tab between the two slots and zip-tie it, then run it forward alongside the hose into the umbilical. Label both ends of the Link Cable now if not already done.
11. Push the bare hose onto the blower outlet (bottom) and INDX_CPAP_Duct_Top (top), as in the fans plan.

## Clearances (CAD, printer coordinates, head at rear-most Y, full Z travel)
- Tube: X beam 3.85 mm, rear gantry extrusion 3.86 mm, Z chain guide 8.65 mm (unchanged from the aluminium tube: same OD and axis).
- Elbow vs head: >= 3.5 mm in front below Z 535 (head max Y 460.6), 3.75 mm at the mouth above Z 535 (strain relief max Y 452.7). Elbow bottom (Z 489) is 14 mm above the highest gantry part (Z chain guide top 474.8 at max Z).
- Static: top panel 4.3 mm to the acrylic (the foam strip is not over the riser), top rear 2020 front face 1.05 mm, back panel foam 1.05 mm.
- Fusion v24 full-travel sweep (dz -37.7..381.8, head at rear-most Y, all X): INDX strain relief 3.7 mm (tightest, at dz 347), PCB cover 4.4, Beacon 17.7, carriage 26.9; X beam 3.85 / rear gantry extrusion 3.86 / Z chain guide 8.65 to the tube, about 20 mm to the elbow; gantry wiring bundles 8.8 and 11.4 mm to the tube.

Source scripts: `gen/riser_printed.py` (OCP geometry, run with `save`), `gen/riser_plate.py` (3MF), `gen/riser_view.py` (section). Section view: `riser_printed_section.png`.


## Update 2026-11-29 (CAD hub): route B, plate ON HOLD
The CPAP tube now runs in cable chains (see `../../feed-entry/umbilical-study.md`). Changes:
- **Top segment regenerated:** shoulder at Z 499 with a 15 mm male stub on top (same lap joint as the other segments), 177 mm long including the stub. Base and middle segments are unchanged.
- **The split elbow in this folder (`riser_elbow_left/right_half`) is superseded.** A new split down-elbow (R40 sleeve, 20.8 bore, 15 mm leg with a female lap recess over the stub at Z 499..514, mouth pointing down into a hanging loop) is drafted in Fusion on the desktop PC and will replace it here.
- The tube is now one continuous 12 mm ID x 16 mm OD silicone piece from the blower to the head, running inside the riser (the bore stays 20.8).
- The plate `S7_main_cpap-riser_3-tube-segments_elbow-L-R.3mf` is on hold in the print tracker until the new elbow is added. Don't print the old plate.
