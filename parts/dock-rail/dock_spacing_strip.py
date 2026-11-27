"""INDX dock spacing strip for a 2020 rail (CadQuery, parametric).
Sits on the rail's top face with a key in the T-slot. Fences overhang the rail's front face (+Y, where
the docks bolt on) so each dock's back plate drops in between two fences at an exact pitch.
The strip is removable: set the docks, tighten them, then lift it off or leave it as a number strip. Dock body width = 27.0 mm (community 2020 dock).
Run: python dock_spacing_strip.py  -> STEP + STL for each variant.
"""
import cadquery as cq
RAIL = 20.0        # 2020 face width
SLOT = 6.0         # key width (2020 slot opening ~6.2)
KEY_D = 2.5        # key depth into slot
T = 2.4            # strip thickness
DOCK_W = 27.0      # community 2020 dock body width (X)
FENCE_W = 1.6      # fence thickness; fences sit just outside each dock body
FENCE_H = 4.0
CLR = 0.3          # clearance per side around a dock body
END = 6.0          # extra strip length past the outer docks
LIP = 3.0          # fences overhang the rail's FRONT face (+Y) by this much so the dock back plates butt against them

def strip(pitch, n):
    span = (n - 1) * pitch
    L = span + DOCK_W + 2 * (CLR + FENCE_W) + 2 * END
    s = cq.Workplane("XY").box(L, RAIL, T, centered=(True, True, False))
    s = s.union(cq.Workplane("XY").box(L, SLOT, KEY_D, centered=(True, True, False)).translate((0, 0, -KEY_D)))
    for i in range(n):
        cx = -span / 2 + i * pitch
        for side in (-1, 1):
            fx = cx + side * (DOCK_W / 2 + CLR + FENCE_W / 2)
            s = s.union(cq.Workplane("XY").box(FENCE_W, RAIL + LIP, FENCE_H + T, centered=(True, True, False)).translate((fx, LIP / 2, 0)))
        # tool number engraved between fences
        s = s.cut(cq.Workplane("XY").workplane(offset=T - 0.6).center(cx, 0).text(f"{i}", 8, 0.6, combine=False, halign="center", valign="center"))
    # pitch label on the end
    s = s.cut(cq.Workplane("XY").workplane(offset=T - 0.6).center(-L / 2 + END / 2 + 0.5, 0)
              .transformed(rotate=(0, 0, 90)).text(f"{pitch:g}", 4.5, 0.6, combine=False, halign="center", valign="center"))
    return s

if __name__ == "__main__":
    variants = {f"test_3dock_pitch{p}": (p, 3) for p in (41, 42, 44)}
    variants["final_4dock_pitch42_x2"] = (42, 4)   # print 2 for 8 docks (T0-T3, T4-T7: renumber by hand)
    for name, (p, n) in variants.items():
        m = strip(p, n)
        cq.exporters.export(m, f"dock_spacing_strip_{name}.step")
        cq.exporters.export(m, f"dock_spacing_strip_{name}.stl")
        bb = m.val().BoundingBox()
        print(name, round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1))
