"""JFLO J15BF.1.15 (15x15) drag chain end pieces, v2 (CAD thread, 2026-11-28). OCP (no CadQuery needed).
Changes from v1 after the builder's test fit:
  - rub fix: the rounded end is R9 about the pin/hole (v1 R10), i.e. 1 mm shorter all round; the floor starts at 11 (v1 10).
  - stronger mounts: flange 6 mm (was 4) and 30 wide (was 26), flange ears tie the side plates to the flange over their full
    height, floor 5 mm (was 4), bigger centre gusset kept between the bolt heads, side plates 2.6 (female) / 2.5 (male).
  - tab relief: the male end's side plates get a sector notch at the tip for the chain's internal travel-limit tabs
    (from the builder's photos, 2026-11-28; symmetric so either mounting orientation works).
Frame: joint (pin/hole axis) along Y at x=0, z=10. Chain continues toward -X. Flange back face at x=LEN+FL_T bolts flat
to a 2020 face with 2x M5 (+T-nuts) 20 mm apart along the slot. Print flange-down? No: print on the flange's outer side face
(see README) so the plates print flat.
Usage: python jflo15_chain_ends_v2.py OUTDIR
"""
import sys, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir, gp_Vec
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
OUT=sys.argv[1] if len(sys.argv)>1 else '.'
U=lambda a,b: BRepAlgoAPI_Fuse(a,b).Shape(); C=lambda a,b: BRepAlgoAPI_Cut(a,b).Shape()
def box(x0,y0,z0,x1,y1,z1): return BRepPrimAPI_MakeBox(gp_Pnt(min(x0,x1),min(y0,y1),min(z0,z1)),gp_Pnt(max(x0,x1),max(y0,y1),max(z0,z1))).Shape()
def cylY(x,z,r,y0,y1): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y0,z),gp_Dir(0,1,0)),r,y1-y0).Shape()
def cylX(y,z,r,x0,x1): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x0,y,z),gp_Dir(1,0,0)),r,x1-x0).Shape()
def tri_xz(pts,y0,y1):
    p=BRepBuilderAPI_MakePolygon()
    for x,z in pts: p.Add(gp_Pnt(x,y0,z))
    p.Close(); return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(p.Wire()).Face(),gp_Vec(0,y1-y0,0)).Shape()

H=20.0; ZJ=10.0           # link height; joint height
R=9.0                     # v2: rounded end radius about the joint (v1: 10) -> 1 mm less, the builder's rub fix
X_RECT=3.0                # full 20 mm plate height starts here; convex hull blends the R9 end into it
LEN=25.0                  # joint to flange front face (v1: 24)
FLOOR=5.0; FL_T=6.0; FL_H=20.0; FL_W=30.0
BOLT_Y=10.0; M5=2.75      # bolts at y=+-10 (20 apart), z=-10
GUS_W=4.0                 # centre gusset half-width (bolt heads need |y| >= 5.25)

def plate_profile():
    from shapely.geometry import Point, box as sbox
    from shapely.ops import unary_union
    hull=unary_union([Point(0,ZJ).buffer(R,resolution=48), sbox(X_RECT,0,LEN,H)]).convex_hull
    return list(hull.exterior.coords)[:-1]
def plate(y0,y1):
    p=BRepBuilderAPI_MakePolygon()
    for x,z in plate_profile(): p.Add(gp_Pnt(x,y0,z))
    p.Close(); return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(p.Wire()).Face(),gp_Vec(0,y1-y0,0)).Shape()
def body(inner_w, plate_t, holes=True):
    outer=inner_w+2*plate_t
    b=None
    for s in (-1,1):
        y0=s*inner_w/2; y1=s*(inner_w/2+plate_t)
        p=plate(min(y0,y1),max(y0,y1))
        b=p if b is None else U(b,p)
    b=U(b, box(R+2,-outer/2,0,LEN,outer/2,FLOOR))                                    # floor (starts 2 mm past the R9 end; v1 started at 10)
    b=U(b, box(LEN,-FL_W/2,-FL_H,LEN+FL_T,FL_W/2,FLOOR))                            # flange
    for s in (-1,1):                                                                 # flange ears up the plates
        b=U(b, box(LEN,s*inner_w/2,FLOOR-0.01,LEN+FL_T,s*FL_W/2,H))
    b=U(b, tri_xz([(LEN+0.01,0.01),(LEN+0.01,-18),(LEN-16,0.01)],-GUS_W,GUS_W))      # centre gusset under the floor
    for s in (-1,1):                                                                 # side gussets: plates -> ears
        y0=s*(inner_w/2+plate_t); y1=s*FL_W/2
        b=U(b, tri_xz([(LEN+0.01,0),(LEN+0.01,H),(LEN-8,H)],min(y0,y1),max(y0,y1)))
    if holes:
        for s in (-1,1):
            b=C(b, cylX(s*BOLT_Y,-FL_H/2,M5,LEN-1,LEN+FL_T+1))                       # M5 clearance
    return b, outer

def female():                      # takes the chain's PIN end (pin-end outer width 19.10-19.18)
    b,outer=body(19.30, 2.6)
    return C(b, cylY(0,ZJ,6.15/2,-outer,outer))

NOTCH_R=6.0; NOTCH_HALF=52.0      # tab relief: sector at the tip (toward the chain), r>=6.0, +-52 deg (covers both mounting
                                   # orientations). the builder 2026-11-28 calipers: tab 2.97 wide, 1.75 high, inner edge 3.5-3.6 from the hole edge (r~6.6); real notch floor 3 mm in from the edge, 9.48 chord (~61 deg)
def notch(y0,y1):
    a=math.radians(NOTCH_HALF); L=20.0
    pts=[(0,ZJ),(-L*math.cos(a),ZJ+L*math.sin(a)),(-L,ZJ+L*math.sin(a)),(-L,ZJ-L*math.sin(a)),(-L*math.cos(a),ZJ-L*math.sin(a))]
    p=BRepBuilderAPI_MakePolygon()
    for x,z in pts: p.Add(gp_Pnt(x,y0,z))
    p.Close(); sec=BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(p.Wire()).Face(),gp_Vec(0,y1-y0,0)).Shape()
    return C(sec, cylY(0,ZJ,NOTCH_R,y0-1,y1+1))
def male(holes=True):              # sits inside the chain's HOLE end (inner width 19.25, plate 2.0)
    b,outer=body(19.25-2*2.5-0.25, 2.5, holes)
    for s in (-1,1):               # tab relief through each side plate (inside the pins' radius it stays solid)
        y0=s*(outer/2-2.5); y1=s*outer/2
        b=C(b, notch(min(y0,y1)-0.01,max(y0,y1)+0.01))
    for s in (-1,1):
        y0=s*outer/2; y1=s*(outer/2+2.0)
        b=U(b, cylY(0,ZJ,5.85/2,min(y0,y1),max(y0,y1)))
    return b

def save(s,name):
    w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write(f'{OUT}/{name}.step')
    BRepMesh_IncrementalMesh(s,0.02,False,0.15,True); StlAPI_Writer().Write(s,f'{OUT}/{name}.stl')
if __name__=='__main__':
    save(female(),'jflo15_end_female_v2'); save(male(),'jflo15_end_male_v2')
