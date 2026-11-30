import sys, numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
D="build/zchain/"
def sec(path, origin, normal, drop):
    m=trimesh.load(path); s=m.section(plane_origin=origin, plane_normal=normal)
    out=[]
    if s is None: return out
    for ent in s.entities:
        p=s.vertices[ent.points]; out.append(np.delete(p,drop,axis=1))
    return out
fig,ax=plt.subplots(2,2,figsize=(12,10))
for r,(name,ys) in enumerate((("female",10.9),("male",8.3))):
    v1=D+f"jflo15_end_{name}.stl"; v2=D+f"v2/jflo15_end_{name}_v2.stl"
    a=ax[r,0]
    for p in sec(v1,(0,ys,0),(0,1,0),1): a.plot(p[:,0],p[:,1],"k--",lw=1.2)
    for p in sec(v2,(0,ys,0),(0,1,0),1): a.plot(p[:,0],p[:,1],"-",color="#c0392b",lw=1.6)
    t=np.linspace(0,2*np.pi,200); a.plot(9*np.cos(t),10+9*np.sin(t),":",color="b",lw=0.8)
    a.plot(0,10,"k+",ms=12)
    if name=="male":
        for s in (-1,1):
            ang=np.radians(52); a.plot([0,-10*np.cos(ang)],[10,10+s*10*np.sin(ang)],":",color="g",lw=0.8)
    a.set_aspect("equal"); a.grid(alpha=.3); a.set_xlim(-12,33); a.set_ylim(-22,22)
    a.set_xlabel("x (mm): chain side left, flange right")
    extra="\ngreen dots = notch edges at +-52 deg from the tip" if name=="male" else ""
    a.set_title(f"{name} end, side, through a plate (y={ys})\nred = v2, dashed = v1, blue dots = R9 about the pin{extra}",fontsize=9)
    a=ax[r,1]
    for p in sec(v1,(0,0,-10),(0,0,1),2): a.plot(p[:,0],p[:,1],"k--",lw=1.2)
    for p in sec(v2,(0,0,-10),(0,0,1),2): a.plot(p[:,0],p[:,1],"-",color="#c0392b",lw=1.6)
    a.set_aspect("equal"); a.grid(alpha=.3); a.set_xlim(17,32)
    a.set_xlabel("x (mm): chain side left, flange right")
    a.set_title(f"{name} end, top view, cut through the M5 bolts\nred = v2, dashed = v1",fontsize=9)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=100)
