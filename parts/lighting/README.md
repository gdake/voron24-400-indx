# Chamber LED lighting (Voron 400 INDX) — v1, 2026-12-06

## Decisions (the builder)
- Strip: Emitever UL 24V, 5000K, SMD2835 36/ft, 2.9 W/ft (9.5 W/m), 8 mm PCB, cut every 50 mm (1.97in).
- Placement: top FRONT + top LEFT + top RIGHT 2020, bottom slot, aimed down. No rear.
- Mount: printed ABS/ASA carrier (led_slot_carrier.py), monitor diffuser film 0.22 mm in grooves.
- Driver: Octopus Pro v1.1 HE0 (PA0), spare 24V MOSFET output, PWM dimmable.

## Lengths (CAD recheck 2026-12-06, offline model, Z 380)
| Side | Carrier pieces | Start/end | Strip | Margins |
|---|---|---|---|---|
| Front | 2x 210 | printer X 42 (100 mm right of left inner face) -> right post | 420 mm | camera 9, Z idlers 4.3/4.5, latch nut 4.9 |
| Left | 2x 260 | full corner post to post | 520 mm | CPAP Y chain 7.4 below (touch ~Z387) |
| Right | 2x 260 | full | 520 mm | X chain loop ~4-5 (estimate) |
Total strip ~1.46 m (cut at 50 mm marks -> 400/500/500 if marks don't land: round DOWN), ~14 W, ~0.6 A at 24V.
Check real CNC corner parts for anything in the bottom slots near corners before fitting.

## Parts
- Carriers: 2x led_carrier_210.stl, 4x led_carrier_260.stl (ABS, 4 walls, flat as exported, no supports). Test first: led_carrier_test_40.stl.
- 16x M3x8 FHCS (no longer: bottoms in slot) + 16x M3 drop-in or roll-in T-nut.
- Diffuser film strips ~9.8 wide: front 1x 420, sides 2x 260 each (film sheet is 475 long).
- 22AWG 2-core silicone wire: home run 1.4 m, plus 2 short corner jumpers (~150 mm).
- Ferrules for HE0 screw terminal.
- 2020 6mm slot cover strip ~1 m (0.7 m right rear vertical + ~0.2 m rear run), or flush printed clips.

## Wiring (daisy chain, one feed)
HE0 + (VIN) / HE0 - (switched) -> home run up a rear vertical -> right strip rear end -> right strip front end -> jumper -> front strip right end -> front strip left end -> jumper (~100 mm) -> left strip front end. Observe strip +/- marks at every joint. Label both ends of every wire: "LED+ HE0" / "LED- HE0", jumpers "LED R-F", "LED F-L".
Home-run route (A4 wiring-plan s14, build step E8.7): HE0 -> DC channel under deck -> AWD deck grommet D25 (X306 Y489) -> rear frame at deck level -> RIGHT rear vertical inboard slot -> right strip rear end. ~1.2 m; cut 1.4 m 22AWG 2-core. CAD 12-06: Z belt clear (26 mm) BUT the RR AWD drive frame passes 0.7 mm from that slot face: wire must sit FULLY inside the slot under a flush slot cover/clips, nothing proud. D25 grommet opening >= ~18 mm (or split grommet).

## Klipper (Kalico)
```
[output_pin chamber_lights]
pin: PA0            # HE0, Octopus Pro v1.1
pwm: True
cycle_time: 0.005   # 200 Hz; raise to 0.001 if camera shows banding
value: 0.5          # on at boot, 50%
shutdown_value: 0

[gcode_macro LIGHTS]
description: LIGHTS S=0..100 (percent)
gcode:
  {% set s = params.S|default(100)|float / 100 %}
  SET_PIN PIN=chamber_lights VALUE={s}
```
Note: Kalico/Klipper `value`/`shutdown_value` are 0..1 for pwm output_pin.
