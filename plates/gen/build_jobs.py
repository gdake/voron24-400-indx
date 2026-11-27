#!/usr/bin/env python3
"""Overnight jobs (8-18 h, one colour each) for the Voron 2.4 400 INDX print list.

Same printer/process/filament presets as build_plates.py. Each job is ONE plate on the P1S
(256x256), so it prints as one send. Parts flagged True in the 4th field get supports
(tree, auto) as a per-object setting; everything else prints without supports.

Usage: python3 build_jobs.py ORCA_APPRUN [job ids]
"""
import json, os, re, shutil, subprocess, sys, tempfile, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_plates import (V, LDO, INDX, DOCK, KAR, BTT, ZC, A3, A13, MAIN, RED, HERE, OUT,
                          rotated, postprocess)

JOBS = [
    ("J1", "Job1_main_FIRST_zchain_dock-fit-test_all-9-docks_INDX-head", MAIN, "process_voron.json", [
        (f"{V}/Tools/pulley_jig.stl", 1, 0, False),
        (f"{KAR}/Z_Chain_Mount/INDX - Z_Chain_Mount.stl", 1, 0, False),
        (f"{ZC}/jflo15_end_female.stl", 1, ("y", 90), False),
        (f"{ZC}/jflo15_end_male.stl", 1, ("y", 90), False),
        (f"{DOCK}/dock_2020_1x.stl", 9, 0, False),  # all 8 + 1 spare (3 for the fit test)
        (f"{DOCK}/magnet_jig_top_1x.stl", 1, 0, False),
        (f"{DOCK}/magnet_jig_bottom_1x.stl", 1, 0, False),
        (f"{INDX}/INDX_Dock_calibration_tool.stl", 1, 0, False),
        (f"{A3}/dock_spacing_strip_test_3dock_pitch41.stl", 1, 90, False),
        (f"{A3}/dock_spacing_strip_test_3dock_pitch42.stl", 1, 90, False),
        (f"{A3}/dock_spacing_strip_test_3dock_pitch44.stl", 1, 90, False),
        (f"{INDX}/INDX_CPAP_Duct_Left.stl", 1, 0, False),
        (f"{INDX}/INDX_CPAP_Duct_Right.stl", 1, 0, False),
        (f"{INDX}/INDX_CPAP_Duct_Top.stl", 1, 0, False),
        (f"{INDX}/INDX_Part_Cooling_Interface_left.stl", 1, 0, False),
        (f"{INDX}/INDX_Part_Cooling_Interface_right.stl", 1, 0, False),
        (f"{INDX}/INDX_Beacon_Cartographer_Mount.stl", 1, 0, False),
    ]),
    ("R1", "Job2_RED_all-accent-parts", RED, "process_voron.json", [
        (f"{LDO}/[a]_cable_cover.stl", 1, 0, False),
        (f"{LDO}/[a]_cable_anchor_x6.stl", 6, 0, False),
        (f"{DOCK}/[a]_spring_lid_1x.stl", 9, 0, False),
        (f"{DOCK}/[a]_magnet_holder_1x.stl", 9, 0, False),
        (f"{V}/Skirts/[a]_belt_guard_a_x2.stl", 2, 0, False),
        (f"{V}/Skirts/[a]_belt_guard_b_x2.stl", 2, 0, False),
        (f"{V}/Skirts/[a]_fan_grill_a_x2.stl", 2, 0, False),
        (f"{V}/Skirts/[a]_fan_grill_b_x2.stl", 2, 0, False),
        (f"{V}/Skirts/[a]_fan_grill_retainer_x2.stl", 2, 0, False),
        (f"{V}/Skirts/[a]_keystone_blank_insert.stl", 1, 0, False),
        (f"{BTT}/[a]_exhaust_housing_insert_thread.stl", 1, 0, False),
        (f"{BTT}/4.25mm [a]_exhaust_housing_filament_insert_plug.stl", 1, 0, False),
    ]),
    ("J3", "Job3_main_doors_docks_BTT-hood_z-belt-covers", MAIN, "process_voron.json", [
        (f"{V}/Panel_Mounting/Front_Doors/door_hinge_x6.stl", 6, 0, False),
        (f"{V}/Panel_Mounting/Front_Doors/handle_a_x2.stl", 2, 0, False),
        (f"{V}/Panel_Mounting/Front_Doors/handle_b_x2.stl", 2, 0, False),
        (f"{V}/Panel_Mounting/Front_Doors/latch_x2.stl", 2, 0, False),
        (f"{V}/Skirts/keystone_panel.stl", 1, 0, False),
        (f"{DOCK}/dock_2020_1x.stl", 6, 0, False),
        (f"{V}/Panel_Mounting/z_belt_cover_a_x2.stl", 2, 0, False),
        (f"{V}/Panel_Mounting/z_belt_cover_b_x2.stl", 2, 0, False),
        (f"{BTT}/exhaust_filter_housing closed v3.step.stl", 1, 0, False),
        (f"{BTT}/blower hose adaptor.stl", 1, 0, False),
        (f"{BTT}/cpap_wiring_insert.stl", 1, 0, False),
        (f"{BTT}/ptfe collet.stl", 1, 0, False),
        (f"{BTT}/back plate.stl", 1, 0, False),
        (f"{BTT}/mounting bracket.stl", 1, 0, False),
        (f"{BTT}/grill closed.stl", 1, 0, False),
        (f"{BTT}/filter adaptor.stl", 1, 0, False),
    ]),
    ("J4", "Job4_main_LAST_exhaust-port_TREE-SUPPORTS", MAIN, "process_exhaust_port.json", [
        (f"{A13}/exhaust_port_120mm_4in.stl", 1, 0, False),
        (f"{A13}/exhaust_port_inner_clamp_ring.stl", 1, 90, False),
    ]),
]


def orca(orca_bin, args):
    return subprocess.run([orca_bin] + args, capture_output=True, text=True, timeout=3600)


def add_object_supports(path3mf, names):
    tmp = path3mf + ".tmp"
    with zipfile.ZipFile(path3mf) as zi, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zo:
        for item in zi.infolist():
            data = zi.read(item.filename)
            if item.filename == "Metadata/model_settings.config":
                s = data.decode()
                for n in names:
                    s = re.sub(r'(<object id="\d+"[^>]*>\s*<metadata key="name" value="%s"/>\s*<metadata key="extruder" value="1"/>)' % re.escape(n),
                               r'\1\n    <metadata key="enable_support" value="1"/>\n    <metadata key="support_type" value="tree(auto)"/>', s)
                data = s.encode()
            zo.writestr(item, data)
    os.replace(tmp, path3mf)


def build(orca_bin, job):
    jid, name, colour, proc, parts = job
    tmp = tempfile.mkdtemp()
    files, sup = [], set()
    for k, (stl, n, rot, s) in enumerate(parts):
        src = rotated(stl, rot, tmp, k)
        files += [src] * n
        if s:
            sup.add(os.path.basename(src))
    a, b = os.path.join(tmp, "a"), os.path.join(tmp, "b")
    os.makedirs(a); os.makedirs(b)
    fn = f"{name}.3mf"
    common = ["--load-settings", f"{HERE}/printer_P1S.json;{HERE}/{proc}",
              "--load-filaments", f"{HERE}/filament_ABS.json"]
    # 1) arrange only
    orca(orca_bin, common + ["--arrange", "1", "--avoid-extrusion-cali-region", "--outputdir", a, "--export-3mf", fn] + files)
    arranged = os.path.join(a, fn)
    info = {"id": jid, "file": fn, "objects": len(files)}
    if not os.path.exists(arranged):
        info.update(ok=False, error="arrange failed")
        return info
    if sup:
        add_object_supports(arranged, sup)
    # 2) slice the arranged project (keeps per-object settings)
    r = orca(orca_bin, (["--no-check"] if os.environ.get("NOCHECK") else []) + ["--slice", "0", "--export-statistics", "--outputdir", b, "--export-3mf", fn, arranged])
    res = json.load(open(os.path.join(b, "result.json")))
    ok = res.get("return_code") == 0 and os.path.exists(os.path.join(b, fn))
    info.update(ok=ok, error=res.get("error_string"),
                warnings=[p.get("warning_message") for p in (res.get("sliced_plates") or []) if p.get("warning_message")])
    if ok:
        postprocess(os.path.join(b, fn), colour)
        shutil.copy(os.path.join(b, fn), os.path.join(OUT, fn))
        si = zipfile.ZipFile(os.path.join(OUT, fn)).read("Metadata/slice_info.config").decode()
        info["plates"] = len(re.findall(r"<plate>", si))
        info["hours"] = [round(int(x) / 3600, 1) for x in re.findall(r'key="prediction" value="(\d+)"', si)]
        info["grams"] = [float(x) for x in re.findall(r'key="weight" value="([\d.]+)"', si)]
        info["support_used"] = re.findall(r'key="support_used" value="(\w+)"', si)
    else:
        info["stderr"] = (r.stdout + r.stderr)[-800:]
    shutil.rmtree(tmp, ignore_errors=True)
    return info


if __name__ == "__main__":
    want = set(sys.argv[2:])
    for j in JOBS:
        if want and j[0] not in want:
            continue
        print(json.dumps(build(sys.argv[1], j)), flush=True)
