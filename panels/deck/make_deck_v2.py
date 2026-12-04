"""Deck v2: three coroplast pieces BETWEEN the low bed supports (CAD hub 2026-12-03, DRAFT pending the builder's pick).
The two bed-support 2020s stay in the frame plane (no +20 raise), so a one-piece deck at the v6 height no longer fits.
Each piece sits inside the frame opening, top flush with the rail tops (model Z -38.1), on printed edge clips in the
side slots of the frame rails and of the supports.
Plan coords (same as v1): origin = frame inner LEFT x inner FRONT faces, u = printer X + 58, v = printer Y + 18
(model: u = X + 133, v = Y + 93). Frame inner 520 x 520. Supports: v 79.75..99.75 (front) and 418..438 (rear), full width.
Usage: python make_deck_v2.py OUTDIR  -> deck_3piece_v2.dxf (R2010, mm 1:1) + deck_3piece_v2.png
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
    (492.5, 336.0, 4.5, 'mains Wago rail'), (492.5, 406.0, 4.5, ''),
]
# edge clips: (u, v, which edge) printed clips into the side slot below the deck edge
CLIPS = ([(18, GAP, 'front rail'), (488, GAP, 'front rail')] +
         [(GAP, 55, 'left rail'), (520 - GAP, 55, 'right rail')] +
         [(u, SUP_F[0] - GAP, 'front support') for u in (100, 260, 420)] +
         [(u, SUP_F[1] + GAP, 'front support') for u in (40, 300, 470)] +
         [(GAP, v, 'left rail') for v in (168, 268, 348)] + [(520 - GAP, v, 'right rail') for v in (168, 268, 348)] +
         [(u, SUP_R[0] - GAP, 'rear support') for u in (60, 200, 470)] +
         [(u, SUP_R[1] + GAP, 'rear support') for u in (60, 300, 430)] +
         [(GAP, 460, 'left rail'), (520 - GAP, 460, 'right rail'), (GAP, 513, 'left rail'), (520 - GAP, 513, 'right rail')] +
         [(u, 520 - GAP, 'rear rail') for u in (158, 308, 418)])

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
    for (u, v, lab) in CLIPS: m.add_circle((u, v), 3, dxfattribs={'layer': 'CLIPS'})
    m.add_lwpolyline([(0, 0), (520, 0), (520, 520), (0, 520)], close=True, dxfattribs={'layer': 'REFERENCE'})
    for (a, b) in (SUP_F, SUP_R):
        m.add_lwpolyline([(0, a), (520, a), (520, b), (0, b)], close=True, dxfattribs={'layer': 'REFERENCE'})
    d.saveas(f'{OUT}/deck_3piece_v2.dxf')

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
    for (u, v, lab) in CLIPS: ax.plot(u, v, 's', ms=4, mec='tab:red', mfc='none')
    ax.set_xlim(-10, 560); ax.set_ylim(-60, 530)
    ax.set_title('Deck v2 DRAFT: 3 coroplast pieces between the bed supports, top flush with rail tops\n'
                 'Plan from above; u from the frame inner LEFT face, v from the inner FRONT face (mm). Red squares = edge clips.', fontsize=10)
    ax.text(0, -20, 'Bay changes this needs: LRS-350 and LOP-600 DIN rails on 10 mm spacers (bodies pass 1.7 under the supports); LRS rail 2 mm forward, LOP 1.5,\n'
            'Wago rail 1; CPAP driver board 18 mm lower; LV-left channel starts at v 102 (2 mm behind the front support); wire lanes dip under the supports (~Z -60..-65).',
            fontsize=8, va='top')
    fig.savefig(f'{OUT}/deck_3piece_v2.png', dpi=110, bbox_inches='tight')

if __name__ == '__main__':
    b = check(); print('issues:', b or 'none')
    dxf(); png()
    for n, p in PIECES.items():
        vs = [q[1] for q in p]; print(n, 'v', min(vs), max(vs), 'depth', round(max(vs) - min(vs), 2))
