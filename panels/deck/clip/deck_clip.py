"""Deck ledge clip for the 3-piece coroplast deck (CAD hub 2026-12-04). OCP only.
Bolts into the inner SIDE slot of a 2020 (frame rail or bed support) with an M3x8 button head + M3 T-nut; two pads stick
out 10 mm under the panel edge with their tops 4.3 mm below the extrusion top, so the 4.3 mm coroplast sits flush.
A key in the slot opening sets the height. The pads are split so the screw head passes between them (hex key goes in
horizontally from the bay side, under the deck).
Local frame: x along the extrusion, y away from the extrusion face (into the opening), z from the extrusion top (0).
Print on its side (an x-end face down): the exported STL is already in that orientation.
Placement (deck v3 CLIPS list): 27 normal + 4 short clips, model Z of the pad tops = -42.4.
Usage: python deck_clip.py OUTDIR
"""
import sys, math, json
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace, BRepBuilderAPI_Transform
from OCP.gp import gp_Pnt, gp_Ax2, gp_Ax1, gp_Dir, gp_Trsf, gp_Vec
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.TopoDS import TopoDS_Compound
from OCP.BRep import BRep_Builder

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
U = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape()
C = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
def box(x0, y0, z0, x1, y1, z1): return BRepPrimAPI_MakeBox(gp_Pnt(min(x0, x1), min(y0, y1), min(z0, z1)), gp_Pnt(max(x0, x1), max(y0, y1), max(z0, z1))).Shape()

W = 20.0            # along the extrusion
DECK_T = 4.3        # the builder's coroplast
T_PLATE = 3.5
REACH = 10.5        # pads reach 10.5 from the face (panel edge is 0.5 off the face -> 10 mm bearing)
PAD_T = 3.0
PAD_GAP = 4.0       # half-gap between the pads (button head D5.7 at z -10 clears the pad undersides)
SLOT_Z = -10.0      # 2020 slot centre
KEY = (5.8, 1.4)    # key height (slot opening 6.0-6.2) and depth into the opening
PLATE_BOT = -17.0
PLATE_BOT_S = -12.9   # short variant: plate ends level with the key bottom; clears a DIN rail on 10 mm spacers (rail top 14.3 below the extrusion top) by 1.4

def wedge(x0, x1, pts):
    poly = BRepBuilderAPI_MakePolygon()
    for (y, z) in pts: poly.Add(gp_Pnt(x0, y, z))
    poly.Close()
    f = BRepBuilderAPI_MakeFace(poly.Wire()).Face()
    return BRepPrimAPI_MakePrism(f, gp_Vec(x1 - x0, 0, 0)).Shape()

def clip(plate_bot=PLATE_BOT):
    zt = -DECK_T
    s = box(-W/2, 0, plate_bot, W/2, T_PLATE, zt)
    s = U(s, box(-W/2, -KEY[1], SLOT_Z - KEY[0]/2, W/2, 0.01, SLOT_Z + KEY[0]/2))
    for (x0, x1) in ((-W/2, -PAD_GAP), (PAD_GAP, W/2)):
        s = U(s, box(x0, T_PLATE - 0.01, zt - PAD_T, x1, REACH, zt))
        s = U(s, wedge(x0, x1, [(T_PLATE - 0.01, zt - PAD_T + 0.01), (REACH, zt - PAD_T + 0.01), (T_PLATE - 0.01, zt - PAD_T - 4.5)]))
    s = C(s, BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(0, -KEY[1] - 1, SLOT_Z), gp_Dir(0, 1, 0)), 1.7, T_PLATE + KEY[1] + 2).Shape())
    return s

def bbox(s):
    b = Bnd_Box(); BRepBndLib.Add_s(s, b); return [round(v, 2) for v in b.Get()]

if __name__ == '__main__':
    for name, pb in (('deck_clip_x27', PLATE_BOT), ('deck_clip_short_x4', PLATE_BOT_S)):
        s = clip(pb)
        w = STEPControl_Writer(); w.Transfer(s, STEPControl_AsIs); w.Write(f'{OUT}/{name}.step')
        t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(0, 1, 0)), -math.pi/2)   # x-end face down
        p = BRepBuilderAPI_Transform(s, t, True).Shape(); b = bbox(p)
        t2 = gp_Trsf(); t2.SetTranslation(gp_Vec(-b[0], -b[1], -b[2])); p = BRepBuilderAPI_Transform(p, t2, True).Shape()
        BRepMesh_IncrementalMesh(p, 0.03, False, 0.15, True); StlAPI_Writer().Write(p, f'{OUT}/{name}.stl')
        print(name, 'bbox (local)', bbox(s), 'print bbox', bbox(p))
