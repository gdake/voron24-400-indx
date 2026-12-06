"""Review drawing for the bed blower unit (FL shown) + deck clip. Usage: python bb_drawing.py OUTDIR"""
import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrow
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else '.']
exec(open('bed_blowers.py').read().split("if __name__")[0])
exec(open('deck_clip.py').read().split("def wedge")[0].split("OUT = sys.argv")[0])   # imports only
OUTD = sys.argv[1]
W_, DECK_T_, T_PLATE_, REACH_, PAD_T_, SLOT_Z_ = 20.0, 4.3, 3.5, 10.5, 3.0, -10.0

def R(ax, x0, y0, x1, y1, **kw): ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0), **kw))

fig = plt.figure(figsize=(17, 12.5))
# ---------- 1. plan
ax = fig.add_axes([0.03, 0.40, 0.46, 0.55]); ax.set_aspect('equal')
R(ax, -153, -70, -133, 75, fc='#cccccc', ec='k', lw=0.6); ax.text(-143, 60, 'left\nframe\nrail', ha='center', fontsize=7)
R(ax, -133, -13.25, -40, 6.75, fc='#cccccc', ec='k', lw=0.6); ax.text(-60, -6, 'front bed support', fontsize=7, ha='center')
R(ax, -82.2, -39.8, -40, 75, fc='#f4c7c7', ec='tab:red', lw=1, alpha=0.6); ax.text(-55, 64, 'BED\n(plate edge\nX -82.2)', fontsize=8, ha='center', color='tab:red')
R(ax, X0, Y0, X1, Y1, fc='#a9c0de', ec='k', lw=1.0)                       # tray
R(ax, XP0, YK0, XP1, YW, fc='#e8eef7', ec='k', lw=0.6, ls=':')             # pocket
ax.text((XP0 + XP1) / 2, -25, '5015 blower\nlying flat, inlet UP\n(52 x 52 pocket, 3 mm rim)', ha='center', fontsize=7.5)
R(ax, X0, YW, X1, Y1, fill=False, ec='#8a6d2f', lw=1.6, ls='--')           # hood
ax.text((X0 + X1) / 2, 24, 'HOOD (plenum)\nroof at Z -19.4', ha='center', fontsize=7.5, color='#5a4410')
R(ax, XP1 - OPEN_W, YW - 0.8, XP1, YW + 0.8, fc='tab:green', ec='none'); ax.text(XP1 - OPEN_W / 2, YW + 2.5, 'A', color='tab:green', ha='center', fontsize=9, weight='bold')
R(ax, XP0, YW - 0.8, XP0 + OPEN_W, YW + 0.8, fc='tab:purple', ec='none'); ax.text(XP0 + OPEN_W / 2, YW + 2.5, 'B', color='tab:purple', ha='center', fontsize=9, weight='bold')
R(ax, X1 - 0.4, SLOT_Y[0], X1 + 0.4, SLOT_Y[1], fc='tab:orange', ec='none')
for yy in (18, 30.75, 43): ax.add_patch(FancyArrow(X1 + 1, yy, 14, 0, width=0.8, head_width=3, color='tab:orange'))
ax.text(X1 + 2, 4, 'jet slot 40 x 4.5\nat deck level', fontsize=7, color='tab:orange')
for (x, y) in SUPPORT_SCREWS: ax.add_patch(Circle((x, y), 3.2, fc='w', ec='k')); ax.plot(x, y, 'k+')
ax.text(SUPPORT_SCREWS[0][0], -10.5, 'M3x8 FHCS into T-nuts\nin the support top slot', fontsize=6.5, ha='center')
for (x, y) in HOOD_SCREWS: ax.add_patch(Circle((x, y), 3.2, fc='#ddd', ec='k', ls='--'))
ax.text(XM, YPI1 - 8.5, 'hood screws from below (M3x8 FHCS)', fontsize=6.5, ha='center')
ax.add_patch(Circle((-100, -51), 3, fc='w', ec='k')); ax.text(-95, -53, 'D6 deck hole for the leads', fontsize=6.5)
ax.annotate('', xy=(X1, -58), xytext=(XB, -58), arrowprops=dict(arrowstyle='<->')); ax.text(X1 - 1, -64, '2.0 to bed', fontsize=7)
ax.set_xlim(-160, -30); ax.set_ylim(-70, 78)
ax.set_title('1. FL unit from above (model X/Y, mm). RR = this turned 180 deg; RL, FR = mirror images.\nOpening A or B depends on the blower (see 4).', fontsize=9.5)
# ---------- 2. section through the slot (X-Z at Y 30)
ax = fig.add_axes([0.53, 0.70, 0.45, 0.25]); ax.set_aspect('equal')
R(ax, -153, -58.1, -133, -38.1, fc='#cccccc', ec='k', lw=0.6)
R(ax, -132.5, -42.4, -40, -38.1, fc='#cfe8c8', ec='k', lw=0.5); ax.text(-60, -46.5, 'middle deck piece 4.3 (foil on top)', fontsize=7, ha='center')
R(ax, X0, Z0, X1, ZT, fc='#a9c0de', ec='k', lw=0.8)
R(ax, X0, ZR0, X1, ZR1, fc='#d8c69a', ec='k', lw=0.8); R(ax, X0, ZT, XP0, ZR0, fc='#d8c69a', ec='k', lw=0.8)
R(ax, XP1, ZT + SLOT_H, X1, ZR0, fc='#d8c69a', ec='k', lw=0.8)
ax.add_patch(FancyArrow(XP1 - 8, ZT + 2.2, 30, 0, width=1.2, head_width=3.2, color='tab:orange'))
R(ax, -82.2, -29.3, -40, -12.4, fc='#f4c7c7', ec='tab:red', lw=0.8); R(ax, -78.6, -30.6, -40, -29.3, fc='#a33', ec='none')
ax.text(-60, -21, 'bed plate', fontsize=7, ha='center', color='tab:red'); ax.text(-41, -34.2, 'heater underside -30.6 (worst case;\nmodel -28.8): 7.5 to 9.3 mm above the deck', fontsize=6.5, ha='right')
ax.axhline(-16.5, color='tab:blue', ls=':', lw=1); ax.text(-152, -15.6, 'left XY joint underside at the gantry\'s hard bottom (about -16.5)', fontsize=6.5, color='tab:blue')
ax.text(X0 + 2, ZR1 + 0.6, f'unit top {ZR1:.1f}', fontsize=6.5); ax.text(XP1 - 30, ZT + 5.2, 'slot -36.1..-31.6', fontsize=6.5, color='tab:orange')
ax.set_xlim(-156, -38); ax.set_ylim(-60, -12); ax.set_title('2. Section through the jet slot (looking from the front, Y 30)', fontsize=9.5)
# ---------- 3. section along Y (Y-Z at X -96)
ax = fig.add_axes([0.53, 0.40, 0.45, 0.27]); ax.set_aspect('equal')
R(ax, -13.25, -58.1, 6.75, -38.1, fc='#cccccc', ec='k', lw=0.6); ax.text(-3.25, -52, 'support', fontsize=6.5, ha='center')
R(ax, -60, -42.4, -13.75, -38.1, fc='#dce9f7', ec='k', lw=0.5); R(ax, 7.25, -42.4, 70, -38.1, fc='#cfe8c8', ec='k', lw=0.5)
R(ax, Y0, Z0, Y1, ZT, fc='#a9c0de', ec='k', lw=0.8); R(ax, Y0, ZT, YK0, ZT + RIM_H, fc='#a9c0de', ec='k', lw=0.8)
R(ax, YK0 + 0.3, ZT, YW, ZT + 15, fc='#666', ec='k', alpha=0.55); ax.text((YK0 + YW) / 2, ZT + 7, '5015 (inlet on top)', fontsize=7, ha='center', color='w')
R(ax, YW, ZR0, Y1, ZR1, fc='#d8c69a', ec='k', lw=0.8); R(ax, YPI1, ZT, Y1, ZR0, fc='#d8c69a', ec='k', lw=0.8)
ax.add_patch(FancyArrow(YW - 6, ZT + 7.5, 16, 0, width=1.5, head_width=4, color='tab:orange'))
ax.plot([-3.25, -3.25], [Z0 - 6, ZT], 'k-', lw=1.5); ax.text(-2, -45.5, 'M3x8 FHCS\n+ T-nut', fontsize=6)
ax.text(YW + 1, ZT + 11, 'outlet opening\n(full height)', fontsize=6.5)
ax.set_xlim(-60, 70); ax.set_ylim(-60, -12); ax.set_title('3. Section along the strip (looking from the bed, X -96)', fontsize=9.5)
ax.set_xlabel('model Y')
# ---------- 4. text: handedness, print list, hardware, clip
ax = fig.add_axes([0.03, 0.02, 0.62, 0.34]); ax.axis('off')
txt = ("4. WHICH HOODS TO PRINT (4 identical trays, plus 2 + 2 hoods)\n"
       "   Lay one blower flat, inlet facing up, outlet pointing away from you.\n"
       "   Outlet at the RIGHT end of that side  ->  set R:  BB_set_R_hood_FL_RR_x2 (x2) + BB_set_R_hood_RL_FR_x2 (x2)\n"
       "   Outlet at the LEFT end                ->  set L:  BB_set_L_hood_FL_RR_x2 (x2) + BB_set_L_hood_RL_FR_x2 (x2)\n"
       "   (FL/RR hoods use opening A for set R, B for set L; the RL/FR hoods are the mirror images.)\n\n"
       "PRINT: ABS/ASA, 4 walls. Tray flat side down (BB_tray_x4.stl x4, ~12 g). Hoods roof down, no supports (~9 g).\n"
       "       Deck clips on their side (deck_clip_x27.stl x27 + deck_clip_short_x4.stl x4, ~1.5 g each).\n\n"
       "HARDWARE: per unit 4x M3x8 flat head (2 tray->support T-nuts, 2 tray->hood, self-tapping into the hood bosses),\n"
       "          2x M3 T-nuts (support top slot). Blower held in its pocket with a few dabs of high-temp RTV silicone.\n"
       "          Clips: 31x M3x8 button head + 31x M3 T-nuts (side slots of the rails and supports).\n\n"
       "CHECK FIRST (calipers on one blower): body about 51 x 51 x 15; outlet about 20 x 15, flush with the end of its side.\n"
       "WIRING: 4 blowers on FAN4 as 2 pairs (24V, jumper VIN); leads down through the D6 deck holes, then sideways\n"
       "        (Z drive below) along the nearest Z-motor lead to the Octopus. Label both ends.\n"
       "KEEP CLEAR: nothing new under the right XY joint lower than Z -17.5 (an X endstop there would hit the right units).")
ax.text(0, 1, txt, va='top', family='monospace', fontsize=8.6)
# clip sketch
ax = fig.add_axes([0.70, 0.04, 0.28, 0.30]); ax.set_aspect('equal')
R(ax, -20, -20, 0, 0, fc='#cccccc', ec='k', lw=0.6); R(ax, -1.8, -13.1, 0.01, -6.9, fc='w', ec='none')
ax.text(-10, -17.5, '2020', ha='center', fontsize=7)
R(ax, 0.5, -4.3, 30, 0, fc='#cfe8c8', ec='k', lw=0.5); ax.text(16, -2.6, 'coroplast 4.3 (flush)', fontsize=6.5, ha='center')
prof = [(-1.4, -12.9), (0, -12.9), (0, -17), (3.5, -17), (3.5, -11.8), (10.5, -7.3), (10.5, -4.3), (0, -4.3), (0, -7.1), (-1.4, -7.1)]
ax.add_patch(Polygon(prof, closed=True, fc='#f2b36b', ec='k', lw=0.8))
ax.plot([-4, 8], [-10, -10], 'k--', lw=0.8); ax.text(4.5, -15.5, 'M3x8 BHCS\n+ T-nut', fontsize=6)
ax.set_xlim(-22, 32); ax.set_ylim(-22, 3); ax.set_title('Deck ledge clip (section; 20 wide, pads split\naround the screw head)', fontsize=9)
fig.savefig(f'{OUTD}/bed_blowers_drawing.png', dpi=100); fig.savefig(f'{OUTD}/bed_blowers_drawing.pdf')
