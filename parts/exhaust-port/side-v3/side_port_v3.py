# Side-panel exhaust port v3: low-profile, outlet turns REARWARD along the right side panel.
# Two parts: A panel plate (with grille), B hood: plenum runs rearward and ends in a 4 in collar facing +X (printer)
# at printer Y ~470, which is behind the Qidi. Geometry is mirrored at the end so the frame is right-handed:
# after mirroring, local -X = printer +Y (rear). CAD places with local Y = printer +X, Z up.
# Local frame: Y outward from the panel's outer face (Y=0) = printer +X; local X along the panel = printer +Y (rear);
# Z up. Fan centre at X=0,Z=0. Placement: fan centre at printer Y 380, Z 420 on the right side panel; plate outer face
# on the panel at printer X 488 (3 mm foam tape + 3 mm acrylic; X 485 if no foam). Hood to X 543, collar to X 593.
import sys
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut, BRepAlgoAPI_Common
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
out=sys.argv[1]
def box(x0,y0,z0,x1,y1,z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0,y0,z0), gp_Pnt(x1,y1,z1)).Shape()
def cylY(x,y,z,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z), gp_Dir(0,1,0)), r, h).Shape()
fuse=lambda a,b: BRepAlgoAPI_Fuse(a,b).Shape(); cut=lambda a,b: BRepAlgoAPI_Cut(a,b).Shape()
common=lambda a,b: BRepAlgoAPI_Common(a,b).Shape()
PX=80.0; PZ=96.0; PT=5.0      # plate half-length (along panel), half-height, thickness
INS3=2.0                       # M3 heat-set insert hole radius (Voron M3x5x4 inserts); all inserts are M3
T=3.0                          # wall
FAN_T=25.0; GAP=22.0
Y_END=PT+FAN_T+GAP             # 52: inner face of hood outer wall
HXF=62.0                       # cavity front end (local -X)
HZ=85.0                        # cavity half-height
L=152.0                        # hood rear outer end (local X) -> printer Y 532 (rear clip plane)
XC=99.0                        # collar centre (local X) -> printer Y 479
COL_OD,COL_ID,COL_H=105.3,94.0,37.0   # project 4in male spigot standard: OD 105.3 at base tapering to 101.8 at tip, 37 long, no bead (hood wall is the stop)
COL_TIP=101.8
PANEL_SCREWS=[(0,72.0),(0,-72.0),(72.0,0),(-72.0,0)]           # rev E: M3x6 DIN 7991 FHCS from inside the chamber through the 2 mm Al panel (was M3x8 through foam + 3 mm ACM), flush
HOOD_SCREWS=[(-71.0,45.0),(-71.0,-45.0),(-40,90.5),(-40,-90.5),(30,90.5),(30,-90.5),(70,90.5),(70,-90.5)]
# ---- Part A: panel plate with flush grille (grille face level with the panel's inner face side, i.e. Y=0)
plate=box(-PX,0,-PZ, PX,PT,PZ)
plate=cut(plate, cylY(0,-1,0,58.0,PT+2))
grille=box(-58,0,-58, 58,1.6,58)
holes=None
pitch=12.0; bar=2.0
for i in range(-5,6):
    for j in range(-5,6):
        c=box(i*pitch-(pitch-bar)/2,-1,j*pitch-(pitch-bar)/2, i*pitch+(pitch-bar)/2,3,j*pitch+(pitch-bar)/2)
        holes=c if holes is None else fuse(holes,c)
grille=cut(grille,holes)
grille=common(grille, cylY(0,-1,0,58.5,4))
plate=fuse(plate,grille)
for dx in (-52.5,52.5):
    for dz in (-52.5,52.5):
        plate=cut(plate, cylY(dx,-1,dz,INS3,PT+2))         # fan: M3 inserts (Voron M3x5x4) pressed from the fan side, through hole
for (x,z) in HOOD_SCREWS: plate=cut(plate, cylY(x,PT-4.5,z,INS3,5))
for (x,z) in PANEL_SCREWS: plate=cut(plate, cylY(x,-1,z,INS3,PT+2))
# ---- Part B: hood (fan cover + flat rearward outlet). Bottom over the plate is open (plate is the floor);
# beyond the plate (local X > 80) the hood has its own floor resting on the panel (foam tape).
hood=box(-PX,0,-PZ, L,Y_END+T,PZ)
hood=cut(hood, box(-PX-1,-1,-PZ-1, PX,PT,PZ+1))              # plate envelope
hood=cut(hood, box(-PX-1,PT+4,-PZ-1, -HXF-T,Y_END+T+1,PZ+1)) # trim front flange to 4 mm
hood=cut(hood, box(-PX-1,PT+4,HZ+T, L+1,Y_END+T+1,PZ+1))     # trim top flange
hood=cut(hood, box(-PX-1,PT+4,-PZ-1, L+1,Y_END+T+1,-HZ-T))   # trim bottom flange
hood=cut(hood, box(PX,-1,-PZ-1, L+1,Y_END+T+1,-HZ-T))        # no flange beyond plate
hood=cut(hood, box(PX,-1,HZ+T, L+1,Y_END+T+1,PZ+1))
hood=cut(hood, box(-HXF,PT-1,-HZ, L-T,Y_END,HZ))             # cavity over plate
hood=cut(hood, box(PX-0.01,T,-HZ, L-T,Y_END,HZ))             # cavity beyond plate (floor Y 0..3), rear wall closed
# Backdraft damper (rev D): D-shaped seat opening in the hood wall, gravity flap hinged at the top on a 1.75 mm filament pin
SEAT_R=42.0; SEAT_ZTOP=33.0            # seat opening: circle r42 cut flat at Z 33
HZ_PIN=38.0; HY_PIN=Y_END+T+3.0        # hinge axis (along local X), 3 mm out from the wall face
PIN_R=0.95                              # 1.9 mm hole for 1.75 filament
seat=common(cylY(XC,Y_END-1,0,SEAT_R,T+2), box(XC-50,Y_END-1,-50, XC+50,Y_END+T+1,SEAT_ZTOP))
hood=cut(hood, seat)
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCone
cone=BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(XC,Y_END+T,0), gp_Dir(0,1,0)), COL_OD/2, COL_TIP/2, COL_H).Shape()
col=cut(cone, cylY(XC,Y_END+T-1,0,COL_ID/2,COL_H+2))
bead=None   # no stop bead: the hood wall is the stop (a bead would poke past the Y 532 rear limit)
hood=fuse(hood,col)
def cylXa(x,y,z,r,h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z), gp_Dir(1,0,0)), r, h).Shape()
hood=cut(hood, cylXa(XC-60,HY_PIN,HZ_PIN,PIN_R,120))            # pin holes through both collar walls
# ---- Part C: damper flap (prints flat, face down). ~1.5 mm plate, D shape r45 up to Z 36.5, knuckle r2.4 x 44 long.
FL_R=45.0; FL_T=1.5
flap=common(cylY(XC,Y_END+T+0.05,0,FL_R,FL_T), box(XC-50,Y_END+T,-50, XC+50,Y_END+T+FL_T+1,36.5))
knuckle=cut(cylXa(XC-22,HY_PIN,HZ_PIN,2.4,44), cylXa(XC-26,HY_PIN,HZ_PIN,PIN_R+0.1,52))
web=box(XC-22,Y_END+T+0.05,34.0, XC+22,HY_PIN,HZ_PIN)
web=cut(web, cylXa(XC-26,HY_PIN,HZ_PIN,PIN_R+0.1,52))
flap=fuse(fuse(flap,knuckle),web)
for (x,z) in HOOD_SCREWS: hood=cut(hood, cylY(x,PT-1,z,1.7,6))
for (x,z) in PANEL_SCREWS:
    if -HXF-T < x < PX and abs(z) < HZ+T and not (-HXF<=x and abs(z)<HZ): hood=cut(hood, cylY(x,PT-1,z,4.5,6))
hood=cut(hood, box(-HXF-T-1,PT+FAN_T+4,-HZ+8, -HXF+1,PT+FAN_T+12,-HZ+16))   # fan lead exit, front wall
# Rev E (2026-12-01, 2 mm aluminium side panel, no foam): relief pockets in the hood floor for the side panel's rear-row
# M3 BHCS heads + washers (k 1.65 + 0.5) at printer Y 512, Z 333.15 / 409.4 / 485.65 (pre-mirror local X 132,
# Z -86.85 / -10.6 / 65.65). Pocket D9 x 2.5 from the panel face; a D12 x 2 boss inside the cavity keeps a 2.5 mm skin.
# The bottom pocket sits under the hood's bottom wall and breaks out of its lower edge as a notch.
ROW_X=512.0-380.0
ROW_Z=[333.15-420.0, 409.4-420.0, 485.65-420.0]
for z in ROW_Z:
    hood=fuse(hood, common(cylY(ROW_X,T-0.01,z,6.0,2.01), box(PX,T-0.02,-HZ, L-T,T+2.0,HZ)))
    hood=cut(hood, cylY(ROW_X,-1,z,4.5,1+2.5))
from OCP.gp import gp_Trsf, gp_Ax2 as _A2
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
def mirrorX(sh):
    t=gp_Trsf(); t.SetMirror(_A2(gp_Pnt(0,0,0), gp_Dir(1,0,0))); return BRepBuilderAPI_Transform(sh,t,True).Shape()
plate=mirrorX(plate); hood=mirrorX(hood); flap=mirrorX(flap)
def save(shape,name):
    BRepMesh_IncrementalMesh(shape,0.05,False,0.3,True)
    StlAPI_Writer().Write(shape,f"{out}/{name}.stl")
    w=STEPControl_Writer(); w.Transfer(shape,STEPControl_AsIs); w.Write(f"{out}/{name}.step")
    b=Bnd_Box(); BRepBndLib.Add_s(shape,b,False); p0=b.CornerMin(); p1=b.CornerMax()
    print(name, f"X {p0.X():.1f}..{p1.X():.1f} Y {p0.Y():.1f}..{p1.Y():.1f} Z {p0.Z():.1f}..{p1.Z():.1f}")
save(plate,"side_port_v3_A_panel_plate")
save(hood,"side_port_v3_B_hood")
save(flap,"side_port_v3_C_damper_flap")
print("plenum", (Y_END-T), "x", 2*HZ, "mm; collar 100 OD / 94 ID x 50 facing +Y local (printer +X) at local X", -XC)
