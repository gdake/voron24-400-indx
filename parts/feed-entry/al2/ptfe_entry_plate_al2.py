"""PTFE entry plate for a 2.0 mm aluminium top panel (CAD hub, 2026-12-01). OCP only.
Variant of ../ptfe_entry_plate.py (3 mm acrylic two-plate clamp). With a stiff aluminium panel one printed plate is
enough: it sits on top, a tongue fills the slot, and 2x M3 screw into tapped holes in the panel. Nothing hangs below
the panel's inner face, so the X-chain ceiling under the plate goes from 368.4 to 371.4 above the PEI (+20 bed).
Printer position: slot centre printer X 202, Y 200. Hole i (T0 leftmost) at printer X 170 + 8 i.
Local frame: X along the row, Y front-back, Z up, Z0 = aluminium top face (printer Z 573.9; panel 571.9..573.9).
  plate   Z 0 .. 5  (printer 573.9 .. 578.9), M3 counterbores 1 mm deep -> SHCS head tops at 580.9 (= old plate top)
  tongue  Z -1.9 .. 0 inside the 80 x 14 slot (stops 0.1 above the inner face), chamber-side flares cut into it
Hardware: 2x M3x6 SHCS into M3 threads tapped in the panel (2.5 mm holes): 4 mm plate + 2 mm panel, tip flush
with the inner face. Fallback: 3.4 mm panel holes + M3x8 + plain M3 nut inside (nut bottom printer 569.5).
Usage: python ptfe_entry_plate_al2.py OUTDIR
"""
import sys, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeCone
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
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

N = 9; PITCH = 8.0; HOLE_R = 2.5; FLARE_R = 3.75
HX = [(i - (N - 1)/2)*PITCH for i in range(N)]       # -32 .. 32
PL_W, PL_H, PL_R = 104.0, 28.0, 4.0
BOLT_X = 46.0; M3_CLR = 1.7; CB_R, CB_D = 3.25, 1.0   # SHCS head 5.5 -> 6.5 counterbore, 1 mm deep
AL = 2.0
SLOT_W, SLOT_H = 80.0, 14.0                          # panel cut
TONGUE_W, TONGUE_H = SLOT_W - 0.6, SLOT_H - 0.6      # 0.3 mm per side
TONGUE_BOT = -AL + 0.1
T_TOP = 5.0
TAP_R = 1.25                                         # 2.5 mm tap drill for M3

def plate():
    z0, z1 = 0.0, T_TOP
    b = rrect(PL_W, PL_H, PL_R, z0, z1)
    b = U(b, obround(TONGUE_W, TONGUE_H, TONGUE_BOT, z0 + 0.01))
    f = FLARE_R - HOLE_R
    for x in HX:
        b = C(b, cylZ(x, 0, HOLE_R, TONGUE_BOT - 1, z1 + 1))
        b = C(b, coneZ(x, 0, HOLE_R, FLARE_R + 0.01, z1 - f, z1 + 0.01))                    # top flare 45 deg
        b = C(b, coneZ(x, 0, FLARE_R + 0.01, HOLE_R, TONGUE_BOT - 0.01, TONGUE_BOT + f))    # chamber-side flare
    for s in (-1, 1):
        b = C(b, cylZ(s*BOLT_X, 0, M3_CLR, z0 - 1, z1 + 1))
        b = C(b, cylZ(s*BOLT_X, 0, CB_R, z1 - CB_D, z1 + 1))
    b = C(b, coneZ(-40.0, 9.0, 0.01, 1.5, z1 - 0.8, z1 + 0.01))                             # T0-end marker dimple
    return b

def panel_cut():   # for the panel DXF / Fusion: obround slot + 2 tap holes, Z -2..0
    b = obround(SLOT_W, SLOT_H, -AL, 0)
    for s in (-1, 1): b = U(b, cylZ(s*BOLT_X, 0, TAP_R, -AL, 0))
    return b

def save(shape, name):
    w = STEPControl_Writer(); w.Transfer(shape, STEPControl_AsIs); w.Write(f'{OUT}/{name}.step')
    BRepMesh_IncrementalMesh(shape, 0.03, False, 0.2, True); s = StlAPI_Writer(); s.Write(shape, f'{OUT}/{name}.stl')

def report(shape, name):
    bb = Bnd_Box(); BRepBndLib.Add_s(shape, bb); x0, y0, z0, x1, y1, z1 = bb.Get()
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(shape, g)
    print(f'{name}: X {x0:.2f}..{x1:.2f} Y {y0:.2f}..{y1:.2f} Z {z0:.2f}..{z1:.2f} (printer Z {573.9+z0:.2f}..{573.9+z1:.2f}) vol {g.Mass()/1000:.2f} cm3')

if __name__ == '__main__':
    p = plate(); c = panel_cut()
    report(p, 'plate'); report(c, 'panel cut')
    save(p, 'ptfe_entry_plate_al2')
    save(c, 'ptfe_entry_panel_cut_al2')
    print('hole X (local):', HX, ' printer X:', [202 + x for x in HX])
