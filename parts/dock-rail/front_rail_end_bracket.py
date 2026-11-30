"""Front dock rail end bracket, v1 (CadQuery, parametric). LDO CNC AWD front drive frame -> 2020 dock rail.

Coordinates = Voron printer coords for the FRONT-LEFT frame (LDO AWD CAD): plate inner edge at X 2.2,
upper plate top at Z 93, frame spans Y -37..17. Right-hand part = mirror in X.

How it mounts (from the LDO CAD + the builder's photo 2026-11-27):
- The two flush countersunk screws at the frame's INNER corners (M3x32 FHCS, top plate -> through the idler
  shim pin -> into the front motor) are replaced by M3x40 SHCS through this bracket's 8 mm screw bosses (M3x35 FHCS isn't a standard size).
  the builder measured 2026-11-27: stock screw 31.9 mm overall, 3 mm in the motor threads, hole bottom 36 mm below the plate top.
  M3x40 SHCS through an 8 mm boss -> tip 32 mm below the plate top: same engagement as stock, 4 mm short of the hole bottom.
- A leg drops down just inboard of the plate edge (clear of the belt wrapping the inner idlers) and holds the
  rail END with one M5 into the 2020's end tap, in a vertical slot for dock-height adjustment (+/-10 mm).
NOT fit-checked. Assumptions to confirm on the real parts are in README.md.
"""
import cadquery as cq

T_TOP = 5.0                    # top plate thickness (sits on upper plate, Z 93..98)
SCREW = "fhcs35"               # "fhcs35": M3x35 FHCS in a countersink on a 3 mm floor (the builder's choice 2026-11-27)
                               # "shcs40": M3x40 SHCS on 3 mm bosses (for builders without M3x35 FHCS)
FLOOR = 3.0                    # fhcs35: plate floor under the head -> tip 32 mm below the LDO plate top, as stock
BOSS_H = 3.0                   # boss under each M3x40 SHCS head: 5 + 3 = 8 mm grip -> same motor engagement as stock M3x32
Z_PLATE = 93.0
X_EDGE = 2.2                   # LDO plate inner edge
SCREW_XY = [(-5.3, 1.5), (-5.3, -29.5)]   # inner-corner FHCS (motor screws)
BHCS_XY = (-12.1, -20.0)       # bearing-retainer M3x5 BHCS (head ~5.7 dia, 1.65 proud): notch r5.5, ~2 mm margin per CAD hub v3
X0 = -10.6                     # top plate outboard end (clear of BHCS head)
LEG_X = (11.2, 19.2)           # leg: 9 mm inboard of the plate edge (belt clearance), 8 mm thick
BUFFER_D = 27.0                # door buffer depth (door_buffer.py DEPTH); 0 = no buffer. Final = 64 - the builder's stage-5b number
Y_RANGE = (-35.0 - BUFFER_D, 8.0)   # front edge 3 mm behind the door panel inner face (printer Y -38 - BUFFER_D)
LEG_Y = (-34.0 - BUFFER_D, -9.0)    # leg + rail front face 4 mm behind the doors; leg runs back to Y -9 (stiff fin)
RAIL_Y, RAIL_Z = -24.0 - BUFFER_D, 78.0   # nominal rail centre (beam height); slot gives +/-10
SLOT_TRAVEL = 10.0
BOLT_CLR = 6.4                 # M6 (the builder taps his 2020 ends M6; bore too big for M5)
HEAD_CLR = 11.5                # counterbore width for an M6 button head (10.5 mm head)
LEG_Z0 = RAIL_Z - SLOT_TRAVEL - 13.0

def bracket():
    top = (cq.Workplane("XY").box(LEG_X[1] - X0, Y_RANGE[1] - Y_RANGE[0], T_TOP, centered=False)
           .translate((X0, Y_RANGE[0], Z_PLATE)))
    leg_h = Z_PLATE + T_TOP - LEG_Z0
    leg = (cq.Workplane("XY").box(LEG_X[1] - LEG_X[0], LEG_Y[1] - LEG_Y[0], leg_h, centered=False)
           .translate((LEG_X[0], LEG_Y[0], LEG_Z0)))
    b = top.union(leg)
    # gussets (XZ triangles) under the top plate, inboard of the plate edge. With a buffer they all sit in front of
    # the LDO frame (Y < -37), where no belt runs; without one, at both Y edges of the leg as in v1.
    ys = (LEG_Y[0], LEG_Y[0] + 10, -41.5) if BUFFER_D >= 15 else (LEG_Y[0], LEG_Y[1] - 4)
    for y0 in ys:
        g = (cq.Workplane("XZ", origin=(0, y0 + 4, 0))
             .polyline([(X_EDGE + 3, Z_PLATE), (LEG_X[0], Z_PLATE), (LEG_X[0], Z_PLATE - 14)]).close()
             .extrude(4))
        b = b.union(g)
    # countersunk M3 for the two motor FHCS
    for x, y in SCREW_XY:
        # M3x40 SHCS (common Voron size) on a raised boss: 5 mm plate + 3 mm boss = 8 mm under the head,
        # so the tip ends 32 mm below the plate top, as deep as LDO's stock M3x32 FHCS (the builder measured 2026-11-27).
        if SCREW == "shcs40":
            b = b.union(cq.Workplane("XY").workplane(offset=Z_PLATE + T_TOP).center(x, y).circle(5.0).extrude(BOSS_H))
            b = b.cut(cq.Workplane("XY").workplane(offset=Z_PLATE).center(x, y).circle(1.7).extrude(T_TOP + BOSS_H))
        else:
            # M3x35 FHCS: 7 mm pocket down to a 3 mm floor, 90 deg countersink in the floor; head flush with the floor
            ztop = Z_PLATE + FLOOR
            b = b.cut(cq.Workplane("XY").workplane(offset=ztop).center(x, y).circle(3.5).extrude(T_TOP - FLOOR + 0.1))
            b = b.cut(cq.Workplane("XY").workplane(offset=Z_PLATE - 0.1).center(x, y).circle(1.7).extrude(FLOOR + 0.2))
            b = b.cut(cq.Workplane(obj=cq.Solid.makeCone(1.7, 3.15, 1.45, pnt=cq.Vector(x, y, ztop - 1.45),
                                                         dir=cq.Vector(0, 0, 1))))
    # notch for the bearing-retainer BHCS head
    b = b.cut(cq.Workplane("XY").workplane(offset=Z_PLATE).center(*BHCS_XY).circle(5.5).extrude(T_TOP))
    # vertical M5 slot through the leg (X direction) + counterbore on the outboard face for a BHCS head
    def slot(w, depth, x_start):
        return (cq.Workplane("YZ", origin=(x_start, 0, 0)).center(RAIL_Y, RAIL_Z)
                .slot2D(2 * SLOT_TRAVEL + w, w, angle=90).extrude(depth))
    b = b.cut(slot(BOLT_CLR, LEG_X[1] - LEG_X[0], LEG_X[0]))
    b = b.cut(slot(HEAD_CLR, 3.5, LEG_X[0]))
    return b

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        SCREW = sys.argv[1]
    left = bracket()
    right = left.mirror("YZ", basePointVector=(200.0 + 2.0, 0, 0))   # 400 build: mirror about X 202
    for name, m in (("left", left), ("right", right)):
        tag = (f"_buffer{int(BUFFER_D)}" if BUFFER_D else "") + f"_{SCREW}"
        cq.exporters.export(m, f"front_rail_end_bracket{tag}_{name}.step")
        cq.exporters.export(m, f"front_rail_end_bracket{tag}_{name}.stl")
        bb = m.val().BoundingBox()
        print(name, [round(v, 1) for v in (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax)])
    print("rail length between legs (400 build):", round((404 - LEG_X[1]) - LEG_X[1], 1), "mm nominal")
