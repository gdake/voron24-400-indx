"""Contact sheet of every plate's first layer, drawn from the sliced G-code inside each 3MF."""
import zipfile, re, glob, os, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
jobs = []
for f in sorted(glob.glob(f"{OUT}/*.3mf")):
    z = zipfile.ZipFile(f)
    si = z.read("Metadata/slice_info.config").decode()
    times = [int(x) for x in re.findall(r'key="prediction" value="(\d+)"', si)]
    wts = [float(x) for x in re.findall(r'key="weight" value="([\d.]+)"', si)]
    for i, name in enumerate(sorted(n for n in z.namelist() if re.match(r"Metadata/plate_\d+\.gcode$", n))):
        jobs.append((os.path.basename(f)[:-4], i + 1, z.read(name).decode(errors="ignore"), times[i], wts[i]))
cols = 4; rows = (len(jobs) + cols - 1) // cols
fig, axs = plt.subplots(rows, cols, figsize=(4.2 * cols, 4.6 * rows))
for ax in axs.flat: ax.set_axis_off()
for ax, (name, pn, g, t, w) in zip(axs.flat, jobs):
    segs = []; x = y = 0; layer = 0; started = False
    for line in g.splitlines():
        if line.startswith("; CHANGE_LAYER"):
            layer += 1
            if layer > 1: break
        if not line.startswith(("G1", "G0")) or layer < 1: continue
        mx = re.search(r"X([-\d.]+)", line); my = re.search(r"Y([-\d.]+)", line); me = re.search(r"E([-\d.]+)", line)
        nx = float(mx.group(1)) if mx else x; ny = float(my.group(1)) if my else y
        if me and float(me.group(1)) > 0 and line.startswith("G1"):
            segs.append([(x, y), (nx, ny)])
        x, y = nx, ny
    ax.add_collection(LineCollection(segs, linewidths=0.4, colors="#C8102E" if "RED" in name else "#333"))
    ax.add_patch(plt.Rectangle((0, 0), 256, 256, fill=False, ec="#888"))
    ax.set_xlim(-5, 261); ax.set_ylim(-5, 261); ax.set_aspect("equal"); ax.set_axis_on(); ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(f"{name}\nplate {pn}: {t/3600:.1f} h, {w:.0f} g", fontsize=8)
plt.tight_layout(); plt.savefig(f"{OUT}/plates_preview.png", dpi=70)
print(len(jobs), "plates")
