"""Build the INDX package (head on Bondtech MGN12H carriage, Beacon, 2020 front dock rail, 8 docks)
in the coordinates of the resized 400 model (stage 1/2)."""
import json, math
from OCP.STEPCAFControl import STEPCAFControl_Reader, STEPCAFControl_Writer
from OCP.STEPControl import STEPControl_AsIs, STEPControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorSurf, XCAFDoc_ColorTool
from OCP.TDF import TDF_LabelSequence, TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.TCollection import TCollection_ExtendedString
from OCP.Quantity import Quantity_Color, Quantity_TOC_RGB
from OCP.TopLoc import TopLoc_Location
from OCP.gp import gp_Trsf, gp_Vec, gp_Ax1, gp_Pnt, gp_Dir, gp_Mat
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.RWStl import RWStl
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace, BRepBuilderAPI_Sewing, BRepBuilderAPI_MakeSolid
from OCP.TopoDS import TopoDS
from OCP.Interface import Interface_Static
import sys
IN="/root/cad/indx/"
out_path=sys.argv[1]

# ---- INDX frame -> Voron (400 model) at the model's gantry pose ----
# INDX 1.19: +X along rail, +Y up, +Z toward printer front, carriage rear face z=-33.7
# Voron: block front face y=160.4, block centre x=127, z=77.9 (stock MGN12H in resized model)
CAR_CX, CAR_CY = 0.25, 8.8
def T_head(dy=0.0):
    t=gp_Trsf()
    # rotation: x->x, y->z, z->-y
    t.SetValues(1,0,0, 127-CAR_CX,
                0,0,-1, 160.4-33.7+dy,
                0,1,0, 77.9-CAR_CY)
    return t
def bbox(s):
    b=Bnd_Box(); BRepBndLib.Add_s(s,b,True); return b.Get()

def read_xcaf(path):
    doc=TDocStd_Document(TCollection_ExtendedString("d"))
    r=STEPCAFControl_Reader(); r.SetNameMode(True); r.SetColorMode(True); r.ReadFile(path); r.Transfer(doc)
    return doc
def name(l):
    a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else "?"

indx=read_xcaf(IN+"INDX_simplified_1.19.step")
ist=XCAFDoc_DocumentTool.ShapeTool_s(indx.Main())
seq=TDF_LabelSequence(); ist.GetFreeShapes(seq)
comps=TDF_LabelSequence(); ist.GetComponents_s(seq.Value(1),comps)
KEEP={"INDX Toolhead":(0.25,0.25,0.25),"INDX Strain relief":(0.2,0.2,0.2),"INDX Nozzle tool closed":(0.85,0.45,0.1),
      "INDX Front cover left":(0.9,0.9,0.9),"INDX Front cover right":(0.9,0.9,0.9),
      "INDX MGN12H X-carriage":(0.15,0.15,0.15),"INDX PCB Cover":(0.3,0.3,0.3)}
head_parts={}
for i in range(1,comps.Length()+1):
    l=comps.Value(i); nm=name(l)
    for k in KEEP:
        if nm.startswith(k): head_parts[k]=(ist.GetShape_s(l),KEEP[k])
print("head parts:",list(head_parts))

def stl_solid(path):
    tri=RWStl.ReadFile_s(path)
    sew=BRepBuilderAPI_Sewing(1e-3)
    for i in range(1,tri.NbTriangles()+1):
        a,b,c=tri.Triangle(i).Get()
        p=[tri.Node(a),tri.Node(b),tri.Node(c)]
        poly=BRepBuilderAPI_MakePolygon(p[0],p[1],p[2],True)
        if not poly.IsDone(): continue
        f=BRepBuilderAPI_MakeFace(poly.Wire(),True)
        if f.IsDone(): sew.Add(f.Face())
    sew.Perform(); sh=sew.SewedShape()
    try:
        ms=BRepBuilderAPI_MakeSolid(TopoDS.Shell_s(sh)); return ms.Solid()
    except Exception: return sh
mount=stl_solid(IN+"INDX_Beacon_Cartographer_Mount.stl")

# Beacon RevH LP: coil centre at nozzle + (0, +34.472 rear, +2.56 up)  (INDX wiki beacon config)
r=STEPControl_Reader(); r.ReadFile(IN+"beacon_revh_lp.step"); r.TransferRoots(); beacon=r.OneShape()

# dock geometry: community 2020 dock -> INDX docked pose (from Bondtech v1.16 reference: dock+calibration jig on held tool)
r=STEPControl_Reader(); r.ReadFile(IN+"dock_2020_1x.step"); r.TransferRoots(); dock=r.OneShape()
DOCK_SHIFT=(0.0, 11.75, 17.7)   # 2020 dock file -> INDX frame, docked (tool-side face aligned with Bondtech 1515 dock)

P=json.load(open(sys.argv[2]))
N=P["n_docks"]; PITCH=P["pitch"]; RAIL_REAR_Y=P["rail_rear_y"]; RAIL_LEN=P["rail_len"]

# head pose at docking: shift the gantry in Y so the dock front face meets the rail rear face
dock_front_zi = -2.7+30.0+DOCK_SHIFT[2]  # 2020 dock depth front face in INDX z
# voron_y = 126.7 - z_i + dy ; dock front voron y = 126.7 - dock_front_zi + dy = RAIL_REAR_Y
dy_dock = RAIL_REAR_Y - (126.7 - dock_front_zi)
print("gantry Y shift at docking:", round(dy_dock,1), "beam centre y:", round(183+dy_dock,1))
nozzle_parked=(127-CAR_CX+0.0, 126.7-(-1.0), 77.9-CAR_CY-31.5)
print("nozzle tip (model pose):", [round(v,1) for v in nozzle_parked], " at docking y:", round(nozzle_parked[1]+dy_dock,1))

out=TDocStd_Document(TCollection_ExtendedString("o"))
ost=XCAFDoc_DocumentTool.ShapeTool_s(out.Main()); oct_=XCAFDoc_DocumentTool.ColorTool_s(out.Main())
def nm_(l,n): TDataStd_Name.Set_s(l,TCollection_ExtendedString(n))
def add(parent, shape, n, rgb=None, loc=None):
    lab=ost.AddShape(shape, False); nm_(lab,n)
    if rgb: oct_.SetColor(lab,Quantity_Color(*rgb,Quantity_TOC_RGB),XCAFDoc_ColorSurf)
    c=ost.AddComponent(parent, lab, loc or TopLoc_Location()); nm_(c,n); return lab
def asm(parent, n):
    lab=ost.NewShape(); nm_(lab,n)
    if parent is not None:
        c=ost.AddComponent(parent, lab, TopLoc_Location()); nm_(c,n)
    return lab
top=asm(None,"INDX package (stage 3)")
H=asm(top,"INDX head on MGN12H carriage")
th=T_head(0)
report={"head":{}}
for k,(s,rgb) in head_parts.items():
    sh=s.Moved(TopLoc_Location(th)); add(H, sh, k, rgb)
    report["head"][k]=[round(v,1) for v in bbox(sh)]
mnt=mount.Moved(TopLoc_Location(th)); add(H, mnt, "INDX Beacon-Cartographer mount (Bondtech)", (0.2,0.2,0.2))
report["beacon_mount"]=[round(v,1) for v in bbox(mnt)]
bb=bbox(beacon); bc=((bb[0]+bb[3])/2,(bb[1]+bb[4])/2)
t=gp_Trsf(); t.SetTranslation(gp_Vec(nozzle_parked[0]-bc[0], nozzle_parked[1]+34.472-bc[1], nozzle_parked[2]+2.56-bb[2]))
bsh=beacon.Moved(TopLoc_Location(t)); add(H, bsh, "Beacon RevH low profile (approx placement)", (0.1,0.4,0.1))
report["beacon"]=[round(v,1) for v in bbox(bsh)]

D=asm(top,"Front dock rail - 8 docks @ 42 (TENTATIVE)")
td=T_head(dy_dock)
dock_y_lo=dock_y_hi=None
centres=[127+(i-(N-1)/2)*PITCH for i in range(N)]
report["tool_centres_x"]=[round(c,1) for c in centres]
for i,cx in enumerate(centres):
    t=gp_Trsf(); t.SetTranslation(gp_Vec(DOCK_SHIFT[0]+(cx-127), DOCK_SHIFT[1], DOCK_SHIFT[2]))
    sh=dock.Moved(TopLoc_Location(t)).Moved(TopLoc_Location(td))
    add(D, sh, f"Dock 2020 T{i}", (0.95,0.75,0.1))
    if i==0: report["dock_T0"]=[round(v,1) for v in bbox(sh)]
# rail: 2020 box, length RAIL_LEN centred on x=127, rear face at RAIL_REAR_Y, vertical centre = dock vertical centre
db=report["dock_T0"]; zc=(db[2]+db[5])/2
rail=BRepPrimAPI_MakeBox(gp_Pnt(127-RAIL_LEN/2, RAIL_REAR_Y-20, zc-10), gp_Pnt(127+RAIL_LEN/2, RAIL_REAR_Y, zc+10)).Shape()
for side in ("left","right"):
    rr=STEPControl_Reader(); rr.ReadFile(IN+f"front_rail_end_bracket_{side}.step"); rr.TransferRoots()
    t=gp_Trsf(); t.SetTranslation(gp_Vec(-75,-75,0))   # A3 printer coords -> model
    bsh=rr.OneShape().Moved(TopLoc_Location(t))
    add(D, bsh, f"A3 front rail end bracket v1 {side}", (0.2,0.3,0.8))
    report[f"bracket_{side}"]=[round(v,1) for v in bbox(bsh)]
add(D, rail, f"2020 dock rail {RAIL_LEN:.0f}mm (stand-in box)", (0.7,0.7,0.75))
report["rail"]=[round(v,1) for v in bbox(rail)]
report["dy_dock"]=round(dy_dock,1); report["nozzle_model_pose"]=[round(v,1) for v in nozzle_parked]
report["nozzle_y_at_docking"]=round(nozzle_parked[1]+dy_dock,1)
ost.UpdateAssemblies()
Interface_Static.SetCVal_s("write.step.schema","AP214")
w=STEPCAFControl_Writer(); w.SetNameMode(True); w.SetColorMode(True); w.Transfer(out,STEPControl_AsIs); w.Write(out_path)
json.dump(report,open(out_path+".report.json","w"),indent=1)
print(json.dumps(report,indent=1))
