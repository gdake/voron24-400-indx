# Deck v2 DRAFT: three pieces between the low bed supports (2026-12-03, CAD thread)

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
