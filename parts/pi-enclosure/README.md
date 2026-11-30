# Pi 5 + INDX Link Board enclosure (A4 draft 1, 2026-11-27)

The enclosure sits outside the chamber, high on the rear frame next to the umbilical anchor (the builder, 2026-11-27). Its long axis runs vertically along a rear 2020 extrusion.

- `pi_link_enclosure.py`: CadQuery source with all parameters at the top. Regenerate with `python3 pi_link_enclosure.py`.
- `*_base.stl/.step`, `*_lid.stl/.step`: current output. Outside size about **220 × 105 × 45 mm**.
- `preview-base.png`: preview of the base.

| Feature | Status |
|---|---|
| Pi 5 on 4 standoffs (M2.5 heat-set inserts or self-tap). USB/Ethernet end faces the bottom, with 40 mm of plug room. The micro-HDMI edge faces the open half of the box, with about 40 mm for the plug and adapter (a right-angle adapter is better). | Draft |
| Link Board on 3 standoffs (M3 heat-set inserts). Holes from Bondtech's STEP. XT30 end faces the top. | Draft |
| **Bottom end:** split gland for the **25 mm (1") braided sleeve** from the bay. A tongue on the lid clamps the sleeve end, and the cables lay in from above, so no plug has to pass through a hole. | Sleeve size FINAL (the builder) |
| **Top end:** split gland for the INDX Link Cable (7 mm, estimated, to measure) and a second one for the **webcam USB cable** (5 mm, estimated) | Draft |
| Back: 3x M5 slots on 10 mm spacer pads (the builder measured the stock Voron panel clips at 7.2 mm, so this leaves 2.8 mm under the box back; no clip may sit under a pad, so slide clips aside at Z ≈ 372..392, 507..527 on the vertical and X ≈ −10..10 on the top rear horizontal): 2 over the left rear vertical's rear slot (Z ≈ 382 and 517) and 1 over the top rear horizontal's rear slot (X ≈ 0, Z ≈ 562). All pads avoid the rear-panel corner clip (X −78..−43, Z 537..572). Nothing sticks out past the box. | Location chosen by the builder 2026-11-27 (top-left rear corner joint). Spacer height to check against the real back panel and clips |
| Vents: low on the cable end and high on the top end of both sides, plus a slot grid in the lid | Draft |
| Lid fan opening: 24 mm hole over the builder's 30 mm fan (21 mm intake). Centre 44 mm from the Pi edge opposite USB/Ethernet and 22.7 mm from the GPIO edge. Heatsink top 14.57 mm above the PCB, leaving about 15–19 mm of headroom to the lid (40 mm inside height, 5 mm standoffs). | the builder's measurements, 2026-11-27 |
| Lid screws: 4x M3 into heat-set inserts in the corner bosses | Draft |

Contents of the sleeve (bay → enclosure): Pi 5V (16 AWG pair), Link Board 24V (18 AWG pair), Pi→Octopus USB, Pi→screen HDMI and touch USB. That's about 14 mm of cables in a 25 mm sleeve, so the plugs can be pulled through the expanded sleeve.

The webcam goes in the upper front-left corner of the chamber, looking back (the builder). Its USB cable leaves the box through the top gland and runs along the top-rear and then the top-left extrusion, entering the chamber at the front-left corner. Check the webcam's operating temperature, because the chamber top can reach 55–60°C.

**Skirt gland (skirt thread, 2026-11-27):** planned on the rear skirt's keystone panel at the enclosure's corner, with the gland centre about 64 mm from the corner end at mid-height. This drops one of the two keystone holes. If the corners are swapped, the keystone and inlet panels swap too. Fallbacks: the corner end of the rear centre skirt (about 130 mm from the corner), or the bottom panel at the corner. Exact coordinates come once the builder picks the corner.

**Skirt gland DONE (2026-11-27):** single keystone (the builder OK). A 26 mm hole on the rear keystone panel, centre 64 mm from the corner end and 33.4 mm up. On the inside, a split collar (25.0 bore, 2x M3 heat-set plus a clamp half with 2x M3x12). Versions A and B are for either rear corner. STLs in `build/skirts400/keystone-gland`. Pass the cables through one at a time (the largest plug, full-size HDMI at about 21 × 12 mm, fits), then clamp the sleeve.

**CAD coordinates (2026-11-27):** sleeve gland centre at Z −90.7, outer face Y 522. Right rear corner: X 373 (inlet stays on the left). Left rear corner: X 21 (inlet moves right). Rear verticals: X −78..−58 and 462..482, Y 502..522. Sleeve length = about 90 mm (right) or 70 mm (left) sideways, plus the run up the vertical to the enclosure bottom. The enclosure height is still to come.

**DECIDED 2026-11-27 (the builder, via the skirt thread): LEFT rear corner.** Keystone panel B, gland at X 21, Z −90.7, Y 522. The sleeve runs about 70 mm sideways, then up the left rear vertical (X −78..−58). The power inlet moves to the right rear corner.

**Mount location (the builder, 2026-11-27): top-left rear corner, at the joint of the left rear vertical and the top rear horizontal.** The box hangs on the rear face of the vertical, long axis vertical, top near the top rear extrusion, and its width runs inboard over the back panel (the M5 slots sit over the 20 mm vertical, 10 mm in from the box's outer side). The 6 mm pads clear the back panel and its clips. The top tab's M5 goes into the rear slot of the top rear horizontal, so the box is held on two extrusions. Estimated sleeve length: about 70 mm sideways plus about 440 mm up the vertical, so cut about 0.6 m and trim on fit (superseded: see CAD check, 0.75 m). Verticals confirmed 630 mm (the builder). The CAD thread is checking clearance with the CPAP hood, the exhaust port and the wall behind the printer.

**CAD check (CAD hub, 2026-11-27):** box spans X −78..27, Y 532..577, Z 352..572 (top flush with the frame top, nothing above it). Stock CPAP/exhaust housing (X 169..235) is more than 140 mm away. Depth 55.4 mm against the builder's 114–127 mm. Sleeve routed about 0.58 m, so **buy/cut 0.75 m**. Pi → head about 1.1 m total, well under 2.0 m. Pads moved off the corner clip (draft 3). The M5 head for the top pad sits beside the Link Board, so it's reachable with the board fitted.

## SUPERSEDED rear mount → LEFT SIDE mount (the builder, 2026-11-27, draft 4)

The printer is about 608 mm deep on a 610 mm shelf, so nothing can go behind it. the builder chose the **left side, near the rear**. The rear-mount notes above are kept for history.

- The box hangs on the **left outer face (X −78) of the left rear vertical**. Long axis vertical, top flush with the frame top (Z ≈ 572), bottom at Z ≈ 352. Its width runs **forward** from the rear corner over the side panel: Y ≈ 417..522.
- Pads (10 mm, clear of the 7.2 mm panel clips): 2x M5 into the vertical's side slot at Z ≈ 382 and ≈ 517, plus 1x M5 into the top left horizontal's side slot at Y ≈ 444, Z ≈ 562. Keep panel clips off those spots and off the top-rear corner.
- **Side clearance needed: about 55 mm** (X −78 to about −133), plus a few mm for hands and the lid. Waiting on the builder's measurement.
- Sleeve: the gland should move from rear keystone panel B to the **left side skirt, under the box (Y ≈ 470)**, so the sleeve runs straight up the vertical's side face. About 0.5 m routed, so buy 0.65 m. Asked the skirts thread.
- Top glands: the Link Cable goes over the top to the umbilical anchor, and the webcam USB runs forward along the top left extrusion to the front-left corner (shorter than before). Pi → head stays well under 2.0 m (about 1.1–1.2 m, CAD to confirm).
- The 6020 skirt fans sit at mid-side (Y 77..257, below the frame), well away from the box.

### Draft 5 (2026-11-27, after the CAD check)
- **No cables leave the top.** The rack leaves only about 1.7 mm above the frame top. The Link Cable and webcam USB leave through the **back** of the box instead, via a 30 mm OD tube that lands on the side panel over a **22 mm hole at printer Y ≈ 490, Z ≈ 488**. Inside the chamber they run up and along the top to the umbilical anchor (left of centre) and the front-left webcam. CAD path Pi → head is about 1.3 m (limit 2.0 m). The XT30 and USB-A plugs pass through the 22 mm hole.
- **Side panel cut-outs (left side ACM):** 3x M5 clearance holes (6 mm) under the pads at (Y 512, Z 382), (Y 512, Z 517) and (Y 444, Z 562), plus the 22 mm pass-through at (Y 490, Z 488). The pads clamp over the panel into T-nuts in the extrusion. Needs the builder's OK before the panels are cut.
- **Sleeve gland:** the left side skirt at **Y ≈ 431** (the open window is Y ~410..452: the rear-left Z drive housing is at Y 455..526, and the skirt fan and grill at Y 347..407). The sleeve rises about 40 mm rearward to the box's bottom gland at Y ≈ 470. Panel B on the rear isn't used, because nothing can stick out behind the frame.
- Side panel clips: the top-rear corner clip (Y 487..522, Z 537..572) sits under the box with 2.8 mm to spare. The rear-vertical midspan clip (Z 240..275) is below the box. No door conflict.
- **Gland FINAL (skirts thread):** left rear side skirt, centre Y 431, Z −90.6, collar in the outer recess (X −62..−76). Files: `build/skirts400/side-gland/`, plate `build/3mf/S7_main_left-rear-side-skirt_sleeve-gland_mirrored-keystone.3mf`. The rear skirt goes back to the stock 2-jack keystone (mirrored). Sleeve routed: about 30 mm out plus 443 mm up plus about 40 mm rearward, so about 0.5 m. **Cut 0.65 m.**

### Draft 6 (2026-11-27): cable entry moved to the BACK panel
The CAD check found that the gantry sweeps the whole side band (X −78..−58) from Z about −22 to 540, and the rear-left AWD drive sits at X −78..38, Y 467..521. So a side-panel entry would be hit. The 22 mm side-panel hole and the back tube are **removed**.
- The Link Cable and webcam USB lay into a 9 mm slot in the box's **rear long wall** (flush with the vertical's rear face, Y 522) at Z ≈ 507, next to the panel.
- They wrap around the left rear vertical **below Z 530** (under the corner clip), lie flat on the back panel inside the 10 mm clip depth (each cable ≤ 9 mm), and enter the chamber through a **back-panel hole at about X 50..70, Z 480..530**, inboard of the rear-left drive and behind the head's rear limit.
- Pi → head about 1.4 m (CAD), limit 2.0 m.
- Side panel now only needs the 3x 6 mm M5 holes.
- Link Cable OD (estimated 7 mm) and webcam cable OD still to be measured: they must lie flat under 9 mm.
- CAD placed draft 6 (stage4_inputs.zip). Back-panel hole clear of the AWD drive (ends X 38), the head, the clips and the CPAP. **On the back panel, run the Link Cable and webcam USB side by side, not stacked: the ACM face (~Y 525) to the clip tops (~532) gives about 7 mm.** A Link Cable over 7 mm would stand proud of the clips.

### Draft 7 (2026-11-27): rack end upright
The Voron sits at the LEFT end of the rack, with about 63 mm from its left side to the end upright (X ≈ −141). The upright has a 13 mm lip at the back corner, so the box body must sit at least about 25 mm forward of the wall. **The box moved 15 mm forward:** body Y ≈ 402..507, Z 352..572, out to X ≈ −133.4 (about 7.6 mm from the upright).
- The two vertical pads are now **ears** that stick out 15 mm past the rear wall to reach the vertical's slot at Y 512, with a gusset up to X ≈ −110 (inboard of the lip). The M5 head pocket opens from outside, so mount the box before the printer goes onto the shelf.
- The top-horizontal pad is now at Y ≈ 429, Z ≈ 562.
- The cable exit slot in the rear wall is now at Z ≈ 492, clear of the upper ear.
- Side panel M5 holes: (Y 512, Z 382), (Y 512, Z 517), (Y 429, Z 562).
- Box bottom gland at Y ≈ 455. The sleeve rises about 24 mm rearward from the skirt gland (Y 431), so the sleeve length stays 0.65 m.

### Webcam (CAD hub, 2026-11-27)
The upper front-left spot can't work, because the head and the front-left AWD drive sweep the whole front band up to Z ≈ 540. The camera placeholder now sits at the **rear, looking forward**: printer X 250..345, Y 474..499, Z 515..545, clipped to the front face of the top rear extrusion. Its USB runs left under the top rear extrusion and out through the **same back-panel hole as the Link Cable**, around the corner and into the box's rear slot. That's about 0.55 m, so a 1 m cable is plenty. **Back-panel hole: a slot of about 25 × 12 mm, so the Link Cable (~7) and USB (~4–5) pass side by side.** On the back panel they lie side by side, not stacked. In the box's 9 mm rear slot they sit one above the other, which is fine because that slot runs out from the panel.

### Draft 8 (2026-11-27): pads sit on the panel face
The CAD model's side panel is 3 mm foam tape plus 3 mm panel, so its face is at X −84, and draft 7's 10 mm pads cut through it. The pads now sit **on the panel face**: pad height = BOX_OFF (10 mm, frame face to box floor) − PANEL_STACK (6 mm) = **4 mm**. The box floor stays 10 mm off the frame (2.8 mm over the 7.2 mm clips), and the lid stays at X ≈ −133.4 (about 7.6 mm to the upright). **If the builder's real panel + tape stack differs, change PANEL_STACK and regenerate.** M5 bolts: pad 4 + panel stack 6 + T-nut engagement, so M5×16 (check).

### Draft 9 (2026-11-27): real panel stack
the builder measured the gap under the clip lip at 4.1–4.2 mm. He'll use 3 mm panels plus 1.5 mm foam tape, lightly compressed, so **PANEL_STACK = 4.2 and the pads are 5.8 mm**. The box floor stays 10 mm off the frame (2.8 mm over the 7.2 mm clips), with the pad faces at X −82.2 and the lid at X ≈ −133.4. M5 bolts: pad 5.8 + panel 4.2 + T-nut, so **M5×16 button or socket head**.
- the builder 2026-11-27: OK to drill the side panel. **The box is the drill guide:** hold it with its top flush with the frame top, mark the centre of each pad slot, then drill 6 mm (the slots give about ±3 mm of slack). Link Cable OD measured at 6.15–6.3 mm, so it lies flat within the clip depth. Back-panel hole: waiting on the XT30 plug's largest dimensions; a printed corner template and grommet will follow.
- **Back-panel pass-through (the builder: 10 × 10 mm):** `back-panel-pass/` holds the drill template and split grommet. Link Cable only (board end first); the webcam needs its own solution once the camera is chosen.
- **Draft 10:** 1.5 mm relief pocket in the box back over the side panel's top-rear corner clip and its M3 screw head (Fusion found contact). The lid hasn't changed since draft 7.

### Draft 11 (2026-11-28): side-panel cable hole replaces the back-panel pass
the builder says the Link Cable is too stiff for the wrap around the rear corner post (bend limits: static ≥ ~30 mm radius, moving ≥ 40 mm). The **back-panel pass (`back-panel-pass/`) is dropped**, and the back panel is now solid.
- The Link Cable and webcam USB leave the box **back** through a 16 mm hole with a 22 mm collar down to the panel face, over a **16 mm side-panel hole at printer Y ≈ 427, Z ≈ 532**. The CAD check found it clear of the rear-left Z belt and idler (an earlier spot at Y 476 hit them), and above the gantry as long as position_max stays at 380 (A7 already says "do not raise").
- Inside the chamber: along the panel to Y ≈ 447, east under the top-left 2020 to X ≈ −29, an R30 turn into the rear band, then east at Y ≈ 486, Z ≈ 552 to the umbilical anchor (CAD v24): turn forward just left of the printed CPAP elbow with R30+, starting about X 109, and zip-tie the cable on the elbow's left-half tab (X 131.5..143.4, Y 460.5..469.5, top Z 550) as the strain relief; then forward with the hose in the umbilical. Link used ~1.16 m. All static bends are R30 or more.
- Link Cable used: about 1.14 m with a 0.70 m umbilical. Coil the spare (~0.6 m) at 40 mm radius or more.
- Webcam (now at the front upper left): its USB goes through the same hole, then forward along the left top band at X ≈ −75, Z 532–550, about 0.55 m. Use a 0.75 m or longer cable.
- The old rear-wall slot is removed.

## Draft 12 (2026-11-30): flat floor for printing

Draft 11 printed standing on its 5.8 mm back pads, so the 220x105 floor printed on supports and warped badly in ABS. Draft 12 (`FLAT_FLOOR = True`) removes everything below the floor, so the base prints **floor-down, flat on the bed** with no supports (the ears rest on the bed too).

- The pads become separate printed parts: `pi_link_spacers.stl` holds 2 ear spacers (20x20x5.8, slot along the length), 1 top spacer (slot across) and 1 pass ring (OD 22, ID 16, 5.8 tall). Print in ABS/ASA, flat.
- Ear spacers and the top spacer are held by their bolts. Glue the pass ring to the floor around the 16 mm hole (ABS cement or CA).
- Bolts: ears now clamp 4 mm of box + 5.8 spacer + 4.2 panel = 14 mm, so use **2x M5x20** there (6 mm into the T-nut). The top bolt is unchanged at **M5x16** (3 mm floor + 5.8 + 4.2).
- The 1.5 mm clip relief on the floor's outer face prints as a short bridge (about 23 mm). Use a brim on this part, enclosure closed, and the usual ABS bed soak.
- Lid unchanged.
