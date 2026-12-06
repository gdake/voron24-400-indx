"""Review drawing for the bed blower units, rev B (FL shown + four-corner map). Usage: python bb_drawing.py OUTDIR"""
import sys, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrow
OUTD = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.argv = [sys.argv[0], OUTD]
exec(open('bed_blowers.py').read().split("if __name__")[0])

def R(ax, x0, y0, x1, y1, **kw): ax.add_patch(Rectangle((min(x0, x1), min(y0, y1)), abs(x1 - x0), abs(y1 - y0), **kw))
TRAY_C, HOOD_C, FAN_C = '#a9c0de', '#d8c69a', '#555555'

fig = plt.figure(figsize=(17, 13))
# ---------- 1. plan of the FL unit
ax = fig.add_axes([0.02, 0.37, 0.47, 0.60]); ax.set_aspect('equal')
R(ax, -153, -75, -133, 75, fc='#cccccc', ec='k', lw=0.6); ax.text(-143, 64, 'left\nframe\nrail', ha='center', fontsize=7)
R(ax, -133, -13.25, -35, 6.75, fc='#cccccc', ec='k', lw=0.6); ax.text(-50, -4, 'front bed\nsupport', fontsize=7, ha='center')
R(ax, -82.2, -39.8, -35, 75, fc='#f4c7c7', ec='tab:red', lw=1, alpha=0.6); ax.text(-58, 62, 'BED\n(plate edge\nX -82.2)', fontsize=8, ha='center', color='tab:red')
R(ax, XT0, Y0, XT1, Y1, fc=TRAY_C, ec='k', lw=1.0)                                    # tray
R(ax, XP0, YK0, XP1, YW, fc='#e8eef7', ec='k', lw=0.6)                                 # pocket floor
R(ax, NOTCH_X[0], Y0, NOTCH_X[1], YK0, fc='w', ec='k', lw=0.6)                         # lead notch
fan = [(XFL + 0.6, YF0), (XFR, YF0), (XFR, YW + NOZ_PROT), (XFL + NOZ_X[0], YW + NOZ_PROT), (XFL + NOZ_X[0], YW), (XFL + 0.6, YW)]
ax.add_patch(Polygon(fan, closed=True, fc=FAN_C, ec='k', alpha=0.35, lw=0.8))
ax.add_patch(Circle((XFL + 23.7, YW - 23.9), 15, fill=False, ec='k', ls=':', lw=0.8))
ax.text(XFL + 23.7, YW - 23.9, 'blower\ninlet UP\n51.34 x 51.4 x 15.15', ha='center', va='center', fontsize=7.5)
R(ax, XFL + NOZ_X[0], YW - 3, XFR, YW + NOZ_PROT, fc='#333', ec='k', alpha=0.6); ax.text(XFL + 41.8, YW - 2.2, 'nozzle', ha='center', fontsize=5.5, color='w')
for (x, y, d, fl) in PINS:
    ax.add_patch(Circle((x, y - PIN_BIAS), 2.3, fc='w', ec='k', lw=0.6)); ax.add_patch(Circle((x, y), d / 2, fc='tab:blue', ec='k', lw=0.5))
ax.annotate(f'pin D{PIN_D[0]}\nin ear hole', xy=(PINS[0][0], PINS[0][1]), xytext=(-157, 16), fontsize=6.5, color='tab:blue', arrowprops=dict(arrowstyle='->', color='tab:blue', lw=0.7))
ax.text(PINS[1][0] - 3, PINS[1][1] - 5.5, f'pin D{PIN_D[1]}', fontsize=6.5, color='tab:blue', ha='right')
cy = YW - CABLE_D
ax.plot([XFL + 0.6, XP0 + 1.2, XP0 + 1.2, (NOTCH_X[0] + NOTCH_X[1]) / 2, -100], [cy, cy, YK0 - 0.3, Y0 - 2.5, -51], color='tab:purple', lw=1.8)
ax.text(XP0 - 1, cy + 4, 'lead exits\nleft side', fontsize=6.5, color='tab:purple', ha='right')
ax.text(-128, -55.5, 'lead: lane, back notch, then tape it\nalong the deck to the D6 hole', fontsize=6.5, color='tab:purple')
ax.add_patch(Circle((-100, -51), 3, fc='w', ec='k')); ax.text(-95.5, -52, 'D6 deck hole', fontsize=6.5)
for (x, y) in SUPPORT_SCREWS: ax.add_patch(Circle((x, y), 3.2, fc='w', ec='k', ls='--')); ax.plot(x, y, 'k+')
ax.annotate('2x M3x8 FHCS + T-nuts into the\nsupport top slot (under the blower)', xy=(SUPPORT_SCREWS[1][0] + 3, -3.25), xytext=(-80, -22), fontsize=6.3, arrowprops=dict(arrowstyle='->', lw=0.7))
xa = XT0 + LANE
R(ax, xa, YW - LIP, XT1, Y1, fill=False, ec='#8a6d2f', lw=1.6, ls='--')
R(ax, xa, YW - LIP, XT1, YW, fc=HOOD_C, ec='none', alpha=0.6); ax.text(xa + 2, YW - 2.6, 'roof lip', fontsize=6, color='#5a4410')
ax.text((xa + XT1) / 2, 30, 'HOOD (plenum), roof at Z -19.3', ha='center', fontsize=7.5, color='#5a4410')
R(ax, OPEN_X[0], YW - 0.6, OPEN_X[1], YPI0 + 0.6, fc='tab:green', ec='none'); ax.text((OPEN_X[0] + OPEN_X[1]) / 2, YPI0 + 2, 'nozzle socket', color='tab:green', ha='center', fontsize=6.5)
for (x, y) in POSTS: ax.add_patch(Circle((x, y), POST_D / 2, fc=TRAY_C, ec='k')); ax.add_patch(Circle((x, y), 1.7, fc='w', ec='k'))
ax.text(XM, POSTS[0][1] - 7.5, 'posts: M3x10 FHCS from the top', fontsize=6.5, ha='center')
R(ax, XT1 - 0.4, SLOT_Y[0], XT1 + 0.4, SLOT_Y[1], fc='tab:orange', ec='none')
for yy in (18, 30.75, 43): ax.add_patch(FancyArrow(XT1 + 1, yy, 14, 0, width=0.8, head_width=3, color='tab:orange'))
ax.text(XT1 + 2, 49, 'jet slot 40 x 4.5\nat deck level', fontsize=7, color='tab:orange')
ax.annotate('', xy=(XT1, -63), xytext=(XB, -63), arrowprops=dict(arrowstyle='<->')); ax.text(XT1 - 1, -69, '2.0 to bed', fontsize=7)
ax.annotate('', xy=(XT0, -63), xytext=(XT1, -63), arrowprops=dict(arrowstyle='<->')); ax.text(XM, -61.5, f'{XT1 - XT0:.1f}', fontsize=7, ha='center')
ax.set_xlim(-158, -33); ax.set_ylim(-72, 76)
ax.set_title('1. FL unit from above (model X/Y, mm). Blower nozzle on the bed side, lead on the outer side.', fontsize=9.5)
# ---------- 2. section through the jet slot (X-Z at Y 30)
ax = fig.add_axes([0.52, 0.73, 0.46, 0.24]); ax.set_aspect('equal')
R(ax, -153, -58.1, -133, -38.1, fc='#cccccc', ec='k', lw=0.6)
R(ax, -132.5, -42.4, -40, -38.1, fc='#cfe8c8', ec='k', lw=0.5); ax.text(-60, -46.5, 'middle deck piece 4.3 (foil on top)', fontsize=7, ha='center')
R(ax, XT0, Z0, XT1, ZT, fc=TRAY_C, ec='k', lw=0.8)
R(ax, xa, ZR0, XT1, ZR1, fc=HOOD_C, ec='k', lw=0.8); R(ax, xa, ZT, xa + T_WALL, ZR0, fc=HOOD_C, ec='k', lw=0.8)
R(ax, XP1, ZT + SLOT_H, XT1, ZR0, fc=HOOD_C, ec='k', lw=0.8)
for (x, y) in POSTS:
    R(ax, x - POST_D / 2, ZT, x + POST_D / 2, ZB0 - POST_GAP, fc='none', ec='k', ls=':', lw=0.7)
ax.add_patch(FancyArrow(XP1 - 8, ZT + 2.2, 30, 0, width=1.2, head_width=3.2, color='tab:orange'))
R(ax, -82.2, -29.3, -40, -12.4, fc='#f4c7c7', ec='tab:red', lw=0.8); R(ax, -78.6, -30.6, -40, -29.3, fc='#a33', ec='none')
ax.text(-60, -21, 'bed plate', fontsize=7, ha='center', color='tab:red'); ax.text(-41, -56, 'heater underside -30.6 (worst case; model -28.8): 7.5 to 9.3 mm above the deck', fontsize=6.5, ha='right')
ax.text(xa + 2, ZR1 + 0.6, f'unit top {ZR1:.1f}', fontsize=6.5); ax.text(XP1 - 30, ZT + 5.2, 'slot -36.1..-31.6', fontsize=6.5, color='tab:orange')
ax.text(-128, -28, 'posts (dotted) behind', fontsize=6, color='#444')
ax.set_xlim(-156, -38); ax.set_ylim(-60, -14); ax.set_title('2. Section through the jet slot, FL (looking from the front, Y 30)', fontsize=9.5)
# ---------- 3. section along Y (Y-Z at X -96, through the nozzle)
ax = fig.add_axes([0.52, 0.44, 0.46, 0.26]); ax.set_aspect('equal')
R(ax, -13.25, -58.1, 6.75, -38.1, fc='#cccccc', ec='k', lw=0.6); ax.text(-3.25, -52, 'support', fontsize=6.5, ha='center')
R(ax, -60, -42.4, -13.75, -38.1, fc='#dce9f7', ec='k', lw=0.5); R(ax, 7.25, -42.4, 70, -38.1, fc='#cfe8c8', ec='k', lw=0.5)
R(ax, Y0, Z0, Y1, ZT, fc=TRAY_C, ec='k', lw=0.8); R(ax, Y0, ZT, YK0, ZT + RIM_H, fc=TRAY_C, ec='k', lw=0.8)
R(ax, YF0, ZT, YW, ZT + FAN_H, fc=FAN_C, ec='k', alpha=0.55); ax.text((YF0 + YW) / 2, ZT + 7, 'blower (inlet on top)', fontsize=7, ha='center', color='w')
R(ax, YW - LIP, ZR0, Y1, ZR1, fc=HOOD_C, ec='k', lw=0.8); R(ax, YPI1, ZT, Y1, ZR0, fc=HOOD_C, ec='k', lw=0.8)
R(ax, YW, ZT, YW + NOZ_PROT, ZT + FAN_H, fc='#333', ec='k', alpha=0.6)
ax.add_patch(FancyArrow(YW - 6, ZT + 7.5, 16, 0, width=1.5, head_width=4, color='tab:orange'))
ax.plot([-3.25, -3.25], [Z0 - 6, ZT], 'k-', lw=1.5); ax.text(-2, -45.5, 'M3x8 FHCS\n+ T-nut', fontsize=6)
ax.text(YW - LIP - 1, ZR1 + 0.8, 'lip holds the outlet end down (0.15 clear)', fontsize=6.5)
ax.text(YW + 3, ZT + 11.5, 'nozzle into a full-height\nsocket; body face stops\non the back wall', fontsize=6.5)
ax.set_xlim(-60, 70); ax.set_ylim(-60, -14); ax.set_title('3. Section along the strip, FL (looking from the bed, X -96)', fontsize=9.5)
ax.set_xlabel('model Y')
# ---------- 4. four-corner map
ax = fig.add_axes([0.70, 0.03, 0.28, 0.38]); ax.set_aspect('equal')
R(ax, -133, -93, 387, 427, fill=False, ec='k', lw=0.8); R(ax, -82.2, -39.8, 325, 367.4, fc='#f4c7c7', ec='tab:red', alpha=0.5)
R(ax, -133, -13.25, 387, 6.75, fc='#cccccc', ec='none'); R(ax, -133, 325, 387, 345, fc='#cccccc', ec='none')
ax.text(121.4, 160, 'BED', ha='center', color='tab:red', fontsize=9)
for pos, f in PLACE.items():
    tb = bbox(f(box(XT0, Y0, Z0, XT1, Y1, ZT)))
    R(ax, tb[0], tb[1], tb[3], tb[4], fc=TRAY_C, ec='k', lw=0.6)
    p = bbox(f(box(XFL, YF0, ZT, XFR, YW, ZT + 1))); R(ax, p[0], p[1], p[3], p[4], fc=FAN_C, alpha=0.4, ec='none')
    nz = bbox(f(box(XFL + NOZ_X[0], YW - 3, ZT, XFR, YW, ZT + 1))); R(ax, nz[0], nz[1], nz[3], nz[4], fc='#222', ec='none')
    sl = bbox(f(box(XT1 - 1, SLOT_Y[0], ZT, XT1, SLOT_Y[1], ZT + 1) if HOOD_AT[pos] > 0 else box(XT0, SLOT_Y[0], ZT, XT0 + 1, SLOT_Y[1], ZT + 1)))
    R(ax, sl[0] - 1.5, sl[1], sl[3] + 1.5, sl[4], fc='tab:orange', ec='none')
    lab = 'hood FL_RR' if HOOD_AT[pos] > 0 else 'hood FR_RL'
    cx = (tb[0] + tb[3]) / 2; ax.text(cx, tb[4] + 6 if tb[1] < 100 else tb[1] - 28, f'{pos}\n{lab}', ha='center', fontsize=7)
for (u, v) in ((-100, -51), (342.8, -51), (-100, 382.75), (342.8, 382.75)): ax.add_patch(Circle((u, v), 6, fc='w', ec='k'))
ax.set_xlim(-140, 395); ax.set_ylim(-100, 435)
ax.set_title('4. All four units from above (orange = jet slot,\nblack = blower nozzle, circles = D6 lead holes)', fontsize=9)
ax.set_xticks([]); ax.set_yticks([])
# ---------- 5. text
ax = fig.add_axes([0.02, 0.02, 0.66, 0.33]); ax.axis('off')
txt = ("REV B (12-05): fitted to the builder's Usongshine 24V brushless 5015s (right-handed, so all four are the same; set R).\n\n"
       "PRINT (ABS/ASA, 4 walls):  BB_revB_tray_x4.stl        x4, flat side down (pins and posts up), ~14 g\n"
       "                           BB_revB_hood_FL_RR_x2.stl  x2, roof down, no supports, ~9 g  (front-left, rear-right)\n"
       "                           BB_revB_hood_FR_RL_x2.stl  x2, roof down, no supports, ~9 g  (front-right, rear-left)\n"
       "HARDWARE per unit: 2x M3x8 flat head + 2x M3 T-nuts (tray to the support top slot),\n"
       "                   2x M3x10 flat head from the top through the hood roof into the tray posts (self-tapping). No RTV.\n\n"
       "ASSEMBLY: 1. Screw the tray to the end of the support (screws sit under the blower, flush).\n"
       "          2. Drop the blower on, inlet up, ear holes over the two pins.\n"
       "             Lead goes down the lane on the blower's left side and out of the back notch.\n"
       "          3. Hood on: the nozzle goes into the socket in its back wall, the lip over the outlet end. Screw down snug only.\n"
       "          4. Lead along the deck to its D6 hole (tape it down), then as before. Label both ends.\n"
       "          The hood comes off from the top, so a blower can be swapped without touching the deck.\n\n"
       "CHECK: if a pin binds in an ear hole, sand it; the pins only locate. If a blower ever buzzes, a dab of RTV under its back ear.\n"
       "FIT (model): FR outer edge X 384.3 is 2.5 from the right XY joint screw heads at the gantry's hard bottom\n"
       "             (rev A 4.6); unit top -19.3. Re-check in Fusion once it is free.")
ax.text(0, 1, txt, va='top', family='monospace', fontsize=8.4)
fig.savefig(f'{OUTD}/bed_blowers_revB_drawing.png', dpi=100); fig.savefig(f'{OUTD}/bed_blowers_revB_drawing.pdf')
