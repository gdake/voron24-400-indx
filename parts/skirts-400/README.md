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
- build/3mf/S7_main_400-skirts_2-sides-front-x2.3mf (side a = RIGHT FRONT, side b = LEFT FRONT; LEFT REAR = gland version, RIGHT REAR = inlet version pending parts; corner left open until then)
- build/3mf/S7_main_400-skirts_3-side-fan-supports-x2.3mf (stock middle fan supports, one per side, structural skirt pieces; not on earlier plates)
Fan grills, retainers, belt guards, keystone panel + insert are already on S5 plates.

## (OBSOLETE 2026-11-27 evening: Pi box moved to the LEFT SIDE, gland moved to the left-rear side skirt; rear keeps the stock 2-jack keystone, mirrored, at the left rear) Rear keystone panel: 1 jack + 1in sleeve gland
For the braided sleeve (25 mm) from the bay to the rear Pi/Link enclosure (A4). Script gen/keystone_gland.py, STLs in keystone-gland/.
- Based on stock keystone_panel. The keystone slot nearer the corner is filled; the other keystone stays.
- 26 mm round hole, centre 64 mm from the panel's corner end, 33.4 mm up the 66.8 mm panel (stock keystone centre height).
- Split collar (bore 25.0, local Z 4..18) gripping the sleeve end. NOTE (CAD registration): stock skirts sit with local Z0 (the 4 mm plate) INSIDE and the 20 mm rims facing out, so the collar is on the OUTER side, in the skirt recess, below the outer face plane: the sleeve comes down the rear vertical into it, cables pass through the plate into the bay, clamp screws reachable from behind the printer. Corner-side half is part of the panel with 2x M3 heat-set insert pockets (dia 4.0 x 6.5, horizontal); separate clamp half (sleeve_gland_clamp_half.stl) with 2x M3 clearance + counterbore, 1 mm closing gap. Screws: 2x M3x12 SHCS (8 mm lug + 6 mm insert; M3x10 also works).
- Plugs (USB-A, HDMI, XT30) pass the 26 mm hole, so cables go through before the sleeve is clamped; no split needed in the skirt itself.
- A = stock orientation = RIGHT rear corner (stock keystone corner, gland centre printer X 373, Z -90.7); B = mirrored = LEFT rear corner (stock inlet corner, gland X 21). Per CAD thread 2026-11-27. CHOSEN: LEFT rear = panel B; inlet panel on the RIGHT rear. Print only the one for the chosen corner (plates S7_main_rear-keystone-panel_1-jack_sleeve-gland_A / _B-mirrored.3mf, each with one clamp half, printed split face down).
- The power inlet panel goes on the opposite rear corner (new design pending inlet/fuse measurements).

## 7in screen tilt mount (ZC070I-C), draft 1, 2026-11-27
One printed part in the front skirt centre slot (replaces the Mini12864 case). Script gen/screen_mount.py (args: angle from horizontal [19], glass gap under buffer [3]).
- Screen reclined 19 deg from flat (the builder chose ~20; only ~67 mm between the door buffer underside Z -58.1 and the table). Glass top edge tucks under the door buffer with 3 mm clearance (CAD check asked for more than 1.5); bottom ~2 mm above the table; front-most point about Y -161 (~9 cm past the doors). CAD fit check of draft 1: skirts 0.5 mm gap, doors/handles swing clear, bottom panel clear.
- Fixing: top tab under the front bottom extrusion, 2x M5x10 BHCS + T-nuts in its bottom slot (X 172 / 232, slot centre Y -28), like the skirts. The door buffer's 2 M3 inserts are not used by this design.
- Screen: 4x M2.5x8 screws through the 3.25 ear holes into 2.2 mm pilot holes in the standoffs (self-tapping into plastic; M2.5 gives play for the builder's measured spacing differences). Standoffs at the builder's calipered centres (long 156.60 top / 156.35 bottom, short 114.46 connector end / 113.75 other), connector end on the LEFT (cables toward the Pi side). Rotate the display in KlipperScreen/Pi config if the image comes out upside down.
- Cables: the connector edge is open; Pi micro-HDMI to screen FULL-size HDMI (~2 m, per A4; Pi is high on the rear, cables come down the sleeve into the bay) + 2 micro-USB, routed behind the screen (14 mm gap to the deck), through a deck window into the base, then through the 35x22 face-plate window into the bay.
- Print: upright as installed (bottom on bed), ABS, tree supports under the sloped deck/bars. Plate build/3mf/S7_main_7in-screen-tilt-mount_TREE-SUPPORTS.3mf. Screen dummy for CAD: screen-mount/screen_ZC070I-C_dummy.stl.
- Estimates to verify on the real screen: glass front to PCB back ~9.3 mm (from the builder's 14.70 HDMI number); 164.5 glass length +-1.

## Left-rear side skirt with 1in sleeve gland (2026-11-27, Pi/Link box on the LEFT side of the frame)
Script gen/side_gland.py, STLs in side-gland/. Replaces the plain side_skirt_a_400 at the LEFT REAR only.
- Gland centre printer Y 431, Z -90.6; hole through the plate (inside face X -58), collar in the outer recess (X -62..-76), outer face X -78.
  Window chosen with the CAD thread: clear of the rear-left Z belt drive (Y 455..526) and the rear 6020 fan/grill (Y 347..407).
- Same gland as before: 26 mm hole, split collar bore 25.0, 2x M3 heat-set pockets (fixed half toward the corner), separate clamp half, 2x M3x12. Hex vents around it filled.
- Rear skirt: stock 2-jack keystone panel goes back in, MIRRORED for the left rear (keystone_panel_stock_MIRRORED_left-rear.stl); power inlet panel at the right rear.
- Plate: build/3mf/S7_main_left-rear-side-skirt_sleeve-gland_mirrored-keystone.3mf (gland side skirt + clamp half + mirrored keystone panel). The stock keystone_panel on plate S5_main_doors_keystone is then not needed.

## Power inlet panel: PLAN (on hold for parts, Digikey today/Monday 2026-11-27..30)
Rack is flush to the wall (printer 608 deep on a 610 shelf), so a rear inlet can't take a plug. The inlet moves to the RIGHT side skirt, rear piece
(side_skirt_b_400 at the right rear), centre about printer Y 431, with the cord leaving +X (printer at the right end of the rack). A4 agreed: mains/PSUs are on the right of the bay.
Constraints: window about Y 410..452 (skirt fan <=407, right-rear Z drive >=455, X >393); C14+switch and Eaton HTB-82I-R may need to be stacked vertically;
50-60 mm of depth inside the bay for terminals + insulated quick-disconnects, clear of the Z drive/belt; HTB max panel 3.18 mm; PE straight to the PE Wago.
The rear skirt's old inlet bay (right rear) gets a blank. Exhaust port (A13) goes on the right side panel above the deck; confirm it doesn't clash.
UPDATE 2026-11-27 20:25: Voron moves to the LEFT end of the rack, with the Qidi on its right (55-135 mm gap), so a right-side inlet is doubtful. Leading option (A4 + skirts): the FRONT skirt b right end,
X ~300..390 (screen mount bars end at X 288; corner/foot + front-right Z drive beyond ~397), plug facing forward under the door buffer ledge. Fallback: left side skirt front piece (A4's last choice). Decision pending the builder's gap numbers.
DECIDED 2026-11-27 20:48 (the builder, via the wiring thread's card): inlet on the RIGHT side skirt, rear piece (~Y 431), with a RIGHT-ANGLE C13 cord (Voron-Qidi gap 65 mm).
Stay clear of the right-side exhaust hood above (sticks out ~55 mm into the gap). Design when the Digikey parts arrive and the builder calipers them.
- Right-rear corner of the rear skirt: blank panel (stock keystone_panel with both slots filled; stock right-rear handedness) side-gland/rear_corner_blank_RIGHT-rear.stl, plate build/3mf/S7_main_rear-corner-blank_right-rear.3mf.
- Inlet cord: Qidi rear plane ~Y 411, 65 mm gap; at Y ~431 lead the right-angle C13 cord DOWN or REARWARD, not straight out. Exhaust hood is far above (Z 324+), no conflict.

## 7in screen ENCLOSURE (the builder 2026-11-28: enclosure, not just a mount) - supersedes the open mount above
Two parts, same script gen/screen_mount.py (open v1 kept as gen/screen_mount_v1_open.py):
- Mount/back (screen-mount/screen_mount_7in_tilt.stl): deck now full width (u +-87) so it closes the back; tilt reduced to 16 deg so the bezel fits under the buffer.
- Front bezel (screen-mount/screen_enclosure_7in_front_bezel.stl; print file ..._PRINT-face-down.stl): 2 mm walls from the deck to a 2 mm lip over the glass border,
  display window 158 x 90 (glass 164.5 x 99.7), sits on the top/bottom bars; opening in the LEFT wall (v -47..+10) for HDMI/touch/power plugs + on/off switch.
  4 bosses press the ears onto the standoffs; the same 4 screws hold bezel + screen: M2.5x16 from the front (counterbored) into the standoff pilots.
- Fit (in-memory check): bezel vs mount 0, vs glass 0, vs PCB/ears 0. Highest point Z -60.1 (2 mm under the buffer), lowest -123.4, front-most Y -169 (~10 cm past the doors).
- Plates: build/3mf/S7_main_7in-screen-tilt-mount_TREE-SUPPORTS.3mf (upright, tree supports), build/3mf/S7_main_7in-screen-enclosure-bezel_face-down.3mf (no supports).
- Verify on the real screen: window vs the visible area (assumed centred); ear outline near the bosses.

UPDATE 2026-11-28 01:50Z: there IS ~18 mm under the skirts (LDO rubber feet; shelf Z -142.5, the builder tape 714.4 shelf->frame top). Enclosure regenerated at 22 deg
(steeper than the builder's 20 deg pick), bezel top Z -64.3 = 6 mm under the door-handle sweep (-58.3; CAD flagged 1.8 mm at 16 deg), lowest point Z -138 (4.5 mm above the shelf),
front-most Y -167.5 (shelf front edge Y -76, so the screen overhangs the shelf edge). Base face plate/gussets now reach Z -138 (below the skirt bottom, above the shelf).

## Fuse holder measured (the builder 2026-11-29)
Eaton BK/HTB-82I-R is SNAP-IN (no nut). Panel hole 14.7 mm (OK +/-0.7; body max 14.0, clips hold to ~16). Flange 15.4 OD x 1.85 thick. Depth behind flange to spade tips 40 mm; spades straight back inline. Panel wall thickness at the hole: keep within clip range (HTB max panel 3.18 per datasheet).
KYDA DE-14 inlet NOT yet received (separate package); cord info pending. Inlet panel design waits for the inlet.
Fuse cap protrudes 11.1 mm in front of the mounting surface; press-in retention tabs grip the back of the panel (the builder 2026-11-29). Recess or guard the cap so it clears the Qidi/rack side.

## Inlet options (the builder 2026-11-29): two modules arriving Thu 2026-12-03; drawings inlet_A_kyda_drawing.png, inlet_B_fused_drawing.png
Right-rear side skirt (side_skirt_b_400 at right rear) geometry: hex-lattice vent with ~3 mm solid border; usable recess between the 20 mm rims ~60 mm tall (Z) x full length;
corner end has a 22 x 22 notch in the top corner. Inlet centre ~44 mm from the corner end (printer Y ~431), same as the left gland. Fill a solid pad over the lattice (like side_gland.py).
- A: KYDA DE-14 snap-in C14 + switch, NO fuse. Front 27.3 x 41.0, body 38.3 tall, 19 deep total (3 mm flange+5 mm), cutout 27.5 x W, W=39.0 for a 1.5-2.0 panel / 39.1 for 2.0-3.0 (R2 corners).
  Marked 10A 250V (IEC). Needs a separate fuse -> Eaton HTB-82I-R (14.7 hole, 15.4 flange, cap 11.1 proud, 40 deep, snap tabs, panel <=3.18).
  Layout: A rotated 41 along Y x 27.3 in Z (lower), fuse holder above it on the same pad (46 mm total in Z); or A upright (41 in Z) with fuse beside -> pushes toward the fan (~Y 410), less preferred.
  Panel locally 2.0-2.5 mm thick at both cutouts (both are snap-in).
- B: flanged C14 + fuse drawer + switch, claimed 15A. Cutout 48.4 x 28.4 (R2), 2x dia 4.5 holes 40 mm apart on the SHORT axis centreline; flange ~54 x ~40-47 (photo, VERIFY), body ~28 deep.
  Layout: long axis vertical (48.4 in Z, 28.4 along Y); M4 screws + nuts or M4 heat-set inserts. Any panel thickness. Replaces the Eaton holder if its fuse is truly rated 15A 125V.
- Load check: bed 1 kW (8.3 A at 120 V) + LOP-600 + LRS-350 can approach ~13 A, so the inlet/switch must carry a 15 A rating at 125 V (UL/cUL marking), not only 10A 250V IEC. Check A for a UL 15A mark too.
Thursday checks for the builder: B's markings (inlet, switch, fuse drawer: UL/cUL, 15A 125V); A's UL rating; B flange outline W x H + hole positions; right-angle C13 cord head size + cord exit direction.
- the builder 2026-11-29: A's ad photos show 15A 250V moulded on the back; he confirms Thursday. If confirmed, A is fine on the 15 A circuit (with the Eaton fuse holder).
- Cord ARRIVED 2026-12-02: Monoprice P/N 7685, NEMA 5-15P to RIGHT-ANGLE C13, 14 AWG SJT, 15 A 125 V, 10 ft. Still need its C13 head size + which way the cord leaves the head (for inlet orientation; lead it down or rearward in the 65 mm Qidi gap).
