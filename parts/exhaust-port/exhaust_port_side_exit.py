# Exhaust port for Voron 2.4 back panel: 120x25 fan inside a slim box, 90 deg turn up into a 4" (100 mm OD) collar.
# X = along panel width, Y = away from panel (outward), Z = up. Panel outer face at Y=0.
import sys
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp

out = sys.argv[1]
T = 3.0            # wall
W = 134.0          # outer width (fan 120 + walls + clearance)
D = 108.0          # outer depth off the panel
FAN = 120.0; FAN_T = 25.0; FAN_Z = 68.0   # fan centre height
H = 136.0          # box height (side-exit variant)
COL_OD, COL_ID, COL_H = 100.0, 94.0, 50.0
COL_Y = T + (D - 2*T)/2                    # collar centred in the depth
TAB_W, TAB_T, TAB_H = 15.0, 4.0, 60.0

def box(x0,y0,z0,x1,y1,z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0,y0,z0), gp_Pnt(x1,y1,z1)).Shape()
def cylZ(x,y,z,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z), gp_Dir(0,0,1)), r, h).Shape()
def cylY(x,y,z,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z), gp_Dir(0,1,0)), r, h).Shape()
def cylX(x,y,z,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z), gp_Dir(1,0,0)), r, h).Shape()
fuse = lambda a,b: BRepAlgoAPI_Fuse(a,b).Shape()
cut = lambda a,b: BRepAlgoAPI_Cut(a,b).Shape()

# --- box shell
s = box(-W/2,0,0, W/2,D,H)
s = cut(s, box(-W/2+T,T,T, W/2-T,D-T,H-T))
# panel-side opening: big enough for the fan, which is bolted to the panel first; the box then fits over it
s = cut(s, box(-62,-1,FAN_Z-62, 62,T+1,FAN_Z+62))
# two bottom tabs: M4 bolt through tab + ACM, washer and nut on the chamber side
for sx in (-1,1):
    x0 = sx*(W/2) - (TAB_W if sx>0 else 0)
    bt = cut(box(x0,0,-14, x0+TAB_W,TAB_T,6), cylY(x0+TAB_W/2,-1,-6, 2.25, TAB_T+2))
    s = fuse(s, bt)
# side opening (+X wall) into a horizontal collar pointing along the back of the printer
COL_Z = H/2
s = cut(s, cylX(W/2-T-1, COL_Y, COL_Z, COL_ID/2, T+2))
col = cut(cylX(W/2, COL_Y, COL_Z, COL_OD/2, COL_H), cylX(W/2-1, COL_Y, COL_Z, COL_ID/2, COL_H+2))
bead = cut(cylX(W/2+COL_H-8, COL_Y, COL_Z, COL_OD/2+1.5, 3), cylX(W/2+COL_H-9, COL_Y, COL_Z, COL_ID/2, 5))
s = fuse(s, fuse(col, bead))
# wire exit hole in the side wall near the fan hub height
s = cut(s, cylX(-W/2-1, 40, 20, 4.0, T+2))
# --- two mounting tabs on the panel face, above the box, with M5 slots (bolt through the ACM into T-nuts in the top rear extrusion)
for sx in (-1,1):
    x0 = sx*(W/2) - (TAB_W if sx>0 else 0)
    tab = box(x0, 0, H-10, x0+TAB_W, TAB_T, H+TAB_H)
    xc = x0 + TAB_W/2
    slot = fuse(box(xc-2.75,-1,H+15, xc+2.75,TAB_T+1,H+TAB_H-8),
                fuse(cylY(xc,-1,H+15,2.75,TAB_T+2), cylY(xc,-1,H+TAB_H-8,2.75,TAB_T+2)))
    s = fuse(s, cut(tab, slot))
port = s

# --- inner clamp ring (chamber side of the ACM), 4 mm
ring = box(-W/2,-7,FAN_Z-W/2, W/2,-3,FAN_Z+W/2)   # sits on the inner face of a 3 mm panel
ring = cut(ring, cylY(0,-8,FAN_Z,58.0,6))
for dx in (-52.5,52.5):
    for dz in (-52.5,52.5):
        ring = cut(ring, cylY(dx,-8,FAN_Z+dz,2.25,6))

def save(shape, name):
    BRepMesh_IncrementalMesh(shape, 0.05, False, 0.3, True)
    w = StlAPI_Writer(); w.Write(shape, f"{out}/{name}.stl")
    sw = STEPControl_Writer(); sw.Transfer(shape, STEPControl_AsIs); sw.Write(f"{out}/{name}.step")
    b = Bnd_Box(); BRepBndLib.Add_s(shape, b, False); p0=b.CornerMin(); p1=b.CornerMax()
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(shape, g)
    print(name, f"X {p0.X():.1f}..{p1.X():.1f} Y {p0.Y():.1f}..{p1.Y():.1f} Z {p0.Z():.1f}..{p1.Z():.1f}  vol {g.Mass()/1000:.0f} cm3")
save(port, "exhaust_port_120mm_4in_SIDE_EXIT")

