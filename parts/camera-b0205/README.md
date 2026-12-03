# Front-left chamber camera: Arducam B0205 case + bracket (CAD hub, 2026-12-02)

Board: Arducam UC-A53 Rev.E (B0205), 38 x 38 x 1.62, 4 holes D2.6 on a 34.0 square. The lens stands 23.1 mm proud of the board front. The 4-pin USB JST sits flush at one LED-free edge and the plug goes in parallel to the board. Measurements are the builder's calipers and photos (2026-12-02).

**Before fitting: reflow the 6 IR LEDs down flush to the board (8.5 mm tall), one at a time with a quick touch of the iron. Trim their leads flush on the back.** With the LEDs left at 24.5 mm the camera would cap prints at about 329 mm.

## Placement (from the Fusion corner study, 2026-12-02, read-only)
- Front upper left, hung from the BOTTOM slot of the top-front 2020. Lens pointing 76.4 deg below horizontal, toward the bed centre (azimuth 31 deg), roll 240 deg. The USB plug edge points outboard (toward the left frame).
- Case + lens box, printer coords: X -24..37, Y -12..34, Z 526.5..569.9. That's 2.0 mm under the flush 2 mm aluminium top, 5.6 from the front 2020's inner face, and 6.2 from the FL Z idler's M5 head.
- Whole plate in view (worst corner 0.50 of the half-angle).
- **Height: the camera allows prints to about 363 mm above the PEI (+20 bed).** The head's own CPAP duct top, under the camera, sets that. It's above the 327.6 rear-right idler limit and the 351.4 top-right 2020 limit, and 5 mm under the 368.4 entry-plate ceiling.

## Parts (ABS/ASA)
| Part | File | Print |
|---|---|---|
| Shell | b0205_case_shell.stl | Front face down, no supports. About 12.5 cm3. |
| Cover | b0205_case_cover.stl | Flat face down, lip up. About 4.7 cm3. |
| Bracket | b0205_bracket.stl | As exported: the tab bottom is the bed (Z 0), no supports. About 9.3 cm3. |

## Hardware
- 4x M2.5x8 screws: board to the shell posts, through the board holes from the back (self-tap into the posts).
- 2x M2.5x6 screws: cover to the shell, at the two corner columns on the IR-wire side.
- 2x M3 heat-set inserts (Voron M3x5x4): press into the bracket's plate from the case-facing side.
- 2x M3x6 SHCS: from inside the case, through the shell's front-facing wall, into the bracket inserts. **Use M3x6, not longer:** the tip ends flush with the plate, which sits 1.8 mm from the extrusion face.
- 2x M3x10 BHCS + 2x M3 roll-in T-nuts in the top-front 2020's BOTTOM slot, at printer X -9 and X 25 (Y -28).

## Assembly
1. Reflow the LEDs flush and trim their leads (see above).
2. Press the 2 M3 inserts into the bracket.
3. Drop the board into the shell, lens through the big hole, LEDs under the two slots, light sensor (green disc) under the small round window. Screw it down with 4x M2.5x8 from the back.
4. Plug in the USB cable. The plug sits in the side pocket and the cable leaves through the slot in the pocket's end wall. Tuck the red/blue IR-cut wire loop into the space on the opposite side.
5. Screw the bracket on: 2x M3x6 from inside the case (the heads sit behind the board, beside the plug pocket).
6. Fit the cover with 2x M2.5x6.
7. Roll 2 M3 T-nuts into the bottom slot of the top-front 2020 near printer X -9 and X 25. Bolt the bracket tab up into them with 2x M3x10, so the bracket's flat face bears against the extrusion's inner face.
8. Route the USB cable flat toward the left frame (about 34 mm), then rear along the top-left 2020's inner face to the Link side-panel hole (printer Y 491, Z 520). That's about 0.57 m to the hole, so a cable of about 0.8 m or more reaches the Pi. **Label the cable at both ends.**

## Files
- b0205_case.py: the OCP script (parameters at the top, regenerate with `python b0205_case.py OUTDIR`).
- b0205_camera_PLACED_model_coords.step: shell, cover, bracket and a board/lens stand-in, placed in the Fusion model frame (model = printer - 75 in X and Y), for adding to Fusion when it's free.

## Estimated from photos (check at fit-up)
LED window positions, the light-sensor position (x -12.4, y -1.2 from the board centre) and the lens-holder height (about 8 mm) are photo estimates. The windows are generous. If something binds, tell the CAD thread.
