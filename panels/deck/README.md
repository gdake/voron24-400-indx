> 2026-12-05: the builder picked the printed hybrid deck (printed-C/README.md, option C rev 2). It keeps this outline and the
> clips; only the middle's coroplast centre is still cut (359 x 317.25), and the SSR and RS-25 rail screws move 10 mm left.

# Deck v3: three pieces between the low bed supports (the builder picked 2026-12-04, CAD thread)

Same pieces as v2 below (top flush with the rail tops, model Z -38.1; 4.3 mm coroplast; flutes front to back).
Files: deck_3piece_v3.dxf (R2010, mm 1:1) + deck_3piece_v3.png, make_deck_v3.py (`python make_deck_v3.py OUT clip/deck_clip_x29.step`).
Changes vs v2:
- Four D6 holes for the bed blower leads: uv (33, 42), (475.8, 42), (33, 475.75), (475.8, 475.75). Drill on assembly
  if a lead exits elsewhere. Blower units sit on top of the deck at the four support ends (build/bed-blowers/; drawing shows the rev B 12-05 tray footprints, holes unchanged).
- Mains Wago DIN rail's rear deck screw moved from v 406 to v 366 (it was under the RR blower tray).
- Foil tape, shiny side up, on the deck top inside the bed outline (mainly the middle piece). No heater insulation.
- Held by 31 printed ledge clips (clip/deck_clip_x27.stl + 4x clip/deck_clip_short_x4.stl over the LRS/LOP DIN rails;
  M3x8 button head + M3 T-nut each; positions moved after the 12-04 model check) in the inner side slots of
  the frame rails and supports; pads 4.3 below the top so the panels sit flush. The middle piece is trapped under the
  bed: it goes in and comes out from below (loosen its clips from inside the bay).
Spacers (12-05): 4x 10 mm DIN rail spacers for the LRS/LOP rails, spacers/README.md. CPAP driver board mount pending.
Checked 12-04 in the model (C:\c\voron-cad\checks\bedblower_clips_check.txt): all 31 clips pass, several at exactly the
1 mm rule; the 4 short clips clear the LRS/LOP DIN rails by 1.4 only if the rail spacers are the full 10 mm. Corner
notches fit the model's Z-belt covers with ~1 mm each side. The model has stock Z drives, so hold each corner of the
front and rear pieces against the real Z drive and check the notch before cutting. Blower lead holes: ~24 mm free
below the deck down to the Z motors; leads then run along the Z-motor leads (left corners: the 54V motor lane;
front-right: the front-rail inner-slot lane; rear-right: sleeve A under the CPAP). Keep them out of the mains lanes.

---

# Deck v2 (superseded by v3 above): three pieces between the low bed supports (2026-12-03, CAD thread)

v1 below is VOID: the builder's 12-03 measurement means no +20 bed raise, so both bed-support 2020s stay in the frame plane
(model Z -58.1..-38.1, printer Y 61.75..81.75 and 400..420) and would cut through a one-piece deck at the v6 height.
Draft v2 (waiting on the builder's pick vs keeping the deck under the frame): three 4.3 mm coroplast pieces inside the frame
opening, top flush with the rail tops (model Z -38.1), on printed edge clips in the side slots of the rails and supports.

Files: deck_3piece_v2.dxf (R2010, mm 1:1, layers OUTLINE/HOLES/CLIPS/REFERENCE/TEXT), deck_3piece_v2.png, make_deck_v2.py.
Coords as v1: u = printer X + 58, v = printer Y + 18. Pieces 519 wide (u 0.5..519.5):
- FRONT v 0.5..79.25 (78.75 deep), Z-belt notches FL/FR. LRS-350 DIN rail holes (248.5, 60.5), (428.5, 60.5).
- MIDDLE v 100.25..417.5 (317.25 deep). Octopus, SSR, RS-25 rails as v1; LOP-600 rail now v 398.5; Wago rail v 336/406.
- REAR v 438.5..519.5 (81 deep), notches RL/RR. CPAP riser D28 (215, 499.45); bed leads D20 (280, 473, provisional);
  Z-chain drop D25 (364, 503, provisional, moved from 507 to leave a 4 mm web).
Bay changes this needs (v6.3 -> v6.4): LRS-350 and LOP-600 DIN rails on 10 mm spacers so the supplies pass under the
supports; LRS rail 2 mm forward, LOP rail 1.5, Wago rail 1; CPAP driver board 18 mm lower; LV-left channel starts
at v 102 (model Y 9); wire lanes dip under the supports (~Z -60..-65).
Checked 12-03 (offline from the v55 bay boxes): supplies 1.7 under the supports (2.0 with the real 4.3 deck), DIN
rails 2.0 from the supports, driver board ~2.2, LV channel 2. Also: keep the screen cable below model Z -94.3 where it
passes under the LRS-350 terminals, and set the LOP-600 to 52 V before the bottom panel goes on (its trimpot is then
0.7 mm from the panel). See bay-layout-v6.md v6.4.

---

# Trimmed deck v1 (2026-11-29, CAD thread)

For the +20 bed-support raise (see memory bed-support-extrusions): the builder's existing 4.3 mm coroplast deck is trimmed to fit INSIDE the frame opening and rides up with the raised supports, top flush with the rail tops (model Z -38.1). Gated on the builder's bed bottom-out measurement (gantry + one tool on).

Drawing: deck_trimmed_519_v1.png. DXF/SVG/generator on the desktop PC: OneDrive\Downloads\voron-cad\deck\deck_trimmed_519_v1.dxf (R12, layers OUTLINE/HOLES/CLIPS/FRAME_INNER/TEXT, mm 1:1), C:\c\voron-cad\deck\make_deck.py.

Origin = frame inner LEFT x inner FRONT faces: u = printer X + 58, v = printer Y + 18 (model frame inner is 520 x 520).

- Outline 519 x 519 (u, v 0.5..519.5; 0.5 gap to every rail face).
- Notches (only the 4 Z belts + stock belt covers cross the deck plane; 2 mm clearance): FL u 0-19 v 13.3-34.9; FR u 501-520 v 13.3-34.9; RL u 0-19 v 485.1-506.7; RR u 501-520 v 485.1-506.7. Z drives/motors (top -57.1) are below the deck: no Z-motor notches needed at this height.
- Holes:
  - CPAP riser D28 at (215.0, 499.45) = printer (157, 481.45).
  - Bed leads D20 at (280, 473) = printer (222, 455): PROVISIONAL, final X needs the real lead exit on the bed.
  - Z-chain AWD drop D25 at (364, 507): PROVISIONAL, zero web to the rear edge; move to v <= 503 when the Z-chain end is settled.
  - DIN rails 2x M4 (D4.5) per rail, 10 from each end (bay layout v6; fastener size assumed): Octopus (145,165)(145,313); LRS-350 (248.5,62.5)(428.5,62.5); SSR (369,199.5)(437,199.5); RS-25 (381,260.5)(431,260.5); LOP-600 (335,400)(415,400); mains Wago (492.5,337)(492.5,407).
  - Raised-support M5 (D5.5, T-nuts in the supports' bottom slots): front row v 89.75 at u 18/118/258/358/498; rear row v 428 at u 18/158/238/358/433.
- Edge clips (printed, rails' inner slots): left and right rails at v 168/268/348; rear rail at u 158/308/418; front rail only at u 18 and 488 (front rail inner slot carries the front-right Z-lead lane), otherwise rely on the front support row.
- The 8 bed-support bracket horizontal legs sit on the deck top near the corners.
