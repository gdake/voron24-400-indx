# Coroplast stand-ins for the deck side strips SL / SR (CAD hub, 2026-12-07)

The printed SL/SR (79.5 tall on edge) warped on the P1S and SR failed. the builder found a printed strip drops in from the TOP
and sits on the ledge clips, so: coroplast SL/SR now, printed strips from the Voron later, dropped in from the top.

| Part | File | Size | Holes |
|---|---|---|---|
| SL | deck_coroplast_SL.dxf | 79.5 x 317.25 | none |
| SR | deck_coroplast_SR.dxf | 79.5 x 317.25 | 2x D4.5 mains Wago rail: 52.5 from the LEFT (under-bed) edge = 27.0 from the frame-side edge, at 235.75 and 265.75 from the FRONT end |

4.3 mm coroplast, flutes front to back (along the 317.25). DXF origin = the strip's front-left corner seen from above.
Picture: deck_coroplast_strips.png. Source: coroplast_strips.py (same outline/holes as deck_print_SL/SR).

## Joiners: now on the coroplast centre, not welded to the strips
Coroplast can't be acetone-welded, and top-drop is easier this way. Fix the 6 printed joiners (20 x 30 x 2) under the
coroplast CENTRE's two side edges, 12 mm under the centre and 8 mm sticking out, each with one M3x10 button head from the
top (6 mm in from the centre's edge, at the joiner's middle) + M3 nut underneath. Add a strip of VHB under each joiner so
it can't spin. Joiner centres from the centre piece's FRONT edge: left edge 29.75 / 159.75 / 289.75, right edge
29.75 / 209.75 / 299.75 (the same places as before, clear of the DIN rails).
Then each strip drops in from the top: inner edge onto the joiners, outer edge onto the side-rail clips, ends onto the
support clips. The right joiner at 299.75 matters: SR's rear end has no support clip (bed-heater mains lane), so its
inner rear corner sits on that joiner. Later the printed strips drop in the same way (no welding needed for them either).
Before drilling, check that no wire channel hangs right under a joiner (the LV channel on the left, the mains channel on
the right). If one does, slide that joiner along the edge to clear it.

## SR carries the mains Wago rail
M4 screws from the top with fender washers (coroplast crushes under a bare head), nuts in the rail channel below.
Swapping to a printed SR later = take out those 2 screws, lift SR out from the top, drop the new one in, refit the
screws. No rewiring; the rail's PE lug stays on.
