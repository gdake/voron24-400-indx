"""Rear keystone panel, one keystone + 1in (25 mm) braided-sleeve gland, for the Pi/Link enclosure sleeve.
Built from the stock Voron keystone_panel.stl (corner end = local X0 with the foot notch; outer face Z0; inner ribs to Z20).
Inner keystone slot (nearer the corner) is filled; a 26 mm hole + split collar (fixed half on panel, separate clamp half, 2x M3)
grips the sleeve end. Plugs (USB-A, HDMI, XT30) pass the 26 mm hole, so cables need no splitting at the panel.
"""
import trimesh, numpy as np
from trimesh.creation import box, cylinder
from trimesh.transformations import translation_matrix as T, rotation_matrix as R
U=lambda *a: trimesh.boolean.union(list(a),engine='manifold')
D=lambda a,*b: trimesh.boolean.difference([a,*b],engine='manifold')
I=lambda *a: trimesh.boolean.intersection(list(a),engine='manifold')
src=trimesh.load('upstream/01-Voron-2.4R2/STLs/Skirts/keystone_panel.stl')
src.apply_translation(-src.bounds[0])
OUT='build/skirts400/keystone-gland/'
CX,CY=64.0,33.4          # gland centre (local), 64 mm from the corner end, mid-height
HOLE=26.0; BORE=25.0; COL_OD=32.0; Z0,Z1=4.0,18.0
LUG_W,LUG_T=10.0,8.0     # lug size (along Y beyond collar, along X each side of split)
LUG_Y=COL_OD/2+LUG_W/2-1 # lug centre offset in Y
INS_D=4.0; CLR_D=3.4; HEAD_D=6.0
def bx(x0,x1,y0,y1,z0,z1): return box(extents=[x1-x0,y1-y0,z1-z0],transform=T([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]))
def cyl(r,z0,z1,x=CX,y=CY): return cylinder(radius=r,height=z1-z0,sections=96,transform=T([x,y,(z0+z1)/2]))
def cylx(r,x0,x1,y,z): 
    c=cylinder(radius=r,height=x1-x0,sections=48); c.apply_transform(R(np.pi/2,[0,1,0])); c.apply_translation([(x0+x1)/2,y,z]); return c
# 1) fill the inner keystone slot + its surround to plain 4 mm plate
panel=U(src,bx(50,80,9,58,0,4))
# clear old keystone snap features inside the collar footprint
panel=D(panel,cyl(COL_OD/2+0.2,4,20))
# 2) collar + lugs, split at X=CX
zc=(Z0+Z1)/2
collar=U(cyl(COL_OD/2,Z0-0.5,Z1),bx(CX-LUG_T,CX+LUG_T,CY-LUG_Y-LUG_W/2,CY+LUG_Y+LUG_W/2,Z0-0.5,Z1))
collar=D(collar,cyl(BORE/2,0,30))
fixed=I(collar,bx(-50,CX,-50,150,-5,40))          # corner side half, part of the panel
clamp=I(collar,bx(CX+1.0,200,-50,150,Z0,40))       # separate half, 1 mm gap so it pulls tight on the sleeve
clamp.apply_translation([0,0,0])
for s in (-1,1):
    y=CY+s*LUG_Y
    fixed=D(fixed,cylx(INS_D/2,CX-6.5,CX+1,y,zc))                 # M3 heat-set insert pocket, 6 deep
    clamp=D(clamp,cylx(CLR_D/2,CX-1,CX+LUG_T+1,y,zc))             # M3 clearance
    clamp=D(clamp,cylx(HEAD_D/2,CX+LUG_T-2.5,CX+LUG_T+1,y,zc))    # shallow counterbore
panel=D(panel,bx(CX+0.5,CX+LUG_T+1.5,CY-LUG_Y-LUG_W/2-1,CY+LUG_Y+LUG_W/2+1,4,21))   # room for the clamp half
panel=U(panel,fixed)
panel=D(panel,cyl(HOLE/2,-1,5),cyl(BORE/2,-1,30))
# keep everything inside the stock panel envelope
env=bx(0,118,0,66.8,0,20)
panel=I(panel,env); clamp=I(clamp,env)
panel.export(OUT+'keystone_panel_1jack_sleeve-gland_A.stl')
m=panel.copy(); m.apply_transform(trimesh.transformations.reflection_matrix([59,0,0],[1,0,0])); m.invert() if not m.is_winding_consistent else None
m.fix_normals(); m.export(OUT+'keystone_panel_1jack_sleeve-gland_B-mirrored.stl')
# clamp printed lying on its flat split face
c=clamp.copy(); c.apply_transform(R(-np.pi/2,[0,1,0])); c.apply_translation(-c.bounds[0]); c.export(OUT+'sleeve_gland_clamp_half.stl')
for n,x in [('panel',panel),('mirror',m),('clamp',c)]: print(n,x.is_watertight,[round(v,1) for v in x.extents],round(x.volume))
# clamp half in assembled pose, same local coords as the panel STLs (for CAD placement)
clamp.export(OUT+'sleeve_gland_clamp_half_assembled_in-panel-A-coords.stl')
cb=clamp.copy(); cb.apply_transform(trimesh.transformations.reflection_matrix([59,0,0],[1,0,0])); cb.fix_normals()
cb.export(OUT+'sleeve_gland_clamp_half_assembled_in-panel-B-coords.stl')
print('clamp B bounds',cb.bounds.round(2).tolist())
