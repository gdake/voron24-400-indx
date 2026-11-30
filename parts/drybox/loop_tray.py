"""Rolling-loop tray for 9 PTFE tubes (4 mm OD) on the wire deck, v2 (two stacked ribbons). CadQuery 2.x.
X = along the tray (slot end at x=0, runs along the rack's long direction), Y = front-back, Z = up from the top of the wire deck.
Wire deck openings (the builder 2026-11-28): 96.85 mm clear along the rack x 47 mm clear front-back.
Tubes come up through ONE opening as two rows: row A (5 tubes) at x=0 and row B (4 tubes, staggered) at x=-6.
A concentric sleeve turns both +X: A with R50 to the lower layer (centre z50), B with R56 to the layer on top (z56).
The two ribbons roll around a U-bend at the far end (B inner R50, A outer R56) and come back as the fixed
upper runs (B z156, A z162), which fan into a 3x3 ECAS04 anchor block at the slot end. Jumpers to the boxes plug
into the -X face of the anchor."""
import cadquery as cq, sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
P, TUBE, CH = 6.2, 4.0, 5.0
RA, RB, XB = 50.0, 56.0, -6.0          # row A radius, row B radius, row B x position (same bend centre x=50)
ysA = [(i - 2) * P for i in range(5)]
ysB = [(i - 1.5) * P for i in range(4)]
IN_W = 4 * P + TUBE + 4.4              # ~33.2
WALL, LEN, HALF = 3.0, 400.0, 200.0
FLOOR_Z, TOP_Z = 47.0, 180.0           # lower layer tube bottoms at z48
OUT_W = IN_W + 2 * WALL
FOOT_W = 70.0                          # feet span 2 front-back wires (47 clear)
SL = 62.0                              # sleeve block length past x=0


def walls(x0, x1, end_wall=False):
    w = (cq.Workplane("XY").box(x1 - x0, OUT_W, TOP_Z, centered=(False, True, False)).translate((x0, 0, 0))
         .cut(cq.Workplane("XY").box(x1 - x0, IN_W, TOP_Z, centered=(False, True, False)).translate((x0, 0, 0))))
    w = w.union(cq.Workplane("XY").box(x1 - x0, IN_W, 3, centered=(False, True, False)).translate((x0, 0, FLOOR_Z - 3)))
    for xc in range(int(x0) + 35, int(x1) - 20, 45):
        w = w.cut(cq.Workplane("XZ").center(xc, FLOOR_Z / 2 + 1).rect(26, FLOOR_Z - 18).extrude(OUT_W, both=True))
    if end_wall:
        w = w.union(cq.Workplane("XY").box(WALL, OUT_W, TOP_Z, centered=(False, True, False)).translate((x1 - WALL, 0, 0)))
    return w


def foot(x0, x1):
    return cq.Workplane("XY").box(x1 - x0, FOOT_W, 3, centered=(False, True, False)).translate((x0, 0, 0))


def joint_flange(x, toward):
    f = None
    for s in (-1, 1):
        plate = (cq.Workplane("XY").box(4, 9, TOP_Z, centered=(False, True, False))
                 .translate((x if toward > 0 else x - 4, s * (OUT_W / 2 + 4.5), 0)))
        for z in (25, 95, 165):
            plate = plate.cut(cq.Workplane("YZ", origin=(x - 10, 0, 0)).center(s * (OUT_W / 2 + 4.5), z).circle(1.7).extrude(20))
        f = plate if f is None else f.union(plate)
    return f


def channel(x0, y, R):
    """vertical at x0 from below the deck, quarter turn about (x0+R, y, 0) to horizontal at z=R, straight to x=SL+1"""
    prof = cq.Workplane("XY").center(x0, y).circle(CH / 2)
    arc = prof.revolve(90, (R, 0, 0), (R, 1, 0))      # axis is in the shifted workplane coords
    if arc.val().BoundingBox().zmax < 1:
        arc = prof.revolve(90, (R, 1, 0), (R, 0, 0))
    vert = cq.Workplane("XY").workplane(offset=-4).center(x0, y).circle(CH / 2).extrude(4.01)
    horiz = cq.Workplane("YZ", origin=(x0 + R - 0.01, 0, 0)).center(y, R).circle(CH / 2).extrude(SL + 1 - (x0 + R))
    return arc.union(vert).union(horiz)


def sleeve_channels():
    ch = None
    for y in ysA:
        c = channel(0.0, y, RA)
        ch = c if ch is None else ch.union(c)
    for y in ysB:
        ch = ch.union(channel(XB, y, RB))
    return ch


def sleeve_block():
    x0 = XB - 4
    return cq.Workplane("XY").box(SL - x0, IN_W, RB + 7, centered=(False, True, False)).translate((x0, 0, 0))


ANCHOR_Z = TOP_Z - 36.0
APOS = [(y, z) for z in (7.5, 18.0, 28.5) for y in (-10.5, 0.0, 10.5)]


def anchor_block():
    """3x3 through-couplers: ECAS04 press bore (8.3 x 6 deep) on each face, 4.3 through.
    Fixed upper runs plug into the +X face; jumpers to the boxes into the -X face.
    Held by 2x M3 self-tappers through tray A's side walls."""
    w, h, d = IN_W - 0.4, 36.0, 26.0
    a = cq.Workplane("XY").box(d, w, h, centered=(False, True, False))
    for (y, z) in APOS:
        for off in (0, d - 6):
            a = a.cut(cq.Workplane("YZ", origin=(off, 0, 0)).center(y, z).circle(8.3 / 2).extrude(6))
        a = a.cut(cq.Workplane("YZ").center(y, z).circle(2.15).extrude(d))
    for s in (-1, 1):
        a = a.cut(cq.Workplane("XZ", origin=(0, s * w / 2, 0)).center(d / 2, 12.75).circle(1.25).extrude(3.5, both=True))
    return a


def anchor_wall_holes():
    c = None
    for s in (-1, 1):
        h = cq.Workplane("XZ", origin=(0, s * (IN_W / 2 + WALL / 2), 0)).center(13, ANCHOR_Z + 12.75).circle(1.7).extrude(WALL, both=True)
        c = h if c is None else c.union(h)
    return c


def comb_clip():
    """Spacer comb for both ribbons (5 below, 4 staggered on top). Closed 4.3 mm holes: slide onto the tubes
    before fitting the ECAS04s. Print ~8, one every 60-70 mm; it slides on the tray floor."""
    c = cq.Workplane("XY").box(8, IN_W - 1.5, 15, centered=(True, True, False))
    for y in ysA:
        c = c.cut(cq.Workplane("YZ", origin=(-5, 0, 0)).center(y, 5).circle(2.15).extrude(10))
    for y in ysB:
        c = c.cut(cq.Workplane("YZ", origin=(-5, 0, 0)).center(y, 11).circle(2.15).extrude(10))
    return c


def build(name):
    if name == "loop_tray_A_slot_end":
        a = (walls(0, HALF).union(foot(XB - 10, 120)).union(foot(HALF - 25, HALF))
             .union(joint_flange(HALF, -1)).union(sleeve_block()))
        return a.cut(sleeve_channels()).cut(anchor_wall_holes())
    if name == "loop_tray_B_bend_end":
        return (walls(HALF, LEN, end_wall=True).union(foot(HALF, HALF + 25)).union(foot(LEN - 25, LEN))
                .union(joint_flange(HALF, 1)))
    if name == "loop_anchor_block_3x3":
        return anchor_block()
    if name == "loop_comb_clip_x8":
        return comb_clip()


NAMES = ("loop_tray_A_slot_end", "loop_tray_B_bend_end", "loop_anchor_block_3x3", "loop_comb_clip_x8")
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for name in NAMES:
        if only and name != only:
            continue
        p = build(name)
        cq.exporters.export(p, os.path.join(OUT, name + ".stl"))
        cq.exporters.export(p, os.path.join(OUT, name + ".step"))
        bb = p.val().BoundingBox()
        print(name, "valid", p.val().isValid(), "bbox", round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1), "vol", round(p.val().Volume()))
    print("inner width", round(IN_W, 1), "outer", round(OUT_W, 1))
