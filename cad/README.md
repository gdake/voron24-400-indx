# CAD

## Full-printer assemblies (STEP)
The full-printer STEP models are too big for git (up to ~585 MB unzipped), so they are attached to the GitHub **Releases** page as zip files:

| File | What it is |
|---|---|
| `voron400_stage1.zip` | Stage 1: Voron 2.4 R2 frame, stretched to 400 (520 mm frame) |
| `voron400_stage2_awd.zip` | Stage 2: + LDO CNC AWD drives |
| `voron400_stage3b_indx.zip` | Stage 3: + Bondtech INDX toolhead, front 2020 dock rail and docks |

They're built from the official Voron 2.4 R2, LDO AWD and Bondtech INDX CAD, so they are GPL-3.0.
The printed XY/Z joints are stock Voron parts used as stand-ins for the CNC aluminium kit, because there is no public CAD for that kit.

## Parts
Each original part has its own STEP, STL and parametric Python source in `parts/`.

## Scripts
`scripts/` holds the Python (pythonocc / trimesh) used to stretch the 350 model to 400, place parts, and check clearances. Paths in them point at the original working folders: `upstream/` = the upstream repos listed in [links.md](../links.md), `build/` = this repo's layout before it was reorganised. Edit them to suit your setup.
