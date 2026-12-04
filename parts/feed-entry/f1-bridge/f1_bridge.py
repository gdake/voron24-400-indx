"""F1 chain bridge for the LEFT ChaoticLab V2.0 XY joint (Voron 2.4 400 INDX, route B), CAD hub 2026-12-03. OCP only.
Two 0.125 in (3.175 mm) 5052 aluminium parts:
  F1a base  : flat plate on the joint's top plate, clamped by the joint's own 2 beam screws A and B,
              swapped to M5x12 flat heads (countersunk flush). 4x M3 tapped holes for the tower.
  F1b tower : Z-bent plate. Foot bolts to the base (4x M3x6 SHCS), web carries F2 (Y chain moving end)
              on its outboard face (4x M3x8 flat heads from the inboard face, countersunk flush, into inserts in F2),
              top flange carries F3 (X chain fixed end, 2x M3x8 flat heads from below, flush, into inserts in F3).
BEAM FRAME (all numbers below): origin = X beam left end, beam top face, beam Y centre.
  X' = printer X + 38 (+X' inboard), Y' + toward the rear, Z' up. v55 model: X' = x + 113, Y' = y - 183, Z' = z - 87.7.
Joint facts (the builder 12-03 + photo, +-1 mm for photo values): screw A (6.3, 0), B (21.9, 0), joint top plate top Z' 3.1,
arm inboard end C X' 27.85, beam slot bottom 6.7 below beam top. Joint dogbone M3 heads (flush flat heads in the photo)
at (-8.6,-3.3), (-10.5,-16.9), (6.8,-15.7), (3.4,-29.9); the base gets clearance holes over them as insurance.
Heights kept from the checked v55 model: web X' 5.075..8.25 (inboard face 8.25 as v55), web top / F3 bottom Z' 109.7.
Usage: python f1_bridge.py OUTDIR
"""
import sys, math, json
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeCone, BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut, BRepAlgoAPI_Common
from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge, BRepBuilderAPI_MakeWire, BRepBuilderAPI_MakeFace, BRepBuilderAPI_Transform
from OCP.GC import GC_MakeArcOfCircle
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir, gp_Trsf, gp_Vec
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
from OCP.TopoDS import TopoDS_Compound
from OCP.BRep import BRep_Builder

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
U = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape()
C = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
I = lambda a, b: BRepAlgoAPI_Common(a, b).Shape()
def box(x0, y0, z0, x1, y1, z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0, y0, z0), gp_Pnt(x1, y1, z1)).Shape()
def cylZ(x, y, z0, z1, r): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, z0), gp_Dir(0, 0, 1)), r, z1 - z0).Shape()
def cylY(x, z, y0, y1, r): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y0, z), gp_Dir(0, 1, 0)), r, y1 - y0).Shape()
def cylX(y, z, x0, x1, r): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x0, y, z), gp_Dir(1, 0, 0)), r, x1 - x0).Shape()

# ---------------- parameters
T = 3.175                       # 0.125 in 5052-H32
RI = 3.2                        # inside bend radius used in the model (the shop sets the real one)
Z_JT = 3.1                      # joint top plate top
ZB0, ZB1 = Z_JT, Z_JT + T       # base plate 3.1 .. 6.275
A, B = (6.3, 0.0), (21.9, 0.0)  # joint beam screws (M5x12 flat heads)
HEADS = [(-8.6, -3.3), (-10.5, -16.9), (6.8, -15.7), (3.4, -29.9)]
HEAD_CLR = 4.0                  # radius of the insurance clearance holes (heads are Ø5.5 at most)
TAPS = [(-13.0, -10.0), (-5.5, -10.0), (-5.5, -26.0), (-13.0, -26.0)]   # M3 tapped in base / Ø3.4 in tower foot
# base outline (CCW), corner radii
BASE = [(-17.0, -36.0), (3.0, -36.0), (3.0, -7.6), (28.0, -7.6), (28.0, 8.7), (-17.0, 8.7)]   # arm end 28.0: 2 mm to the INDX PCB cover at head X 0
R_CONVEX, R_CONCAVE = 2.0, 1.5
# tower
WEB_IN = 8.25; WEB_OUT = WEB_IN - T              # 5.075
FOOT_X0 = -17.0
Z_TOP = 109.7                                    # flange top = F3 bottom (v55)
FL_X1 = 23.0                                     # flange inboard end
TY0, TY1 = -36.0, 4.0                            # tower width (Y')
FL_Y0 = -25.0                                    # flange starts here (F3 spans Y' -25..10); relief below
F2_HOLES = [(y, z) for y in (-3.0, -13.5) for z in (74.3, 86.3)]   # Ø3.4 through web, F2 inserts (clear of the rear notch)
NOTCH = (-1.5, 36.0, 69.5)                                          # web rear edge cut back to Y' -1.5 over Z' 36..69.5: CPAP rear-run tube at the rear stop
F3_HOLES = [(18.5, -20.0), (18.5, -1.0)]                            # Ø3.4 through flange, F3 inserts
CSK_M5 = 10.2                                                        # A/B countersink top diameter (M5 flat head ~10)
CSK_M3 = 6.3                                                         # F2 and F3 holes: countersunk for M3 flat heads

# derived bend geometry
BOT_C = (WEB_OUT - RI, ZB1 + T + RI)             # (1.875, 12.65): foot bend centre (concave side up/outboard)
TOP_C = (WEB_IN + RI, Z_TOP - T - RI)            # (11.45, 103.325): flange bend centre (concave side down/inboard)
RO = RI + T

def rounded_poly_face(pts, rad_fn, z):
    """Planar face at height z from a CCW polygon with per-corner fillet radii."""
    n = len(pts); segs = []
    def unit(a, b):
        d = math.hypot(b[0]-a[0], b[1]-a[1]); return ((b[0]-a[0])/d, (b[1]-a[1])/d)
    tp = []
    for i in range(n):
        p0, p1, p2 = pts[i-1], pts[i], pts[(i+1) % n]
        u1, u2 = unit(p1, p0), unit(p1, p2)
        ang = math.acos(max(-1, min(1, u1[0]*u2[0] + u1[1]*u2[1])))
        r = rad_fn(i, p0, p1, p2); d = r / math.tan(ang/2)
        a = (p1[0] + u1[0]*d, p1[1] + u1[1]*d); b = (p1[0] + u2[0]*d, p1[1] + u2[1]*d)
        bis = (u1[0]+u2[0], u1[1]+u2[1]); bl = math.hypot(*bis); bis = (bis[0]/bl, bis[1]/bl)
        h = math.hypot(d, r) - r
        m = (p1[0] + bis[0]*h, p1[1] + bis[1]*h)   # arc midpoint (on the bisector)
        tp.append((a, m, b))
    w = BRepBuilderAPI_MakeWire()
    for i in range(n):
        a, m, b = tp[i]
        w.Add(BRepBuilderAPI_MakeEdge(GC_MakeArcOfCircle(gp_Pnt(a[0], a[1], z), gp_Pnt(m[0], m[1], z), gp_Pnt(b[0], b[1], z)).Value()).Edge())
        nb = tp[(i+1) % n][0]
        w.Add(BRepBuilderAPI_MakeEdge(gp_Pnt(b[0], b[1], z), gp_Pnt(nb[0], nb[1], z)).Edge())
    return BRepBuilderAPI_MakeFace(w.Wire()).Face()

def is_concave(p0, p1, p2):
    return (p1[0]-p0[0])*(p2[1]-p1[1]) - (p1[1]-p0[1])*(p2[0]-p1[0]) < 0

def base():
    f = rounded_poly_face(BASE, lambda i, a, b, c: R_CONCAVE if is_concave(a, b, c) else R_CONVEX, ZB0)
    s = BRepPrimAPI_MakePrism(f, gp_Vec(0, 0, T)).Shape()
    for (x, y) in (A, B):   # M5 flat head: Ø5.5 through, 90 deg countersink (CSK_M5) at the top face
        s = C(s, cylZ(x, y, ZB0 - 1, ZB1 + 1, 2.75))
        hcs = CSK_M5 / 2 - 2.75     # countersink depth to Ø5.5
        s = C(s, BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x, y, ZB1 - hcs), gp_Dir(0, 0, 1)), 2.75, 2.75 + hcs + 1, hcs + 1).Shape())
    for (x, y) in HEADS:
        if x > 5: continue    # (6.8,-15.7) sits under the tower bend, outside the base (bend clears it by > 3 mm)
        s = C(s, cylZ(x, y, ZB0 - 1, ZB1 + 1, HEAD_CLR))
    for (x, y) in TAPS:     # M3 tap drill Ø2.5 (order as tapped M3x0.5 if the shop offers it)
        s = C(s, cylZ(x, y, ZB0 - 1, ZB1 + 1, 1.25))
    return s

def quarter_ring(cx, cz, x_side, z_side, y0, y1):
    """90 deg ring sector (RI..RO) about a Y axis at (cx, cz), in the quadrant given by x_side, z_side = +-1."""
    ring = C(cylY(cx, cz, y0, y1, RO), cylY(cx, cz, y0 - 1, y1 + 1, RI))
    qx = (cx, cx + x_side*(RO + 1)); qz = (cz, cz + z_side*(RO + 1))
    return I(ring, box(min(qx), y0 - 1, min(qz), max(qx), y1 + 1, max(qz)))

def tower():
    y0, y1 = TY0, TY1
    s = box(FOOT_X0, y0, ZB1, BOT_C[0], y1, ZB1 + T)                       # foot
    s = U(s, quarter_ring(BOT_C[0], BOT_C[1], +1, -1, y0, y1))              # foot bend
    s = U(s, box(WEB_OUT, y0, BOT_C[1], WEB_IN, y1, TOP_C[1]))              # web
    s = U(s, quarter_ring(TOP_C[0], TOP_C[1], -1, +1, y0, y1))              # flange bend
    s = U(s, box(TOP_C[0], y0, Z_TOP - T, FL_X1, y1, Z_TOP))                # flange
    s = C(s, box(-50, y0 - 5, 100.0, 50, FL_Y0, 130))                       # flange only over Y' -25..4 (relief to Z' 100)
    s = C(s, box(-50, NOTCH[0], NOTCH[1], 50, y1 + 5, NOTCH[2]))             # rear-edge notch for the CPAP rear-run tube
    for (x, y) in TAPS:
        s = C(s, cylZ(x, y, ZB1 - 1, ZB1 + T + 1, 1.7))
    # M3 flat-head countersinks (90 deg, D6.3) so no screw head sticks out on the head side or under F3
    hcs = (CSK_M3 - 3.4) / 2
    for (y, z) in F2_HOLES:     # screws from the inboard face into inserts in F2
        s = C(s, cylX(y, z, WEB_OUT - 1, WEB_IN + 1, 1.7))
        s = C(s, BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(WEB_IN - hcs, y, z), gp_Dir(1, 0, 0)), 1.7, 1.7 + hcs + 1, hcs + 1).Shape())
    for (x, y) in F3_HOLES:     # screws from below into inserts in F3
        s = C(s, cylZ(x, y, Z_TOP - T - 1, Z_TOP + 1, 1.7))
        s = C(s, BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x, y, Z_TOP - T + hcs), gp_Dir(0, 0, -1)), 1.7, 1.7 + hcs + 1, hcs + 1).Shape())
    # round the free corners: foot outboard corners and flange inboard corners (vertical / horizontal edges)
    mk = BRepFilletAPI_MakeFillet(s); n = 0; seen = set()
    ex = TopExp_Explorer(s, TopAbs_EDGE)
    while ex.More():
        e = TopoDS.Edge_s(ex.Current()); bb = Bnd_Box(); BRepBndLib.Add_s(e, bb)
        x0, yy0, z0, x1, yy1, z1 = bb.Get()
        key = tuple(round(v, 2) for v in (x0, yy0, z0, x1, yy1, z1))
        if key in seen: ex.Next(); continue
        seen.add(key)
        if abs(x1 - x0) < 1e-3 and abs(yy1 - yy0) < 1e-3 and abs(z1 - z0 - T) < 1e-2:    # vertical edge, length T
            if abs(x0 - FOOT_X0) < 0.05 and (abs(yy0 - y0) < 0.05 or abs(yy0 - y1) < 0.05):
                mk.Add(3.0, e); n += 1
            if abs(x0 - FL_X1) < 0.05 and (abs(yy0 - FL_Y0) < 0.05 or abs(yy0 - y1) < 0.05):
                mk.Add(2.0, e); n += 1
        ex.Next()
    assert n == 4, n
    return mk.Shape()

def bb(s):
    b = Bnd_Box(); BRepBndLib.Add_s(s, b); return [round(v, 3) for v in b.Get()]
def vol(s):
    p = GProp_GProps(); BRepGProp.VolumeProperties_s(s, p); return p.Mass()
def save(s, name):
    w = STEPControl_Writer(); w.Transfer(s, STEPControl_AsIs); w.Write(f'{OUT}/{name}.step')
    BRepMesh_IncrementalMesh(s, 0.03, False, 0.2, True); StlAPI_Writer().Write(s, f'{OUT}/{name}.stl')
def to_model(s):   # beam frame -> v55 model frame
    t = gp_Trsf(); t.SetTranslation(gp_Vec(-113.0, 183.0, 87.7)); return BRepBuilderAPI_Transform(s, t, True).Shape()

def flat_length():
    K = 0.44
    ba = math.pi/2 * (RI + K*T)
    foot = BOT_C[0] - FOOT_X0; web = TOP_C[1] - BOT_C[1]; fl = FL_X1 - TOP_C[0]
    return foot + ba + web + ba + fl, dict(foot=foot, bend=ba, web=web, flange=fl)

if __name__ == '__main__':
    b, t = base(), tower()
    clash = vol(I(b, t))
    save(b, 'F1a_base_plate'); save(t, 'F1b_tower')
    comp = TopoDS_Compound(); bld = BRep_Builder(); bld.MakeCompound(comp)
    bld.Add(comp, to_model(b)); bld.Add(comp, to_model(t))
    w = STEPControl_Writer(); w.Transfer(comp, STEPControl_AsIs); w.Write(f'{OUT}/F1_assembly_v55_model_coords.step')
    L, parts = flat_length()
    rep = dict(base_bbox=bb(b), tower_bbox=bb(t), base_vol=round(vol(b), 1), tower_vol=round(vol(t), 1),
               base_tower_overlap=round(clash, 4), tower_flat_length_K044=round(L, 1), flat_parts=parts,
               mass_g=round((vol(b) + vol(t)) * 2.68e-3, 1))
    json.dump(rep, open(f'{OUT}/f1_report.json', 'w'), indent=1); print(json.dumps(rep, indent=1))
