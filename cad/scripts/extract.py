"""Extract named subtrees from a big STEP into a small STEP (global coords)."""
import sys
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS_Compound
from OCP.BRep import BRep_Builder
import pickle
src=sys.argv[1]; pats=sys.argv[3].split("|")
doc=TDocStd_Document(TCollection_ExtendedString("d"))
r=STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile(src); r.Transfer(doc)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"
found={}
def walk(l,loc,path):
    real=l; ref=TDF_Label()
    if st.IsReference_s(l):
        st.GetReferredShape_s(l,ref); real=ref; loc=loc.Multiplied(st.GetLocation_s(l))
    nm=name(l); p=path+"/"+nm
    for pat in pats:
        if pat in nm and pat not in found.get("_done",""):
            found.setdefault(pat,[]).append((p, st.GetShape_s(real).Moved(loc))); return
    if st.IsAssembly_s(real):
        seq=TDF_LabelSequence(); st.GetComponents_s(real,seq)
        for i in range(1,seq.Length()+1): walk(seq.Value(i),loc,p)
seq=TDF_LabelSequence(); st.GetFreeShapes(seq)
for i in range(1,seq.Length()+1): walk(seq.Value(i),TopLoc_Location(),"")
b=BRep_Builder(); 
for pat,items in found.items():
    for p,s in items: print(pat,"->",p[-100:])
w=STEPControl_Writer()
from OCP.Interface import Interface_Static
for pat,items in found.items():
    for p,s in items: w.Transfer(s,STEPControl_AsIs)
w.Write(sys.argv[2])
