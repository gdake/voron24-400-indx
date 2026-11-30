# CPAP blower (BIQU/BTT WS7040-24-V200) bay mount: cradle ring + outlet elbow, in PRINTER coordinates.
# Blower mounted inlet DOWN (draws bay/room air from below), motor face up toward the deck.
# BTT reference model frame: axis Z, inlet ring at +Z (top, Z 24.6), motor face Z -13.3, outlet spigot along -X
# at Y +22.45, Z 0 (OD 17.4, tip X -35.9), 6 rim lugs at Z -5..7.3. Mounted = BTT model flipped about Y (X->-X, Z->-Z),
# so the outlet points +X toward the riser axis.
import sys, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeTorus
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir, gp_Trsf, gp_Vec, gp_Ax1
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
out=sys.argv[1]
def box(x0,y0,z0,x1,y1,z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0,y0,z0), gp_Pnt(x1,y1,z1)).Shape()
def cyl(p,d,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(*p), gp_Dir(*d)), r, h).Shape()
fuse=lambda a,b: BRepAlgoAPI_Fuse(a,b).Shape(); cut=lambda a,b: BRepAlgoAPI_Cut(a,b).Shape()
# ---- parameters (printer coords)
RX,RY=157.0,481.45          # riser axis (CAD v24)
Z_TOP=-45.0                 # blower motor face (top when mounted); ~3 mm under the deck underside -> CAD to confirm
Z_SLOT=-48.1                # centre of the rear bottom 2020's front slot (extrusion Z -58.1..-38.1) -> CAD to confirm
Y_EXT=502.0                 # rear bottom 2020 front (inner) face
OY=22.45                    # outlet axis offset from blower axis (Y)
BEND_R=12.0; SPIG_L=12.0; SOCK_IN=30.5; SOCK_TIP=36.4
CX=RX-(SOCK_TIP+2.0+BEND_R); CY=RY-OY
ZO=Z_TOP-13.3               # outlet axis height
# ---- blower dummy placed (for CAD check)
r=STEPControl_Reader(); r.ReadFile(f"{out}/ref_WS7040-24-v200N_BTT.step"); r.TransferRoots(); bl=r.OneShape()
t=gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,1,0)), math.pi)
t2=gp_Trsf(); t2.SetTranslation(gp_Vec(CX,CY,ZO)); t2.Multiply(t)
blower=BRepBuilderAPI_Transform(bl,t2,True).Shape()
# ---- Part 1: cradle ring (lugs rest on it) + lip + rear plate to the rear bottom 2020
RING_IN=31.5; RING_OUT=40.0; RING_T=4.0
z_ring_top=ZO-8.0; z_ring_bot=z_ring_top-RING_T
ring=cut(cyl((CX,CY,z_ring_bot),(0,0,1),RING_OUT,RING_T), cyl((CX,CY,z_ring_bot-1),(0,0,1),RING_IN,RING_T+2))
lip=cut(cyl((CX,CY,z_ring_top),(0,0,1),RING_OUT,6.0), cyl((CX,CY,z_ring_top-1),(0,0,1),36.8,8.0))
cr=fuse(ring,lip)
cr=cut(cr, box(CX+18,CY+6,z_ring_bot-1, CX+RING_OUT+1,CY+RING_OUT+1,z_ring_top+7))      # outlet + elbow sector
cr=cut(cr, box(CX+8,CY-10,z_ring_top-0.5, CX+RING_OUT+1,CY+10,z_ring_top+7))             # ribbon cable exit (lip only)
for a in (60,180,300):                                                                     # zip-tie slots
    x=CX+38.4*math.cos(math.radians(a)); y=CY+38.4*math.sin(math.radians(a))
    cr=cut(cr, box(x-2.5,y-2.5,z_ring_bot-1, x+2.5,y+2.5,z_ring_top+7)) if False else cr
pl_y0=Y_EXT-4.0
PLATE_TOP=-43.0             # stop below the deck rear edge (deck underside -42.4) and the bed-support 2020 bracket
plate=box(CX-34,pl_y0,z_ring_bot, CX+16,Y_EXT,PLATE_TOP)
plate=cut(plate, cyl((CX,CY,z_ring_bot-1),(0,0,1),36.8,30))                               # keep blower body clear
for dx in (-24,6):
    plate=cut(plate, cyl((CX+dx,pl_y0-1,Z_SLOT),(0,1,0),2.75,6))                          # M5 to T-nuts
# join ring to plate
bridge=box(CX-34,CY+RING_OUT-6,z_ring_bot, CX+16,pl_y0+0.5,z_ring_top)
bridge=cut(bridge, cyl((CX,CY,z_ring_bot-1),(0,0,1),RING_IN,10))
cradle=fuse(fuse(cr,plate),bridge)
# ---- Part 2: outlet elbow (socket on the blower spigot -> 90 deg up -> 15 mm hose spigot under the deck hole)
xs0=CX+SOCK_IN; xs1=CX+SOCK_TIP+2.0
sock=cut(cyl((xs0,CY+OY,ZO),(1,0,0),10.8,xs1-xs0), cyl((xs0-1,CY+OY,ZO),(1,0,0),8.85,(CX+SOCK_TIP)-xs0+1))
sock=cut(sock, cyl((xs0,CY+OY,ZO),(1,0,0),5.5,xs1-xs0+1))
from OCP.BRepPrimAPI import BRepPrimAPI_MakeRevol
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge, BRepBuilderAPI_MakeWire, BRepBuilderAPI_MakeFace
from OCP.gp import gp_Circ
from OCP.BRepPrimAPI import BRepPrimAPI_MakeSphere
def bend(rad,n=12):
    sh=None
    pts=[(xs1+BEND_R*math.sin(math.pi/2*i/n), ZO+BEND_R-BEND_R*math.cos(math.pi/2*i/n)) for i in range(n+1)]
    for i in range(n):
        (x0,z0),(x1,z1)=pts[i],pts[i+1]; L=math.hypot(x1-x0,z1-z0)
        c=cyl((x0,CY+OY,z0),((x1-x0)/L,0,(z1-z0)/L),rad,L)
        sp_=BRepPrimAPI_MakeSphere(gp_Pnt(x1,CY+OY,z1),rad).Shape()
        seg=fuse(c,sp_) if i<n-1 else c
        sh=seg if sh is None else fuse(sh,seg)
    return sh
tor=bend(7.5); tor_in=bend(5.5)
sp=cyl((RX,RY,ZO+BEND_R),(0,0,1),7.5,SPIG_L)
barb=cyl((RX,RY,ZO+BEND_R+SPIG_L-6),(0,0,1),8.1,1.5)
elbow=fuse(fuse(fuse(sock,tor),sp),barb)
elbow=cut(elbow, tor_in)
elbow=cut(elbow, cyl((RX,RY,ZO+BEND_R-1),(0,0,1),5.5,SPIG_L+2))
def save(shape,name,stl=True):
    if stl:
        BRepMesh_IncrementalMesh(shape,0.02,False,0.15,False); StlAPI_Writer().Write(shape,f"{out}/{name}.stl")
    w=STEPControl_Writer(); w.Transfer(shape,STEPControl_AsIs); w.Write(f"{out}/{name}.step")
    b=Bnd_Box(); BRepBndLib.AddOptimal_s(shape,b,False,False); p0=b.CornerMin(); p1=b.CornerMax()
    print(name, f"X {p0.X():.1f}..{p1.X():.1f} Y {p0.Y():.1f}..{p1.Y():.1f} Z {p0.Z():.1f}..{p1.Z():.1f}")
save(cradle,"cpap_cradle")
save(elbow,"cpap_outlet_elbow")
save(blower,"cpap_blower_placed_REF",stl=False)
print("blower centre", round(CX,2), round(CY,2), "outlet axis Z", ZO, "spigot top Z", ZO+BEND_R+SPIG_L)
