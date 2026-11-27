import trimesh, numpy as np, itertools, json
from scipy.spatial import cKDTree
S='build/skirts400/stl/'; A='/root/cad/skirts/'
new={k:trimesh.load(S+k+'.stl') for k in ['front_skirt_a_400','front_skirt_b_400','side_skirt_a_400_x2','side_skirt_b_400_x2','rear_center_skirt_400']}
# piece: (asm file, candidates, long axis, end ('min'/'max'), end offset, model shift)
P={
 'front_a':('Front_Skirt_A:1__350:1.stl',['front_skirt_a_400','front_skirt_b_400'],0,'min',0,(-75,-75)),
 'front_b':('Front_Skirt_B:1__350_1:1.stl',['front_skirt_a_400','front_skirt_b_400'],0,'max',0,(75,-75)),
 'left_front':('Side_Skirt_B:1__350_3:1.stl',['side_skirt_a_400_x2','side_skirt_b_400_x2'],1,'min',0,(-75,-75)),
 'left_rear':('Side_Skirt_A:1__350_4:1.stl',['side_skirt_a_400_x2','side_skirt_b_400_x2'],1,'max',0,(-75,75)),
 'right_front':('Side_Skirt_A_(1):1__350_5:1.stl',['side_skirt_a_400_x2','side_skirt_b_400_x2'],1,'min',0,(75,-75)),
 'right_rear':('Side_Skirt_B_(1):1__350_6:1.stl',['side_skirt_a_400_x2','side_skirt_b_400_x2'],1,'max',0,(75,75)),
 'rear_center':('Center:1__350_2:1.stl',['rear_center_skirt_400'],0,'min',-25,(0,75)),
}
rots=[]
for perm in itertools.permutations(range(3)):
    for sg in itertools.product([1,-1],repeat=3):
        R=np.zeros((3,3))
        for i,(p,s) in enumerate(zip(perm,sg)): R[i,p]=s
        if np.linalg.det(R)>0: rots.append(R)
out={}
for piece,(af,cands,L,end,off,sh) in P.items():
    a=trimesh.load(A+af); av=a.sample(40000) if hasattr(a,'sample') else a.vertices
    av=np.vstack([av,a.vertices]); T=cKDTree(av)
    amin,amax=av.min(0),av.max(0); best=None
    for c in cands:
        m=new[c]; mv=np.vstack([m.vertices,m.sample(40000)])
        for R in rots:
            q=mv@R.T; qmin,qmax=q.min(0),q.max(0)
            ext=qmax-qmin; aext=amax-amin
            o=[i for i in range(3) if i!=L]
            if any(abs(ext[i]-aext[i])>1.0 for i in o): continue
            t=np.zeros(3)
            for i in o: t[i]=(amin[i]+amax[i])/2-(qmin[i]+qmax[i])/2
            t[L]=(amin[L]+off-qmin[L]) if end=='min' else (amax[L]-qmax[L])
            qq=q+t
            sel=(qq[:,L]<amin[L]+off+50) if end=='min' else (qq[:,L]>amax[L]-50)
            ref=av if off==0 else av-np.eye(3)[L]*0  # same
            d=T.query(qq[sel] - (np.eye(3)[L]*off if off else 0))[0]
            sc=np.mean(d)
            if best is None or sc<best[0]: best=(sc,c,R,t,ext[L])
    sc,c,R,t,ln=best
    M=np.eye(4); M[:3,:3]=R; M[:3,3]=t+np.array([sh[0],sh[1],0])
    out[piece]=dict(stl=c,score=float(sc),length=float(ln),M=M.tolist())
    m=new[c].copy(); m.apply_transform(M); m.export(f'/root/cad/skirts/out_{piece}.stl')
    b=m.bounds; print(f'{piece:12s} {c:24s} score {sc:.3f} len {ln:.1f} bbox {np.round(b,1).tolist()}')
json.dump(out,open('/root/cad/skirts/placement.json','w'),indent=1)
