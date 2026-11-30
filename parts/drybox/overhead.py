"""Overhead parts for the drybox feed: turn plate (buffer exit -> beam), 2020 post feet, post-to-beam caps, ribbon clips.
Rack coordinates: x from the rack's left end, d = depth from the front edge, z up from the top of the wire deck.
Tubes leave the buffer box (slot centre x 352.5 = printer X 202) heading +d at z TZ in a row along x (pitch 8), turn right on nested
arcs (R100 for the rightmost tube ... R164 for the leftmost) and run along +x on a 2020 beam (centre d BEAM_D, top z 420).
Per-part STLs are exported at their own origin, flat side down; buffer/../overhead_assembly.step shows them in place."""
import cadquery as cq, sys, os, math
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SLOT_X, PITCH, N = 352.5, 8.0, 9      # printer X 202 (dock centre); rack x = printer X + 150.5
tube_x = [SLOT_X + (i - 4) * PITCH for i in range(N)]
D0 = 430.0                  # plate front edge, just behind the buffer's exit comb (d 428)
R0 = 100.0
CX = tube_x[-1] + R0        # 445
TZ = 488.0                  # tube centre height (= buffer EXIT_Z)
BEAM_TOP = 480.0
BEAM_D = D0 + R0 + 4 * PITCH  # 562: ribbon centre over the beam
RUN_X = CX + 30.0           # plate ends 30 mm into the straight run
GR = 2.3                    # groove radius (4 mm tube)
radii = [CX - x for x in tube_x]   # 164 ... 100


def tube_paths():
    """one swept solid (radius GR) per tube path: lead-in along +d, quarter arc, straight run along +x"""
    out = []
    for x, r in zip(tube_x, radii):
        path = (cq.Workplane("XY", origin=(0, 0, TZ)).moveTo(x, D0 - 6).lineTo(x, D0)
                .radiusArc((CX, D0 + r), r).lineTo(RUN_X + 10, D0 + r))
        if path.val().BoundingBox().ymax < D0 + r - 1:
            path = (cq.Workplane("XY", origin=(0, 0, TZ)).moveTo(x, D0 - 6).lineTo(x, D0)
                    .radiusArc((CX, D0 + r), -r).lineTo(RUN_X + 10, D0 + r))
        prof = cq.Workplane("XZ", origin=(x, D0 - 6, TZ)).circle(GR)
        out.append(prof.sweep(path, transition="round"))
    return out


def plate_outline(z0, h):
    rin, rout = radii[-1] - 10, radii[0] + 10
    ring = (cq.Workplane("XY").workplane(offset=z0).center(CX, D0).circle(rout).circle(rin).extrude(h)
            .intersect(cq.Workplane("XY").box(rout + 1, rout + 1, h, centered=False).translate((CX - rout - 1, D0, z0))))
    lead = cq.Workplane("XY").box(tube_x[-1] - tube_x[0] + 20, 4, h, centered=False).translate((tube_x[0] - 10, D0 - 4, z0))
    run = cq.Workplane("XY").box(RUN_X - CX, rout - rin, h, centered=False).translate((CX, D0 + rin, z0))
    return ring.union(lead).union(run)


def bolt_holes(z0, h, d=3.4):
    ri, ro = radii[-1] - 5.5, radii[0] + 5.5          # between the plate edge and the nearest tube
    pts = [(CX - ri * math.cos(math.radians(a)), D0 + ri * math.sin(math.radians(a))) for a in (20, 70)]
    pts += [(CX - ro * math.cos(math.radians(a)), D0 + ro * math.sin(math.radians(a))) for a in (15, 50, 82)]
    pts += [(CX + 18, BEAM_D - 38.5), (CX + 18, BEAM_D + 38.5)]
    h_ = None
    for (x, y) in pts:
        c = cq.Workplane("XY").workplane(offset=z0 - 1).center(x, y).circle(d / 2).extrude(h + 2)
        h_ = c if h_ is None else h_.union(c)
    return h_, pts


def turn_plate():
    paths = tube_paths()
    holes, pts = bolt_holes(BEAM_TOP, TZ - BEAM_TOP + 5)
    base = plate_outline(BEAM_TOP, TZ + 0.2 - BEAM_TOP).cut(holes)   # face 0.2 above the tube centre avoids a tangent seam
    cover = plate_outline(TZ + 0.2, 5).cut(holes)
    for t in paths:
        base = base.cut(t)
        cover = cover.cut(t)
    # key rib under the base that drops into the beam's top slot (keeps the plate square to the beam)
    rib = (cq.Workplane("XY").box(RUN_X - 345, 5.8, 3, centered=False).translate((345, BEAM_D - 2.9, BEAM_TOP - 3))
           .intersect(plate_outline(BEAM_TOP - 3, 3)))
    base = base.union(rib)
    return base, cover


SOCK = 20.4


def post_foot():
    """foot on the wire deck: 120 (x) x 90 (d) x 3 plate, 2020 socket 30 deep, 2x M5 side screws into T-nuts, 4 zip-tie slots"""
    f = cq.Workplane("XY").box(120, 90, 3, centered=(True, True, False))
    f = f.union(cq.Workplane("XY").box(32, 32, 33, centered=(True, True, False)))
    f = f.cut(cq.Workplane("XY").workplane(offset=3).rect(SOCK, SOCK).extrude(31))
    for a in (0, 90):
        f = f.cut(cq.Workplane("YZ").workplane(offset=-20).center(0, 20).circle(2.7).extrude(40).rotate((0, 0, 0), (0, 0, 1), a))
    for sx in (-1, 1):
        for sy in (-1, 1):
            f = f.cut(cq.Workplane("XY").box(10, 4, 10, centered=True).translate((sx * 48, sy * 35, 0)))
            f = f.cut(cq.Workplane("XY").box(4, 10, 10, centered=True).translate((sx * 48, sy * 22, 0)))
    return f


def post_cap():
    """sleeve over the post top (25 deep) with a saddle channel for the beam on top; M5 side screws into T-nuts"""
    c = cq.Workplane("XY").box(32, 32, 40, centered=(True, True, False))
    c = c.cut(cq.Workplane("XY").rect(SOCK, SOCK).extrude(25))
    c = c.cut(cq.Workplane("XY").box(40, SOCK, 10.01, centered=(True, True, False)).translate((0, 0, 30)))
    c = c.cut(cq.Workplane("YZ").workplane(offset=-20).center(0, 12).circle(2.7).extrude(40))       # post screw, through x
    c = c.cut(cq.Workplane("XZ").workplane(offset=-20).center(0, 35).circle(2.7).extrude(40))       # beam screw, through d
    return c


def ribbon_clip():
    """sits on the beam top: 6 mm key in the 2020 slot + M5 drop-in T-nut; 9 grooves along x; zip tie over the tubes"""
    w, L = 14.0, 4 * PITCH * 2 + 16    # 14 along x, 80 across
    c = cq.Workplane("XY").box(w, L, TZ - BEAM_TOP + 2.5, centered=(True, True, False))
    c = c.union(cq.Workplane("XY").box(w, 6.0, 3, centered=(True, True, False)).translate((0, 0, -3)))
    c = c.cut(cq.Workplane("XY").workplane(offset=-4).circle(2.7).extrude(20))
    for i in range(N):
        y = (i - 4) * PITCH
        c = c.cut(cq.Workplane("YZ", origin=(-w, 0, 0)).center(y, TZ - BEAM_TOP).circle(GR).extrude(2 * w))
    c = c.cut(cq.Workplane("XY").box(w + 2, 4 * PITCH * 2 + 6, 1.5, centered=(True, True, False)).translate((0, 0, TZ - BEAM_TOP + 1.0)))  # zip-tie seat
    return c


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    base, cover = turn_plate()
    parts = {
        "turn_plate_base": (base, (-CX, -D0, -(BEAM_TOP - 3)), (0, 0, 0)),
        "turn_plate_cover": (cover.mirror("XY", (0, 0, TZ + 0.2)), (-CX, -D0, -(TZ + 0.2 - 5)), (0, 0, 0)),
        "post_foot_x2": (post_foot(), (0, 0, 0), None),
        "post_cap_x2": (post_cap(), (0, 0, 0), None),
        "ribbon_clip_x8": (ribbon_clip(), (0, 0, 3), None),
    }
    for name, (p, t, _) in parts.items():
        q = p.translate(t)
        cq.exporters.export(q, os.path.join(OUT, name + ".stl")); cq.exporters.export(q, os.path.join(OUT, name + ".step"))
        bb = q.val().BoundingBox()
        print(name, q.val().isValid(), round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1), "vol", round(q.val().Volume()))
    LP, RP = 332.0, 1740.0   # feet clear the buffer and box lanes (boxes at x 405/835/1265, box 3 ends 1675)
    post_len = BEAM_TOP - 20 - 5 - 3
    asm = (cq.Assembly().add(base, name="turn_base").add(cover, name="turn_cover"))
    for i, x in enumerate((LP, RP)):
        asm.add(post_foot(), name=f"foot{i}", loc=cq.Location((x, BEAM_D, 0)))
        asm.add(cq.Workplane("XY").rect(20, 20).extrude(post_len), name=f"post{i}", loc=cq.Location((x, BEAM_D, 3)))
        asm.add(post_cap(), name=f"cap{i}", loc=cq.Location((x, BEAM_D, 3 + post_len - 25)))
    asm.add(cq.Workplane("YZ").rect(20, 20).extrude(RP + 16 - (LP - 16)), name="beam",
            loc=cq.Location((LP - 16, BEAM_D, BEAM_TOP - 10)))
    asm.save(os.path.join(OUT, "overhead_assembly.step"))
    print("post length", post_len, "beam length", RP + 16 - (LP - 16), "beam centre d", BEAM_D)
