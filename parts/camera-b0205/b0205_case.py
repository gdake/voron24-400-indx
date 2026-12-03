"""Front-left chamber camera case + bracket for the Arducam B0205 (UC-A53 Rev.E), CAD hub 2026-12-02. OCP only.
Variant C: the 6 IR LEDs are reflowed flush (8.5 tall). Placement from the Fusion corner study (read-only, 12-02):
model frame (printer = model + 75 in X and Y), lens 76.4 deg below horizontal, az 31.1 deg, roll 240 deg.
Camera local frame: origin = board-front centre, +z = lens axis toward the bed, +x = USB-plug edge (points outboard),
+y = z cross x. LED rows along the +-y edges.
Parts (print in ABS/ASA):
  shell   : front face down on the bed, no supports. Holds the board on 4 posts (M2.5x8 self-tapping through the board).
  cover   : flat, lip up. 2x M2.5x6 self-tapping into the shell's corner columns.
  bracket : print standing on its tab bottom (the model Z 545 plane), no supports. 2x M3 inserts (pressed from the case
            side), 2x M3x6 SHCS from inside the case; 2x M3x10 BHCS + roll-in T-nuts up into the BOTTOM slot of the
            top-front 2020 at model X -84 / -50 (printer X -9 / 25).
Usage: python b0205_case.py OUTDIR
"""
import sys, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut, BRepAlgoAPI_Common
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir, gp_Trsf, gp_Vec
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
U = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape()
C = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
I = lambda a, b: BRepAlgoAPI_Common(a, b).Shape()
def box(x0, y0, z0, x1, y1, z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0, y0, z0), gp_Pnt(x1, y1, z1)).Shape()
def cyl(x, y, z0, z1, r, d=(0, 0, 1)):
    return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, z0), gp_Dir(*d)), r, z1 - z0).Shape()
def cylY(x, z, y0, y1, r): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y0, z), gp_Dir(0, 1, 0)), r, y1 - y0).Shape()

# ---- local-to-model transform (Fusion study, variant C, cable-outboard roll 240)
M = [[-0.97902, -0.03120,  0.20134, -66.000],
     [-0.00665,  0.99257,  0.12146, -64.000],
     [-0.20364,  0.11757, -0.97196, 550.841]]
def to_model(s):
    t = gp_Trsf(); t.SetValues(*M[0], *M[1], *M[2]); return BRepBuilderAPI_Transform(s, t, True).Shape()
def to_local(s):
    t = gp_Trsf(); t.SetValues(*M[0], *M[1], *M[2]); t.Invert(); return BRepBuilderAPI_Transform(s, t, True).Shape()

# ---- board (B0205 / UC-A53, the builder's calipers + photos 2026-12-02)
PCB = 1.62; BRD = 38.0; HOLE = 17.0                      # 34.0 square hole pattern, D2.6
LENS_D, LENS_Z = 16.0, 23.1                              # barrel 13.94; lock/front ring allowance
USB_Y = (2.2, 9.9)                                       # JST housing along the +x edge (from the back-side photo)
SENSOR = (-12.4, -1.2)                                   # light sensor (green disc) on the front
LED_TOP = (-10.0, 10.0, -18.5, -11.0)                    # x0, x1, y0, y1 window for the -y LED row (flush, 8.5 tall)
LED_BOT = (-9.0, 12.0, 13.0, 19.9)                       # +y row
# ---- case
W = 2.0
CX0, CX1, CY = -24.0, 20.0, 20.0                         # cavity: IR-cut loop pocket on -x, 1 mm play on +x
ZF_IN, ZF_OUT = 8.5, 10.5                                # front wall (LED tops at 8.5)
ZB_IN, ZB_OUT = -9.5, -11.5                              # back cover (JST stands 7.6 behind the board)
PK = (20.0, 29.0, 1.0, 12.0)                             # plug pocket interior x0, x1, y0, y1 (behind the board)
POSTS = [(sx*HOLE, sy*HOLE) for sx in (-1, 1) for sy in (-1, 1)]
COLS = [(-22.0, -15.0), (-22.0, 15.0)]                   # cover screw columns (outside the board, in the -x pocket)
PILOT = 1.05                                             # M2.5 self-tapping pilot radius
BR_SCREWS = [(-10.0, -5.5), (10.0, -5.5)]                # (x, z) of the 2 case-to-bracket M3 screws through the -y wall

def shell():
    s = box(CX0 - W, -CY - W, ZB_IN, CX1 + W, CY + W, ZF_OUT)
    s = U(s, box(PK[0], PK[2] - W, ZB_IN, PK[1] + W, PK[3] + W, ZF_OUT))   # plug bump, solid to the front (no overhang)
    s = C(s, box(CX0, -CY, ZB_IN - 1, CX1, CY, ZF_IN))                       # main cavity
    s = C(s, box(PK[0] - 1, PK[2], ZB_IN - 1, PK[1], PK[3], -PCB + 0.6))     # plug pocket (behind the board plane)
    # cable exit through the bump end wall: 5 wide, open to the back (the cover closes it)
    cy = sum(USB_Y)/2
    s = C(s, box(PK[1] - 1, cy - 2.5, ZB_IN - 3, PK[1] + W + 1, cy + 2.5, -3.0))
    for (x, y) in POSTS:                                                     # board posts from the front wall
        s = U(s, cyl(x, y, 0.0, ZF_IN + 0.01, 2.75)); s = C(s, cyl(x, y, -1, ZF_IN - 1.0, PILOT))
    for (x, y) in COLS:                                                      # cover screw columns
        s = U(s, cyl(x, y, ZB_IN, ZF_IN + 0.01, 2.5)); s = C(s, cyl(x, y, ZB_IN - 1, ZB_IN + 8, PILOT))
    # front openings
    s = C(s, cyl(0, 0, ZF_IN - 1, ZF_OUT + 1, 8.5))                          # lens (D17)
    s = C(s, cyl(*SENSOR, ZF_IN - 1, ZF_OUT + 1, 3.5))                       # light sensor window
    for (x0, x1, y0, y1) in (LED_TOP, LED_BOT):
        s = C(s, box(x0, y0, ZF_IN - 1, x1, y1, ZF_OUT + 1))
    # M3 holes through the -y wall for the bracket screws (heads inside, behind the board)
    for (x, z) in BR_SCREWS: s = C(s, cylY(x, z, -CY - W - 1, -CY + 1, 1.7))
    return s

def cover():
    c = box(CX0 - W, -CY - W, ZB_OUT, CX1 + W, CY + W, ZB_IN)
    c = U(c, box(PK[0], PK[2] - W, ZB_OUT, PK[1] + W, PK[3] + W, ZB_IN))
    lip = C(box(CX0 + 0.2, -CY + 0.2, ZB_IN - 0.01, CX1 - 0.2, CY - 0.2, ZB_IN + 1.5),
            box(CX0 + 1.4, -CY + 1.4, ZB_IN - 1, CX1 - 1.4, CY - 1.4, ZB_IN + 3))
    lip = C(lip, box(CX1 - 6, PK[2] - 1, ZB_IN - 1, CX1 + 1, PK[3] + 1, ZB_IN + 3))   # open at the plug pocket
    for (x, y) in COLS: lip = C(lip, cyl(x, y, ZB_IN - 1, ZB_IN + 3, 2.9))
    c = U(c, lip)
    for (x, y) in COLS:
        c = C(c, cyl(x, y, ZB_OUT - 1, ZB_IN + 3, 1.4)); c = C(c, cyl(x, y, ZB_OUT - 1, ZB_OUT + 1.2, 2.6))
    return c

def case_envelope_local():                    # outer solid of shell + cover (for clearance and bracket subtraction)
    e = box(CX0 - W, -CY - W, ZB_OUT, CX1 + W, CY + W, ZF_OUT)
    return U(e, box(PK[0], PK[2] - W, ZB_OUT, PK[1] + W, PK[3] + W, ZF_OUT))

def camera_local():                           # board + lens (for the bbox check only)
    b = box(-BRD/2, -BRD/2, -PCB, BRD/2, BRD/2, 0)
    return U(b, cyl(0, 0, 0, LENS_Z, LENS_D/2))

# ---- bracket (built in model coords)
TOP_FRONT_INNER_Y, TOP_FRONT_BOT_Z, SLOT_Y = -93.0, 551.9, -103.0
TAB = dict(x0=-92.0, x1=-42.0, y0=-108.0, z0=545.0)
T_SCREWS_X = (-84.0, -50.0)
def bracket():
    plate_l = box(-20.0, -CY - W - 4.0, ZB_OUT, 20.0, -CY - W + 0.01, 6.0)          # 4 mm plate on the case's -y face
    for (x, z) in BR_SCREWS: plate_l = C(plate_l, cylY(x, z, -CY - W - 5, -CY - W + 1, 2.05))   # M3 insert holes D4.1
    plate = to_model(plate_l)
    block = box(TAB['x0'], TOP_FRONT_INNER_Y, TAB['z0'], TAB['x1'], -84.0, 556.0)      # bridge to the 2020 face
    tab = box(TAB['x0'], TAB['y0'], TAB['z0'], TAB['x1'], TOP_FRONT_INNER_Y + 0.01, TOP_FRONT_BOT_Z)
    b = U(U(plate, block), tab)
    b = I(b, box(-200, -200, TAB['z0'], 200, 200, 569.9))                              # flat print base at Z 545
    b = C(b, to_model(case_envelope_local()))                                          # mate face = case wall
    for (x, z) in BR_SCREWS:                                                           # re-cut the insert holes
        b = C(b, to_model(cylY(x, z, -CY - W - 6, -CY - W + 1, 2.05)))
    for x in T_SCREWS_X:
        b = C(b, cyl(x, SLOT_Y, TAB['z0'] - 1, TOP_FRONT_BOT_Z + 1, 1.7))
        b = C(b, cyl(x, SLOT_Y, TAB['z0'] - 1, TAB['z0'] + 0.0, 3.2))
    return b

def bb(s):
    b = Bnd_Box(); BRepBndLib.Add_s(s, b); return b.Get()
def vol(s):
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(s, g); return g.Mass()
def save(s, name):
    w = STEPControl_Writer(); w.Transfer(s, STEPControl_AsIs); w.Write(f'{OUT}/{name}.step')
    BRepMesh_IncrementalMesh(s, 0.03, False, 0.2, True); StlAPI_Writer().Write(s, f'{OUT}/{name}.stl')

if __name__ == '__main__':
    sh, cv, br = shell(), cover(), bracket()
    env_m = to_model(U(case_envelope_local(), camera_local()))
    print('case+lens model bbox  X %.1f..%.1f Y %.1f..%.1f Z %.1f..%.1f' % tuple(bb(env_m)[i] for i in (0, 3, 1, 4, 2, 5)))
    print('bracket  model bbox   X %.1f..%.1f Y %.1f..%.1f Z %.1f..%.1f' % tuple(bb(br)[i] for i in (0, 3, 1, 4, 2, 5)))
    print('bracket vs case overlap (mm3): %.3f' % vol(I(br, to_model(case_envelope_local()))))
    print('volumes cm3: shell %.1f cover %.1f bracket %.1f' % (vol(sh)/1e3, vol(cv)/1e3, vol(br)/1e3))
    save(sh, 'b0205_case_shell'); save(cv, 'b0205_case_cover')
    br_print = br                                                    # bracket STL in model orientation (Z 545 = bed)
    t = gp_Trsf(); t.SetTranslation(gp_Vec(0, 0, -TAB['z0'])); save(BRepBuilderAPI_Transform(br_print, t, True).Shape(), 'b0205_bracket')
    # placed assembly in model coords for the Fusion check (case parts + bracket + board/lens stand-in)
    from OCP.TopoDS import TopoDS_Compound
    from OCP.BRep import BRep_Builder
    comp = TopoDS_Compound(); bld = BRep_Builder(); bld.MakeCompound(comp)
    for s in (to_model(sh), to_model(cv), br, to_model(camera_local())): bld.Add(comp, s)
    w = STEPControl_Writer(); w.Transfer(comp, STEPControl_AsIs); w.Write(f'{OUT}/b0205_camera_PLACED_model_coords.step')
