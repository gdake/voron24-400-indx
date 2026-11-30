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
# the builder 2026-11-27: 30 mm fan, intake 21 mm dia, centre 44 mm from the Pi short edge opposite USB/Ethernet and
# 22.7 mm from the GPIO long edge; heatsink top 14.57 mm above the 1.52 mm PCB.
FAN_SIZE, FAN_X_FROM_PI_USB_EDGE, FAN_Y_FROM_PI_EDGE = 26.0, 44.0, 22.7   # FAN_SIZE here = lid opening dia + 2 (24 mm hole)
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

# Back mounting (the builder 2026-11-27: top of the LEFT rear vertical, at the joint with the top rear extrusion).
# The box hangs on the vertical's rear face and extends inboard over the back panel. The M5 slots sit over the
# vertical (10 mm in from the outboard long edge). SPACER pads under the floor clear the back panel + clips.
MOUNT_Y = OUT_W/2 - 10.0       # LEFT SIDE mount (the builder 2026-11-27): over the left rear vertical; box width runs FORWARD (-Y) over the side panel
BOX_OFF = 10.0                 # frame face -> box floor. Voron panel clips 7.2 mm (the builder) -> 2.8 mm air
PANEL_STACK = 4.2              # the builder 2026-11-27: 3 mm panel + 1.5 mm foam tape lightly compressed = clip gap 4.1-4.2 mm. Pads sit ON the panel face.
SPACER = BOX_OFF - PANEL_STACK # pad height (4 mm with the 6 mm stack)
# +x = up. Box top flush with the top of the top rear extrusion (CAD: Z 572), so local x -> Z = 462 + x.
# Rear-panel corner clip sits at X -78..-43, Z 537..572 (CAD hub), so no pad may land there.
# Vertical pads: Z 382 and Z 517 (top edge 527, clear of the clip at 537).
# Third pad over the top rear horizontal (Z 552..572) at printer X ~0 (local y = X + 25.6), clear of the clip.
# Draft 7 (rack end upright, 2026-11-27): the upright's 13 mm lip at the back corner means the box body must sit
# >= ~25 mm forward of the wall, so the box moved 15 mm FORWARD: printer Y = 454.6 + y (box Y ~402..507).
# The vertical's side slot stays at Y 512 -> local y 57.4, so the two vertical pads become EARS that stick out
# 15 mm past the rear wall, with a gusset up the wall (to ~X -111, well inboard of the lip) and an M5 head
# pocket open from the outside. The top-horizontal pad stays inside the footprint (now Y ~429).
VERT_Y = 57.4
EAR_H = 22.0             # gusset height above the box floor's outer face
# Draft 12 (2026-11-30): draft 11 printed standing on its 5.8 mm pads, so the whole floor printed on supports and
# warped in ABS. FLAT_FLOOR=True removes everything below the floor (pads, ear feet, pass collar) so the floor prints
# flat on the bed; the pads become separate printed spacers (pi_link_spacers.stl). Ear clamp under the M5 head = 4 mm,
# so ear stack = 4 + 5.8 spacer + 4.2 panel = 14 mm -> M5x20 (6 mm into the T-nut). Top bolt unchanged (3 + 5.8 + 4.2).
FLAT_FLOOR = True
EAR_POCKET_Z = 4.0 if FLAT_FLOOR else -SPACER + 6
for x in (-80, 55):
    ear = (cq.Workplane("XY").workplane(offset=-SPACER).center(x, VERT_Y).rect(20, 20).extrude(SPACER + EAR_H))
    box = box.union(ear)
    box = box.cut(cq.Workplane("XY").workplane(offset=-SPACER - 1).center(x, VERT_Y).slot2D(12, 5.5, 0).extrude(SPACER + EAR_H + 2))
    box = box.cut(cq.Workplane("XY").workplane(offset=EAR_POCKET_Z).center(x, VERT_Y + 2).slot2D(16, 10.5, 0).extrude(EAR_H + SPACER + 8))  # head + driver access from outside
x_top, y_top = 100, -25.6
box = box.union(cq.Workplane("XY").workplane(offset=-SPACER).center(x_top, y_top).rect(20, 20).extrude(SPACER))
box = box.cut(cq.Workplane("XY").workplane(offset=-SPACER - 1).center(x_top, y_top).slot2D(12, 5.5, 90).extrude(FLOOR + SPACER + 2))
box = box.cut(cq.Workplane("XY").workplane(offset=FLOOR - 0.01).center(x_top, y_top).slot2D(16, 10, 90).extrude(PI_SO))  # head pocket

# Draft 10: 1.5 mm relief in the floor's outer face over the left side panel's top-rear corner clip and its
# M3 SHCS head (printer Y 487..522, Z 537..572 -> local x 75..110, y 32.4..52.4). Fusion showed 0.0 mm contact.
box = box.cut(cq.Workplane("XY").workplane(offset=-0.01).center((73 + OUT_L/2 + 1)/2, (30.4 + OUT_W/2 + 1)/2)
              .rect(OUT_L/2 + 1 - 73, OUT_W/2 + 1 - 30.4).extrude(1.5))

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
    slot = cq.Workplane("YZ", origin=(x_end, 0, 0)).center(y, H - (d/2+0.5)/2 + 1).rect(d + 1, d/2 + 0.5 + 2).extrude(WALL*3, both=True)
    return wp.cut(cut).cut(slot)
box = gland_half(box, -OUT_L/2 + WALL/2, SLEEVE_OD)
# Draft 11 (2026-11-28): Link Cable is too stiff for the rear-corner wrap (the builder). The Link Cable and webcam
# USB now leave through the box BACK, via a 16 mm hole + short collar onto the side panel, over a matching
# 16 mm side-panel hole at printer Y ~427, Z ~532 (CAD: clear of the Z belt/idler, above the gantry with
# position_max 380). Local: x = Z - 462 = 70, y = Y - 454.6 = -27.6. The old rear-wall slot is removed.
PASS_XY = (70.0, -27.6)
PASS_D = 16.0
box = box.union(cq.Workplane("XY").workplane(offset=-SPACER).center(*PASS_XY).circle(PASS_D/2 + 3).extrude(SPACER + 0.01))
box = box.cut(cq.Workplane("XY").workplane(offset=-SPACER - 1).center(*PASS_XY).circle(PASS_D/2).extrude(SPACER + FLOOR + 2))

if FLAT_FLOOR:
    box = box.cut(cq.Workplane("XY").workplane(offset=-50).box(600, 600, 50, centered=(True, True, False)))
    # separate spacers, laid out flat for printing: 2 ear spacers, 1 top spacer, 1 pass ring (glue to the floor)
    sp = cq.Workplane("XY")
    for i, ang in enumerate((0, 0, 90)):
        sp = sp.union(cq.Workplane("XY").center(i*26, 0).rect(20, 20).extrude(SPACER)
                      .cut(cq.Workplane("XY").center(i*26, 0).slot2D(12, 5.5, ang).extrude(SPACER + 1)))
    sp = sp.union(cq.Workplane("XY").center(3*26 + 2, 0).circle(PASS_D/2 + 3).circle(PASS_D/2).extrude(SPACER))
    cq.exporters.export(sp, "pi_link_spacers.stl")
    cq.exporters.export(sp, "pi_link_spacers.step")

# Lid with matching gland halves (bumps that press the sleeve/cable) and a vent grid over the Pi
lid = (cq.Workplane("XY").box(OUT_L, OUT_W, LID, centered=(True, True, False)).edges("|Z").fillet(4))
for (x, y) in corners:
    lid = lid.cut(cq.Workplane("XY").center(x, y).circle(1.7).extrude(LID + 1))
    lid = lid.cut(cq.Workplane("XY").workplane(offset=LID - 1.6).center(x, y).circle(3.1).extrude(2))
for i in range(8):
    lid = lid.cut(cq.Workplane("XY").center(pi_x + 10 + i*9, 0).slot2D(40, 3.5, 90).extrude(LID + 1))
for x_end, d, y in ((-OUT_L/2 + WALL/2, SLEEVE_OD, 0.0),):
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
