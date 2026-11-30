# A13: Enclosure fans, exhaust and filtration plan

Voron 2.4 R2 400 + Bondtech INDX. Draft 2, 2026-11-24 (reworked around the builder's fans and his house exhaust line).

The INDX tools have their own hotend cooling, and part cooling is the CPAP on FAN0. So this plan covers only the frame and enclosure fans: the electronics bay, the 5160T drivers, the bed fans, the 4-inch exhaust, and a filter later on.

**Status key:** FINAL = settled. PLACEHOLDER = waiting on an answer from the builder (section 8).

---

## 1. What goes where (summary)

| Job | Fans | Octopus port | Pin | Control | Status |
|---|---|---|---|---|---|
| CPAP part cooling (unchanged) | BTT Turbo Kit WS7040 | FAN0 | PA8 | `[fan]` | FINAL |
| Electronics bay (skirt) | **the builder's 2x GDSTIME 60x20 mm 24V** in parallel (third one is the spare) | FAN1 | PE5 | `[temperature_fan electronics_bay]` on bay thermistor T2 (PF6) | FINAL, jumper **VIN** |
| 4-inch exhaust into the builder's shared 6-inch house line | **Noctua NF-F12 industrialPPC 12V 0.3 A** in a slim back-panel port, plus a backdraft damper and a blast gate (§5) | FAN2 | PD12 | `[temperature_fan exhaust]` on chamber_top T0 (PF4), plus a purge macro | Port FINAL, jumper **12V**, model PLACEHOLDER |
| Filter (Nevermore or newer), later | Whatever the chosen design uses | FAN3 | PD13 | Reserved, post-commissioning phase | Reserved |
| Bed fans (chamber heating) | **the builder's 4x 24V 5015 blowers** on the bed supports (4x 140 mm don't fit, §4), wired as 2 pairs | FAN4 | PD14 | `[fan_generic bed_fans]` + macro using heater_bed, chamber_top, chamber_low | FINAL, jumper **VIN** |
| 5160T driver fan | **the builder's printed duct over the Octopus with a ~120 mm fan** | FAN5 | PD15 | `[controller_fan drivers]` (on while the motors are enabled) | FINAL, fan is **12V**, jumper **12V** |
| Chamber heater fan (deferred) | - | **HE3** | PB11 | `heater_fan` or `fan_generic`, 24V only | Reserved |

FAN4 was earlier kept for a chamber heater fan. The heater is deferred, so FAN4 now goes to the bed fans. If a heater ever arrives with its own fan, that fan goes on the spare heater output HE3 (PB11). HE3 switches VIN (24V), so the fan must be a 24V one.

FAN6 and FAN7 are always on and stay spare.

**Fans only need to match voltage within one port**, because each port has its own jumper. Mixing 12V and 24V across ports is fine.

**The 6-inch house duct fan is out of scope (the builder, 2026-11-24).** The printer's exhaust logic ignores it. Later, the builder plans his own controller (Arduino or similar) that combines demand signals from all the printers and the spray booth to switch the house fan, and maybe set its speed. When that happens, this printer only outputs **on or off: "I want the house fan"**. Reserved pin: **PG10** (STOP2 header, free), as `[output_pin house_fan_demand]`, 3.3V logic, high = on. The EXHAUST macro sets it on for print and purge modes and off for protect. Feed it through an opto-isolator at the builder's controller. Keep that signal low-voltage and isolated from the house fan's mains side. Nothing is needed now.

---

## 2. Fan voltage and the Octopus 12V rail

- The Octopus makes its own 12V with an onboard switch-mode regulator fed from the 24V logic input (BTT manual §2.1; the regulator's inductor is on the v1.1 schematic). **No separate 12V supply is needed.**
- **Every fan port has its own voltage jumper (VIN = 24V, 12V or 5V).** the builder's 12V PC fans and any 24V fans can share the board. Set each port's jumper to match its fans **before** plugging them in. A 12V fan on a VIN jumper will burn out.
- The 12V rail is rated at **4A total**, and BTT says not to load it to the limit. **Planning cap: 2.5A for all 12V fans together.** That cap is my own margin, not a BTT number.
- Each fan port's MOSFET (ES3400) handles far more than a fan bank needs. The limit that matters is the rail, plus the 2-pin XH connector (about 3A).

**12V budget (typical PC fan currents; fill in from the builder's fan labels):**

| Fans | Typical current each | Total |
|---|---|---|
| 2x 60 mm skirt | the builder's GDSTIME 6020s are **24V** (VIN) | 0 A |
| 1x ~120 mm driver duct fan, **12V** (FAN5 on the 12V jumper) | 0.1–0.3 A | 0.1–0.3 A |
| 4x 5015 bed blowers | the builder's are **24V** (VIN), so they don't load the 12V rail | 0 A |
| 1x Noctua NF-F12 industrialPPC, **12V 0.3 A** (FAN2 on the 12V jumper) | 0.3 A | 0.3 A |
| **Total** | | **about 0.15–0.6 A (just the exhaust and driver fans), well under the 2.5 A cap. No extra buck converter needed.** |

A high-pressure **12V** exhaust fan (for example a 3000 rpm industrial fan, about 0.3–0.6 A) still fits. If the exhaust fan is **24V**, set FAN2 to VIN and it doesn't count against the 12V rail at all.

You'd only need a separate 24V-to-12V buck converter if the builder picks unusually high-current 12V fans, for example server fans at 1A or more each (one bed-fan design online uses 12 W server fans).

**3-pin vs 4-pin PC fans.** The Octopus switches the fan's negative wire on and off (PWM), so speed control works through the fan's power, not its PWM wire.
- 3-pin fans: connect red and black only. Leave the tach (yellow) open.
- 4-pin fans: connect red and black only, and leave the PWM (blue) and tach wires open. The fan then runs at full internal speed, and Klipper slows it by switching power.
- Some 4-pin fans click or stall at low duty when they're switched this way. If one does, raise its `min_power` or `off_below`, or use it on/off only. Bed fans and the exhaust are the ones that need smooth low speeds, so test those first.
- Optional: tach wires can go to a free STOP pin (PG10–PG15, which have pull-ups) as `tachometer_pin`, so Mainsail shows RPM and you can spot a dead fan. This is not needed to start.

---

## 3. Electronics bay

### 3a. Skirt fans: the builder's 2x GDSTIME 60x20 mm 24V

Use two of the builder's three GDSTIME 6020 24V fans, and keep the third as a spare. FAN1 jumper = **VIN**.

- **Where:** the stock Voron fan positions in the side skirts (`side_fan_support_x2`, `[a]_fan_grill_*`). The 400 mm skirts are still the deferred skirt mod, so the fan openings will come from whatever 400 skirt design is used. Keep the stock 60 mm positions.
- **Airflow:** set up a cross-flow. One fan blows **in** on one side and the other blows **out** on the opposite side, so air sweeps across the Octopus driver row and the SSR heatsink on its way through. Two fans both blowing in only pressurise the bay. Put the intake on the side with the Octopus and the outlet on the side past the SSR, so the hottest part (the SSR) is last in line. Fin direction: the SSR heatsink fins should run in the direction the air flows (A4 §10).
- **Control (FINAL, already in A7's printer.cfg):** `[temperature_fan electronics_bay]` on FAN1, with sensor T2 (PF6). Watermark, target 40°C (placeholder), `min_speed 0.3`, `shutdown_speed 1.0`.
- **Bay thermistor placement (T2):** mount it **downstream of the drivers, upstream of the outlet fan**, about 20–30 mm above the Octopus heatsinks, in the airflow but not touching any part. Then it reads the air that has crossed the drivers, which is what the fans need to react to. Keep it at least 50 mm from the SSR heatsink, because the SSR has its own sensor (T3) and protective macro.
- **Tuning at bring-up:** with the bay closed, run a print-length motion test (A10 phase 6) plus a bed soak (C1a). If the bay goes above about 45°C, lower `target_temp` to 35. If the fans cycle a lot, raise `max_delta` to 3.

### 3b. 5160T driver cooling: the builder's printed Octopus duct

The four TMC5160T Pro modules at 52–54V are the hottest parts in the bay. the builder already has a **printed duct that sits over the Octopus with a large (~120 mm) fan blowing onto the drivers**. Use it as is. It replaces the 2-fan bracket from draft 1.

- **Check before final assembly:** the 5160T Pro modules with their heatsinks are taller than stock drivers. Fit the duct with the drivers installed and make sure it clears the heatsinks with a few mm of air gap, and that the duct outlets sit over MOTOR0–1 and MOTOR6–7 (the 5160T pairs at the ends of the row).
- **Port:** FAN5 (PD15), as `[controller_fan drivers]`. It's tied to the steppers, not to the bay thermistor, because the drivers heat up the moment the motors are energised, before the bay air warms. **The duct fan is 12V (the builder, 2026-11-24): FAN5 jumper = 12V.**
- Airflow: the duct fan pulls bay air in and blows it down through the drivers. The skirt cross-flow (§3a) then carries that warm air past the SSR and out.

```ini
[controller_fan drivers]           # FAN5 (PD15). the builder's Octopus duct fan, 12V: jumper 12V
pin: PD15
stepper: stepper_x, stepper_x1, stepper_y, stepper_y1, stepper_z, stepper_z1, stepper_z2, stepper_z3
fan_speed: 1.0                     # lower to 0.6-0.8 after checking driver temps, if noisy
idle_timeout: 120                  # keep cooling 2 min after motors turn off
idle_speed: 0.5
kick_start_time: 0.5
```

(`[controller_fan]` defaults to watching `heater: extruder` as well. On INDX the extruder heater lives on the head, so the stepper list is what matters here.)

---

## 4. Bed fans: are 4x 140 mm workable under the 400 bed?

**Short answer: no, not under the bed. There is only about 24 mm of height between the deck panel and the bed heater, and a 140 mm fan is 25 mm thick before you leave it any room to breathe.** I measured this in the official Voron 2.4 R2 CAD (§4e). The bed's height doesn't change with printer size, so a 400 has the same gap as a 250.

**Recommended instead: 4x 5015 blower fans on the two bed-support extrusions**, blowing sideways through that 24 mm gap. This is the usual Voron 2.4 bed-fan setup (for example "Simple Voron 2.4 Bed Fans" on Printables: one M5 bolt and T-nut per fan into the 2020). On a 400, use two per extrusion, with the outlets pointing outward to the left and right. Warm air leaves from under the bed edges and rises up the side walls, which mixes the chamber well. A 400 bed is large, so four blowers rather than the usual two makes sense.

If you'd rather use your 140 mm fans for chamber circulation, they can't go under the bed. Two possibilities, both weaker than blowers under the bed:
- 80–92 mm fans lying flat in the strip of deck behind the bed (about 95 mm deep in the CAD). A 140 is too wide for that strip.
- Mounting the bed higher on taller spacers. That costs Z travel and changes the stock bed mounting, so I don't recommend it.

### 4a. Space for the blowers

- The bed-support extrusions lie on the deck under the bed (2020, top surface 4.5 mm below the heater). A 5015 blower bolted to the side of one fits in the 24 mm gap with a few mm to spare.
- Keep the blowers clear of the thermal fuse (on the bed plate near the rear edge), the bed heater and thermistor leads, and the deck-panel cable cutouts.
- **Future filter conflict:** many filters (Nevermore family) also use the under-bed or rear-deck space. Wire the blowers as **two pairs** (left pair, right pair) with a plug on each pair, so a pair can come out later if it has to.

### 4b. Heat

- The blowers sit right under a 120°C heater, in a chamber that can reach 55–60°C. **Use ball-bearing 5015s rated for at least 70°C, not sleeve bearings.** Printed mounts in ASA or ABS, not PLA or PETG.
- **the builder has 4x 24V 5015 blowers: use them. FAN4 jumper = VIN.**

### 4c. Outrunning the bed

- The bed is 1000 W, starting at `max_power 0.8` (800 W) until the SSR soak test passes. That's about 0.5 W/cm² over 400 x 400, which is good, but air blown under the bed can still pull heat out faster than the heater supplies it. Forum reports show a single strong fan outrunning a bed. The Voron forum also warns that air blowing across the bed can make the edge thermistor read low while the middle of the plate runs hotter.
- So the macro (§4d) only starts the fans **after the bed reaches its target**. It caps their speed (start at 40%) and backs off if the bed falls more than 3°C below target.
- **SSR:** bed fans make the heater work harder, which loads the SSR more. **Run the C1a/C1b SSR soak tests with the bed fans ON** (worst case). I've flagged this for the commissioning runbook.

### 4d. Control (port FAN4, PD14)

The fans heat the chamber, so they run **while the chamber is below target** and stop when it reaches target. That's the opposite of a cooling `temperature_fan`, so it needs a small macro loop:

```ini
[fan_generic bed_fans]             # FAN4 (PD14). the builder's 4x 24V 5015 blowers as 2 pairs. Jumper VIN
pin: PD14
max_power: 1.0
kick_start_time: 0.5
off_below: 0.15                    ### PH set to the lowest speed the fans reliably spin at

[gcode_macro BED_FANS]
description: BED_FANS CHAMBER=<target C> [SPEED=0.4]. CHAMBER=0 turns them off.
variable_chamber: 0
variable_speed: 0.4
variable_chamber_max: 55          # INDX head ambient limit is 60 C, so stay 5 C under
gcode:
    SET_GCODE_VARIABLE MACRO=BED_FANS VARIABLE=chamber VALUE={ [params.CHAMBER|default(0)|float, chamber_max]|min }
    SET_GCODE_VARIABLE MACRO=BED_FANS VARIABLE=speed VALUE={ params.SPEED|default(0.4)|float }
    {% if params.CHAMBER|default(0)|float > 0 %}
        UPDATE_DELAYED_GCODE ID=_bed_fans_loop DURATION=1
    {% else %}
        UPDATE_DELAYED_GCODE ID=_bed_fans_loop DURATION=0
        SET_FAN_SPEED FAN=bed_fans SPEED=0
    {% endif %}

[delayed_gcode _bed_fans_loop]
gcode:
    {% set m = printer["gcode_macro BED_FANS"] %}
    {% set bed = printer.heater_bed %}
    {% set top = printer["temperature_sensor chamber_top"].temperature %}
    {% if bed.target < 60 %}
        SET_FAN_SPEED FAN=bed_fans SPEED=0          # bed off or low-temp material: no chamber heating
    {% elif bed.temperature < bed.target - 3 %}
        SET_FAN_SPEED FAN=bed_fans SPEED=0          # let the bed recover first
    {% elif top >= m.chamber %}
        SET_FAN_SPEED FAN=bed_fans SPEED=0          # chamber at target
    {% elif top >= m.chamber - 5 %}
        SET_FAN_SPEED FAN=bed_fans SPEED={ m.speed * 0.5 }   # nearly there: half speed
    {% else %}
        SET_FAN_SPEED FAN=bed_fans SPEED={ m.speed }
    {% endif %}
    UPDATE_DELAYED_GCODE ID=_bed_fans_loop DURATION=5
```

- **Use:** in PRINT_START for ABS/ASA, `BED_FANS CHAMBER=50` during heat soak and the print. For PLA/PETG, no call (fans stay off). In PRINT_END and CANCEL_PRINT, `BED_FANS CHAMBER=0`.
- `chamber_low` (T1) isn't needed for control. Watch it in Mainsail: the gap between chamber_low and chamber_top shows how well the bed fans are mixing the air. If the gap is more than about 10°C, the fans are too slow or blocked.
- Start with `SPEED=0.4`. Raise it only if the chamber is slow to heat **and** the bed holds target with headroom (heater duty under about 80%).

### 4e. Under-bed gap (measured in the Voron CAD)

From `build-docs/01-Voron-2.4R2/CAD/Voron_2.4r2_Assembly_STEP.zip` (official 2.4 R2 assembly, modelled at 250 size; bed height is the same at every size), bounding boxes of the parts:

| Part | Z range (mm) |
|---|---|
| Deck panel | −42.1 to −38.1 (top flush with the bottom frame extrusions) |
| Bed-support extrusions (2020) | −38.1 to −18.1 |
| Bed heater (underside of the plate) | −13.6 to −10.1 |
| Thermal fuse | −16.1 to −10.1 |
| Bed plate | −10.1 to −2.3 |
| Z motor units | −108 to −57 (below the deck, in the electronics bay) |

**Deck to heater: 24.5 mm. Top of the bed supports to heater: 4.5 mm.** Behind the bed, the deck runs about 95 mm further back than the plate's rear edge, with about 18 mm in front.

**Measured on the builder's machine (2026-11-24): 27.5 mm ± 0.5 mm** from the top of the coroplast deck to the underside of the bed (3 readings, same each time). That's 3 mm more than the CAD. **4x 5015 blowers fit** (about 20 mm tall on their side, with clearance). A 140 x 25 mm fan still doesn't fit: it would leave about 2.5 mm to breathe.

---

## 5. 4-inch exhaust out of the house

### 5a. Layout decision: the CPAP keeps the stock hole, and the exhaust gets a new one

- The BTT Turbo Kit is designed for the **stock Voron exhaust spot, top rear centre of the back panel** (`Voron-Exhaust-UTK-without-fan`, which BTT recommends because it fully encloses the blower for low noise). Keeping the CPAP there means no new CPAP parts to design, and its hose joins the umbilical at the top rear, as already planned.
- The stock 60 mm exhaust fan goes away (the "without-fan" housing has none). **The new 4-inch exhaust port replaces it, in its own new hole in the back panel.**
- **Nothing goes on top of the printer.** the builder has a shelf above with less than 4 inches of room, so there's no top hat and no top exhaust. The duct leaves from the **back panel**.

### 5b. the builder's house exhaust line (2026-11-24)

```
 printer back panel ──► 4" duct, ~2 ft straight up ──► T into the shared 6" line
 6" line: one 90° bend + 2 other T's (other printers); this printer is on the middle T
 ──► ~6 ft ──► 6" inline fan (up to 402 CFM, turned well down while printing) ──► 90° ──► outside
```

What this changes:
- **The house fan already pulls on this branch.** The printer fan doesn't have to push air out of the building. It only needs to move air up 2 ft into the T, and the suction in the 6-inch line helps. **So an ordinary 120 mm PC fan is enough. The high-pressure fan from draft 1 isn't needed.**
- **That suction is always there**, even when the printer's own fan is off. Without a way to close the branch, the house fan would keep drawing air out of the chamber. That makes heat soak for ABS/ASA hard, works against the bed fans, and pulls dust in through every gap. → **Fit a 4-inch blast gate (slide gate) on this branch**: mostly closed while printing ABS/ASA, open for PLA/PETG and for the post-print purge.
- **Other printers share the line.** When the house fan is off or low, another printer's exhaust can push back down this branch into the chamber. → **Fit a 4-inch backdraft damper.** Use a light, low-cracking-pressure type, because a PC fan doesn't push hard. A spring damper with a soft spring, or a gravity flap in a vertical run so it falls shut.
- **Later (optional):** swap the manual blast gate for a motorized 4-inch damper that Klipper opens and closes. Pick one with a 24V DC (or 12V DC) actuator, not 24V AC. It would need one switched output (HE3 if the chamber heater never comes, or a free pin through a small MOSFET or relay board). Add this to the "switch the house fan from Klipper" project (§1).

### 5c. The port (new printed part): slim enough for 4.5 inches

the builder will have **4.5–5 in (114–127 mm) behind the printer**, and can pull the printer forward a little if needed. The 4-inch duct itself is about 105–107 mm across (semi-rigid aluminium), so anything running up the back of the printer needs at least that much. The port is designed so it is **no deeper than the duct**: the fan sits inside the box, flat against the panel, not sticking out behind it.

```
   side view                              back view
                 ▲ 4" duct up to the T
          ┌──────┴──────┐                 ┌──────────────┐
          │ 100 mm OD   │ collar          │   ( 4" )     │ collar, axis vertical
          │ collar      │                 │              │
 panel ─┤ ├─────────────┤                 ├──────────────┤
        │ │ turning     │                 │              │
        │ │ space       │                 │  ┌────────┐  │
        │ │ ┌──┐        │                 │  │ 120 mm │  │
        │═│ │fa│   ─►   │                 │  │  fan   │  │
        │ │ │n │        │                 │  └────────┘  │
          └─┴──┴────────┘                 └──────────────┘
          ◄── ~108 mm ──►                 ◄── ~130 mm ──►
```

- **Box:** about **130 mm wide, 108 mm deep (from the panel's outer face), 230 mm tall** (fan 120 + turning space + collar 50 + walls). Rounded inside corners so the air turns smoothly.
- **Fan:** 12V 120 mm Noctua, 25 mm thick, mounted flat against the inside of the box's panel wall, over the panel hole, blowing **out** of the chamber into the box. Air turns up inside the box's 80 mm of depth behind the fan and leaves through the collar. Nothing sticks into the chamber, so nothing can catch the gantry, belts or umbilical.
- **Collar:** vertical, **100 mm OD, 50 mm tall**, with a bead so the 4-inch duct (about 102 mm ID) slides over and takes a clamp. Its back edge sits about 105 mm off the panel. Turn the clamp screw sideways so it doesn't add depth.
- **Depth:** about **108 mm behind the back panel**, which fits 4.5 in (114 mm) with roughly 6 mm to spare. **Minimum room needed: about 4.3 in (110 mm)** from the panel's outer face to the wall. If anything else on the back of the printer sticks out further than the panel (panel clips, motor covers, the CPAP hood), measure from that instead. 5 in gives comfortable room for fingers, clamps and the damper.
- **Panel cut-out:** a 116 mm round hole plus 4 holes on the 105 mm square fan pattern. An **inner clamp ring** on the chamber side sandwiches the ACM, so the screws don't pull through.
- **Mount point:** the box has **two side arms to the rear frame** (rear vertical extrusion, or the top rear horizontal extrusion) with M5 T-nuts. The weight of the duct, damper and gate hangs on the frame, not on the 3 mm panel. The arms run along the panel, so they add no depth.
- **Damper and blast gate:** they go in the 4-inch vertical run above the collar. A 4-inch blast gate body and a damper are a little wider than the duct, so put them **at or above the printer's top edge**, where the shelf leaves more room behind (check), with the gate's slide pointing sideways along the wall, not out from it. If there's no room there, they can go further up near the T.
- **Where on the back panel:** the **upper part, on the side away from the umbilical entry**, at least 30 mm clear of the CPAP hood. The collar should end just below the top frame edge so the duct runs straight up past the back of the shelf. Final position after the dock fit test (stage F) and once the umbilical route is fixed. Also check it doesn't collide with a Pi or Link Board mount if those move to the rear (A4 §5).
- **Which Noctua:** a static-pressure model (the F12 line, e.g. NF-F12 PWM or an industrialPPC version) suits a fan pushing into a duct better than an airflow model like the S12 or P12. With the house fan pulling on the line, a standard F12 should be plenty. 4-pin is fine: wire red and black only (§2), and check that it runs smoothly at low duty.
- **Modelled (2026-11-24) for the builder's NF-F12 industrialPPC 12V 0.3 A:** `build/A13/exhaust-port/` (STL, STEP, parametric source, assembly notes). One change from the sketch above: the fan bolts to the back panel first (clamp ring inside, M4x40 through ring + ACM + fan), then the box slides over it, because a 120 mm fan can't go in through the collar.

### 5d. Control (port FAN2, PD12)

One `temperature_fan` does three jobs: chamber over-temperature protection for the INDX 60°C head-ambient limit, light venting during prints, and a full-speed purge after printing.

```ini
[temperature_fan exhaust]          # FAN2 (PD12). 12V 120 mm Noctua: jumper 12V
pin: PD12
sensor_type: Generic 3950
sensor_pin: PF4                    # chamber_top (T0). See note below
min_temp: 0
max_temp: 85
target_temp: 55.0                  # default: only runs if the chamber gets near the INDX limit
control: watermark
max_delta: 2.0
min_speed: 0.0
max_speed: 1.0
shutdown_speed: 1.0                # Klipper shutdown: vent the chamber
kick_start_time: 0.5
off_below: 0.15                    ### PH lowest reliable speed
gcode_id: EXH
```

> **As built in A7's printer.cfg (2026-11-24), which is the source of truth:** `[temperature_sensor chamber_top]` stays on PF4. The exhaust `temperature_fan` reads it through `sensor_type: temperature_combined`. Kalico's watermark control sends 0 below target, so `EXHAUST MODE=print SPEED>0` uses TARGET=1 with MAX_SPEED=SPEED (steady venting), and purge uses TARGET=1 at full speed. Kalico deprecates `off_below`, so the exhaust and bed fans use `min_power: 0.15` (placeholder). The macro below is the original sketch; use A7's version.

```ini
[gcode_macro EXHAUST]
description: EXHAUST MODE=print|purge|off|protect [SPEED=0.2] [MINUTES=10]
gcode:
    {% set mode = params.MODE|default("protect")|lower %}
    {% if mode == "print" %}       # light venting during a print (slight negative pressure vs the CPAP inflow)
        SET_TEMPERATURE_FAN_TARGET TEMPERATURE_FAN=exhaust TARGET=55 MIN_SPEED={ params.SPEED|default(0.2)|float } MAX_SPEED=1.0
    {% elif mode == "purge" %}     # full speed after the print, then back to protect
        SET_TEMPERATURE_FAN_TARGET TEMPERATURE_FAN=exhaust TARGET=55 MIN_SPEED=1.0 MAX_SPEED=1.0
        UPDATE_DELAYED_GCODE ID=_exhaust_purge_end DURATION={ (params.MINUTES|default(10)|float * 60)|int }
    {% else %}                     # protect / off: fan only runs if the chamber reaches 55 C
        SET_TEMPERATURE_FAN_TARGET TEMPERATURE_FAN=exhaust TARGET=55 MIN_SPEED=0 MAX_SPEED=1.0
    {% endif %}

[delayed_gcode _exhaust_purge_end]
gcode:
    EXHAUST MODE=protect
```

- **Blast gate (§5b):** open for PLA/PETG and for the purge, mostly closed for ABS/ASA heat soak and printing. The house fan's suction does most of the work whenever the gate is open, so the printer fan's speed matters less than in draft 1.
- **PLA/PETG:** `EXHAUST MODE=print SPEED=0.3` in PRINT_START (keeps the chamber cool and fumes moving).
- **ABS/ASA:** `EXHAUST MODE=print SPEED=0` (protect only), or a very low speed to offset the CPAP's inflow. Venting costs chamber heat, and the filter (§6) handles fumes during the print once fitted.
- **PRINT_END / CANCEL_PRINT:** `EXHAUST MODE=purge MINUTES=10`.
- The **55°C protect target** means that even with everything else off, the exhaust pulls hot air out before the head reaches its 60°C ambient limit. It works alongside A8's INDX limits; it doesn't replace them.

### 5e. Wiring

- 2-wire fan lead from the port at the top rear, down the rear frame to the bay, about 1.0–1.2 m, 22–24 AWG twisted pair. Use a 2-pin plug at the port so the port can come off with the back panel.

---

## 6. Filter: post-commissioning phase (Nevermore or newer)

**Placed in the plan as a new phase after calibration (phase 8), before or alongside slicer tuning: "Phase 8b: chamber filtration."** It is not needed for first prints. The exhaust covers fumes until then.

**Research snapshot, 2026-11-24** (redo this when the phase starts, because these designs move quickly):

| Design | What it is | Notes |
|---|---|---|
| Nevermore StealthMax V2 (RC1) | Nevermore3D's latest. H14 HEPA (116 mm OD x 42 mm) + 2 L activated carbon, TopFan MX7020GBH2 7020 blower, **servo-controlled vent** that can switch between recirculating and exhausting, Neopixel status, optional display. Mounts with 2020 T-nuts. | Still RC1 with no formal release. Install guide and BOM were "coming shortly". Fan voltage and input voltage aren't stated in the README (its buck converter is excluded). Its controller is an RP2040 Pico, which would be **another USB device on the Pi** (all 4 Pi ports are already planned, so a powered hub would be needed). The servo vent could be ducted into the 4-inch exhaust port, which is worth checking. |
| Nevermore StealthMax V1 / Nevermore Max / Mini / Micro | Earlier Nevermore designs, carbon only, or carbon + HEPA add-ons | Mature, many kits. The Max is the large one for big printers. |
| Community HEPA + carbon builds for the 2.4 | e.g. "THE FILTER for Voron 2.4", "SEPARATOR", the BentoBox v2 | Mostly carbon, some HEPA. A mix of under-bed and rear-mount designs. |

**What to settle at that phase:**
1. Under the bed or on the rear panel? It competes with the bed fans (§4a, rear pair removable) and with the exhaust port (§5b).
2. HEPA (fine particles) as well as carbon (VOCs). A 400 chamber is about 0.1 m³, so a 7020 or 2x 5015 filter gives several air changes per minute, which is ample.
3. Its own controller (USB, with VOC sensors) vs a plain fan on **FAN3 (PD13, reserved)**.
4. Whether its vent can join the 4-inch exhaust port, so a single duct handles both.

**Until then:** FAN3 stays reserved, and the A7 config keeps `[fan_generic filter]` commented out.

---

## 7. Where each control lives in the print macros (for A7/A8)

| Moment | Exhaust | Bed fans | Skirt / driver fans |
|---|---|---|---|
| PRINT_START, PLA/PETG | `EXHAUST MODE=print SPEED=0.3` | off | automatic |
| PRINT_START, ABS/ASA | `EXHAUST MODE=print SPEED=0` | `BED_FANS CHAMBER=50` before heat soak | automatic |
| PRINT_END | `EXHAUST MODE=purge MINUTES=10` | `BED_FANS CHAMBER=0` | automatic (idle timeout) |
| CANCEL_PRINT | same as PRINT_END | `BED_FANS CHAMBER=0` | automatic |
| Klipper shutdown | full speed (shutdown_speed 1.0) | off (heaters off) | skirt full (shutdown_speed 1.0) |

A11's slicer presets pass the material to PRINT_START. A8 owns PRINT_START, so this table goes to A8 and A7 to wire in.

---

## 8. Questions for the builder

Answered 2026-11-24: duct route (§5b), bed blowers (4x 24V 5015), skirt fans (GDSTIME 6020 24V), driver cooling (his printed Octopus duct), Klipper exhaust fan OK.

Still open:
1. ~~Room behind the printer~~: 4.5–5 in. The port is designed for about 108 mm (4.3 in minimum).
2. ~~Exhaust fan~~: Noctua NF-F12 industrialPPC, 12V 0.3 A.
3. ~~Driver duct fan voltage~~: 12V.
4. ~~House fan control~~: out of scope. the builder will build his own demand controller later; the printer would just supply a demand signal (§1).

---

## 9. New parts to design or print

| Part | Status | Depends on |
|---|---|---|
| 4-inch exhaust port: 120 mm fan housing with built-in 90° upward turn, vertical 100 mm collar, inner clamp ring, top slotted tabs + bottom tabs | **Draft 1 modelled:** `build/A13/exhaust-port/` | Check tab position on the real frame |
| Driver duct over the Octopus | **the builder's, already printed.** Check clearance over the 5160T Pro heatsinks | - |
| Bed-blower mounts, 4x 5015 on the 2020 bed supports | Print an existing design (e.g. "Simple Voron 2.4 Bed Fans"), check it on the real bed | Under-bed gap confirmed on the machine |
| 400 skirts with 2x 60 mm (6020) fan openings | Already deferred (400 skirt mod) | - |
| CPAP housing: BTT `Voron-Exhaust-UTK-without-fan` | Print as-is (already in the plan) | - |

---

## Sources

- BTT Octopus Pro manual (`build-docs/05`, §2.1, §4.2) and v1.1 schematic: 12V rail 4 A, per-port voltage jumpers, ES3400 fan MOSFETs, pins FAN0–FAN5.
- BTT Universal Turbo Kit manual (`build-docs/12`, "Printed Parts Instruction"): 4 exhaust-hood variants; "without-fan" recommended.
- Voron 2.4 R2 assembly STEP (`build-docs/01/CAD`): under-bed measurements in §4e.
- Kalico Config_Reference (`build-docs/06`): `controller_fan`, `temperature_fan`, `tachometer_pin`.
- Nevermore StealthMax V2 README: https://github.com/nevermore3d/Stealthmax_V2 (via mirror), and onetwo3d article 2025-05-08: https://www.onetwo3d.co.uk/2025/05/08/nevermore-stealthmax-v2-the-ultimate-filtration-solution-for-your-3d-printer
- Bed fans: https://www.printables.com/model/575784-simple-voron-24-bed-fans ; https://www.printables.com/model/1131827-voron-24-server-bed-fan ; https://forum.vorondesign.com/threads/max-bed-power-limit-with-under-bed-fans-urban-legend.2177 ; https://forum.vorondesign.com/threads/new-bed-fans-smart-monitoring-control-system.1482

---

## 10. CPAP hose joints (2026-11-27)

- the builder's hose: about 19 mm OD over the wire reinforcement. The end cuffs are 29.6 mm OD, rubbery.
  Cuff ID is about 22 mm tapering to 21 mm, 51.5 mm long: a standard 22 mm CPAP cuff. Fallback if the builder would rather keep the cuffs: print 22 mm OD x 40 mm spigot sleeves that slip over the 15 mm spigots.
- Both ends connect to bare **15.0 mm OD spigots, about 20 mm long** (measured from the STLs): the INDX CPAP duct top manifold (`INDX_CPAP_Duct_Top.stl`) and BTT's blower hose adaptor in the `Voron-Exhaust-UTK-without-fan` hood. Neither takes a cuff.
- **Plan: cut both cuffs off.** Cut square between wire turns, push 15–20 mm of bare hose onto each spigot, and secure with a zip tie or a small clamp. Umbilical openings then need about 21 mm, or about 23 mm at a clamp.
- **Bare hose ID: 15 mm nominal (the builder, 2026-11-27).** Slimline hose, fits the spigots directly. Build step sent to the build thread.
- Routed to: the builder's to-do thread and the CAD thread (2026-11-27).

## 11. Exhaust port placement in the CAD model (2026-11-27)

- Top right of the back panel. **Box centred at X 378 (X 311..445), bottom at Z ≈ 359**, top tabs Z 512..572 over the top rear extrusion, collar top at Z ≈ 562 (frame top 571.9). Coordinates are in the CAD hub's printer frame.
- Clears the BTT hood (X 124.6..279.4) by about 31 mm, the top-right corner panel clip (X 447..482, Z 537..572), and the Pi + Link enclosure (top-left rear, X −78..27). The umbilical will anchor left of centre.
- **Open (asked the builder):** can the duct rise past the shelf behind the printer? If not, the collar turns sideways and the duct runs along the back.
- **Rack (the builder, 2026-11-27):** the printer is about 722 mm tall with the top panel, and the fixed beam above is at 724 mm, leaving about 2 mm. The shelf is wire with 2-inch spacing, so a 4-inch duct can't pass through it. The BTT hood mounts inside the chamber at the top of the back panel, as stock, so it adds no height (CAD thread to confirm). **Variant B side-exit port** is modelled for the case where the duct can't rise behind the printer: placement box X 311..445, bottom Z ≈ 376, collar centre Z ≈ 444, pointing +X past the frame edge.

## 12. Rack change (2026-11-27): exhaust and CPAP leave the back

- The printer body is about 608 mm deep on a 610 mm shelf, so nothing fits behind it. The shelf is shared with a Qidi Plus4, a P1S and maybe a Voron 2.4 250. The plan to run the vent over the printers is dropped.
- **Exhaust: on hold** until the builder places the printer in the row. On the end of the run, the port goes on the end side panel (upper rear, about 35 mm off the corner clips), with about 115 mm of side room plus the duct. Otherwise the duct goes over the top shelf; the builder will work that out from the shelf CAD. The port models (collar up, or side exit) fit any panel.
- **CPAP hood can't stay on the back** (it sticks out about 70 mm). It draws chamber air through an intake filter inside the chamber. Options put to the builder: (1) **electronics bay under the deck (recommended)**: room air, quiet, short leads, hose up through a deck grommet; (2) inside the chamber at the top rear, which needs a gantry clearance check and a temperature rating check; (3) side panel next to the exhaust, only if the printer is on the end. CAD thread is fit-checking (1) and (2). Blower envelope about 124 x 124 x 38, driver 40 x 91 x 17.
- **CAD fit check (2026-11-27):** option 1 fits, lying flat at the bay rear centre (about X 140..264, Y 376..500), with about 82 mm of clear height. The driver board fits beside it, partly in the rear skirt-fan stream. The hose grommet goes at about Y 490, with a 37 mm vertical band up to the umbilical anchor. Still to confirm: the real bay layout (the wiring thread) has the rear centre free. Option 2 is tight (about 20 mm clear of the head at max Y) and clashes with the umbilical anchor at the top rear centre.
- **Wiring thread (2026-11-27):** the rear centre of the bay is free in its plan. PSUs and mains run along the right side, the Octopus sits left, and the Pi moves outside the left rear. Notes: keep the blower away from the bed mains run and the LOP board. Bay air behind the drivers can reach 40–50°C, so give the blower **its own intake**: a short printed duct from a skirt grille, or place it on the inlet (left, Octopus) side upstream of the drivers. The deck grommet must clear the rear Z belt and motor. Leads shorten to about 0.3 m, with no extension.
- **Side-panel constraint (CAD, 2026-11-27):** the gantry Y extrusions and the rear AWD drive sweep right against the inner face of the side panels (right side X 462..482, Z about −22..540). On a side panel, **nothing may stand proud inside**: no clamp ring, no nuts or screw heads beyond about 1 mm. The side version of the port will therefore carry the fan on bosses inside the box (fan screwed to the box, not through the panel) and hang from brackets on the side slots of the rear vertical and the top extrusion. The panel only gets the air hole plus a foam seal. I'll redesign it once the builder picks the printer's position. The CPAP hose band behind the head (Y 467..502) is unaffected.

## 13. Rack change 2 (2026-11-27 evening): Voron on the LEFT end

the builder moved the Voron 400 to the LEFT end of the row, because all exhaust must leave the rack on the RIGHT, and the P1S and Qidi Plus4 ducts run behind those (shallower) printers to the right. The Voron fills the shelf depth (608 on 610), so nothing can pass behind it.

Consequences:
- The right-side port (section 12, side port v2) is dropped as the plan. Its right side faces the next printer, and the gantry rule bans side exits below the top anyway. Keep the v2 files for reference.
- The Voron's exhaust has to start at its top or its bottom and then run right to join the shared run behind the P1S/Qidi.

Route options:
- A (recommended): top-panel exit at the right-rear of the top panel, a low hood turning +X, then a flat rectangular duct (for example 2.25 x 10 in or 3.25 x 8 in, about the same flow as 4 in round) running right over the neighbouring printer's top or along the rear-top corner, dropping into the shared run behind the P1S/Qidi. Hot air already rises to the top, and the duct stays out of the gantry and bay. Needs: clearance from the Voron top panel to the shelf above, and the gap between the Voron and the next printer.
- B: bottom exit: a sealed duct from a deck hole at the right rear, through the bay, out the right skirt (67 mm tall, so a flat duct only), then behind the next printer. It avoids the shelf, but it exhausts from the bottom (worse for heat), fights the bay layout (CPAP, PSUs, inlet) and the skirt height limit.
- C: a duct over the top of the shelf above (through-hole in the shelf). Only if A has no room.

Waiting on the builder: (1) top panel to shelf underside clearance, (2) gap behind the P1S/Qidi and where their duct runs, (3) gap between the Voron and the next printer.
CPAP in the bay is unchanged.

### 13.1 Top clearance (coordinator, 2026-11-27)
About 90 mm from the frame top to the wire deck underside, about 82 mm above the top panel. Still unknown: how far the deck's support channels hang down.
Fit check for route A: the Noctua lies flat on the top panel over the hole (25 mm), with a 15 mm plenum and 3 mm walls above it, for about 45-50 mm overall. The outlet is a flat rectangle of about 40 x 200 mm (8000 mm2, close to a 4 in round's 7850 mm2), turning +X. That leaves about 30 mm of margin under the deck, enough if the support channels hang down less than about 25 mm. A ready-made 2.25 in duct (57 mm) would only fit with about 25 mm spare, so a printed or thin-sheet flat duct is the better choice over the neighbouring printer.

### 13.2 CAD ruling (2026-11-27): right side panel is allowed, so the recommendation changes to route D
CAD says a flush hole in the right side panel is fine on these conditions: nothing proud of the inner face (countersunk heads at or below flush), a flush perforated grille or mesh across the 116 mm hole level with the inner face, and a broken hole edge. Allowed zone: Y -18..482, Z 0..530. Keep clear of the corner clips (35 mm), the top midspan clip (Y 224..260, Z 537..572) and the vertical midspan clips (Z ~240..275 near Y -38..-3 and Y 467..502). the builder should straightedge-check that the gantry ends don't rub the panel plane. CAD advises against the top panel: the duct would cross the deck channels, and the support channel depth is unknown. If the top is ever needed, the zone is X 330..450, Y 300..480.

Route D (recommended now): port high on the RIGHT side panel (Z ~380..520, Y toward the rear), feeding a LOW-PROFILE hood that turns REARWARD (+Y) instead of sticking straight out. The fan lies against the panel (5 mm plate + 25 mm fan + 15 mm plenum + 3 mm wall, so about 50 mm proud). A flat outlet, about 40 x 200 mm, runs back along the side panel to the rear corner and then into the shared run behind the next printer (P1S/Qidi are shallower, so the duct runs behind them to the right exit).
Needs: at least ~60-65 mm between the Voron's right side panel and the next printer, and that the shared run behind the next printer starts at the Voron's right-rear corner. Side port v2 must get the flush grille, and the hood changes from a straight-out collar to a rear-turning flat outlet (to redo once the builder gives the gap).

### 13.3 Top-panel fallback zone (CAD, 2026-11-27)
Allowed right-rear zone: X 310..442, Y 280..482. A 116 mm round hole fits centred at about X 380, Y 410. A 60 x 250 rectangle fits front to back at X 350..410, Y 230..480. Inside the chamber nothing is affected (gantry top ~Z 540, top extrusions 551.9). The hood would have ~82 mm under the wire, minus the unmeasured channel depth. Fallback only; route D (side) is primary.

### 13.4 Rack layout v2 and side port v3 (2026-11-27)
Rack (drybox thread): Pi box 60, Voron 575 W x 608 D, 65 mm hood zone, Qidi Plus4, P1S. About 91 mm in total from the Voron to the Qidi. 123 mm free behind the Qidi and 221 mm behind the P1S. The shared 4 in run starts at the Voron's right-rear corner, along the wall.
Side port v3 (files in exhaust-port/side-v3/):
- A panel plate: 160 (along the panel) x 192 (tall) x 5 mm. Flush 1.6 mm grille across the 116 mm hole (12 mm grid, 2 mm bars), facing the panel. 4 fan M4 inserts, 4 M4 inserts for countersunk screws from inside the chamber (flush), 8 M3 inserts for the hood.
- B hood: 55 mm proud of the panel, with a cavity over the fan and a flat rearward outlet 49 x 170 mm inside (8330 mm2, about the area of a 4 in round duct), with an 8 mm slip lip. The front wall has the fan lead exit.
- Placement (proposed): fan centre at printer Y 380, Z 420 on the right side panel. Plate Y 300..460, Z 324..516; the hood outlet ends at printer Y ~493. Inside CAD's allowed zone (Y -18..482 for the hole/plate, Z 0..530), clear of the midspan clips.
- Next part (after CAD gives the Voron's rear-plane Y): a rear elbow/transition, flat 49x170 to 4 in round, turning +X into the space behind the Qidi.
- The power inlet (right-rear skirt, Z ~-90) is at a different height from the hood (Z 324..516), so both share the same gap.

### 13.5 Side port v3 rev B (2026-11-27): integrated elbow + 4 in collar
CAD placed v3 (plate X 485..490, assuming a 3 mm panel). Rear limits: frame and skirts at Y 522, back panel 525, rear clips 532 (the plane the shelf sees). There's no room for a separate elbow behind Y 493, so the hood now ends at printer Y 522 with a closed rear wall. A 100 OD / 94 ID x 50 mm collar on its outer face points +X, centred at printer Y 470, Z 420. The collar spans Y 420..520 and X 540..590, so it sits in the space behind the Qidi (assuming the Qidi is flush to the front, its rear is at about Y 411), and the 4 in duct runs right along the wall from there. Geometry is now mirrored, so the local frame is right-handed (local -X = printer rear).
Build note: the panel hole edge on the chamber side must be chamfered or rounded so nothing on the gantry can catch it (the grille sits outside, on the plate).
Rack v7 check (drybox thread): Qidi rear at printer Y 411, which leaves 9 mm in front of the collar's front edge (Y 420). The Qidi must stay flush to the front. Gap from the Voron side to the Qidi is ~173 mm, enough for the 105 mm collar. The shared 4 in run is drawn at Z 420 along the wall to the right end.
Open for the builder: review side port v3 rev B, his side panel thickness (3 mm assumed), and the straightedge check of the gantry ends.
Rev C (2026-11-27): collar moved back 10 mm, now centred at printer Y 480 (spans Y 430..530), and the hood rear wall extended to Y 532 (the rear clip plane). That gives ~19 mm in front of the collar to the Qidi's rear plane (Y 411), less a clamp. the builder should still check what sticks out of the Qidi's left rear (sockets, spool holder, filter).
the builder 2026-11-27: side panels will be 3 mm (not ordered yet), which matches the placement. The Qidi sits flush to the front and can overhang slightly if needed (feet on the shelf), so if anything on the Qidi's back reaches the collar, slide the Qidi forward. Still open: the builder's review of side port v3 rev C.
Placement update (CAD Fusion check): the right panel stack is 3 mm foam + 3 mm acrylic, so the plate sits at printer X 488 (485 without foam). The hood reaches X 543 and the collar X 593, about 12 mm inside the 65 mm hood zone.

### 13.6 Approved (the builder 2026-11-27 evening)
the builder approved side port v3 rev C and heat-set inserts. Final tweak: all inserts are standard Voron M3x5x4 (16), because 5 mm is too thin for M4 inserts. Fan M3x30 + washer, panel M3x10 FHCS from inside, hood M3x8. Hardware, cutouts and assembly are in exhaust-port/side-v3/README.md. The older exhaust parts (back-panel port + clamp ring, SIDE_EXIT, side v2) are retired.
Stack update (the builder): 3 mm ACM sides on 1.5 mm foam tape (clip gap 4.1-4.2). Plate face at X 486.2 (CAD). Panel screws are now M3x8 FHCS.

### 13.7 Rev D: built-in backdraft damper (2026-11-27 evening, from the house duct thread)
A gravity flap in the hood's collar, hinged at the top on a 1.75 mm filament pin through the collar wall. It closes against a D-shaped seat (r42 cut at Z+33, ~5200 mm2) and opens to ~45 degrees under flow (checked for clearance in CAD at 0-44 degrees). New part C (flap, ~10 g). The hood changed (seat + pin holes); the plate is unchanged. The butterfly valve for flow control is in the house duct (duct thread). The damper only stops reverse flow.
Rev D2 (2026-11-27): the collar now matches the house duct thread's 4in male spigot standard (OD 105.3 to 101.8, 37 long, ID 94). There's no stop bead, because the hood wall is the stop and a bead would pass the Y 532 rear limit. Collar centre moved to Y 479. Tip at printer X 578.2. The flap reaches X ~601 when open (44 degrees), so the duct thread's butterfly shaft must sit at least ~75 mm past the collar tip (X >= ~653).

## 14. CPAP in the bay + rigid hose riser (2026-11-28)
The CAD thread routed the hose from the bay (deck hole at X 157, Y 481.45) straight up the rear band, inside the gantry footprint, to the umbilical anchor (Z ~540). Only ~2-4 mm of clearance, so the hose is sleeved in a 1 in OD thin-wall aluminium tube (588 mm long), fixed in a printed deck socket and a printed clamp on the rear top 2020. Clearances over full travel: ~3.85 mm to the X beam and the rear gantry extrusion. The blower draws bay air. Full steps in cpap-bay/README.md.
2026-11-28 update: the builder chose the printed riser (CAD thread, cpap-riser/printed). The aluminium tube is dropped. I designed the blower mount: a cradle on the rear bottom 2020 plus an outlet elbow to the riser axis, in cpap-bay/. Real blower size from BTT's STEP: 70 mm round x 38 mm, 79 mm with the outlet spigot. The earlier "124 x 124" was a bad bounding box.
