# Panel cutouts for the 2.0 mm aluminium panels (CAD hub, 2026-12-01)

For the structural-panels thread. Printer coordinates: X = left to right, Y = front to back, Z = up (frame bottom -58.1, top 571.9). Sources: Fusion v55 scan (the desktop PC C:\c\voron-cad\checks\panels_flush_scan.json), Pi box README (build/A4/pi-enclosure), exhaust side-v3 README (build/A13/exhaust-port/side-v3), entry plate script (build/feed-entry/al2).

Perimeter bolt rows (panels thread): sides Y -28 / Y 512 / Z -48.1 / Z 561.9; back X -68 / X 472 / same Z; top X -68 / X 472 / Y -28 / Y 512.

## Left side panel (X -78, outer face -80)
| Cutout | Centre (Y, Z) | Size | Notes |
|---|---|---|---|
| Pi box ear, lower | 512, 382 | 6.0 hole (or 6 x 12 slot along Z) | ON the rear bolt row. No panel M3 within 10 mm of it; the M5 clamps the panel. |
| Pi box ear, upper | 512, 517 | 6.0 (or 6 x 12 along Z) | ON the rear bolt row. Same rule. |
| Pi box top spacer | 429, 561.9 | 6.0 (or 6 x 12 along Y) | ON the top bolt row. Same rule. |
| Link + webcam cable hole | **491, 520** | 16.0 | Position from Fusion v53+ (see the warning below). 21 mm from the rear row, 10 mm of metal to the upper ear hole. |

Other panel M3 bolts under the Pi box footprint (Y 402..522, Z 352..572) are fine: the box floor stands 5.8 mm off the panel on its spacers, and a BHCS head is 1.7.

**Warning, Link hole vs the printed Pi box.** The Pi box the builder printed (draft 12) has its 16 mm floor hole and pass ring at Y 427, Z 532. On 11-29 the CAD moved the panel hole to Y 491, Z 520, because the inside cable run from the old spot is hit by the new left Y-chain bridge (F1) at the rear stop. The box was never updated. Fix: drill a second 16 mm hole in the box floor at the new spot and glue the pass ring there; the old hole gets taped or plugged. On the box the new hole centre is **52 mm down from the box's top end and 16 mm in from its rear (eared) outer wall**. That spot is 12 mm clear of the Link Board and 5.6 mm clear of the inside wall. The ring (OD 22) just touches the upper ear spacer; file a flat on it if needed. Cut the panel at Y 491, Z 520.

With 2 mm panels and no foam, the Pi box bolts reach 2.2 mm deeper: ears M5x18 (was M5x20), top M5x16 unchanged.

## Right side panel (X 482, outer face 484)
| Cutout | Centre (Y, Z) | Size | Notes |
|---|---|---|---|
| Exhaust fan opening | 380, 420 | 116.0 round | Deburr or round the chamber-side edge. |
| Exhaust plate screws | (380, 492), (380, 348), (452, 420), (308, 420) | 3.4, countersunk on the CHAMBER side for M3 FHCS | Heads must be flush inside: the gantry sweeps this band. An M3 FHCS head (about 6.7 x 1.8) nearly takes the full 2 mm; if the shop won't countersink 2 mm, cut plain 3.4 holes and countersink by hand. Screws become **M3x6 FHCS** (was M3x8). |

**Bolt-row conflict:** the hood floor rests on the panel behind the plate at Y 460..522, Z 324..516, so it sits on the rear bolt row (Y 512) over that Z range. No proud heads there: leave those holes out or make them countersunk from the outside. Nothing else touches a row. The plate and hood sit 2.2 mm further in than on the acrylic plan (panel face 484.0, not 486.2); no part change needed.

## Back panel (Y 522)
No cutouts. The grommet the scan shows at X 51..69, Z 496..514 is the old back-panel pass, which was dropped on 11-28 when the Link and webcam cables moved to the left side hole (Pi box draft 11: "back panel solid"). The CPAP down-elbow touches the back plane (0.0, static) and the drive frames are 2.0 off it, so a flush back is fine.

## Top panel (Z 571.9, outer face 573.9)
| Cutout | Centre (X, Y) | Size | Notes |
|---|---|---|---|
| PTFE entry slot | 202, 200 | 80 x 14 obround (long axis along X) | |
| Entry plate screws | (156, 200), (248, 200) | **3.4** clearance (changed 12-02, was 2.5 tap; panels were already ordered with 2.5, so drill them out to 3.4 by hand) | the builder printed the acrylic-style pair: M3x12 + trapped nuts; sand its tongue ~1 mm so the top plate sits flat on 2 mm Al. The al2 plate also fits: M3x8 + plain nut inside (nut bottom 569.5). |

Far from every bolt row (all over 200 mm away).

**Entry plate:** the builder printed the acrylic two-plate pair (12-02). It works on 2 mm Al once its tongue is sanded down about 1 mm; underside 568.9, ceiling 368.4, which doesn't bind (camera 363). **Optional al2 version:** one printed plate replaces the two-plate acrylic clamp. It sits on top (Z 573.9..578.9), a tongue fills the slot to 0.1 above the inner face, and 2x M3x6 SHCS go into the tapped panel (1 mm counterbores, head tops at 580.9 = the old plate top, so rack clearance is unchanged). Nothing hangs below the panel, so the X-chain ceiling under the plate rises from 368.4 to 371.4 above the PEI (+20 bed). It's not the lowest limit today: that's the rear-right Z idler at 327.6, then the top-right 2020 at 351.4. Print top face down, no supports, about 15 cm3. Files: build/feed-entry/al2/ (ptfe_entry_plate_al2.step/.stl, ptfe_entry_panel_cut_al2.step, script).
