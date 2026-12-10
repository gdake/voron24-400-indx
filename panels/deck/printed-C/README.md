# Deck, printed hybrid (option C rev 2): FINAL, the builder picked it 2026-12-05 (CAD thread)

Replaces the coroplast deck v3 pieces (`../deck_3piece_v3.*`). Printed ABS everywhere it shows; a coroplast centre
stays hidden under the bed. Same outline, 4.3 mm thickness and ledge clips as deck v3 (`../clip/`, 31 clips).
Source and the other options: `../printed-draft/` (`deck_printed_draft.py`). Drawing: `deck_printed_draft_drawing.png`
(option C is the right-hand plan).

## Parts
| Part | Qty | File | Notes |
|---|---|---|---|
| Front left / right tile | 1 + 1 | deck_print_F1.stl, deck_print_F2.stl | flat, top face DOWN (already posed), brim 5 mm max |
| Rear left / right tile | 1 + 1 | deck_print_R1.stl, deck_print_R2.stl | flat, top face DOWN, brim 5 mm max (R2: 4 mm) |
| Left side strip SL | 1 | deck_print_SL.stl | stands on edge on the bed diagonal, 79.5 tall, brim 10 |
| Right side strip SR | 1 | deck_print_SR.stl | on edge, 79.5 tall, brim 10; mains Wago rail holes print in |
| Butterfly key | 4 | deck_print_butterfly_key.stl | 20 x 12 x 2, under the F and R seams |
| Seam joiner | 6 | deck_print_seam_joiner_hybrid.stl | 20 x 30 x 2, 3 under each strip's inner edge |
| Coroplast centre | 1 | deck_hybrid_coroplast_centre.dxf | cut 359 x 317.25, 4.3 coroplast, flutes front to back |

ABS on the P1S, the builder's usual profile, 4 walls. About 460 g and roughly 10 h over 6 big plates (one tile or strip each);
the keys and joiners fit beside any of them. All STLs are already rotated 45 deg and centred on the 256 bed.

## Coroplast centre holes (D4.5, measured on the top face from its left and front edges)
- Octopus rail: (64.5, 64.75), (64.5, 212.75)
- SSR rail: (278.5, 99.25), (346.5, 99.25)
- RS-25 rail: (290.5, 160.25), (340.5, 160.25)
- LOP-600 rail spacers: (254.5, 298.25), (334.5, 298.25)
The SSR and RS-25 rail screws are 10 mm further left than deck v3, so those two DIN rails sit 10 mm further left
(rails u 349..437 and 361..431 from the frame inner left face). Their right ends then stop 3 mm short of SR.

## Assembly
1. Dry fit F1 + F2 face down on a flat table with 2 keys in the pockets underneath. Check the top is flat and the seam
   is tight, then acetone-weld the keys and the seam. Same for R1 + R2. Fit them on their clips like deck v3.
2. Acetone-weld 3 joiners under each strip, along its inner edge (the edge that goes under the bed), 12 mm under the
   strip and 8 mm sticking out. Joiner centres from the strip's front end: SL 29.75 / 159.75 / 289.75,
   SR 29.75 / 209.75 / 299.75 (these clear the DIN rails).
3. Middle, from below: the coroplast centre (with its DIN rails) goes up first and sits on its support clips. Then SL and
   SR go up from below, their joiners sliding under the coroplast's side edges, and clip to the side rails and supports.
   Out in reverse: strips first.
4. Foil tape, shiny side up, on the deck top inside the bed outline (as v3).

Seams: F at u 260, R at u 255, strips at u 80 (29 mm under the bed edge) and u 440 (18 mm under).
To check at fit-up: the SR rear end has no rear-support clip (the bed-heater mains lane is there), so it relies on the
right-rail clips and the v 400 joiner; add a clip if it sags. Pending model check once Fusion is free: anything under
the deck at the strip seams (LV-left channel near u 80, right mains channel near u 440) and room for the SSR and RS-25
rails 10 mm further left.

## Update 2026-12-09 (CAD hub, Fusion v58 / SolidCraft check)
- The right-rail clip on the REAR piece moves from v 460 to v 473 (13 mm further back): at 460 it hit the inlet fuse holder.
  The other 30 clips are unchanged. Source `../make_deck_v3.py`, plan `../deck_3piece_v3.png`.
- Wire channels under the deck must be fixed to ONE deck part only, so the strips can lift out from the top. The LV-left
  channel moves fully under SL, model X -80..-54 / u 53..79, Y 9..318 (the centre option touched the Octopus, its terminals
  and the USB lane; checked in Fusion v59 + SolidCraft v004, 12-09). It now overlaps where the loose 54V motor bundle and the
  sleeve A/B risers run (X -85..-67), so those move BESIDE it, outboard at X -106..-80 / u 27..53, still under SL (the builder 12-09; model round 4 running). The
  mains front channel is cut in two at the right seam (X 307 model / u 440): one piece on the centre, one on SR, with the
  wires running through both.
