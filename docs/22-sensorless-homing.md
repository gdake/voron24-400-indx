# Sensorless X/Y homing on the AWD (TMC5160T Pro, 54 V, Kalico, INDX)

Task A9 of the Voron 2.4 R2 400 + Bondtech INDX build. Written 2026-11-24.

This is the procedure for getting sensorless X/Y homing working and tuned on the builder's printer, plus the reasoning behind each setting. The config that A7 (printer.cfg) and A8 (INDX config) merge is in `awd-sensorless.cfg` and `indx-homing-sensorless.patch` in this folder.

**Hardware this assumes (all confirmed by the builder or in the build notes):**
- BTT Octopus Pro v1.1, STM32H723, running Kalico.
- 4x BTT TMC5160T Pro V1.0 (SPI, 0.075 Ω sense resistor, rated 8–56 V) on MOTOR0, 1, 6 and 7, fed from the LOP-600-54. Slots and pins come from A4's `pin-map.md`.
- 4x LDO 42STH48-2504AH(S35R), 1.8°.
- No physical X/Y endstops. Z homes on the INDX load cell. Beacon RevH is a mesh scanner only.
- INDX rear-mount conversion (head behind the X beam). **Docks: FRONT, tentatively** (the builder's pick on 2026-11-23, pending a fit test, per A3). Front docks win back about 87 mm of Y that the AWD front motors cost a rear-mounted head. If the fit test sends the docks back to the rear, see the rear-dock variant in 1.3.

---

## 1. Decisions and why

### 1.1 Use Kalico's built-in `home_current`, not a current-swapping macro

Kalico lets each `[tmc5160]` section set its own `home_current` and `current_change_dwell_time`. I checked Kalico's source (`klippy/extras/homing.py`, `_set_homing_current`) to see which drivers it applies to. On CoreXY, all four XY motors (A, B and both front partners) are active for both the X and Y axes, so **Kalico lowers all four AWD drivers to `home_current` for every X or Y home and restores `run_current` afterwards.** That is what an AWD needs. If only the rear pair were lowered, the front pair would keep pushing at full current and the crash into the frame would be much harder.

So the INDX `[homing_override]` only needs one small change (a short pause between Y and X, section 1.5). No `SET_TMC_CURRENT` wrapping is needed.

If Kalico ever has to be swapped for mainline Klipper, `home_current` stops existing and the override has to set and restore the current on all four drivers itself. The patch file includes that alternative, commented out.

### 1.2 DIAG: primaries only (MOTOR0 and MOTOR1)

- **Fit the DIAG jumpers on M0 (`stepper_x`, B rear) and M1 (`stepper_y`, A rear). Leave M6 and M7 (front partners) unjumpered**, along with M2–M5 (Z), as A4 already says.
- `stepper_x1` and `stepper_y1` get **no `endstop_pin`**. Klipper then gives each one the same endstop as its primary, and the CoreXY kinematics adds the other belt's motors to it too. When the B driver stalls during an X home, all four motors stop together.
- **Why not all four?** If `stepper_x1` had its own virtual endstop, Klipper would treat it as a second endstop on the X rail and stop *only that motor* when it tripped. The other three would keep driving, and the front and rear of the same belt would fight each other. That can skip teeth or rack the gantry. Only the primaries should detect a stall.
- The BTT schematic for the TMC5160T Pro (`BIGTREETECH TMC5160T_Pro-SCH.pdf`, bigtreetech/BIGTREETECH-Stepper-Motor-Driver) routes the chip's **DIAG1** pin to the module's DIAG pin. So Kalico uses `diag1_pin`, written as `^!PG6` and `^!PG9` (pull-up, inverted), the same as the Kalico/Voron examples for BTT 5160 Pros. Step 4.3 checks the polarity on the real board.
- Kalico can also poll the stall flag over SPI with no DIAG pin at all (Kalico `TMC_Drivers.md`, "Sensorless homing via SPI"). That is the fallback if a DIAG line turns out not to work. The pin is preferred: polling every 1 ms adds about 0.08 mm of jitter at 80 mm/s, and polling only starts 150 ms after the axis reaches homing speed.

### 1.3 Homing directions: Y away from the docks (REAR with front docks), X to the right

- **Rule: Y always homes AWAY from the docks.** Sensorless homing has no switch. It drives until something stops the gantry, so that something must never be a docked tool. Homing away from the docks also means the INDX override can home X right where Y stopped, because the head is already far from the dock line.
- **Current layout (front docks): Y homes to the REAR (Y max)**, `homing_positive_dir: true`, `position_endstop` = Y max, `dock_dir: -1` (the INDX default).
- **Rear-dock variant** (only if the fit test moves the docks back): Y homes to the front (Y min), `homing_positive_dir: false`, `dock_dir: 1`. This is what karasgit does with its moved Y endstop.
- **X homes to the right (X max)**, the Voron default, unless A3's rear-mount layout says otherwise.
- **The hard stops matter.** At each homing end, what touches must be rigid frame or gantry metal (XY joints against the rear A/B drive frames for Y, X carriage against the right XY joint for X). It must never be the INDX head, a tool, the Beacon, the CPAP hose or a cable chain. Check this by hand in step 3.4 before anything moves under power.
- **A3's answer from CAD (build/A3/layout.md, section 6):** at rear Y, the XY joints stop against the LDO rear drive frames, which is rigid metal. At right X, the carriage stops against the right XY joint, as on a stock Voron. (For the rear-dock variant, A3 found the X beam and joints stop against the front drive frames, with nothing allowed on the beam's front face.)
- **Check this one carefully:** the INDX head sits about 60 mm *behind* the X beam. At the rear stop it is the part closest to the rear frame, A/B drives, rear extrusion, panel, exhaust filter and any rear cable chain. The joints must hit the drive frames *before* the head, tool, CPAP hose or Beacon touches anything at the back. Confirm it in CAD (A3) and by hand (3.4).

### 1.4 Starting values

| Setting | Start | Range to try | Why |
|---|---|---|---|
| `homing_speed` | 80 mm/s | 60–120 | klipper_tmc_autotune: for TMC5160 with `rotation_distance` 40, 80–100 mm/s. That is 2 rev/s, enough back-EMF for StallGuard2 to work. Keep it numerically above `rotation_distance`. If A7's `rotation_distance` isn't 40, use 2× `rotation_distance`. |
| `home_current` (all four) | 1.0 A | 0.7–1.3 | The motor is rated 2.5 A. Lower current gives a softer hit and more sensitive detection, but too low and it stalls on belt drag. Four motors push together on an AWD, so it can start lower than a 2-motor machine would. |
| `driver_SGT` / autotune `sgt` (primaries) | tuned | -64 (most sensitive) to 63 | Typical working values for 5160s end up around -2 to 3. Tuned in section 5. |
| `homing_retract_dist` | 10 mm | 5–15 | With `use_sensorless_homing`, Kalico homes once and then backs off this far. That gets the carriage off the frame before the next axis homes. |
| `min_home_dist` | 20 mm | 15–30 | If the axis triggers within this distance of where it started, Kalico assumes it either started against the stop or false-triggered. It then backs off this far and homes again, and errors if that second home also triggers early. This replaces the old "SET_KINEMATIC_POSITION and move away" macro trick. |
| `current_change_dwell_time` | 0.2 s | 0.1–0.5 | The pause after each current change. Kalico's default is 0.5 s. 0.2 s is what the Voron guide uses. |
| `homing_accel` | (leave unset) | 2000–5000 if needed | Optional Kalico setting. Only set it if the start of the homing move trips falsely. |

### 1.5 The INDX homing order

The INDX `homing.cfg` override already does the order the brief asks for, and it stays the single `[homing_override]`:

1. `_INDX_SAFE_Z_HOP`: lift Z to `probe_z_clearance` first.
2. `G28 Y`: sensorless, to the rear (away from the front docks). Kalico drops all four drivers to `home_current`, homes, backs off 10 mm and restores `run_current`.
3. **Added by A9:** `G4 P1000` before X. The Kalico and Klipper TMC docs both say to wait after one CoreXY axis homes before homing the other, so the stall flag can clear. Kalico also re-queries the endstop before each home, which its source calls "an adequate substitute for a 2 second dwell". One second is cheap insurance on top of that.
4. Clearance check: with docks at the front (`dock_dir: -1`) and Y just homed at the rear, the head is already on the bed side of `clearance_y`, so the override homes X where it stands. If Y was already homed and the head was left near the docks, it moves to `clearance_y` first. That logic is unchanged.
5. `G28 X`: sensorless, to the right, with the same current handling.
6. `_INDX_HOME_Z`: T0 on the head (parks and fetches if needed), then a load-cell Z home at `probe_x/probe_y`. Z homing does not touch the XY currents.

### 1.6 Values A8 must set in `indx.cfg` because of this

- `variable_dock_dir: -1` (docks at the front / min Y, which is the INDX default). It becomes `1` only in the rear-dock variant.
- `variable_clearance_y`: on the **bed side** of the docks, at least 26 mm behind the most protruding dock, i.e. highest `t{n}_dock_y` + 26 or more (INDX README). Measured in phase 7.

### 1.7 klipper_tmc_autotune with sensorless

- Add `[autotune_tmc]` for all four XY motors with `motor: ldo-42sth48-2504ah`. In autotune's database that is an alias for `ldo-42sth48-2504ac` (1.2 Ω, 1.5 mH, 0.55 N·m, 2.5 A, 200 steps/rev). **Label confirmed by the builder's photo (2026-11-24):** "LDO-42STH48-2504AH(S35R)", 1.8° NEMA17 Stepper HT, "Speedy Power HT", batch #251016. HT is the high-temp variant, which matches autotune's note that AH is the high-temp version of AC. the builder reports that "(S35R)" means the longer-shaft version made for AWD kits (Fabreeko product page he linked: https://www.fabreeko.com/products/ldo-42sth48-2504ahs35-for-awd-kits). The electrical specs are the same, so the alias stays. If an LDO datasheet for S35R turns up with different resistance, inductance or torque, define a `[motor_constants]` section instead.
- `tuning_goal: performance` on all four. That gives SpreadCycle, which StallGuard2 needs, and all four coupled motors must run in the same chopper mode. Autotune's `auto` would pick this anyway for these names. Setting it explicitly makes the intent clear.
- `voltage:` must match the **real** LOP output. Start at **52** (the builder starts the LOP at 52 V) and change it to 54 if he steps the supply up. Autotune's chopper and PWM maths depend on it. **Re-tune `sgt` after any voltage change.**
- **Once autotune is active, the stall threshold lives in `[autotune_tmc] sgt`**, not in `driver_SGT`. Autotune overwrites the driver register at startup. While tuning, change it live with `AUTOTUNE_TMC STEPPER=stepper_x SGT=<n>`. Only the primaries' `sgt` matters. The partners keep the default.
- **Watch the full-step switch speed.** Autotune sets the TMC5160's `THIGH` so the driver goes to full-step above a computed speed, and **StallGuard does not work above that speed.** After the first start, check `klippy.log` for a line like `autotune_tmc set stepper_x thigh=...(<velocity>)`. The velocity in brackets must be **well above `homing_speed`**. At 52–54 V it should be far above 80 mm/s, but check it.
- Order of work: get basic motion right without autotune, then tune sensorless **with autotune enabled**, because autotune changes the chopper settings that StallGuard reads.

---

## 2. Prerequisites (do not skip)

1. Kalico running, all four TMC5160s reporting with no errors in `DUMP_TMC STEPPER=stepper_x` (and x1, y, y1). Check that the driver reports the expected `run_current` and sense resistor.
2. `[stepper_x]`, `[stepper_x1]`, `[stepper_y]`, `[stepper_y1]` configured from A4/A7, with **no `hold_current`** on any of the four. A reduced hold current while the carriage is pressed on the stop throws tuning off (Kalico `TMC_Drivers.md`).
3. **Motor direction per motor.** Run `STEPPER_BUZZ STEPPER=stepper_x`, then x1, y and y1, and check each one moves its belt the same way as its partner. If a front partner is reversed, the pair fights itself. It will "stall" instantly at any SGT, and it can damage belts. Fix with `!` on `dir_pin` before going on.
4. **AWD belt sync.** Follow the LDO AWD README tensioning procedure (motors off, loosen the front pulley grubs, tension, enable all four, re-tighten the grubs). Unsynced partners load each other and make StallGuard noisy.
5. Belts tensioned (about 10 lb per the LDO README) and the gantry moves freely by hand over the full XY range. Sensorless detects drag as well as stops, so a tight spot means false triggers.
6. `[force_move] enable_force_move: True` in printer.cfg, so you can recover from a bad home.
7. INDX override included as described in A8, with `dock_dir`/`clearance_y` set. For **the first tuning session, empty the docks** (or at least take tools out of the docks near the X path). Then a wrong move can't hit a tool.

---

## 3. Hardware setup

1. Power off (LOP and LRS both).
2. Octopus Pro: **fit DIAG jumpers M0 and M1 only.** Remove M2–M7. Nothing plugged into STOP0 (PG6) or STOP1 (PG9).
3. Optional check that the DIAG line gets through: with power off and the driver in its socket, check continuity from the module's DIAG pin to the STOP0 signal pin through the jumper. A4 also flagged this.
4. **Hard-stop check by hand** (motors off): push the gantry slowly to the **rear** limit and the carriage to the **right** limit, with a tool on the head. Check:
   - Only rigid gantry or frame parts touch.
   - The INDX head, tool, Beacon, CPAP hose and cable chains are clear at both ends.
   - At the rear stop, the head (60 mm behind the beam) clears the rear frame, A/B drives, panel and cable chain, with a few mm to spare.
   - At the right-X end, at the rear-Y position, nothing touches the right rear drive or frame. X homes there, far from the front docks.

   Note the positions. They set `position_endstop` and the axis limits (A7).

---

## 4. First power-up checks

1. Home position near the middle: `M84`, push the carriage to roughly the bed centre by hand.
2. `QUERY_ENDSTOPS`: `x` and `y` should read **open**. If either reads TRIGGERED with nothing moving, the `!` on `diag1_pin` is probably wrong. Flip it, `FIRMWARE_RESTART`, and check again.
3. **Kill-switch test** (keep a hand on e-stop / `M112`):
   - `AUTOTUNE_TMC STEPPER=stepper_x SGT=-64` (most sensitive).
   - `G28 X`. The carriage should **barely move, or not move at all,** before reporting home or a homing error. **If it keeps going, `M112` at once.** That means the DIAG line, jumper or `diag1_pin` is wrong. Fix it before going on.
   - Repeat with `stepper_y` / `G28 Y`.

   (The override lifts Z before each axis, which is expected.)

---

## 5. Tuning the stall threshold (per primary axis)

Do Y first (it homes first in the INDX order), then X. Wait **at least 2 seconds** between attempts, and put the carriage back near the middle before each one (`M84` and push by hand, or `G0` if the axis is already reliably homed).

**5.1 Find the most sensitive value that homes all the way (`max_sens`)**
1. `AUTOTUNE_TMC STEPPER=stepper_y SGT=-64`, then `G28 Y`. It stops early.
2. Step SGT up (less sensitive) and repeat. Bisect in big jumps at first (-64, -32, -16, -8, -4, 0, …), then in steps of 1.
3. `max_sens` is the **lowest** SGT where the gantry travels all the way to the stop and stops cleanly with one touch.
4. If even SGT=63 never stops at the stop, `M112`. The DIAG path is broken. Go back to section 3.

**5.2 Find the least sensitive value that still touches once (`min_sens`)**
1. Keep raising SGT, one at a time.
2. `min_sens` is the **highest** SGT that still stops with a single clean touch. One step past it you get a "bang", a clicking or grinding of the belts, or it never stops (`M112`).

**5.3 Pick the value**
- Klipper/Kalico formula: `sgt = min_sens − (min_sens − max_sens) / 3` for the 5160 scale, where more negative is more sensitive. That lands a third of the way in from the least-sensitive end, toward the sensitive side. It is the same rule as the Kalico docs' "minimum + (maximum − minimum)/3", written for SGT's direction. Round to an integer.
- If the window `min_sens − max_sens` is **under about 3–5**, homing will be fragile. Widen it first:
  - Raise `homing_speed` (try 100, then 120). Check it is still under autotune's `thigh` speed.
  - Or adjust `home_current` (try ±0.2 A).
  - Then re-tune. Any change to speed, current, voltage or autotune settings means re-tuning.

**5.4 Record it** in the table at the bottom, and put it in `[autotune_tmc stepper_y] sgt:`. Then do the same for `stepper_x` / `G28 X`.

**5.5 Tune `home_current` if the hit is too hard.** If homing works but the stop sounds or looks harsh, lower `home_current` on all four by 0.1 A and re-tune SGT. Use the lowest current that gives a window of 5 or more.

---

## 6. Verification (pass gates)

Run these with the final values saved and Klipper restarted.

| # | Test | Pass |
|---|---|---|
| 1 | `G28 Y` ×10 from random XY positions, including starting 2–5 mm from the rear stop | Every home stops at the stop with one touch. Starts close to the stop do the `min_home_dist` back-off and re-home with no error. |
| 2 | `G28 X` ×10 from random positions, including near the right stop | Same as test 1 |
| 3 | Full `G28` ×5 with an empty head, and ×5 with the **heaviest tool** seated (1.0 CHT, or whichever is heaviest) | Same result both ways. The head mass changes, so check the threshold holds either way. |
| 4 | **Repeatability.** Keep motors enabled the whole time (no `M84` or idle timeout). Loop 10×: `G28 X Y`, `G0 X200 Y200 F6000`, `M400`, `GET_POSITION`. Read `stepper_x` and `stepper_y` from the `mcu:` line. That is the raw step count, which homing does not reset. | Spread of each count × step distance (`rotation_distance / (200 × microsteps)`) is **≤ 0.05 mm**. INDX docks need pickup repeatability within 0.2 mm (INDX README, "Dock design"), and every dock coordinate inherits the homing error, so homing gets at most a quarter of that budget. This gate is my proposal, not an INDX figure. |
| 5 | Kalico current handling: after one `G28 X`, run `grep set_actual_current ~/printer_data/logs/klippy.log | tail -8`. Kalico logs `tmc <name>: set_actual_current() new actual_current: <A>` for each driver. | All four drivers drop to `home_current` and come back to `run_current` |
| 6 | Hot: repeat tests 1–4 with the bed at 110 °C and the chamber heat-soaked | Still passes. A warm frame changes friction and belt tension. |
| 7 | INDX override checks (from `homing.cfg`): G28 with T0 locked → no dock trip; G28 with another tool → parks it, fetches T0, probes; `G28 X` with Y unhomed → homes Y then X | As listed |

Only start dock calibration (phase 7) after tests 1–6 pass. Dock XY coordinates are only as good as the homing behind them.

---

## 7. Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Stops immediately at any SGT | A partner motor reversed (prerequisite 3), DIAG polarity, or partners not synced | Run `STEPPER_BUZZ` on each motor, flip `!` on `diag1_pin`, redo the belt sync |
| Never stops even at SGT -64 | DIAG jumper missing, wrong pin, or the module not bringing DIAG1 out | Check the jumper and continuity. Fallback: remove `diag1_pin` and let Kalico poll over SPI, with `min_home_dist` ≥ 20 |
| Stops partway along the rail at random | Mechanical drag (tight belt, rail, cable chain) or SGT too sensitive | Push it by hand to find the tight spot. Move SGT one step less sensitive. |
| Window under 3 | Speed too low or too high, or current too low | Speed up (under the autotune `thigh` speed), adjust `home_current` |
| "Early homing trigger on second home!" | Kalico's `min_home_dist` check caught a false trigger | Treat it like random stops above |
| Works cold, fails hot | Friction changes with temperature | Re-tune with the printer heat-soaked and use that value |
| Stopped working after an LOP voltage change | Autotune `voltage` stale, StallGuard behaviour shifted | Update `voltage:`, restart, re-tune SGT |

---

## 8. Open questions for the builder

1. **Y homing direction: CHANGED.** the builder OK'd "front" on 2026-11-23 while the docks were at the rear. He has since picked front docks (tentative, pending a fit test), so Y now homes to the REAR. The rule is: always away from the docks.
2. **Hard stops:** A3 says the XY joints stop on the rear drive frames. Still to confirm: does the head, which sits 60 mm behind the beam, clear everything at the rear stop? CAD (A3) first, then by hand (3.4).
3. ~~Motor label~~: answered 2026-11-24. The label reads LDO-42STH48-2504AH(S35R), HT. The autotune alias is used.

## 9. Tuning record (fill in at bring-up)

| Date | LOP V | home_current | homing_speed | Axis | max_sens | min_sens | Chosen sgt | Repeatability (mm) | Notes |
|---|---|---|---|---|---|---|---|---|---|
| | | | | Y (stepper_y) | | | | | |
| | | | | X (stepper_x) | | | | | |

## Sources

- Kalico docs: `TMC_Drivers.md` (sensorless tuning, CoreXY tips, SPI polling), `Config_Reference.md` (`home_current`, `min_home_dist`, `use_sensorless_homing`), `Kalico_Additions.md`. Kalico source `klippy/extras/homing.py`, `klippy/extras/tmc.py`, `klippy/toolhead.py`, `klippy/kinematics/corexy.py` (main branch, read 2026-11-24).
- Voron docs `tuning/sensorless.md` (build-docs/08).
- klipper_tmc_autotune README, `autotune_tmc.py`, `motor_database.cfg` (build-docs/06).
- LDO AWD README (build-docs/04): motor layout, belt sync.
- INDX `macros/homing.cfg`, `indx.cfg` and README (build-docs/02).
- karasgit INDX-for-Voron-2.4 README and hartk Printables 1762005 description (build-docs/02).
- BTT TMC5160T Pro V1.0 user manual and schematic (github.com/bigtreetech/BIGTREETECH-Stepper-Motor-Driver).
- A4 `pin-map.md` (slots, DIAG pins, HV jumpers).
