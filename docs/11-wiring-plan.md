# Wiring plan: Voron 2.4 400 + Bondtech INDX

Task A4, draft 1, 2026-11-24. Read it alongside `pin-map.md` (which pin does what) and `wiring-diagram.svg` (the picture).

**Status key:** FINAL means it follows directly from the vendor docs. PLACEHOLDER means it waits on an answer from the builder (section 10).

---

## 1. Power split (three supplies, one common 0V)

| Supply | Output | Feeds | Expected load | Headroom |
|---|---|---|---|---|
| **LRS-350-24** (14.6 A, 350 W) | 24V | Octopus POWER input (logic, 4x Z on TMC2209, fans) · INDX Link Board (to the head) · CPAP adapter board | Logic and fans about 1–2 A. Z placeholder, about 2 A. INDX about 60 W (2.5 A, Link Board fuse is 4 A). CPAP 60 W (2.5 A). **About 9 A total** | About 60% loaded. A 24V chamber heater would not fit on this supply (see note). |
| **LOP-600-54** (7.4 A / 400 W convection, 11.2 A with 23 CFM fan) | **52V to start**, never above about 54V | Octopus MOTOR-POWER (HV) input only, which feeds the 4x TMC5160T Pro | A few amps under fast AWD moves | Plenty |
| **RS-25-5** (5 A) | 5V | Raspberry Pi 5 via GPIO 5V pins, plus everything the Pi powers over USB | Pi 5 about 2 A, plus USB loads (screen, touch, Beacon, Link Board isolator) | Tight. See section 6. |

Each LRS-350 has three +V/−V terminal pairs, and the three 24V loads use exactly those three pairs. Anything else on 24V (extra fans) goes through the Octopus fan ports or a Wago bus, not a fourth lug on a terminal.

**LOP-600-54 cautions (from the Mean Well spec in `build-docs/10`):**

- Its over-voltage protection trips at **59.4–67.5V**, which is above the TMC5160T Pro's 56V rating. **The OVP will not protect the drivers.** Set the voltage with a meter on the output, with no drivers connected, before the first power-up. Then leave the trimpot alone.
- The AC input is a **JST VH 3-pin connector (CN1: pin 1 L, pin 2 empty, pin 3 N)**, not screw terminals. You need a VHR-3N housing and SVH-21T-P1.1 crimps, or a pre-crimped lead.
- **Earth goes through the marked mounting hole** (Class I). A printed DIN holder does not ground it. Put a ring lug with the PE wire under the screw in the marked hole.
- It is an open-frame board with live mains on it. Mount it with clearance and cover it.
- Remote sense (CN3) and Power Good are optional. The plan is to leave CN3 unconnected. Confirm this against Mean Well's installation manual before first power-up.

**Chamber heater (PLACEHOLDER, deferred).** If it ends up as a mains PTC, it gets its own SSR on HE2 (PB0). If it's a 24V heater, it will need its own supply, because the LRS-350 has no room for a 150–200 W heater on top of INDX and the CPAP.

---

## 2. Mains (AC) wiring

```
IEC inlet (switched + fused) ── L ──┬── LRS-350-24  L
                                    ├── RS-25-5     L
                                    ├── LOP-600-54  CN1 pin 1
                                    └── SSR load terminal 1 ── SSR load terminal 2 ── thermal fuse ── bed heater ── N
                           ── N ──── all PSU N terminals + bed heater return
                           ── PE ─── PSU FG terminals, LOP marked mounting hole, frame, bed plate, DIN rail
```

- Split L and N with Wago 221 lever connectors on the deck. The Voron STLs include `wago_221-415_mount_3by5`.
- Wire gauge: at least 18 AWG for mains. Use 16 AWG for the bed circuit if the bed draws more than about 8 A (for example, a 1000 W bed on 120V).
- Inlet fuse: PLACEHOLDER until the bed wattage and mains voltage are known. It has to cover the bed plus about 700 W of DC load.
- Use a 3-pin Micro-Fit/MLX connector at the bed (L, N, PE) so the bed can come off without unscrewing the SSR (Voron docs).

### Bed SSR and thermal fuse

- **SSR:** it must be AC-load, with DC control (3–32V input), for example Omron G3NA-210B DC5-24. the builder's actual model is a PLACEHOLDER. Mount it on metal (a heatsink or the deck plate). Control side: **SSR + to HE1 +, SSR − to HE1 −**. HE1 = PA3, the Voron standard wiring. Keep it disconnected until Kalico is flashed.
- **max_power** in `[heater_bed]` = SSR rating ÷ (bed watts ÷ mains volts), capped at 1.0. This is the Voron formula. A7 fills it in once the SSR and bed specs are known.
- **Thermal fuse:** wire it in series with the bed heater on the switched leg and fix it to the bed plate. The Voron docs suggest 115–125°C for beds run at 110°C or less. **the builder plans a 120°C bed, so a 125°C fuse would sit too close to the setpoint.** Use one rated around 140–150°C (the Voron SSR diagram itself shows a 150°C part). Check this against the bed's own built-in fuse, if it has one.
- Voron's docs warn that running the bed above 110°C shortens the life of the heater adhesive. This is noted here only because 120°C is above that.

---

## 3. DC wiring

| Run | From → To | Gauge | Note |
|---|---|---|---|
| 24V logic | LRS +V/−V pair 1 → Octopus **POWER** | 16–18 AWG | Ferrules in the Octopus screw terminals |
| 54V motors | LOP +V/−V → Octopus **MOTOR-POWER** | 16–18 AWG | Nothing else connects to the LOP output |
| BED-POWER | — | — | Leave empty. The bed is AC through the SSR. |
| INDX | LRS +V/−V pair 2 → Link Board 24V | AWG18 (included, 330 mm) | The included leads are only 330 mm long. If the Link Board sits further than about 0.3 m from the LRS, extend with 18 AWG. Link Board has reverse-polarity protection and a 4 A fuse. |
| CPAP | LRS +V/−V pair 3 → Turbo Kit adapter board | 20 AWG (included, 1 m) | The blower is powered directly, not from a fan port |
| CPAP signal | Octopus **FAN0** → adapter board | Included XH2.54 lead, 1 m | Plug in like a fan. Set the FAN0 voltage jumper to VIN. |
| Pi 5 | RS-25-5 +V/−V → Pi GPIO pin 2 or 4 (5V), pin 6 (GND) | 18 AWG, short | See section 6 for the Pi 5 power note |
| Pi to Octopus | Pi USB-A → Octopus USB-C | Data cable | **Remove the Octopus USB-power jumper**, so the Pi's 5V and the board's 5V don't fight (Voron prep step 3) |
| Pi to Link Board | Pi USB-A → Link Board USB-C | Data cable, quality brand | Counts toward the 2 m limit (section 5) |
| Motors | Octopus → motors | 22 AWG recommended for the 54V AWD motors. Z per the motor leads. | Micro-Fit at each motor |

---

## 4. Grounding

1. **Protective earth (PE):** connect inlet PE to the LRS-350 FG, the RS-25-5 FG, the LOP-600 marked mounting hole, the DIN rail(s), the bed plate, and one point on the frame. The frame and the CNC parts are anodized, so use a star washer under the frame lug so it bites through to bare metal. Check each bond with a meter (under 1 Ω from inlet PE pin).
2. **Common DC 0V:** tie the −V terminals of all three PSUs together at **one point** (a Wago 221 near the LRS). The Octopus needs the motor and logic supplies to share a ground (BTT manual §2.1), and the Pi's 5V supply has to share it too. Otherwise the Pi's return current flows through the USB cable shield.
3. **Optional:** bond DC 0V to PE at that same single point, and nowhere else. This keeps the DC side from floating. If you skip it, everything still works.
4. The INDX Link Cable shield is grounded at the Link Board end only, which Bondtech has already done. The Link Board's USB isolator separates the head from the Pi, so don't add any other ground strap between the head and the Pi.

---

## 5. INDX Link Board and the 2 m USB limit

Bondtech: **USB cable (Pi → Link Board) + INDX Link Cable (Link Board → head) must total 2 m or less.** Where the Link Board sits in between doesn't change the total. What matters is the length of the whole cable path from the Pi to the head.

The Link Board's own 24V leads are 330 mm long, so placing it next to the LRS is easiest.

| Segment | Length | Who fills it in |
|---|---|---|
| USB cable, Pi → Link Board | ___ m (0.3 m if they sit side by side) | the builder |
| INDX Link Cable in the kit | ___ m (**length of the one that came in the builder's kit?**) | the builder |
| Path from the Link Board to the head at the worst-case position (front corner, Z at bottom), along the real route plus slack | ___ m | the builder measures once A3 settles the routing |
| **Total, must be 2.0 m or less** | ___ | |

Rough feel for a 400 (an estimate, not a measurement):

- **Electronics bay under the deck, cable through drag chains** (bay → Z chain → gantry → head): likely 1.8–2.3 m. That's at or over the limit.
- **Umbilical from the top rear of the frame to the head:** the worst-case reach is about 0.65 m straight-line, so the cable is about 0.9–1.1 m. Bay to top rear is about 0.6 m, so the total is about 1.6–1.8 m. That fits, and it gets easier if the Pi and Link Board are mounted high on the rear of the frame.

**DECIDED 2026-11-27 (the builder): option A, Pi 5 and Link Board mounted high on the rear, next to the umbilical anchor.** Path about 0.9 m (CAD), well under 2 m. Consequences: Pi→Octopus USB about 1.2–1.5 m (a quality data cable). Link Board 24V extended from the LRS with 18 AWG red/black. Pi 5V from the RS-25-5 with **16 AWG** (trim the RS-25-5 so the Pi pins read 5.1V under load). Pi→screen micro-HDMI and touch USB about 1.5–2 m to the bottom front. Webcam on the Pi as before. The exact spot comes from the CAD study, clear of the CPAP hood and exhaust port.

*History:*  the CAD thread's routed estimate is now **about 1.9 m from the bay to the head**, which is longer than the 178 cm cable, so the bay placement probably doesn't fit. A longer Link Cable isn't allowed (2 m total rule). Moving the Link Board on its own doesn't help either. The options put to the builder: **(A, recommended) move the Pi and Link Board high on the rear near the umbilical anchor.** Pi→Octopus USB has no 2 m limit. Extend the Link Board's 24V with 18 AWG. Feed the Pi's 5V through 16 AWG, or with a local 24→5V supply. HDMI and touch cables to the bottom-front screen get longer (about 1.5–2 m). **(B)** a lower umbilical anchor. **(C)** keep the bay and test the reach. Decision pending.

**CAD estimate (chassis-model thread, 2026-11-27, ±0.15 m until modelled):** bay to rear frame about 0.2 m, up the rear vertical to a top-rear umbilical anchor about 0.65 m, umbilical to the head at the front-left corner with the gantry at its lowest about 0.85 m with slack. **That's about 1.7 m from bay to head.** With the 178 cm Link Cable starting at a Link Board in the bay plus 0.2 m of USB, the total is **1.98 m**, which fits, just. The cable reaches with about 8 cm to spare, which is less than the uncertainty in the estimate. A lower umbilical anchor on the rear panel shortens the path. A measured value comes once the electronics are modelled. E9.5 checks the reach on the real machine before the cable is fixed in place.

Decision needed: where the Pi and Link Board go, and whether the head is fed by chains or an umbilical. That depends on A3's routing and the builder's bay location.

Other INDX wiring rules:

- Set the comms switch to **USB** on both the Link Board and the head MCU PCB.
- **24V only.** Never feed the Link Board from the 54V supply.
- Use a data-rated USB cable from a known brand. Charge-only cables won't work.

---

## 6. Pi 5, 7" touch screen and Beacon

**Pi 5 power from GPIO.** When it's fed through the GPIO pins, the Pi 5 can't negotiate 5 A, so it caps its USB ports at 600 mA total. For A5: set `usb_max_current_enable=1` in `config.txt` and `PSU_MAX_CURRENT=5000` in the EEPROM config. With those set, the RS-25-5 has to supply the Pi plus everything on its USB ports. Set the RS-25-5 trimpot so the voltage at the Pi's pins is about 5.1V under load.

**7" HDMI touch screen: ZC070I-C** (Shenzhen Maitell, 1024x600 IPS, capacitive USB touch, RTD2660 driver board). Identified from the builder's photos, 2026-11-24.

- **Video:** the screen has a full-size HDMI port and the Pi 5 has micro-HDMI, so use a micro-HDMI-to-HDMI cable.
- **Touch:** the micro-USB port labelled **TOUCH** goes to a Pi USB-A port (data cable).
- **Power:** the separate micro-USB port labelled **POWER** takes 5V. **Plan: feed it from the RS-25-5 terminals with a micro-USB power pigtail**, which keeps it off the Pi's USB current budget. It still loads the RS-25-5, so measure the screen's current on first power-up (the label doesn't give it). If the RS-25-5 is too tight, the fallback is the Octopus 5V rail.
- **Backlight switch:** there's an ON/OFF switch on the board. Leave it ON. KlipperScreen blanks the display itself.
- **Lengths:** keep HDMI and touch-USB at 1.5 m or less. Mount: **bottom front (front skirt), the builder's preference, 2026-11-23**. It can move if something else needs that spot. the builder already has a micro-HDMI-to-HDMI cable. With a bay under the deck, the run to the front skirt should be about 0.6–0.8 m.

**Beacon RevH** (mesh scanner only). Two ways to connect it, and the builder picks:

- **A. Into the INDX head's USB port** (Bondtech lists Beacon as a supported accessory). There's no extra cable in the umbilical, and its traffic shares the Link Board's 12 Mbps link. **The head's D+ and D− labels are swapped, so wire by function.** It needs a USB-C-to-5-pin pigtail made with the crimp kit.
- **B. Beacon's own USB cable to the Pi.** This is a separate cable through the chain or umbilical, outside the 2 m INDX budget (normal USB limits apply). It's simpler and has no custom pigtail.

**Planned direction (2026-11-24): explore A.** It is not final until it has been tested on the machine. B stays the fallback. the builder also wants a USB webcam, and with A the webcam takes the Pi's fourth USB port. If A doesn't work out, the webcam needs a powered hub.

**Pi 5 USB ports (4 total), planned:** Octopus, INDX Link Board, screen TOUCH, USB webcam. That only works with Beacon on the INDX head's USB port (option A, the builder's planned direction). If Beacon has to fall back to its own cable (B), a powered USB hub is needed. Screen power doesn't take a port because it comes from the RS-25-5.

---

## 7. CPAP (BTT/BIQU Universal Turbo Kit WS7040-24-V200)

- Power: LRS-350 24V → adapter board (20 AWG, 1 m included). Signal: Octopus FAN0 (PA8) → adapter board (XH2.54, 1 m included). The adapter accepts a 3.3–24V PWM signal.
- **Location (A13, 2026-11-24): the stock exhaust-hood spot, top rear centre of the back panel, using BTT's `Voron-Exhaust-UTK-without-fan` hood.** The stock 60 mm exhaust fan is dropped. The new 4-inch exhaust gets its own hole in the back panel (A13 §5). The 1 m leads won't reach the bay under the deck, so extend both to about 1.5 m (20 AWG power, 2-wire signal).
- No tachometer goes back to the Octopus, so the blower's adapter tach pin stays unconnected.

---

## 8. Octopus Pro jumper checklist (before first power-up)

| Jumper | Setting |
|---|---|
| Motor power, MOTOR0, 1, 6, 7 | **HV / left (MOTOR_POWER, 54V)** |
| Motor power, MOTOR2, 3, 4, 5 | **VIN / right (main 24V)**. A TMC2209 on HV will be destroyed. |
| Mode jumpers under MOTOR0, 1, 6, 7 | **SPI** (four jumpers, per BTT manual §3.3 image) |
| Mode jumpers under MOTOR2–5 | **UART** (single jumper on the CS/UART column, per Voron prep image) |
| DIAG | M0DIAG and M1DIAG fitted. **M2–M7 removed** (settled with A9). |
| USB 5V power (MCU power from USB-C) | **Removed** |
| Fan voltage, FAN0 (CPAP signal) | VIN |
| Fan voltage, FAN1–5 | FAN1 skirt **VIN** · FAN2 exhaust Noctua **12V** · FAN3 filter TBD · FAN4 bed blowers **VIN** · FAN5 driver duct **12V**. Set each before plugging in (a 12V fan on VIN burns out). |
| Probe voltage | Not used |
| CAN 120R | Not used |
| MAX31865 DIP | Not used |

**Check before plugging in any driver:** with the jumpers set and **no drivers fitted**, power up each supply on its own and measure VM at each driver socket. MOTOR0/1/6/7 should read about 52V. MOTOR2–5 should read about 24V.

---

## 9. Placeholders carried into A7

- Z motor run current (Z motor model unknown).
- Bed heater: thermistor type, wattage, `max_power` (SSR rating).
- Chamber heater (HE2, PB0) and chamber thermistor (T0, PF4).
- Fan models and jumpers on FAN1–FAN5 (ports settled in A13).
- Case lighting on RGB (PB10).

---

## 10. the builder's answers (2026-11-23) and what they settle

| # | Answer | What it means for the wiring |
|---|---|---|
| 1 | Electronics under the deck, Voron style. the builder can build a dedicated enclosure if needed. | Standard bay. **Recommended:** a cover or enclosure over the LOP-600, because it's open-frame with live mains on the board. The other parts are fine as Voron does them. |
| 2 | Umbilical | See §5. Fits the 2 m rule only just (below). |
| 3 | INDX Link Cable is **178 cm** | That leaves **22 cm or less for the Pi → Link Board USB cable**. Mount the Link Board right next to the Pi in the bay and use a short (about 15–20 cm) USB-C to USB-A data cable. **Don't get a longer Link Cable.** It would break the 2 m rule. If 178 cm can't reach the head via bay → rear frame → umbilical, the fix is to move the Pi and Link Board higher on the rear, not a longer cable. Check this with a string along the real route once the frame is up. |
| 4 | Keenovo 400x400, **1000 W, 120V AC**. Thermistor: **NTC 100K, Beta 3950** (Keenovo page). Separate thermal fuse (owns it, rating to confirm). | `[heater_bed]` sensor_type **Generic 3950**, sensor_pin PF3. 1000 W ÷ 120V = **8.3 A**. Bed circuit wiring: 16 AWG. Keenovo leads: white = heater, red = thermistor. Bond the bed plate to PE (Keenovo gives no ground instructions, so this follows the Voron rule). Thermal fuse: **150°C** (decided; installed per the build thread). The bed's temperature comes from the Keenovo heater's built-in NTC only. |
| 5 | **Omron G3NA-210B-UTU** (genuine, confirmed by photo): 24–240 VAC 10 A load, 5–24 VDC input. Finned black DIN-rail heatsink. | Correct part. -UTU is the UL/CSA-marked version of the G3NA-210B, with the same 5–24 VDC input. 8.3 A is 83% of its 10 A rating, and that rating assumes Omron's heatsink (Y92B-N50) at 40°C ambient or less. **Start at `max_power: 0.8`** (A10 runbook, because the heatsink's rating is unknown). **Raise to 1.0** after the soak test passes, on these conditions: (a) the heatsink is a Y92B-N50 or equivalent (**check for markings**, since the photo can't show its thermal rating); (b) thermal paste or pad between the SSR and the heatsink; (c) fins vertical and in the bay fan's airflow. Commissioning check: after a 30-minute soak at 120°C, the heatsink should be warm but touchable (under about 60–70°C). Optional: put a spare thermistor on the heatsink (T3, PF7) as a `temperature_sensor ssr_heatsink`. If it runs hot, stay at 0.8 and improve the airflow. |
| 6 | Has many 40–140 mm PC fans, asks for choices | See "Fan choices" below. |
| 7 | Screen answered (ZC070I-C, bottom front) | §6 |
| 8 | Beacon on the INDX head's USB port: yes | §6 option A. The webcam takes the 4th Pi port. |
| 9 | CPAP wherever is recommended, at the back | **BTT's default: the Voron 2.4 exhaust housing at the top rear**, using their `Voron-Exhaust-UTK` parts (with-fan or without-fan versions, in `build-docs/12-.../3D Model/Voron2.4&Trident/exhuast parts`). The hose then joins the umbilical to the head. The included 1 m power and signal leads won't reach the bay, so extend both to about 1.5 m (20 AWG). |
| 10 | Has many thermistors, needs help with location and wiring | See "Chamber thermistor" below. |
| — | LOP ground? | Yes, it's covered: §1 and §4. The LOP has **no FG screw terminal**. Earth goes on a ring lug under the screw in the **marked mounting hole**. The printed DIN holder doesn't make that connection, so it has to be a wire. |

### Inlet fuse and mains gauge (now that the bed is known)

At 120V the worst-case draw is the bed (8.3 A) plus the PSUs (about 3–5 A), so roughly **12–13 A**. Use an IEC inlet with switch and fuse rated **15 A (UL)**, with a **12–15 A slow-blow fuse**. Run **16 AWG from the inlet to the Wago L/N split and on the bed circuit**, and 18 AWG to each PSU. It needs its own 15 A wall circuit, not a power strip shared with other loads.

### Fan choices (settled in A13, 2026-11-24)

Full plan: `build/A13/fans-exhaust-filtration-plan.md`. Summary:

| Job | Fans | Port | Control |
|---|---|---|---|
| Electronics bay | 2x GDSTIME 6020 24V skirt fans (VIN), one in and one out, crossing the driver row and then the SSR heatsink | FAN1 (PE5) | `[temperature_fan electronics_bay]` on T2 (PF6) |
| 5160T drivers | the builder's printed Octopus duct with a ~120 mm **12V** fan (jumper 12V) | FAN5 (PD15) | `[controller_fan drivers]`, all steppers |
| 4-inch exhaust into the builder's shared 6-inch house line | 1x **12V** 120 mm Noctua (jumper 12V) in a slim printed port on the **back panel** (not on top: shelf above), backdraft damper + blast gate | FAN2 (PD12) | `[temperature_fan exhaust]` on chamber_top T0 (PF4): 55°C protect, plus purge macro |
| Bed fans | the builder's 4x 24V 5015 blowers (VIN) on the bed supports, 2 pairs. 4x 140 mm don't fit: only 24.5 mm deck to heater (Voron CAD). | FAN4 (PD14) | `[fan_generic bed_fans]` + BED_FANS macro |
| Filter (Nevermore or newer) | Post-commissioning phase | FAN3 (PD13) reserved | - |
| Chamber heater fan (deferred) | Only if a heater is ever fitted, 24V | HE3 (PB11) reserved | - |

**12V rail:** the Octopus makes 12V on board (4 A). Keep all 12V fans under about 2.5 A in total. With the skirt and bed fans on 24V, at most the exhaust and driver-duct fans use 12V (about 1 A at most), so no separate buck converter is needed unless very high-current fans are chosen. 3-pin and 4-pin PC fans: connect red and black only.

**Fan wiring runs:** skirt and driver fans stay in the bay. Bed blowers: about 0.6 m through a deck cutout, one plug per pair. Exhaust: about 1.0–1.2 m from the top rear port down the rear frame, with a 2-pin plug at the port so the back panel can come off. Use 22–24 AWG twisted pair and JST-XH 2-pin at the Octopus.

### Thermistors: chamber top, chamber low, electronics bay (decided 2026-11-24)

the builder owns all three. They're 100K NTC Beta 3950, so Klipper `sensor_type: Generic 3950`. Each goes to a 2-pin JST-XH header on the Octopus (the board has the 4.7 kΩ pull-ups). Thermistors have no polarity.

| Sensor | Octopus | Where | Route and lead length to cut* |
|---|---|---|---|
| Chamber top | **T0, PF4** | High at the rear, about level with where the head parks at the docks. 30–50 mm off the rear or side panel, clear of gantry travel (the gantry moves in Z, so mount it on the frame or panel, not the gantry). Out of the CPAP and exhaust airflow. | Down the rear frame extrusion slot, through the deck pass-through to the Octopus. **About 1.1 m.** |
| Chamber low | **T1, PF5** | Low in the chamber, about 50 mm above the bed surface, on a side or rear panel. Not touching the bed or in the bed fans' stream. | Short drop through the deck. **About 0.5 m.** |
| Electronics bay | **T2, PF6** | In free air near the Octopus drivers, not touching any heatsink or the PSUs | Inside the bay. **About 0.3 m.** |
| SSR heatsink (approved) | T3, PF7 | the builder's metal cartridge thermistor, clamped into a hole or clip on the heatsink with thermal paste | Inside the bay. About 0.3 m. |

\*These lengths are estimates for a 400 with the bay under the deck. Measure the real route and add about 10 cm.

**Plugs and wire:**
- **Board end:** JST-XH 2.54 mm 2-pin housing (XHP-2) with SXH crimps.
- **Chamber sensors:** add a 2-pin Micro-Fit 3.0 inline where the wire passes through the deck (the Voron practice), so a panel or the deck can come out without cutting wires. Bay sensors don't need one.
- Extend the leads with twisted pair, 24–26 AWG (or the thermistor's own lead if it's long enough). Solder and heat-shrink the joints.
- Keep the thermistor runs at least a few cm away from the 54V motor wires and the mains, or cross them at right angles. Fix the bead in free air with a printed clip or Kapton, not glued to metal (except the SSR one).

---

## 11. Still open

1. ~~Thermal fuse~~: 150°C.
2. ~~SSR~~: G3NA-210B-UTU confirmed. Heatsink part number or markings, if any.
3. ~~Which fans~~: ports settled (A13). Fan models: the builder's labels (A13 §8).
4. ~~Thermistors~~: decided (T0 chamber top, T1 chamber low, T2 bay, all Generic 3950).
5. Optional: case lighting, and the IEC inlet you have.
