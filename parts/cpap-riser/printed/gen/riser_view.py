import trimesh, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
D='build/A13/cpap-riser/printed/'
L=trimesh.load(D+'riser_elbow_left_half.stl'); Rr=trimesh.load(D+'riser_elbow_right_half.stl')
segs=[trimesh.load(D+n+'.stl') for n in ['riser_seg1_base_deck-flange','riser_seg2_middle','riser_seg3_top']]
fig,axs=plt.subplots(1,2,figsize=(15,9),gridspec_kw={'width_ratios':[1.25,1]})
def sec(ax,m,x,col):
    s=m.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
    if s is None: return
    p,_=s.to_2D(to_2D=np.array([[0,1,0,0],[0,0,1,0],[1,0,0,-x],[0,0,0,1]]))
    for poly in p.polygons_full:
        ax.add_patch(Polygon(np.array(poly.exterior.coords),fc=col,ec='k',lw=0.6))
        for h in poly.interiors: ax.add_patch(Polygon(np.array(h.coords),fc='white',ec='k',lw=0.6))
for ax,(z0,z1,y0,y1,title) in zip(axs,[(480,575,-40,45,'Top: split elbow, section on the split line (X = riser axis)'),(-45,180,-40,45,'Bottom: base segment and first joint')]):
    for m in [Rr]+segs: sec(ax,m,0.5,'#f2a65a')
    # environment (printer Y local = printerY-481.45)
    env=[(-36.55,-16.55,449.5,469.5,'X beam at max (top Z 469.5)'),(16.55,36.55,449.8,469.8,'rear gantry extrusion at max'),
         (20.55,40.55,551.9,571.9,'top rear 2020'),(-60,60,571.9,575.9,'top panel'),(40.55,44.75,480,575,'back panel')]
    for a,b,c,d,n in env:
        ax.add_patch(Rectangle((a,c),b-a,d-c,fc='#bbbbbb',ec='#555',alpha=0.6)); ax.text((a+b)/2,(c+d)/2,n,ha='center',va='center',fontsize=7)
    # head swept envelope (rear limit) at Y max
    ax.add_patch(Polygon([[-60,400],[-20.85,400],[-20.85,535],[-28.75,535],[-28.75,571.9],[-60,571.9]],fc='#7fb3d5',ec='#1f618d',alpha=0.4))
    ax.text(-45,520,'INDX head\n(swept, at\nrear-most Y)',fontsize=8,ha='center')
    ax.add_patch(Rectangle((20.55,-58.1),20,20,fc='#bbbbbb',ec='#555',alpha=0.6)); ax.text(30.5,-48,'rear bottom\n2020',fontsize=7,ha='center')
    ax.add_patch(Rectangle((-60,-42.4),75.5,4.3,fc='#d5d8dc',ec='#555')); ax.text(-35,-41,'coroplast deck',fontsize=7)
    ax.set_xlim(y0,y1); ax.set_ylim(z0,z1); ax.set_aspect('equal'); ax.set_title(title,fontsize=10)
    ax.set_xlabel('printer Y - 481.45 (mm, rear is right)'); ax.set_ylabel('printer Z (mm)'); ax.grid(alpha=0.3)
axs[0].annotate('hose exits forward\nover R4 bell lip',xy=(-25,552),xytext=(-38,500),fontsize=8,arrowprops=dict(arrowstyle='->'))
axs[0].annotate('M5 into 2020\nbottom slot',xy=(30.55,546),xytext=(24,515),fontsize=8,arrowprops=dict(arrowstyle='->'))
axs[0].annotate('tube top (5 mm\nadjust each way)',xy=(0,524),xytext=(-15,495),fontsize=8,arrowprops=dict(arrowstyle='->'))
axs[1].annotate('R3.5 rounded inlet',xy=(-11,-36),xytext=(-38,-20),fontsize=8,arrowprops=dict(arrowstyle='->'))
axs[1].annotate('lap joint',xy=(12,157),xytext=(20,120),fontsize=8,arrowprops=dict(arrowstyle='->'))
plt.tight_layout(); plt.savefig(D+'riser_printed_section.png',dpi=110)
# iso render of parts exploded
sc=trimesh.Scene()
for m,c,off in [(L,[230,120,60,255],[-12,0,0]),(Rr,[240,170,90,255],[12,0,0])]+[(s,[240,170,90,255],[0,0,0]) for s in segs]:
    mm=m.copy(); mm.apply_translation(off); mm.visual.face_colors=c; sc.add_geometry(mm)
