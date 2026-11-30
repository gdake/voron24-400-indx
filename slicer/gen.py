#!/usr/bin/env python3
"""Generate OrcaSlicer 2.5.2 user presets for the builder's Voron 2.4 400 + Bondtech INDX (8 or 9 docked tools)."""
import json, os, sys, shutil, zipfile

LIB = sys.argv[1]   # OrcaSlicer resources/profiles dir (v2.5.2)
OUT = sys.argv[2]   # output dir

VERSION = "2.5.2.0"
TAG = "@INDX"
PRINTERS = {8: "Voron 2.4 400 INDX 8T", 9: "Voron 2.4 400 INDX 9T"}
COND_ANY = 'printer_notes=~/.*Bondtech INDX.*/'
COND_9T = 'printer_notes=~/.*Bondtech INDX, 9 docked tools.*/'

# ---- Tool map (the builder to confirm) -----------------------------------------
# FINAL tool order (the builder, 2026-11-24). Tool numbers stay the same whether 8 or 9 docks fit, so filament/tool assignments never shift.
TOOLS = [  # (Tn, nozzle, label, colour, min_layer, max_layer)
    (0, 0.4,  "0.4 CHT",          "#E6194B", 0.08, 0.28),
    (1, 0.4,  "0.4 CHT",          "#3CB44B", 0.08, 0.28),
    (2, 0.4,  "0.4 CHT",          "#4363D8", 0.08, 0.28),
    (3, 0.4,  "0.4 CHT",          "#FFE119", 0.08, 0.28),
    (4, 0.4,  "0.4 CHT",          "#F58231", 0.08, 0.28),
    (5, 1.0,  "1.0 CHT high flow", "#F032E6", 0.25, 0.70),
    (6, 0.4,  "0.4 std (flex)",   "#BFEF45", 0.08, 0.28),
    (7, 0.25, "0.25 std (detail)", "#FABED4", 0.06, 0.18),
    (8, 0.6,  "0.6 CHT",          "#42D4F4", 0.12, 0.42),   # 9-dock printer only
]
ALL_TOOLS = TOOLS
def fmt(x):
    return ("%g" % x)

def make_printer(count):
    TOOLS = ALL_TOOLS[:count]
    N = count
    PRINTER = PRINTERS[count]
    def rep(v):
        return [str(v)] * N



    # ---- Printer --------------------------------------------------------------
    used_list = "".join("{if is_extruder_used[%d]}%d,{endif}" % (i, i) for i in range(N))

    start_gcode = "\n".join([
        "; ---- Voron 2.4 400 + Bondtech INDX (8 or 9 docked tools) ----",
        "; PRINT_START picks TOOL first, then heats (INDX rule). Contract documented in A11 README for A8.",
        "SET_PRINT_STATS_INFO TOTAL_LAYER=[total_layer_count]",
        "PRINT_START BED=[bed_temperature_initial_layer_single] TOOL=[initial_tool] TOOL_TEMP={first_layer_temperature[initial_tool]} "
        "CHAMBER=[overall_chamber_temperature] MATERIAL={filament_type[initial_tool]} TOOLS_USED=" + used_list,
        "G90 ; absolute XYZ",
        "M83 ; relative E (required by the prime tower)",
        "",
    ])

    change_gcode = "\n".join([
        "; INDX tool change T[previous_extruder] -> T[next_extruder] (layer [layer_num])",
        "CHANGE_TOOL TOOL={next_extruder} TEMP={new_filament_temp}",
        "M400",
        "",
    ])

    layer_change = ";AFTER_LAYER_CHANGE\n;[layer_z]\nSET_PRINT_STATS_INFO CURRENT_LAYER={layer_num + 1}\n"

    printer = {
        "type": "machine",
        "name": PRINTER,
        "inherits": "Voron 2.4 350 0.4 nozzle",
        "from": "User",
        "instantiation": "true",
        "version": VERSION,
        "printer_settings_id": PRINTER,
        "printer_notes": "Voron 2.4 R2 400 + Bondtech INDX, %d docked tools. " % count
                         + "; ".join("T%d=%s" % (t[0], t[2]) for t in TOOLS)
                         + ". Generated for OrcaSlicer 2.5.2 (task A11).",
        # PLACEHOLDERS: real printable area/height depend on the rear dock rail (A3) and Z travel.
        "printable_area": ["0x0", "400x0", "400x400", "0x400"],
        "printable_height": "350",
        "gcode_flavor": "klipper",
        "single_extruder_multi_material": "0",
        "use_relative_e_distances": "1",
        "bed_temperature_formula": "by_highest_temp",
        # Without these the CLI/GUI fall back to the Cool Plate temps (BED=35 for PLA). the builder to confirm his plate.
        "support_multi_bed_types": "1",
        "default_bed_type": "Textured PEI Plate",  # confirmed by the builder 2026-11-26
        "wipe_tower_type": "type2",
        "purge_in_prime_tower": "0",
        "wait_for_temp_on_wipe_tower": "0",
        "tool_change_on_wipe_tower": "0",
        "enable_pre_heating": "0",
        "manual_filament_change": "0",
        "machine_tool_change_time": "14",
        "machine_load_filament_time": "0",
        "machine_unload_filament_time": "0",
        "machine_pause_gcode": "PAUSE",
        "machine_start_gcode": start_gcode,
        "machine_end_gcode": "PRINT_END\n",
        "change_filament_gcode": change_gcode,
        "layer_change_gcode": layer_change,
        "thumbnails": "48x48/PNG,300x300/PNG",
        "default_print_profile": "0.20mm Standard " + TAG,
        # per-tool arrays
        "nozzle_diameter": [fmt(t[1]) for t in TOOLS],
        "min_layer_height": [fmt(t[4]) for t in TOOLS],
        "max_layer_height": [fmt(t[5]) for t in TOOLS],
        "extruder_colour": [t[3] for t in TOOLS],
        "extruder_offset": rep("0x0"),   # INDX applies tool offsets in firmware (SET_GCODE_OFFSET); keep 0 here
        "default_filament_profile": rep("Bambu PLA Basic " + TAG),
        "extruder_type": rep("Direct Drive"),
        "default_nozzle_volume_type": rep("Standard"),
        "extruder_variant_list": rep("Direct Drive Standard"),
        "printer_extruder_variant": rep("Direct Drive Standard"),
        "printer_extruder_id": [str(i + 1) for i in range(N)],
        "nozzle_type": rep("undefine"),
        "retraction_length": rep(0.8),
        "retract_length_toolchange": rep(0),          # INDX macros do their own filament moves
        "retract_restart_extra": rep(0),
        "retract_restart_extra_toolchange": rep(0),
        "retraction_speed": rep(35),
        "deretraction_speed": rep(30),
        "retraction_minimum_travel": rep(1),
        "retract_before_wipe": rep("70%"),
        "retract_after_wipe": rep("0%"),
        "retract_when_changing_layer": rep(1),
        "retract_lift_above": rep(0),
        "retract_lift_below": rep(0),
        "retract_lift_enforce": rep("All Surfaces"),
        "wipe": rep(1),
        "wipe_distance": rep(1),
        "z_hop": rep(0.4),
        "z_hop_types": rep("Slope Lift"),
        "travel_slope": rep(3),
        "long_retractions_when_cut": rep(0),
        "retraction_distances_when_cut": rep(18),
    }

    return printer

# ---- Processes ------------------------------------------------------------
pct_widths = {
    "line_width": "112%",
    "outer_wall_line_width": "100%",
    "inner_wall_line_width": "112%",
    "top_surface_line_width": "100%",
    "sparse_infill_line_width": "112%",
    "internal_solid_infill_line_width": "105%",
    "support_line_width": "100%",
    "initial_layer_line_width": "120%",
    # 0 = follow internal solid infill width per tool. Orca checks a % bridge width against the LARGEST
    # nozzle but caps it at the SMALLEST, so with 1.0 + 0.25 tools any % value is rejected.
    "bridge_line_width": "0",
}
tower = {
    "enable_prime_tower": "1",
    "prime_tower_width": "30",
    "prime_volume": "15",
    "prime_tower_brim_width": "3",
    "enable_tower_interface_features": "0",
    "wipe_tower_no_sparse_layers": "0",
    "ooze_prevention": "0",
    "single_extruder_multi_material_priming": "0",
    "flush_into_infill": "0",
    "flush_into_objects": "0",
    "flush_into_support": "0",
}
PROCESSES = [
    # name, inherits, layer, first layer, note
    ("0.20mm Standard", "0.20mm Standard @Voron", 0.20, 0.20,
     "Everyday multi-material with any mix of the 0.4 / 0.6 / 1.0 tools."),
    ("0.12mm Detail (0.25 tool)", "0.12mm Fine @Voron", 0.12, 0.16,
     "Use whenever T7 (0.25) is in the job; layer height is capped by the smallest nozzle."),
    ("0.28mm Draft", "0.28mm Extra Draft @Voron", 0.28, 0.25,
     "Fast multi-material, 0.4 tools and larger only."),
    ("0.30mm Standard (0.6 tool only)", "0.30mm Standard 0.6 nozzle @Voron", 0.30, 0.30,
     "Single-tool jobs on T8 (0.6), 9-dock printer only."),
    ("0.50mm Standard (1.0 tool only)", "0.50mm Standard 1.0 nozzle @Voron", 0.50, 0.40,
     "Single-tool jobs on T5 (1.0 high flow)."),
]
processes = []
for name, base, lh, flh, note in PROCESSES:
    # Match by printer_notes, not by name: Orca's CLI checks compatible_printers against the printer's
    # system parent ("Voron 2.4 350 0.4 nozzle"), so a name list fails there. A condition works in both.
    cond = COND_9T if "0.6 tool" in name else COND_ANY
    full = "%s %s" % (name, TAG)
    p = {
        "type": "process",
        "name": full,
        "inherits": base,
        "from": "User",
        "instantiation": "true",
        "version": VERSION,
        "print_settings_id": full,
        "compatible_printers": [],
        "compatible_printers_condition": cond,
        "layer_height": fmt(lh),
        "initial_layer_print_height": fmt(flh),
        "notes": note,
    }
    p.update(pct_widths)
    p.update(tower)
    processes.append(p)

# ---- Filaments ------------------------------------------------------------
lib = {}
for root, _, fs in os.walk(os.path.join(LIB, "OrcaFilamentLibrary")):
    for f in fs:
        if f.endswith(".json"):
            d = json.load(open(os.path.join(root, f)))
            if "name" in d:
                lib[d["name"]] = d

def resolved(name):
    chain = []
    n = name
    while n in lib:
        chain.append(lib[n]); n = lib[n].get("inherits")
    r = {}
    for d in reversed(chain):
        r.update(d)
    return r

# chamber guidance (passive soak target, passed to PRINT_START as CHAMBER=). See README.
CHAMBER = {"PLA": 0, "PETG": 0, "PCTG": 0, "TPU": 0, "ABS": 45, "ASA": 45, "PC": 50, "PA": 45}
FILAMENTS = [
    "Bambu PLA Basic @System", "Bambu PLA Matte @System", "Bambu PETG HF @System",
    "Bambu ABS @System", "Bambu ASA @System", "Bambu PC @System", "Bambu TPU 95A @System",
    "eSUN PLA+ @System", "eSUN PETG @System",
    "Generic PLA @System", "Generic PETG @System", "Generic ABS @System", "Generic ASA @System",
    "Generic PC @System", "Generic PA @System", "Generic TPU @System",
]
CAP = 300
BED_CAP = 120  # bed thermal fuse is 150C (the builder, 2026-11-28); heater_bed max 120C
filaments = []
for base in FILAMENTS:
    r = resolved(base)
    ftype = r["filament_type"][0]
    short = base.replace(" @System", "")
    full = "%s %s" % (short, TAG)
    def capped(key):
        vals = r[key]
        return [str(min(int(float(v)), CAP)) for v in vals]
    nt = capped("nozzle_temperature")
    f = {
        "type": "filament",
        "name": full,
        "inherits": base,
        "from": "User",
        "instantiation": "true",
        "version": VERSION,
        "filament_settings_id": [full],
        "compatible_printers": [],
        "compatible_printers_condition": COND_ANY,
        "nozzle_temperature": nt,
        "nozzle_temperature_initial_layer": capped("nozzle_temperature_initial_layer"),
        "nozzle_temperature_range_high": capped("nozzle_temperature_range_high"),
        # Wiki: a real value here stops tower-interface layers jumping to the filament's max temp.
        "filament_tower_interface_print_temp": [nt[0]],
        "idle_temperature": ["0"],           # passive tools cannot be preheated / held at standby
        "chamber_temperature": [str(CHAMBER.get(ftype, 0))],
        "activate_chamber_temp_control": ["0"],  # no chamber heater; PRINT_START soaks to CHAMBER=
    }
    for k, v in r.items():
        if k.endswith(("plate_temp", "plate_temp_initial_layer")) and isinstance(v, list) \
                and any(int(float(x)) > BED_CAP for x in v):
            f[k] = [str(min(int(float(x)), BED_CAP)) for x in v]
    if "filament_id" in lib[base]:
        f["filament_id"] = lib[base]["filament_id"]
    filaments.append(f)

# ---- write ----------------------------------------------------------------
orca = os.path.join(OUT, "orca")
if os.path.exists(orca):
    shutil.rmtree(orca)
for sub in ("printer", "process", "filament"):
    os.makedirs(os.path.join(orca, sub))
def dump(sub, d):
    p = os.path.join(orca, sub, d["name"] + ".json")
    with open(p, "w") as fh:
        json.dump(d, fh, indent=4)
    return p
files = [dump("printer", make_printer(c)) for c in sorted(PRINTERS)]
files += [dump("process", p) for p in processes]
files += [dump("filament", f) for f in filaments]
zp = os.path.join(OUT, "INDX-OrcaSlicer-2.5.2-presets.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for p in files:
        z.write(p, os.path.basename(p))
print("wrote", len(files), "presets ->", zp)
