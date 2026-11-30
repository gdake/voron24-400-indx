"""Sterilite 20 qt drybox insert, 3 or 4 spools. CadQuery 2.x.
Box interior (at bottom): 305 L x 219 W x 244 H mm. Spool axes run along L.
Units mm. X = along box length, Y = across, Z = up from box floor."""
import cadquery as cq, sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
L, W, H = 305.0, 219.0, 244.0
E = 6.0            # end plate thickness
ROD_D, ROD_Z, ROD_DY = 8.0, 20.0, 60.0   # rod dia, height, offset from centreline
HOLE = 8.3         # clearance for 8 mm rod
B_OD, B_W = 22.0, 7.0                    # 608 bearing
R_OD = 28.0        # roller OD
DIV_T = 3.0
SLOT = 70.0        # roller length + play
CY = W / 2

def end_plate():
    w, h = 190.0, 50.0
    p = (cq.Workplane("YZ").center(0, h / 2).rect(w, h).extrude(E)
         .edges("|X").fillet(4))
    for s in (-1, 1):
        p = p.cut(cq.Workplane("YZ").center(s * ROD_DY, ROD_Z).circle(HOLE / 2).extrude(E))
    # lightening window + finger hole
    p = p.cut(cq.Workplane("YZ").center(0, 30).rect(70, 22).extrude(E).edges("|X").fillet(5))
    return p

def divider():
    w, h = 190.0, 110.0
    p = (cq.Workplane("YZ").center(0, h / 2).rect(w, h).extrude(DIV_T)
         .edges("|X").fillet(6))
    for s in (-1, 1):
        p = p.cut(cq.Workplane("YZ").center(s * ROD_DY, ROD_Z).circle(HOLE / 2).extrude(DIV_T))
    p = p.cut(cq.Workplane("YZ").center(0, 70).rect(80, 50).extrude(DIV_T).edges("|X").fillet(10))
    return p

def roller(length):
    r = cq.Workplane("XY").circle(R_OD / 2).extrude(length)
    r = r.cut(cq.Workplane("XY").circle(HOLE / 2 + 0.7).extrude(length))       # rod clearance
    r = r.cut(cq.Workplane("XY").circle(B_OD / 2 + 0.05).extrude(B_W))         # bearing seat
    r = r.cut(cq.Workplane("XY").workplane(offset=length - B_W).circle(B_OD / 2 + 0.05).extrude(B_W))
    return r.edges().chamfer(0.6)

def layout(n):
    """slot start positions along X (inside the end plates)."""
    span = L - 2 * E
    used = n * SLOT + (n - 1) * DIV_T
    x0 = E + (span - used) / 2 if n == 4 else E + 2
    return [x0 + i * (SLOT + DIV_T) for i in range(n)], used

def outlet_bars(n, centres):
    """Outer bar holds ECAS04 press fits (8.3 bore, 6 deep); inner bar has funnels and M3 nut pockets.
    Both clamp the box's long wall; drill the wall through the inner bar's holes."""
    xmin, xmax = centres[0] - 25, centres[-1] + 25
    length, hgt = xmax - xmin, 24.0
    mid = (xmin + xmax) / 2
    screws = [xmin + 8, xmax - 8]
    outer = cq.Workplane("XZ").center(0, 0).rect(length, hgt).extrude(-9).edges("|Y").fillet(3)
    inner = cq.Workplane("XZ").rect(length, hgt).extrude(-6).edges("|Y").fillet(3)
    for c in centres:
        x = c - mid
        outer = outer.cut(cq.Workplane("XZ").center(x, 0).circle(8.3 / 2).extrude(-6))
        outer = outer.cut(cq.Workplane("XZ").center(x, 0).circle(2.4).extrude(-9))
        inner = inner.cut(cq.Workplane("XZ").center(x, 0).circle(2.4).extrude(-6))
        inner = inner.cut(cq.Workplane("XZ").workplane(offset=-6).center(x, 0).circle(6).workplane(offset=4)
                          .circle(2.4).loft())
    for sx in screws:
        x = sx - mid
        outer = outer.cut(cq.Workplane("XZ").center(x, 0).circle(1.7).extrude(-9))
        outer = outer.cut(cq.Workplane("XZ").center(x, 0).circle(3.0).extrude(-3))   # head counterbore
        inner = inner.cut(cq.Workplane("XZ").center(x, 0).circle(1.7).extrude(-6))
        inner = inner.cut(cq.Workplane("XZ").workplane(offset=-6).center(x, 0).polygon(6, 6.4).extrude(3))
    return outer, inner, length

def assembly(n):
    xs, used = layout(n)
    centres = [x + SLOT / 2 for x in xs]
    parts = {}
    parts["end_plate_x2"] = end_plate()
    parts["divider_x%d" % (n - 1)] = divider()
    parts["roller_x%d" % (2 * n)] = roller(SLOT - 2)
    o, i, blen = outlet_bars(n, centres)
    parts["outlet_bar_outer_%dport" % n] = o
    parts["outlet_bar_inner_%dport" % n] = i
    # positioned assembly preview
    a = cq.Assembly()
    a.add(end_plate(), loc=cq.Location((0, CY, 0)))
    a.add(end_plate(), loc=cq.Location((L - E, CY, 0)))
    for k, x in enumerate(xs):
        if k:
            a.add(divider(), loc=cq.Location((x - DIV_T, CY, 0)))
        for s in (-1, 1):
            a.add(roller(SLOT - 2).rotate((0, 0, 0), (0, 1, 0), 90), loc=cq.Location((x + 1, CY + s * ROD_DY, ROD_Z)))
        a.add(cq.Workplane("YZ").center(0, 0).circle(102.5).circle(27).extrude(min(67, SLOT - 3)),
              loc=cq.Location((x + 1.5, CY, ROD_Z + ((102.5 + R_OD / 2) ** 2 - ROD_DY ** 2) ** .5)), name="spool%d" % k,
              color=cq.Color(0.9, 0.6, 0.5, 0.6))
    for s in (-1, 1):
        a.add(cq.Workplane("YZ").circle(ROD_D / 2).extrude(L - 5), loc=cq.Location((2.5, CY + s * ROD_DY, ROD_Z)),
              color=cq.Color(0.5, 0.5, 0.5))
    return parts, a, centres, blen

if __name__ == "__main__":
    for n in (3, 4):
        d = os.path.join(OUT, "%dspool" % n); os.makedirs(d, exist_ok=True)
        parts, a, centres, blen = assembly(n)
        for name, p in parts.items():
            cq.exporters.export(p, os.path.join(d, name + ".stl"))
            cq.exporters.export(p, os.path.join(d, name + ".step"))
        a.save(os.path.join(d, "insert_assembly_%dspool.step" % n))
        sc = ((102.5 + R_OD / 2) ** 2 - ROD_DY ** 2) ** .5 + ROD_Z
        print(n, "spools: slot centres", [round(c, 1) for c in centres], "outlet bar", round(blen, 1),
              "spool centre z", round(sc, 1), "top", round(sc + 102.5, 1), "rod length", L - 5)
