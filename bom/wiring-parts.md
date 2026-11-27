# Wiring consumables for the A4 plan (shopping list, specs only)

Draft, 2026-11-24. These are the wiring items the plan calls for. Check them against what's already on hand (A2's shortfall table). Quantities include spares.

| Item | Spec | Qty | For |
|---|---|---|---|
| IEC inlet | C14, switched + fused, rated 15 A (UL) | 1 | Mains in (skip if you already own a suitable one) |
| Inlet fuses | 5x20 mm slow-blow, 12–15 A (match the inlet's fuse size) | 2–3 | 1000 W bed + PSUs at 120V |
| Thermal fuse | 140–150°C, rated ≥10 A at 120V AC | 1 | Bed. **Only if the one you own is lower rated.** |
| JST-VH 3-pin | VHR-3N housing + SVH-21T-P1.1 crimps | 2 housings, 6 crimps | LOP-600 AC input (CN1) |
| JST-XH 2-pin | XHP-2 housings + SXH crimps | 6 housings, 20 crimps | T0–T3 thermistors, spares |
| Micro-Fit 3.0, 2-pin | Male + female housings + pins | 3 sets | Thermistor inline joints at the deck |
| Micro-Fit 3.0, 3-pin | Male + female housings + pins (16–18 AWG pins) | 1 set | Bed L/N/PE disconnect |
| Wire, 16 AWG | Stranded, 105°C | ~3 m each of black, white, green | Inlet → Wago and the bed circuit |
| Wire, 18 AWG | Stranded | ~5 m red + black | PSU → Octopus, Link Board feed extension, Pi 5V |
| Wire, 20 AWG | Stranded | ~2 m red + black | CPAP power/signal extension |
| Twisted pair, 24–26 AWG | Or hookup wire to twist | ~3 m | Thermistor extensions |
| Ring lugs | M3 and M4, for 16–18 AWG | 10 | PE bonds, incl. the LOP marked mounting hole |
| Fork/ring terminals or ferrules | For PSU and Octopus screw terminals, 16–20 AWG | assortment | All screw terminals |
| Wago 221-415 | 5-way lever connectors | 4 | L, N, PE split and the DC 0V star |
| Star washers | M5 (frame T-nut) | 4 | Bite through the anodizing for the frame earth |
| Thermal paste or pad | Non-conductive | 1 | SSR → heatsink, T3 thermistor |
| USB-C to USB-A data cable | **15–20 cm**, quality brand | 1 | Pi → INDX Link Board (both high on the rear) |
| USB-A to USB-C data cable | **~1.5 m**, quality brand | 1 | Pi (rear top) → Octopus (bay) |
| Wire, 16 AWG red + black | ~2 m | 1 each | Pi 5V feed up the rear |
| micro-HDMI to HDMI cable | ~2 m (if the builder's is shorter) | 1 | Pi (rear top) → screen (bottom front) |
| micro-USB power pigtail | 5V, bare leads to micro-USB | 1 | Screen POWER port from the RS-25-5 |
| micro-USB to USB-A data cable | ~2 m | 1 | Screen TOUCH → Pi (rear top) |
| Heat-shrink assortment | | 1 | |

Not on this list yet: **fans** (which ones isn't decided) and any **pigtail for Beacon to the INDX head's USB port** (made from the INDX crimp kit plus a USB-C cable, to be worked out when you get there).
