# Printed ASA CPAP riser: 3 tube segments + split elbow (CAD thread, 2026-11-28). OCP only.
# Local frame: origin = riser axis (printer X157, Y481.45) at printer Z0; +Y = printer rear. model = local + (82, 406.45, 0)
import math, sys
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeBox, BRepPrimAPI_MakeTorus, BRepPrimAPI_MakeRevol, BRepPrimAPI_MakeCone, BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut, BRepAlgoAPI_Common
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform, BRepBuilderAPI_MakeEdge, BRepBuilderAPI_MakeWire, BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon
from OCP.GC import GC_MakeArcOfCircle
from OCP.gp import gp_Pnt, gp_Ax2, gp_Ax1, gp_Dir, gp_Trsf, gp_Vec
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
OUT='build/A13/cpap-riser/printed/'
def cyl(r,h,x=0,y=0,z=0,d=(0,0,1)): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x,y,z),gp_Dir(*d)),r,h).Shape()
def cone(r1,r2,h,x=0,y=0,z=0,d=(0,0,1)): return BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x,y,z),gp_Dir(*d)),r1,r2,h).Shape()
def box(x0,y0,z0,x1,y1,z1): return BRepPrimAPI_MakeBox(gp_Pnt(min(x0,x1),min(y0,y1),min(z0,z1)),gp_Pnt(max(x0,x1),max(y0,y1),max(z0,z1))).Shape()
U=lambda a,b: BRepAlgoAPI_Fuse(a,b).Shape()
C=lambda a,b: BRepAlgoAPI_Cut(a,b).Shape()
I=lambda a,b: BRepAlgoAPI_Common(a,b).Shape()
def move(s,x,y,z):
    t=gp_Trsf(); t.SetTranslation(gp_Vec(x,y,z)); return BRepBuilderAPI_Transform(s,t,True).Shape()
def revolve(segs, P, ax):
    """segs: list starting with ('M',(a,r)), then ('L',(a,r)) or ('A',(a,r)mid,(a,r)end); P maps (a,r)->gp_Pnt; closed automatically"""
    w=BRepBuilderAPI_MakeWire(); cur=segs[0][1]; start=cur
    for s in segs[1:]+[('L',start)]:
        if s[0]=='L':
            if math.dist(cur,s[1])<1e-9: continue
            w.Add(BRepBuilderAPI_MakeEdge(P(*cur),P(*s[1])).Edge()); cur=s[1]
        else:
            arc=GC_MakeArcOfCircle(P(*cur),P(*s[1]),P(*s[2])).Value(); w.Add(BRepBuilderAPI_MakeEdge(arc).Edge()); cur=s[2]
    f=BRepBuilderAPI_MakeFace(w.Wire()).Face()
    return BRepPrimAPI_MakeRevol(f,ax,2*math.pi).Shape()
def save(s,name):
    w=STEPControl_Writer(); w.Transfer(s,STEPControl_AsIs); w.Write(OUT+name+'.step')
    BRepMesh_IncrementalMesh(s,0.03,False,0.15,True); st=StlAPI_Writer(); st.Write(s,OUT+name+'.stl')
    m=move(s,82,406.45,0); w=STEPControl_Writer(); w.Transfer(m,STEPControl_AsIs); w.Write(OUT+name+'_MODELCOORDS.step')
def info(s,n):
    p=GProp_GProps(); BRepGProp.VolumeProperties_s(s,p); b=Bnd_Box(); BRepBndLib.Add_s(s,b)
    print(n,'vol %.1f cm3'%(p.Mass()/1000),'bbox',[round(v,2) for v in b.Get()]); return b.Get()

# ---------------- tube column ----------------
RO=12.7; RI=10.4            # 25.4 OD, 20.8 bore (hose 19 OD over the wire)
RM=11.5; RF=11.6; LAP=15.0  # lap joint: male stub OD 23.0, female recess ID 23.2, 15 long
ZD=-38.1                    # deck top / rear bottom 2020 top face
J1=150.0; J2=337.0; ZT=499.0  # joints and top shoulder (2026-11-29 route B: top segment ends at Z 499 with a male stub into the new down-elbow's lap recess, Z 499..514)
def male(z):   # stub on top of a segment ending at z
    return U(cyl(RM,LAP-0.6,z=z), cone(RM,RM-0.6,0.6,z=z+LAP-0.6))
# segment 1: base with deck flange, rear tab, radiused inlet
s1=U(cyl(17,20,z=ZD), cyl(RO,J1-ZD,z=ZD))
s1=U(s1, box(-10,10,ZD,10,38.6,ZD+5))                       # tab onto rear bottom 2020 top face (same as old socket)
s1=U(s1, male(J1))
s1=C(s1, cyl(RI,J1+LAP-ZD+2,z=ZD-1))
s1=C(s1, cyl(2.75,20,y=30.55,z=ZD-5))                       # M5 into 2020 top-slot T-nut
Pv=lambda r,z: gp_Pnt(r,0,z)
bell_in=revolve([('M',(0,ZD-1)),('L',(13.9,ZD-1)),('L',(13.9,ZD)),('A',(13.9-3.5*math.cos(math.pi/4),ZD+3.5-3.5*math.sin(math.pi/4)),(RI,ZD+3.5)),('L',(RI,ZD+6)),('L',(0,ZD+6))],Pv,gp_Ax1(gp_Pnt(0,0,0),gp_Dir(0,0,1)))
s1=C(s1,bell_in)
# segment 2 and 3
def seg(z0,z1,top_male):
    s=cyl(RO,z1-z0,z=z0)
    s=C(s, cyl(RF,LAP+0.2,z=z0-0.01))                       # female recess at the bottom
    if top_male: s=U(s,male(z1))
    else:        # top end: 0.6 outer chamfer for the elbow socket
        s=C(s, C(cyl(RO+1,0.6,z=z1-0.6), cone(RO,RO-0.6,0.6,z=z1-0.6)))
    s=C(s, cyl(RI,z1-z0+LAP+2,z=z0-1))
    return s
s2=seg(J1,J2,True); s3=seg(J2,ZT,True)   # top segment now has a male stub too (route B elbow)

# ---------------- split elbow ----------------
S0=489.0; S1=529.0; Z0=531.0; R=21.0; ZC=Z0+R     # socket 489..529, bend centre (Y-21, Z531), mouth axis Z552
RB=13.2; BW=13.6; RCH=10.5; RSK=12.85; RSO=15.4
BL=4.0; RLIP_IN=4.0; RBO=16.6                       # bell: R4 inner round, outer body r16.6, mouth face at Y=-(R+BL)=-25
body=cyl(RSO,Z0-S0,z=S0)                                                   # socket
body=U(body, BRepPrimAPI_MakeTorus(gp_Ax2(gp_Pnt(0,-R,Z0),gp_Dir(1,0,0),gp_Dir(0,1,0)),R,RB,math.pi/2).Shape())
Pm=lambda a,r: gp_Pnt(0,-R-a,ZC+r)                 # mouth profile coords: a forward from bend end, r up from axis
axm=gp_Ax1(gp_Pnt(0,-R,ZC),gp_Dir(0,-1,0))
c45=math.cos(math.pi/4)
bellbody=revolve([('M',(0,0)),('L',(0,RB)),('L',(1.5,RBO)),('L',(2.4,RBO)),
                  ('A',(2.4+1.6*c45,RBO-1.6+1.6*c45),(4.0,RBO-1.6)),('L',(4.0,0))],Pm,axm)
body=U(body,bellbody)
TOP=ZC+RB                                                                  # 565.2
body=U(body, box(-BW,10,S0,BW,24,541.9))                                   # rear spine (bolts), below the arms
body=U(body, box(-BW,10,541.9,BW,19.5,TOP))                                # rear spine above (2020 front face at Y20.55)
body=U(body, box(-BW,15,541.9,BW,39.5,551.9))                              # arms under the top rear 2020 (back panel at Y40.55)
body=U(body, box(-BW,-14,Z0,BW,19.5,TOP))                                  # outer-corner fill
body=U(body, box(-BW,-21,538,BW,19.5,TOP))                                 # upper front fill (head is >=29 mm away above Z535)
body=U(body, box(-BW,-17.35,527,BW,-12,538))                               # inner web for the front bolt (stays behind Y-17.35 below Z535)
# cuts: socket bore, vertical channel, torus channel, bell
cut=cyl(RSK,S1-S0+1,z=S0-1)
cut=U(cut, cyl(RCH,Z0-S1+0.5,z=S1-0.5))
cut=U(cut, BRepPrimAPI_MakeTorus(gp_Ax2(gp_Pnt(0,-R,Z0),gp_Dir(1,0,0),gp_Dir(0,1,0)),R,RCH,math.pi/2).Shape())
bellcut=revolve([('M',(0,0)),('L',(0,RCH)),('A',(RLIP_IN*c45,RCH+RLIP_IN-RLIP_IN*c45),(RLIP_IN,RCH+RLIP_IN)),('L',(4.6,RCH+RLIP_IN)),('L',(4.6,0))],Pm,axm)
cut=U(cut,bellcut)
body=C(body,cut)
# bolts across the split (along X)
bolts=[(18.0,497.0,'trap'),(18.0,525.0,'trap'),(7.0,557.0,'trap'),(-14.8,532.5,'plain')]
for y,z,kind in bolts:
    body=C(body, cyl(1.7,60,x=-30,y=y,z=z,d=(1,0,0)))
# M5 holes in arms (one per half)
for sx in (-7,7): body=C(body, cyl(2.75,20,x=sx,y=30.55,z=535))
info(body,'elbow whole')
GAP=0.1
right=I(body, box(GAP,-80,400,80,80,700)); left=I(body, box(-80,-80,400,-GAP,80,700))
# counterbores (right half, outer face X=+RB) and hex nut traps (left half, face X=-RB)
def hexprism(y,z,x0,depth,af=5.6):
    pts=[gp_Pnt(x0, y+ (af/2/math.cos(math.pi/6))*math.cos(math.radians(a)), z+(af/2/math.cos(math.pi/6))*math.sin(math.radians(a))) for a in range(0,360,60)]
    poly=BRepBuilderAPI_MakePolygon()
    for p in pts: poly.Add(p)
    poly.Close(); f=BRepBuilderAPI_MakeFace(poly.Wire()).Face()
    return BRepPrimAPI_MakePrism(f,gp_Vec(depth,0,0)).Shape()
for y,z,kind in bolts:
    if kind!='trap': continue
    right=C(right, cyl(3.1,10,x=BW-3.2,y=y,z=z,d=(1,0,0)))
    left=C(left, hexprism(y,z,-BW-1,1+2.6))
# Link Cable tie tab on the left half (two zip-tie slots, cable lies on top along -Y)
tab=box(-25.5,-21,546,-BW+0.01,-12,550)
for xc in (-15.0,-23.0): tab=C(tab, box(xc-1.0,-18.6,540,xc+1.0,-14.4,560))
left=U(left,tab)
bl=info(left,'elbow LEFT'); br=info(right,'elbow RIGHT')
for n,s in [('s1',s1),('s2',s2),('s3',s3)]: info(s,n)
if 'save' in sys.argv:
    save(s1,'riser_seg1_base_deck-flange'); save(s2,'riser_seg2_middle'); save(s3,'riser_seg3_top')
    save(left,'riser_elbow_left_half'); save(right,'riser_elbow_right_half')
import pickle
