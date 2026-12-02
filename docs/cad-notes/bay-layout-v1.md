# Electronics bay layout study v1 (Fusion stage 4 v8, component "Bay layout study")

2026-11-28. Simple blocks only. Coordinates: MODEL mm (printer = model + 75 in X and Y; Z same).
X left->right, Y front->back. Deck underside Z -42.1, bottom panel top Z -120.1 (~78 mm height).

| Part | X | Y | Z |
|---|---|---|---|
| Octopus Pro + printed mount | -38..122 | 117..217 | -42..-64 |
| Driver duct + 120 fan (placeholder 160x120x30) | -38..122 | 107..227 | -64..-94 |
| T2 marker (r3) | 132 | 167 | -89 |
| LRS-350-24 | 103..318 | -30..85 | -42..-75 |
| SSR + heatsink (on DIN rail X230..318 Y99..134) | 237..317 | 92..141 | -50..-99 |
| RS-25-5 | 240..318 | 146..197 | -42..-73 |
| LOP-600-54 cover on DIN holder (140x90x55) | 178..318 | 200..290 | -42..-97 |
| Wago L | 254..284 | 320..339 | |
| Wago N | 286..316 | 320..339 | |
| Wago PE | 254..284 | 343..362 | |
| Wago DC 0V star | 286..316 | 343..362 | |
| CPAP WS7040 blower | 65..189 | 301..425 | -42..-80 |
| CPAP driver board | 20..60 | 320..411 | |
| CPAP hose grommet D30 | 112..142 | 365..395 | deck |
| Wire lane rear (placeholder 20 wide) | -55..176 | 262..282 | |
| Wire lane left (placeholder) | -63..-43 | -30..360 | |

Inlet: right side skirt rear piece, printer Y ~431 = model Y ~356.
Left rear sleeve gland: model Y 356, Z -90.6.
Known issues v1: LOP cover sits in front of the rear outlet skirt fan. Skirt fan Y positions to be re-measured in Fusion. Wire channel size unknown (asked the builder).
v2 in progress per A4 review (LOP to front right beside LRS, terminal access, bed lead drop, DC lane, Octopus USB toward left rear).
