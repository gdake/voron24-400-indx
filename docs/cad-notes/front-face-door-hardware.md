# Front-face door hardware (printer coords, from the resized stock model)

Front face is Y -38.0. My resize carried the stock 250 doors and handles over rigidly, without stretching them. The door widths, handle X positions and middle-hinge Z below are corrected to stock relations for the 400.

## 1. Frame-mounted door hardware

Each part uses 1x M3x8 SHCS into a hammerhead T-nut in the front-face slot.

| Part | Screw X | Screw Z |
|---|---|---|
| door_hinge_x6, left bottom / mid / top | -68.0 | -25.0 / 256.9* / 539.0 |
| door_hinge_x6, right bottom / mid / top | 472.0 | -25.0 / 256.9* / 539.0 |
| Door Latch (magnet catch), bottom | 202.0 | -48.0 (bottom extrusion face) |
| Door Latch, top | 202.0 | 562.0 (top extrusion face) |

\*The model has the middle hinge at 157.0, carried over from the 250's door centre. Stock places it at the door centre, which is 256.9 on the 400.

- Hinge bodies: X -78..-51 (left) and 455..482 (right), 40 mm tall, centred on each screw, standing 7 mm proud (Y -45..-38). They're stuck to the door with 1 mm VHB.
- Latches: X 179..225, 10 mm tall, Y -44.9..-31.9 (6.9 mm proud), with 2x 3x6 magnets at X 190.5 and 213.5.

## 2. Doors

- 3 mm panel at Y -41..-38, Z -44.6..558.4. No foam is modeled on the doors.
- Stock 400 widths: left X -64.5..202.0, right 202.0..468.5 (266.5 each, meeting at the centre like stock).
- Handles (printed, with a 3x6 magnet) sit at the inner edges: bottom Z -58..-31, top Z 544..572, 40.6 wide, 8 mm proud of the panel.

## 3. Other parts at or on the front-face zone

- **Z Belt Cover A/B:** X -78..-32 and 436..482, Z -42..-35. It sticks 0.4 mm in front of the face (Y -38.4), over the vertical's face. Check the buffer's bottom-corner pieces against it.
- **Mini12864 LCD Case Hinge:** on the bottom extrusion at X 186..218, Z -67..-42. It gets replaced by the 7in mount (skirt thread).
- **Front skirts:** their top lip sits under the bottom extrusion (Y -38..-18, top Z -57.1), behind the face. The buffer will stand 27 mm proud of the skirts.
- **Side-panel corner and midspan clips** (X -88..-78 and 482..492) and **top-panel corner and midspan clips** (Z 571.9..578.9): on the side and top faces, flush to Y -38, so the buffer doesn't cover them.
- LDO front drive frames and bed-support corners are behind the face.
- No other T-nut screws are in the front face.
