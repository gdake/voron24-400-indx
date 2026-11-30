"""Printed end pieces for a JFLO J15BF.1.15 (15x15) drag chain, for the Voron Z (bed) chain.
the builder has no JFLO end brackets, so these replace them. Each end bolts flat to a 2020 extrusion face
with two M5 bolts + T-nuts (spaced along the slot), and the chain clips on.
  female end: takes the chain's PIN end (side plates with 6.15 mm holes)
  male end:   takes the chain's HOLE end (6 mm pins on the outside of its side plates)
Link data (the builder, calipers, 2026-11-24): pin 5.99, hole 6.08, pin-end outer width 19.10-19.18,
hole-end inner width 19.25, side plates 2.0 (hole end) / 1.85 (pin end), link outer 23.5 W x ~20 H.
Run: python jflo15_chain_ends.py -> STEP + STL. Print in ASA/ABS/PETG, flange flat on the bed.
"""
import cadquery as cq

H = 20.0          # link height (bending direction)
R = H / 2         # rounded end radius around the pin/hole
PLATE = 2.0       # side plate thickness
FLOOR = 4.0       # floor of the U behind the joint
LEN = 24.0        # joint centre to flange face
FL_T = 4.0        # flange thickness
FL_H = 20.0       # flange height below the chain (one 2020 face)
M5 = 5.5          # M5 clearance
BOLT_DY = 14.0    # bolt spacing along the extrusion slot
FL_W = 26.0       # flange width (along the extrusion)

def body(inner_w):
    outer = inner_w + 2 * PLATE
    plate = (cq.Workplane("XZ").center(0, R).circle(R).extrude(PLATE)
             .union(cq.Workplane("XZ").center(LEN / 2, R).rect(LEN, H).extrude(PLATE)))
    left = plate.translate((0, -inner_w / 2, 0))                 # XZ extrudes toward -Y
    right = plate.translate((0, inner_w / 2 + PLATE, 0))
    b = left.union(right)
    b = b.union(cq.Workplane("XY").box(LEN - R, outer, FLOOR, centered=False).translate((R, -outer / 2, 0)))
    fl = cq.Workplane("XY").box(FL_T, FL_W, FL_H + FLOOR, centered=False).translate((LEN, -FL_W / 2, -FL_H))
    for y in (-BOLT_DY / 2, BOLT_DY / 2):
        fl = fl.cut(cq.Workplane("YZ").workplane(offset=LEN - 1).center(y, -FL_H / 2).circle(M5 / 2).extrude(FL_T + 2))
    b = b.union(fl)
    # small fillet-like gusset under the floor so the flange doesn't snap off
    g = cq.Workplane("XZ").polyline([(LEN, 0), (LEN, -12), (LEN - 12, 0)]).close().extrude(outer).translate((0, outer / 2, 0))
    return b.union(g), outer

def female():
    b, outer = body(19.30)                       # chain pin end (19.10-19.18 outside) fits inside
    hole = cq.Workplane("XZ").center(0, R).circle(6.15 / 2).extrude(outer + 2).translate((0, outer / 2 + 1, 0))
    return b.cut(hole)

def male():
    b, outer = body(19.25 - 2 * PLATE - 0.25)    # sits inside the chain hole end (19.25 inside)
    pin_len = 2.0                                # through the 2.0 mm chain side plate
    for s in (-1, 1):
        y0 = s * outer / 2
        p = cq.Workplane("XZ").center(0, R).circle(5.85 / 2).extrude(pin_len)
        p = p.translate((0, y0 + (0 if s < 0 else pin_len), 0))
        b = b.union(p)
    return b

if __name__ == "__main__":
    for name, part in (("jflo15_end_female", female()), ("jflo15_end_male", male())):
        cq.exporters.export(part, f"{name}.step")
        cq.exporters.export(part, f"{name}.stl")
        bb = part.val().BoundingBox()
        print(name, round(bb.xlen, 2), round(bb.ylen, 2), round(bb.zlen, 2))
