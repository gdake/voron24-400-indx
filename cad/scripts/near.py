import sys, json, numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0,'/root/cad/scripts')
from OCP.STEPControl import STEPControl_Reader
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString
from OCP.TopLoc import TopLoc_Location
exec(open('/root/cad/scripts/reach.py').read().split("doc=TDocStd_Document")[0].split("def pts")[0])
src=open('/root/cad/scripts/reach.py').read()
exec("def pts"+src.split("def pts")[1].split("doc=TDocStd_Document")[0])
def named(path):
    doc=TDocStd_Document(TCollection_ExtendedString("d"))
    r=STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile(path); r.Transfer(doc)
    st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); out={}
    def name(l):
        a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"
    def walk(l,loc,path):
        real=l; ref=TDF_Label()
        if st.IsReference_s(l): st.GetReferredShape_s(l,ref); real=ref; loc=loc.Multiplied(st.GetLocation_s(l))
        p=path+"/"+name(l)
        if st.IsAssembly_s(real):
            seq=TDF_LabelSequence(); st.GetComponents_s(real,seq)
            for i in range(1,seq.Length()+1): walk(seq.Value(i),loc,p)
        else: out[p]=st.GetShape_s(real).Moved(loc)
    seq=TDF_LabelSequence(); st.GetFreeShapes(seq)
    for i in range(1,seq.Length()+1): walk(seq.Value(i),TopLoc_Location(),"")
    return out
def plain(path):
    r=STEPControl_Reader(); r.ReadFile(path); r.TransferRoots()
    return [r.Shape(i) for i in range(1,r.NbShapes()+1)]
s3=named(sys.argv[1]); rep=json.load(open(sys.argv[1]+".report.json"))
P={k.split('/')[-1]:pts(v,0.5) for k,v in s3.items()}
drv=np.vstack([pts(s,0.5) for s in plain(sys.argv[2])])
belts=np.vstack([pts(s,0.5) for s in plain(sys.argv[3])])
Td=cKDTree(drv); Tb=cKDTree(belts)
for k in P:
    if 'bracket' in k or 'rail' in k:
        print(f"{k[:45]:45s} nearest drive-frame pt {Td.query(P[k])[0].min():6.2f}  nearest belt/wiring pt {Tb.query(P[k])[0].min():6.2f}")
# head at docking for T0 and T7 vs brackets and rail
head=[k for k in P if not k.startswith(('Dock','A3','2020'))]
H=np.vstack([P[k] for k in head])+np.array([0,rep['dy_dock'],0])
for name in [k for k in P if 'bracket' in k]+[k for k in P if 'rail' in k]:
    T=cKDTree(P[name])
    for cx in (rep['tool_centres_x'][0], rep['tool_centres_x'][-1]):
        print(f"head at dock x={cx}: nearest {name[:30]} {T.query(H+np.array([cx-127,0,0]))[0].min():.2f}")
