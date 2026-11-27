# Pi 5 + INDX Link Board enclosure (A4 draft 1, 2026-11-27)

The enclosure sits outside the chamber, high on the rear frame next to the umbilical anchor (2026-11-27). Its long axis runs vertically along a rear 2020 extrusion.

- `pi_link_enclosure.py`: CadQuery source with all parameters at the top. Regenerate with `python3 pi_link_enclosure.py`.
- `*_base.stl/.step`, `*_lid.stl/.step`: current output. Outside size about **220 × 105 × 45 mm**.
- `preview-base.png`: preview of the base.

| Feature | Status |
|---|---|
| Pi 5 on 4 standoffs (M2.5 heat-set inserts or self-tap). USB/Ethernet end faces the bottom, with 40 mm of plug room. The micro-HDMI edge faces the open half of the box, with about 40 mm for the plug and adapter (a right-angle adapter is better). | Draft |
| Link Board on 3 standoffs (M3 heat-set inserts). Holes from Bondtech's STEP. XT30 end faces the top. | Draft |
| **Bottom end:** split gland for the **25 mm (1") braided sleeve** from the bay. A tongue on the lid clamps the sleeve end, and the cables lay in from above, so no plug has to pass through a hole. | Sleeve size FINAL (the builder) |
| **Top end:** split gland for the INDX Link Cable (7 mm, estimated, to measure) and a second one for the **webcam USB cable** (5 mm, estimated) | Draft |
| Back: 2x M5 slots, 160 mm apart, for T-nuts in the 2020 | Placement waits on the builder's umbilical-anchor choice and the CAD study |
| Vents: low on the cable end and high on the top end of both sides, plus a slot grid in the lid | Draft |
| Lid fan opening (30 mm placeholder) | **Waiting on the builder:** size and position of the fan on his non-official Pi heatsink |
| Lid screws: 4x M3 into heat-set inserts in the corner bosses | Draft |

Contents of the sleeve (bay → enclosure): Pi 5V (16 AWG pair), Link Board 24V (18 AWG pair), Pi→Octopus USB, Pi→screen HDMI and touch USB. That's about 14 mm of cables in a 25 mm sleeve, so the plugs can be pulled through the expanded sleeve.

The webcam goes in the upper front-left corner of the chamber, looking back (the builder). Its USB cable leaves the box through the top gland and runs along the top-rear and then the top-left extrusion, entering the chamber at the front-left corner. Check the webcam's operating temperature, because the chamber top can reach 55–60°C.

**Skirt gland (skirt thread, 2026-11-27):** planned on the rear skirt's keystone panel at the enclosure's corner, with the gland centre about 64 mm from the corner end at mid-height. This drops one of the two keystone holes. If the corners are swapped, the keystone and inlet panels swap too. Fallbacks: the corner end of the rear centre skirt (about 130 mm from the corner), or the bottom panel at the corner. Exact coordinates come once the builder picks the corner.

**Skirt gland DONE (2026-11-27):** single keystone (OK). A 26 mm hole on the rear keystone panel, centre 64 mm from the corner end and 33.4 mm up. On the inside, a split collar (25.0 bore, 2x M3 heat-set plus a clamp half with 2x M3x12). Versions A and B are for either rear corner. STLs in `build/skirts400/keystone-gland`. Pass the cables through one at a time (the largest plug, full-size HDMI at about 21 × 12 mm, fits), then clamp the sleeve.

**CAD coordinates (2026-11-27):** sleeve gland centre at Z −90.7, outer face Y 522. Right rear corner: X 373 (inlet stays on the left). Left rear corner: X 21 (inlet moves right). Rear verticals: X −78..−58 and 462..482, Y 502..522. Sleeve length = about 90 mm (right) or 70 mm (left) sideways, plus the run up the vertical to the enclosure bottom. The enclosure height is still to come.

**DECIDED 2026-11-27 (via the skirt thread): LEFT rear corner.** Keystone panel B, gland at X 21, Z −90.7, Y 522. The sleeve runs about 70 mm sideways, then up the left rear vertical (X −78..−58). The power inlet moves to the right rear corner.
