"""Fast reach check with meshes: per (y,z) cell compare head x-extent with front drive frame x-extent."""
import json, sys, numpy as np
from OCP.STEPControl import STEPControl_Reader
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString
from OCP.TopLoc import TopLoc_Location
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE
from OCP.BRep import BRep_Tool
from OCP.TopoDS import TopoDS
def pts(shape, defl=0.4):
    BRepMesh_IncrementalMesh(shape, defl, False, 0.5, True)
    out=[]; e=TopExp_Explorer(shape,TopAbs_FACE)
    while e.More():
        f=TopoDS.Face_s(e.Current()); loc=TopLoc_Location()
        tri=BRep_Tool.Triangulation_s(f,loc)
        if tri is not None:
            tr=loc.Transformation()
            for i in range(1,tri.NbNodes()+1):
                p=tri.Node(i).Transformed(tr); out.append((p.X(),p.Y(),p.Z()))
            # also triangle centroids for denser sampling
            for i in range(1,tri.NbTriangles()+1):
                a,b,c=tri.Triangle(i).Get()
                P=[tri.Node(k).Transformed(tr) for k in (a,b,c)]
                out.append((sum(q.X() for q in P)/3,sum(q.Y() for q in P)/3,sum(q.Z() for q in P)/3))
        e.Next()
    return np.array(out)
doc=TDocStd_Document(TCollection_ExtendedString("d"))
r=STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile(sys.argv[1]); r.Transfer(doc)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"
head={}
def walk(l,loc,path):
    real=l; ref=TDF_Label()
    if st.IsReference_s(l): st.GetReferredShape_s(l,ref); real=ref; loc=loc.Multiplied(st.GetLocation_s(l))
    p=path+"/"+name(l)
    if st.IsAssembly_s(real):
        seq=TDF_LabelSequence(); st.GetComponents_s(real,seq)
        for i in range(1,seq.Length()+1): walk(seq.Value(i),loc,p)
    elif "INDX head" in p: head[name(l)]=st.GetShape_s(real).Moved(loc)
seq=TDF_LabelSequence(); st.GetFreeShapes(seq)
for i in range(1,seq.Length()+1): walk(seq.Value(i),TopLoc_Location(),"")
rep=json.load(open(sys.argv[1]+".report.json")); dy=rep["dy_dock"]
H={k:pts(v)+np.array([0,dy,0]) for k,v in head.items()}
rr=STEPControl_Reader(); rr.ReadFile(sys.argv[2]); rr.TransferRoots()
F=[pts(rr.Shape(i),0.5) for i in range(1,rr.NbShapes()+1)]
F=[f for f in F if len(f)]
front=[f for f in F if f[:,1].mean()<0]
left=[f for f in front if f[:,0].mean()<127]; right=[f for f in front if f[:,0].mean()>127]
L=np.vstack(left); R=np.vstack(right)
print("left frame pts",len(L),"x",L[:,0].min().round(1),L[:,0].max().round(1),"y",L[:,1].min().round(1),L[:,1].max().round(1),"z",L[:,2].min().round(1),L[:,2].max().round(1))
print("right frame x",R[:,0].min().round(1),R[:,0].max().round(1))
G=2.0
def cells(P): return set(map(tuple,np.floor(P[:,1:]/G).astype(int)))
def ext(P,fn):
    d={}
    for (c,x) in zip(map(tuple,np.floor(P[:,1:]/G).astype(int)),P[:,0]):
        d[c]=fn(d.get(c,x),x)
    return d
Lmax=ext(L,max); Rmin=ext(R,min)
res={}
for k,P in H.items():
    hmin=ext(P,min); hmax=ext(P,max)
    # head at tool centre cx: head x = P.x + (cx-127). Need hmin+cx-127 >= Lmax  -> cx >= Lmax - hmin + 127
    reqL=[(Lmax[c]-hmin[c]+127, c) for c in hmin if c in Lmax]
    reqR=[(Rmin[c]-hmax[c]+127, c) for c in hmax if c in Rmin]
    res[k]=(max(reqL) if reqL else None, min(reqR) if reqR else None)
for k,(l,r_) in res.items():
    print(f"{k[:42]:42s} min centre x(left) {('%.1f @y,z=%s'%(l[0],tuple(v*G for v in l[1]))) if l else '-':28s} max centre x(right) {('%.1f @y,z=%s'%(r_[0],tuple(v*G for v in r_[1]))) if r_ else '-'}")
allL=max(v[0][0] for v in res.values() if v[0]); allR=min(v[1][0] for v in res.values() if v[1])
print("OVERALL tool centre x range at docking Y:", round(allL,1), "..", round(allR,1), " span", round(allR-allL,1))
for n in (7,8,9):
    print(n,"docks -> max pitch", round((allR-allL)/(n-1),1))
