# Octopus Pro v1.1 (STM32H723) pin map: Voron 2.4 400 + INDX

Task A4, draft 1, 2026-11-24. This is the table A7 builds printer.cfg from.

**Status key:** FINAL = taken from the BTT v1.1 pin diagram and schematic and safe to configure. PLACEHOLDER = the pin is reserved but depends on an answer from the builder (see `wiring-plan.md`, "Questions for the builder").

**Sources:** `build-docs/05-BTT-Octopus-Pro/Hardware/BIGTREETECH Octopus Pro V1.1-Pin.jpg` (dated 2023-11-02), `BIGTREETECH Octopus Pro V1.1-sch.pdf`, `generic-bigtreetech-octopus-pro-v1.1.cfg`, and the official Voron Octopus config in `build-docs/01`.

> **v1.1 is not v1.0.** On v1.1, HE0 = PA0, HE2 = PB0, MOTOR3 enable = PA2 and RGB = PB10. The Voron sample config still carries v1.0 alternatives in comments, so use only the pins below.

## 1. Stepper drivers

All four AWD drivers are BTT TMC5160T Pro V1.0 in SPI mode at 54V. All four Z drivers are TMC2209 in UART mode at 24V.

| Driver slot | Klipper section | Motor (role) | Driver | STEP | DIR | EN | CS / UART | DIAG pin (via jumper) | Power jumper | Mode jumpers | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| MOTOR0 | `stepper_x` | B drive, rear (Voron "gantry left") | TMC5160T Pro | PF13 | PF12 | !PF14 | PC4 | PG6 (M0DIAG → STOP0) | **HV** (left, MOTOR_POWER 54V) | SPI | FINAL |
| MOTOR1 | `stepper_y` | A drive, rear (Voron "gantry right") | TMC5160T Pro | PG0 | PG1 | !PF15 | PD11 | PG9 (M1DIAG → STOP1) | **HV** (left, 54V) | SPI | FINAL |
| MOTOR2_1 | `stepper_z` | Z front left | TMC2209 | PF11 | PG3 | !PG5 | PC6 | PG10, jumper **off** | **VIN** (right, 24V) | UART | FINAL |
| MOTOR3 | `stepper_z1` | Z rear left | TMC2209 | PG4 | PC1 | !PA2 | PC7 | PG11, jumper **off** | **VIN** (right, 24V) | UART | FINAL |
| MOTOR4 | `stepper_z2` | Z rear right | TMC2209 | PF9 | PF10 | !PG2 | PF2 | PG12, jumper **off** | **VIN** (right, 24V) | UART | FINAL |
| MOTOR5 | `stepper_z3` | Z front right | TMC2209 | PC13 | PF0 | !PF1 | PE4 | PG13, jumper **off** | **VIN** (right, 24V) | UART | FINAL |
| MOTOR6 | `stepper_x1` | B drive, front partner | TMC5160T Pro | PE2 | PE3 | !PD4 | PE1 | PG14, jumper **off** | **HV** (left, 54V) | SPI | FINAL |
| MOTOR7 | `stepper_y1` | A drive, front partner | TMC5160T Pro | PE6 | PA14 | !PE0 | PD3 | PG15, jumper **off** | **HV** (left, 54V) | SPI | FINAL |

Notes:

- **Why this layout.** The four Z motors stay on MOTOR2_1 to MOTOR5, exactly as in the official Voron Octopus config, so Z wiring and config match the Voron docs. The AWD front partners go on MOTOR6 and MOTOR7, which are free because INDX drives its own extruder. The 54V drivers end up in two pairs (0–1 and 6–7) with the 24V drivers between them, which spreads the heat of the big 5160T Pro modules.
- **Direction pins** are shown without `!`. Invert them during motion bring-up (A10). The Voron config inverts X, Y and Z, but AWD pairs must also agree with their partners, and that is checked on the machine.
- **SPI bus for the 5160s:** MISO PA6, MOSI PA7, SCK PA5 (hardware `spi1`, or the same three pins as `spi_software_*`). A7 picks. These pins are shared with EXP2 and the MAX31865 (CS PF8). Neither is used here because the screen is HDMI.
- **sense_resistor 0.075** on the TMC5160T Pro (BTT wiki). The 2209s use the Klipper default.
- **DIAG jumpers (settled with A9).** Fit M0 and M1 only, with `diag1_pin: ^!PG6` (stepper_x) and `^!PG9` (stepper_y). **Remove** M2 to M7. stepper_x1 and stepper_y1 get no endstop: if a partner motor had its own virtual endstop, Klipper would stop only that motor while the other three kept driving. A9 checked the BTT TMC5160T Pro schematic and confirmed the chip's DIAG1 reaches the module's DIAG pin. PG14 and PG15 are free.
- **Motor positions on the frame** follow the Voron convention (B rear left, A rear right). The LDO AWD README draws A at rear left and B at rear right, and A3's reverse gantry may move the drives. Rule that always holds: each front motor drives the **same belt** as its rear partner, and it sits diagonally opposite it. Pair them by belt, not by label. A3 confirms the physical layout.
- **Z run current: PLACEHOLDER** until the builder gives the Z motor model.

## 2. Heaters

The INDX head does its own induction heating on its own MCU. The Octopus heater outputs only drive the bed SSR and an optional chamber heater.

| Output | Pin | Use | Status |
|---|---|---|---|
| HE1 | PA3 | Bed SSR control: Omron G3NA-210B-UTU (5–24 VDC input) on a finned heatsink. Bed: Keenovo 1000 W 120V (8.3 A). `max_power: 1.0`, with 0.8 as the fallback if the heatsink runs hot (wiring-plan §10). | FINAL |
| HE2 | PB0 | Chamber heater (SSR or DC heater) | PLACEHOLDER (deferred) |
| HE0 | PA0 | **Chamber LED strips** (24V, ~14 W, ~0.6 A, PWM): `[output_pin chamber_lights]`, pwm True, cycle_time 0.005. Route and labels: wiring-plan §14. | LED+ HE0 / LED− HE0 |
| HE3 | PB11 | Reserved: chamber heater fan if the deferred heater ever gets one (24V fan only, VIN switched). FAN4 now goes to the bed fans (A13). | Reserved |
| BED-OUT | PA1 | Not used. Bed is mains-powered through the SSR, so the BED-POWER input stays empty. | — |

> **Voron warning:** some Octopus boards ship with firmware that turns every heater on at power-up. Leave the SSR control wires off HE1 until Kalico is flashed.

## 3. Thermistors

| Input | Pin | Use | Status |
|---|---|---|---|
| TB | PF3 | Bed thermistor (Keenovo NTC 100K B3950 → `Generic 3950`) | FINAL |
| T0 | PF4 | `[temperature_sensor chamber_top]`: high rear, at the head's dock/park height. Watches the INDX 60°C head-ambient limit. 100K 3950 → `Generic 3950`. | FINAL |
| T1 | PF5 | `[temperature_sensor chamber_low]`: low in the chamber, near bed level. 100K 3950 → `Generic 3950` | FINAL |
| T2 | PF6 | `[temperature_fan electronics_bay]` (A7): the bay thermistor drives the bay fans on FAN1 (PE5) directly. 100K 3950 → `Generic 3950` | FINAL |
| T3 | PF7 | `[temperature_sensor ssr_heatsink]`: the builder's metal cartridge thermistor (100K 3950 → `Generic 3950`) clamped to the SSR heatsink with thermal paste. Approved by the builder 2026-11-24. | FINAL |
| MAX31865 | CS PF8 | Not used | — |

The nozzle temperature comes from the INDX head's IR sensor, not from the Octopus.

## 4. Fans

Fan ports switch the negative side. Each port has its own voltage jumper (5V, 12V or VIN). Set it to VIN (24V) for 24V fans and for the CPAP signal, and to 12V for 12V PC fans. The onboard 12V regulator gives 4 A total; keep all 12V fans under about 2.5 A (A13 §2). Full fan plan: `build/A13/fans-exhaust-filtration-plan.md`.

| Port | Pin | Use | Fan voltage jumper | Status |
|---|---|---|---|---|
| FAN0 | PA8 | **CPAP part cooling** signal into the Turbo Kit adapter board. Klipper `[fan]`. The blower's 24V power comes straight from the LRS-350, not from this port. | VIN | FINAL |
| FAN1 | PE5 | Electronics bay: 2x GDSTIME 6020 24V skirt fans (one in, one out, cross-flow), `[temperature_fan electronics_bay]` on T2 (A7) | **VIN** | FINAL (A13) |
| FAN2 | PD12 | Noctua NF-F12 industrialPPC 12V 0.3 A exhaust fan in the back-panel port (into the builder's shared 6-inch house line), `[temperature_fan exhaust]` on chamber_top T0 (PF4), protect target 55°C + purge macro | **12V** | FINAL (A13) |
| FAN3 | PD13 | Filter (Nevermore or newer), post-commissioning phase | per filter | Reserved (A13) |
| FAN4 | PD14 | Bed fans: the builder's 4x 24V 5015 blowers on the bed supports, 2 pairs, `[fan_generic bed_fans]` + BED_FANS macro | **VIN** | FINAL (A13) |
| FAN5 | PD15 | 5160T driver cooling: the builder's printed Octopus duct with a ~120 mm fan, `[controller_fan drivers]` | **12V** | FINAL (A13) |
| FAN6, FAN7 | always on | Spare. Could feed a PSU or Pi fan. | — | — |

CPAP config notes for A7. INDX wants `min_power`, not `off_below` (INDX wiki, "Calibrating a CPAP"). BTT says the driver is at full speed above 80% duty, so start with `max_power: 0.8`. Then follow `INDX_FAN_CALIBRATE`. No hotend fan is needed because the head cools itself.

## 5. Other inputs and outputs

| Header | Pin | Use | Status |
|---|---|---|---|
| STOP0–STOP7 | PG6, PG9–PG15 | No physical endstops. X/Y are sensorless (DIAG jumpers M0/M1 → PG6/PG9), Z homes on the INDX load cell, Beacon is on USB. Leave STOP0 and STOP1 connectors empty. PG10–PG15 are free. | FINAL |
| Probe (proximity) | PC5 | Not used | — |
| BLTouch header | PB6 / PB7 | Not used | — |
| STOP2 header | PG10 | Reserved (A13): `[output_pin house_fan_demand]`, on/off demand signal to the builder's future house-fan controller, 3.3V, high = on, via an opto at his end | Reserved |
| RGB | PB10 | Case lighting, if wanted | PLACEHOLDER |
| PS-ON | PE11 | Not used | — |
| Power-Det | PC0 | Not used | — |
| USB-C | PA11 / PA12 | Host link to the Pi 5 (Klipper `[mcu]`) | FINAL |
| CAN header | PD0 / PD1 | Not used (INDX runs over USB on Kalico) | — |
| EXP1 / EXP2 | — | Not used (7" HDMI screen on the Pi) | — |

## 6. INDX head pins (on `indxmcu`, not the Octopus)

These come from the INDX wiki and are named pins in the Kalico INDX module. They are listed here so A7/A8 know what *not* to put on the Octopus.

| Function | Klipper pin | Note |
|---|---|---|
| Extruder TMC2240 | `indxmcu:motor_*`, rref 24000, 0.6 A | Fixed |
| Head part-cooling fan port | `indxmcu:part_cooling` | **Unused**, because the CPAP is on Octopus FAN0. The `[fan]` section points at `PA8` instead. |
| LEDs | `indxmcu:led`, chain_count 16 | Fixed |
| Head endstop input | `indxmcu:endstop` (3.3V logic) | Free. Not needed with sensorless X/Y. |
| Head USB port | VBUS, D+, D−, GND, GND | Optional Beacon connection (see wiring plan). **The D+ and D− labels on the head are swapped:** wire by function. |
