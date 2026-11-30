# Side-panel exhaust port v2 (two parts). Nothing protrudes inside the chamber except flush countersunk screw heads.
# Local frame: X along the panel (horizontal), Y outward from the panel's outer face (Y=0), Z up. Fan centre at X=0,Z=0.
import sys
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
out=sys.argv[1]
def box(x0,y0,z0,x1,y1,z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0,y0,z0), gp_Pnt(x1,y1,z1)).Shape()
def cylY(x,y,z,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z), gp_Dir(0,1,0)), r, h).Shape()
def cylX(x,y,z,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z), gp_Dir(1,0,0)), r, h).Shape()
fuse=lambda a,b: BRepAlgoAPI_Fuse(a,b).Shape(); cut=lambda a,b: BRepAlgoAPI_Cut(a,b).Shape()
P=80.0; PT=5.0            # plate half-size, thickness
INS=2.8                   # M4 heat-set insert hole radius (5.6 mm)
INS3=2.0                  # M3 heat-set insert hole radius (4.0 mm)
HW=62.0; T=3.0            # hood inner half-width, wall
GAP=15.0                  # air space behind the fan
FAN_T=25.0
Y_END=PT+FAN_T+GAP        # inner face of hood end plate
COL_OD,COL_ID,COL_H=100.0,94.0,50.0
HOOD_SCREWS=[(sx*72.0, sz*45.0) for sx in (-1,1) for sz in (-1,1)] + [(sx*45.0, sz*72.0) for sx in (-1,1) for sz in (-1,1)]
PANEL_SCREWS=[(0,72.0),(0,-72.0),(72.0,0),(-72.0,0)]
# ---- Part A: panel plate (sits on the outer face of the ACM; fan screws to it)
plate=box(-P,0,-P, P,PT,P)
plate=cut(plate, cylY(0,-1,0,58.0,PT+2))
for dx in (-52.5,52.5):
    for dz in (-52.5,52.5):
        plate=cut(plate, cylY(dx,-1,dz,INS,PT+2))          # M4 inserts, fan screws from the fan side
for (x,z) in HOOD_SCREWS: plate=cut(plate, cylY(x,PT-4.5,z,INS3,5))   # M3 inserts from the outer face, 4.5 deep
for (x,z) in PANEL_SCREWS: plate=cut(plate, cylY(x,-1,z,INS,PT+2))    # M4 inserts, countersunk screws from inside the chamber
# ---- Part B: hood
s=box(-HW-T,PT,-HW-T, HW+T,Y_END+T,HW+T)
s=cut(s, box(-HW,PT-1,-HW, HW,Y_END,HW))
s=cut(s, cylY(0,Y_END-1,0,COL_ID/2,T+2))
col=cut(cylY(0,Y_END+T,0,COL_OD/2,COL_H), cylY(0,Y_END+T-1,0,COL_ID/2,COL_H+2))
bead=cut(cylY(0,Y_END+T+COL_H-8,0,COL_OD/2+1.5,3), cylY(0,Y_END+T+COL_H-9,0,COL_ID/2,5))
s=fuse(s,fuse(col,bead))
flange=box(-P,PT,-P, P,PT+4,P)
flange=cut(flange, box(-HW,PT-1,-HW, HW,PT+5,HW))
for (x,z) in HOOD_SCREWS: flange=cut(flange, cylY(x,PT-1,z,1.7,6))
for (x,z) in PANEL_SCREWS: flange=cut(flange, cylY(x,PT-1,z,4.5,6))   # clearance over the panel-screw inserts
s=fuse(s,flange)
s=cut(s, cylX(HW-1,PT+FAN_T+GAP/2,-HW+12,4.0,T+2))                   # fan lead exit
hood=s
def save(shape,name):
    BRepMesh_IncrementalMesh(shape,0.05,False,0.3,True)
    StlAPI_Writer().Write(shape,f"{out}/{name}.stl")
    w=STEPControl_Writer(); w.Transfer(shape,STEPControl_AsIs); w.Write(f"{out}/{name}.step")
    b=Bnd_Box(); BRepBndLib.Add_s(shape,b,False); p0=b.CornerMin(); p1=b.CornerMax()
    print(name, f"X {p0.X():.1f}..{p1.X():.1f} Y {p0.Y():.1f}..{p1.Y():.1f} Z {p0.Z():.1f}..{p1.Z():.1f}")
save(plate,"side_port_v2_A_panel_plate")
save(hood,"side_port_v2_B_hood")
