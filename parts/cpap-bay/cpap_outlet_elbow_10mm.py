# CPAP blower outlet elbow, rev B (2026-12-07), for 10 mm ID x 16 mm OD silicone (Feelers 10x16). PRINTER coordinates.
# Same socket, bend centreline and spigot position as cpap_outlet_elbow in cpap_bay_mount.py. Fixes after the builder's first print:
#  - the bend is now one exact 90 deg torus. The old bend was cylinders + spheres, and its first sphere stuck 6 mm back
#    into the socket and left a closed dome over the air hole (in every elbow version since 11-28);
#  - the 10.7 mm spigot sat inside the 11 mm bend bore, joined by almost nothing, and snapped. Now a 15 mm neck (1.5 long)
#    on top of the bend, an R2 fillet into the barrel, and the bore steps 11 -> 8.2 with a 45 deg cone inside the neck.
# Spigot: barrel OD 10.7, ridge OD 11.6 (1.5 long), bore 8.2, top Z -34.3 (unchanged). Socket: ID 17.7 x 5.9 deep on the
# 17.4 OD blower outlet, 2 mm end wall with an 11 mm hole. Print socket face down, no supports needed except under the bend
# if your slicer insists. Run: python3 cpap_outlet_elbow_10mm.py OUTDIR
import sys, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeTorus, BRepPrimAPI_MakeCone
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_SOLID
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
out = sys.argv[1] if len(sys.argv) > 1 else '.'
fuse = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape(); cut = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
def cyl(p, d, r, h): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(*p), gp_Dir(*d)), r, h).Shape()
# ---- placement, same numbers as cpap_bay_mount.py
RX, RY = 157.0, 481.45; Z_TOP = -45.0; OY = 22.45
BEND_R = 12.0; SPIG_L = 12.0; SOCK_IN = 30.5; SOCK_TIP = 36.4
CX = RX - (SOCK_TIP + 2.0 + BEND_R); CY = RY - OY; ZO = Z_TOP - 13.3
Y0 = CY + OY                                   # = RY
xs0 = CX + SOCK_IN; xs1 = CX + SOCK_TIP + 2.0  # socket mouth, end of the socket end wall (= bend start)
ZB = ZO + BEND_R                               # bend end, on the spigot axis
R_OUT, R_IN = 7.5, 5.5                         # bend tube
NECK_H, FIL = 1.5, 2.0
OD, RIDGE, BORE = 10.7, 11.6, 8.2
ZTOP = ZB + SPIG_L; ZN = ZB + NECK_H
# ---- socket
sock_o = cyl((xs0, Y0, ZO), (1, 0, 0), 10.8, xs1 - xs0)
sock_i = fuse(cyl((xs0 - 1, Y0, ZO), (1, 0, 0), 8.85, (CX + SOCK_TIP) - xs0 + 1),
              cyl((xs0 - 1, Y0, ZO), (1, 0, 0), R_IN, xs1 - xs0 + 1.5))      # end-wall hole runs 0.5 into the bend
# ---- bend: torus quarter about the Y axis through (xs1, ZB), from straight below the centre (socket axis) to +X (spigot axis)
ax = gp_Ax2(gp_Pnt(xs1, Y0, ZB), gp_Dir(0, -1, 0), gp_Dir(0, 0, -1))
tor = BRepPrimAPI_MakeTorus(ax, BEND_R, R_OUT, math.pi / 2).Shape()
tor_in = BRepPrimAPI_MakeTorus(ax, BEND_R, R_IN, math.pi / 2).Shape()
# ---- neck + fillet + barrel + ridge
neck = cyl((RX, RY, ZB), (0, 0, 1), R_OUT, NECK_H)                   # shares the bend's end face exactly
rf = OD / 2 + FIL
fil = cut(cyl((RX, RY, ZN - 0.01), (0, 0, 1), rf, FIL + 0.01),
          BRepPrimAPI_MakeTorus(gp_Ax2(gp_Pnt(RX, RY, ZN + FIL), gp_Dir(0, 0, 1)), rf, FIL).Shape())
barrel = cyl((RX, RY, ZN), (0, 0, 1), OD / 2, ZTOP - ZN)
ridge = cyl((RX, RY, ZTOP - 6.0), (0, 0, 1), RIDGE / 2, 1.5)
from OCP.TopTools import TopTools_ListOfShape
def bop(op, a, b):
    o = op(); la = TopTools_ListOfShape(); la.Append(a); lb = TopTools_ListOfShape(); lb.Append(b)
    o.SetArguments(la); o.SetTools(lb); o.SetFuzzyValue(1e-4); o.Build(); r = o.Shape()
    assert BRepCheck_Analyzer(r).IsValid(), op.__name__
    return r
outer = sock_o
for s_ in (tor, neck, fil, barrel, ridge): outer = bop(BRepAlgoAPI_Fuse, outer, s_)
dz = R_IN - BORE / 2
inner = sock_i
for s_ in (tor_in,
           BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(RX, RY, ZB), gp_Dir(0, 0, 1)), R_IN, BORE / 2, dz).Shape(),
           cyl((RX, RY, ZB + dz - 0.2), (0, 0, 1), BORE / 2, SPIG_L + 1)):
    inner = bop(BRepAlgoAPI_Fuse, inner, s_)
elbow = bop(BRepAlgoAPI_Cut, outer, inner)
try:
    u = ShapeUpgrade_UnifySameDomain(elbow, True, True, False); u.Build(); elbow = u.Shape()
except Exception as ex: print('unify skipped:', ex)
n = 0; e = TopExp_Explorer(elbow, TopAbs_SOLID)
while e.More(): n += 1; e.Next()
g = GProp_GProps(); BRepGProp.VolumeProperties_s(elbow, g)
b = Bnd_Box(); BRepBndLib.AddOptimal_s(elbow, b, False, False); p0 = b.CornerMin(); p1 = b.CornerMax()
print('cpap_outlet_elbow_10mm valid', BRepCheck_Analyzer(elbow).IsValid(), 'solids', n, 'vol cm3', round(g.Mass() / 1000, 2),
      f'X {p0.X():.1f}..{p1.X():.1f} Y {p0.Y():.1f}..{p1.Y():.1f} Z {p0.Z():.1f}..{p1.Z():.1f}', 'spigot top', ZTOP)
name = f'{out}/cpap_outlet_elbow_10mm'
w = STEPControl_Writer(); w.Transfer(elbow, STEPControl_AsIs); w.Write(name + '.step')
BRepMesh_IncrementalMesh(elbow, 0.02, False, 0.15, True); StlAPI_Writer().Write(elbow, name + '.stl')
