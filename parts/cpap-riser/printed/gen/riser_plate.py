import trimesh, numpy as np, zipfile
D='build/A13/cpap-riser/printed/'; OUT='build/3mf/'
def write3mf(path, items):
    allb=np.array([[x,y,x+m.extents[0],y+m.extents[1]] for _,m,x,y in items]); w=allb[:,2].max(); h=allb[:,3].max()
    ox,oy=128-w/2,128-h/2; assert w<=236 and h<=236,(w,h)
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
def load(n, roty=0, rotz=0):
    m=trimesh.load(D+n+'.stl')
    if roty: m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(roty),[0,1,0]))
    if rotz: m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(rotz),[0,0,1]))
    m.apply_translation(-m.bounds[0]); return m
L=load('riser_elbow_left_half',roty=90); R=load('riser_elbow_right_half',roty=-90)
s1=load('riser_seg1_base_deck-flange'); s2=load('riser_seg2_middle'); s3=load('riser_seg3_top')
for n,m in [('L',L),('R',R),('s1',s1),('s2',s2),('s3',s3)]: print(n,np.round(m.extents,1), 'watertight',m.is_watertight)
G=22  # room for 10 mm brims
it=[('riser_elbow_left_half (split face down)',L,0,0),('riser_elbow_right_half (split face down)',R,L.extents[0]+G,0)]
y=max(L.extents[1],R.extents[1])+G; x=0
for n,m in [('riser_seg1_base_deck-flange (flange down)',s1),('riser_seg2_middle',s2),('riser_seg3_top',s3)]:
    it.append((n,m,x,y)); x+=m.extents[0]+G+8
write3mf(OUT+'S7_main_cpap-riser_3-tube-segments_elbow-L-R.3mf',it)
