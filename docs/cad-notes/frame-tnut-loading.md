# Frame T-nuts to load now (non-panel), CAD hub 2026-12-01

These are fixings that land in FRAME extrusion slots: the 4 verticals, the 8 horizontals and the 2 left-right bed supports. Panel nuts are listed separately by the panels thread. Positions are printer coords: X = left to right, Y = front to back, Z = up.

This list comes from the design notes, checked against a Fusion v55 scan of every T-nut and screw in a frame slot (data: the desktop PC C:\c\voron-cad\checks\frame_fixings_grouped.json).

Already fitted, so nothing to load: Z rails (8x M3 per vertical, inner faces), Z drives (M5 in the bottom faces), top Z idlers/tensioners (Fysetc), bed hold-down screws (bed supports' top slots).

**Slide-in nuts can't pass each other in a slot.** Exact positions don't matter, but load each slot face in the left-to-right (or front-to-back) order given.

How to read it:
- **Load now** means slide-in, before the joint closes.
- **Later OK** means the part is designed for hammerhead/roll-in nuts, or it's light enough for M3 roll-in.

## Bottom extrusions

| Extrusion / face | Count | Size | For | Where | When |
|---|---|---|---|---|---|
| Bottom-left, TOP face | 4 (+1 spare) | M5 | bed-raise corner brackets (2 per bed support) | X -68, beside the front support (Y ~50 and ~93) and the rear support (Y ~390 and ~430) | Load now. These save buying drop-ins. The raise size is not final, but spares do no harm. |
| Bottom-right, TOP face | 4 (+1 spare) | M5 | same | X 472, same Y | Load now |
| Bottom-rear, TOP face | 1 (+1 spare) | M5 | CPAP riser base tab | X ~157 | Load now |
| Bottom-rear, FRONT (inner) face | 2 | M5 | CPAP blower cradle | X 82.6 and 112.6 | Load now |
| Bottom-rear, FRONT (inner) face | 2 | M5 | Z-chain lower-end 2020 offcut (rear rail to rear bed support; not designed yet) | X ~295-320 | Load now (spares) |
| Bottom-rear, FRONT (inner) face | 1 | M5 | frame earth bond (ring lug + star washer) | anywhere in X ~0-60 (bay, left of the cradle) | Load now |
| Bottom-front, BOTTOM face | 2 | M5 | 7in screen mount top tab | X 172 and 232 | Load now |
| Bottom-front, FRONT face | 6 | M3 | door buffer | X -20 / 70 / 130 / 274 / 334 / 424 | Later OK (designed for hammerhead) |
| Bottom-front, BOTTOM face | 4 | M3 | front skirts a + b (2 each; M3 screws up into the slot) | X ~32, 57 / ~347, 372 | Load now. Order in this slot, left to right: M3, M3, M5 (screen), M5 (screen), M3, M3 |
| Bottom-rear, BOTTOM face | 6 | M3 | rear skirts | X ~32, 78, 174, 230, 326, 372 | Load now |
| Bottom-left / bottom-right, BOTTOM face | 2 + 1 each | 2x M3 + 1x M5 | side skirts a/b (M3) + middle fan support (M5) | M3 at Y ~49 and ~435, M5 at Y ~244 | Load now. Order front to back: M3, M5, M3 |
| Bottom-front / bottom-rear, TOP face | 2 each | M3 | Z belt covers (if not fitted yet) | X -48 and 452 | Load now if the covers aren't on |
| Bottom L / R / rear / front, INNER face | 3 / 3 / 3 / 2 | M3 | deck edge clips (not designed yet) | L/R at Y 150 / 250 / 330; rear at X 100 / 250 / 360; front at X -40 / 430 | Later OK. I'll design the clips for M3 roll-in. |

## Bed supports (front and rear, left-right)

These come out anyway for the bed raise, so their ends are open then. Load them at that point if not today.

| Face | Count | Size | For | Where |
|---|---|---|---|---|
| BOTTOM face, front support | 5 | M5 | deck screws (some may already be in) | X -40 / 60 / 200 / 300 / 440 |
| BOTTOM face, rear support | 5 | M5 | deck screws | X -40 / 100 / 180 / 300 / 375 |
| FRONT + BACK faces, each support | 2 + 2 | M5 | bed-raise corner brackets | X -48 and 452 (one per end on each face) |
| REAR face, rear support | 2 | M5 | Z-chain offcut | X ~295-320 |
| Inner faces (front support's back face, rear support's front face) | 2 + 2 | M3 | bed fans (mount not designed yet) | spares, X ~100 and ~300 |

## Top extrusions

| Extrusion / face | Count | Size | For | Where | When |
|---|---|---|---|---|---|
| Top-rear, BOTTOM face | 2 (+1 spare) | M5 | CPAP riser down-elbow | X ~150 and ~164 | Load now |
| Top-left, OUTER (left) face | 1 | M5 | Pi box top pad, through the side panel | Y ~429 | Load now (shares the slot with panel nuts) |
| Top-front, FRONT face | 6 | M3 | door buffer | X -20 / 70 / 130 / 274 / 334 / 424 | Later OK |
| Top-front BOTTOM face + top-left INNER face, near the front-left corner | 2 + 2 | M3 | webcam bracket (design waits on the builder's calipers) | X ~-40..0 / Y ~-20..20 | Later OK (roll-in) |
| Top-left INNER or BOTTOM face | 2 | M3 | Link Cable clips from the side hole forward | Y ~300-490 | Later OK (roll-in) |
| Top-rear INNER face | 1 | M3 | chamber_top thermistor T0 | anywhere | Later OK |

## Verticals

| Vertical / face | Count | Size | For | Where | When |
|---|---|---|---|---|---|
| Rear-left, OUTER (left) face | 2 | M5 | Pi box ears, through the side panel | Z ~382 and ~517 (Y 512) | Load now. This is the same slot as the side-panel bolt row, so keep panel nuts off those two heights. |
| Front-left and front-right, FRONT face | 6 + 6 | M3 | door buffer | Z 20 / 110 / 190 / 330 / 410 / 500 | Later OK |
| Any vertical, inner face, mid height | 1 | M3 | chamber_low thermistor T1 | Z ~100-200 | Later OK |

## Stock pre-loads in the Voron CAD that this build doesn't use
The stock model also carries spare nuts with no part attached, and nothing in this build needs them:
- Bottom-front and bottom-rear TOP faces: M5 at X ~54 / 201 / 350 (stock front-to-back bed frame).
- Bottom-rear INNER face: 2x M5.
- Top-rear OUTER face: 2x M5.
Skip them, or count them as spares.

## Not in frame slots (no frame nuts needed)
- Dock rail and its end brackets: on the LDO front drive frames (gantry).
- Door hinges and latches: into the door buffer's heat inserts.
- Exhaust plate and hood: screwed to the right side panel only.
- Y-chain fixed bracket E, F1/F2/F3, X chain, festoon clip and Z-chain upper parts: all on the gantry.
- DIN rails, Wagos, PSUs and the SSR: on the deck.
- Power inlet: in the skirt.

## Rule of thumb
Load 1-2 spare slide-in M3 in every slot face you open that will be closed off afterwards, plus a spare M5 next to each M5 group. Spare nuts cost nothing; a missing one means opening the frame again.
