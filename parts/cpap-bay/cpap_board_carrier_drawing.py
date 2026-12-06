import sys, math, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrow, Arc
OUTD = sys.argv[1]; sys.argv = [sys.argv[0], OUTD]
exec(open('cpap_board_carrier.py').read().split("if __name__")[0])
def R(ax, x0, y0, x1, y1, **kw): ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0), **kw))
CX_, CY_ = 31.6, 384.0
fig = plt.figure(figsize=(16, 11))
ax = fig.add_axes([0.03, 0.30, 0.50, 0.66]); ax.set_aspect('equal')
R(ax, -75, 325, 90, 345, fc='#cccccc', ec='k', lw=0.6); ax.text(60, 333, 'rear bed support', fontsize=7)
R(ax, -75, 427, 90, 447, fc='#cccccc', ec='k', lw=0.6); ax.text(60, 436, 'rear frame', fontsize=7)
R(ax, -75, 300, -40, 318, fc='#eee', ec='k', lw=0.5, ls='--'); ax.text(-74, 306, 'LV channel end (Y 318)', fontsize=6.5)
ax.add_patch(Circle((CX_, CY_), 35, fc='#bbb', ec='k', alpha=0.6)); ax.add_patch(Circle((CX_, CY_), 40, fill=False, ec='k', ls=':'))
ax.text(CX_, CY_, 'CPAP blower\n(cradle ring dotted)', ha='center', fontsize=7)
R(ax, X0, Y0, X1, Y1, fc='#a9c0de', ec='k', lw=1.0)
for b, c, lab in ((ADP, '#333333', 'ADAPTER (black)\nlevers down'), (DRV, '#1f4e8c', 'DRIVER (blue)\nparts down')):
    (cx, cy), (w, l) = b['c'], b['size']
    R(ax, cx - w / 2, cy - l / 2, cx + w / 2, cy + l / 2, fc=c, ec='k', alpha=0.35)
    ax.text(cx, cy, lab, ha='center', va='center', fontsize=7)
    for (x, y) in holes(b): ax.add_patch(Circle((x, y), b['so_r'], fc='w', ec='k', lw=0.6))
dy0 = DRV['c'][1] - DRV['size'][1] / 2
R(ax, XC - 12, dy0 - 7.4, XC + 12, dy0, fc='w', ec='k', lw=0.6); ax.text(XC + 13, dy0 - 5, '8-pin (blower)\nfaces FRONT', fontsize=6.5)
for (x, y) in SUP_SCREWS: ax.add_patch(Circle((x, y), 3.2, fc='w', ec='k', ls='--')); ax.plot(x, y, 'k+')
ax.annotate('2x M3x8 FHCS + T-nuts\n(support bottom slot,\nunder the adapter)', xy=(SUP_SCREWS[0][0], 335), xytext=(-76, 352), fontsize=6, arrowprops=dict(arrowstyle='->', lw=0.7))
# blower lead route (from the cradle's lip gap on the +X side, round the front, to the 8-pin)
th = [math.radians(a) for a in range(0, -181, -10)]
px = [CX_ + 41 * math.cos(t) for t in th]; py = [CY_ + 41 * math.sin(t) for t in th]
px += [XC + 8]; py += [dy0 - 9]
ax.plot(px, py, color='tab:purple', lw=2); ax.text(70, 350, 'blower lead (195):\nout of the lip gap,\nround the front,\n~175 used', fontsize=6.5, color='tab:purple')
ax.annotate('', xy=(X1, 300), xytext=(-8.4, 300), arrowprops=dict(arrowstyle='<->')); ax.text(-12, 293, '3.0 to ring', fontsize=6.5)
ax.set_xlim(-78, 95); ax.set_ylim(288, 452); ax.set_xlabel('model X'); ax.set_ylabel('model Y')
ax.set_title('1. From above (model coords). Carrier hangs under the rear support; boards hang under the carrier.', fontsize=9.5)
# section
ax = fig.add_axes([0.57, 0.55, 0.41, 0.40]); ax.set_aspect('equal')
R(ax, 325, -58.1, 345, -38.1, fc='#cccccc', ec='k', lw=0.6); ax.text(335, -48, 'rear\nsupport', ha='center', fontsize=6.5)
R(ax, 427, -58.1, 447, -38.1, fc='#cccccc', ec='k', lw=0.6); ax.text(437, -48, 'rear\nframe', ha='center', fontsize=6.5)
R(ax, 345.5, -42.4, 426.5, -38.1, fc='#cfe8c8', ec='k', lw=0.5); ax.text(386, -41.5, 'rear deck piece', fontsize=6, ha='center')
R(ax, 300, -42.4, 324.5, -38.1, fc='#cfe8c8', ec='k', lw=0.5)
R(ax, Y0, ZP0, Y1, ZP1, fc='#a9c0de', ec='k')
for b, c in ((ADP, '#333333'), (DRV, '#1f4e8c')):
    cy, l = b['c'][1], b['size'][1]
    for (x, y) in holes(b)[:2]: R(ax, y - b['so_r'], ZB, y + b['so_r'], ZP0, fc='#a9c0de', ec='k', lw=0.5)
    R(ax, cy - l / 2, ZB - b['pcb'], cy + l / 2, ZB, fc=c, ec='k', alpha=0.8)
    R(ax, cy - l / 2 + 2, ZB - b['pcb'] - b['comp'], cy + l / 2 - 2, ZB - b['pcb'], fc=c, ec='none', alpha=0.25)
ax.text(ADP['c'][1], ZB - 10, 'levers\n16.25', ha='center', fontsize=6.5); ax.text(DRV['c'][1], ZB - 7, 'cap 9.7', ha='center', fontsize=6.5)
ax.text(Y0, ZP1 + 0.5, 'plate top -58.1', fontsize=6); ax.text(Y0, -86.5, 'lowest point about -84 (adapter levers)', fontsize=6.5)
ax.plot([335, 335], [ZP0 - 0.5, -52], 'k-', lw=1.5)
ax.set_xlim(298, 450); ax.set_ylim(-90, -36); ax.set_xlabel('model Y'); ax.set_title('2. Section, looking from the left (X -31)', fontsize=9.5)
ax = fig.add_axes([0.03, 0.02, 0.94, 0.24]); ax.axis('off')
txt = ("CPAP BOARD CARRIER (12-05). Print 1x cpap_board_carrier.stl, ABS/ASA, 4 walls, standoffs up as exported, about 14 g.\n"
       "HARDWARE: 2x M3x8 flat head + 2x M3 T-nuts (carrier up into the rear bed support's bottom slot, heads flush under the adapter),\n"
       "          4x M3x6 (adapter, self-tapping into the standoffs), 4x M2x6 (driver, self-tapping). Zip ties through the edge slots.\n"
       "ORDER:    1. Carrier to the support (arrow on the underside points to the front of the printer).  2. Adapter at the front, driver at the back,\n"
       "             both component side DOWN. Turn the driver so its 8-pin (blower) end faces FORWARD, toward the adapter. The adapter can turn to suit its leads.\n"
       "          3. Blower lead out of the cradle's lip gap, round the front of the blower, into the 8-pin (about 175 of its 195 mm).\n"
       "          4. Driver to adapter with the kit's two short leads; 24V and FAN0 leads (about 2 m) arrive from the front along the LV channel. Label both ends.\n"
       "FIT: offline only, in the space the bay layout kept for the boards (X -51.4..-11.4, Y 320..424). Lowest point about -84, 6.6 below the old board block.\n"
       "     Fusion check of the space below -77 and the blower lead route once Fusion is free.")
ax.text(0, 1, txt, va='top', family='monospace', fontsize=8.4)
fig.savefig(f'{OUTD}/cpap_board_carrier_drawing.png', dpi=100)
