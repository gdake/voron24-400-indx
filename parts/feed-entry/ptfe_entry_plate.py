"""PTFE entry plate for the Voron 2.4 400 top panel (CAD hub, 2026-11-29). OCP only.
Two printed plates clamp the 3 mm top-panel acrylic around an 80 x 14 obround slot. The 9 PTFE tubes (4 mm OD) slide
through 9 flared 5.0 mm holes at 8 mm pitch in one row along printer X, matching the drybox buffer's entry comb.
Printer position: slot centre printer X 202, Y 200 (model X 127, Y 125). Hole i (T0 leftmost) at printer X 170 + 8 i.
Local frame: X along the row, Y front-back, Z up, Z0 = acrylic top face (printer Z 575.9).
  top plate     Z 0 .. 5     (outside, on the acrylic)
  acrylic       Z -3 .. 0
  bottom plate  Z -7 .. -3   (inside) + obround tongue up into the slot to Z -0.2
Hardware: 2x M3x12 SHCS (heads on top) + 2x M3 hex nuts trapped in the bottom plate.
Usage: python ptfe_entry_plate.py OUTDIR
"""
import sys, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeCone, BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir, gp_Vec
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
U = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape()
C = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
def box(x0, y0, z0, x1, y1, z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0, y0, z0), gp_Pnt(x1, y1, z1)).Shape()
def cylZ(x, y, r, z0, z1): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, z0), gp_Dir(0, 0, 1)), r, z1 - z0).Shape()
def coneZ(x, y, r0, r1, z0, z1): return BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x, y, z0), gp_Dir(0, 0, 1)), r0, r1, z1 - z0).Shape()
def rrect(w, h, r, z0, z1):
    s = U(box(-w/2 + r, -h/2, z0, w/2 - r, h/2, z1), box(-w/2, -h/2 + r, z0, w/2, h/2 - r, z1))
    for sx in (-1, 1):
        for sy in (-1, 1): s = U(s, cylZ(sx*(w/2 - r), sy*(h/2 - r), r, z0, z1))
    return s
def obround(w, h, z0, z1): return rrect(w, h, h/2 - 1e-3, z0, z1)
def hexZ(x, y, af, z0, z1):
    R = af/math.sqrt(3); p = BRepBuilderAPI_MakePolygon()
    for k in range(6):
        a = math.radians(30 + 60*k); p.Add(gp_Pnt(x + R*math.cos(a), y + R*math.sin(a), z0))
    p.Close(); return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(p.Wire()).Face(), gp_Vec(0, 0, z1 - z0)).Shape()

N = 9; PITCH = 8.0; HOLE_R = 2.5; FLARE_R = 3.75     # 5.0 holes, 45 deg flare to 7.5 (0.5 web between flares)
HX = [(i - (N - 1)/2)*PITCH for i in range(N)]       # -32 .. 32
PL_W, PL_H, PL_R = 104.0, 28.0, 4.0
BOLT_X = 46.0; M3 = 1.7; NUT_AF = 5.8; NUT_D = 2.5
ACR = 3.0
SLOT_W, SLOT_H = 80.0, 14.0                          # acrylic cut
TONGUE_W, TONGUE_H = SLOT_W - 0.6, SLOT_H - 0.6      # 0.3 mm per side
T_TOP, T_BOT = 5.0, 4.0

def top_plate():
    z0, z1 = 0.0, T_TOP
    b = rrect(PL_W, PL_H, PL_R, z0, z1)
    for x in HX:
        b = C(b, cylZ(x, 0, HOLE_R, z0 - 1, z1 + 1))
        f = FLARE_R - HOLE_R
        b = C(b, coneZ(x, 0, HOLE_R, FLARE_R + 0.01, z1 - f, z1 + 0.01))        # top flare 45 deg
        b = C(b, coneZ(x, 0, HOLE_R + 0.5 + 0.01, HOLE_R, z0 - 0.01, z0 + 0.5))  # 0.5 chamfer underneath
    for s in (-1, 1): b = C(b, cylZ(s*BOLT_X, 0, M3, z0 - 1, z1 + 1))
    b = C(b, coneZ(-40.0, 9.0, 0.01, 1.5, z1 - 0.8, z1 + 0.01))                 # T0-end marker dimple (left)
    return b

def bottom_plate():
    z0, z1 = -ACR - T_BOT, -ACR
    b = rrect(PL_W, PL_H, PL_R, z0, z1)
    b = U(b, obround(TONGUE_W, TONGUE_H, z1 - 0.01, -0.2))
    for x in HX:
        b = C(b, cylZ(x, 0, HOLE_R, z0 - 1, 1))
        f = FLARE_R - HOLE_R
        b = C(b, coneZ(x, 0, FLARE_R + 0.01, HOLE_R, z0 - 0.01, z0 + f))        # bottom flare 45 deg (chamber side)
        b = C(b, coneZ(x, 0, HOLE_R, HOLE_R + 0.5 + 0.01, -0.7, -0.2 + 0.01))    # 0.5 chamfer on the tongue top
    for s in (-1, 1):
        b = C(b, cylZ(s*BOLT_X, 0, M3, z0 - 1, z1 + 1))
        b = C(b, hexZ(s*BOLT_X, 0, NUT_AF, z0 - 0.01, z0 + NUT_D))
    return b

def acrylic_cut():   # for the panel DXF / Fusion: obround slot + 2 bolt holes, Z -3..0
    b = obround(SLOT_W, SLOT_H, -ACR, 0)
    for s in (-1, 1): b = U(b, cylZ(s*BOLT_X, 0, 1.7, -ACR, 0))
    return b

def save(shape, name):
    w = STEPControl_Writer(); w.Transfer(shape, STEPControl_AsIs); w.Write(f'{OUT}/{name}.step')
    BRepMesh_IncrementalMesh(shape, 0.03, False, 0.2, True); s = StlAPI_Writer(); s.Write(shape, f'{OUT}/{name}.stl')

if __name__ == '__main__':
    save(top_plate(), 'ptfe_entry_top_plate')
    save(bottom_plate(), 'ptfe_entry_bottom_plate')
    save(acrylic_cut(), 'ptfe_entry_acrylic_cut_volume')
    print('hole X (local):', HX, ' printer X:', [202 + x for x in HX])
