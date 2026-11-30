"""Tilted mount for the ZC070I-C 7in HDMI screen in the 400 front skirt centre slot (one printed part).
Printer coords (mm): X right, Y forward = negative, Z up. Frame bottom extrusion bottom face Z -58.1, front face Y -38.
Constraints: everything <= Z -58.1 (door buffer underside), >= skirt bottom (Z -124.9), front skirt slot X 142.5..261.5.
Screen: glass 164.5 x 99.69; ear holes 3.25 (M2.5), c-c long 156.60 top / 156.35 bottom, short 114.46 connector end / 113.75 other.
Glass front -> back of HDMI 14.70 (connectors flush with PCB edge, on the back side; HDMI ~5.4 thick => PCB back ~9.3 behind glass front).
"""
import numpy as np, trimesh, sys
from shapely.geometry import Polygon, box as sbox
from trimesh.creation import extrude_polygon, box, cylinder
from trimesh.transformations import translation_matrix as T, rotation_matrix as R
U=lambda *a: trimesh.boolean.union(list(a),engine='manifold')
D=lambda a,*b: trimesh.boolean.difference([a,*b],engine='manifold')
I=lambda *a: trimesh.boolean.intersection(list(a),engine='manifold')
OUT='build/skirts400/screen-mount/'
BETA=float(sys.argv[1]) if len(sys.argv)>1 else 19.0       # screen angle from horizontal
X0=202.0                    # slot centre (front skirt slot 142.5..261.5)
SLOT=(143.0,261.0)
ZTOP,ZBOT=-58.1,-123.4      # extrusion bottom face; base bottom (~1.5 mm above the table / skirt bottom -124.9)
YFACE=-38.0                 # skirt / extrusion front face
b=np.radians(BETA); c,s=np.cos(b),np.sin(b)
PCB_BACK_N=14.0             # bar back plane n=0 ... standoffs to n=14 (ear/PCB back)
GLASS_N=PCB_BACK_N+9.3
GLASS_GAP=float(sys.argv[2]) if len(sys.argv)>2 else 3.0   # glass top below the buffer underside
# place screen frame: top of bars (v=62,n=-3) 2 mm in front of the skirt face; highest point (glass top front) 1.5 mm under the buffer
P0y=YFACE-2.0-62*c-3*s
P0z=(ZTOP-GLASS_GAP)-(49.85*s+GLASS_N*c)
def M():
    m=np.eye(4); m[:3,:3]=np.array([[1,0,0],[0,c,-s],[0,s,c]]); m[:3,3]=[X0,P0y,P0z]; return m
def ubox(u0,u1,v0,v1,n0,n1):
    bx=box(extents=[u1-u0,v1-v0,n1-n0],transform=T([(u0+u1)/2,(v0+v1)/2,(n0+n1)/2])); bx.apply_transform(M()); return bx
def ucyl(r,u,v,n0,n1,sec=48):
    cy=cylinder(radius=r,height=n1-n0,sections=sec,transform=T([u,v,(n0+n1)/2])); cy.apply_transform(M()); return cy
def pbox(x0,x1,y0,y1,z0,z1): return box(extents=[x1-x0,y1-y0,z1-z0],transform=T([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]))
def to_p(u,v,n): return np.array([X0+u,P0y+v*c-n*s,P0z+v*s+n*c])
# --- gussets: YZ polygons between the deck underside (n=-3 plane) and the slot interior (Y<=-20), extruded in X
def gusset(xc,t=10.0):
    a=to_p(0,-200,-3); bb=to_p(0,200,-3)           # deck underside line in YZ
    big=Polygon([(-20,ZTOP),(-20,ZBOT),(-400,ZBOT),(-400,ZTOP)])
    # half-plane behind (below) the deck line
    d=np.array([bb[1]-a[1],bb[2]-a[2]]); d/=np.linalg.norm(d); nrm=np.array([-d[1],d[0]])  # points up-forward
    far=np.array([a[1],a[2]])-nrm*500
    hp=Polygon([(a[1],a[2]),(bb[1],bb[2]),(bb[1]-nrm[0]*500,bb[2]-nrm[1]*500),(a[1]-nrm[0]*500,a[2]-nrm[1]*500)])
    poly=big.intersection(hp.union(Polygon([(-38.5,ZTOP),(-38.5,ZBOT),(0,ZBOT),(0,ZTOP)]))).buffer(0)   # behind the skirt face: up to the tab
    g=extrude_polygon(poly,t)            # polygon in XY -> map (x->Y, y->Z), extrude along Z -> X
    m=np.array([[0,0,1,xc-t/2],[1,0,0,0],[0,1,0,0],[0,0,0,1]]); g.apply_transform(m); return g
GX=(152.0,252.0)
parts=[gusset(GX[0]),gusset(GX[1])]
# --- face plate in the slot + top tab under the extrusion (2x M5 T-nut into the bottom slot, like the skirts)
parts.append(pbox(SLOT[0],SLOT[1],YFACE,YFACE+3.0,ZBOT,ZTOP))
parts.append(pbox(SLOT[0],SLOT[1],YFACE,-20.0,ZTOP-6.0,ZTOP))
# --- deck under the screen + bars carrying the standoffs
parts.append(ubox(-60,60,-62,62,-3,0))
for v0,v1 in [(51,63),(-63,-51)]: parts.append(ubox(-86,86,v0,v1,-3,5))
# standoffs (per-hole spacing from the builder's calipers; connector end = left, u<0)
HOLES=[(-78.30,57.23),(78.30,56.88),(-78.18,-57.23),(78.18,-56.88)]
for u,v in HOLES: parts.append(ucyl(3.5,u,v,0,PCB_BACK_N))
body=U(*parts)
# --- cuts
cuts=[]
for u,v in HOLES: cuts.append(ucyl(1.1,u,v,PCB_BACK_N-10,PCB_BACK_N+1,24))      # M2.5 self-tap pilot
for u0,u1,v0,v1 in [(-50,-8,-40,40),(8,50,-40,40)]: cuts.append(ubox(u0,u1,v0,v1,-10,1))   # deck windows: cooling + cables
for x in (172.0,232.0):                                                          # M5 holes in the top tab, slot centre Y -28
    cuts.append(cylinder(radius=2.75,height=20,sections=32,transform=T([x,-28,ZTOP])))
    cuts.append(cylinder(radius=5.5,height=40,sections=32,transform=T([x,-28,ZTOP-6-20])))   # screwdriver/head access from below
cuts.append(pbox(160,195,YFACE-1,YFACE+4,-112,-90))                              # cable window to the bay
body=D(body,*cuts)
env=pbox(100,300,-300,-15,ZBOT,ZTOP)
body=I(body,env)
body.export(OUT+'screen_mount_7in_tilt.stl')
# screen dummy for CAD
dummy=U(ubox(-82.25,82.25,-49.85,49.85,PCB_BACK_N+1.5,GLASS_N),ubox(-80,80,-58.5,58.5,PCB_BACK_N,PCB_BACK_N+1.5))
dummy.export(OUT+'screen_ZC070I-C_dummy.stl')
allp=np.vstack([body.vertices,dummy.vertices])
print('beta',BETA,'watertight',body.is_watertight,'vol',round(body.volume),'body bounds',body.bounds.round(1).tolist())
print('with screen: Z',allp[:,2].min().round(1),allp[:,2].max().round(1),' Y front',allp[:,1].min().round(1))
