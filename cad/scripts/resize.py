"""Resize the public Voron 2.4r2 (250) STEP to the builder's 400.
Rule per axis: s(v) = shift for coordinate v. A node whose extent on an axis is
below RIGID moves as one rigid unit by s(centre). Larger leaves are stretched
(affine) so their ends follow s(). Assemblies recurse."""
import sys, json, time
from OCP.STEPCAFControl import STEPCAFControl_Reader, STEPCAFControl_Writer
from OCP.STEPControl import STEPControl_AsIs
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_ColorTool, XCAFDoc_DocumentTool, XCAFDoc_ColorGen, XCAFDoc_ColorSurf, XCAFDoc_ColorCurv
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString
from OCP.Quantity import Quantity_Color
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.TopLoc import TopLoc_Location
from OCP.gp import gp_GTrsf, gp_Trsf, gp_Vec, gp_Mat, gp_XYZ
from OCP.BRepBuilderAPI import BRepBuilderAPI_GTransform, BRepBuilderAPI_Transform
from OCP.Interface import Interface_Static

SRC, DST = sys.argv[1], sys.argv[2]
P = json.load(open(sys.argv[3]))  # params
CX, CY, ZC = P["cx"], P["cy"], P["zc"]
DX, DY, DZ = P["dx"], P["dy"], P["dz"]
BAND, RIGID_XY, RIGID_Z = P["band"], P["rigid_xy"], P["rigid_z"]
def sx(v): return 0 if abs(v-CX) < BAND else (DX/2 if v > CX else -DX/2)
def sy(v): return 0 if abs(v-CY) < BAND else (DY/2 if v > CY else -DY/2)
def sz(v): return DZ if v > ZC else 0
S = (sx, sy, sz); RIG = (RIGID_XY, RIGID_XY, RIGID_Z)

t0=time.time()
doc=TDocStd_Document(TCollection_ExtendedString("in"))
r=STEPCAFControl_Reader(); r.SetNameMode(True); r.SetColorMode(True)
r.ReadFile(SRC); r.Transfer(doc); print("read", round(time.time()-t0), flush=True)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); ct=XCAFDoc_DocumentTool.ColorTool_s(doc.Main())

def name(l):
    a=TDataStd_Name()
    return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"
def color(*labels):
    c=Quantity_Color()
    for l in labels:
        for t in (XCAFDoc_ColorSurf, XCAFDoc_ColorGen):
            if XCAFDoc_ColorTool.GetColor_s(l,t,c): return c
    return None

# build in-memory tree
def build(l, loc, inherited_col):
    real=l; ref=TDF_Label()
    if st.IsReference_s(l):
        st.GetReferredShape_s(l,ref); real=ref; loc=loc.Multiplied(st.GetLocation_s(l))
    nm=name(l).rsplit(":",1)[0] if st.IsReference_s(l) else name(l)
    col=color(l, real) or inherited_col
    node={"name":nm, "kids":[], "shape":None, "col":col}
    b=Bnd_Box()
    if st.IsAssembly_s(real):
        seq=TDF_LabelSequence(); st.GetComponents_s(real,seq)
        for i in range(1,seq.Length()+1):
            k=build(seq.Value(i),loc,col)
            if k is not None: node["kids"].append(k); b.Add(k["bb"])
    else:
        s=st.GetShape_s(real).Moved(loc)
        BRepBndLib.Add_s(s,b,True)
        if b.IsVoid() or max(abs(v) for v in b.Get()) > P.get("drop_beyond", 1e9):
            print("dropped", nm, None if b.IsVoid() else [round(v) for v in b.Get()]); return None
        node["shape"]=s
    node["bb"]=b
    return node
roots=[]
seq=TDF_LabelSequence(); st.GetFreeShapes(seq)
for i in range(1,seq.Length()+1): roots.append(build(seq.Value(i),TopLoc_Location(),None))
print("tree", round(time.time()-t0), flush=True)

log=[]
def transform(node, fixed, path):
    """fixed[a] = translation already decided by a rigid ancestor, or None."""
    lo=node["bb"].Get(); mn=lo[:3]; mx=lo[3:]
    fixed=list(fixed)
    for a in range(3):
        if fixed[a] is None and (mx[a]-mn[a]) < RIG[a]:
            fixed[a]=S[a]((mn[a]+mx[a])/2)
    p=path+"/"+node["name"]
    if node["kids"]:
        for k in node["kids"]: transform(k, fixed, p)
        return
    scale=[1,1,1]; off=[0,0,0]
    for a in range(3):
        if fixed[a] is not None: off[a]=fixed[a]
        else:
            a0,b0=mn[a],mx[a]; a1,b1=a0+S[a](a0), b0+S[a](b0)
            k=(b1-a1)/(b0-a0); scale[a]=k; off[a]=a1-k*a0
    if scale==[1,1,1]:
        if off!=[0,0,0]:
            t=gp_Trsf(); t.SetTranslation(gp_Vec(*off))
            node["shape"]=node["shape"].Moved(TopLoc_Location(t))
    else:
        g=gp_GTrsf(); m=gp_Mat(scale[0],0,0,0,scale[1],0,0,0,scale[2])
        g.SetVectorialPart(m); g.SetTranslationPart(gp_XYZ(*off))
        node["shape"]=BRepBuilderAPI_GTransform(node["shape"],g,True).Shape()
        log.append({"path":p,"scale":[round(x,4) for x in scale],"len_before":[round(mx[i]-mn[i],1) for i in range(3)]})
for rt in roots: transform(rt,[None,None,None],"")
print("transformed", round(time.time()-t0), len(log), "stretched", flush=True)
json.dump(log,open(DST+".stretched.json","w"),indent=1)

out=TDocStd_Document(TCollection_ExtendedString("out"))
ost=XCAFDoc_DocumentTool.ShapeTool_s(out.Main()); oct_=XCAFDoc_DocumentTool.ColorTool_s(out.Main())
cache={}
def emit(node, parent):
    if node["kids"]:
        lab=ost.NewShape()
        for k in node["kids"]: emit(k, lab)
    else:
        sh=node["shape"]; key=(sh.TShape().__hash__(), sh.Orientation())
        loc=sh.Location()
        if key in cache: lab=cache[key]
        else:
            lab=ost.AddShape(sh.Located(TopLoc_Location()), False); cache[key]=lab
            if node["col"] is not None: oct_.SetColor(lab,node["col"],XCAFDoc_ColorSurf)
            TDataStd_Name.Set_s(lab, TCollection_ExtendedString(node["name"]))
        c=ost.AddComponent(parent, lab, loc)
        TDataStd_Name.Set_s(c, TCollection_ExtendedString(node["name"]))
        return lab
    TDataStd_Name.Set_s(lab, TCollection_ExtendedString(node["name"]))
    if parent is not None:
        c=ost.AddComponent(parent, lab, TopLoc_Location())
        TDataStd_Name.Set_s(c, TCollection_ExtendedString(node["name"]))
    return lab
top=ost.NewShape(); TDataStd_Name.Set_s(top, TCollection_ExtendedString(P.get("title","Voron 2.4 400")))
for rt in roots:
    for k in rt["kids"]: emit(k, top)
ost.UpdateAssemblies()
Interface_Static.SetCVal_s("write.step.schema","AP214")
w=STEPCAFControl_Writer(); w.SetNameMode(True); w.SetColorMode(True)
w.Transfer(out, STEPControl_AsIs); w.Write(DST)
print("written", round(time.time()-t0), flush=True)
