"""Review drawing for the printed-deck DRAFT: options A (coroplast v3), B (all printed), C (hybrid). Usage: python deck_printed_drawing.py OUTDIR"""
import sys, json, math, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
OUTD = sys.argv[1]
_src = open('build/cad-model/deck/make_deck_v3.py').read().split('# ledge clips')[0]
exec('\n'.join(l for l in _src.split('\n') if not l.startswith(('import', 'from', 'matplotlib', 'OUT ='))))
rep = json.load(open(f'{OUTD}/deck_printed_draft_report.json'))
T = rep['tiles']
def R(ax, x0, y0, x1, y1, **kw): ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0), **kw))
PR, CO = '#e9b872', '#cfe8c8'

def plan(ax, title, layout, holes=None):
    ax.set_aspect('equal'); ax.set_xlim(-10, 530); ax.set_ylim(-10, 545); ax.set_xticks([]); ax.set_yticks([])
    R(ax, 0, 0, 520, 520, fill=False, ec='k', lw=0.8)
    R(ax, 0, SUP_F[0], 520, SUP_F[1], fc='#bbbbbb', ec='none'); R(ax, 0, SUP_R[0], 520, SUP_R[1], fc='#bbbbbb', ec='none')
    for (u0, v0, u1, v1, c, lab) in layout:
        R(ax, u0, v0, u1, v1, fc=c, ec='k', lw=0.7)
        if lab: ax.text((u0 + u1) / 2, (v0 + v1) / 2, lab, ha='center', va='center', fontsize=7.5, weight='bold')
    for n, (a, b, va, vb) in NOTCH.items(): R(ax, a, va, b, vb, fc='w', ec='k', lw=0.5)
    for (u, v, d, lab) in (holes or HOLES): ax.add_patch(Circle((u, v), max(d / 2, 2.5), fc='w', ec='k', lw=0.5))
    R(ax, BED[0], BED[1], BED[2], BED[3], fill=False, ec='tab:red', ls='--', lw=1.2)
    ax.set_title(title, fontsize=9.5)

F = [(0.5, 0.5, 260, 79.25, PR, 'F1'), (260, 0.5, 519.5, 79.25, PR, 'F2')]
Rr = [(0.5, 438.5, 255, 519.5, PR, 'R1'), (255, 438.5, 519.5, 519.5, PR, 'R2')]
ms = [0.5, 88.5, 176.5, 264.5, 352, 398, 465, 519.5]
M = [(ms[i], 100.25, ms[i + 1], 417.5, PR, f'M{i + 1}') for i in range(7)]
fig = plt.figure(figsize=(17, 12.5))
ax = fig.add_axes([0.01, 0.50, 0.32, 0.46])
plan(ax, 'A. Coroplast v3 (as now): 3 cut pieces', [(0.5, 0.5, 519.5, 79.25, CO, 'front'), (0.5, 100.25, 519.5, 417.5, CO, 'middle'), (0.5, 438.5, 519.5, 519.5, CO, 'rear')])
ax = fig.add_axes([0.34, 0.50, 0.32, 0.46])
plan(ax, f'B. All printed: {rep["total"]["B_all_printed"]["tiles"]} tiles, about {rep["total"]["B_all_printed"]["est_g_ABS"]:.0f} g', F + M + Rr)
for us, vs in ((88.5, [150, 260, 370]), (176.5, [150, 260, 370]), (264.5, [150, 260, 370]), (352, [150, 260, 370]), (398, [150, 235, 340]), (465, [150, 260, 370]), (260, [15, 38]), (255, [452, 505])):
    for vk in vs: ax.plot(us, vk, marker='X', color='tab:blue', ms=5)
ax = fig.add_axes([0.67, 0.50, 0.32, 0.46])
cc = rep['total']['coroplast_centre_C']; S0, S1 = T['SL']['u'][1], T['SR']['u'][0]
mv = {(a, b): c for a, b, c in rep['total']['C_holes_moved']}
HOLES_C = [(mv.get((u, v), u), v, d, lab) for (u, v, d, lab) in HOLES]
plan(ax, f'C. Hybrid (your pick), rev 2: wider side strips, {rep["total"]["C_hybrid"]["tiles"]} printed tiles + coroplast', F + Rr + [(0.5, 100.25, S0, 417.5, PR, f'SL\n{S0 - 0.5:.1f}'), (S0, 100.25, S1, 417.5, CO, f'coroplast\n{cc[0]:.0f} x {cc[1]:.0f}\n(under the bed)'), (S1, 100.25, 519.5, 417.5, PR, f'SR\n{519.5 - S1:.1f}')], HOLES_C)
for us, vs in ((260, [15, 38]), (255, [452, 505])):
    for vk in vs: ax.plot(us, vk, marker='X', color='tab:blue', ms=5)
for vk in (130, 260, 390): ax.plot(S0, vk, marker='s', color='tab:purple', ms=5)
for vk in (130, 310, 400): ax.plot(S1, vk, marker='s', color='tab:purple', ms=5)
for n, (a, b, c0, c1) in {'SSR': (349, 437, 182, 217), 'RS-25': (361, 431, 243, 278)}.items():
    R(ax, a, c0, b, c1, fill=False, ec='tab:blue', ls=':', lw=1.0); ax.text((a + b) / 2, (c0 + c1) / 2, n, fontsize=6, color='tab:blue', va='center', ha='center')
ax.annotate('SSR + RS-25 DIN rails\n(under the deck) moved\n10 left: ends 3 short\nof the SR seam', xy=(437, 199.5), xytext=(300, 140), fontsize=6.5, color='tab:blue', arrowprops=dict(arrowstyle='->', color='tab:blue', lw=0.7))
ax.text(S0 + 2, 425, f'seam {rep["total"]["C_seam_under_bed_mm"][0]:.0f} under bed', fontsize=6, color='tab:red')
ax.text(S1 - 2, 425, f'{rep["total"]["C_seam_under_bed_mm"][1]:.0f} under bed', fontsize=6, color='tab:red', ha='right')
fig.text(0.02, 0.475, 'Plans from above (u from the frame inner left face, v from the inner front face). Orange = printed, green = coroplast, red dashes = bed plate outline, '
         'grey = bed supports, blue X = butterfly keys under the seams, purple squares = seam joiners (C), blue dots = DIN rails under the deck (C).', fontsize=8.5)
# bed fit sketches
def bed(ax, title):
    ax.set_aspect('equal'); R(ax, 0, 0, 256, 256, fc='#f2f2f2', ec='k'); ax.set_xlim(-5, 261); ax.set_ylim(-5, 261); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(title, fontsize=8.5)
def diag_rect(ax, L, w, c, off=0.0):
    ca, sa = math.cos(math.pi / 4), math.sin(math.pi / 4)
    pts = [(-L / 2, -w / 2 + off), (L / 2, -w / 2 + off), (L / 2, w / 2 + off), (-L / 2, w / 2 + off)]
    ax.add_patch(Polygon([(128 + x * ca - y * sa, 128 + x * sa + y * ca) for x, y in pts], closed=True, fc=c, ec='k'))
ax = fig.add_axes([0.01, 0.20, 0.15, 0.24]); bed(ax, 'F/R tiles: flat on the\ndiagonal, top face down\n(brim 5 mm max; R2 4)'); diag_rect(ax, 264.5, 81, PR)
ax = fig.add_axes([0.17, 0.20, 0.15, 0.24]); bed(ax, 'M / S strips: standing on\nedge on the diagonal\n(SL, SR: 79.5 tall, one per plate)'); diag_rect(ax, 317.25, 4.3, PR, -8); diag_rect(ax, 317.25, 4.3, PR, 8)
ax = fig.add_axes([0.33, 0.21, 0.15, 0.22]); ax.set_title('M / S strip, side view on the bed', fontsize=8.5)
R(ax, 0, 0, 317.25, 88, fc=PR, ec='k'); ax.set_aspect('equal'); ax.set_xlim(-10, 330); ax.set_ylim(-5, 140); ax.set_yticks([0, 46, 88]); ax.set_xticks([0, 317])
ax.text(158, 100, 'height = strip width: 46 to 88\n(4.3 thick wall, brim 10)', ha='center', fontsize=7.5)
# joint detail
ax = fig.add_axes([0.50, 0.21, 0.22, 0.22]); ax.set_aspect('equal'); ax.set_title('Seam: straight hairline on top, butterfly key\nin pockets underneath (section across the seam)', fontsize=8.5)
R(ax, -40, 0, 0, 4.3, fc=PR, ec='k'); R(ax, 0.2, 0, 40, 4.3, fc=PR, ec='k')
R(ax, -10, 0, 10, 2.0, fc='tab:blue', ec='k'); ax.text(0, -3, 'key 20 x 12 x 2 (acetone-welded)', ha='center', fontsize=7, va='top')
ax.text(-38, 5.2, 'top (visible)', fontsize=7); ax.set_xlim(-42, 42); ax.set_ylim(-9, 9); ax.axis('off')
ax = fig.add_axes([0.73, 0.21, 0.25, 0.22]); ax.set_aspect('equal'); ax.set_title('C: printed strip to coroplast (section)', fontsize=8.5)
R(ax, -40, 0, 0, 4.3, fc=PR, ec='k'); R(ax, 0.3, 0, 40, 4.3, fc=CO, ec='k'); R(ax, -12, -2, 8, 0, fc='tab:purple', ec='k')
ax.text(-12, -3, 'seam joiner 20 x 30 x 2, welded under the printed strip;\nthe coroplast edge rests on it (3 per side)', fontsize=7, va='top')
ax.text(-38, 5.2, 'printed strip', fontsize=7); ax.text(5, 5.2, 'coroplast', fontsize=7); ax.set_xlim(-42, 42); ax.set_ylim(-11, 9); ax.axis('off')
# table + notes
ax = fig.add_axes([0.01, 0.01, 0.98, 0.17]); ax.axis('off')
b, c = rep['total']['B_all_printed'], rep['total']['C_hybrid']
rows = [('', 'A coroplast v3', 'B all printed', 'C hybrid'),
        ('parts', '3 cut pieces', f"{b['tiles']} tiles + {rep['total']['keys']['B_all_printed']} keys", f"{c['tiles']} tiles + {rep['total']['keys']['C_hybrid']} keys + 6 joiners + coroplast {cc[0]:.0f} x {cc[1]:.0f}"),
        ('ABS', '-', f"about {b['est_g_ABS']:.0f} g, roughly {rep['total']['hours_at_13mm3s']['B_all_printed']:.0f} h, ~9 plates", f"about {c['est_g_ABS']:.0f} g, roughly {rep['total']['hours_at_13mm3s']['C_hybrid']:.0f} h, 6 plates"),
        ('looks', 'cut edges show', 'clean all over, hairline seams', 'clean where it shows; coroplast only under the bed'),
        ('heat', 'PP, softens ~80-100C', 'ABS/ASA ~95-100C, stiffer warm', 'printed parts as B, centre as A; foil tape on top')]
txt = '\n'.join(f"{r[0]:<7}{r[1]:<24}{r[2]:<40}{r[3]}" for r in rows) + (
       "\nSame outline, holes and 4.3 thickness as deck v3, so the 31 ledge clips stay; holes print in (no drilling). DRAFT: seams sit in gaps between the bay screw holes.\n"
       "B: acetone-weld the middle strips face down on a flat table (or add a clip under each loose strip end). C: coroplast centre goes up from below first, then SL/SR,\n"
       "their joiners sliding under its edges. C moves the SSR and RS-25 rail screws 10 left (u 359/427, 371/421). Extra clips may be needed. Times ~13 mm3/s on the P1S.")
ax.text(0, 1, txt, va='top', family='monospace', fontsize=8.4)
fig.savefig(f'{OUTD}/deck_printed_draft_drawing.png', dpi=100)
