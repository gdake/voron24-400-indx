# Electronics bay layout study v2 (Fusion stage 4 v9, component "Bay layout study")

2026-11-28. MODEL mm (printer = model + 75 in X and Y). Deck underside Z -42.1, bottom panel top Z -120.1.

Skirt fans (measured): BOTH 6020s on the RIGHT (outlet), Y 77.2..137.2 and 197.2..257.2, X 386..411. LEFT = passive grilles at the same Y bands.

| Part | X | Y | Z | Notes |
|---|---|---|---|---|
| Octopus Pro + mount | -38..62 | 70..230 | -42.3..-64.3 | USB-C edge faces rear (Y 230) |
| Driver duct + 120 fan (placeholder) | -40..80 | 70..230 | -64.3..-94.3 | long axis along Y |
| T2 marker | 90 | 150 | -89 | 140 mm from SSR |
| LRS-350-24 | 98..313 | -88..27 | -42.3..-75.3 | terminals at X 98 end |
| SSR + heatsink (rail X226..314 Y89..124) | 232..312 | 82..131 | -49.8..-99.4 | in front of front outlet fan |
| RS-25-5 | 234..312 | 142..193 | -42.3..-73.3 | terminals at X 234 end |
| LOP-600 cover | 172..312 | 262..352 | -42.3..-97.3 | DC side faces -Y (ASSUMED); 4.8 mm behind rear fan band |
| Wago L / N | 330..349 / 352..371 | 260..290 | | |
| Wago 0V star / PE | 330..349 / 352..371 | 293..323 | | |
| CPAP blower | 30..154 | 301..425 | -42.3..-80.3 | 18 mm to LOP |
| CPAP driver board | -40..0 | 320..411 | | |
| CPAP grommet D30 | c 92 | c 380 | deck | |
| Inlet reserve (fuse holder+spades) | 327..385 | 326..368 | -42.3..-102.3 | stops before RR Z motor (Y 369) |
| Bed lead pass + 3-pin disconnect D24 | c 300 | c 366 | deck | PLACEHOLDER, real exit unknown |

Access zones (25 mm): LRS X73..98 Y-88..27; RS-25 X209..234 Y142..193; LOP CN1/V+/V- X172..312 Y237..262; LOP earth via cover-underside hole X285..305 Y320..340 (ASSUMED edges).

Lanes: mains right X314..328 Y40..366; mains front X75..314 Y30..44; DC LRS->Octopus X57..73 Y30..70; DC LOP->Octopus X62..172 Y244..256 + X62..74 Y230..256; 0V across mains at 90 deg X312..330 Y300..310; LV sleeve left X-63..-45 Y-30..360; Octopus USB X-45..0 Y232..250; 54V motor bundle X-45..56 Y54..66; thermistor X62..171 Y200..210 -> X155..171 Y200..366 -> X155..288 Y356..366 (>=134 mm from motor bundle).

Open: LOP CN1 / V+V- / earth-hole edges; real bed lead exit; CPAP intake; wire channel product/size/mount.
