"""10 mm DIN rail spacer for the 3-piece deck (CAD hub 2026-12-05). OCP only.
The LRS-350 and LOP-600 DIN rails hang 10 mm below the deck so the supplies pass under the low bed supports (bay v6.4).
One spacer per rail screw: 4 in total (LRS rail at deck uv (248.5, 60.5) and (428.5, 60.5); LOP rail at (335, 398.5)
and (415, 398.5)). Stack, top down: M4x20 button head, M4 fender washer, 4.3 coroplast, SPACER 10.0, rail web, M4 nut
(inside the rail channel, medium threadlocker; one nut also takes the rail's PE ring lug).
14 x 14 footprint: wide enough to support the coroplast, narrow enough to stay 2 mm from the short deck clip next to
the LOP rail's right-hand screw. Print standing (as exported), ABS/ASA, 4 walls / solid, and check it measures 10.0 tall.
Usage: python din_spacer.py OUTDIR
"""
import sys
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
from OCP.BRepFilletAPI import BRepFilletAPI_MakeChamfer
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopoDS import TopoDS
from OCP.BRep import BRep_Tool
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
A, H, D = 14.0, 10.0, 4.5      # footprint, height, hole (M4 clearance)
CH_V, CH_B = 1.0, 0.4          # vertical-edge chamfer, bottom-edge chamfer (elephant foot)

def spacer():
    s = BRepPrimAPI_MakeBox(gp_Pnt(-A/2, -A/2, 0), gp_Pnt(A/2, A/2, H)).Shape()
    ch = BRepFilletAPI_MakeChamfer(s); ex = TopExp_Explorer(s, TopAbs_EDGE); seen = set()
    while ex.More():
        e = TopoDS.Edge_s(ex.Current()); b = Bnd_Box(); BRepBndLib.Add_s(e, b); k = tuple(round(v, 2) for v in b.Get())
        if k not in seen:
            seen.add(k)
            if abs(k[5] - k[2]) > H - 0.1: ch.Add(CH_V, e)            # vertical edges
            elif k[2] < 0.01 and k[5] < 0.01: ch.Add(CH_B, e)         # bottom edges
        ex.Next()
    s = ch.Shape()
    return BRepAlgoAPI_Cut(s, BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(0, 0, -1), gp_Dir(0, 0, 1)), D/2, H + 2).Shape()).Shape()

if __name__ == '__main__':
    s = spacer()
    w = STEPControl_Writer(); w.Transfer(s, STEPControl_AsIs); w.Write(f'{OUT}/din_spacer_10mm_x4.step')
    BRepMesh_IncrementalMesh(s, 0.02, False, 0.1, True); StlAPI_Writer().Write(s, f'{OUT}/din_spacer_10mm_x4.stl')
    b = Bnd_Box(); BRepBndLib.Add_s(s, b); print('bbox', [round(v, 2) for v in b.Get()])
