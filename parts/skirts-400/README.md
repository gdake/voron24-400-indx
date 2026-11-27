# Voron 2.4 R2 400 skirts (520 mm frame)

Made 2026-11-27 by stretching the official 350 skirt STLs one more size step, the same way the stock sizes grow
(300->350 adds 25 mm to each front/side piece and 2x25 mm to the rear centre, one hex-vent period each).
Cut points sit inside the repeating hex pattern, so ends, mounting features, fan openings and the logo are untouched.
Check: the volume each piece gains 350->400 equals the stock 300->350 gain (front 7164 vs 7165 mm3, side 7143 vs 7144,
rear 22112 vs 22145). All meshes watertight. Script: gen/stretch.py.

| Part | 350 length | 400 length | Qty |
|---|---|---|---|
| front_skirt_a_400 | 150.5 | 175.5 | 1 |
| front_skirt_b_400 | 150.5 | 175.5 | 1 |
| side_skirt_a_400_x2 | 119 | 144 | 2 |
| side_skirt_b_400_x2 | 119 | 144 | 2 |
| rear_center_skirt_400 | 182 | 232 | 1 |

Layout per face (520 frame, 468 mm of skirt like stock 418 on the 350):
- Front: front a + 117 mm centre slot (stock Mini12864 case; here the 7in screen mount / blank, TBD) + front b.
- Rear: rear centre 232 + keystone panel 118 (stock) + power inlet panel 118 (NEW design pending KYDA DE-14 + Eaton HTB-82I-R measurements).
- Each side: side a 144 + middle fan support 180 (stock side_fan_support, unchanged) + side b 144 = 468. The middle support carries both fan stacks on that side (grill, 6020, retainer) at its stock positions (FAN1 2x GDSTIME 6020 24V).

No part needs splitting for the P1S. Plates (unsliced, ABS, slice with the builder's profile; no supports, stock print orientation):
- build/3mf/S7_main_400-skirts_1-rear-center_front-a-b.3mf
- build/3mf/S7_main_400-skirts_2-sides-x4.3mf
- build/3mf/S7_main_400-skirts_3-side-fan-supports-x2.3mf (stock middle fan supports, one per side, structural skirt pieces; not on earlier plates)
Fan grills, retainers, belt guards, keystone panel + insert are already on S5 plates.

## Rear keystone panel: 1 jack + 1in sleeve gland (2026-11-27, the builder: single keystone)
For the braided sleeve (25 mm) from the bay to the rear Pi/Link enclosure (A4). Script gen/keystone_gland.py, STLs in keystone-gland/.
- Based on stock keystone_panel. The keystone slot nearer the corner is filled; the other keystone stays.
- 26 mm round hole, centre 64 mm from the panel's corner end, 33.4 mm up the 66.8 mm panel (stock keystone centre height).
- Split collar (bore 25.0, local Z 4..18) gripping the sleeve end. NOTE (CAD registration): stock skirts sit with local Z0 (the 4 mm plate) INSIDE and the 20 mm rims facing out, so the collar is on the OUTER side, in the skirt recess, below the outer face plane: the sleeve comes down the rear vertical into it, cables pass through the plate into the bay, clamp screws reachable from behind the printer. Corner-side half is part of the panel with 2x M3 heat-set insert pockets (dia 4.0 x 6.5, horizontal); separate clamp half (sleeve_gland_clamp_half.stl) with 2x M3 clearance + counterbore, 1 mm closing gap. Screws: 2x M3x12 SHCS (8 mm lug + 6 mm insert; M3x10 also works).
- Plugs (USB-A, HDMI, XT30) pass the 26 mm hole, so cables go through before the sleeve is clamped; no split needed in the skirt itself.
- A = stock orientation = RIGHT rear corner (stock keystone corner, gland centre printer X 373, Z -90.7); B = mirrored = LEFT rear corner (stock inlet corner, gland X 21). Per CAD thread 2026-11-27. CHOSEN: LEFT rear = panel B; inlet panel on the RIGHT rear. Print only the one for the chosen corner (plates S7_main_rear-keystone-panel_1-jack_sleeve-gland_A / _B-mirrored.3mf, each with one clamp half, printed split face down).
- The power inlet panel goes on the opposite rear corner (new design pending inlet/fuse measurements).
