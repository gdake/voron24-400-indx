"""Free-loop buffer box for 9 PTFE tubes (4 mm OD), standing on the wire deck at the feed slot. CadQuery 2.x.
Local axes: x = along the rack (across the slots), y = front to back (y0 = front edge of the frame, deck depth d = y + 20),
z = up from the top of the wire deck.
Structure: 10 thin sheets (2 sides + 8 dividers, SHEET_T thick, cut by hand, SH_Y x SH_Z) held by printed combs at the
corners and edges, each comb clamped through all the sheets by one M3 bolt (drill the sheets through the comb).
Tube path: rises through the entry comb at y=ENTRY_Y (deck d276, over one 96.85 x 47 opening), loops inside its own
slot, and leaves through the top-back comb heading +y at z=EXIT_Z. Head at Z0: quarter turn R~95. Worst case
(far corner, Z0 vs head under the slot at max Z): ~490 mm more tube bulges forward into a loop."""
import cadquery as cq, sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
N = 9
SHEET_T, GROOVE = 2.0, 2.3          # 2 mm coroplast, or 1.5-2 mm polycarbonate/PETG
CHAN = 6.0                          # slot between sheets (4 mm tube + 2 mm)
PITCH = CHAN + SHEET_T              # 8
NS = N + 1
SPAN = NS * SHEET_T + N * CHAN      # 74
W = SPAN + 8.0                      # comb width across x (82)
SH_Y, SH_Z = 396.0, 510.0          # sized for ~490 mm tube travel (CAD hub 2026-11-29)
ENTRY_Y, EXIT_Z = 256.0, 488.0      # frame front at deck d 20, so the entry is at d 276
BB = 4.0                            # comb backbone

sheet_x = [-SPAN / 2 + SHEET_T / 2 + k * PITCH for k in range(NS)]
tube_x = [-SPAN / 2 + SHEET_T + CHAN / 2 + i * PITCH for i in range(N)]


def comb(lu, lv, back_u=None, back_v=None, bolt=None):
    """Block spanning x (W) by lu (along y) by lv (along z), origin at its min-y/min-z corner.
    back_u: 'lo'/'hi' -> backbone on the y-min / y-max face; back_v likewise for z. Slots cut everywhere else.
    bolt: (u, v) position of the M3 through-bolt."""
    blk = cq.Workplane("XY").box(W, lu, lv, centered=(True, False, False))
    u0, u1, v0, v1 = 0.0, lu, 0.0, lv
    if back_u == 'lo': u0 = BB
    if back_u == 'hi': u1 = lu - BB
    if back_v == 'lo': v0 = BB
    if back_v == 'hi': v1 = lv - BB
    for x in sheet_x:
        blk = blk.cut(cq.Workplane("XY").box(GROOVE, u1 - u0 + (0.02 if back_u != 'lo' else 0) + (0.02 if back_u != 'hi' else 0),
                                             v1 - v0 + 0.02, centered=(True, False, False))
                      .translate((x, u0 - (0.01 if back_u != 'lo' else 0), v0 - 0.01)))
    if bolt:
        blk = blk.cut(cq.Workplane("YZ", origin=(-W / 2 - 1, 0, 0)).center(*bolt).circle(1.65).extrude(W + 2))
    return blk


def foot(lu, before=25.0, after=25.0):
    """Foot plate no wider than the comb (W), so the dryboxes beside the buffer can slide past it.
    It extends `before`/`after` mm front/back of the comb instead; zip-tie slots in those extensions."""
    f = cq.Workplane("XY").box(W, lu + before + after, 3, centered=(True, False, False)).translate((0, -before, 0))
    for (u, ext) in ((-before / 2, before), (lu + after / 2, after)):
        if ext >= 15:
            for sx in (-1, 1):
                f = f.cut(cq.Workplane("XY").box(4, 9, 10, centered=(True, True, False)).translate((sx * 22, u, -1)))
    return f


def parts():
    P = {}
    # bottom-front corner with foot
    c = comb(40, 30, back_u='lo', back_v='lo', bolt=(22, 17)).union(foot(40, before=0, after=40))   # front: nothing past the deck edge
    P["comb_bottom_front"] = (c, (0, 0, 0))
    # bottom-back corner with foot
    c = comb(40, 30, back_u='hi', back_v='lo', bolt=(18, 17)).union(foot(40, before=40, after=0))
    P["comb_bottom_back"] = (c, (0, SH_Y + 2 * BB - 40, 0))
    # entry comb: under the sheets at ENTRY_Y, tube holes through the bottom backbone (6 mm), flared from below
    lu = 50.0
    c = comb(lu, 24, back_v='lo', bolt=(lu - 9, 15)).union(foot(lu))
    for x in tube_x:
        c = c.cut(cq.Workplane("XY").center(x, lu / 2).circle(2.3).extrude(30).translate((0, 0, -1)))
        c = c.cut(cq.Workplane("XY").workplane(offset=-0.01).center(x, lu / 2).circle(2.9).workplane(offset=2.5).circle(2.3).loft())
    P["comb_entry"] = (c, (0, ENTRY_Y - lu / 2, 0))   # ENTRY_Y from the frame front (deck d = y + 60)
    # top-front corner
    c = comb(40, 30, back_u='lo', back_v='hi', bolt=(22, 13))
    P["comb_top_front"] = (c, (0, 0, SH_Z + 2 * BB - 30))
    # top-back corner with the exit holes through the back backbone (thickened to 8 mm)
    lu, lv = 40.0, 50.0
    c = comb(lu, lv, back_u='hi', back_v='hi', bolt=(14, 36))
    c = c.union(cq.Workplane("XY").box(W, 4, lv, centered=(True, False, False)).translate((0, lu, 0)))   # backbone 8 mm: 4 more outside
    ez = EXIT_Z - (SH_Z + 2 * BB - lv)
    for x in tube_x:
        c = c.cut(cq.Workplane("XZ", origin=(0, lu + 5, 0)).center(x, ez).circle(2.3).extrude(12))      # XZ normal is -y
        c = c.cut(cq.Workplane("XZ", origin=(0, lu - 4 - 0.01, 0)).center(x, ez).circle(2.3).workplane(offset=-3).circle(3.0).loft())
    P["comb_top_back_exit"] = (c, (0, SH_Y + 2 * BB - lu, SH_Z + 2 * BB - lv))
    # mid-edge combs: front, back (at mid height) and top (mid depth)
    P["comb_mid_front"] = (comb(30, 40, back_u='lo', bolt=(18, 20)), (0, 0, SH_Z / 2 - 20))
    P["comb_mid_back"] = (comb(30, 40, back_u='hi', bolt=(12, 20)), (0, SH_Y + 2 * BB - 30, SH_Z / 2 - 20))
    P["comb_mid_top"] = (comb(40, 30, back_v='hi', bolt=(20, 13)), (0, 160, SH_Z + 2 * BB - 30))
    return P


def sheets():
    s = None
    for x in sheet_x:
        sh = cq.Workplane("XY").box(SHEET_T, SH_Y, SH_Z, centered=(True, False, False)).translate((x, BB, BB))
        s = sh if s is None else s.union(sh)
    return s


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    P = parts()
    asm = cq.Assembly()
    for name, (p, loc) in P.items():
        cq.exporters.export(p, os.path.join(OUT, "buffer_" + name + ".stl"))
        cq.exporters.export(p, os.path.join(OUT, "buffer_" + name + ".step"))
        bb = p.val().BoundingBox()
        print(name, p.val().isValid(), round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1), "vol", round(p.val().Volume()))
        asm.add(p, name=name, loc=cq.Location(loc))
    asm.add(sheets(), name="sheets_10x", color=cq.Color(0.8, 0.85, 0.9, 0.4))
    asm.save(os.path.join(OUT, "buffer_box_assembly.step"))
    print("span", SPAN, "comb width", W, "tube x", [round(x, 1) for x in tube_x])
