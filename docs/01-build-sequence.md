# Voron 2.4 400 INDX: physical build sequence

Starting point from the Progress tab of Voron sourcing.xlsx (read 2026-11-27). Page numbers are the Voron 2.4 R2 manual (build-docs/01-Voron-2.4R2/Manual) unless marked LDO (build-docs/04-LDO-CNC-AWD/Voron-V2.4r2/assembly_manual.pdf) or CL (ChaoticLab CNC guides in build-docs/03-Fysetc-CNC-kit-v2.0/ChaoticLab-...).

## Stage 1: finish the leftovers before the gantry

STATUS 2026-11-29: Stage 1 DONE except marking the hot heater lead black (magnet, Z motors + pulleys, ground-to-plate meter check all done). Earlier: Z top tensioners, thermal fuse and bed ground DONE (the builder). As installed (the builder 2026-11-28, viewed from the BACK of the bed edge): ground lug in the far RIGHT hole, thermal fuse in the hole nearest the centre on that same side, third hole empty. Seen from the front, that is the left side of the bed. Still to do (the builder 03:57Z): mark the HOT bed heater lead (the one through the thermal fuse, goes to SSR LOAD 2 on a ring lug) black with tape or heat shrink at both ends, since both Keenovo leads are white; the other white lead goes to Wago N with a ferrule; tighten Z motor mount screws (one motor had shifted), install bed magnet sheet (p54), Z chain prep (JFLO ends, build/zchain); also check ground-wire-to-plate continuity. Printer stands on feet under the Z motors, not on the skirts.

| Voron page | Task | Note |
|---|---|---|
| 28-30 | Deck: coroplast cut, feet, DIN rails | Coroplast already cut |
| 38, 41-47 | Z motor pulleys, Z drives to frame, feet | Fysetc CNC Z drives use the CL "Z Drive Kit" guide, not the printed-part pages |
| 49 | Z idler top tensioners | CL "Tool-free Tensioner for Z-Axis" |
| 54 | Bed magnet sheet | |
| 56 | Thermal fuse on the bed: 150C installed (the builder confirmed 2026-11-28) | Plate edge (wire-exit side) has 3 tapped M3 holes (the builder 2026-11-27; centres approx: two holes 81.35 mm from one end and 70.85 mm apart, third 90.75 mm from the other end). Fuse: M3 screw + washer clamping it flat against the plate in the hole nearest the heater leads (shorter screw if it bottoms) |
| 57 | Bed ground (ring terminal) | Another of the 3 edge holes, M3x6 BHCS, 18 AWG or larger PE; third hole spare (cable clip/strain relief) |
| 84 | Z cable chain prep | JFLO 15x15 with printed ends in build/zchain |

## Stage 2: build the AWD drive frames on the bench (LDO pages 11-59) - DONE per the builder's photos 2026-11-27 (rear frames already on the rear extrusion)

1. Tensioner slides (LDO 11-14).
2. Rear B frame (LDO 15-24): pulley hub about 16.35 mm from the lower plate.
3. Rear A frame (LDO 25-34): pulley flange about 19.65 mm from the lower plate.
4. Front B and A frames (LDO 35-59): leave front pulleys loose until belts are tensioned.

## Stage 2b: dock rail bracket dry fit (do now, on the bench, before the front frames go on the Y extrusions)

From the A3 dock-layout thread (full text: build/A3/assembly-steps-for-build-thread.md). A check, not an install. Report results here; they go to A3.
1. Anchor screws (confirmed by A3 from the builder's photo): looking at a front frame from the top, with the bed side on the right and the front of the printer at the bottom, they are the bottom-right corner screw and the mid-right screw. Both are M3x32 FHCS into the motor and get swapped for M3x35 FHCS through the bracket countersinks (the builder has M3x35 FHCS; snug only, plastic countersink). The upper-right corner screw is not used. Check: back one out and confirm the motor hole has at least 4 mm of spare thread below the current screw tip.
2. With a belt looped around those inner idlers, measure the free space inboard of the plate edge at beam height. The bracket leg needs about 9 mm.
3. Confirm the front-right frame mirrors the front-left. DONE (the builder 2026-11-27; screw/hole depth also measured OK). Only item 2 open; it can wait until the belts are on.
DO NOT PRINT the old S6_main_front-dock-rail-end-brackets_L-R.3mf (any version): it is replaced by S6_main_front-dock-rail-end-brackets-buffer27_L-R.3mf (in Voron400-3mf and build/3mf). Print S6_main_front-dock-rail-end-brackets-buffer27_L-R_M3x35-FHCS (the builder's version; the _M3x40-SHCS-alt file is only for builders without 35 mm FHCS, and the no-suffix buffer27 file is obsolete, delete it from Voron400-3mf). Print only after the Stage 5b measurement confirms a 27 mm buffer.

## Stage 2c: load frame nuts NOW (panels + later steps), while joints can be opened (updated 2026-12-01)

Sources: panels build/panels/structural/README.md ("Slide-in nut loading"); everything else build/cad-model/notes/frame-tnut-loading.md (CAD v55 scan). Slide-in nuts can't pass each other: load each face in the order given. Positions are approximate; order matters. "From left" = from the left frame inner face; "from front" = from the front frame inner face. Verticals load from the top (caps off): first nut in ends up lowest.
VERTICALS
- Rear-left: LEFT face 11 M3 (panel) + 2 M5 (Pi box ears ~190 and ~55 mm below the frame top; keep panel nuts off those spots). BACK face 11 M3.
- Rear-right: RIGHT face 11 M3, BACK face 11 M3.
- Front-left / front-right: outer SIDE face 11 M3 each. (Front faces = door buffer, hammerheads later.)
TOP
- Top-left: LEFT face 8 M3 + 1 M5 (Pi box top bolt, ~447 from front; order front to back). TOP face 8 M3.
- Top-right: RIGHT face 8 M3, TOP face 8 M3.
- Top-rear: BACK face 8 M3, TOP face 8 M3, BOTTOM face 3 M5 (CPAP riser elbow, ~208 and ~222 from left, +1 spare).
- Top-front: TOP face 8 M3.
BOTTOM
- Bottom-left / bottom-right, each: outer SIDE face 8 M3; TOP face 5 M5 (bed-raise brackets ~68/111 and ~408/448 from front, +1 spare); BOTTOM face M3, M5, M3 front to back (skirts + fan support).
- Bottom-rear: BACK face 8 M3. TOP face, left to right: M3 (belt cover, if not fitted), 2 M5 (CPAP riser base ~215 from left, +spare), M3 (belt cover). INNER face, left to right: 1 M5 earth lug (~60-120), 2 M5 CPAP cradle (~141/171), 2 M5 Z-chain offcut (~353/378). BOTTOM face 6 M3 (skirts).
- Bottom-front: BOTTOM face, left to right: M3, M3, M5, M5 (screen mount ~230/290 from left), M3, M3. TOP face 2 M3 at the ends (belt covers, if not fitted).
Plus 1-2 spare M3 in every face you open. Later with roll-ins/hammerheads: door buffer (24 M3 front faces), deck edge clips, webcam, Link clips, thermistors. Bed-support nuts get loaded when the supports come out for the bed raise.
Totals now: about 146 M3 for panels + 18 M3 and 27 M5 for other parts (plus spares). LABEL each extrusion with its counts (tape). Report any slot that already holds something.

## Stage 3: Y axis and XY joints (LDO CNC AWD kit; updated 2026-12-01)

Status (the builder 2026-12-02): 390 rear E fitted, gantry width fixed. (2026-12-01): all four AWD drive frames built; rear frames on the rear (E, 390) extrusion. Fysetc A/B drives and front idlers are spares, not used.
REAR E MUST BE 390 (LDO rule: size minus 10). the builder's had a 410 fitted (gantry measured 580, won't fit between the uprights); 2026-12-02 he cuts a 390 from spare 2020 (square, deburred, ends tapped M5 if the 410's ends were). Check after: 560 +-1 mm across the outer edges of the belt-clamp tabs, ~328 mm of bar visible between the rear plates. Neither the 410 nor the builder's 380 is used anywhere else in the plan. Z rails sit on the uprights' FRONT/BACK faces (front rails face back, rear face front).
Y parts: 2x 500 mm C extrusions, 2x MGN9 450 rails, mounted on the BOTTOM face (decided). Ref page renders: build/buildalong/ref/ldo-p-66..75.png.
1. LDO p66: drop M3 T-nuts into the rail slot of each C extrusion, one per rail screw you'll use (every other rail hole is fine: about 11 per 450 rail).
2. LDO p67: MGN9 450 rail on each, M3x8 SHCS, starting from the end holes. Rail 25 mm from each end (500 - 450 = centred lengthwise) and centred across the extrusion (MGN9 guide). Don't let the carriage slide off.
3. LDO p68-69: at EACH end of each C extrusion, one M5 + one M3 T-nut (M5 nearest the end) on the face OPPOSITE the rail (p68) AND in the rail slot outboard of the rail end (p69): 4 pairs per extrusion, 8 total.
4. LDO p70-73: front A frame on the LEFT extrusion's front end, front B on the RIGHT: belt clamp A/B on top of the tab, then 1x M5x16 FHCS + 1x M3x16 FHCS down through the clamp's countersinks and the plain tab holes into the T-nuts (the tab itself is NOT countersunk). Tab face flush with the extrusion end (slide the rail back if needed). Belt passthrough ("surprised mouth") on the OUTER side. Snug only: these come out again for the Z belts. Front motor-shaft pulleys stay loose.
5. LDO p74-75: slide each Y assembly into its rear drive frame; same as the front: belt clamp on the tab, 1x M5x16 + 1x M3x16 FHCS per frame through the clamp (LDO's 'x2' counts both rear frames); rear tab face flush with the extrusion end, passthrough outside. Check the Y carriages run the full length smoothly. Send a photo of both sides.
6. XY joints (Fysetc CNC = ChaoticLab V2.0; SKIP the CL "Cable Drag Chain Bridge": not in the builder's kit and replaced by the custom alu bridge plate F1 on the LEFT joint, see cpap chain route B; once the left joint is built send CAD: top photo, side photo, upper plate thickness, spare tapped holes): bolt the CNC XY joints to the Y rail carriages per the ChaoticLab XY Joint Kit build guide (build-docs/03-Fysetc-CNC-kit-v2.0/ChaoticLab-V2.4-CNC-Parts-Kit-V2.0-build-guides/VORON 2.4 CNC XY Joint Kit). LDO p76 then sends you to the Voron manual gantry section.
6a. XY idlers (2026-12-03): POWGE 20T 8.9 mm idlers bind when the joint is tight (clamp touches idler body). Shim with 5x7 shims (0.1-0.3, kit arriving Mon 12-07; temp punched 0.005in steel OK): one under first, add one on top only if needed; must coast freely when fully tight. Fit BEFORE belting.
6b. Gantry flatness: check on 4 equal blocks under the Y extrusions (motors hanging free), not on the motors; check the hand-cut 390 end is square. Loosen joint-to-carriage + beam-to-joint screws, press corners down, X pushed to rear, tighten criss-cross; ~1 mm is enough. Final: after first QGL loosen the 8 joint screws, push X rear, retighten (CL guide p06).
7. Voron 101-106: X beam = the 480 extrusion with the MGN12H 450 rail; join it to the XY joints.

## Stage 4: gantry into the frame (Voron 108-122)

Z joints (CL Z Joint guide), gantry install, Z belts, squaring.
Steps (CL Z Joint guide pages 1-4, ref/cl-zjoint-p4,p5,p7.png): (1) PB5 bearing in each lower block, 3x M3x6 BHCS; block to Z carriage 4x M3x6 SHCS. (2) Gantry upside down: upper block + M5x40 hex bolt at each corner, 1x M5x14 BHCS + 1x M3x14 SHCS into the LDO p69 rail-slot T-nut pair past the rail end; loose for the belt end. Z JOINT FIX (the builder agreed 2026-12-03 in the Z-joint thread; gantry sits ~6.85 mm lower, the AWD motors become the hard stop). Before step (2):
  Z1. Drill/tap the 4 LDO 5.25 mm Z belt clips for M5: bolt the red ChaoticLab clip on as a template through the mount holes, same orientation; pilot 3.0 mm through it; separate; open to 4.2 mm; tap M5 with the tap guided through the red clip; deburr.
  Z2. Replace each 4.5 mm spacer with 2x 0.5 mm 5x7 DIN 988 shims (kit due Mon 12-07; 1.1 mm washers OK for a mockup).
  Z3. Check the M5x40 tip doesn't stick out above the clip top and clears below the thumb nut.
  Z4. After the hang: at the lowest position, measure rail-bottom-to-bed at each corner and the gantry-to-motor gap; report to the Z-joint thread (sets position_min in printer.cfg).
(3) Zip-tie hang, tilt in rear first (Voron p114). (4) M5x40 through lower joint, spacer, conical spring (small end to nut), thumb nut, snug. Gantry flatness is set in the frame (the builder 2026-12-03), redo after first QGL.

**ON HOLD 2026-11-29: the builder's bed extrusions run LEFT-RIGHT (kept; rear 82 mm, front 79.5/80 mm from frame inner faces, tops flush). CAD is re-placing the Z chain lower end, deck holes, bed fans and DIN T-nuts. Do NOT drill the D25 or the 20 mm bed-lead hole, and don't fit the chain lower end, until the new positions come in. **
Z chain (CAD thread, full placement build/zchain/placement.md; JFLO 15x15; the builder's snap + flex checks DONE 2026-11-28):
- Runs like stock: up from a fixed lower end at the rear, an upside-down U above the gantry, back down to an end on the gantry; both legs in the ~33 mm band between the X beam and the rear gantry extrusion.
- DO NOT fit the stock z_chain_bottom_anchor, z_chain_guide, chain_retainer_bracket or the LDO z_chain_upper_mount (10x15 parts, in this chain's path).
- NOW: lower end = v2 FEMALE end on TOP of the RIGHT bed-support extrusion at its rear end (printer X 267..287), 2x M5x10 + drop-in T-nuts at about 8.5 and 28.5 mm in front of the rear frame extrusion, snug only. Chain body just right of the extrusion, pointing up.
- NOW: AWD motor-cable deck hole, 25 mm, centred 156 mm from the RIGHT inside frame face and 13 mm forward of the REAR frame inner face (84 mm right of the bed-lead hole). Grommet.
- AFTER the gantry is in: set the lower end front-back (~3 mm clear of the rear gantry extrusion), then fit the new printed fixed-leg guide (centred over the fixed leg) and the new gantry-side end, both on TOP of the rear gantry extrusion with 2x M5x10 + T-nuts each. The upper end is centred 53 mm LEFT of the fixed leg (fixed leg at 165 mm from the right inside frame face, so the upper end at ~218 mm), tab's extra 8 mm pointing left away from the guide; final spot is where both legs hang plumb (it slides). Right side is blocked by the AWD rear drive. Pass the chain through the guide. the builder's printed v2 male end becomes a spare. the builder already printed the gantry end + guide (pre-trim version; CAD later trimmed the guide's front edge 0.75 mm for X beam clearance). CHECK: move the gantry through full Z and confirm the guide doesn't rub the X beam; reprint the updated plate only if it does.
- Length ~610 mm pin to pin (usable 575-625; bend R 26.5 from the builder's 73 mm U). Pitch 19.8 mm (the builder: 198 mm per 10 links pin to pin) => 31 links (~614 mm), CAD-confirmed: ~21 mm straight above the upper end and loop ~14 mm under the top panel at max Z. 30 also OK, 29 minimum, NEVER 32 (loop within ~4 mm of the top panel). Trim by unsnapping links. Check with the gantry at max Z: at least one straight link above the upper end, and the loop top at least 8 mm under the top panel (expect ~16 mm).
- Cables: the 4 AWD motor cables only, run along the top of the rear gantry extrusion into the chain end, tied in its two zip-tie slots; nothing hangs in front of that extrusion near the chain. LABEL both ends (M1-M8).

**BED HEIGHT CHECK (added 2026-11-29, do at end of Stage 4 with gantry + one INDX tool on):** CAD estimate says the nozzle bottoms out ~9-10 mm ABOVE the PEI because the builder's bed extrusions sit in the frame plane. Hand-lower the gantry until the Z carriages stop, measure nozzle tip to PEI at all 4 corners, then raise the bed by (largest gap + 5 mm) by raising the bed extrusions on brackets (CAD part; bed screws are under the magnet, do NOT cut it). The deck then gets trimmed to fit inside the 520x520 opening and rides up with the crossmembers, with edge clips in the rail slots. Deck cut plan READY: build/cad-model/deck/README.md + deck_trimmed_519_v1.png (519x519, Z-belt corner notches, CPAP D28, support M5 holes, edge clips; bed-lead D20 and Z-chain D25 provisional). DXF in OneDrive Downloads\voron-cad\deck\. Don't change the bed before this measurement. No mechanical Z endstop (Z homes on the INDX load cell).

**DECK = PRINTED HYBRID option C rev 2 (the builder 2026-12-05, SUPERSEDES the coroplast front/rear pieces of v3 below; full steps build/cad-model/deck/printed-C/README.md):**
  C1. Front and rear deck pieces are PRINTED: 2 tiles each, joined with butterfly keys, acetone-welded face down on a flat table. Don't cut them from coroplast.
  C2. The only coroplast cut: the middle's centre, 359 x 317.25 mm, flutes front to back, holes per the README (DXF in the same folder).
  C3. Move the SSR and RS-25 DIN rails 10 mm further LEFT than the bay layout, so their right ends clear the right strip's seam.
  C4. Acetone-weld 3 seam joiners under the inner edge of each printed side strip (SL, SR).
  C5. Fit the middle from below: coroplast centre first, then SL and SR, their joiners sliding under its edges. Remove in reverse.
  C4a. UPDATE 2026-12-07: SL/SR printed on edge warped on the P1S (one failed). Plan now: cut coroplast SL/SR stand-ins (same outline; DXF from CAD pending), reprint SL/SR flat on the Voron later. the builder test-fitted a printed strip: it DROPS IN FROM THE TOP and seats on the ledge clips. Tip the inner edge in first so the joiners end up under the centre. SR holes = mains Wago DIN rail; SL holes = asked CAD.
  C4b. COROPLAST STRIPS (CAD 2026-12-07, build/cad-model/deck/printed-C/coroplast-strips/: README, deck_coroplast_SL.dxf, deck_coroplast_SR.dxf, png):
     - Cut SL and SR: each 79.5 x 317.25 in 4.3 coroplast, flutes front to back. SL has no holes. SR: 2x 4.5 mm holes, 27.0 from the frame-side edge (52.5 from the under-bed edge), at 235.75 and 265.75 from the front end. Mains Wago rail under SR: M4 screws from the top WITH fender washers (coroplast crushes).
     - Joiners MOVE to the coroplast CENTRE (no acetone weld): each 12 mm under the centre's side edge, 8 mm sticking out; 1x M3x10 BHCS from the top, 6 mm in from the edge, M3 nut under, plus a strip of VHB so it can't spin. Centres from the centre piece's front edge: LEFT edge 29.75 / 159.75 / 289.75; RIGHT edge 29.75 / 209.75 / 299.75 (keep 299.75: SR's inner rear corner rests on it). Before drilling, check no wire channel hangs right under a joiner; slide it along the edge if so.
     - Strips drop in from the TOP: inner edge onto the joiners, outer edge onto the side-rail clips, ends onto the support clips.
     - Later swap to printed SR: remove the 2 rail screws, lift out, drop the new one in, refit screws. No rewiring.
     - Bowed printed SL: optional rescue = clamp flat between two boards, ~85 C for 15 min, cool under the clamp. Coroplast is the safe default.
  C4c. CAD model check 2026-12-09 (Fusion v58):
     - Clip move: the right-rail clip on the REAR deck piece goes at 473 mm from the frame's inner FRONT face (not 460; 460 hits the inlet fuse holder). Other 30 clips unchanged. Plan build/cad-model/deck/deck_3piece_v3.png.
     - Wire channels: each under-deck channel screws to ONE deck part only, so the side strips still lift out from the top. LV-left channel: under SL (decided 2026-12-09, see C4d). Mains front channel: CUT IN TWO at the right seam, one piece on the centre and one on SR, wires running through both.
  C4d. BAY LEFT WIRING ROUTE (the builder picked 2026-12-09, Fusion v60; also in printed-C/README.md):
     - LV channel (Ch 1, 26 x 23 slotted duct) hangs under the LEFT strip SL, 53..79 mm from the left frame inner face, running 102..411 mm back along the deck. Fix it to SL ONLY, so SL still lifts out from the top with the duct on it.
     - Loose 54V motor bundle + SLEEVE A/B risers: just outboard of the duct, 33..51 mm from the left inner face (2 mm gap to the duct). Under the front and rear bed supports they dip to 2..22 mm below the support bottom.
     - One Z lead (slot to motor lane) stays where it was and joins the bundle near the front: moving it would hit deck clip 01 and the Z motor mount.
     - Tight spots (model): 2.0 mm to the duct, the supports and deck clips 10/19; 6.5 mm to the front NEMA17s. Dress the bundle tight. No deck holes change; risers end just under the deck.
     - LABEL every wire at BOTH ends as it goes in (motor leads M1-M8, sleeve leads per the A4 plan).
  C6. Same 31 ledge clips and foil tape as v3 (D2-D5 still apply). At fit-up check whether SR's rear end sags (no rear-support clip there); add a clip if it does.
**DECK v3 (the builder picked the 3-piece deck 2026-12-04; CAD build/cad-model/deck/README.md, deck_3piece_v3.dxf/png):** three 4.3 mm coroplast pieces between the frame rails and the low bed supports, tops flush with the rail tops, flutes front to back. Held by 31 printed ledge clips (27 normal + 4 short over the LRS/LOP DIN rails), each M3x8 BHCS + M3 T-nut in the inner side slot of a rail or support. The MIDDLE piece is trapped under the bed: it goes in and out from below.
  D1. Before cutting: hold each corner of the front and rear pieces against the real Z drive and check the notch fits.
  D2. Mount the LRS-350 and LOP-600 DIN rails on FULL 10 mm spacers (the short clips clear them by only 1.4 mm).
      Detail (build/cad-model/deck/spacers/README.md): 4 printed 10 mm spacers, two per rail. LRS rail on the FRONT piece at deck holes uv (248.5, 60.5) and (428.5, 60.5); LOP rail on the MIDDLE piece at (335, 398.5) and (415, 398.5). Stack at each screw, top down: M4x20 BHCS, M4 fender washer, coroplast, spacer, rail web, M4 nut inside the rail channel with medium threadlocker. One nut per rail also takes that rail's PE ring lug: LABEL it "PE DIN n" at both ends. Check the screw tip doesn't stand above the rail flanges. The other DIN rails (Octopus, SSR, RS-25, Wago) mount straight to the deck underside, no spacers. CPAP driver board drops 18 mm to pass under the rear support; its mount is still to come.
  D3. Mains Wago DIN rail: its rear deck screw is now at uv (492.5, 366).
  D4. Foil tape, shiny side UP, on the deck top inside the bed outline. No heater insulation.
  D5. Drill four 6 mm blower-lead holes at uv (33, 42), (475.8, 42), (33, 475.75), (475.8, 475.75).

**BED BLOWERS rev B (CAD build/bed-blowers/README.md, 2026-12-05; blowers are right-handed, hood set R):** 4x 24V 5015 on the bed-support ends beside the bed. The FL/RR hood and the FR/RL hood are DIFFERENT parts. Per unit:
  B1. Tray onto the end of the bed support: 2x M3x8 FHCS + 2 M3 T-nuts in the support's TOP slot (the screws sit under the blower).
  B2. Blower just drops onto the tray's two pins (through its ear holes), inlet UP. Its lead goes down the lane on its left side and out the notch at the back.
  B3. Hood on: the blower's nozzle slides into the socket in the hood's back wall, lip over the outlet end; 2x M3x10 FHCS from the TOP into the tray posts, snug only. No RTV.
  B3a. Hand clearance check: lower the gantry by hand to the bottom with the head at the front docks, then again at the rear stop. The right XY joint's M3 screw heads pass the FR/RR blower hoods with only ~2.4 mm in the model; confirm a visible gap (real CNC parts vary).
  B4. Lead taped along the deck to its 6 mm hole (about 39 mm at FL/RR, 14 mm at FR/RL), then under the deck along the nearest Z-motor lead to Octopus FAN4 (2 pairs, VIN). Keep OUT of the mains lanes. LABEL both ends (BF1-BF4 by corner).
  CPAP driver board carrier: steps in build/A13/cpap-bay/README.md, section "Board carrier" (plate into the rear bed support's BOTTOM slot; adapter at the front, driver at the back, both parts-side down; driver's 8-pin connector facing forward).
  Commissioning: run the SSR soak tests with the blowers ON.

Gantry wiring rule (A4/CAD 2026-11-28): the AWD rear motor leads coming off the Z chain run on top of or behind the rear gantry extrusion (printer Y 498 or more) and are tied there. Nothing may hang down into the rear band behind the gantry (CPAP hose and umbilical clearance). LABEL both ends of each motor lead (M1-M8).

## Stage 4b: narrow CPAP duct dry fit (the builder 2026-11-28; plate DUCT-FIT-TEST_Alx3dp-3.1_lower-upper_PLA, printing now)
Do this once the gantry is in and the INDX head is on the X carriage; easiest before the A/B belts so the head slides freely by hand.
1. Mount the Alx3dp Monolith test duct (lower + upper) on the INDX toolhead.
2. Slide the head through full X travel, at the front and the back of Y travel.
3. Check clearance at: the back of the X beam, the belts (both runs), both XY joints at the X ends, the umbilical/cable path, and the Beacon.
4. Note any rub or near-miss with a photo and the gap in mm. Results go to the thread "Design a narrower CPAP duct for docks".

## Stage 5: A/B belts (LDO 76-94)

Belts clamp to the Bondtech MGN12H X carriage instead of the Voron X carriage. About 10 lb tension. Skip Voron 124-145 (stock belts and carriage) and 146-175 (Stealthburner).

## Stage 5b: front clearance measurement (for the door buffer and final dock brackets)

Once the gantry is on the Y rails with XY joints and the INDX carriage fitted, before printing the door buffer or the final dock rail brackets:
1. Motors off. Push the gantry and toolhead fully forward by hand to the hard stop.
2. Lay a straightedge across the front faces of the two front vertical extrusions.
3. Measure from the straightedge back to the nozzle centre (or the carriage's nozzle position if no tool is fitted).
4. Report the number here; it goes to the dock layout thread. Buffer depth = 64 minus that number, capped at 27 mm (CAD predicts ~37 mm, giving 27).

## Stage 6: dock fit test and front dock rail

Caution (community reports, unverified; build/research/2026-11-27_indx-on-voron24-builder-reports.md): some docks and tools shipped with magnets reversed. Test polarity on every tool/dock pair before pressing the 3x8 mm magnets in (the tool should pull firmly into the dock, not push away), and seat them with a clamp or the magnet jig, never a hammer. Early dock screw holes strip easily; drive screws gently. Print dock parts with 4+ perimeters and 25%+ infill.

Step B, bench dock fit test (any time once printed): 2020 offcut ~150 mm clamped to the bench, 3 community 2020 dock bodies with Bondtech hardware, spacing strips 41/42/44 mm. Hold the INDX head with CPAP duct and a tool, pick and park by hand at each pitch. Report which spacing clears.

Step C, install the rail (after gantry install, Step B and Stage 5b). Brackets: S6_main_front-dock-rail-end-brackets-buffer27_L-R_M3x35-FHCS. The rail sits 27 mm further forward than the original design; check about 4 mm gap between the rail front and the closed doors once the doors are on.
1. On each front frame swap the 2 inner-corner M3x32 FHCS for M3x35 FHCS through the bracket countersinks, one screw at a time. Snug them, don't crank (plastic countersink).
2. Cut the 2020 to fit between brackets (~365 mm, measure). Tap both ends M6 (the builder's 2020 has the large centre bore).
3. Bolt rail ends through the vertical slots with M6x12 BHCS + washers, loose.
4. Fit 8 docks with the final spacing strips, centred on the bed (X ~202).
5. Set rail height with the INDX dock calibration jig (docked tool 2 mm above held tool, INDX wiki "Mount the Dock"), then tighten.
Hardware: 4x M3x35 FHCS, 2x M6x12 BHCS, 2x M6 washers, 2020 ~365 mm, 8 dock hardware kits.

## Stage 7: electronics build (E0-E10)

Full steps: build/A4/electronics-build-steps.md. Schematics: Sheet 1 build/A4/schematic-power.png (mains, PSUs, earth), Sheet 2 build/A4/schematic-octopus.png (every Octopus header and jumper). Pin map: build/A4/pin-map.md. Jumpers, thermistor slots and the HE1-after-flash rule cross-checked against build/A7/printer.cfg (2026-11-27): consistent.

Bay prep from the CAD model (full list build/cad-model/notes/bay-layout-v6.md):
- **ON HOLD (see Z chain note): position being redone by CAD.** Bed-lead deck hole (before E2 bed wiring): cut a 20 mm hole in the coroplast deck, centred 240 mm from the RIGHT inside frame face and 12 mm forward of the REAR frame inner face (= 280 mm from the left inside face, 20 mm right of centre), just right of the Z chain lower mount. The CPAP blower sits only 8 mm to the left underneath, so check that spot before cutting. Fit a grommet. Run the bed leads (both heater leads, ground, thermistor pair) flat along the deck from the bed's back edge to the hole; leave ~300 mm of ground lead and ~150 mm of heater lead below the deck.
- DIN rail cuts from the builder's stock: Rail 1 = 200 (LRS) + 168 (Octopus) + 90 (mains Wagos: 4x 221-415 = L, N, PE1, PE2, with PE1 and PE2 bridged). Rail 2 = 100 (LOP) + 88 (SSR) + 70 (RS-25). The DC 0V star (a 221-413) goes on a printed, non-conductive base, NOT a DIN offcut (so it can't bridge to a PE rail).
- PE-bond every DIN rail segment (bay v6.2): two daisy chains with ring lugs, rail 1 pieces to PE1 and rail 2 pieces to PE2 (~1.4 m green/yellow total). Then meter each segment at under 1 ohm to the inlet PE pin (do with E2 checks).
- Wire channel cuts: 346 (LV, left), 265 + 131 (mains, front and right; right piece stops short of the rear outlet fan), 221 + 49 (DC).

**LABEL EVERY WIRE (the builder's rule):** at every wiring step, label both ends of each wire or cable before moving on (what it is + where it lands, e.g. "BED HOT -> SSR L2", "T0 chamber_top", "MOTOR6 A-front"). Each E-row below ends with a LABEL check naming wire IDs; the label text for every ID is in the "Label list" at the end of build/A4/electronics-build-steps.md; don't tick a step until its labels are on.

| Step | What | Sheet |
|---|---|---|
| E0 | Octopus jumpers on the bench, no drivers | 2 |
| E1 | Deck layout; cover on the LOP. Pi 5 and INDX Link Board mount high on the rear at the umbilical anchor (not in the bay); see E1.2 for cable runs | 1 |
| E2 | Mains wiring, PE bonds, meter checks (plug pulled). Assumes Stage 1 fuse + bed ground done. LABEL both ends: mains L1-L9 + bed B1-B3 | 1 |
| E3 | First mains power-up, no DC loads: LRS 24.0 V, RS-25 5.1 V, LOP 52.0 V | 1 |
| E4 | DC feeds and the 0 V star (plug pulled). LABEL both ends: DC D1-D9 (54V also red tape) | 1, 2 |
| E5 | VM check per driver socket, still no drivers | 2 |
| E6 | Drivers and motors. LABEL both ends: motors M1-M8 | 2 |
| E7 | Thermistors T0-T3 and bed (all plugged before first Kalico start). LABEL both ends: thermistors T-B, T0-T3 | 2 |
| E8 | Fans (recheck jumpers before each plug). LABEL both ends: fans F0-F5 | 2 |
| E9 | Pi, USB (Pi to Octopus ~1.5 m), screen (~1.5-2 m cables), INDX Link Cable (reach check before fixing). LABEL both ends: USB/HDMI/Link U1-U6 | 2 |
| E10 | SSR control only after Kalico is flashed, then the A10 commissioning runbook. LABEL both ends: SSR control S1, Beacon pigtail U7 | 1, 2 |

Pi 5 + INDX Link Board enclosure (with E1.2; files build/A4/pi-enclosure/, base + lid + README; box moves to the LEFT SIDE of the frame (no depth behind the printer); steps 4-6 rev 2026-11-28 17:20Z, side-panel cable hole; back-panel pass cancelled):
1. Print base and lid in ABS/ASA (latest files, 10 mm pads).
2. Heat-set inserts: 4x M2.5 (Pi standoffs), 3x M3 (Link Board), 4x M3 (lid corners).
3. Fit the Pi 5 (USB end toward the bottom gland) and the Link Board (XT30 end toward the top), Link switch on USB.
4a. Side panel (FINAL, the builder OK'd drilling): hold the printed box in place with its top flush with the frame top, mark the centre of each of the three pad slots, drill 6 mm (box alone pressed on the panel, or through the spacer slots). UPDATED 2026-11-30 (draft 12, separate spacers pi_link_spacers.stl): FIRST (CAD 2026-12-01, side-panel hole moved to Y 491 Z 520): drill a NEW 16 mm hole in the box floor, centre 52 mm down from the box's top end and 16 mm in from its rear (eared) outer wall; glue the pass ring there (file a flat if it binds on the upper ear spacer) and tape over the old hole; put a 20x20 spacer under each rear ear and the top spacer under the inside top bolt, between box and side panel; mount with 2x M5x18 through the ears (2 mm Al panel, no foam; was M5x20) and 1x M5x16 for the top bolt from inside the box, into T-nuts. Bolt the box on BEFORE the printer goes onto the shelf. When placing the printer, keep it square and check the ~7.6 mm gap between the box lid and the rack end upright.
4b. Side panel cable hole (rev 2026-11-28 17:20Z; the back-panel pass is CANCELLED, back panel stays solid): with the box held in place as the drill guide, also mark through its 16 mm cable hole (box back, near the top front corner of the box) and drill 16 mm, about 95 mm forward of the left rear vertical's outer face and 40 mm below the frame top (CAD-checked: spans Z 524..540, above the gantry with position_max 380; drill once the box is printed).
5. Sleeve gland on the left rear side skirt (Y 431, Z -90.6). Cut 0.65 m of 25 mm braided sleeve (~0.5 m routed), run it up the outside of the side to the box's bottom gland. Cables: Pi 5V 16 AWG, Link 24V 18 AWG, Pi-to-Octopus USB, screen HDMI and touch USB.
6. Feed the INDX Link Cable and the webcam USB through the box hole and the side-panel hole into the chamber. Run them along the panel to the top-left extrusion, then rearward and across the top rear to the umbilical anchor (top rear, left of centre). Every bend gentler than a soup can (30 mm radius or more). Coil spare Link Cable loosely (40 mm radius or more). Webcam USB goes forward along the top-left to the camera at the front upper left. LABEL both ends: U6 "INDX LINK BOARD<->HEAD", U5 "USB CAM". Umbilical about 0.7 m; the CPAP hose comes up the rear riser (see CPAP steps in the fan list below).
6b. Camera (Arducam B0205, CAD 2026-12-02, full steps build/camera-b0205/README.md): (1) reflow the 6 IR LEDs flush to the board one at a time, trim leads on the back; (2) board into the printed shell with 4x M2.5x8; (3) bracket onto the case with 2x M3x6 SHCS from inside into the inserts (M3x6 ONLY, longer hits the extrusion); (4) 2x M3 roll-in T-nuts in the BOTTOM slot of the top-front 2020, about 49 and 83 mm from the left frame inner face; bracket tab up into them with 2x M3x10 BHCS; (5) USB cable flat to the left frame, then rearward along the top-left 2020's inner face to the side hole (~0.57 m; ~0.8 m to the Pi). LABEL both ends U5 "USB CAM".
7. Close the lid (4x M3); the lid hole sits over the Pi fan.

Fan hardware to mount before E8 (from the fan thread, full plan build/A13/fans-exhaust-filtration-plan.md):
- Bay: 2x GDSTIME 6020 24V in the skirts, one in and one out, so air crosses the drivers then the SSR heatsink (fins in line with the airflow). T2 downstream of the drivers per E7.
- Driver duct: the builder's printed Octopus duct with 12V fan (FAN5); check it clears the 5160T Pro heatsinks once drivers are in (E6).
- Bed: 4x 24V 5015 blowers on the 2020 bed-support rails (one M5 bolt + T-nut each), two per rail, outlets outward; wire as 2 pairs, each with a plug (FAN4). Deck-to-bed gap 27.5 mm, they fit.
- CPAP blower + PRINTED hose riser (the builder chose printed; replaces the aluminium tube. Full steps build/A13/cpap-riser/printed/README.md; plate build/3mf/S7_main_cpap-riser_3-tube-segments_elbow-L-R.3mf. Do after the deck and blower are in, the gantry is installed, and the rear AWD motor leads run on/behind the rear gantry extrusion):
  Hardware: 5x M5 drop-in T-nuts total (frame already built; 3 riser + 2 cradle), 3x M5x10 BHCS, 2x M5x16 BHCS, 3x M3x25 SHCS + nuts, 1x M3x30 (or 35) SHCS + nut + washer, 1 small zip tie (3.6 mm or narrower), optional thin CA.
  Blower (fans thread, build/A13/cpap-bay/README.md; printed cradle + outlet elbow; 2x M5x10 BHCS + 2 more M5 drop-in T-nuts):
  B1. Check the front slot of the rear bottom 2020 between printer X ~65 and ~150; slide any printed deck support along the slot out of the way. Drop 2 M5 T-nuts in near X 83 and X 113.
  B2. Bolt the cradle to them with 2x M5x10 BHCS (heads on the plate's front face), slightly loose.
  B3. Push the outlet elbow onto the blower's outlet spigot (snug slip fit), hose spigot pointing up.
  B4. Set the blower in the cradle inlet DOWN, motor face up, rim lugs on the ring, outlet + elbow in the open sector, ribbon cable in the lip gap. Zip-tie it.
  B5. (after the deck hole, step 2 below) Slide the cradle sideways until the elbow's hose spigot is centred under the deck hole, then tighten the M5s.
  B6. Connect the blower to its BLDC driver board (in the bay), driver to FAN0 PA8 per the wiring plan. Keep ~15 mm free under the inlet.
  Riser:
  1. Print the plate. Check the hose slides through each segment by hand; dry-fit the two lap joints (sand the male stub lightly if tight).
  2. Cut a 28 mm deck hole at printer X 157, Y 481.45; deburr.
  3. Drop 1 M5 T-nut into the top slot of the rear bottom extrusion near X 157, and 2 into the bottom slot of the top rear extrusion around X 157.
  4. BEFORE seating the riser base: push the bare CPAP hose (cuff cut off) down through the 28 mm deck hole onto the blower elbow spigot, past the barb. Then thread the riser segments down over the hose from the top, in order: base (hose enters the flange end), middle (recess end down), top (recess end down). Push the joints together (optional thin CA; hold straight against a level until set).
  5. Seat the flange on the deck over the hole, tab on the extrusion; M5x10 into the T-nut, snug only.
  6. Lay the hose into the right elbow half, up through the socket, round the bend and out the bell mouth. Close the left half; 3x M3x25 (heads in right-half counterbores, nuts in left-half traps) plus the M3x30 at the front-lower spot (nut + washer outside), all finger-tight.
  7. Slide the elbow down over the tube top, swing its arms under the top rear extrusion, 2x M5x16 up into the T-nuts, finger-tight.
  8. PLUMB check in BOTH directions with a level. Then tighten the M5s, then the M3s.
  9. Hand-sweep: toolhead at rear-most Y, across all X, through full Z. Nothing may touch. Tight spots: X beam and rear gantry extrusion (~3.9 mm each side of the tube), head strain relief below the elbow mouth at full rear/full height (~3.7 mm).
  10. Link Cable: along the rear band to the elbow (about Y 486, Z 552), turn forward just left of the elbow (30 mm bend radius or more), zip-tie on the tab between the two slots, then forward with the hose into the umbilical. LABEL both ends of the Link Cable now (U6 "INDX LINK BOARD<->HEAD") if not done.
  11. Push the top of the hose onto INDX_CPAP_Duct_Top (15 mm spigot); the bottom is already on the blower elbow from step 4.
  LABEL both ends: CPAP power D4 "24V CPAP +/-", signal F0 "FAN0 CPAP PWM".
  NOTE (CAD hub 2026-11-29): above the riser the CPAP hose will run in cable chains (Y chain on the left gantry side, X chain over the head) with a hanging loop from the riser; those parts and steps are still in design.
- CPAP hose (the builder's 15 mm ID slimline, ~19 mm OD, 22 mm rubber cuffs): (1) cut both cuffs off, square between wire turns just past each cuff; (2) push 15-20 mm of bare hose onto the 15 mm OD spigot of INDX_CPAP_Duct_Top at the head and onto the blower outlet spigot in the bay (via the riser above); (3) secure each end with a small zip tie or 16-22 mm hose clamp, clear of the cut wire end; (4) run it along the umbilical with slack: not stretched with the head at the far front corner and gantry at the bottom, not rubbing the docks. Loose joint: ask for a printed sleeve.
- Bring-up: run the SSR soak at 120C (runbook C1a/C1b; bed max_temp 125) with the bed fans on.

Bed circuit (A4 E2, rev 2026-11-28 15:41Z): no bed splice. L -> Wago L -> SSR LOAD 1; SSR LOAD 2 -> ring lug on the bed's switched leg (that leg carries the thermal fuse, marked 150C, on the bed side). Other heater leg -> Wago N with a ferrule. 16 AWG bed ground -> Wago PE with a ferrule. L/N/PE Wagos on the DIN rail (the builder's community Wago DIN mount prints or Wago 221-500 carriers). All bed leads incl. thermistor pass one small deck hole by the rear frame, then split: mains right, thermistor to TB left. Details build/A4/electronics-build-steps.md.

## Stage 7a: 400 skirts (Voron manual 240-261; fit before E8 so the bay fans can be plugged)

Stock Voron skirts stretched for the 520 frame, same hardware and steps as the manual. Plates (ABS, no supports): build/3mf/S7_main_400-skirts_1-rear-center_front-a-b.3mf, S7_main_400-skirts_2-sides-front-x2.3mf (side a for the RIGHT FRONT, side b for the LEFT FRONT; the withdrawn sides-x3 plate should be deleted if downloaded), S7_main_left-rear-side-skirt_sleeve-gland_mirrored-keystone.3mf, S7_main_400-skirts_3-side-fan-supports-x2.3mf. Details: build/skirts400/README.md.
1. Sides: each side is three pieces: side skirt a (corner), the middle side_fan_support (180 mm, plate S7_..._3), side skirt b (corner). Both fan stacks for that side (grill, GDSTIME 6020, retainer) mount on the middle fan support. One fan in, one out (FAN1). Left rear corner uses the gland side skirt: melt 2x M3 heat-set inserts into its collar half, pass the cables through the 26 mm hole from outside, push the 1 in sleeve end into the collar, fit the clamp half with 2x M3x12 (reachable from the left side). The sleeve runs up the outside of the left rear vertical to the Pi box. Right rear corner stays open until the inlet side skirt is designed (parts arriving). Do NOT print the old sides-x4 or sides-x3 plates, keystone panel A/B plates, or the stock keystone_panel on S5_main_doors_keystone.
2. Rear: rear centre, then the stock 2-jack keystone panel (mirrored) at the LEFT rear corner and a plain blank panel at the RIGHT rear corner (print build/3mf/S7_main_rear-corner-blank_right-rear.3mf). The power inlet moves to the right side skirt (rear piece), designed once the builder's Digikey inlet and fuse holder arrive. The Pi sleeve gland is now on the left rear side skirt (Y 431, Z -90.6): print build/3mf/S7_main_left-rear-side-skirt_sleeve-gland_mirrored-keystone.3mf (left rear side skirt with gland + mirrored keystone panel) instead of the 1-jack keystone panel B. Until the inlet side skirt exists, use the temporary inlet mount.
3. Front: front a and b, leaving the 117 mm centre slot for the 7 in screen mount.
4. Screen mount + enclosure (print build/3mf/S7_main_7in-screen-tilt-mount_TREE-SUPPORTS.3mf, re-sliced 2026-11-28 ~01:48Z with 22 deg tilt clear of the door handles, base about 4 mm above the shelf; replace any older copy, ABS, upright as on the plate, tree supports under the sloped deck; plus S7_main_7in-screen-enclosure-bezel_face-down.3mf, no supports). Hardware: 2x M5x10 BHCS + 2x M5 T-nuts, 4x M2.5x16 self-tapping, micro-HDMI (Pi 5) to full-size HDMI (screen) cable about 2 m (the builder's cable if it reaches; straight plug fine, right-angle optional), touch micro-USB ~2 m to the Pi, power micro-USB ~1 m from the RS-25-5 5V in the bay.
    a. Fit the mount into the centre slot, top tab under the front bottom extrusion, 2x M5 into the extrusion's bottom slot (screwdriver from below: before the bottom panel or with the printer tilted).
    b. Route HDMI and touch from the Pi box (left side) down the sleeve through the left rear side skirt gland into the bay, forward under the deck; power from the RS-25-5 in the bay. All 3 go out through the mount face-plate window, then up through the deck window.
    Power pigtail (make before c): cut one of the builder's micro-USB cables, keeping enough on the micro-USB end to reach from the RS-25-5 to the screen's power port (plan ~1 m; measure the route). Strip the jacket; red = +5V, black = GND; cut back and insulate green and white. Ferrules on red and black to RS-25-5 +V / -V. Before plugging into the screen, check polarity with a meter at the micro-USB plug (outer shell = GND, ~5V on the +pin). Touch uses a separate uncut micro-USB data cable to the Pi.
    c. Plug HDMI, touch and power at the screen's connector edge, which goes on the LEFT.
    d. Lay the screen on the 4 standoffs, put the bezel over it (its cable opening on the LEFT), and drive 4x M2.5x16 through the bezel bosses and ear holes into the standoffs, snug only.
    e. If the image is upside down, rotate it in the Pi/KlipperScreen config.

## Stage 8: INDX calibration (after software setup and motion bring-up, A10 runbook stages S and M)

From the INDX config thread (full details build/A8/README.md). Config assumes 8 front docks at 42 mm until the fit test. Tools: T0-T4 0.4 CHT, T5 1.0, T6 0.4 TPU, T7 0.25, T8 0.6 only if 9 docks fit.
1. Print the INDX dock calibration jig (INDX_Dock_calibration_tool.stl); it is also used to set rail height in Stage 6.
2. Load cell: CALIBRATE_LOAD_CELL with the head empty, seat a tool by hand, CALIBRATE_LOAD_CELL_APPLY GRAMS=1600, SAVE_CONFIG.
3. First home: T0 on the head by hand, MANUAL_TOOL_SEAT TOOL=0, then G28 (dock trips are refused while docks_calibrated is False).
Caution before steps 4-5 (community reports): tension both A/B belts evenly and finish QGL first; re-measure every dock after any later belt change. If CALIBRATE_DOCK_X is used instead of READ_DOCK_POSITION, hold the head against the dock until the XY motors energise. Leave fast tool-change speed tests until the panels are on (Stage 9); open frames oscillate.
4. dock_y per tool: seat it by hand, jog Y toward the dock in 0.1 mm steps until fully seated, CAL_SET_DOCK_Y, paste into indx.cfg. Hand on the e-stop; never jog Y toward a dock until X is right.
5. dock_x per tool: after G28, jog to the dock centre, READ_DOCK_POSITION TOOL=n (not CALIBRATE_DOCK_X).
6. clearance_y = highest dock_y + 26.
7. docks_calibrated: True, RESTART, then per tool: G28, Tn, heat and extrude, PARK_TOOL.
8. Beacon: G28, BEACON_CALIBRATE with a cold nozzle.
9. Tool offsets: CAL_Z for Z, then XY by print-and-adjust, Nudge or camera.
10. Load-cell z_offset (start -0.15) with a first-layer test.
Gates: XY homing repeatable within 0.05 mm; dock pickup within 0.2 mm.

## Stage 8b: chamber LED strip (before panels; full details build/lighting/README.md, from the lighting thread 2026-12-06)
1. First check the real CNC corner parts for anything already sitting in the BOTTOM slots of the top 2020s near the corners.
2. Fit the LED carriers in the BOTTOM slot of: top FRONT (2x 210, starting at printer X 42 = 100 mm right of the left inner face, so it clears the camera), top LEFT (2x 260) and top RIGHT (2x 260). 16x M3x8 FHCS into drop-in or roll-in T-nuts.
3. Stick the Emitever 24V strip into the carriers and slide in the diffuser film strips (~9.8 mm wide).
4. Daisy-chain right, then front, then left, with 2 jumpers. LABEL both ends of every wire: "LED+ HE0" / "LED- HE0", "LED R-F", "LED F-L".
5. Home run (wiring thread 2026-12-06; do during fan/LED wiring, A4 step E8.7): cut 1.4 m of 22 AWG 2-core silicone. Octopus HE0 (ferrule both cores) -> DC channel under the deck (NOT the right mains channel) -> up through the AWD deck drop (25 mm hole) with the motor cables (connectors through one at a time, then the grommet; split/brush grommet if tight) -> east inside the rear bottom extrusion's TOP slot -> up the RIGHT rear vertical's inboard (-X) slot -> into the top-right 2020's bottom slot -> right strip rear end.
   CRITICAL: the gantry's rear-right drive frame passes that vertical face with under 1 mm to spare. Press the pair fully into the slot under a flush slot cover or flush clips. Nothing proud: no zip-tie heads, adhesive mounts or loops. Then move the gantry by hand past the whole run with the cover on and check nothing rubs.
   LABEL both ends: "LED+ HE0" / "LED- HE0".

## Stage 9: panels and exhaust port

Structural 2 mm Al panels (OSH Cut, due ~Dec 18; notes build/panels/structural/final/ORDER-NOTES.md), on arrival before mounting:
- Deburr every hole.
- RIGHT panel: hand-countersink the 4 exhaust-plate holes around the 116 mm opening on the CHAMBER (inside) face, 90 deg, to about 6.2 mm, so an M3x6 FHCS (DIN 7991) sits flush. Test-fit a screw: the gantry sweeps past there. The 3 rear-edge hood holes stay plain (BHCS).
- Earth-bond each panel: star washer under one panel bolt + green/yellow lead to the earth Wago. LABEL each lead (PE panel L/R/back/top).
- Loctite 222 (purple, low strength) on the panel bolts.
- TOP panel: drill the 2 small entry-plate holes beside the 80x14 PTFE slot out from 2.5 to 3.4-3.5 mm (9/64 in bit) for the through-bolted printed entry pair (2026-12-02; this replaces tapping M3 there).


Exhaust port v3 rev D (built-in backdraft flap), RIGHT side panel (approved by the builder 2026-11-27; full README build/A13/exhaust-port/side-v3/README.md). Parts (ABS/ASA): A panel plate (grille face down, no supports), B hood (flange down, tree supports in cavity ceiling only), C backdraft flap (print notes in README). Mirror-specific: collar faces REAR on the right panel.
Hardware: 16x M3 heat-set inserts (4 fan, 4 panel, 8 hood), 4x M3x30 SHCS + 4 washers (fan), 4x M3x6 FHCS (plate to 2 mm Al panel, updated 2026-12-01; was M3x8 for ACM), 8x M3x8 SHCS (hood), thin foam tape, ~60 mm of 1.75 mm filament (flap hinge pin), 4 in duct + clamp (blast gate in the duct run).
1. Press all 16 inserts: fan inserts from the fan side (opposite the grille), panel inserts from the grille side, hood inserts into the 8 blind holes on the fan side.
2. Right side ACM panel (3 mm ACM on 1.5 mm foam tape, lightly compressed; the builder 2026-11-28): cut a 116 mm round hole centred at printer Y 380, Z 420; drill 4x 3.4 mm holes at +-72 mm up/down/front/back from the centre, countersunk on the chamber side (lay the printed plate on the panel as a template). Chamfer the chamber-side edge of the big hole.
3. Plate to the OUTSIDE of the panel with 4x M3x8 countersunk from inside the chamber; heads flush or below.
4. Fan to plate with 4x M3x30 + washers, airflow arrow pointing AWAY from the panel (blowing out); lead toward the front-bottom corner.
5. Fan lead out through the slot in the hood's front wall, down to the bay: FAN2 with the 12V jumper.
6. Foam tape under the hood floor behind the plate; fit the hood (collar to the rear and outward) with 8x M3x8.
7. Backdraft flap (rev D): hold the flap (part C) inside the collar, flat face against the D-shaped seat, knuckle at the top. Push ~60 mm of 1.75 mm filament through one collar wall, the knuckle and the other wall; melt or bend the ends. Check it swings open about 45 deg and drops shut on its own.
8. 4 in duct onto the collar with a clamp, run along the wall behind the Qidi and P1S.
9. Once the gantry is in: straightedge across the right frame face at a couple of gantry heights; nothing on the gantry ends may rub the panel plane.
(Old back-panel exhaust steps are dropped.)

PTFE entry plate in the top panel (CAD hub, centred outlet chosen by the builder; details build/feed-entry/README.md): UPDATED 2026-12-01 for 2 mm Al top: now a printed through-bolted entry pair (holes beside the slot drilled to 3.4-3.5 mm, see the panel-arrival steps), see build/feed-entry/al2 and build/panels/structural/final/ORDER-NOTES.md (supersedes the steps below where they differ). All 2 mm Al panel cutouts: build/cad-model/notes/panel-cutouts-al2.md.
1. In the 3 mm top panel cut an 80 x 14 mm obround slot, long side left-right, centred 280 mm from the LEFT frame outer face and 238 mm from the FRONT frame outer face (measure from the frame, not the panel edge). Drill 2x 3.4 mm holes on the slot axis, 46 mm each side of centre.
2. Bottom plate under the panel with its tongue up in the slot, top plate on top, 2x M3x12 into the trapped nuts. Snug only (acrylic).
3. Feed each PTFE up through its hole from inside, in tool order, T0 at the dimple end (left), before the tubes go into the drybox buffer. Label each tube with its tool number at both ends.
4. Check each tube slides freely by hand.

Door buffer (before hanging the doors; print only after Stage 5b confirms 27 mm, files S5_main_door-buffer-27mm_*: 4 corner plates + middles x4):
1. Fit 10 M3 heat inserts (hinge and latch inserts are 8 mm deep pockets: press flush with the front face; use the buffer 3MFs updated 2026-11-27 ~21:45 UTC): 6 hinge spots on the front face of the vertical strips, 2 latch spots at the centre of the top and bottom strips, 2 in the underside of the bottom middle piece at X 160 and 245 (no longer needed by the screen mount; optional).
2. Drop 24 M3 hammerhead T-nuts into the front frame slots: 6 per vertical, 6 across the top, 6 across the bottom.
3. Fit the four corners first, then the four middles (half-laps overlap the corners); slot ribs on the back locate each piece. M3x10 SHCS through the counterbored holes from the front, snug evenly.
4. Hang the stock printed hinges and latches (their slot keys drop into pockets in the buffer face, so they sit flat) on the inserts with their M3x8 (M3x10 also fits for more grip), then the doors. Check the ~4 mm rail-to-door gap.

Front doors (acrylic, plan build/doors/README.md; SendCutSend 2x clear 3.0 mm 266.5 x 603, R3 corners; ARRIVED 2026-12-04, stored flat with film on until the door buffer is up; steps 1-5 need the printed buffer for the dry fit):
0. ON ARRIVAL: leave the film on and check both doors for cracks, chips and crazing, especially at the corners and edges. Send a photo and report any damage straight away.
1. Sand the router-tab nubs flush (fine paper, light strokes, keep the edge square). Peel the film from the inner face only where parts go, then clean those spots with IPA.
2. VHB the stock hinges (6) and handles (2a + 2b) to the door's INNER face. Hinges line up with the buffer inserts at X -68 / 472, Z -25 / 256.9 / 539; latches at X 202, Z -48 / 562. Dry-fit on the buffer first and mark the spots before peeling the VHB liner.
3. Magnets 3x6: 2 per latch and 1 per handle. CHECK POLARITY before gluing: each pair must attract when the door closes. Mark the attracting faces with a marker first.
4. Let the VHB cure 24 h before hanging the doors or loading the hinges.
5. Hang the doors (buffer step 4). Test a strip of 1.5 mm foam seal on the closing face, then confirm the magnets still pull the doors shut and hold them. If they don't, drop the seal or use thinner foam.

## Then

Work list stage 4 (dock fit test), electronics (Voron 176-239 with the A4 wiring plan), panels.
