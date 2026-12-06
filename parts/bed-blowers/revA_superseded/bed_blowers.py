"""Bed blower units (4x 24V 5015, chamber heating) for the Voron 2.4 400 INDX with the 3-piece deck. CAD hub 2026-12-04. OCP only.
Each unit = TRAY (flat 2 mm plate on the end of a bed support, 2x M3x8 flat heads into T-nuts in the support's TOP slot,
blower pocket with a 3 mm rim) + HOOD (plenum: roof + 4 walls, printed roof-down, 2x M3x8 flat heads up through the tray).
The blower lies flat, inlet UP, beside the bed; its outlet butts against an opening in the hood's back wall; the hood
turns the air 90 deg and pushes it out of a 40 x 4.5 slot at deck level, 2 mm from the bed edge, into the gap between the
deck and the heater (worst case 7.5 mm tall). That heats the chamber and keeps the coroplast near chamber temperature.

Model coords (v55): printer = model + 75 in X and Y. Deck / support top Z -38.1. Bed X -82.2..325.0 (RC 12-04).
Front support Y -13.25..6.75, rear 325..345. Units: FL built here; RR = FL rotated 180 deg about (121.4, 165.875);
RL = FL mirrored in Y about Y 165.875; FR = FL mirrored in X about X 121.4.
Blower handedness decides which hoods to print (set R or set L, 2 + 2 hoods; 4 identical trays):
  lay a blower flat, inlet up, outlet pointing away from you. Outlet at the RIGHT end of that side -> set R, LEFT -> set L.
Usage: python bed_blowers.py OUTDIR
"""
import sys, json, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeCone
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Pnt, gp_Ax2, gp_Ax1, gp_Dir, gp_Trsf, gp_Vec
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.TopoDS import TopoDS_Compound
from OCP.BRep import BRep_Builder

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
U = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape()
C = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
def box(x0, y0, z0, x1, y1, z1): return BRepPrimAPI_MakeBox(gp_Pnt(min(x0, x1), min(y0, y1), min(z0, z1)), gp_Pnt(max(x0, x1), max(y0, y1), max(z0, z1))).Shape()
def cylZ(x, y, z0, z1, r): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, z0), gp_Dir(0, 0, 1)), r, z1 - z0).Shape()

# ---------------- references (FL unit, model coords)
XB = -82.2          # bed left edge
YS = 6.75           # front support rear (inboard) face; support top slot centre line Y -3.25
Z0 = -38.1          # deck / support top
CLR = 2.0           # unit to bed edge
T_TRAY, T_WALL, T_ROOF = 2.0, 1.6, 1.5
BW = 52.0           # blower pocket (5015 body 51-51.8 + clearance)
BH = 15.2           # plenum inner height above the tray (blower 15)
RIM_H = 3.0
OPEN_W = 21.5       # outlet opening (5015 outlet ~20.2 wide, flush with one end of its side)
SLOT_OFF, SLOT_L, SLOT_H = 4.0, 40.0, 4.5
CSK = 6.4           # M3 flat head countersink diameter (90 deg)

X1 = XB - CLR                   # -84.2  unit face toward the bed
XP1 = X1 - T_WALL               # -85.8  pocket / plenum inner face, bed side
XP0 = XP1 - BW                  # -137.8 pocket / plenum inner face, outer side
X0 = XP0 - T_WALL               # -139.4 (left units overhang the side rail top by 6.4; fine, rail top is flush)
XM = (X0 + X1) / 2              # -111.8 unit centre line (tray is symmetric about it)
YW = YS + 0.5                   # 7.25   hood back wall (-Y face); blower outlet face butts here
YPI0 = YW + T_WALL              # 8.85
YPI1 = YS + SLOT_OFF + SLOT_L + 1.6   # 52.35
Y1 = YPI1 + T_WALL              # 53.95
YK0 = YW - BW                   # -44.75 pocket rear end
Y0 = YK0 - T_WALL               # -46.35
ZT = Z0 + T_TRAY                # -36.1 tray top
ZR0 = ZT + BH                   # -20.9 roof underside
ZR1 = ZR0 + T_ROOF              # -19.4 unit top
SUPPORT_SCREWS = [(XM - 13.5, -3.25), (XM + 13.5, -3.25)]      # into the support's top slot
HOOD_SCREWS = [(XM - 13.5, YPI1 - 2.0), (XM + 13.5, YPI1 - 2.0)]  # up into bosses on the hood's far wall
SLOT_Y = (YS + SLOT_OFF, YS + SLOT_OFF + SLOT_L)                 # 10.75 .. 50.75

def csk_from_top(s, x, y, ztop, zbot):
    s = C(s, cylZ(x, y, zbot - 1, ztop + 1, 1.7))
    h = (CSK - 3.4) / 2
    return C(s, BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x, y, ztop - h), gp_Dir(0, 0, 1)), 1.7, 1.7 + h + 1, h + 1).Shape())

def csk_from_bottom(s, x, y, zbot, depth):
    s = C(s, cylZ(x, y, zbot - 1, zbot + T_TRAY + 0.01, 1.7))
    h = (CSK - 3.4) / 2
    return C(s, BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x, y, zbot + h), gp_Dir(0, 0, -1)), 1.7, 1.7 + h + 1, h + 1).Shape())

def tray():
    s = box(X0, Y0, Z0, X1, Y1, ZT)
    s = U(s, box(X0, Y0, ZT, X1, YK0, ZT + RIM_H))            # rim behind the blower
    s = U(s, box(X0, YK0, ZT, XP0, YW, ZT + RIM_H))           # outer rim
    s = U(s, box(XP1, YK0, ZT, X1, YW, ZT + RIM_H))           # bed-side rim
    for (x, y) in SUPPORT_SCREWS: s = csk_from_top(s, x, y, ZT, Z0)
    for (x, y) in HOOD_SCREWS: s = csk_from_bottom(s, x, y, Z0, T_TRAY)
    return s

def hood(opening_end):
    """opening_end 'bed' = outlet opening at the bed-side end of the back wall (variant A), 'outer' = far end (variant B)."""
    s = box(X0, YW, ZR0, X1, Y1, ZR1)                         # roof
    s = U(s, box(X0, YW, ZT, X1, YPI0, ZR0))                  # back wall
    s = U(s, box(X0, YPI1, ZT, X1, Y1, ZR0))                  # far wall
    s = U(s, box(X0, YW, ZT, XP0, Y1, ZR0))                   # outer wall
    s = U(s, box(XP1, YW, ZT, X1, Y1, ZR0))                   # bed-side wall
    for (x, y) in HOOD_SCREWS:                                # 6 x 4 bosses on the far wall, M3 self-tap pilot 2.6
        s = U(s, box(x - 3, YPI1 - 4.0, ZT, x + 3, YPI1, ZR0))
        s = C(s, cylZ(x, y, ZT - 1, ZT + 9.0, 1.3))
    xo = (XP1 - OPEN_W, XP1) if opening_end == 'bed' else (XP0, XP0 + OPEN_W)
    s = C(s, box(xo[0], YW - 1, ZT - 1, xo[1], YPI0 + 1, ZR0))           # outlet opening, full inner height
    s = C(s, box(XP1 - 1, SLOT_Y[0], ZT - 1, X1 + 1, SLOT_Y[1], ZT + SLOT_H))  # jet slot at deck level
    return s

def blower_env():
    return box(XP0 + 0.25, YK0 + 0.25, ZT, XP1 - 0.25, YW, ZT + 15.0)

def trsf_shape(s, t): return BRepBuilderAPI_Transform(s, t, True).Shape()
def mirror_x(s):   # about X = 121.4 (bed centre line)
    t = gp_Trsf(); t.SetMirror(gp_Ax2(gp_Pnt(121.4, 0, 0), gp_Dir(1, 0, 0))); return trsf_shape(s, t)
def mirror_y(s):   # about Y = 165.875 (midway between the supports' top-slot lines)
    t = gp_Trsf(); t.SetMirror(gp_Ax2(gp_Pnt(0, 165.875, 0), gp_Dir(0, 1, 0))); return trsf_shape(s, t)
def rot180(s):
    t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(121.4, 165.875, 0), gp_Dir(0, 0, 1)), math.pi); return trsf_shape(s, t)
PLACE = {'FL': lambda s: s, 'RR': rot180, 'RL': mirror_y, 'FR': mirror_x}

def bbox(s):
    b = Bnd_Box(); BRepBndLib.Add_s(s, b); return [round(v, 2) for v in b.Get()]
def vol(s):
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(s, g); return g.Mass()
def write_step(shapes, path):
    bld = BRep_Builder(); comp = TopoDS_Compound(); bld.MakeCompound(comp)
    for s in shapes: bld.Add(comp, s)
    w = STEPControl_Writer(); w.Transfer(comp, STEPControl_AsIs); w.Write(path)
def write_stl(s, path):
    BRepMesh_IncrementalMesh(s, 0.05, False, 0.2, True); w = StlAPI_Writer(); w.Write(s, path)
def to_print(s, flip):
    """Move to the print bed: min corner at the origin; flip=True turns it roof-down (rotate 180 deg about X)."""
    if flip:
        t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), math.pi); s = trsf_shape(s, t)
    b = bbox(s); t = gp_Trsf(); t.SetTranslation(gp_Vec(-b[0], -b[1], -b[2])); return trsf_shape(s, t)

if __name__ == '__main__':
    T = tray(); HA = hood('bed'); HB = hood('outer'); BL = blower_env()
    # which hood goes where (FL frame variants, then placed)
    SETS = {'R': {'FL': HA, 'RR': HA, 'RL': HB, 'FR': HB},     # RL/FR use the mirrored B (outer end in their own frame)
            'L': {'FL': HB, 'RR': HB, 'RL': HA, 'FR': HA}}
    rep = {'unit_FL_bbox': bbox(U(T, HA)), 'top_Z': ZR1, 'slot_Y_FL': SLOT_Y, 'slot_Z': (ZT, ZT + SLOT_H),
           'support_screws_FL': SUPPORT_SCREWS, 'tray_g_ABS': round(vol(T) * 1.05e-3, 1), 'hood_g_ABS': round(vol(HA) * 1.05e-3, 1)}
    asm = []
    for pos, f in PLACE.items():
        placed = [f(T), f(SETS['R'][pos]), f(BL)]
        asm += placed
        rep[f'{pos}_bbox'] = bbox(U(placed[0], placed[1]))
    write_step(asm, f'{OUT}/bed_blowers_placed_v55_model_coords.step')
    write_step([T], f'{OUT}/BB_tray_x4.step'); write_stl(to_print(T, False), f'{OUT}/BB_tray_x4.stl')
    # hoods in print orientation (roof down). Mirrored hoods are distinct parts.
    hoods = {'set_R_hood_FL_RR_x2': HA, 'set_R_hood_RL_FR_x2': mirror_y(HB),
             'set_L_hood_FL_RR_x2': HB, 'set_L_hood_RL_FR_x2': mirror_y(HA)}
    for n, h in hoods.items():
        write_step([h], f'{OUT}/BB_{n}.step'); write_stl(to_print(h, True), f'{OUT}/BB_{n}.stl')
    # deck lead holes (one per unit, outside the tray's rear corner), deck u = X + 133, v = Y + 93
    hole_fl = (-100.0, Y0 - 4.65)   # inboard of the Z-belt cover (RC 12-04)
    holes = {}
    for pos, f in PLACE.items():
        p = f(cylZ(hole_fl[0], hole_fl[1], -45, -38, 3.0)); b = bbox(p)
        cx, cy = (b[0] + b[3]) / 2, (b[1] + b[4]) / 2
        holes[pos] = {'model_XY': (round(cx, 2), round(cy, 2)), 'deck_uv': (round(cx + 133, 2), round(cy + 93, 2))}
    rep['deck_lead_holes_D6'] = holes
    json.dump(rep, open(f'{OUT}/bed_blowers_report.json', 'w'), indent=1)
    print(json.dumps(rep, indent=1))
