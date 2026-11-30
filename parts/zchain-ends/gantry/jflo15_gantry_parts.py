"""JFLO 15x15 Z chain: gantry-side parts (CAD thread, 2026-11-28). OCP, reuses the v2 chain interface.
Why: the v2 ends have both M5s along the chain's pin axis, so they only fit a slot that runs front to back
(the bed-support extrusions: that's where the LOWER v2 female end goes). The chain folds left-right in the
~33 mm band between the X beam and the rear gantry extrusion, and that extrusion runs left-right, so the
gantry end needs its bolts along the other axis.

  jflo15_end_male_gantry : v2 male chain interface + a rear tab that lies on TOP of the rear gantry
                           extrusion, 2x M5 (BHCS M5x10 + T-nuts) 14 mm apart ALONG the extrusion slot.
                           Chain points up, centred 24.5 mm in front of the slot centre
                           (printer Y 483.5 with the rear gantry extrusion at Y 498..518).
  jflo15_fixed_leg_guide : plate on top of the rear gantry extrusion with a window the fixed leg slides
                           through (replaces the stock z_chain_guide, which is for 10x15 chain).

End frame (same as v2): joint along Y at x=0, z=10; chain toward -X; flange face x=31 sits on the extrusion top.
Printer: x -> down (Z = top + 31 - x), y -> printer Y (Y = 483.5 + y), z -> printer X (bend direction).
Usage: python jflo15_gantry_parts.py OUTDIR
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v2'))
import jflo15_chain_ends_v2 as v2
from jflo15_chain_ends_v2 import U, C, box, cylX, save
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
v2.OUT = OUT

EXT_Y0, EXT_Y1 = 14.5, 34.5          # rear gantry extrusion top, relative to the chain centre (printer Y 498..518)
SLOT_Y = 24.5                         # its slot centre (printer Y 508)
M5 = 2.75; CB_R = 5.25                # M5 clearance; BHCS head counterbore
TAB_X0 = 21.0                         # tab top (10 mm thick over the extrusion; bolt heads seat at x=25 -> 6 mm clamp)
TAB_Z0, TAB_Z1 = -8.0, 20.0           # tab along the extrusion (28 mm); top flush with the plates' top edges (z=20) so it prints upside down like v2
BOLT_Z = (0.0, 14.0)                  # 2x M5, 14 mm apart along the slot (counterbores stay inside the tab)

def male_gantry():
    b = v2.male(holes=False)
    b = C(b, box(v2.LEN - 17, -16, -21, v2.LEN + v2.FL_T + 1, 16, TAB_Z0))           # trim the v2 side flange (and gusset) to z >= -8
    b = U(b, box(TAB_X0, 9.5, TAB_Z0, v2.LEN + v2.FL_T, EXT_Y1, TAB_Z1))            # tab + web behind the back plate
    b = U(b, box(v2.LEN, -15, TAB_Z0, v2.LEN + v2.FL_T, 15, v2.FLOOR))               # front flange strip back to full width in z
    for z in BOLT_Z:                                                                 # 2x M5 along the slot (printer X)
        b = C(b, cylX(SLOT_Y, z, M5, TAB_X0 - 1, v2.LEN + v2.FL_T + 1))
        b = C(b, cylX(SLOT_Y, z, CB_R, TAB_X0 - 1, v2.LEN))
    for y in (16.5, 32.5):                                                           # zip-tie slots for the motor leads
        b = C(b, box(TAB_X0 - 1, y - 1.25, 5.0, v2.LEN + v2.FL_T + 1, y + 1.25, 9.0))
    return b

# guide frame: X across the chain (printer X, 0 = window centre), Y = printer Y - 483.5, Z up from the extrusion top
G_CLR_X = 0.75; G_CLR_Y = 0.5; G_WALL_X = 4.0; G_FRONT = 3.0; G_T = 10.0; G_CH = 1.5
WIN_X = 10.0 + G_CLR_X                # chain height 20 along X
WIN_Y = 11.75 + G_CLR_Y               # chain width 23.5 along Y; front edge at -15.25 (printer Y 468.25) keeps >3 mm to the X beam (Fusion v28)
def frustum(x0, y0, z0, x1, y1, z1):
    w = []
    for (x, y, z) in ((x0, y0, z0), (x1, y1, z1)):
        p = BRepBuilderAPI_MakePolygon()
        for a, c in ((-x, -y), (x, -y), (x, y), (-x, y)): p.Add(gp_Pnt(a, c, z))
        p.Close(); w.append(p.Wire())
    t = BRepOffsetAPI_ThruSections(True, True); t.AddWire(w[0]); t.AddWire(w[1]); t.Build(); return t.Shape()
def guide():
    xo = WIN_X + G_WALL_X
    g = box(-xo, -WIN_Y - G_FRONT, 0, xo, EXT_Y1, G_T)
    g = C(g, box(-WIN_X, -WIN_Y, -1, WIN_X, WIN_Y, G_T + 1))                         # window
    g = C(g, frustum(WIN_X, WIN_Y, G_T - G_CH, WIN_X + G_CH + 0.01, WIN_Y + G_CH + 0.01, G_T + 0.01))   # entry chamfers
    g = C(g, frustum(WIN_X + G_CH + 0.01, WIN_Y + G_CH + 0.01, -0.01, WIN_X, WIN_Y, G_CH))
    for x in (-10.0, 10.0):                                                          # 2x M5 along the slot, heads seat 6 mm up
        g = C(g, BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, SLOT_Y, -1), gp_Dir(0, 0, 1)), M5, G_T + 2).Shape())
        g = C(g, BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, SLOT_Y, 6.0), gp_Dir(0, 0, 1)), CB_R, G_T).Shape())
    return g

if __name__ == '__main__':
    save(male_gantry(), 'jflo15_end_male_gantry')
    save(guide(), 'jflo15_fixed_leg_guide')
