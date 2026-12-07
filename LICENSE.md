# Licensing

This repository uses three licenses. Which one applies depends on where a file came from.

| What | License | Full text |
|---|---|---|
| Original parts designed for this build: `parts/dock-rail`, `parts/exhaust-port`, `parts/cpap-bay`, `parts/cpap-riser`, `parts/pi-enclosure`, `parts/zchain-ends`, `parts/drybox`, `parts/feed-entry`, `parts/camera-b0205`, `parts/bed-blowers`, `parts/lighting`, `panels/`, and in `parts/skirts-400` the keystone gland/clamp and the 7in screen mount (the skirts and keystone panel bodies are Voron-derived, see below), plus all docs, the BOM, diagrams and photos | **CC BY 4.0**: use it for anything, including commercially, as long as you give credit | [LICENSES/CC-BY-4.0.txt](LICENSES/CC-BY-4.0.txt) |
| Parts and files derived from GPL-3.0 projects: `parts/skirts-400` (stretched Voron skirts), the keystone panel body, everything in `config/` (Klipper/Kalico, Bondtech INDX and Voron configs), `slicer/` presets, the full-printer CAD assemblies (release assets), and the `plates/` 3MFs (they contain Voron, LDO, Bondtech INDX and karasgit STLs) | **GPL-3.0** (inherited from the upstream projects) | [LICENSES/GPL-3.0.txt](LICENSES/GPL-3.0.txt) |
| Scripts and code (`*.py`, `*.sh`, `plates/gen`, `cad/scripts`, `slicer/gen.py`) | **MIT** | [LICENSES/MIT.txt](LICENSES/MIT.txt) |

## How to give credit (CC BY 4.0 parts)
Something like: *"Based on voron24-400-indx by gdake (https://github.com/gdake/voron24-400-indx), CC BY 4.0"*, and say if you changed it.

## Upstream projects and their licenses
These are **linked, not copied** (see [links.md](links.md)), except where a GPL-3.0 part is included in a 3MF plate:

- Voron Design, Voron 2.4 R2: GPL-3.0
- Bondtech INDX (wiki, CAD, community 2020 dock, indx_klipper): GPL-3.0
- karasgit INDX-for-Voron-2.4: GPL-3.0
- VCProjects LDO_AWD: GPL-3.0
- Klipper, Kalico, klipper_tmc_autotune, beacon_klipper: GPL-3.0
- BTT Universal Turbo Kit (CPAP exhaust hood): **CC BY-NC-ND 4.0**. Not included here; download it from BTT.
- ChaoticLab V2.4 CNC Parts Kit guides: **CC BY-NC-ND 4.0**. Not included.
- Beacon CAD and firmware: all rights reserved. Not included.

Nothing here is legal advice. If a file's origin is unclear, treat it as GPL-3.0.
