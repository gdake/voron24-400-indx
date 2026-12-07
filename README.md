# Voron 2.4 R2 400 with a Bondtech INDX tool changer

A Voron 2.4 R2 at 400 x 400 x 400 mm with a CNC aluminium parts kit, LDO CNC AWD, and a **Bondtech INDX** tool changer with 8 docked tools (9 if spacing allows) on a front 2020 dock rail.

This repo holds everything made for the build: original printed parts (STEP, STL, parametric source), print-ready OrcaSlicer plates, the Kalico/INDX printer config, Pi setup scripts, wiring diagrams, the BOM, step-by-step build and commissioning guides, and a [links page](links.md) to every upstream project used.

> **Status: in progress (Nov 2026). Synced daily from the build project.** The frame, bed, Z drives and LDO AWD drive frames are built. Configs are drafts until commissioning. Values marked `### PH` in configs are placeholders to measure on your own machine.

## The machine
| Area | Choice |
|---|---|
| Frame | Voron 2.4 R2, 520 mm 2020 extrusions (400 build), 630 mm verticals |
| Motion | LDO CNC AWD (4x LDO-42STH48-2504AH), MGN12H X, MGN9 Y, standard 80:16 Z |
| Toolchanger | Bondtech INDX, MGN12 X carriage, 2020 docks at 42 mm pitch on a front rail |
| Tools | T0-T4 0.4 CHT, T5 1.0 CHT high flow, T6 0.4 for flexibles, T7 0.25 fine detail (T8 0.6 if 9 docks fit) |
| Probe | INDX load cell (Z) + Beacon RevH (mesh) |
| Electronics | BTT Octopus Pro H723, 4x TMC5160T Pro at 52 V (AWD), Raspberry Pi 5, Kalico |
| Power | Mean Well LRS-350-24, LOP-600-54 (motors), RS-25-5 (Pi) |
| Bed | 400 mm, Keenovo 1 kW 120 V via SSR, textured PEI |
| Cooling | BTT CPAP (Universal Turbo Kit), 4x 5015 bed fans, 4 in back-panel exhaust |

## Repo layout
| Folder | Contents |
|---|---|
| [`docs/`](docs) | Build sequence, dock rail assembly, dock layout, wiring plan and diagrams, fan/exhaust plan, Pi setup, firmware flashing, sensorless homing, commissioning runbook |
| [`bom/`](bom) | Shopping list, shortfall vs. the stock Voron BOM, wiring parts |
| [`parts/`](parts) | Original and modified printed parts: dock rail + door buffer, 400 skirts (with keystone gland and 7in screen mount), exhaust ports, CPAP bay cradle and riser, Pi enclosure, JFLO Z-chain ends, PTFE feed entry, drybox inserts, Arducam B0205 chamber camera case, 5015 bed blower mounts, chamber LED carriers |
| [`panels/`](panels) | Panel and door drawings (DXF/PDF) for the 400 |
| [`plates/`](plates) | Print-ready OrcaSlicer 2.5.2 3MF plates in build order (P1S ABS profile) + generator |
| [`config/`](config) | `printer.cfg`, INDX config and homing, PRINT_START, dock layout includes, sensorless homing, Octopus Kalico build config, Moonraker |
| [`pi-setup/`](pi-setup) | Pi 5 setup scripts (base system, KIAUH/Kalico, Beacon + INDX add-ons) |
| [`slicer/`](slicer) | OrcaSlicer INDX printer/process/filament presets (8T and 9T) |
| [`cad/`](cad) | Notes and scripts for the full-printer CAD model. Full STEP assemblies are on the [Releases page](https://github.com/gdake/voron24-400-indx/releases/tag/cad-2026-11-27) |
| [`photos/`](photos) | Build and print photos |
| [`docs/research/`](docs/research) | Notes from other INDX-on-Voron builders |
| [`links.md`](links.md) | Every upstream repo, doc and model used, with versions |

## Where to start
1. Read [`docs/01-build-sequence.md`](docs/01-build-sequence.md) for the order of work.
2. Print from [`plates/`](plates) (see its README for which plates to print first).
3. Electronics: [`docs/11-wiring-plan.md`](docs/11-wiring-plan.md) and [`docs/10-electronics-build-steps.md`](docs/10-electronics-build-steps.md).
4. Software: [`docs/20-pi5-host-setup.md`](docs/20-pi5-host-setup.md), then [`docs/21-octopus-flash-checklist.md`](docs/21-octopus-flash-checklist.md), then [`docs/30-commissioning-runbook.md`](docs/30-commissioning-runbook.md).

## Safety
This printer runs mains voltage (bed heater, PSUs) and a 54 V motor supply. Fuse it, earth the frame, and follow the wiring docs. You build it at your own risk.

## License
Original designs and docs: **CC BY 4.0**. Voron/INDX/LDO-derived parts and configs: **GPL-3.0**. Scripts: **MIT**. See [LICENSE.md](LICENSE.md).
