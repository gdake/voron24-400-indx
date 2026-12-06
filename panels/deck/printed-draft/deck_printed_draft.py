"""DRAFT: printed ABS/ASA deck tiles instead of coroplast (same 3-piece layout as deck v3). CAD hub 2026-12-05.
the builder asked to see it; not final. OCP only.

Same outline, holes and 4.3 mm thickness as the coroplast deck v3, so the 31 ledge clips stay as they are.
- MIDDLE piece (519 x 317.25): 7 strips running front to back, each the FULL depth (no front-back seams). Printed standing
  on edge along the P1S bed diagonal (the builder's idea): the strip's width is the print height (46..88 mm). Layers then run the
  strong way for the piece's main span (front support to rear support). Seams sit in gaps between the bay's screw holes.
- FRONT and REAR pieces (78.75 / 81 deep): 2 tiles each, printed flat, laid on the bed diagonal.
- Joints: in-plane dovetail keys (tab on the left tile, socket on the right). Dry fit, then acetone-weld the seams face
  down on a flat table so each piece is one panel again (or leave the middle strips loose and add clips under each end).
Plan coords as deck v3: u = model X + 133, v = model Y + 93, deck top = model Z -38.1.
Usage: python deck_printed_draft.py OUTDIR
"""
import sys, json, math
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else '.']
OUT = sys.argv[1]
_src = open('build/cad-model/deck/make_deck_v3.py').read().split('# ledge clips')[0]
exec(_src.split('import sys, ezdxf')[0]); exec('\n'.join(l for l in _src.split('\n') if not l.startswith('import') and not l.startswith('from') and not l.startswith('matplotlib')))
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder, BRepPrimAPI_MakePrism
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut, BRepAlgoAPI_Common
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform, BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeFace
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

Uf = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape()
Cf = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
If = lambda a, b: BRepAlgoAPI_Common(a, b).Shape()
T = 4.3
def box(x0, y0, z0, x1, y1, z1): return BRepPrimAPI_MakeBox(gp_Pnt(min(x0, x1), min(y0, y1), min(z0, z1)), gp_Pnt(max(x0, x1), max(y0, y1), max(z0, z1))).Shape()
def prism(pts, z0=-T, z1=0.0):
    poly = BRepBuilderAPI_MakePolygon()
    for (x, y) in pts: poly.Add(gp_Pnt(x, y, z0))
    poly.Close()
    return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(poly.Wire()).Face(), gp_Vec(0, 0, z1 - z0)).Shape()
def cyl(x, y, r): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, -T - 1), gp_Dir(0, 0, 1)), r, T + 2).Shape()

BF_L, BF_END, BF_MID, BF_T, BF_POCKET, BF_CLR = 20.0, 12.0, 7.0, 2.0, 2.15, 0.15
def bowtie(us, vk, grow=0.0, z0=-T, z1=-T + BF_POCKET):
    l, e, m = BF_L / 2 + grow, BF_END / 2 + grow, BF_MID / 2 + grow
    return prism([(us - l, vk - e), (us, vk - m), (us + l, vk - e), (us + l, vk + e), (us, vk + m), (us - l, vk + e)], z0, z1)

# seams (u) and key positions (v) per piece
SPLIT = {
    'FRONT':  dict(seams=[260.0], keys={260.0: [15.0, 38.0]}, mode='flat'),
    'MIDDLE': dict(seams=[88.5, 176.5, 264.5, 352.0, 398.0, 465.0], mode='edge',
                   keys={88.5: [150, 260, 370], 176.5: [150, 260, 370], 264.5: [150, 260, 370], 352.0: [150, 260, 370],
                         398.0: [150, 235, 340], 465.0: [150, 260, 370]}),
    'REAR':   dict(seams=[255.0], keys={255.0: [452.0, 505.0]}, mode='flat'),
    # hybrid (the builder 12-05): printed strips beside the bed, coroplast centre hidden under the bed (u 50.8..458).
    # the builder 12-05 rev 2: strips wider so the seams sit further under the bed: left +20 (u 80, 29 under), right +10 (u 440, 18 under).
    # Right is +10, not +20: the SSR and RS-25 DIN rails hang under the deck there (right screws u 437 / 431); they move 10 left
    # (HOLES_C) so both screws stay in the coroplast and the rail ends stop 3 short of the seam (SR goes in from below after the centre).
    'MIDSIDES': dict(seams=[80.0, 440.0], keys={}, mode='edge', keep=[0, 2]),
}
C_RAIL_SHIFT = -10.0
_shift = {(369.0, 199.5), (437.0, 199.5), (381.0, 260.5), (431.0, 260.5)}   # SSR + RS-25 rail screws
HOLES_C = [((u + C_RAIL_SHIFT) if (u, v) in _shift else u, v, d, lab) for (u, v, d, lab) in HOLES]
C_RAILS = {'SSR': (349.0, 437.0, 182.0, 217.0), 'RS-25': (361.0, 431.0, 243.0, 278.0)}   # u0, u1, v0, v1 (35 wide rails, 10 past each screw)
PREFIX = {'FRONT': 'F', 'MIDDLE': 'M', 'REAR': 'R', 'MIDSIDES': 'S'}

def tiles():
    out = []
    for name, spec in SPLIT.items():
        src = 'MIDDLE' if name == 'MIDSIDES' else name
        base = prism(PIECES[src])
        vs = [p[1] for p in PIECES[src]]
        for (u, v, d, lab) in (HOLES_C if name == 'MIDSIDES' else HOLES):
            if min(vs) < v < max(vs): base = Cf(base, cyl(u, v, d / 2))
        for us, vks in spec['keys'].items():
            for vk in vks: base = Cf(base, bowtie(us, vk, BF_CLR, -T - 1, -T + BF_POCKET))
        edges = [GAP] + spec['seams'] + [520 - GAP]
        for i in range(len(edges) - 1):
            if 'keep' in spec and i not in spec['keep']: continue
            ua, ub = edges[i], edges[i + 1]
            s = If(base, box(ua, -10, -T - 1, ub, 530, 1))
            out.append((f'{PREFIX[name]}{i + 1 if "keep" not in spec else ("L" if i == 0 else "R")}', name, spec['mode'], ua, ub, s))
    return out

def trsf(s, t): return BRepBuilderAPI_Transform(s, t, True).Shape()
def bbox(s):
    b = Bnd_Box(); BRepBndLib.Add_s(s, b); return [round(v, 2) for v in b.Get()]
def vol(s):
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(s, g); return g.Mass()

def print_pose(s, mode):
    """Flat: top face on the bed (the visible face gets the plate's texture). Edge: left edge on the bed.
    Then 45 deg on a 256 bed, centred."""
    if mode == 'edge':
        t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(0, 1, 0)), -math.pi / 2); s = trsf(s, t)   # u -> Z
    else:
        t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), math.pi); s = trsf(s, t)         # top face on the bed
    t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(0, 0, 1)), math.pi / 4); s = trsf(s, t)
    b = bbox(s); t = gp_Trsf(); t.SetTranslation(gp_Vec(128 - (b[0] + b[3]) / 2, 128 - (b[1] + b[4]) / 2, -b[2])); return trsf(s, t)

if __name__ == '__main__':
    TL = tiles(); rep = {}; asm = []
    for (tid, piece_name, mode, ua, ub, s) in TL:
        p = print_pose(s, mode); b = bbox(p)
        BRepMesh_IncrementalMesh(p, 0.1, False, 0.3, True); StlAPI_Writer().Write(p, f'{OUT}/deck_print_{tid}.stl')
        v = vol(s)
        fill = 0.95 if mode == 'edge' else 0.70        # on edge the faces are perimeters (nearly solid); flat: 5 top/bottom + 25%
        rep[tid] = {'piece': piece_name, 'mode': mode, 'u': [ua, ub], 'width_u': round(ub - ua, 2),
                    'print_bbox_mm': [round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)],
                    'fits_256': b[0] >= 0 and b[1] >= 0 and b[3] <= 256 and b[4] <= 256 and b[5] <= 256,
                    'margin_to_bed_edge': round(min(b[0], b[1], 256 - b[3], 256 - b[4]), 1),
                    'vol_cm3': round(v / 1000, 1), 'est_g_ABS': round(v / 1000 * 1.04 * fill, 0)}
        t = gp_Trsf(); t.SetTranslation(gp_Vec(-133, -93, -38.1)); asm.append(trsf(s, t))
    bld = BRep_Builder(); comp = TopoDS_Compound(); bld.MakeCompound(comp)
    for s in asm: bld.Add(comp, s)
    w = STEPControl_Writer(); w.Transfer(comp, STEPControl_AsIs); w.Write(f'{OUT}/deck_printed_draft_placed_v55_model_coords.step')
    # butterfly key (print flat) and hybrid seam joiner (flat bar welded under the printed strip, coroplast rests on it)
    key = bowtie(0, 0, 0.0, 0, BF_T); t = gp_Trsf(); t.SetTranslation(gp_Vec(128, 128, 0)); key = trsf(key, t)
    BRepMesh_IncrementalMesh(key, 0.05, False, 0.2, True); StlAPI_Writer().Write(key, f'{OUT}/deck_print_butterfly_key.stl')
    joiner = box(118, 113, 0, 138, 143, 2.0)
    BRepMesh_IncrementalMesh(joiner, 0.05, False, 0.2, True); StlAPI_Writer().Write(joiner, f'{OUT}/deck_print_seam_joiner_hybrid.stl')
    import ezdxf
    d = ezdxf.new('R2010', setup=True); d.units = ezdxf.units.MM; m = d.modelspace()
    v0, v1 = SUP_F[1] + GAP, SUP_R[0] - GAP
    c0, c1 = SPLIT['MIDSIDES']['seams'][0] + GAP, SPLIT['MIDSIDES']['seams'][1] - GAP
    m.add_lwpolyline([(c0, v0), (c1, v0), (c1, v1), (c0, v1)], close=True)
    for (u, v, dd, lab) in HOLES_C:
        if c0 < u < c1 and v0 < v < v1: m.add_circle((u, v), dd / 2)
    d.saveas(f'{OUT}/deck_hybrid_coroplast_centre.dxf')
    opt = {'B_all_printed': [k for k in rep if k[0] in 'FMR'], 'C_hybrid': [k for k in rep if k[0] in 'FRS']}
    tot = {o: {'tiles': len(ks), 'est_g_ABS': round(sum(rep[k]['est_g_ABS'] for k in ks), 0), 'vol_cm3': round(sum(rep[k]['vol_cm3'] for k in ks), 0)} for o, ks in opt.items()}
    tot['keys'] = {'B_all_printed': sum(len(v) for sp in ('FRONT', 'MIDDLE', 'REAR') for v in SPLIT[sp]['keys'].values()),
                   'C_hybrid': sum(len(v) for sp in ('FRONT', 'REAR') for v in SPLIT[sp]['keys'].values())}
    tot['coroplast_centre_C'] = [round(c1 - c0, 2), round(v1 - v0, 2)]
    tot['hours_at_13mm3s'] = {o: round(tot[o]['est_g_ABS'] / 1.04 / 13 * 1000 / 3600, 1) for o in opt}
    tot['C_holes_moved'] = [(h0[0], h0[1], h1[0]) for h0, h1 in zip(HOLES, HOLES_C) if h0[0] != h1[0]]
    tot['C_seam_under_bed_mm'] = [round(SPLIT['MIDSIDES']['seams'][0] - BED[0], 1), round(BED[2] - SPLIT['MIDSIDES']['seams'][1], 1)]
    json.dump({'tiles': rep, 'total': tot}, open(f'{OUT}/deck_printed_draft_report.json', 'w'), indent=1)
    for k, r in rep.items(): print(k, r)
    print(tot)
