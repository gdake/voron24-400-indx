"""Bed blower units (4x Usongshine 24V brushless 5015, chamber heating) for the Voron 2.4 400 INDX, 3-piece deck.
Rev B, CAD hub 2026-12-05: fitted to the builder's real blower (photos + calipers 12-05). OCP only.

Each unit = TRAY + HOOD.
TRAY: 2 mm plate on the end of a bed support (2x M3x8 flat heads into T-nuts in the support's TOP slot, flush under the
  blower), a 3 mm rim round the blower, two pins that go through the blower's ear holes, a 2 mm cable lane down the
  blower's cable side to a notch in the back rim, and two posts that take the hood screws.
HOOD: plenum (roof + 4 walls, printed roof-down). Its back wall has an opening matched to the blower's nozzle; a 3.5 mm
  roof lip reaches over the blower's outlet end and keeps it down. The air turns 90 deg and leaves a 40 x 4.5 slot at deck
  level, 2 mm from the bed edge, into the gap between the deck and the heater (worst case 7.5 mm tall).
  2x M3x10 flat heads from the TOP, countersunk flush in the roof, self-tapping into the tray posts.

All four blowers are the same hand (the builder's are RIGHT-handed: inlet up, outlet away, nozzle at the RIGHT end of that side).
So all four trays are identical, and there are two hoods:
  hood 'bedR' (slot on the tray's +X wall)  -> FL and RR
  hood 'bedL' (slot on the tray's -X wall)  -> FR and RL
FL frame below. FR = FL tray translated so its -X edge sits 2 mm right of the bed; RR = FL turned 180 deg about the bed
centre (121.4, 165.875); RL = FR turned 180 deg.

Blower (fan) coords used below: lay it inlet up, outlet away from you. x_f from the left extent (0..51.4), d from the
outlet face (0..50.1). In the FL frame the outlet points +Y, x_f runs +X: model X = XFL + x_f, model Y = YW - d.

Model coords (v55): printer = model + 75 in X and Y. Deck / support top Z -38.1. Bed X -82.2..325.0, Y -39.8..367.4.
Front support Y -13.25..6.75, rear 325..345.
Usage: python bed_blowers.py OUTDIR
"""
import sys, json, math
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakeCone
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut, BRepAlgoAPI_Common
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Pnt, gp_Ax2, gp_Ax1, gp_Dir, gp_Trsf, gp_Vec
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.TopoDS import TopoDS_Compound
from OCP.BRep import BRep_Builder

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
U = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape()
C = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
I = lambda a, b: BRepAlgoAPI_Common(a, b).Shape()
def box(x0, y0, z0, x1, y1, z1): return BRepPrimAPI_MakeBox(gp_Pnt(min(x0, x1), min(y0, y1), min(z0, z1)), gp_Pnt(max(x0, x1), max(y0, y1), max(z0, z1))).Shape()
def cylZ(x, y, z0, z1, r): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, z0), gp_Dir(0, 0, 1)), r, z1 - z0).Shape()

# ---------------- the builder's blower (photos 12-05 at 39.7 px/mm, cross-checked with his calipers)
FAN_W, FAN_H = 51.34, 15.15                  # the builder's calipers 12-05: side to side 51.34, thickness 15.1-15.2
FAN_D = 50.1                                 # BODY face to back. the builder: nozzle tip to back 51.4, nozzle sticks out ~1.5 (hard to
NOZ_PROT = 1.4                               # measure); photo body depth 50.1 -> stick-out ~1.3. d below is from the BODY face.
EARS = [(4.48, 6.5), (46.15, 45.54)]         # ear hole centres (x_f, d), D4.6, flush with the bottom face; 57.1 apart
                                             # (the builder: 52.5 inside edge to inside edge + 4.6). the builder: nozzle tip to the near ear
                                             # hole's edge ~5 -> d ~6.0 from the body face; the pins take 6.0..6.9.
NOZ_X = (32.24, 51.34)                       # nozzle outer, flush with the right side
NOZ_IN = (15.75, 12.8)                       # nozzle inside (the builder's calipers), centred in the nozzle
CABLE_D = 24.8                               # lead leaves the LEFT side at bottom level, this far from the outlet face

# ---------------- references (FL unit, model coords)
XB = -82.2          # bed left edge
YS = 6.75           # front support rear (inboard) face; support top slot centre line Y -3.25
Z0 = -38.1          # deck / support top
CLR = 2.0           # unit to bed edge
T_TRAY, T_WALL, T_ROOF = 2.0, 1.6, 1.5
GAP_FLUSH = 0.4     # blower's nozzle side to the pocket wall
LANE = 2.0          # cable lane on the blower's left side
GAP_LANE = 0.4
GAP_REAR = 1.2     # covers the nozzle stick-out uncertainty (body depth 49.4..50.4)
BH = 15.3           # plenum inner height above the tray (blower 15.1-15.2)
RIM_H = 3.0
LIP = 3.5           # roof lip over the blower's outlet end
PIN_D = (3.4, 3.2)  # ear pins (holes D4.6), flatted along d (below): TL locates, BR has more slack
PIN_FLAT = (3.0, 2.8)
PIN_H = 2.5
PIN_BIAS = 0.2      # pins sit 0.2 toward the hood so the body face is pulled onto the back wall
SOCK_CLR = 0.5      # nozzle socket in the hood's back wall: nozzle outer + this on the open side
SLOT_OFF, SLOT_L, SLOT_H = 4.0, 40.0, 4.5
CSK = 6.4           # M3 flat head countersink diameter (90 deg), tray
CSK_ROOF = 7.0      # hood roof: a little deeper so the heads sit flush or just below
POST_D, BOSS_D, BOSS_H, POST_GAP = 7.0, 8.0, 2.0, 0.1

XT1 = XB - CLR                  # -84.2  tray / hood face toward the bed (FL)
XP1 = XT1 - T_WALL              # -85.8  pocket inner face, nozzle side
XFR = XP1 - GAP_FLUSH           # -86.2  blower right side (nozzle side)
XFL = XFR - FAN_W               # -137.6 blower left extent (cable side)
XP0 = XFL - GAP_LANE - LANE     # -140.0 pocket inner face, cable side
XT0 = XP0 - T_WALL              # -141.6
XM = (XT0 + XT1) / 2            # -112.9 tray centre line
YW = YS + 0.5                   # 7.25   hood back wall (-Y face); blower BODY face butts here, nozzle goes into the socket
YPI0 = YW + T_WALL              # 8.85
YPI1 = YS + SLOT_OFF + SLOT_L + 1.6   # 52.35 far wall inner face
Y1 = YPI1 + T_WALL              # 53.95
YF0 = YW - FAN_D                # -42.85 blower back
YK0 = YF0 - GAP_REAR            # -43.75 pocket back
Y0 = YK0 - T_WALL               # -45.35
ZT = Z0 + T_TRAY                # -36.1 tray top
ZR0 = ZT + BH                   # -20.8 roof underside
ZR1 = ZR0 + T_ROOF              # -19.3 unit top
ZB0 = ZR0 - BOSS_H              # -22.8 roof boss underside
SUPPORT_SCREWS = [(XM - 13.5, -3.25), (XM + 13.5, -3.25)]       # into the support's top slot
POSTS = [(XM - 13.5, YPI1 - POST_D / 2 - 0.3), (XM + 13.5, YPI1 - POST_D / 2 - 0.3)]
SLOT_Y = (YS + SLOT_OFF, YS + SLOT_OFF + SLOT_L)                  # 10.75 .. 50.75
PINS = [(XFL + EARS[i][0], YW - EARS[i][1] + PIN_BIAS, PIN_D[i], PIN_FLAT[i]) for i in range(2)]
NOTCH_X = (XP0 - 0.01, XP0 + 4.0)                                 # lead notch in the back rim
OPEN_X = (XFL + NOZ_X[0] - SOCK_CLR, XP1)                         # nozzle socket, full height (nozzle is full thickness)
OPEN_Z = (ZT - 1.0, ZR0)

def csk_from_top(s, x, y, ztop, zbot, d=CSK):
    s = C(s, cylZ(x, y, zbot - 1, ztop + 1, 1.7))
    h = (d - 3.4) / 2
    return C(s, BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x, y, ztop - h), gp_Dir(0, 0, 1)), 1.7, 1.7 + h + 1, h + 1).Shape())

def pin(x, y, d, flat):
    r = d / 2
    s = cylZ(x, y, ZT - 0.01, ZT + PIN_H - 0.5, r)
    s = U(s, BRepPrimAPI_MakeCone(gp_Ax2(gp_Pnt(x, y, ZT + PIN_H - 0.5), gp_Dir(0, 0, 1)), r, r - 0.5, 0.5).Shape())
    return I(s, box(x - r - 1, y - flat / 2, ZT - 0.02, x + r + 1, y + flat / 2, ZT + PIN_H + 1))   # flats: more slack along d

def tray():
    s = box(XT0, Y0, Z0, XT1, Y1, ZT)
    s = U(s, box(XT0, Y0, ZT, XT1, YK0, ZT + RIM_H))           # back rim
    s = U(s, box(XT0, YK0, ZT, XP0, YW, ZT + RIM_H))           # cable-side rim
    s = U(s, box(XP1, YK0, ZT, XT1, YW, ZT + RIM_H))           # nozzle-side rim
    s = C(s, box(NOTCH_X[0], Y0 - 1, ZT, NOTCH_X[1], YK0 + 0.01, ZT + RIM_H + 1))   # lead notch
    for (x, y, d, fl) in PINS: s = U(s, pin(x, y, d, fl))
    for (x, y) in POSTS:                                        # hood posts, M3 self-tap pilot 2.6, 9 deep
        s = U(s, cylZ(x, y, ZT - 0.01, ZB0 - POST_GAP, POST_D / 2))
        s = C(s, cylZ(x, y, ZB0 - POST_GAP - 9.0, ZB0, 1.3))
    for (x, y) in SUPPORT_SCREWS: s = csk_from_top(s, x, y, ZT, Z0)
    return s

def hood(slot_side):
    """slot_side +1: jet slot on the +X wall (FL, RR). -1: on the -X wall (FR, RL)."""
    xa = XT0 + LANE if slot_side > 0 else XT0                # outer wall pulled in over the lane where it can be
    s = box(xa, YW - LIP, ZR0, XT1, Y1, ZR1)                  # roof + lip over the blower's outlet end
    s = U(s, box(xa, YW, ZT, XT1, YPI0, ZR0))                 # back wall
    s = U(s, box(xa, YPI1, ZT, XT1, Y1, ZR0))                 # far wall
    s = U(s, box(xa, YW, ZT, xa + T_WALL, Y1, ZR0))           # -X wall
    s = U(s, box(XP1, YW, ZT, XT1, Y1, ZR0))                  # +X wall
    for (x, y) in POSTS:
        s = U(s, cylZ(x, y, ZB0, ZR0 + 0.01, BOSS_D / 2))
        s = csk_from_top(s, x, y, ZR1, ZB0, CSK_ROOF)
    s = C(s, box(OPEN_X[0], YW - 1, OPEN_Z[0], OPEN_X[1], YPI0 + 1, OPEN_Z[1]))   # nozzle socket (body face stops on the wall)
    if slot_side > 0: s = C(s, box(XP1 - 1, SLOT_Y[0], ZT - 1, XT1 + 1, SLOT_Y[1], ZT + SLOT_H))
    else:             s = C(s, box(xa - 1, SLOT_Y[0], ZT - 1, xa + T_WALL + 1, SLOT_Y[1], ZT + SLOT_H))
    return s

def blower_env():
    s = box(XFL + 0.6, YF0, ZT, XFR, YW, ZT + FAN_H)          # body envelope (ear lugs reach the left extent)
    s = U(s, box(XFL + NOZ_X[0], YW - 1, ZT, XFR, YW + NOZ_PROT, ZT + FAN_H))   # nozzle sticking out into the socket
    for (xf, d) in EARS: s = C(s, cylZ(XFL + xf, YW - d, ZT - 1, ZT + FAN_H + 1, 2.3))
    return s

def trsf_shape(s, t): return BRepBuilderAPI_Transform(s, t, True).Shape()
def translate(dx):
    def f(s):
        t = gp_Trsf(); t.SetTranslation(gp_Vec(dx, 0, 0)); return trsf_shape(s, t)
    return f
def rot180(s):
    t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(121.4, 165.875, 0), gp_Dir(0, 0, 1)), math.pi); return trsf_shape(s, t)
DX_FR = (325.0 + CLR) - XT0
PLACE = {'FL': lambda s: s, 'FR': translate(DX_FR), 'RR': rot180, 'RL': lambda s: rot180(translate(DX_FR)(s))}
HOOD_AT = {'FL': +1, 'RR': +1, 'FR': -1, 'RL': -1}

def bbox(s):
    b = Bnd_Box(); BRepBndLib.Add_s(s, b); return [round(v, 2) for v in b.Get()]
def vol(s):
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(s, g); return g.Mass()
def write_step(shapes, path):
    bld = BRep_Builder(); comp = TopoDS_Compound(); bld.MakeCompound(comp)
    for s in shapes: bld.Add(comp, s)
    w = STEPControl_Writer(); w.Transfer(comp, STEPControl_AsIs); w.Write(path)
def write_stl(s, path):
    BRepMesh_IncrementalMesh(s, 0.05, False, 0.2, True); w = StlAPI_Writer(); w.Write(s, path)
def to_print(s, flip):
    """Move to the print bed: min corner at the origin; flip=True turns it roof-down (rotate 180 deg about X)."""
    if flip:
        t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), math.pi); s = trsf_shape(s, t)
    b = bbox(s); t = gp_Trsf(); t.SetTranslation(gp_Vec(-b[0], -b[1], -b[2])); return trsf_shape(s, t)

if __name__ == '__main__':
    T = tray(); H = {+1: hood(+1), -1: hood(-1)}; BL = blower_env()
    # fit checks in the FL frame
    chk = {'blower_vs_tray_mm3': round(vol(I(BL, T)), 3),
           'blower_vs_hood_bedR_mm3': round(vol(I(BL, H[+1])), 3), 'blower_vs_hood_bedL_mm3': round(vol(I(BL, H[-1]))),
           'tray_vs_hood_bedR_mm3': round(vol(I(T, H[+1])), 3), 'tray_vs_hood_bedL_mm3': round(vol(I(T, H[-1])), 3)}
    rep = {'rev': 'B 2026-12-05', 'fit_checks_overlap_volumes': chk,
           'tray_FL_bbox': bbox(T), 'unit_FL_bbox': bbox(U(T, H[+1])), 'top_Z': round(ZR1, 2),
           'slot_Y_FL': SLOT_Y, 'slot_Z': (round(ZT, 2), round(ZT + SLOT_H, 2)),
           'nozzle_opening_FL_X': [round(v, 2) for v in OPEN_X], 'nozzle_opening_Z': [round(v, 2) for v in OPEN_Z],
           'pins_FL': [[round(x, 2), round(y, 2), d, fl] for (x, y, d, fl) in PINS],
           'support_screws_FL': [[round(x, 2), y] for (x, y) in SUPPORT_SCREWS],
           'posts_FL': [[round(x, 2), round(y, 2)] for (x, y) in POSTS],
           'tray_g_ABS': round(vol(T) * 1.05e-3, 1), 'hood_bedR_g_ABS': round(vol(H[+1]) * 1.05e-3, 1),
           'hood_bedL_g_ABS': round(vol(H[-1]) * 1.05e-3, 1)}
    asm = []
    for pos, f in PLACE.items():
        placed = [f(T), f(H[HOOD_AT[pos]]), f(BL)]
        asm += placed
        rep[f'{pos}_tray_bbox'] = bbox(placed[0]); rep[f'{pos}_hood_bbox'] = bbox(placed[1])
    write_step(asm, f'{OUT}/bed_blowers_revB_placed_v55_model_coords.step')
    write_step([T], f'{OUT}/BB_revB_tray_x4.step'); write_stl(to_print(T, False), f'{OUT}/BB_revB_tray_x4.stl')
    hoods = {'BB_revB_hood_FL_RR_x2': H[+1], 'BB_revB_hood_FR_RL_x2': H[-1]}
    for n, h in hoods.items():
        write_step([h], f'{OUT}/{n}.step'); write_stl(to_print(h, True), f'{OUT}/{n}.stl')
    # lead notch (exit point) and deck lead holes (deck v3, unchanged), deck u = X + 133, v = Y + 93
    notch_fl = ((NOTCH_X[0] + NOTCH_X[1]) / 2, (Y0 + YK0) / 2)
    holes = {'FL': (-100.0, -51.0), 'FR': (342.8, -51.0), 'RL': (-100.0, 382.75), 'RR': (342.8, 382.75)}
    lead = {}
    for pos, f in PLACE.items():
        b = bbox(f(cylZ(notch_fl[0], notch_fl[1], -38, -37, 0.5))); nx, ny = (b[0] + b[3]) / 2, (b[1] + b[4]) / 2
        hx, hy = holes[pos]
        lead[pos] = {'notch_XY': (round(nx, 1), round(ny, 1)), 'deck_hole_XY': (hx, hy),
                     'run_on_deck_mm': round(math.hypot(nx - hx, ny - hy), 0)}
    rep['leads'] = lead
    json.dump(rep, open(f'{OUT}/bed_blowers_revB_report.json', 'w'), indent=1)
    print(json.dumps(rep, indent=1))
