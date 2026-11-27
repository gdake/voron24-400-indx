"""Pi 5 + INDX Link Board enclosure (A4 draft 1, 2026-11-27).
Mounts outside the chamber on a rear 2020 extrusion, long axis vertical.
Bottom end: split clamp gland for the braided sleeve from the bay.
Top end: split gland for the INDX Link Cable to the umbilical anchor.
All dimensions mm. Parameters at the top; regenerate with: python3 pi_link_enclosure.py
"""
import cadquery as cq

SLEEVE_OD   = 25.0   # the builder: 1" nominal braided sleeve, ~25 mm
LINK_CABLE  = 7.0    # INDX Link Cable OD (XT30 2+2 cable, estimate; measure)
CAM_CABLE   = 5.0    # webcam USB cable OD (estimate) - cam at upper front left
CAM_Y       = 30.0   # offset of the webcam gland from the centreline on the top end
# Pi fan: the builder has a non-official heatsink + fan; FAN_* are placeholders until he gives size/position
FAN_SIZE, FAN_X_FROM_PI_USB_EDGE, FAN_Y_FROM_PI_EDGE = 30.0, 45.0, 28.0
WALL, FLOOR, LID = 2.4, 3.0, 2.4
IN_L, IN_W, IN_H = 215.0, 100.0, 40.0   # width leaves ~40 mm beside the Pi for the micro-HDMI plug/adapter   # inside: length (vertical on printer), width, height
PI_SO, LINK_SO = 5.0, 5.0             # standoff heights
INSERT_D = 4.0                        # M3 heat-set insert hole (lid + clamps)

OUT_L, OUT_W = IN_L + 2*WALL, IN_W + 2*WALL
H = FLOOR + IN_H

box = (cq.Workplane("XY").box(OUT_L, OUT_W, H, centered=(True, True, False))
       .edges("|Z").fillet(4))
box = box.cut(cq.Workplane("XY").workplane(offset=FLOOR)
              .box(IN_L, IN_W, IN_H + 1, centered=(True, True, False)).edges("|Z").fillet(2))

x0 = -IN_L/2   # bottom (sleeve) end inside wall
# Pi 5: 85x56, holes 58 x 49, 3.5 from the edge. USB/Ethernet end faces the sleeve end, 40 mm plug room.
pi_x = x0 + 40.0
# Pi pushed to one long wall; its micro-HDMI/USB-C edge faces the open side of the box
pi_y0 = -IN_W/2 + 3
pi_holes = [(pi_x + 85 - 3.5 - dx, pi_y0 + 3.5 + dy) for dx in (0, 58) for dy in (0, 49)]
# Link Board: 69.3x32, M3 holes at (65,16),(20,28),(20,4) from the XT30-end corner; XT30 end faces the top.
lb_x = IN_L/2 - 6.0          # XT30 end, 6 mm from the top wall
lb_y = -32/2
link_holes = [(lb_x - hx, lb_y + hy) for hx, hy in [(65, 16), (20, 28), (20, 4)]]

def standoffs(wp, pts, h, od, hole):
    for (x, y) in pts:
        wp = wp.union(cq.Workplane("XY").workplane(offset=FLOOR).center(x, y).circle(od/2).extrude(h))
        wp = wp.cut(cq.Workplane("XY").workplane(offset=FLOOR - 1).center(x, y).circle(hole/2).extrude(h + 2))
    return wp
box = standoffs(box, pi_holes, PI_SO, 6.0, 3.6)     # M2.5 heat-set (3.6) or self-tap
box = standoffs(box, link_holes, LINK_SO, 7.0, INSERT_D)

# lid screw bosses in the 4 inside corners
corners = [(sx*(IN_L/2 - 4), sy*(IN_W/2 - 4)) for sx in (-1, 1) for sy in (-1, 1)]
for (x, y) in corners:
    box = box.union(cq.Workplane("XY").workplane(offset=FLOOR).center(x, y).rect(8, 8).extrude(IN_H))
    box = box.cut(cq.Workplane("XY").workplane(offset=H - 8).center(x, y).circle(INSERT_D/2).extrude(9))

# Back mounting: two M5 slots on the centreline, 160 apart, through the floor (box floor sits on the extrusion)
for x in (-80, 80):
    box = box.cut(cq.Workplane("XY").center(x, 0).slot2D(12, 5.5, 0).extrude(FLOOR + 1))
    box = box.cut(cq.Workplane("XY").workplane(offset=FLOOR - 0.01).center(x, 0).slot2D(16, 10, 0).extrude(PI_SO))  # head pocket

# Side vents (both long sides), low on the cable end, high on the top end
def vents(wp, side):
    y = side*(OUT_W/2)
    for i in range(6):
        for zc, x_start in ((FLOOR + 10, -IN_L/2 + 20), (H - 12, IN_L/2 - 90)):
            wp = wp.cut(cq.Workplane("XZ", origin=(0, y, 0)).center(x_start + i*12, zc).slot2D(10, 3, 90)
                        .extrude(WALL*3, both=True))
    return wp
box = vents(box, 1); box = vents(box, -1)

# Split glands: a half-hole in the end wall, closed by a printed clamp with 2x M3
def gland_half(wp, x_end, d, y=0.0):
    cut = cq.Workplane("YZ", origin=(x_end, 0, 0)).center(y, H).circle(d/2 + 0.5).extrude(WALL*3, both=True)
    slot = cq.Workplane("YZ", origin=(x_end, 0, 0)).center(y, H - (d/2+0.5)/2 - 0.01).rect(d + 1, d/2 + 0.5).extrude(WALL*3, both=True)
    return wp.cut(cut).cut(slot)
box = gland_half(box, -OUT_L/2 + WALL/2, SLEEVE_OD)
box = gland_half(box, OUT_L/2 - WALL/2, LINK_CABLE)
box = gland_half(box, OUT_L/2 - WALL/2, CAM_CABLE, CAM_Y)

# Lid with matching gland halves (bumps that press the sleeve/cable) and a vent grid over the Pi
lid = (cq.Workplane("XY").box(OUT_L, OUT_W, LID, centered=(True, True, False)).edges("|Z").fillet(4))
for (x, y) in corners:
    lid = lid.cut(cq.Workplane("XY").center(x, y).circle(1.7).extrude(LID + 1))
    lid = lid.cut(cq.Workplane("XY").workplane(offset=LID - 1.6).center(x, y).circle(3.1).extrude(2))
for i in range(8):
    lid = lid.cut(cq.Workplane("XY").center(pi_x + 10 + i*9, 0).slot2D(40, 3.5, 90).extrude(LID + 1))
for x_end, d, y in ((-OUT_L/2 + WALL/2, SLEEVE_OD, 0.0), (OUT_L/2 - WALL/2, LINK_CABLE, 0.0), (OUT_L/2 - WALL/2, CAM_CABLE, CAM_Y)):
    tongue = (cq.Workplane("YZ", origin=(x_end, 0, 0)).center(y, -(d/2 + 0.5)/2)
              .rect(d + 0.6, d/2 + 0.5).extrude(WALL/2, both=True))
    tongue = tongue.cut(cq.Workplane("YZ", origin=(x_end, 0, 0)).center(y, 0).circle(d/2).extrude(WALL, both=True))
    lid = lid.union(tongue)

fan_c = (pi_x + 85 - FAN_X_FROM_PI_USB_EDGE, pi_y0 + FAN_Y_FROM_PI_EDGE)
lid = lid.cut(cq.Workplane("XY").center(*fan_c).circle(FAN_SIZE/2 - 1).extrude(LID + 1))
cq.exporters.export(box, "pi_link_enclosure_base.stl")
cq.exporters.export(lid, "pi_link_enclosure_lid.stl")
cq.exporters.export(box, "pi_link_enclosure_base.step")
cq.exporters.export(lid, "pi_link_enclosure_lid.step")
print("outer", OUT_L, OUT_W, H + LID)
