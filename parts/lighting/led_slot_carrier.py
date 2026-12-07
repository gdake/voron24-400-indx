"""Chamber LED carrier for 2020 6mm-slot bottom face (Voron 400 INDX).
Coords: X along extrusion, Y across, Z=0 extrusion face, channel hangs to -Z.
Strip: Emitever 24V 8mm. Diffuser: 0.22 mm milky film slid into grooves.
Fixing: M3x8 FHCS (countersunk flush in ceiling) into M3 slot T-nut.
Print as exported (channel opening on bed, key up), ABS/ASA, 4 walls."""
import sys, cadquery as cq

SLOT_OPEN = 6.2      # the builder calipers 2026-12-06
LIP = 1.6
CH_W = 8.6           # strip channel inner width (8 mm strip)
WALL = 2.0
PAD = 2.0            # ceiling thickness (FHCS head sinks flush)
H = 8.0              # total drop below extrusion face
GROOVE_Z = 6.9       # groove top, from face
GROOVE_H = 0.6
GROOVE_D = 0.8
KEY_W = 5.8          # locating key into slot opening
KEY_H = 1.2
SCREW_PITCH = 100.0
END_INSET = 25.0

def carrier(L, holes=None):
    W = CH_W + 2 * WALL
    body = cq.Workplane("XY").box(L, W, H, centered=(False, True, False)).translate((0, 0, -H))
    chan = cq.Workplane("XY").box(L, CH_W, H - PAD, centered=(False, True, False)).translate((0, 0, -H))
    body = body.cut(chan)
    for s in (1, -1):
        g = cq.Workplane("XY").box(L, GROOVE_D, GROOVE_H, centered=(False, True, False)).translate(
            (0, s * (CH_W / 2 + GROOVE_D / 2), -GROOVE_Z - GROOVE_H))
        body = body.cut(g)
    key = cq.Workplane("XY").box(L, KEY_W, KEY_H, centered=(False, True, False))
    body = body.union(key)
    if holes is None:
        n = max(1, int((L - 2 * END_INSET) // SCREW_PITCH) + 1)
        if n == 1:
            holes = [L / 2]
        else:
            step = (L - 2 * END_INSET) / (n - 1)
            holes = [END_INSET + i * step for i in range(n)]
    for x in holes:
        # countersink from channel ceiling (Z=-PAD) up through pad + key
        hole = cq.Workplane("XY").workplane(offset=-PAD).center(x, 0).circle(1.7).extrude(PAD + KEY_H + 0.2)
        csk = cq.Solid.makeCone(3.2, 1.7, 1.5, pnt=cq.Vector(x, 0, -PAD), dir=cq.Vector(0, 0, 1))
        body = body.cut(hole).cut(cq.Workplane().add(csk))
    return body

if __name__ == "__main__":
    out = sys.argv[1]
    for name, L in [("led_carrier_test_40", 40), ("led_carrier_210", 210), ("led_carrier_260", 260)]:
        c = carrier(L).translate((0, 0, H))  # print orientation: channel opening on bed, key up
        cq.exporters.export(c, f"{out}/{name}.stl")
        bb = c.val().BoundingBox()
        print(name, round(bb.xlen,2), round(bb.ylen,2), round(bb.zlen,2))
