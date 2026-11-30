# Exhaust port: 120 mm fan to a 4-inch duct, Voron 2.4 back panel

Draft 1, 2026-11-24, for the builder's **Noctua NF-F12 industrialPPC, 12V 0.3 A** (120 x 120 x 25 mm). FAN2 (PD12) on the **12V** jumper.

Files: `exhaust_port_120mm_4in.stl/.step` (box), `exhaust_port_inner_clamp_ring.stl/.step` (inside the chamber), `exhaust_port.py` (parametric source, OCP/OpenCascade), `exhaust_port_preview.png`.

## Size
- **108 mm deep behind the back panel** (fits the builder's 4.5 in = 114 mm). Minimum room about 110 mm from the panel's outer face, or from anything that sticks out further.
- 134 mm wide. 227 mm tall overall (14 mm bottom tabs, 153 mm box, 50 mm collar, top tabs to +60 mm above the box).
- Collar: vertical, 100 mm OD, 94 mm ID, 50 mm tall, retaining bead 8 mm below the top. Takes 4-inch duct (about 102 mm ID) and a clamp.

## How it goes together
1. Back panel cut-out: **116 mm round hole**, plus **4 x 4.5 mm holes on a 105 mm square** around it (the fan pattern). Drill the 2 bottom tab holes (4.5 mm) and the 2 top tab slots' bolt holes once the box is positioned.
2. Inside the chamber, the clamp ring. Outside, the fan, airflow **out of the chamber** (the label side of a Noctua faces the airflow exit). 4x **M4x40** bolts through ring + ACM + fan corners, nyloc nuts on the fan side.
3. Put a strip of 3 mm foam tape around the box's panel-side edge. Slide the box over the fan.
4. **Top tabs:** slotted for M5. Position the box so the slots sit over the **top rear frame extrusion**, and bolt through the ACM into M5 T-nuts. The slots allow about 25 mm of height adjustment. **Bottom tabs:** M4 bolt through tab + ACM, washer and nut on the chamber side.
5. Fan lead out through the 8 mm hole in the side wall, 2-pin plug, down the rear frame to FAN2.
6. Duct on the collar with a clamp (turn the clamp screw sideways). Backdraft damper and blast gate in the vertical run above, at or above the printer's top edge, gate slide pointing sideways along the wall.

## Printing
ASA or ABS, 4 walls, 25% infill. Print upright as modelled (panel face vertical, collar up) with **supports under the top plate**. Tree supports work well. The clamp ring prints flat.

## Before printing, check on the real printer
- Where the top rear extrusion sits relative to the back panel, so the top slots land on it (box placement in plan §5c). If the box ends up lower, extend `TAB_H` in `exhaust_port.py`, or use a vertical extrusion and rotate the tabs.
- That nothing on the back of the printer (CPAP hood, umbilical, panel clips) overlaps the 134 mm footprint.
- That the 116 mm hole clears the inside of the chamber (nothing in the chamber moves through the 4 mm ring zone near the back panel).

## Variant B: side exit (if the shelf covers the gap behind the printer)

`exhaust_port_120mm_4in_SIDE_EXIT.stl/.step` (source `exhaust_port_side_exit.py`, preview `exhaust_port_side_exit_preview.png`). Same fan mounting, clamp ring and tabs. The box is 136 mm tall, and the 4-inch collar points horizontally toward the printer's right side. Overall X span is −67 to +117, Z −14 to 196, and depth is still 108 mm. With the box at X 311..445 (CAD frame), the collar ends at about X 495, past the frame's right edge (482), so the duct can turn up beside the printer instead of behind it.
