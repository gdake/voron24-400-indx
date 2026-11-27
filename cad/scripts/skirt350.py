import sys
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString
from OCP.TopLoc import TopLoc_Location
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
doc=TDocStd_Document(TCollection_ExtendedString("d"))
r=STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile(sys.argv[1]); r.Transfer(doc)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def name(l):
    a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"
def walk(l,loc,path):
    real=l; ref=TDF_Label()
    if st.IsReference_s(l): st.GetReferredShape_s(l,ref); real=ref; loc=loc.Multiplied(st.GetLocation_s(l))
    nm=name(l); p=path+"/"+nm
    if '/Skirt' in p and nm.startswith('350'):
        s=st.GetShape_s(real).Moved(loc); BRepMesh_IncrementalMesh(s,0.05,False,0.2,True)
        fn=p.split('/')[-2].replace(' ','_')+'__'+nm.replace(' ','_').replace('(','').replace(')','')+'.stl'
        w=StlAPI_Writer(); w.Write(s,'/root/cad/skirts/'+fn); print(fn,p); return
    if st.IsAssembly_s(real):
        seq=TDF_LabelSequence(); st.GetComponents_s(real,seq)
        for i in range(1,seq.Length()+1): walk(seq.Value(i),loc,p)
seq=TDF_LabelSequence(); st.GetFreeShapes(seq)
for i in range(1,seq.Length()+1): walk(seq.Value(i),TopLoc_Location(),"")
