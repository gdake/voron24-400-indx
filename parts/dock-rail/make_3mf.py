"""Build the unsliced 3MFs for the 27 mm door buffer and the matching dock rail brackets (P1S 256 bed)."""
import trimesh, numpy as np, sys
from trimesh.transformations import rotation_matrix as R
D = 27
OUT = "build/3mf/"
BED = 256.0

def place(meshes, name):
    s = trimesh.Scene()
    # lay out along X with 8 mm gaps, centred on the bed
    widths = [m.extents[0] for _, m in meshes]
    x = (BED - (sum(widths) + 8 * (len(meshes) - 1))) / 2
    for n, m in meshes:
        m.apply_translation(-m.bounds[0])
        m.apply_translation([x, (BED - m.extents[1]) / 2, 0])
        x += m.extents[0] + 8
        s.add_geometry(m, node_name=n, geom_name=n)
    b = np.array([g.bounds for g in s.geometry.values()])
    lo, hi = b[:, 0].min(0), b[:, 1].max(0)
    assert (lo >= -0.01).all() and (hi[:2] <= BED + 0.01).all(), (name, lo, hi)
    s.export(OUT + name)
    print(name, "bounds", lo.round(1), hi.round(1))

def front_down(f):            # buffer piece: door face (min Y) on the bed
    m = trimesh.load(f); m.apply_transform(R(np.pi / 2, [1, 0, 0])); return m

for c in ("bottom_left", "bottom_right", "top_left", "top_right"):
    m = front_down(f"door_buffer_{D}_corner_{c}.stl")
    place([(f"buffer{D}_corner_{c}", m)], f"S5_main_door-buffer-{D}mm_corner-{c.replace('_', '-')}.3mf")

mids = []
for c in ("bottom", "top", "left", "right"):
    m = front_down(f"door_buffer_{D}_middle_{c}.stl")
    if m.extents[0] < m.extents[1]:          # long axis along Y -> turn so pieces sit side by side in X
        pass
    else:
        m.apply_transform(R(np.pi / 2, [0, 0, 1]))
    mids.append((f"buffer{D}_middle_{c}", m))
place(mids, f"S5_main_door-buffer-{D}mm_middles-x4.3mf")

for scr, suffix in (("fhcs35", "_M3x35-FHCS"), ("shcs40", "_M3x40-SHCS-alt")):
    l = trimesh.load(f"front_rail_end_bracket_buffer{D}_{scr}_left.stl"); l.apply_transform(R(np.pi / 2, [0, 1, 0]))    # +X (leg inner) face down
    r = trimesh.load(f"front_rail_end_bracket_buffer{D}_{scr}_right.stl"); r.apply_transform(R(-np.pi / 2, [0, 1, 0]))  # mirrored: -X face down
    place([("bracket_left", l), ("bracket_right", r)], f"S6_main_front-dock-rail-end-brackets-buffer{D}_L-R{suffix}.3mf")
