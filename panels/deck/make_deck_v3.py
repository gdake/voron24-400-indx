"""Deck v3: three coroplast pieces BETWEEN the low bed supports. the builder picked this layout 2026-12-04 (CAD hub).
v3 = v2 + four D6 lead holes for the bed blowers (bed-blowers/), foil-tape area, blower tray footprints, clip placement export.
The two bed-support 2020s stay in the frame plane (no +20 raise), so a one-piece deck at the v6 height no longer fits.
Each piece sits inside the frame opening, top flush with the rail tops (model Z -38.1), on printed edge clips in the
side slots of the frame rails and of the supports.
Plan coords (same as v1): origin = frame inner LEFT x inner FRONT faces, u = printer X + 58, v = printer Y + 18
(model: u = X + 133, v = Y + 93). Frame inner 520 x 520. Supports: v 79.75..99.75 (front) and 418..438 (rear), full width.
Usage: python make_deck_v3.py OUTDIR [clip.step clip_short.step]  -> deck_3piece_v3.dxf (R2010, mm 1:1) + deck_3piece_v3.png
       (+ deck_clips_placed_v55_model_coords.step when the clip STEP from deck_clip.py is given)
"""
import sys, ezdxf
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle

OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
GAP = 0.5
SUP_F, SUP_R = (79.75, 99.75), (418.0, 438.0)
NOTCH = {'FL': (0, 19, 13.3, 34.9), 'FR': (501, 520, 13.3, 34.9), 'RL': (0, 19, 485.1, 506.7), 'RR': (501, 520, 485.1, 506.7)}

def piece(v0, v1, notches):
    """Rectangle u GAP..520-GAP x v0..v1 with corner notches (u0,u1,va,vb) cut from its left/right edges."""
    u0, u1 = GAP, 520 - GAP
    left = [(u0, v0)]; right = [(u1, v0)]
    pts = [(u0, v0), (u1, v0)]
    for k in sorted([n for n in notches if NOTCH[n][0] > 250], key=lambda n: NOTCH[n][2]):
        a, b, va, vb = NOTCH[k]; pts += [(u1, va), (a, va), (a, vb), (u1, vb)]
    pts += [(u1, v1), (u0, v1)]
    for k in sorted([n for n in notches if NOTCH[n][0] < 250], key=lambda n: -NOTCH[n][2]):
        a, b, va, vb = NOTCH[k]; pts += [(u0, vb), (b, vb), (b, va), (u0, va)]
    return pts

PIECES = {
    'FRONT':  piece(GAP, SUP_F[0] - GAP, ['FL', 'FR']),
    'MIDDLE': piece(SUP_F[1] + GAP, SUP_R[0] - GAP, []),
    'REAR':   piece(SUP_R[1] + GAP, 520 - GAP, ['RL', 'RR']),
}
# holes: (u, v, diameter, label)
HOLES = [
    (215.0, 499.45, 28.0, 'CPAP riser'),
    (280.0, 473.0, 20.0, 'bed leads (provisional)'),
    (364.0, 503.0, 25.0, 'Z-chain AWD drop (provisional)'),
    # DIN rails, 2x M4 per rail, 10 from each end (fastener size assumed in v1)
    (248.5, 60.5, 4.5, 'LRS-350 rail (10 mm spacers)'), (428.5, 60.5, 4.5, ''),
    (145.0, 165.0, 4.5, 'Octopus rail'), (145.0, 313.0, 4.5, ''),
    (369.0, 199.5, 4.5, 'SSR rail'), (437.0, 199.5, 4.5, ''),
    (381.0, 260.5, 4.5, 'RS-25 rail'), (431.0, 260.5, 4.5, ''),
    (335.0, 398.5, 4.5, 'LOP-600 rail (10 mm spacers)'), (415.0, 398.5, 4.5, ''),
    (492.5, 336.0, 4.5, 'mains Wago rail'), (492.5, 366.0, 4.5, ''),   # v3: rear screw 406 -> 366, else under the RR blower tray
    # bed blower leads (bed-blowers/bed_blowers.py), one beside each tray's outer rear corner; drill on assembly if the lead exits elsewhere
    (33.0, 42.0, 6.0, 'blower FL leads'), (475.8, 42.0, 6.0, 'blower FR leads'),
    (33.0, 475.75, 6.0, 'blower RL leads'), (475.8, 475.75, 6.0, 'blower RR leads'),
]
# bed blower units rev B 12-05 (tray footprints, deck uv), from bed-blowers/out/bed_blowers_revB_report.json
UNITS = {'FL': (-8.54, 47.35, 48.8, 146.95), 'FR': (460.0, 47.35, 517.34, 146.95),
         'RL': (-8.54, 370.8, 48.8, 470.4), 'RR': (460.0, 370.8, 517.34, 470.4)}
BED = (50.8, 53.2, 458.0, 460.4)   # bed plate footprint (model X -82.2..325, Y -39.8..367.4)
# ledge clips (clip/deck_clip.py): (u, v, edge, kind). kind 'S' = short-plate clip that clears a DIN rail on 10 mm spacers.
# v3 positions after the 12-04 model check (12 v2 clips clashed with the bay: slid along their face, 2 dropped, 4 S added).
CLIPS = ([(36, GAP, 'front rail', 'N'), (483, GAP, 'front rail', 'N')] +
         [(GAP, 55, 'left rail', 'N'), (520 - GAP, 55, 'right rail', 'N')] +
         [(u, SUP_F[0] - GAP, 'front support', 'N') for u in (100, 227, 450)] +
         [(u, SUP_F[0] - GAP, 'front support', 'S') for u in (283, 393)] +          # over the LRS-350 DIN rail
         [(u, SUP_F[1] + GAP, 'front support', 'N') for u in (37, 300, 470)] +
         [(GAP, v, 'left rail', 'N') for v in (168, 268, 348)] + [(520 - GAP, v, 'right rail', 'N') for v in (168, 268, 315)] +
         [(u, SUP_R[0] - GAP, 'rear support', 'N') for u in (37, 200, 314)] +
         [(u, SUP_R[0] - GAP, 'rear support', 'S') for u in (360, 419)] +           # over the LOP-600 DIN rail (u 440 hit the bed-heater mains lane)
         [(u, SUP_R[1] + GAP, 'rear support', 'N') for u in (77, 300, 430)] +
         [(GAP, 460, 'left rail', 'N'), (520 - GAP, 473, 'right rail', 'N')] +   # 12-09: right clip was 460, hit the inlet fuse holder (SolidCraft check)
         [(u, 520 - GAP, 'rear rail', 'N') for u in (118, 308, 418)])

def which_piece(v):
    for name, pts in PIECES.items():
        vs = [p[1] for p in pts]
        if min(vs) - 1e-6 <= v <= max(vs) + 1e-6: return name

def check():
    bad = []
    for (u, v, d, lab) in HOLES:
        p = which_piece(v)
        if p is None: bad.append(f'hole {lab or (u, v)} not on a piece'); continue
        vs = [q[1] for q in PIECES[p]]
        web = min(v - d/2 - min(vs), max(vs) - v - d/2, u - d/2 - GAP, 520 - GAP - u - d/2)
        if web < 2.0: bad.append(f'hole {lab or (u, v)} web {web:.2f}')
    return bad

def dxf():
    d = ezdxf.new('R2010', setup=True); d.units = ezdxf.units.MM
    for lay in ('OUTLINE', 'HOLES', 'CLIPS', 'REFERENCE', 'TEXT'): d.layers.add(lay)
    m = d.modelspace()
    for name, pts in PIECES.items():
        m.add_lwpolyline(pts, close=True, dxfattribs={'layer': 'OUTLINE'})
        vs = [p[1] for p in pts]
        m.add_text(f'{name} piece', dxfattribs={'layer': 'TEXT', 'height': 6}).set_placement((200, (min(vs) + max(vs))/2))
    for (u, v, dd, lab) in HOLES: m.add_circle((u, v), dd/2, dxfattribs={'layer': 'HOLES'})
    for (u, v, lab, k) in CLIPS: m.add_circle((u, v), 3 if k == 'N' else 4, dxfattribs={'layer': 'CLIPS'})
    m.add_lwpolyline([(0, 0), (520, 0), (520, 520), (0, 520)], close=True, dxfattribs={'layer': 'REFERENCE'})
    for (a, b) in (SUP_F, SUP_R):
        m.add_lwpolyline([(0, a), (520, a), (520, b), (0, b)], close=True, dxfattribs={'layer': 'REFERENCE'})
    for (u0, v0, u1, v1) in list(UNITS.values()) + [BED]:
        m.add_lwpolyline([(u0, v0), (u1, v0), (u1, v1), (u0, v1)], close=True, dxfattribs={'layer': 'REFERENCE'})
    d.saveas(f'{OUT}/deck_3piece_v3.dxf')

def png():
    fig, ax = plt.subplots(figsize=(11, 12)); ax.set_aspect('equal')
    ax.add_patch(Rectangle((0, 0), 520, 520, fill=False, ec='k', lw=1.2))
    for (a, b), lab in ((SUP_F, 'front bed support 2020 (stays in the frame plane)'), (SUP_R, 'rear bed support 2020')):
        ax.add_patch(Rectangle((0, a), 520, b - a, fc='#bbbbbb', ec='k', lw=0.6)); ax.text(260, (a + b)/2, lab, ha='center', va='center', fontsize=8)
    cols = {'FRONT': '#dce9f7', 'MIDDLE': '#e3f2df', 'REAR': '#f7ecd9'}
    for name, pts in PIECES.items():
        ax.add_patch(Polygon(pts, closed=True, fc=cols[name], ec='k', lw=1.0))
        vs = [p[1] for p in pts]; us = [p[0] for p in pts]
        ax.text(30, (min(vs) + max(vs))/2 + (0 if name == 'MIDDLE' else 18),
                f'{name}: {max(us) - min(us):.0f} x {max(vs) - min(vs):.2f}', fontsize=9, weight='bold')
    for (u, v, dd, lab) in HOLES:
        ax.add_patch(Circle((u, v), dd/2, fc='w', ec='k', lw=0.8))
        if lab: ax.text(u + dd/2 + 2, v + 2, f'{lab}  D{dd:g} ({u:g}, {v:g})', fontsize=6.5)
    for (u, v, lab, k) in CLIPS: ax.plot(u, v, 's' if k == 'N' else 'D', ms=4 if k == 'N' else 5, mec='tab:red', mfc='none' if k == 'N' else 'tab:red')
    ax.add_patch(Rectangle((BED[0], BED[1]), BED[2]-BED[0], BED[3]-BED[1], fill=False, ec='tab:red', ls='--', lw=1.0))
    ax.text(BED[0] + 4, BED[3] - 10, 'bed plate outline above: foil tape (shiny side up) on the deck inside this', fontsize=7, color='tab:red')
    for n, (u0, v0, u1, v1) in UNITS.items():
        ax.add_patch(Rectangle((u0, v0), u1-u0, v1-v0, fc='#ffd27f', ec='k', lw=0.8, alpha=0.8, hatch='//'))
        ax.text((u0+u1)/2, (v0+v1)/2, f'blower\n{n}', ha='center', va='center', fontsize=7, weight='bold')
    ax.set_xlim(-10, 560); ax.set_ylim(-70, 530)
    ax.set_title('Deck v3 (the builder picked 12-04): 3 coroplast pieces between the bed supports, top flush with rail tops\n'
                 'Plan from above; u from the frame inner LEFT face, v from the inner FRONT face (mm). Red squares = ledge clips (27), filled diamonds = short clips over DIN rails (4). Orange = bed blower units on top.', fontsize=10)
    ax.text(0, -20, 'Bay changes this needs: LRS-350 and LOP-600 DIN rails on 10 mm spacers (bodies pass 1.7 under the supports); LRS rail 2 mm forward, LOP 1.5,\n'
            'Wago rail 1; CPAP driver board 18 mm lower; LV-left channel starts at v 102 (2 mm behind the front support); wire lanes dip under the supports (~Z -60..-65).\n'
            'Coroplast flutes run front to back on all three pieces. Middle piece goes in from below (it is trapped under the bed).',
            fontsize=8, va='top')
    fig.savefig(f'{OUT}/deck_3piece_v3.png', dpi=110, bbox_inches='tight')

def clips_step(clip_step, path, clip_step_s=None):
    from OCP.STEPControl import STEPControl_Reader, STEPControl_Writer, STEPControl_AsIs
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
    from OCP.gp import gp_Trsf, gp_Ax3, gp_Pnt, gp_Dir
    from OCP.TopoDS import TopoDS_Compound
    from OCP.BRep import BRep_Builder
    def rd(f):
        r = STEPControl_Reader(); r.ReadFile(f); r.TransferRoots(); return r.OneShape()
    clipN = rd(clip_step); clipS = rd(clip_step_s) if clip_step_s else clipN
    FACE = {'front rail': ('v', 0.0, +1), 'rear rail': ('v', 520.0, -1), 'left rail': ('u', 0.0, +1), 'right rail': ('u', 520.0, -1)}
    bld = BRep_Builder(); comp = TopoDS_Compound(); bld.MakeCompound(comp)
    for (u, v, lab, k) in CLIPS:
        clip = clipN if k == 'N' else clipS
        if lab in FACE: ax_, f0, d = FACE[lab]
        else:
            sup = SUP_F if lab.startswith('front') else SUP_R
            ax_ = 'v'
            if v < sup[0]: f0, d = sup[0], -1
            else: f0, d = sup[1], +1
        if ax_ == 'v': org = (u - 133, f0 - 93); dy = (0, d)
        else: org = (f0 - 133, v - 93); dy = (d, 0)
        dx = (dy[1], -dy[0])
        t = gp_Trsf(); t.SetTransformation(gp_Ax3(gp_Pnt(org[0], org[1], -38.1), gp_Dir(0, 0, 1), gp_Dir(dx[0], dx[1], 0)), gp_Ax3())
        bld.Add(comp, BRepBuilderAPI_Transform(clip, t, True).Shape())
    for name, pts in PIECES.items():   # deck pieces as slabs (bounding rectangles, notches ignored)
        us = [p[0] for p in pts]; vs = [p[1] for p in pts]
        bld.Add(comp, BRepPrimAPI_MakeBox(gp_Pnt(min(us) - 133, min(vs) - 93, -42.4), gp_Pnt(max(us) - 133, max(vs) - 93, -38.1)).Shape())
    w = STEPControl_Writer(); w.Transfer(comp, STEPControl_AsIs); w.Write(path)

if __name__ == '__main__':
    b = check(); print('issues:', b or 'none')
    dxf(); png()
    if len(sys.argv) > 2: clips_step(sys.argv[2], f'{OUT}/deck_clips_placed_v55_model_coords.step', sys.argv[3] if len(sys.argv) > 3 else None)
    print('clips', len(CLIPS), 'N', sum(c[3] == 'N' for c in CLIPS), 'S', sum(c[3] == 'S' for c in CLIPS))
    for n, p in PIECES.items():
        vs = [q[1] for q in p]; print(n, 'v', min(vs), max(vs), 'depth', round(max(vs) - min(vs), 2))
