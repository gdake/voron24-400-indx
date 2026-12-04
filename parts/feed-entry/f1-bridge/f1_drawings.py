"""Drawings for F1 (see f1_bridge.py): photo overlay, 1:1 paper template (Letter PDF), review drawing, base DXF.
Usage: python f1_drawings.py OUTDIR PHOTO_ZOOM_JPG
PHOTO_ZOOM_JPG = the builder's 12-03 top photo crop (xyj0_zoom.jpg); beam frame -> pixel: x = 510 + (X'-6.3)*20.5, y = 233 - Y'*20.5.
"""
import sys, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon
from matplotlib.backends.backend_pdf import PdfPages
import ezdxf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, __file__.rsplit('/', 1)[0] if '/' in __file__ else '.')
import f1_bridge as F

OUT = sys.argv[1]; PHOTO = sys.argv[2] if len(sys.argv) > 2 else None
O = (F.BASE[0][0], F.BASE[0][1])          # drawing datum = base lower-left corner (X' -17, Y' -36)

def rounded_outline(pts, n=10):
    """Polyline of the base outline with the same corner radii as the model."""
    out = []; m = len(pts)
    for i in range(m):
        p0, p1, p2 = pts[i-1], pts[i], pts[(i+1) % m]
        r = F.R_CONCAVE if F.is_concave(p0, p1, p2) else F.R_CONVEX
        u1 = ((p0[0]-p1[0]), (p0[1]-p1[1])); l1 = math.hypot(*u1); u1 = (u1[0]/l1, u1[1]/l1)
        u2 = ((p2[0]-p1[0]), (p2[1]-p1[1])); l2 = math.hypot(*u2); u2 = (u2[0]/l2, u2[1]/l2)
        c = (p1[0] + (u1[0]+u2[0])*r, p1[1] + (u1[1]+u2[1])*r)    # 90 deg corners only
        a0 = math.atan2(p1[1] + u1[1]*r - c[1], p1[0] + u1[0]*r - c[0])
        a1 = math.atan2(p1[1] + u2[1]*r - c[1], p1[0] + u2[0]*r - c[0])
        da = (a1 - a0 + math.pi) % (2*math.pi) - math.pi
        for k in range(n + 1):
            a = a0 + da*k/n; out.append((c[0] + r*math.cos(a), c[1] + r*math.sin(a)))
    return out

from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_WIRE, TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.BRepTools import BRepTools, BRepTools_WireExplorer
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GeomAbs import GeomAbs_Line, GeomAbs_Circle
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib

def base_bottom_loops():
    """Ordered loops of the real base bottom face (after all cuts): outer first, then holes.
    Each loop = list of edges (kind, data, pts) for DXF and plotting."""
    solid = F.base(); ex = TopExp_Explorer(solid, TopAbs_FACE)
    while ex.More():
        f = TopoDS.Face_s(ex.Current()); b = Bnd_Box(); BRepBndLib.Add_s(f, b); bb = b.Get()
        if abs(bb[2] - F.ZB0) < 1e-4 and abs(bb[5] - F.ZB0) < 1e-4: break
        ex.Next()
    outer = BRepTools.OuterWire_s(f); loops = []
    wex = TopExp_Explorer(f, TopAbs_WIRE)
    wires = []
    while wex.More():
        w = TopoDS.Wire_s(wex.Current()); wires.append((not w.IsSame(outer), w)); wex.Next()
    wires.sort(key=lambda t: t[0])
    for _, w in wires:
        loop = []; we = BRepTools_WireExplorer(w)
        while we.More():
            e = we.Current(); c = BRepAdaptor_Curve(e); u0, u1 = c.FirstParameter(), c.LastParameter()
            n = 2 if c.GetType() == GeomAbs_Line else 24
            pts = [c.Value(u0 + (u1 - u0)*k/n) for k in range(n + 1)]; pts = [(p.X(), p.Y()) for p in pts]
            if e.Orientation() == TopAbs_REVERSED: pts = pts[::-1]
            if c.GetType() == GeomAbs_Circle:
                ci = c.Circle(); ctr = ci.Location(); cx, cy = ctr.X(), ctr.Y()
                full = abs(u1 - u0 - 2*math.pi) < 1e-6
                ang = lambda q: math.degrees(math.atan2(q[1] - cy, q[0] - cx)) % 360
                a0, am, a1 = ang(pts[0]), ang(pts[len(pts)//2]), ang(pts[-1])
                if (am - a0) % 360 > (a1 - a0) % 360: a0, a1 = a1, a0     # make it CCW (DXF arcs are CCW)
                loop.append(('circle' if full else 'arc', ((cx, cy), ci.Radius(), a0, a1), pts))
            else:
                loop.append(('line', None, pts))
            we.Next()
        loops.append(loop)
    return loops

LOOPS = base_bottom_loops()
def loop_pts(loop):
    out = []
    for (_, _, pts) in loop: out += pts if not out else pts[1:]
    return out
BASE_OUT = loop_pts(LOOPS[0])
HOLES = ([('M5 csk', x, y, 2.75, 'countersunk 90 deg to D10.2, for M5x12 flat head') for (x, y) in (F.A, F.B)] +
         [('clear', x, y, F.HEAD_CLR, 'D8 clearance over joint M3 head') for (x, y) in F.HEADS] +
         [('M3 tap', x, y, 1.25, 'M3x0.5 tapped through (drill D2.5)') for (x, y) in F.TAPS])
FOOT = (F.FOOT_X0, F.TY0, F.WEB_IN, F.TY1)
from matplotlib.path import Path as _P
_ALL = list(HOLES)
_BP = _P(BASE_OUT)
HOLES = [h for h in _ALL if not (h[0] == 'clear' and h[1] > 5)]   # (6.8,-15.7) is off the base, under the tower bend

# ---------------------------------------------------------------- DXF of the base (flat, mm, origin = base corner)
def dxf():
    d = ezdxf.new('R2010', setup=True); d.units = ezdxf.units.MM; msp = d.modelspace()
    for loop in LOOPS:
        for (kind, data, pts) in loop:
            if kind == 'line':
                msp.add_line((pts[0][0] - O[0], pts[0][1] - O[1]), (pts[-1][0] - O[0], pts[-1][1] - O[1]))
            else:
                (cx, cy), r, a0, a1 = data
                if kind == 'circle': msp.add_circle((cx - O[0], cy - O[1]), r)
                else: msp.add_arc((cx - O[0], cy - O[1]), r, a0, a1)
    d.saveas(f'{OUT}/F1a_base_plate.dxf')

# ---------------------------------------------------------------- photo overlay
def overlay():
    im = Image.open(PHOTO).convert('RGB'); dr = ImageDraw.Draw(im, 'RGBA')
    P = lambda X, Y: (510 + (X - 6.3)*20.5, 233 - Y*20.5)
    dr.polygon([P(*p) for p in BASE_OUT], outline=(40, 140, 255, 255), fill=(40, 140, 255, 40), width=5)
    fx0, fy0, fx1, fy1 = FOOT
    dr.rectangle([P(fx0, fy1), P(fx1, fy0)], outline=(255, 150, 0, 255), width=4)
    dr.rectangle([P(F.WEB_OUT, fy1), P(F.WEB_IN, fy0)], fill=(255, 150, 0, 120))
    for (kind, x, y, r, note) in HOLES:
        cx, cy = P(x, y); rr = (F.CSK_M5/2 if kind == 'M5 csk' else r)*20.5
        col = {'M5 csk': (255, 40, 40, 255), 'clear': (40, 220, 90, 255), 'M3 tap': (255, 230, 0, 255)}[kind]
        dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=col, width=4)
    try: fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    except Exception: fnt = ImageFont.load_default()
    lines = ['Blue = F1a base plate.  Orange = F1b tower foot (filled strip = tower wall)',
             'Red = screws A/B, swapped to M5x12 flat heads.  Yellow = M3 tapped holes for the tower',
             'Green = clearance over the joint\'s M3 heads (the bottom one is a notch in the plate edge)']
    W, H = im.size; pad = 8; lh = 32
    dr.rectangle([0, H - len(lines)*lh - 2*pad, W, H], fill=(0, 0, 0, 170))
    for i, s_ in enumerate(lines): dr.text((pad + 4, H - len(lines)*lh - pad + i*lh), s_, fill=(255, 255, 255), font=fnt)
    im.save(f'{OUT}/F1_on_joint_photo.jpg', quality=90)

# ---------------------------------------------------------------- 1:1 template (Letter)
def template():
    W_IN, H_IN = 8.5, 11.0
    fig = plt.figure(figsize=(W_IN, H_IN))
    # axes box in mm placed 1:1: 120 x 100 mm window
    wmm, hmm = 120.0, 100.0; x0in, y0in = 1.0, 4.6
    ax = fig.add_axes([x0in/W_IN, y0in/H_IN, wmm/25.4/W_IN, hmm/25.4/H_IN])
    xs0, ys0 = -45.0, -60.0
    ax.set_xlim(xs0, xs0 + wmm); ax.set_ylim(ys0, ys0 + hmm); ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Polygon(BASE_OUT, closed=True, fill=False, lw=1.2, ec='k'))
    fx0, fy0, fx1, fy1 = FOOT
    ax.add_patch(Rectangle((fx0, fy0), fx1 - fx0, fy1 - fy0, fill=False, ls='--', lw=0.8, ec='tab:orange'))
    ax.add_patch(Rectangle((F.WEB_OUT, fy0), F.T, fy1 - fy0, fill=True, alpha=0.25, fc='tab:orange', ec='none'))
    for (kind, x, y, r, note) in HOLES:
        if kind == 'M5 csk':
            ax.add_patch(Circle((x, y), F.CSK_M5/2, fill=False, lw=1.0, ec='r'))
            ax.plot([x - 7, x + 7], [y, y], 'r-', lw=0.4); ax.plot([x, x], [y - 7, y + 7], 'r-', lw=0.4)
            ax.text(x, y + 6.0, 'A' if x < 10 else 'B', ha='center', fontsize=9, color='r', weight='bold')
        elif kind == 'clear':
            if _BP.contains_point((x, y)): ax.add_patch(Circle((x, y), r, fill=False, lw=1.0, ec='g'))
            ax.plot([x - 1, x + 1], [y, y], 'g-', lw=0.4); ax.plot([x, x], [y - 1, y + 1], 'g-', lw=0.4)
        else:
            ax.add_patch(Circle((x, y), 1.25, fill=False, lw=0.8, ec='k'))
    # beam direction + labels
    ax.annotate('', xy=(70, 0), xytext=(34, 0), arrowprops=dict(arrowstyle='->', lw=0.8))
    ax.text(52, 2, 'along the X beam, toward\nthe middle of the gantry', fontsize=7, ha='center', va='bottom')
    ax.annotate('', xy=(-30, 14), xytext=(-30, -6), arrowprops=dict(arrowstyle='->', lw=0.8))
    ax.text(-31.5, 4, 'toward the\nback of the\nprinter', fontsize=7, ha='right', va='center')
    # scale check bars
    ax.plot([-40, 10], [-55, -55], 'k-', lw=1.5); ax.plot([-40, -40], [-56.5, -53.5], 'k-'); ax.plot([10, 10], [-56.5, -53.5], 'k-')
    ax.text(-15, -53.5, '50 mm: measure this before you cut', ha='center', fontsize=8)
    ax.plot([20, 20 + 50.8], [-55, -55], 'k-', lw=1.5); ax.plot([20, 20], [-56.5, -53.5], 'k-'); ax.plot([70.8, 70.8], [-56.5, -53.5], 'k-')
    ax.text(45.4, -53.5, '2 inches', ha='center', fontsize=8)
    t = fig.add_axes([0.07, 0.04, 0.86, 0.36]); t.axis('off')
    txt = ("F1 chain bridge: base plate check template, ACTUAL SIZE (left XY joint, seen from above)\n\n"
           "1. Print at 100% / \"Actual size\" (no \"fit to page\"). Check the 50 mm bar with your calipers.\n"
           "2. Cut along the solid black outline. Cut out the two red circles A and B (10.2 mm).\n"
           "3. Lay it on the LEFT XY joint with A and B over the two M5 button heads that hold the\n"
           "   joint to the X beam (A = the one nearer the outside of the printer).\n"
           "4. Check: each green circle should have one of the joint's small M3 screw heads fully inside it,\n"
           "   and the half-round notch in the bottom edge should sit around the M3 screw above the black\n"
           "   toothed idler. (The four small black circles are the tower's tapped holes; they can land anywhere.)\n"
           "5. The orange dashed box is where the tower's foot sits; the shaded strip is the tower wall.\n\n"
           "If anything is more than about 1 mm off, send a photo with the template in place.")
    t.text(0, 1, txt, va='top', fontsize=9, family='DejaVu Sans')
    fig.savefig(f'{OUT}/F1a_paper_template_ACTUAL_SIZE_letter.pdf')
    plt.close(fig)

# ---------------------------------------------------------------- review drawing
def dim(ax, p0, p1, off, txt=None, fs=7, axis='x'):
    (x0, y0), (x1, y1) = p0, p1
    if axis == 'x':
        y = off; ax.annotate('', xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle='<->', lw=0.6))
        ax.plot([x0, x0], [y0, y], 'k-', lw=0.3); ax.plot([x1, x1], [y1, y], 'k-', lw=0.3)
        ax.text((x0 + x1)/2, y + 0.8, txt or f'{abs(x1 - x0):.1f}', ha='center', va='bottom', fontsize=fs)
    else:
        x = off; ax.annotate('', xy=(x, y0), xytext=(x, y1), arrowprops=dict(arrowstyle='<->', lw=0.6))
        ax.plot([x0, x], [y0, y0], 'k-', lw=0.3); ax.plot([x1, x], [y1, y1], 'k-', lw=0.3)
        ax.text(x - 0.8, (y0 + y1)/2, txt or f'{abs(y1 - y0):.1f}', ha='right', va='center', fontsize=fs, rotation=90)

def drawing():
    fig = plt.figure(figsize=(16.5, 11.7))
    # --- base plan (relative to base corner)
    ax = fig.add_axes([0.03, 0.42, 0.45, 0.55]); ax.set_aspect('equal'); ax.axis('off')
    R = lambda p: (p[0] - O[0], p[1] - O[1])
    ax.add_patch(Polygon([R(p) for p in BASE_OUT], closed=True, fc='#dfe8f3', ec='k', lw=1.2))
    for loop in LOOPS[1:]:
        ax.add_patch(Polygon([R(p) for p in loop_pts(loop)], closed=True, fc='w', ec='k', lw=0.8))
    for (kind, x, y, r, note) in HOLES:
        if kind == 'M5 csk': ax.add_patch(Circle(R((x, y)), F.CSK_M5/2, fill=False, ec='k', lw=0.6, ls='--'))
    ax.set_xlim(-14, 56); ax.set_ylim(-12, 56)
    dim(ax, (0, 0), (45.0, 0), -5); dim(ax, (0, 0), (0, 44.7), -5, axis='y')
    dim(ax, (20, 0), (20, 28.4), 23.5, axis='y'); dim(ax, (20, 28.4), (45.0, 28.4), 25)
    ax.set_title('F1a base plate: 0.125 in (3.175 mm) 5052-H32, flat. Plan view, origin = lower-left corner', fontsize=10)
    rows = []
    for (kind, x, y, r, note) in HOLES:
        c = R((x, y)); rows.append(f'{kind:7s} X {c[0]:6.2f}  Y {c[1]:6.2f}  D{2*r if kind != "clear" else 8.0:4.1f}  {note}')
    ax.text(-13, -9, 'Holes (from lower-left corner):\n' + '\n'.join(rows) +
            f'\nCorners R{F.R_CONVEX:g} outside, R{F.R_CONCAVE:g} inside.', fontsize=7, family='monospace', va='top')
    # --- tower side profile (XZ)
    ax2 = fig.add_axes([0.52, 0.05, 0.22, 0.9]); ax2.set_aspect('equal'); ax2.axis('off')
    prof = []
    prof += [(F.FOOT_X0, F.ZB1), (F.BOT_C[0], F.ZB1)]
    prof += [(F.BOT_C[0] + F.RO*math.sin(a), F.BOT_C[1] - F.RO*math.cos(a)) for a in [i*math.pi/2/12 for i in range(13)]]
    prof += [(F.WEB_IN, F.TOP_C[1])]
    prof += [(F.TOP_C[0] - F.RI*math.cos(a), F.TOP_C[1] + F.RI*math.sin(a)) for a in [i*math.pi/2/12 for i in range(13)]]
    prof += [(F.FL_X1, F.Z_TOP - F.T), (F.FL_X1, F.Z_TOP)]
    prof += [(F.TOP_C[0] - F.RO*math.cos(a), F.TOP_C[1] + F.RO*math.sin(a)) for a in [i*math.pi/2/12 for i in range(12, -1, -1)]]
    prof += [(F.WEB_OUT, F.BOT_C[1])]
    prof += [(F.BOT_C[0] + F.RI*math.sin(a), F.BOT_C[1] - F.RI*math.cos(a)) for a in [i*math.pi/2/12 for i in range(12, -1, -1)]]
    prof += [(F.FOOT_X0, F.ZB1 + F.T)]
    ax2.add_patch(Polygon(prof, closed=True, fc='#f1e6cf', ec='k', lw=1.0))
    ax2.add_patch(Rectangle((-17, F.ZB0), 45.0, F.T, fc='#dfe8f3', ec='k', lw=0.6))
    ax2.text(6, 1.0, 'base plate', fontsize=7, ha='center', va='top')
    ax2.set_xlim(-30, 30); ax2.set_ylim(-5, 118)
    dim(ax2, (F.FOOT_X0, F.ZB1), (F.WEB_IN, F.ZB1), -3, f'{F.WEB_IN - F.FOOT_X0:.2f} foot (outside)')
    dim(ax2, (F.WEB_OUT, F.Z_TOP), (F.FL_X1, F.Z_TOP), 113, f'{F.FL_X1 - F.WEB_OUT:.2f} flange (outside)')
    dim(ax2, (F.FOOT_X0, F.ZB1), (F.FOOT_X0, F.Z_TOP), -22, f'{F.Z_TOP - F.ZB1:.2f} overall (foot bottom to flange top)', axis='y')
    ax2.text(F.WEB_IN + 1.5, 60, 'outboard face carries F2\ninboard face toward the head', fontsize=7, va='center')
    ax2.set_title('F1b tower: side view (looking from the front)\n0.125 in 5052-H32, two 90 deg bends, inside R ~3.2 (shop standard ok)', fontsize=9)
    # --- tower front view (YZ, looking at the outboard face, +Y' to the right)
    ax3 = fig.add_axes([0.75, 0.05, 0.24, 0.9]); ax3.set_aspect('equal'); ax3.axis('off')
    web = [(F.TY0, F.ZB1), (F.TY1, F.ZB1), (F.TY1, F.NOTCH[1]), (F.NOTCH[0], F.NOTCH[1]), (F.NOTCH[0], F.NOTCH[2]), (F.TY1, F.NOTCH[2]),
           (F.TY1, F.Z_TOP), (F.FL_Y0, F.Z_TOP), (F.FL_Y0, 100.0), (F.TY0, 100.0)]
    ax3.add_patch(Polygon(web, closed=True, fc='#f1e6cf', ec='k', lw=1.0))
    for (y, z) in F.F2_HOLES: ax3.add_patch(Circle((y, z), 1.7, fc='w', ec='k', lw=0.8))
    ax3.plot([F.TY0, F.TY1], [F.ZB1 + F.T, F.ZB1 + F.T], 'k--', lw=0.4)
    ax3.plot([F.FL_Y0, F.TY1], [F.Z_TOP - F.T, F.Z_TOP - F.T], 'k--', lw=0.4)
    ax3.set_xlim(-50, 15); ax3.set_ylim(-5, 118)
    dim(ax3, (F.TY0, F.ZB1), (F.TY1, F.ZB1), -2, f'{F.TY1 - F.TY0:.0f}')
    dim(ax3, (F.FL_Y0, F.Z_TOP), (F.TY1, F.Z_TOP), 113, f'{F.TY1 - F.FL_Y0:.0f} flange')
    dim(ax3, (F.TY0, F.ZB1), (F.TY0, 100.0), -40, f'{100.0 - F.ZB1:.2f} (relief: flange edge to here)', axis='y')
    rows = ['F2 holes D3.4, countersunk 90 deg to D6.3 on the INBOARD face (M3 flat heads):']
    rows += [f'   {F.TY1 - y:4.1f} from rear edge, {z - F.ZB1:5.2f} above foot bottom' for (y, z) in F.F2_HOLES]
    rows += [f'Rear-edge notch {F.TY1 - F.NOTCH[0]:.1f} deep, {F.NOTCH[1] - F.ZB1:.2f} to {F.NOTCH[2] - F.ZB1:.2f} above foot bottom (CPAP tube)']
    rows += ['Foot holes D3.4: same spots as the base M3 taps']
    rows += ['Flange holes D3.4, countersunk 90 deg to D6.3 on the UNDERSIDE:']
    rows += [f'   {x - F.WEB_OUT:5.2f} from wall outside, {F.TY1 - y:4.1f} from rear edge' for (x, y) in F.F3_HOLES]
    ax3.text(-52, -6, '\n'.join(rows), fontsize=5.8, va='top', family='monospace')
    ax3.set_title('F1b tower: outboard face (front of printer on the left)', fontsize=9)
    fig.text(0.03, 0.03, 'Voron 2.4 400 INDX, route B chain bridge F1 (CAD hub 2026-12-03). Model files: F1a_base_plate.step, '
             'F1b_tower.step. Hardware: 2x M5x12 flat head (ISO 10642) for joint screws A/B, 4x M3x6 SHCS tower-to-base, '
             '4x M3x8 flat head web-to-F2 and 2x M3x8 flat head flange-to-F3, all into heat-set inserts in the printed parts.', fontsize=7)
    for ext in ('png', 'pdf'): fig.savefig(f'{OUT}/F1_drawing.{ext}', dpi=110)
    plt.close(fig)

if __name__ == '__main__':
    dxf(); template(); drawing()
    if PHOTO: overlay()
    print('ok')
