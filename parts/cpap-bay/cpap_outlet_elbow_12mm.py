# Variant of cpap_bay_mount.py: outlet elbow with a hose spigot for 12 mm ID x 16 mm OD silicone
# (route B, 2026-11-29). Same socket, bend and position as cpap_outlet_elbow; only the hose spigot changes:
# spigot OD 12.8 (slight stretch for grip), ridge OD 13.8, bore 10.0 (was OD 15.0 / ridge 16.2 / bore 11.0).
# Run: python3 cpap_outlet_elbow_12mm.py <this folder>   (needs ref_WS7040-24-v200N_BTT.step there)
import sys, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cpap_bay_mount.py')).read()
rep = [
 ('sp=cyl((RX,RY,ZO+BEND_R),(0,0,1),7.5,SPIG_L)', 'sp=cyl((RX,RY,ZO+BEND_R),(0,0,1),6.4,SPIG_L)'),
 ('barb=cyl((RX,RY,ZO+BEND_R+SPIG_L-6),(0,0,1),8.1,1.5)', 'barb=cyl((RX,RY,ZO+BEND_R+SPIG_L-6),(0,0,1),6.9,1.5)'),
 ('elbow=cut(elbow, cyl((RX,RY,ZO+BEND_R-1),(0,0,1),5.5,SPIG_L+2))', 'elbow=cut(elbow, cyl((RX,RY,ZO+BEND_R-1),(0,0,1),5.0,SPIG_L+2))'),
 ('save(cradle,"cpap_cradle")\n', ''),
 ('save(elbow,"cpap_outlet_elbow")', 'save(elbow,"cpap_outlet_elbow_12mm")'),
 ('save(blower,"cpap_blower_placed_REF",stl=False)\n', ''),
]
for a, b in rep:
    assert a in src, a
    src = src.replace(a, b)
exec(compile(src, 'cpap_bay_mount.py (12 mm variant)', 'exec'))
