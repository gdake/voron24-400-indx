# Deck spacers (2026-12-05, CAD thread)

## 10 mm DIN rail spacers: print 4 (`din_spacer_10mm_x4.stl`)
The LRS-350 and LOP-600 DIN rails hang 10 mm below the deck, so the supplies pass under the low bed supports (bay v6.4).
One spacer goes under each of their 4 rail screws. No other rail needs one: the Octopus, SSR, RS-25 and Wago rails
mount straight to the deck underside.

| Rail | Deck holes (uv, D4.5) | Deck piece |
|---|---|---|
| LRS-350 | (248.5, 60.5), (428.5, 60.5) | front |
| LOP-600 | (335, 398.5), (415, 398.5) | middle |

Stack at each screw, top down: M4x20 button head, M4 fender washer (about 12 mm OD), 4.3 mm coroplast, spacer,
rail web, M4 nut inside the rail channel with medium threadlocker. One nut on each rail also takes that rail's PE ring
lug. Check that the screw tip doesn't stand above the rail's flanges (it shouldn't with M4x20).

- 14 x 14 x 10.0, M4 clearance hole, 1 mm corner chamfers, 0.4 mm bottom chamfer. About 2 g each.
- Print standing as exported, ABS/ASA, solid. **Measure it: it must be 10.0 tall**, because the short deck clips over these
  rails clear them by only 1.4 mm. If it prints short, the clips still clear; if it prints over 10.2, sand it.
- Clearance (offline, model coords): nearest deck clip 2.0 mm (the short clip next to the LOP rail's right-hand screw),
  others 4.5 or more.

## CPAP driver board
It hangs under the rear support on a printed carrier (12-05): build/A13/cpap-bay/README.md, "Board carrier".

Source: `din_spacer.py` (`python din_spacer.py .`).
