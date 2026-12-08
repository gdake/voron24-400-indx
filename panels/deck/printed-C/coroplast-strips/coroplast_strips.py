"""Coroplast stand-ins for the printed deck side strips SL / SR (deck option C), CAD hub 2026-12-07.
Same outline and holes as deck_print_SL/SR (from deck_printed_draft.py: SL u 0.5..80, SR u 440..519.5, v 100.25..417.5).
DXF origin = the strip's FRONT-LEFT corner seen from above (top face), x to the right (u), y to the rear (v). mm 1:1.
Also writes the joiner positions on the coroplast centre (joiners now hang from the centre, so strips drop in from the top).
Usage: python coroplast_strips.py OUTDIR"""
import sys, ezdxf, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
V0, V1 = 100.25, 417.5; L = V1 - V0
STRIPS = {'SL': (0.5, 80.0, []), 'SR': (440.0, 519.5, [(492.5, 336.0, 4.5, 'mains Wago rail'), (492.5, 366.0, 4.5, '')])}
CENTRE_U = (80.5, 439.5)
JOIN = {'left': [29.75, 159.75, 289.75], 'right': [29.75, 209.75, 299.75]}   # joiner centres from the front end
rows = []
fig, axs = plt.subplots(1, 2, figsize=(9, 11))
for ax, (name, (u0, u1, holes)) in zip(axs, STRIPS.items()):
    W = u1 - u0
    d = ezdxf.new('R2010', setup=True); d.units = ezdxf.units.MM; m = d.modelspace()
    for lay in ('OUTLINE', 'HOLES', 'TEXT'): d.layers.add(lay)
    m.add_lwpolyline([(0, 0), (W, 0), (W, L), (0, L)], close=True, dxfattribs={'layer': 'OUTLINE'})
    ax.plot([0, W, W, 0, 0], [0, 0, L, L, 0], 'k-')
    for (u, v, dd, lab) in holes:
        x, y = u - u0, v - V0
        m.add_circle((x, y), dd / 2, dxfattribs={'layer': 'HOLES'}); rows.append((name, round(x, 2), round(y, 2), dd))
        ax.add_patch(plt.Circle((x, y), dd / 2, fill=False, color='tab:red'))
        ax.annotate(f'D{dd} at {x:.1f} from left, {y:.2f} from front', (x, y), (3, y + (12 if y > 250 else -18)), fontsize=8, color='tab:red')
    m.add_text(f'{name} FRONT, flutes front-to-back, 4.3 coroplast', height=3, dxfattribs={'layer': 'TEXT'}).set_placement((2, -8))
    d.saveas(f'{OUT}/deck_coroplast_{name}.dxf')
    inner = 'right' if name == 'SL' else 'left'
    ax.text(W / 2, -10, 'FRONT', ha='center', fontsize=10); ax.text(W / 2, L + 4, 'REAR', ha='center', fontsize=10)
    ax.text(-4 if name == 'SL' else W + 4, L / 2, 'frame side', rotation=90, va='center', ha='center', fontsize=8)
    ax.text(W + 4 if name == 'SL' else -4, L / 2, 'under the bed', rotation=90, va='center', ha='center', fontsize=8)
    ax.set_title(f'{name}: {W:.1f} x {L:.2f} (top view)\ncut from 4.3 coroplast, flutes front to back', fontsize=10)
    ax.set_xlim(-12, W + 12); ax.set_ylim(-16, L + 10); ax.set_aspect('equal'); ax.set_xticks([0, W]); ax.set_yticks([0, L])
fig.suptitle('Deck side strips, coroplast stand-ins (DXF: deck_coroplast_SL.dxf / _SR.dxf)', fontsize=11)
plt.tight_layout(); plt.savefig(f'{OUT}/deck_coroplast_strips.png', dpi=110)
print('strip', round(STRIPS['SL'][1] - STRIPS['SL'][0], 2), 'x', L, 'holes', rows)
