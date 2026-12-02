"""Bend-test jigs for the 12x16 CPAP silicone tube (CAD hub, 2026-12-02). OCP only.
For each centreline radius R (24.4 = left-joint transition, 28 = chain R28, 34 = margin):
  mandrel_R..  : open post, radius R-8, so a 16 OD tube wrapped snug around it has its centreline at R. This is the
                 tube as it sits in the 25 mm wide chain cavity (free to go oval sideways).
  channel_R..  : 17 mm wide U lane, walls 16 tall, centreline R, 30 mm straight legs. Tests whether stopping the tube
                 from widening (as printed lane inserts in the chain would) prevents the kink.
ID bumps on the front edge: 1 = R24.4, 2 = R28, 3 = R34. Print flat, base down, no supports, PLA is fine.
Usage: python tube_bend_jigs.py OUTDIR
"""
import sys
from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox, BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse, BRepAlgoAPI_Cut, BRepAlgoAPI_Common
from OCP.gp import gp_Pnt, gp_Ax2, gp_Dir
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs
from OCP.StlAPI import StlAPI_Writer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
U = lambda a, b: BRepAlgoAPI_Fuse(a, b).Shape()
C = lambda a, b: BRepAlgoAPI_Cut(a, b).Shape()
I = lambda a, b: BRepAlgoAPI_Common(a, b).Shape()
def box(x0, y0, z0, x1, y1, z1): return BRepPrimAPI_MakeBox(gp_Pnt(x0, y0, z0), gp_Pnt(x1, y1, z1)).Shape()
def cyl(r, z0, z1, x=0, y=0): return BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(x, y, z0), gp_Dir(0, 0, 1)), r, z1 - z0).Shape()
LEG = 30.0; BASE = 2.0; WALL = 2.0; H = 16.0; OD = 16.0; LANE = 17.0
def u_solid(r, z0, z1):       # half disc (y >= 0) + legs rectangle down to y = -LEG
    return U(I(cyl(r, z0, z1), box(-r - 1, 0, z0 - 1, r + 1, r + 1, z1 + 1)), box(-r, -LEG, z0, r, 0, z1))
def u_shell(r_in, r_out, z0, z1): return C(u_solid(r_out, z0, z1), u_solid(r_in, z0 - 1, z1 + 1))
def bumps(n, r_base):
    s = None
    for k in range(n):
        b = cyl(1.5, BASE, BASE + 1.5, x=-r_base + 5 + 5*k, y=-LEG + 3)
        s = b if s is None else U(s, b)
    return s
def mandrel(R, n):
    rp = R - OD/2
    s = U(u_solid(rp + 4, 0, BASE), u_shell(rp - WALL, rp, BASE - 0.01, BASE + H + 2))
    return U(s, bumps(n, rp + 4))
def channel(R, n):
    ri, ro = R - LANE/2, R + LANE/2
    s = U(u_solid(ro + WALL, 0, BASE), u_shell(ri - WALL, ri, BASE - 0.01, BASE + H))
    s = U(s, u_shell(ro, ro + WALL, BASE - 0.01, BASE + H))
    return U(s, bumps(n, ro + WALL))
def save(shape, name):
    g = GProp_GProps(); BRepGProp.VolumeProperties_s(shape, g)
    w = STEPControl_Writer(); w.Transfer(shape, STEPControl_AsIs); w.Write(f'{OUT}/{name}.step')
    BRepMesh_IncrementalMesh(shape, 0.05, False, 0.3, True); StlAPI_Writer().Write(shape, f'{OUT}/{name}.stl')
    print(name, f'{g.Mass()/1000:.1f} cm3')
if __name__ == '__main__':
    for n, R in enumerate((24.4, 28.0, 34.0), 1):
        tag = f'{R:g}'.replace('.', 'p')
        save(mandrel(R, n), f'bend_mandrel_R{tag}')
        save(channel(R, n), f'bend_channel_R{tag}')
