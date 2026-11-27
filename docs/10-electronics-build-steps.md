# Electronics build steps: Voron 2.4 400 INDX

A4, 2026-11-27. This is the hands-on order for building the electronics. The build thread folds these steps into `docs/01-build-sequence.md`.

Keep these open while you work:
- **Sheet 1** `schematic-power.svg/.png`: mains, PSUs, DC feeds, earth, 0V star
- **Sheet 2** `schematic-octopus.svg/.png`: every Octopus header, what plugs into it, and every jumper
- `wiring-diagram.svg/.png`: whole-system overview
- `pin-map.md`: pins and config names · `wiring-plan.md`: the reasons behind each choice · `wiring-parts.md`: consumables
- Voron manual pp. 176–239 (electronics) for general technique. Where this list and the Voron manual differ, this list wins, because it covers the AWD, the INDX and the 54V supply.

**Rule for every step:** the inlet plug is pulled before you touch any mains wiring. Mains steps are marked ⚡.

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

1. Agree on placement with the CAD model. **Corners (decided 2026-11-27): the power inlet is at the RIGHT rear (skirt), and the Pi box and sleeve are at the LEFT rear** (keystone panel B, gland at X 21). So put mains and the PSUs on the right side of the bay and low-voltage on the left, which keeps the sleeve away from mains. Under the deck, from the inlet side: inlet → Wagos (L, N, PE, 0V) → LRS-350 / LOP-600 / RS-25-5 → SSR on its heatsink → Octopus under the driver duct.
2. **Pi 5 and INDX Link Board go high on the rear, next to the umbilical anchor** (2026-11-27). Mount them side by side, with the Link Board within 15–20 cm of a Pi USB port, at the spot the CAD study picks (clear of the CPAP hood and exhaust port). Run a cable bundle from the bay up the rear frame carrying: Pi 5V (16 AWG), Link Board 24V (18 AWG), Pi→Octopus USB, and the screen HDMI and touch cables back down to the front.
3. **LOP-600:** DIN holder plus a cover or enclosure over it (it's open-frame with mains on the board). Leave the **marked mounting hole** reachable for the earth lug.
4. **SSR:** paste or pad between it and the heatsink, fins running in the bay airflow direction (A13 §3a cross-flow), and in the path of the outlet skirt fan.
5. Plan the routes before cutting wire: mains on one side, low-voltage signals on the other, 54V motor wires bundled apart from the thermistor runs.

## E2. ⚡ Mains wiring (plug pulled)

1. Inlet (15 A, switched and fused, 12–15 A slow-blow) → **Wago L, Wago N, Wago PE** in 16 AWG. *Sheet 1.*
2. Wago L/N → LRS-350 L/N, RS-25-5 L/N (screw terminals), 18 AWG with ferrules or forks.
3. Wago L/N → **LOP-600 CN1**: crimp a JST VHR-3N housing with SVH-21T-P1.1 crimps. Pin 1 L, pin 2 empty, pin 3 N.
4. Wago L → **SSR LOAD 1** (16 AWG). SSR LOAD 2 → bed connector pin 1. Wago N → bed connector pin 2. PE → pin 3. Use a Micro-Fit 3-pin bed disconnect with 16 AWG pins.
5. Bed side of the connector: pin 1 → **150°C thermal fuse** → heater (white lead) → back to pin 2. Pin 3 → ring lug on the bed plate. (The fuse and bed ground are Voron pp. 56–57 in the build sequence.)
6. **PE bonds** from the PE Wago: LRS FG, RS-25-5 FG, **LOP marked mounting hole (ring lug)**, the frame (ring lug plus star washer on a T-nut), the DIN rail(s), and the bed (via pin 3).
7. **Checks with the meter, plug still pulled:** every PE point reads **under 1 Ω** to the inlet PE pin. L and N read **open** to PE. L to N reads open with the switch off. Polarity is correct at every PSU.

## E3. ⚡ First mains power-up, no DC loads

1. Nothing is connected to any PSU output. Switch on.
2. LRS-350: measure **24.0V**. RS-25-5: trim to **5.1V**. LOP-600: trim to **52.0V** (start low, never above about 54V).
3. Switch off and wait for the PSU LEDs to go out.

## E4. DC power wiring (plug pulled)

1. LRS pair 1 → Octopus **POWER** (16–18 AWG, check polarity).
2. LOP +V/−V → Octopus **MOTOR-POWER** (16–18 AWG). Nothing else connects to the LOP.
3. LRS pair 2 → **Link Board** 24V: 18 AWG red/black up the rear to the Link Board (join to the included leads, or replace them). Set the Link Board switch to **USB**.
4. LRS pair 3 → **CPAP adapter board** (20 AWG, extended to reach the top rear, about 1.5 m).
5. RS-25-5 +V → Pi GPIO pin 2 (5V). RS-25-5 −V → Pi pin 6 (GND), **16 AWG** up the rear. Re-trim the RS-25-5 so the Pi pins read 5.1V. Also make the micro-USB **power pigtail for the screen** from RS-25-5 +V/−V.
6. **0V star:** a Wago with LRS −V, LOP −V (its own wire) and RS-25-5 −V.
7. Check polarity at every terminal with the meter.

## E5. Octopus power check, still no drivers

1. Power on. Measure VM at each driver socket: **MOTOR0/1/6/7 ≈ 52V, MOTOR2–5 ≈ 24V.** If any reads wrong, stop and fix the jumper.
2. Power off and wait for the LEDs to go out.

## E6. Drivers and motors

1. Fit the drivers with their heatsinks: 4x TMC5160T Pro in MOTOR0/1/6/7, 4x TMC2209 in MOTOR2–5. Fit the printed driver duct and its 12V fan.
2. **AWD motors** (22 AWG, Micro-Fit 4-pin at the motor): B rear → MOTOR0, A rear → MOTOR1, B front partner → MOTOR6, A front partner → MOTOR7. **Pair by belt:** the front partner is the motor on the same belt, diagonally opposite. Label both ends.
3. **Z motors:** front left → MOTOR2_1, rear left → MOTOR3, rear right → MOTOR4, front right → MOTOR5.
4. Route the motor wires through the Z chain or frame channels, away from the thermistor runs.

## E7. Thermistors (all four must be plugged before the first Kalico start)

1. TB ← bed NTC (Keenovo red leads), JST-XH 2-pin.
2. T0 ← **chamber_top**: high at the rear, at dock height, about 1.1 m of lead. T1 ← **chamber_low**: about 50 mm above the bed, about 0.5 m. Add a Micro-Fit 2-pin inline at the deck for both.
3. T2 ← **electronics_bay**: downstream of the drivers, upstream of the outlet fan, 20–30 mm above the driver heatsinks, at least 50 mm from the SSR.
4. T3 ← **ssr_heatsink**: the metal cartridge thermistor clamped into the heatsink with paste.
5. Use twisted 24–26 AWG, soldered and heat-shrunk. *Sheet 2, wiring-plan §10.*

## E8. Fans (jumpers already set in E0, so check them again before each plug)

1. FAN0 → CPAP adapter **signal** lead (XH 2.54, extended).
2. FAN1 → 2x GDSTIME 6020 24V skirt fans in parallel (one in, one out).
3. FAN2 → Noctua NF-F12 iPPC 12V exhaust fan (back-panel port, A13).
4. FAN4 → 4x 24V 5015 bed blowers, as 2 pairs.
5. FAN5 → driver-duct fan, 12V.
6. 4-pin PC fans: connect + and − only. Leave the PWM wire open and insulated.

## E9. Pi, USB, screen, INDX link

1. Pi USB-A → Octopus USB-C (about 1.2–1.5 m quality data cable, down the rear).
2. Pi USB-A → Link Board USB-C with a **15–20 cm** data cable.
3. Screen ZC070I-C at the **bottom front**: micro-HDMI → HDMI (about 1.5–2 m; check the builder's cable is long enough), screen **TOUCH** micro-USB → Pi USB, screen **POWER** micro-USB ← RS-25-5 pigtail. Backlight switch ON.
4. Webcam → the fourth Pi USB port.
5. **INDX Link Cable** (178 cm XT30 2+2): from the Link Board at the rear anchor, along the umbilical to the head (about 0.9 m needed). Coil the spare neatly at the Link Board end, away from the motor wires. Check the reach at the front corner with Z at the bottom before fixing it in place.
6. On the head MCU PCB, set the comms switch to **USB**, the same as the Link Board.

## E10. Last connections after flashing (A6 firmware checklist)

1. Flash Kalico on the Octopus (A6). **Only after that**, connect the SSR control: HE1 + → SSR 3+, HE1 − → SSR 4−.
2. Beacon → INDX head USB port. This comes later, when the pigtail is made. **The head's D+ and D− labels are swapped, so wire by function.**
3. Hand over to the A10 commissioning runbook. The LOP must be on whenever Kalico starts. The bed starts at max_power 0.8 until the SSR soak test passes.
