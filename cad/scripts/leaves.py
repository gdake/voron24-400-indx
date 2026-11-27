import sys, json, time, pickle
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.TopLoc import TopLoc_Location
doc=TDocStd_Document(TCollection_ExtendedString("doc"))
r=STEPCAFControl_Reader(); r.SetNameMode(True); r.SetColorMode(True)
r.ReadFile(sys.argv[1]); r.Transfer(doc)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    a=TDataStd_Name()
    return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"
out=[]
def walk(l,loc,path):
    real=l; ref=TDF_Label()
    if st.IsReference_s(l):
        st.GetReferredShape_s(l,ref); real=ref
        loc=loc.Multiplied(st.GetLocation_s(l))
    p=path+[name(l)]
    if st.IsAssembly_s(real):
        seq=TDF_LabelSequence(); st.GetComponents_s(real,seq)
        for i in range(1,seq.Length()+1): walk(seq.Value(i),loc,p)
    else:
        s=st.GetShape_s(real).Moved(loc)
        b=Bnd_Box(); BRepBndLib.Add_s(s,b,True)
        out.append({"path":"/".join(p),"proto":name(real),"bb":[round(v,1) for v in b.Get()]})
seq=TDF_LabelSequence(); st.GetFreeShapes(seq)
for i in range(1,seq.Length()+1): walk(seq.Value(i),TopLoc_Location(),[])
json.dump(out,open(sys.argv[2],"w"),indent=0); print(len(out))
