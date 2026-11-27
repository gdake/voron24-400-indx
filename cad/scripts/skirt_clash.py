import sys, numpy as np, trimesh, json
from scipy.spatial import cKDTree
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString
from OCP.TopLoc import TopLoc_Location
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE
from OCP.BRep import BRep_Tool
from OCP.TopoDS import TopoDS
sk={p:trimesh.load(f'/root/cad/skirts/out_{p}.stl') for p in ['front_a','front_b','left_front','left_rear','right_front','right_rear','rear_center']}
env=np.array([m.bounds for m in sk.values()]); lo=env[:,0].min(0)-3; hi=env[:,1].max(0)+3
doc=TDocStd_Document(TCollection_ExtendedString("d"))
r=STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile(sys.argv[1]); r.Transfer(doc)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"
def tri(s):
    BRepMesh_IncrementalMesh(s,0.1,False,0.3,True); V=[];F=[];off=0
    e=TopExp_Explorer(s,TopAbs_FACE)
    while e.More():
        f=TopoDS.Face_s(e.Current()); loc=TopLoc_Location(); t=BRep_Tool.Triangulation_s(f,loc)
        if t is not None:
            tr=loc.Transformation()
            for i in range(1,t.NbNodes()+1):
                p=t.Node(i).Transformed(tr); V.append((p.X(),p.Y(),p.Z()))
            for i in range(1,t.NbTriangles()+1):
                a,b,c=t.Triangle(i).Get(); F.append((a-1+off,b-1+off,c-1+off))
            off+=t.NbNodes()
        e.Next()
    return np.array(V),np.array(F)
leaves=[]
def walk(l,loc,path):
    real=l; ref=TDF_Label()
    if st.IsReference_s(l): st.GetReferredShape_s(l,ref); real=ref; loc=loc.Multiplied(st.GetLocation_s(l))
    nm=name(l); p=path+"/"+nm
    if st.IsAssembly_s(real):
        seq=TDF_LabelSequence(); st.GetComponents_s(real,seq)
        for i in range(1,seq.Length()+1): walk(seq.Value(i),loc,p)
    else:
        s=st.GetShape_s(real).Moved(loc); b=Bnd_Box(); BRepBndLib.Add_s(s,b)
        if b.IsVoid(): return
        x0,y0,z0,x1,y1,z1=b.Get()
        if x1<lo[0] or x0>hi[0] or y1<lo[1] or y0>hi[1] or z1<lo[2] or z0>hi[2]: return
        leaves.append((p,s))
seq=TDF_LabelSequence(); st.GetFreeShapes(seq)
for i in range(1,seq.Length()+1): walk(seq.Value(i),TopLoc_Location(),"")
print(len(leaves),'leaves near skirts',flush=True)
skpts={k:np.vstack([m.vertices,m.sample(30000)]) for k,m in sk.items()}
rows=[]
for p,s in leaves:
    seg=p.split('/')
    if '/Skirt' in p and seg[-1].split(' ')[0] in ('250','300','350'): continue
    V,F=tri(s)
    if len(V)==0: continue
    lm=trimesh.Trimesh(V,F,process=True)
    lp=np.vstack([lm.vertices,lm.sample(min(20000,max(2000,len(F)*3)))])
    T=cKDTree(lp)
    for k,m in sk.items():
        bb=m.bounds
        if (lp.max(0)<bb[0]-3).any() or (lp.min(0)>bb[1]+3).any(): continue
        d=T.query(skpts[k])[0].min()
        inside=m.contains(lp).sum()
        rows.append((d,int(inside),k,p))
rows.sort()
for d,ins,k,p in rows[:40]: print(f'{d:6.2f} inside_pts {ins:5d}  {k:12s} {p[-95:]}')
json.dump(rows,open('/root/cad/skirts/clash.json','w'))
