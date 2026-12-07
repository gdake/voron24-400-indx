# Electronics build steps: Voron 2.4 400 INDX

A4, 2026-11-27. This is the hands-on order for building the electronics. The build thread folds these steps into `docs/01-build-sequence.md`.

Keep these open while you work:
- **Sheet 1** `schematic-power.svg/.png`: mains, PSUs, DC feeds, earth, 0V star
- **Sheet 2** `schematic-octopus.svg/.png`: every Octopus header, what plugs into it, and every jumper
- `wiring-diagram.svg/.png`: whole-system overview
- `pin-map.md`: pins and config names · `wiring-plan.md`: the reasons behind each choice · `wiring-parts.md`: consumables
- Voron manual pp. 176–239 (electronics) for general technique. Where this list and the Voron manual differ, this list wins, because it covers the AWD, the INDX and the 54V supply.

**Rule for every step:** the inlet plug is pulled before you touch any mains wiring. Mains steps are marked ⚡.

**Label rule (the builder, 2026-11-28):** label BOTH ends of every wire and cable as you fit it. Each wiring step below ends with a 🏷 LABEL check, and the label texts are in the **Label list** at the end.

---

## E0. Bench prep (Octopus on the bench, nothing powered)

1. Photograph the underside of the Octopus for the header labels (BTT advice).
2. Set the **driver power jumpers**: MOTOR0, 1, 6, 7 → **HV (left)**. MOTOR2, 3, 4, 5 → **VIN (right)**. *Sheet 2.*
3. **Mode jumpers:** under MOTOR0/1/6/7, the SPI jumpers (4 per slot, BTT manual §3.3 image). Under MOTOR2–5, a single UART jumper (Voron prep image).
4. **DIAG jumpers:** fit M0 and M1 only. Remove M2–M7.
5. **Remove** the USB 5V power jumper.
6. **Fan voltage jumpers:** FAN0 VIN, FAN1 VIN, FAN2 12V, FAN4 VIN, FAN5 12V. FAN3 is left until the filter is chosen.
7. Have someone else, or yourself the next day, re-check step 2 against Sheet 2. A TMC2209 on HV is destroyed. **Drivers stay out of the board until E6.**

## E1. Lay out the deck (Voron 176–209 partly done: DIN mounts, SSR)

1. Agree on placement with the CAD model. **Sides (updated 2026-11-27, the rack is flush to the wall so nothing can plug in or stick out at the back): the power inlet is on the RIGHT side skirt, rear piece (about Y 431), facing the 65 mm gap to the Qidi, with a **right-angle C13 cord** (the builder, 2026-11-27), and the Pi box is outside the LEFT side at the rear, with its sleeve through the left rear side skirt gland (Y 431, Z −90.6).** So put mains and the PSUs on the right side of the bay and low-voltage on the left, which keeps the sleeve away from mains. Under the deck, from the inlet side: inlet → Wagos (L, N, PE, 0V) → LRS-350 / LOP-600 / RS-25-5 → SSR on its heatsink → Octopus under the driver duct.
2. **Pi 5 and INDX Link Board go in the printed enclosure, outside the LEFT side at the top rear** (the builder, 2026-11-27; see `pi-enclosure/README.md`, draft 11). It mounts with 3 M5 bolts through the side panel: 2x M5x20 through the rear ears into the left rear vertical and 1x M5x16 from inside the box into the top left horizontal, each with a printed 5.8 mm spacer between the box and the panel (draft 12); the box is also the drill guide. The Link Cable and the webcam USB pass from the box's 16 mm floor hole straight through ONE 16 mm hole in the left side panel (printer Y ~427, Z ~532, about 95 mm forward of the left rear vertical's outer face and 40 mm below the frame top). The back panel stays solid. Inside, the Link Cable runs with R30+ bends along the rear band (Y ~486, Z ~552) to the printed CPAP elbow at the top rear (X 157), turns forward just left of it, and is zip-tied on the elbow's left tab as strain relief (umbilical ~0.70 m, Link used ~1.16 m; see A13 cpap-riser/printed README step 10). The webcam sits at the front upper left, so its cable must be at least 0.75 m. Run the 25 mm sleeve from the left rear side skirt gland (Y 431, Z -90.6) up the outside of the vertical, carrying: Pi 5V (16 AWG), Link Board 24V (18 AWG), Pi→Octopus USB, and the screen HDMI and touch cables back down to the front. Keep position_max at 380 so the gantry stays below the side-panel hole.
3. **LOP-600:** DIN holder plus a cover or enclosure over it (it's open-frame with mains on the board). Leave the **marked mounting hole** reachable for the earth lug.
4. **SSR:** paste or pad between it and the heatsink. **Snap the heatsink onto the DIN rail** using its built-in 35 mm DIN channel (the builder confirmed it fits, 2026-11-27). Fit DIN end stops so it can't slide. It sits on the bay's PE-bonded rail. The fins run along the rail, so the skirt-fan cross-flow (left↔right) passes straight through them. Footprint: 80.1 × 49.4 mm, 49.6 mm tall. Put it downstream of the Octopus, in front of the outlet fan. The end-flange screw notches (63.6 mm apart) are a backup if it ever has to come off the rail.
5. Plan the routes before cutting wire: mains on one side, low-voltage signals on the other, 54V motor wires bundled apart from the thermistor runs.

## E2. ⚡ Mains wiring (plug pulled)

1. Inlet (15 A, switched and fused, 12–15 A slow-blow) → **Wago L, Wago N, Wago PE** in 16 AWG, on DIN-rail Wago mounts (the builder's community prints or Wago 221-500 carriers). Size each Wago for all its wires: N and PE each take 5–7. *Sheet 1.*
2. Wago L/N → LRS-350 L/N, RS-25-5 L/N (screw terminals), 18 AWG with ferrules or forks.
3. Wago L/N → **LOP-600 CN1**: crimp a JST VHR-3N housing with SVH-21T-P1.1 crimps. Pin 1 L, pin 2 empty, pin 3 N.
4. Wago L → **SSR LOAD 1** (16 AWG). SSR LOAD 2 → the bed's switched heater leg, on a **ring lug**. The bed's other heater leg → **Wago N**, and the bed ground (16 AWG) → **Wago PE**, both with **ferrules**. No separate bed plug (a Micro-Fit is too close to its rating at 8.3 A).
5. Bed side: the switched leg runs through the **150°C thermal fuse** to one 18 AWG heater lead; the other heater lead is the N leg. The 16 AWG bed ground is the PE leg. All the bed leads, including the thermistor pair, come through one small hole in the deck by the rear frame, then split: mains right, TB left to the Octopus. (The fuse and bed ground are Voron pp. 56–57 in the build sequence.)
6. **PE bonds** from the PE Wago: LRS FG, RS-25-5 FG, **LOP marked mounting hole (ring lug)**, the frame (ring lug plus star washer on a T-nut), **all 6 DIN rail segments** (one green/yellow jumper each, label `PE DIN n`), and the bed (its 16 AWG ground into the PE Wago).
7. **Checks with the meter, plug still pulled:** every PE point reads **under 1 Ω** to the inlet PE pin. L and N read **open** to PE. L to N reads open with the switch off. Polarity is correct at every PSU.

🏷 **LABEL check (E2):** both ends of every mains wire: L1–L8, plus the bed leads B1–B3. Confirm before moving on.

## E3. ⚡ First mains power-up, no DC loads

1. Nothing is connected to any PSU output. Switch on.
2. LRS-350: measure **24.0V**. RS-25-5: trim to **5.1V**. LOP-600: trim to **52.0V** (start low, never above about 54V).
3. Switch off and wait for the PSU LEDs to go out.

## E4. DC power wiring (plug pulled)

1. LRS pair 1 → Octopus **POWER** (16–18 AWG, check polarity).
2. LOP +V/−V → Octopus **MOTOR-POWER** (16–18 AWG). Nothing else connects to the LOP.
3. LRS pair 2 → **Link Board** 24V: 18 AWG red/black up the rear to the Link Board (join to the included leads, or replace them). Set the Link Board switch to **USB**.
4. LRS pair 3 → **CPAP adapter board** in the bay (included 20 AWG lead, 1 m; extend only if short). The CPAP hose goes up through its deck grommet at printer X ~146..165, Y 469..488.
5. RS-25-5 +V → Pi GPIO pin 2 (5V). RS-25-5 −V → Pi pin 6 (GND), **16 AWG** up the rear. Re-trim the RS-25-5 so the Pi pins read 5.1V. Also make the micro-USB **power pigtail for the screen** from RS-25-5 +V/−V.
6. **0V star:** a Wago with LRS −V, LOP −V (its own wire) and RS-25-5 −V.
7. Check polarity at every terminal with the meter.

🏷 **LABEL check (E4):** both ends of every DC wire: D1–D7.

## E5. Octopus power check, still no drivers

1. Power on. Measure VM at each driver socket: **MOTOR0/1/6/7 ≈ 52V, MOTOR2–5 ≈ 24V.** If any reads wrong, stop and fix the jumper.
2. Power off and wait for the LEDs to go out.

## E6. Drivers and motors

1. Fit the drivers with their heatsinks: 4x TMC5160T Pro in MOTOR0/1/6/7, 4x TMC2209 in MOTOR2–5. Fit the printed driver duct and its 12V fan.
2. **AWD motors** (22 AWG, Micro-Fit 4-pin at the motor): B rear → MOTOR0, A rear → MOTOR1, B front partner → MOTOR6, A front partner → MOTOR7. **Pair by belt:** the front partner is the motor on the same belt, diagonally opposite. Label both ends.
3. **Z motors:** front left → MOTOR2_1, rear left → MOTOR3, rear right → MOTOR4, front right → MOTOR5.
4. Route the motor wires through the Z chain or frame channels, away from the thermistor runs. At the gantry end, run the AWD rear motor leads on top of or behind the rear gantry extrusion (printer Y ≥ 498) and tie them there. Nothing may hang down into the rear band behind the gantry, because the CPAP hose rises there (printer X ~157). The Z chain carries only the 4 AWD motor cables; its lower end drops them through the AWD deck drop (D25 grommet, centred printer X 306, Y 489, 84 mm right of the bed-lead hole). See build/zchain/placement.md.

🏷 **LABEL check (E6):** both ends of every motor cable: M1–M8.

## E7. Thermistors (all four must be plugged before the first Kalico start)

1. TB ← bed NTC (Keenovo red leads), JST-XH 2-pin.
2. T0 ← **chamber_top**: high at the rear, at dock height, about 1.5 m of lead, run down the rear frame inside the chamber and forward along the deck edge. T1 ← **chamber_low**: about 50 mm above the bed, about 0.6 m. Both drop through the deck at the **front-middle**, near T2 (not at the rear, where the motor cables cross), with a Micro-Fit 2-pin inline at the deck.
3. T2 ← **electronics_bay**: downstream of the drivers, upstream of the outlet fan, 20–30 mm above the driver heatsinks, at least 50 mm from the SSR.
4. T3 ← **ssr_heatsink**: the metal cartridge thermistor clamped into the heatsink with paste.
5. Use twisted 24–26 AWG, soldered and heat-shrunk. *Sheet 2, wiring-plan §10.*

🏷 **LABEL check (E7):** both ends of every thermistor lead and its deck Micro-Fit: T-B, T0–T3.

## E8. Fans (jumpers already set in E0, so check them again before each plug)

1. FAN0 → CPAP adapter **signal** lead (XH 2.54, extended).
2. FAN1 → 2x GDSTIME 6020 24V skirt fans in parallel (one in, one out).
3. FAN2 → Noctua NF-F12 iPPC 12V exhaust fan (right side panel exhaust port, A13).
4. FAN4 → 4x 24V 5015 bed blowers, as 2 pairs.
5. FAN5 → driver-duct fan, 12V.
6. 4-pin PC fans: connect + and − only. Leave the PWM wire open and insulated.

7. **Chamber LEDs → HE0 (PA0)** (lighting thread, 2026-12-06). 22 AWG 2-core silicone, about 1.4 m cut length. Route: from the Octopus HE0 terminal along the DC channel (never the right mains channel), up through the AWD deck drop grommet (D25, printer X 306, Y 489) with the motor cables, east inside the rear bottom extrusion's TOP slot to the RIGHT rear vertical, up that vertical's inboard (-X) slot, then into the top-right 2020's bottom slot to the right strip's rear end. The gantry's rear-right drive frame passes that face with under 1 mm to spare, so press the pair FULLY into the slot and close it with a flush slot cover or flush printed clips. Nothing may stick out: no zip-tie heads, adhesive mounts or loops. Then move the gantry by hand past the whole run with the cover fitted and check that nothing rubs. Feed the connectors through D25 one at a time before fitting the grommet (split or brush grommet if the bundle is tight). Ferrule both cores at HE0. + goes to the strip +, HE0 − (switched) to the strip −.

🏷 **LABEL check (E8):** both ends of every fan lead: F0–F5, and the LED home run: `LED+ HE0` / `LED− HE0` at the Octopus and at the strip. Jumpers: `LED R-F`, `LED F-L` at both ends.

## E9. Pi, USB, screen, INDX link

1. Pi USB-A → Octopus USB-C (about 1.2–1.5 m quality data cable, down the rear).
2. Pi USB-A → Link Board USB-C with a **15–20 cm** data cable.
3. Screen ZC070I-C at the **bottom front**: micro-HDMI → HDMI (about 1.5–2 m; check the builder's cable is long enough), screen **TOUCH** micro-USB → Pi USB, screen **POWER** micro-USB ← RS-25-5 pigtail. Backlight switch ON.
4. Webcam → the fourth Pi USB port.
5. **INDX Link Cable** (178 cm XT30 2+2): from the Link Board in the Pi box on the left side, through the side-panel hole, along the rear band to the CPAP elbow tab (zip-tie there), then along the umbilical to the head (about 1.16 m used). Coil the spare neatly at the Link Board end (per the Pi box README routing), away from the motor wires. Check the reach at the front corner with Z at the bottom before fixing it in place.
6. On the head MCU PCB, set the comms switch to **USB**, the same as the Link Board.

🏷 **LABEL check (E9):** both ends of every USB, HDMI and Link cable: U1–U6.

## E10. Last connections after flashing (A6 firmware checklist)

1. Flash Kalico on the Octopus (A6). **Only after that**, connect the SSR control: HE1 + → SSR 3+, HE1 − → SSR 4−.
2. Beacon → INDX head USB port. This comes later, when the pigtail is made. **The head's D+ and D− labels are swapped, so wire by function.**
3. Hand over to the A10 commissioning runbook. The LOP must be on whenever Kalico starts. The bed starts at max_power 0.8 until the SSR soak test passes.

🏷 **LABEL check (E10):** SSR control pair S1, Beacon pigtail U7.

---

## Label list (suggested texts, same text at both ends unless shown "A ↔ B")

| ID | Wire / cable | Label |
|---|---|---|
| L1 | Inlet → Wago L | `MAINS L  INLET↔WAGO-L` |
| L2 | Inlet → Wago N | `MAINS N  INLET↔WAGO-N` |
| L3 | Inlet → Wago PE | `PE  INLET↔WAGO-PE` |
| L4 | Wago L/N → LRS-350 | `LRS AC L` / `LRS AC N` |
| L5 | Wago L/N → RS-25-5 | `RS25 AC L` / `RS25 AC N` |
| L6 | Wago L/N → LOP CN1 | `LOP CN1 L` / `LOP CN1 N` |
| L7 | Wago L → SSR LOAD 1 | `BED L  WAGO-L↔SSR L1` |
| L8 | PE bonds | `PE LRS`, `PE RS25`, `PE LOP HOLE`, `PE FRAME`, `PE DIN` |
| B1 | Bed switched leg (via fuse) → SSR LOAD 2 | `BED HOT  SSR L2` |
| B2 | Bed other heater leg → Wago N | `BED N  WAGO-N` |
| B3 | Bed ground → Wago PE | `BED PE  WAGO-PE` |
| D1 | LRS pair 1 → Octopus POWER | `24V OCT POWER +` / `−` |
| D2 | LOP → Octopus MOTOR-POWER | `54V OCT MOTOR +` / `−` (red tape too: 54V) |
| D3 | LRS pair 2 → Link Board | `24V LINK +` / `−` |
| D4 | LRS pair 3 → CPAP board | `24V CPAP +` / `−` |
| D5 | RS-25-5 → Pi GPIO | `5V PI pin2 +` / `GND PI pin6 −` |
| D6 | RS-25-5 → screen pigtail | `5V SCREEN PWR` |
| D7 | 0V star wires | `0V LRS`, `0V LOP`, `0V RS25` |
| M1 | MOTOR0 | `MOTOR0  B-rear` |
| M2 | MOTOR1 | `MOTOR1  A-rear` |
| M3 | MOTOR6 | `MOTOR6  B-front` |
| M4 | MOTOR7 | `MOTOR7  A-front` |
| M5 | MOTOR2_1 | `Z0  MOTOR2_1  front-left` |
| M6 | MOTOR3 | `Z1  MOTOR3  rear-left` |
| M7 | MOTOR4 | `Z2  MOTOR4  rear-right` |
| M8 | MOTOR5 | `Z3  MOTOR5  front-right` |
| T-B | Bed NTC → TB | `TB  BED NTC` |
| T0 | Chamber top → T0 | `T0  CHAMBER TOP` |
| T1 | Chamber low → T1 | `T1  CHAMBER LOW` |
| T2 | Bay sensor → T2 | `T2  BAY` |
| T3 | SSR heatsink → T3 | `T3  SSR HS` |
| F0 | CPAP signal → FAN0 | `FAN0  CPAP PWM` |
| F1 | Skirt fans → FAN1 | `FAN1  SKIRT 6020 x2` |
| F2 | Exhaust → FAN2 | `FAN2  EXHAUST 12V` |
| F4 | Bed fans → FAN4 | `FAN4  BED 5015 x4` |
| F5 | Driver duct fan → FAN5 | `FAN5  DRIVER 12V` |
| U1 | Pi → Octopus USB | `USB PI↔OCTOPUS` |
| U2 | Pi → Link Board USB | `USB PI↔LINK` |
| U3 | Pi → screen HDMI | `HDMI PI↔SCREEN` |
| U4 | Screen touch → Pi | `USB TOUCH SCREEN↔PI` |
| U5 | Webcam → Pi | `USB CAM` |
| U6 | INDX Link Cable | `INDX LINK  BOARD↔HEAD` |
| U7 | Beacon → head USB (later) | `BEACON USB` |
| LED | HE0 → chamber LED strips (home run) | `LED+ HE0` / `LED− HE0` |
| LED-RF / LED-FL | Strip corner jumpers | `LED R-F` / `LED F-L` |
| S1 | HE1 → SSR control | `SSR CTRL + HE1+ ↔ SSR3` / `SSR CTRL − HE1− ↔ SSR4` |

