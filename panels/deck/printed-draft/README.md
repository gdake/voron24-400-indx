# Printed deck draft (2026-12-05, CAD thread). the builder PICKED option C rev 2: final parts in ../printed-C/

the builder asked whether the 3-piece deck could be printed instead of cut coroplast, mainly so it looks neater. Not final:
nothing here goes to the print tracker until the builder picks an option.

Drawing: `deck_printed_draft_drawing.png` (options A, B and C side by side, bed fit, joints, table).

- **A. Coroplast v3 (as now):** `../deck_3piece_v3.*`.
- **B. All printed, 11 tiles, about 940 g of ABS, roughly 20 h:** front F1, F2 and rear R1, R2 print flat on the bed
  diagonal, top face down. The middle is 7 strips M1..M7, each the full 317 mm front to back, printed standing on
  edge along the bed diagonal (the builder's idea). The strip width is the print height, 46 to 88 mm. Seams sit in gaps between the
  bay screw holes. Under each seam, butterfly keys (`deck_print_butterfly_key.stl`, 22) go in pockets, so the top
  shows only a hairline. Acetone-weld the strips face down on a flat table.
- **C. Hybrid (the builder's idea, his pick 12-05), rev 2 with wider side strips, 6 tiles, about 460 g, roughly 10 h:** F1, F2,
  R1, R2 as in B, plus side strips SL (u 0.5..80) and SR (u 440..519.5), each 79.5 wide (prints 79.5 tall on edge).
  the builder asked for them 10 to 20 mm wider: left is +20 (seam 29 mm under the bed edge), right is +10 (seam 18 mm under).
  The right stops at +10 because the SSR and RS-25 DIN rails hang under the deck there. In C, their screws move 10 mm left
  (SSR u 359/427, RS-25 u 371/421; rails u 349..437 and 361..431), so both screws stay in the coroplast and the rail ends
  stop 3 mm short of the seam. Going +20 on the right too would make SR 89.5 tall and the rails move 20 left.
  The middle under the bed stays coroplast, 359 x 317.25 at u 80.5..439.5 (`deck_hybrid_coroplast_centre.dxf`, with
  its holes). It rests on 6 seam joiners (`deck_print_seam_joiner_hybrid.stl`, 20 x 30 x 2) acetone-welded under the
  printed strips' inner edges (left v 130/260/390, right v 130/310/400, clear of the rails). Fit order: the coroplast
  centre goes up from below first, then SL and SR, their joiners sliding under its edges. Out in reverse. C also needs
  4 butterfly keys. Option A (deck v3) keeps the old rail screw positions.

All the options keep the deck v3 outline and 4.3 mm thickness, so the 31 ledge clips stay as they are. Holes match v3
except the SSR and RS-25 rail screws in C (above). The holes print in.
STLs are in print pose, set at 45 deg and centred on a 256 bed. To check:
- Brim width on the flat tiles: 5 mm at most, 4 mm on R2.
- Clips: loose strips (B not welded), the strips in C and the corners of C's coroplast centre may each need an
  extra clip.
- In Fusion: anything under the deck at the seams, in C especially the LV-left channel near u 80 and the right
  mains channel near u 440, plus room for the SSR and RS-25 rails 10 mm further left.

Source: `deck_printed_draft.py` (`python deck_printed_draft.py .`), drawing `deck_printed_drawing.py`.
Placed STEP (model coords, B tiles plus C's side strips overlapping M1/M7): `deck_printed_draft_placed_v55_model_coords.step`.
