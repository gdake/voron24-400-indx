"""Custom front door buffer for the Voron 2.4 400 INDX (CadQuery, parametric). Idea after DraftShift DoorBuffer V2.

A printed picture frame, 20 mm wide (matches the 2020 faces) and DEPTH deep, bolted to the front face of the
front extrusions. The stock printed door hinges and magnet latches move onto it, so the doors close DEPTH mm further
forward and the gantry-mounted dock rail can move forward by the same amount.

Printer coordinates (CAD hub, build/cad-model/notes/front-face-door-hardware.md):
  front face Y -38 (exact); frame X -78..482, Z -58.1..571.9; verticals X -78..-58 / 462..482;
  top extrusion Z 551.9..571.9, bottom Z -58.1..-38.1.
  hinge screws X -68 / 472 at Z -25, 256.9, 539; latch screws X 202 at Z -48 and 562.
  Z belt covers stick 0.4 mm proud at X -78..-32 / 436..482, Z -42..-35 -> relief on the back face.

DEPTH: default 27. Final = 64 - m, m = straightedge on the front vertical faces to the nozzle at the front hard stop
(the builder measures, build stage 5b). Rail brackets use the same value.

Pieces (print front face DOWN, rib up, no supports; each fits a 256 mm bed):
  4 corner Ls (arms 180 along X, 210 along Z, +10 lap), 2 horizontal middles (top / bottom), 2 vertical middles.
  Joints are in-plane half-laps (outer/inner half of the strip width), 10 mm long, so nothing overhangs. Every piece has its own screws, so the frame is carried by the extrusions.
Hardware: M3x10 SHCS + M3 hammerhead T-nut at each mount hole (24), M3 heat inserts: 6 hinge + 2 latch on the
front face (8 deep, with pockets for the stock hinge/latch slot keys), 2 optional on the bottom underside at X 160 / 245.
"""
import cadquery as cq

DEPTH = 27.0
W = 20.0
Y0 = -38.0                         # extrusion front face (back face of the buffer)
XL, XR = -78.0, 482.0
ZB, ZT = -58.1, 571.9
XJ = (102.0, 302.0)                # horizontal joints (clear of latch 202 and screen inserts 160/245)
ZJ = (151.9, 361.9)                # vertical joints (clear of hinges -25 / 256.9 / 539)
LAP = 10.0

INSERT_D, INSERT_L = 4.0, 6.0      # screen inserts (underside)
HW_INSERT_L = 8.0                  # hinge/latch inserts: 8 deep so M3x8 (4 mm engagement) or M3x10 (6 mm) both fit
# Stock printed door hardware keys (CAD hub, measured from the Voron STEP bodies 2026-11-27):
#   door_hinge_x6: 2 keys 5.8 x 5.8 x 6.0 deep, centres +/-9.9 along the slot from the screw
#   Door Latch:    2 keys 6.0 (across) x 12.4 (along) x 6.0 deep, centres +/-16.7 along the slot
HINGE_KEY = (6.4, 6.4, 9.9)        # pocket across, along, centre offset
LATCH_KEY = (6.4, 13.0, 16.7)
KEY_DEPTH = 6.3
HINGES = [(x, z) for x in (-68.0, 472.0) for z in (-25.0, 256.9, 539.0)]
LATCHES = [(202.0, -48.0), (202.0, 562.0)]
SCREEN_INSERTS = [160.0, 245.0]    # underside of bottom strip, at mid depth
MOUNT_V = [20.0, 110.0, 190.0, 330.0, 410.0, 500.0]          # Z on both verticals (X -68 / 472)
MOUNT_H = [-20.0, 70.0, 130.0, 274.0, 334.0, 424.0]          # X on top + bottom strips
CB_D, THRU_D, SEAT = 6.5, 3.4, 5.0  # counterbore from the front, 5 mm under the head (+1.5 rib)
RIB_W, RIB_H = 5.6, 1.5

YF = Y0 - DEPTH                    # front (door) face


def box(x0, x1, z0, z1, y0=YF, y1=Y0):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def frame_region(x0, x1, z0, z1):
    """Solid buffer material inside the given XZ window (frame ring only)."""
    ring = box(XL, XR, ZB, ZT).cut(box(XL + W, XR - W, ZB + W, ZT - W))
    return ring.intersect(box(x0, x1, z0, z1, YF - 1, Y0 + 1))


def lap(x0, x1, z0, z1, outer):
    """In-plane half-lap: the OUTER half of the 20 mm strip width (toward the frame edge) or the INNER half,
    full depth, so every piece prints flat with no overhang."""
    h = W / 2
    ob = box(XL, XR, ZB, ZT).cut(box(XL + h, XR - h, ZB + h, ZT - h))
    band = ob if outer else box(XL, XR, ZB, ZT).cut(box(XL + W, XR - W, ZB + W, ZT - W)).cut(ob)
    return band.intersect(box(x0, x1, z0, z1, YF - 1, Y0 + 1))


def add(p, q):
    return p.union(q) if q.solids().vals() else p


def features(p, x0, x1, z0, z1):
    """Ribs, holes, inserts and reliefs that fall inside this piece's window."""
    inside = lambda x, z: x0 - LAP <= x <= x1 + LAP and z0 - LAP <= z <= z1 + LAP
    # slot ribs on the back face (into the 2020 front slots)
    for xc in (XL + W / 2, XR - W / 2):
        p = add(p, box(xc - RIB_W / 2, xc + RIB_W / 2, ZB + 2, ZT - 2, Y0, Y0 + RIB_H)
                .intersect(box(x0 - LAP, x1 + LAP, z0 - LAP, z1 + LAP, Y0 - 1, Y0 + 2)))
    for zc in (ZB + W / 2, ZT - W / 2):
        p = add(p, box(XL + W + 2, XR - W - 2, zc - RIB_W / 2, zc + RIB_W / 2, Y0, Y0 + RIB_H)
                .intersect(box(x0 - LAP, x1 + LAP, z0 - LAP, z1 + LAP, Y0 - 1, Y0 + 2)))
    # Z belt cover relief (1 mm) on the back face at the bottom corners
    for a, b in ((-79.0, -31.0), (435.0, 483.0)):
        p = p.cut(box(a, b, -43.0, -34.0, Y0 - 1.0, Y0 + RIB_H + 0.1))
    # mount holes (Y direction), counterbored from the front face
    holes = [(XL + W / 2, z) for z in MOUNT_V] + [(XR - W / 2, z) for z in MOUNT_V] + \
            [(x, ZB + W / 2) for x in MOUNT_H] + [(x, ZT - W / 2) for x in MOUNT_H]
    for x, z in holes:
        if inside(x, z):
            p = p.cut(cq.Workplane("XZ", origin=(0, Y0 + RIB_H + 0.1, 0)).center(x, z).circle(THRU_D / 2)
                      .extrude(DEPTH + RIB_H + 1))
            p = p.cut(cq.Workplane("XZ", origin=(0, Y0 - SEAT, 0)).center(x, z).circle(CB_D / 2)
                      .extrude(DEPTH))
    # hinge + latch heat inserts in the front face, plus pockets for the hardware's slot keys
    for pts, key, vertical in ((HINGES, HINGE_KEY, True), (LATCHES, LATCH_KEY, False)):
        for x, z in pts:
            if not inside(x, z):
                continue
            p = p.cut(cq.Workplane("XZ", origin=(0, YF + HW_INSERT_L, 0)).center(x, z).circle(INSERT_D / 2)
                      .extrude(HW_INSERT_L + 0.5))
            across, along, off = key
            for sgn in (-1, 1):
                if vertical:      # hinges on the verticals: slot runs along Z
                    p = p.cut(box(x - across / 2, x + across / 2, z + sgn * off - along / 2, z + sgn * off + along / 2,
                                  YF - 0.1, YF + KEY_DEPTH))
                else:             # latches on the top/bottom strips: slot runs along X
                    p = p.cut(box(x + sgn * off - along / 2, x + sgn * off + along / 2, z - across / 2, z + across / 2,
                                  YF - 0.1, YF + KEY_DEPTH))
    # screen-bracket inserts in the bottom underside
    for x in SCREEN_INSERTS:
        if inside(x, ZB + 1):
            p = p.cut(cq.Workplane("XY").workplane(offset=ZB - 0.5).center(x, Y0 - DEPTH / 2)
                      .circle(INSERT_D / 2).extrude(INSERT_L + 0.5))
    return p


def piece(x0, x1, z0, z1, ends):
    """ends: list of (axis, value, side) joints. side='lo' means the joint is at the low end of this window.
    The corner pieces carry the OUTER half of the lap, the middles the INNER half."""
    p = frame_region(x0, x1, z0, z1)
    norib = []
    for axis, v, side, back in ends:
        if axis == "x":
            span = (v, v + LAP) if side == "hi" else (v - LAP, v)
            cutspan = (v - LAP, v) if side == "hi" else (v, v + LAP)
            zz = (z0, z1)
            p = p.union(lap(*span, *zz, back).intersect(frame_region(*span, *zz)))
            p = p.cut(lap(*cutspan, *zz, not back))
            norib.append(box(v - LAP, v + LAP, *zz, Y0 - 0.01, Y0 + 3))
        else:
            span = (v, v + LAP) if side == "hi" else (v - LAP, v)
            cutspan = (v - LAP, v) if side == "hi" else (v, v + LAP)
            xx = (x0, x1)
            p = p.union(lap(*xx, *span, back).intersect(frame_region(*xx, *span)))
            p = p.cut(lap(*xx, *cutspan, not back))
            norib.append(box(*xx, v - LAP, v + LAP, Y0 - 0.01, Y0 + 3))
    p = features(p, x0, x1, z0, z1)
    for c in norib:
        p = p.cut(c)
    return p


def all_pieces():
    P = {}
    P["corner_bottom_left"] = piece(XL, XJ[0], ZB, ZJ[0], [("x", XJ[0], "hi", True), ("z", ZJ[0], "hi", True)])
    P["corner_bottom_right"] = piece(XJ[1], XR, ZB, ZJ[0], [("x", XJ[1], "lo", True), ("z", ZJ[0], "hi", True)])
    P["corner_top_left"] = piece(XL, XJ[0], ZJ[1], ZT, [("x", XJ[0], "hi", True), ("z", ZJ[1], "lo", True)])
    P["corner_top_right"] = piece(XJ[1], XR, ZJ[1], ZT, [("x", XJ[1], "lo", True), ("z", ZJ[1], "lo", True)])
    P["middle_bottom"] = piece(XJ[0], XJ[1], ZB, ZB + W, [("x", XJ[0], "lo", False), ("x", XJ[1], "hi", False)])
    P["middle_top"] = piece(XJ[0], XJ[1], ZT - W, ZT, [("x", XJ[0], "lo", False), ("x", XJ[1], "hi", False)])
    P["middle_left"] = piece(XL, XL + W, ZJ[0], ZJ[1], [("z", ZJ[0], "lo", False), ("z", ZJ[1], "hi", False)])
    P["middle_right"] = piece(XR - W, XR, ZJ[0], ZJ[1], [("z", ZJ[0], "lo", False), ("z", ZJ[1], "hi", False)])
    return P


if __name__ == "__main__":
    import sys
    P = all_pieces()
    asm = None
    for name, p in P.items():
        bb = p.val().BoundingBox()
        print(f"{name:22s}", [round(v, 1) for v in (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax)],
              "vol", round(p.val().Volume() / 1000, 1), "cm3", "solids", len(p.solids().vals()))
        cq.exporters.export(p, f"door_buffer_{int(DEPTH)}_{name}.stl")
        asm = p if asm is None else asm.union(p)
    cq.exporters.export(asm, f"door_buffer_{int(DEPTH)}_assembly.step")
