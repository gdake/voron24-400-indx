"""Left-rear side skirt (side_skirt_a_400, the LEFT REAR piece) with the 1in sleeve gland for the side-mounted Pi/Link box.
Same gland as keystone_gland.py: 26 mm hole through the 4 mm plate, split collar bore 25.0 (local Z 4..18), corner-side half fixed
with 2x M3 heat-set pockets, separate clamp half with 2x M3x12. Hex vents around the gland are filled solid.
Works in a rotated frame: X = length from the corner end, Y = skirt height, Z = depth (plate at Z 0..4)."""
import trimesh, numpy as np, json
from trimesh.creation import box, cylinder
from trimesh.transformations import translation_matrix as T, rotation_matrix as R
U=lambda *a: trimesh.boolean.union(list(a),engine='manifold')
D=lambda a,*b: trimesh.boolean.difference([a,*b],engine='manifold')
I=lambda *a: trimesh.boolean.intersection(list(a),engine='manifold')
SRC='build/skirts400/stl/side_skirt_a_400_x2.stl'
OUT='build/skirts400/side-gland/'
# rebuild the stretched part in memory (reloaded STL has float-merge non-manifold edges)
_m=trimesh.load('upstream/01-Voron-2.4R2/STLs/Skirts/350/side_skirt_a_350_x2.stl')
def _slab(m,ax,a,b):
    lo,hi=m.bounds; c=(lo+hi)/2; size=(hi-lo)+20; c=c.copy(); c[ax]=(a+b)/2; size[ax]=b-a
    return I(m,box(extents=size,transform=T(c)))
_lo,_hi=_m.bounds[0][1],_m.bounds[1][1]; _c=_lo+88.0
_a=_slab(_m,1,_lo-1,_c+0.5); _b=_slab(_m,1,_c-25-0.5,_hi+1); _b.apply_translation([0,25,0])
orig=U(_a,_b)
# frame change: rotated X = stl y - ymin (length from corner), rotated Y = stl x - xmin (height), Z same -> mirror-free rotation needs Z flip;
# use a proper rotation: X=y, Y=-x  then shift
Rm=np.array([[0,1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]],float)
src=orig.copy(); src.apply_transform(Rm); sh=-src.bounds[0]; src.apply_translation(sh)
L,H,_=src.extents
CX,CY=44.0,H/2           # 44 mm from the corner end, mid-height
HOLE=26.0; BORE=25.0; COL_OD=32.0; Z0,Z1=4.0,18.0
LUG_W,LUG_T=10.0,8.0; LUG_Y=COL_OD/2+LUG_W/2-1
INS_D=4.0; CLR_D=3.4; HEAD_D=6.0
def bx(x0,x1,y0,y1,z0,z1): return box(extents=[x1-x0,y1-y0,z1-z0],transform=T([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]))
def cyl(r,z0,z1,x=CX,y=CY): return cylinder(radius=r,height=z1-z0,sections=96,transform=T([x,y,(z0+z1)/2]))
def cylx(r,x0,x1,y,z):
    c=cylinder(radius=r,height=x1-x0,sections=48); c.apply_transform(R(np.pi/2,[0,1,0])); c.apply_translation([(x0+x1)/2,y,z]); return c
panel=U(src,bx(CX-23,CX+22,5.5,H-5.5,0,4))                       # fill the hex vents around the gland
panel=D(panel,cyl(COL_OD/2+0.2,4,20))
zc=(Z0+Z1)/2
collar=U(cyl(COL_OD/2,Z0-0.5,Z1),bx(CX-LUG_T,CX+LUG_T,CY-LUG_Y-LUG_W/2,CY+LUG_Y+LUG_W/2,Z0-0.5,Z1))
collar=D(collar,cyl(BORE/2,0,30))
fixed=I(collar,bx(-50,CX,-50,150,-5,40)); clamp=I(collar,bx(CX+1.0,300,-50,150,Z0,40))
for s in (-1,1):
    y=CY+s*LUG_Y
    fixed=D(fixed,cylx(INS_D/2,CX-6.5,CX+1,y,zc))
    clamp=D(clamp,cylx(CLR_D/2,CX-1,CX+LUG_T+1,y,zc))
    clamp=D(clamp,cylx(HEAD_D/2,CX+LUG_T-2.5,CX+LUG_T+1,y,zc))
panel=D(panel,bx(CX+0.5,CX+LUG_T+1.5,CY-LUG_Y-LUG_W/2-1,CY+LUG_Y+LUG_W/2+1,4,21))
panel=U(panel,fixed)
panel=D(panel,cyl(HOLE/2,-1,5),cyl(BORE/2,-1,30))
env=bx(0,L,0,H,0,20); panel=I(panel,env); clamp=I(clamp,env)
inv=np.linalg.inv(Rm)
for mesh,name in [(panel,'side_skirt_a_400_LEFT-REAR_sleeve-gland.stl'),(clamp,'sleeve_gland_clamp_half_assembled_in-side-skirt-coords.stl')]:
    m=mesh.copy(); m.apply_translation(-sh); m.apply_transform(inv); m.export(OUT+name)
c=clamp.copy(); c.apply_transform(R(-np.pi/2,[0,1,0])); c.apply_translation(-c.bounds[0]); c.export(OUT+'sleeve_gland_clamp_half.stl')
# gland centre in original STL coords, then printer coords via the CAD placement (model + 75)
p=np.array([CX,CY,0.0])-sh; p=(inv@np.r_[p,1])[:3]
P=json.load(open('build/cad-model/skirts400_placed/placement.json'))['left_rear']
Mx=np.array(P['M']); 
# placement M was computed for the STL as loaded (raw coords)
q=(Mx@np.r_[p,1])[:3]+np.array([75,75,0])
q2=(Mx@np.r_[p+np.array([0,0,20.0]),1])[:3]+np.array([75,75,0])
print('panel watertight',panel.is_watertight,'gland centre STL',p.round(2),'printer inner-plate',q.round(1),'outer',q2.round(1))
