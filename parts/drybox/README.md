# Drybox insert, Sterilite 20 qt (3 or 4 spools)

Concept page: (private build plan) Source: `insert.py` (CadQuery; `python insert.py <outdir>` rebuilds everything).
First draft, not test-fitted. Print one end plate, one divider and two rollers first, and dry-fit them in a box.

## How it works
Two 8 mm rods run the length of the box, 120 mm apart and 20 mm up, held by an end plate at each end. Each spool sits on two printed rollers (28 mm OD, a 608 bearing in each end), so it turns freely. Dividers on the rods keep spools in their 70 mm slots, and the whole insert lifts out as one unit for loading at the desk.
A 205 mm spool sits with its centre 120 mm up and its top at 222 mm (inside height 244). Filament leaves the top of each spool and goes straight out through an outlet bar on the long wall.

## Parts per box
| File | 3-spool | 4-spool | Notes |
|---|---|---|---|
| end_plate_x2 | 2 | 2 | 6 mm plate |
| divider | 2 | 3 | 3 mm plate, 110 mm tall |
| roller (68 mm) | 6 | 8 | press a 608 into each end |
| outlet_bar_outer_Nport | 1 | 1 | ECAS04 press fits (8.3 mm bore, 6 mm deep), outside the box |
| outlet_bar_inner_Nport | 1 | 1 | filament funnels plus M3 nut pockets, inside the box |

Hardware per box: 2× 8 mm rod, 300 mm long (smooth rod or cut steel). 608 bearings: 12 (3-spool) or 16 (4-spool). ECAS04: 3 or 4. 2× M3×20 SHCS + 2× M3 nuts for the outlet bars. A thin gasket (TPU printed 1 mm, or foam) each side of the wall. Desiccant: in the end bay (3-spool) or a lid clip (4-spool).
**Lid ports (replaces the wall outlets, the builder 2026-11-28):** the same two bars clamp through the LID instead of the wall: outer bar (ECAS04 bores) on top, inner bar (funnels) underneath, facing the spools. Place them on the flat centre panel along the FRONT long edge, with the port centres about 25 mm in from the step at the panel edge, and each port above its spool slot. Measure the slot positions from the lid end (43, 116, 189 and 262 mm from the inside of the end wall), because the 3-spool layout is not centred. Use the inner bar as a drill template: 5 mm per port and 3.4 mm for the two screws. Each spool feeds up from its front edge. The inner bar hangs about 15 mm above the spool top, so it clears.

## Slot positions (from the inside of the end wall)
Slot centres are at 43, 116, 189 (and 262) mm, 73 mm apart. The outlet bar is 196 mm long (3-port) or 269 mm (4-port).

## Print
ABS/ASA or PETG, 4 walls, 30% infill. Print plates flat. Print rollers standing on end; the bearing seats are 22.1 mm, so tune for a firm press.

## Still open
- ECAS04 outer size wasn't found; the 8.3 mm bore comes from the Infinity Flow listing.

## Buffer box (`buffer/`, script `buffer_box.py`)
Replaces the 50 mm-radius loop tray (the builder 2026-11-28: too tight for stiff filaments). The old tray script and files in `loop_tray.py` / `loop/` are superseded and left out of this zip.

The buffer box stands on the wire deck at the feed slot (rack x 352.5 = printer X 202, the dock centre), long side front to back: frame front at deck depth 20, back at 428, 510 mm of sheet height plus the combs (518 overall, 50 under the ceiling). Sized for ~490 mm of tube travel over the full XY + Z range (CAD hub, 2026-11-29). Each tube rises through the entry comb (deck depth 276, over one 96.85 × 47 opening; the 9 holes span 68 mm along the rack), loops inside its own 6 mm slot and leaves through the top-back comb heading back at 488 mm up. With the most tube inside the printer it makes a single quarter turn of about 95 mm radius; the extra (up to ~490 mm) bulges forward into a loop.

**Sheets (cut by hand):** 10 pieces, 396 × 510 mm, 2 mm thick (coroplast, or 1.5 to 2 mm polycarbonate or PETG; grooves are 2.3 mm). Clamp the stack in the combs, then drill 3.2 mm through each comb's bolt hole into the sheets.

| Printed part | Qty | Notes |
|---|---|---|
| buffer_comb_bottom_front | 1 | foot extends 40 mm back, zip-tie slots |
| buffer_comb_bottom_back | 1 | foot extends 40 mm forward, zip-tie slots |
| buffer_comb_entry | 1 | foot extends 25 mm front and back, 9 flared tube holes; sits at deck depth 276 |
| buffer_comb_top_front | 1 | |
| buffer_comb_top_back_exit | 1 | 9 exit holes, flared inside |
| buffer_comb_mid_front / mid_back / mid_top | 1 each | |

Hardware: 8× M3×90 bolts (or M3 threaded rod) with nuts and washers, 8 zip ties to the wire (through the slots in the front/back foot extensions). Print ABS/ASA (or PETG; it's outside the chamber), 3 walls, 20% infill, slots facing up.

Still open: the lid port plate, which replaces the wall outlet bars (needs the builder's lid photo or flat-area width).

## Layout on the deck and tube drops (2026-11-30, replaces the overhead beam)
the builder's rule: the dryboxes may go only a little past the Voron's width and must stay clear of the Qidi's and P1S's feed systems. So there are two boxes of 4 spools (the 8 docked tools; T8 is hand-swapped), turned long side front to back, right beside the buffer:
- Box 1: rack x 15..301. Box 2: rack x 410..696 (the Qidi starts at ~705). Both at deck depth d 192..602. The buffer occupies x 311.5..393.5 including its feet, so the gaps are ~10 mm (box 1) and ~16 mm (box 2); each box slides forward along the buffer's flat side sheet. The buffer feet are no wider than the combs and extend front/back instead (2026-11-30 fix: the earlier 120 mm feet stuck out under the boxes).
- The lid port bar (4-port outlet bars) runs along each box's long edge facing the buffer: port line at about x 236 (box 1) and x 475 (box 2). Ports sit over the spool slots, at about d 287 / 360 / 433 / 506 with the slots counted from the front end wall.
- The tubes leave the buffer's top-back comb heading back at 488 mm up. T0-T3 drop left into box 1 and T4-T7 drop right into box 2, as free tubes cut to length in place, with ~150 mm of slack so a box can slide forward before you unplug. The spare hole (T8) stays empty or capped.
- Every box slides straight forward with nothing in its lane. The rack's corner posts do not stick up above the deck (the builder, 2026-11-30), so box 1 at the left end slides out freely.

The overhead beam, posts, turn plate and ribbon clips (`overhead.py`, `overhead/`) are superseded and left out of this zip.

Rack layout (2026-11-30): slot at rack x 352.5 / deck d 276 (printer X 202, Y 200); boxes turned, at x 15..301 and 410..696, d 192..602.
