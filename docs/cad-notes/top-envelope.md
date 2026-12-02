# Room above the Voron's top panel (rack), updated 2026-11-28 19:30Z

Inputs (the builder's tape, via the rack thread): shelf to beam underside 28.5 in = 723.9 mm; beam 3 13/32 in = 86.5 mm tall;
wire-deck support channels 3 3/8 in = 85.7 mm tall ("basically the full beam height"); shelf to frame top 714.4 mm.
Shelf = printer Z -142.5 (printer Z = height over the shelf - 142.5).

| Item | Over shelf | Printer Z | Above frame top (571.9) |
|---|---|---|---|
| Top panel surface (CAD: 1 mm foam + 3 mm acrylic) | ~718.4 | ~575.9 | ~4.0 |
| Top-panel clips (CAD) | ~721.4 | 578.9 | 7.0 |
| Printer overall on its feet (CAD, used by the rack layout) | 722.2 | 579.7 | 7.8 |
| Front and back beam undersides | 723.9 | 581.4 | 9.5 |
| Support channel bottoms (tops flush with the beam tops, under the wire) | ~724.7 | ~582.2 | ~10.3 |
| Wire deck underside (assumed sitting on the beam tops) | ~810.4 | ~667.9 | ~96.0 |

Clearances:
- Under the beams: ~1.7 mm to the tallest top part, ~5.5 mm to the panel surface.
- Under the support channels: ~2.5 mm to the tallest top part (clips ~3.3), ~6.3 mm to the panel surface.
- Between beams and channels (open wire): ~92 mm from the panel surface to the wire underside. If the deck sits in a beam step instead of on top, subtract the step depth.
- Supersedes the 2026-11-27 estimate (~90 mm frame top to wire underside, ~82 above the panel, channel depth unknown).

Layout: the left channel runs front to back about 125 mm in from the Voron's left side (rack: ~7.5 in = 190 mm from the rack's left end; Voron body from 65 mm). The other channels (36 and 64.5 in) are past the Voron. The PTFE feed slot is ~107 mm from the left channel's edge, so it's clear.

Rules:
- Nothing may stand on the top panel under a beam or channel (only ~2-3 mm spare over the clips).
- The top panel can't be lifted off in place; slide the printer forward on the shelf first.
- The rack is not modelled in Fusion; these numbers are the CAD record.

## PTFE feed through the top panel (rack thread, the builder approved 2026-11-28 23:29Z)
- Concept artifact: (private build plan) Each PTFE runs one fixed length from tool to drybox. The tubes rise through the top-panel slot and the wire deck, pass through a fixed curved sleeve (R50) to horizontal, and make a rolling U-loop (R50, about 140 mm travel) in a tray on the wire deck, ending at a 9-port ECAS04 anchor plate. Boxes: Sterilite 20 qt along the back of the deck.
- Slot position (rack coords): about 313 mm from the shelf's left end and 276 mm back from the shelf front. That's about printer Y 200 (shelf front = printer Y -76) and X about 235-245 (depends on whether "Voron body from 65 mm" means the side clips or the frame face). Roughly over the frame centre.
- That's 107 mm from the left wire-deck channel's edge. It's far from the Z chain loop (Y 471..496) and the CPAP elbow (Y 456..521). Real geometry is to follow from the rack thread.
- SUPERSEDED 2026-11-29 00:22Z (the builder rejected the 50 mm bends): loop tray geometry (drybox thread, 2026-11-28 23:54Z; for a future rack model, no printer change). The tray sits on the wire deck above the Voron. Its slot end is over the feed slot (313 mm from the rack's left end, 276 mm back) and it runs 400 mm toward +X. It is 64 mm wide outside (82 at the joint flanges) and 170 mm tall. Tubes rise vertically through the deck at the slot end. STEPs: build/drybox/cad/loop/ (tray A, tray B, 9-port anchor at tray-local x0 z134). Sterilite 20 qt boxes (inside 305x219x244) sit beside it, 2 or 3 of them. The direction along the rack is tentative until the builder answers about the wire deck openings.
- SUPERSEDED 2026-11-30 (see the 2026-11-30 layout below): deck-top layout (drybox thread, 2026-11-29 00:22Z, tentative until the builder sends the lid shape and answers about 2020 stock; no printer change). Rack coords: x from the rack's left end, d = depth from the front edge, z above the wire top.
  - Buffer box: x 272..354, d 60..408, z 0..458. Tubes enter at d 276 in one row along x (68 mm) and leave the top-back at z 425 heading back. STEPs: build/drybox/cad/buffer/ (buffer_box_assembly.step; local x0 = slot centre x 313, local y0 = d 60).
  - Boxes: Sterilite 20 qt, about 410 x 286 x 276 outside, at d 316..602. x starts at 365, 795 and 1225 for 3 boxes, or 365 and 795 for 2. They slide out forward, so keep d 0..316 clear in front of them.
  - Overhead 2020 beam: z ~410..430, d ~540, from x ~313 to past the last box, on 2 posts. Tubes drop from it into lid ports.
  - Overhead FIRM (drybox thread, 2026-11-29 01:04Z): beam 2020 x 1440, centre d 546, z 410..430, x 276..1716. Posts 2020 x 392 at x 292 and 1700, d 546, on 120 mm square feet. Buffer exit at z 428. Turn plate about x 275..475, d 410..590, z 417..433. STEPs: build/drybox/cad/overhead/overhead_assembly.step (rack coords) and cad/buffer/buffer_box_assembly.step (local: add x 313, d 60).
- CURRENT deck-top layout (drybox thread, 2026-11-30 03:11Z). the builder kept the centre slot (card 03:07Z), and his width rule says the dryboxes may go only a little past the Voron and must stay clear of the Qidi and P1S feed systems. Rack coords as above. The Voron with panels spans x 68..637, and the Qidi starts at about x 705.
  - Buffer box: unchanged at x 311..394, d 20..428, z 0..518, exit z 488 heading back. STEP cad/buffer/buffer_box_assembly.step (local: add x 352.5, d 20).
  - Box 1 (T0-T3) at x 15..301 and box 2 (T4-T7) at x 410..696 (moved 2026-11-30 15:06Z; lane gaps ~10 and ~16 mm; buffer feet now within the comb width, buffer x 311.5..393.5), both d 192..602, 276 tall. They are Sterilite 20 qt turned long side front to back, and slide out forward over d 0..192.
  - Lid port lines at x ~236 and ~475 (the edges facing the buffer), ports at d ~287 / 360 / 433 / 506, z ~285. Free PTFE drops of about 0.5 m from the buffer exit, with ~150 mm slack. Hole 8 (T8) is unused or capped, and T8 stays hand-swapped.
  - The beam, posts, turn plate and ribbon clips are gone, and overhead_assembly.step is superseded. Nothing sits over the Qidi.
  - Open: do the rack's corner uprights stick up above the wire deck? That matters for box 1's slide-out (asked the builder 2026-11-30).
