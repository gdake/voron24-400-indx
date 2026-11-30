#!/usr/bin/env python3
"""Build sliced OrcaSlicer 2.5.2 project files (.3mf) for the Voron 2.4 400 INDX print list.

Printer: Bambu Lab P1S 0.4 (E3D ObXidian HF), Textured PEI, ABS.
Voron settings: 0.2 mm layers, 4 walls, 5 top / 5 bottom, 40% grid infill.
Filament: Bambu ABS @BBL P1S 0.4 nozzle with XY shrinkage 98.8% (the builder's cube), Z 100%.
Flow ratio (0.95) and max volumetric speed (16 mm3/s) are Bambu defaults = PLACEHOLDERS
until the builder's Orca calibrations are done.

Usage: python3 build_plates.py ORCA_APPRUN [plate_id ...]
"""
import json, os, subprocess, sys, zipfile, shutil, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
PF = "."
V = f"{PF}/build-docs/01-Voron-2.4R2/STLs"
LDO = f"{PF}/build-docs/04-LDO-CNC-AWD/Voron-V2.4r2/STL"
INDX = f"{PF}/build-docs/02-Bondtech-INDX/Official-INDX-wiki-repo/CAD/STL"
DOCK = f"{PF}/build-docs/02-Bondtech-INDX/Official-INDX-wiki-repo/community/1_printer_agnostic/2020-dock"
KAR = f"{PF}/build-docs/02-Bondtech-INDX/Voron-2.4-conversion-karasgit"
BTT = f"{PF}/build-docs/12-CPAP-BTT-Universal-Turbo-Kit/3D Model/Voron2.4&Trident/exhuast parts/Voron-Exhaust-UTK-without-fan"
ZC = f"{PF}/build/zchain"
A3 = f"{PF}/build/A3/cad"
A13 = f"{PF}/build/A13/exhaust-port"

MAIN = "#4D4D4D"   # main colour not chosen yet (placeholder grey)
RED = "#C8102E"    # accent colour (the builder: red)

# Each plate: id, file name, colour, supports?, [(stl, copies, rotate_x)]
PLATES = [
    ("S1-3a", "S1-S3_main_pulley-jig_zchain", MAIN, False, [
        (f"{V}/Tools/pulley_jig.stl", 1, 0),
        (f"{KAR}/Z_Chain_Mount/INDX - Z_Chain_Mount.stl", 1, 0),
        (f"{ZC}/jflo15_end_female.stl", 1, ("y", 90)),
        (f"{ZC}/jflo15_end_male.stl", 1, ("y", 90)),
    ]),
    ("S3b", "S3_RED_LDO-cable-cover-anchors", RED, False, [
        (f"{LDO}/[a]_cable_cover.stl", 1, 0),
        (f"{LDO}/[a]_cable_anchor_x6.stl", 6, 0),
    ]),
    ("S4a", "S4_main_panel-clips-4mm_bottom-panel", MAIN, False, [
        (f"{V}/Panel_Mounting/corner_panel_clip_4mm_x8.stl", 8, 0),
        (f"{V}/Panel_Mounting/midspan_panel_clip_4mm_x7.stl", 11, 0),  # 7 stock + 4 extra for the 400 (the builder 2026-11-25)
        (f"{V}/Panel_Mounting/bottom_panel_clip_x4.stl", 4, 0),
        (f"{V}/Panel_Mounting/bottom_panel_hinge_x2.stl", 2, 0),
    ]),
    ("S4b4", "S4_main_deck-supports-4mm", MAIN, False, [
        (f"{V}/Panel_Mounting/deck_support_4mm_x8.stl", 8, 0),
    ]),
    ("S5a", "S5_main_doors_keystone", MAIN, False, [
        (f"{V}/Panel_Mounting/Front_Doors/door_hinge_x6.stl", 6, 0),
        (f"{V}/Panel_Mounting/Front_Doors/handle_a_x2.stl", 2, 0),
        (f"{V}/Panel_Mounting/Front_Doors/handle_b_x2.stl", 2, 0),
        (f"{V}/Panel_Mounting/Front_Doors/latch_x2.stl", 2, 0),
        (f"{V}/Skirts/keystone_panel.stl", 1, 0),
    ]),
    ("S5b", "S5_RED_belt-guards_fan-grills_keystone-insert", RED, False, [
        (f"{V}/Skirts/[a]_belt_guard_a_x2.stl", 2, 0),
        (f"{V}/Skirts/[a]_belt_guard_b_x2.stl", 2, 0),
        (f"{V}/Skirts/[a]_fan_grill_a_x2.stl", 2, 0),
        (f"{V}/Skirts/[a]_fan_grill_b_x2.stl", 2, 0),
        (f"{V}/Skirts/[a]_fan_grill_retainer_x2.stl", 2, 0),
        (f"{V}/Skirts/[a]_keystone_blank_insert.stl", 1, 0),
    ]),
    ("S5c", "S5_main_z-belt-covers", MAIN, False, [
        (f"{V}/Panel_Mounting/z_belt_cover_a_x2.stl", 2, 0),
        (f"{V}/Panel_Mounting/z_belt_cover_b_x2.stl", 2, 0),
    ]),
    ("S5d1", "S5_main_BTT-CPAP-exhaust-hood_1-housing", MAIN, False, [
        (f"{BTT}/exhaust_filter_housing closed v3.step.stl", 1, 0),
        (f"{BTT}/blower hose adaptor.stl", 1, 0),
        (f"{BTT}/cpap_wiring_insert.stl", 1, 0),
        (f"{BTT}/ptfe collet.stl", 1, 0),
    ]),
    ("S5d2", "S5_main_BTT-CPAP-exhaust-hood_2-plate-bracket-grill", MAIN, False, [
        (f"{BTT}/back plate.stl", 1, 0),
        (f"{BTT}/mounting bracket.stl", 1, 0),
        (f"{BTT}/grill closed.stl", 1, 0),
        (f"{BTT}/filter adaptor.stl", 1, 0),
    ]),
    ("S5e", "S5_RED_BTT-hood-inserts", RED, False, [
        (f"{BTT}/[a]_exhaust_housing_insert_thread.stl", 1, 0),
        (f"{BTT}/4.25mm [a]_exhaust_housing_filament_insert_plug.stl", 1, 0),
    ]),
    ("S5f", "S5_main_exhaust-port-120mm-4in_TREE-SUPPORTS", MAIN, "process_exhaust_port.json", [
        (f"{A13}/exhaust_port_120mm_4in.stl", 1, 0),
        (f"{A13}/exhaust_port_inner_clamp_ring.stl", 1, 90),
    ]),
    ("S6a", "S6_main_DOCK-FIT-TEST_3-docks_jigs", MAIN, False, [
        (f"{DOCK}/dock_2020_1x.stl", 3, 0),
        (f"{DOCK}/magnet_jig_top_1x.stl", 1, 0),
        (f"{DOCK}/magnet_jig_bottom_1x.stl", 1, 0),
        (f"{INDX}/INDX_Dock_calibration_tool.stl", 1, 0),
    ]),
    ("S6a2", "S6_main_DOCK-FIT-TEST_spacing-strips_TREE-SUPPORTS", MAIN, True, [
        (f"{A3}/dock_spacing_strip_test_3dock_pitch41.stl", 1, 0),
        (f"{A3}/dock_spacing_strip_test_3dock_pitch42.stl", 1, 0),
        (f"{A3}/dock_spacing_strip_test_3dock_pitch44.stl", 1, 0),
    ]),
    ("S6b", "S6_RED_DOCK-FIT-TEST_3-spring-lids_3-magnet-holders", RED, False, [
        (f"{DOCK}/[a]_spring_lid_1x.stl", 3, 0),
        (f"{DOCK}/[a]_magnet_holder_1x.stl", 3, 0),
    ]),
    ("S6c", "S6_main_INDX-CPAP-ducts_cooling-clips_Beacon-mount", MAIN, False, [
        (f"{INDX}/INDX_CPAP_Duct_Left.stl", 1, 0),
        (f"{INDX}/INDX_CPAP_Duct_Right.stl", 1, 0),
        (f"{INDX}/INDX_CPAP_Duct_Top.stl", 1, 0),
        (f"{INDX}/INDX_Part_Cooling_Interface_left.stl", 1, 0),
        (f"{INDX}/INDX_Part_Cooling_Interface_right.stl", 1, 0),
        (f"{INDX}/INDX_Beacon_Cartographer_Mount.stl", 1, 0),
    ]),
    ("S6d", "S6_main_docks-remaining-6", MAIN, False, [
        (f"{DOCK}/dock_2020_1x.stl", 6, 0),
    ]),
    ("S6e", "S6_RED_docks-remaining-6-spring-lids_6-magnet-holders", RED, False, [
        (f"{DOCK}/[a]_spring_lid_1x.stl", 6, 0),
        (f"{DOCK}/[a]_magnet_holder_1x.stl", 6, 0),
    ]),
]

INHERITS = ["0.20mm Standard @BBL X1C", "Bambu ABS @BBL P1S 0.4 nozzle", "Bambu Lab P1S 0.4 nozzle"]


def rotated(path, rot, tmp, k):
    """rot = degrees about X, or (axis, degrees)."""
    import trimesh
    axis, deg = rot if isinstance(rot, tuple) else ("x", rot)
    vec = {"x": [1, 0, 0], "y": [0, 1, 0], "z": [0, 0, 1]}[axis]
    m = trimesh.load(path, force="mesh")
    if deg:
        m.apply_transform(trimesh.transformations.rotation_matrix(deg * 3.14159265 / 180, vec))
    # recentre on the origin, sitting on z=0 (some source STLs sit metres away)
    lo, hi = m.bounds
    m.apply_translation([-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]])
    out = os.path.join(tmp, f"{k:02d}", os.path.basename(path))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    m.export(out)
    return out


def postprocess(path3mf, colour):
    """Tie presets to the builder's system presets and set the plate colour."""
    tmp = path3mf + ".tmp"
    with zipfile.ZipFile(path3mf) as zi, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zo:
        for item in zi.infolist():
            data = zi.read(item.filename)
            if item.filename == "Metadata/project_settings.config":
                d = json.loads(data)
                d["inherits_group"] = INHERITS
                d["filament_colour"] = [colour]
                data = json.dumps(d, indent=4).encode()
            zo.writestr(item, data)
    os.replace(tmp, path3mf)


def build(orca, plate):
    pid, name, colour, supports, parts = plate
    tmp = tempfile.mkdtemp()
    files = []
    for k, (stl, n, rx) in enumerate(parts):
        src = rotated(stl, rx, tmp, k)
        files += [src] * n
    proc = supports if isinstance(supports, str) else ("process_voron_supports.json" if supports else "process_voron.json")
    outdir = os.path.join(tmp, "out")
    os.makedirs(outdir)
    fn = f"{name}.3mf"
    cmd = [orca, "--load-settings", f"{HERE}/printer_P1S.json;{HERE}/{proc}",
           "--load-filaments", f"{HERE}/filament_ABS.json",
           "--arrange", "1", "--avoid-extrusion-cali-region", "--slice", "0", "--export-statistics",
           "--outputdir", outdir, "--export-3mf", fn] + files
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
    res = json.load(open(os.path.join(outdir, "result.json")))
    ok = res.get("return_code") == 0 and os.path.exists(os.path.join(outdir, fn))
    info = {"id": pid, "file": fn, "ok": ok, "error": res.get("error_string"),
            "plates": res.get("sliced_plates"), "objects": len(files)}
    if ok:
        postprocess(os.path.join(outdir, fn), colour)
        shutil.copy(os.path.join(outdir, fn), os.path.join(OUT, fn))
        with zipfile.ZipFile(os.path.join(OUT, fn)) as z:
            si = z.read("Metadata/slice_info.config").decode()
        import re
        info["plates_in_file"] = len(re.findall(r"<plate>", si))
        info["time_s"] = [int(x) for x in re.findall(r'key="prediction" value="(\d+)"', si)]
        info["weight_g"] = [float(x) for x in re.findall(r'key="weight" value="([\d.]+)"', si)]
        info["outside"] = re.findall(r'key="outside" value="(\w+)"', si)
        info["support_used"] = re.findall(r'key="support_used" value="(\w+)"', si)
    else:
        info["stderr"] = (r.stdout + r.stderr)[-1500:]
    shutil.rmtree(tmp, ignore_errors=True)
    return info


if __name__ == "__main__":
    orca = sys.argv[1]
    want = set(sys.argv[2:])
    results = []
    for p in PLATES:
        if want and p[0] not in want:
            continue
        i = build(orca, p)
        print(json.dumps(i), flush=True)
        results.append(i)
    json.dump(results, open(os.path.join(HERE, "last_run.json"), "w"), indent=1)
