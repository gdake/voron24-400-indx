"""Back-panel cable pass-through for the Pi/Link box (A4, 2026-11-27).
Link Cable (6.3 mm OD, XT30 end 15.15 x 7.8, board end 7.75 x 9.1) + webcam USB.
Printer coords: slot centre X 60, Z 505, long axis along X. Back panel 3 mm + 1.5 mm foam (stack 4.2).
Parts: drill template (registers on the frame's top-left rear corner), grommet ring, lay-in cover.
Regenerate: python3 back_panel_pass.py
"""
import cadquery as cq
SQ = 10.0                          # the builder 2026-11-27: 10 x 10 mm square hole (Link Cable only; board end 7.75 x 9.1 goes through first)
SLOT_L, SLOT_W = SQ, SQ
CX, CZ = 60.0, 505.0               # printer X, Z of the slot centre
FRAME_X0, FRAME_ZT = -78.0, 572.0  # frame outer left face, frame top
PANEL = 3.0
LINK_D, CAM_D = 6.6, 6.0           # cover notches (webcam cable OD to measure)

# ---- Drill template: plate on the panel face (z 0..3), lips hook over the frame's left and top faces (z<0)
T = 3.0; LIP = 12.0
u0, u1, v0, v1 = FRAME_X0 - T, 85.0, 465.0, FRAME_ZT + T
tpl = cq.Workplane("XY").center((u0+u1)/2, (v0+v1)/2).rect(u1-u0, v1-v0).extrude(T)
# lips (down into -z past the panel stack onto the frame faces)
tpl = tpl.union(cq.Workplane("XY").workplane(offset=-LIP).center(FRAME_X0 - T/2, 500).rect(T, 60).extrude(LIP))      # left lip, below the corner clip
tpl = tpl.union(cq.Workplane("XY").workplane(offset=-LIP).center(20, FRAME_ZT + T/2).rect(70, T).extrude(LIP))      # top lip, clear of the corner clip
# relief for the rear corner clip (X -78..-43, Z 537..572, 7.2 tall) - plate notch
tpl = tpl.cut(cq.Workplane("XY").workplane(offset=-1).center((u0 - 1 + -38)/2, (533 + v1 + 1)/2).rect(-38 - (u0 - 1), v1 + 1 - 533).extrude(T + 2))
# keep the top lip where the notch removed the plate: re-add a strip over the top lip
tpl = tpl.union(cq.Workplane("XY").center(20, FRAME_ZT + T/2).rect(70, T).extrude(T))
tpl = tpl.union(cq.Workplane("XY").center(20, 548).rect(70, 50).extrude(T))
# slot outline to trace + 3 mm centre-punch holes at the two drill centres
tpl = tpl.cut(cq.Workplane("XY").workplane(offset=-1).center(CX, CZ).rect(SQ, SQ).extrude(T + 2))  # trace / drill 8 mm then square with a file
tpl = tpl.cut(cq.Workplane("XY").workplane(offset=-1).center(CX, CZ - 14).rect(1.2, 6).extrude(T + 2))           # centre tick

# ---- Split grommet: two halves that close around the cable after it is threaded (no collar, so nothing
# narrows the 10 x 10 hole). Each half: 18 x 9 x 1.2 flange + half of a 9.6 x 9.6 plug, 6.6 mm cable hole on the split.
def half(sign):
    f = cq.Workplane("XY").center(0, sign*4.5).rect(18, 9).extrude(1.2)
    pl = cq.Workplane("XY").workplane(offset=-PANEL).center(0, sign*2.4).rect(SQ - 0.4, (SQ - 0.4)/2).extrude(PANEL)
    h = f.union(pl).cut(cq.Workplane("XY").workplane(offset=-PANEL - 1).circle(LINK_D/2).extrude(PANEL + 3))
    return h
ring = half(1); cov = half(-1)
for name, part in (("drill_template", tpl), ("grommet_half_a", ring), ("grommet_half_b", cov)):
    cq.exporters.export(part, f"back_pass_{name}.stl"); cq.exporters.export(part, f"back_pass_{name}.step")
print("ok")
