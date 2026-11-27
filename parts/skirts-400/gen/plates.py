"""Write unsliced 3MF plates (P1S 256x256) for the 400 skirts. the builder slices in Orca with his ABS profile."""
import trimesh, numpy as np, zipfile, os
O='build/skirts400/stl/'; S='upstream/01-Voron-2.4R2/STLs/Skirts/'
OUT='build/3mf/'
def load(f, rotz=0):
    m=trimesh.load(f)
    if rotz: m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(rotz),[0,0,1]))
    m.apply_translation(-m.bounds[0]); return m
def write3mf(path, items):
    # items: list of (name, mesh, x, y) with mesh min corner placed at (x,y) relative to plate, plate centred at 128,128 by layout
    allb=np.array([[x,y,x+m.extents[0],y+m.extents[1]] for _,m,x,y in items]); w=allb[:,2].max(); h=allb[:,3].max()
    ox,oy=128-w/2,128-h/2; assert w<=250 and h<=250,(w,h)
    objs=[];build=[]
    for i,(n,m,x,y) in enumerate(items,1):
        v=''.join(f'<vertex x="{a:.4f}" y="{b:.4f}" z="{c:.4f}"/>' for a,b,c in m.vertices)
        t=''.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in m.faces)
        objs.append(f'<object id="{i}" name="{n}" type="model"><mesh><vertices>{v}</vertices><triangles>{t}</triangles></mesh></object>')
        build.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {x+ox:.3f} {y+oy:.3f} 0"/>')
    model=('<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
           f'<resources>{"".join(objs)}</resources><build>{"".join(build)}</build></model>')
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',model)
    print(path, round(w,1),'x',round(h,1))
G=8
# Plate 1: rear centre + front a + front b
r=load(O+'rear_center_skirt_400.stl'); fa=load(O+'front_skirt_a_400.stl'); fb=load(O+'front_skirt_b_400.stl')
y=0; it=[]
for n,m in [('rear_center_skirt_400',r),('front_skirt_a_400',fa),('front_skirt_b_400',fb)]:
    it.append((n,m,(r.extents[0]-m.extents[0])/2,y)); y+=m.extents[1]+G
write3mf(OUT+'S7_main_400-skirts_1-rear-center_front-a-b.3mf',it)
# Plate 2: 4 side skirts (3 upright + 1 turned 90)
sa=load(O+'side_skirt_a_400_x2.stl'); sb=load(O+'side_skirt_b_400_x2.stl'); sb90=load(O+'side_skirt_b_400_x2.stl',90)
it=[('side_skirt_a_400 #1',sa,0,0),('side_skirt_a_400 #2',sa,sa.extents[0]+G,0),('side_skirt_b_400 #1',sb,2*(sa.extents[0]+G),0),
    ('side_skirt_b_400 #2',sb90,0,sa.extents[1]+G)]
write3mf(OUT+'S7_main_400-skirts_2-sides-x4.3mf',it)
# Plate 3: stock side fan supports x2 (unchanged part, not printed yet)
fs=load(S+'side_fan_support_x2.STL')
write3mf(OUT+'S7_main_400-skirts_3-side-fan-supports-x2.3mf',[('side_fan_support #1',fs,0,0),('side_fan_support #2',fs,fs.extents[0]+G,0)])
