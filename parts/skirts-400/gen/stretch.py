"""Stretch stock Voron 2.4 350 skirts to 400 by inserting one 25 mm vent-pattern period
(same way the stock sizes grow: 300->350 adds 25 mm per front/side piece, 2x25 in the rear centre)."""
import trimesh, numpy as np, sys
SRC='upstream/01-Voron-2.4R2/STLs/Skirts/350/'
OUT='build/skirts400/stl/'
P=25.0; E=0.5
# file, axis, cuts (offset from part min along axis, in 350 coords)
JOBS=[('front_skirt_a_350.stl','front_skirt_a_400.stl',0,[113.0]),
      ('front_skirt_b_350.stl','front_skirt_b_400.stl',0,[113.0]),
      ('side_skirt_a_350_x2.stl','side_skirt_a_400_x2.stl',1,[88.0]),
      ('side_skirt_b_350_x2.stl','side_skirt_b_400_x2.stl',1,[88.0]),
      ('rear_center_skirt_350.stl','rear_center_skirt_400.stl',0,[37.0,170.0])]
def slab(m,ax,a,b):
    lo,hi=m.bounds; ext=hi-lo
    c=(lo+hi)/2; size=ext+20
    c=c.copy(); c[ax]=(a+b)/2; size[ax]=b-a
    box=trimesh.creation.box(extents=size,transform=trimesh.transformations.translation_matrix(c))
    return trimesh.boolean.intersection([m,box],engine='manifold')
for src,dst,ax,cuts in JOBS:
    m=trimesh.load(SRC+src); lo=m.bounds[0][ax]; hi=m.bounds[1][ax]
    edges=[lo-1]+[lo+c for c in cuts]+[hi+1]
    parts=[]
    for i in range(len(edges)-1):
        a=edges[i]-(P if i>0 else 0)-(E if i>0 else 0)
        b=edges[i+1]+(E if i<len(edges)-2 else 0)
        s=slab(m,ax,a,b); t=[0,0,0]; t[ax]=P*i; s.apply_translation(t); parts.append(s)
    r=trimesh.boolean.union(parts,engine='manifold')
    r.export(OUT+dst)
    print(dst,[round(x,2) for x in r.extents],'watertight',r.is_watertight,'vol',round(r.volume),'src vol',round(m.volume))
