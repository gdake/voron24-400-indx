"""CPAP board carrier (BTT Universal Turbo Kit boards) under the rear bed support. CAD hub 2026-12-05. OCP only.

A 3 mm plate screwed up into the rear bed support's BOTTOM slot (2x M3x8 flat head + M3 T-nuts, countersunk flush on
the underside). Both boards hang under it, component side DOWN, on 5 mm standoffs (self-tapping):
  adapter (black, lever terminals) at the front, M3 holes D3.1 on 29.9 square   -> 4x M3x6
  driver  (blue, WS2403DY01V04) at the back, M2 holes D2.1 on 35.95 x 45.88     -> 4x M2x6
Both hole patterns are symmetric, so either board can be turned 180 deg (the adapter 90 deg too) to suit its cables.
the builder's heights 12-05: adapter levers 16.25 below its PCB face (PCB 1.6), driver cap 9.7 below its face (PCB 1.5).
16.7 mm gap between the boards leaves room for the driver's right-angle 8-pin plug on either end.

Model coords (v55, printer = model + 75 in X/Y). Rear support Y 325..345, Z -58.1..-38.1 (bottom slot centre Y 335).
Space kept from bay v6.3/v6.4: X -51.4..-11.4 (3 mm from the CPAP cradle ring at X -8.4), Y >= 320 (LV channel ends
at 318). Rear deck clip on the support's rear face at u 77 (X -66..-46) bottoms at Z -55.1: the plate stays below -58.1.
Usage: python cpap_board_carrier.py OUTDIR
"""
import sys, json, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeCone, BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform, BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace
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

X0, X1 = -51.4, -11.4
Y0, Y1 = 320.0, 424.0
ZP1 = -58.1                 # plate top = support bottom face
T = 3.0
ZP0 = ZP1 - T               # -61.1 plate underside
SO_H = 5.0                  # standoffs (solder-side pins)
ZB = ZP0 - SO_H             # -66.1 boards' back (solder side)
XC = (X0 + X1) / 2          # -31.4
SUP_SCREWS = [(XC - 13.5, 335.0), (XC + 13.5, 335.0)]
CSK = 6.4
# adapter (front): 38 x 38, holes 29.9 square
ADP = dict(c=(XC, Y0 + 19.0), size=(38.0, 38.0), holes=29.9, pcb=1.6, comp=16.25, so_r=3.3, pilot=1.3)
# driver (back): 40.2 x 49.3, holes 35.95 (X) x 45.88 (Y)
DRV = dict(c=(XC, Y1 - 49.3 / 2), size=(40.2, 49.3), holes=(35.95, 45.88), pcb=1.5, comp=9.7, so_r=2.6, pilot=0.85)

def holes(b):
    h = b['holes']; hx, hy = (h, h) if not isinstance(h, tuple) else h
    cx, cy = b['c']; return [(cx + sx * hx / 2, cy + sy * hy / 2) for sx in (-1, 1) for sy in (-1, 1)]

def prism_xy(pts, z0, z1):
    poly = BRepBuilderAPI_MakePolygon()
    for (x, y) in pts: poly.Add(gp_Pnt(x, y, z0))
    poly.Close()
    return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(poly.Wire()).Face(), gp_Vec(0, 0, z1 - z0)).Shape()

def carrier():
    s = box(X0, Y0, ZP0, X1, Y1, ZP1)
    for b in (ADP, DRV):
        for (x, y) in holes(b):
            s = U(s, cylZ(x, y, ZB, ZP0 + 0.01, b['so_r']))
            s = C(s, cylZ(x, y, ZB - 1, ZP0 + 2.0, b['pilot']))          # pilot through the standoff + 2 into the plate
    for (x, y) in SUP_SCREWS:                                             # countersunk from the underside
        s = C(s, cylZ(x, y, ZP0 - 1, ZP1 + 1, 1.7))
        h = (CSK - 3.4) / 2
        s = C(s, BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x, y, ZP0 + h), gp_Dir(0, 0, -1)), 1.7, 1.7 + h + 1, h + 1).Shape())
    for yy in (Y0 + 45.0, Y1 - 12.0):                                     # zip-tie slots along both long edges
        for xx in (X0 + 2.5, X1 - 2.5):
            s = C(s, box(xx - 1.2, yy - 2.0, ZP0 - 1, xx + 1.2, yy + 2.0, ZP1 + 1))
    # raised arrow on the underside pointing to the FRONT of the printer (-Y)
    ax, ay = XC, Y0 + 45.0
    s = U(s, prism_xy([(ax, ay - 5), (ax + 4, ay + 1), (ax + 1.2, ay + 1), (ax + 1.2, ay + 5), (ax - 1.2, ay + 5), (ax - 1.2, ay + 1), (ax - 4, ay + 1)], ZP0 - 0.6, ZP0 + 0.01))
    return s

def board_env(b):
    (cx, cy), (w, l) = b['c'], b['size']
    s = box(cx - w / 2, cy - l / 2, ZB - b['pcb'], cx + w / 2, cy + l / 2, ZB)
    return U(s, box(cx - w / 2 + 1, cy - l / 2 + 1, ZB - b['pcb'] - b['comp'], cx + w / 2 - 1, cy + l / 2 - 1, ZB - b['pcb']))

def bbox(s):
    b = Bnd_Box(); BRepBndLib.Add_s(s, b); return [round(v, 2) for v in b.Get()]
def vol(s):
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(s, g); return g.Mass()

if __name__ == '__main__':
    S = carrier(); A = board_env(ADP); D = board_env(DRV)
    bld = BRep_Builder(); comp = TopoDS_Compound(); bld.MakeCompound(comp)
    for x in (S, A, D): bld.Add(comp, x)
    w = STEPControl_Writer(); w.Transfer(comp, STEPControl_AsIs); w.Write(f'{OUT}/cpap_board_carrier_placed_v55_model_coords.step')
    w = STEPControl_Writer(); w.Transfer(S, STEPControl_AsIs); w.Write(f'{OUT}/cpap_board_carrier.step')
    t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), math.pi)          # standoffs up for printing
    P = BRepBuilderAPI_Transform(S, t, True).Shape(); b = bbox(P)
    t2 = gp_Trsf(); t2.SetTranslation(gp_Vec(-b[0], -b[1], -b[2])); P = BRepBuilderAPI_Transform(P, t2, True).Shape()
    BRepMesh_IncrementalMesh(P, 0.05, False, 0.2, True); StlAPI_Writer().Write(P, f'{OUT}/cpap_board_carrier.stl')
    rep = {'carrier_bbox': bbox(S), 'adapter_env_bbox': bbox(A), 'driver_env_bbox': bbox(D),
           'adapter_holes': [[round(x, 2), round(y, 2)] for x, y in holes(ADP)],
           'driver_holes': [[round(x, 2), round(y, 2)] for x, y in holes(DRV)],
           'support_screws': SUP_SCREWS, 'gap_between_boards': round((DRV['c'][1] - DRV['size'][1] / 2) - (ADP['c'][1] + ADP['size'][1] / 2), 2),
           'g_ABS': round(vol(S) * 1.05e-3, 1)}
    json.dump(rep, open(f'{OUT}/cpap_board_carrier_report.json', 'w'), indent=1); print(json.dumps(rep, indent=1))
