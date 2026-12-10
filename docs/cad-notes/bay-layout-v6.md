# Electronics bay layout v6 (Fusion stage 4 v18 = v6.2, component "Bay layout study")

2026-11-28. Model mm (printer = model + 75 in X/Y). Full block list on the desktop PC: C:\c\voron-cad\bay_layout_study_v6_positions.txt; STEP bay_layout_study_v6.step.

## Bed lead deck hole
- D20 (fit a grommet), centre 240 mm from the RIGHT inside frame face, 12 mm forward of the REAR frame inner face (280 mm from the left inside face). Model X 147, Y 415; printer X 222, Y 490.
- 20 mm right of frame centre: just clears the Z chain lower mount above the deck (5.8 mm). (The 8 mm to the CPAP blower below was the old block; the real blower is further left, see v6.3.)
- Leads lie flat on the deck from the bed edge to the hole (the gantry rear wiring dips to ~20 mm above the deck at the lowest gantry position).
- Bed edge holes (the builder, seen from behind: ground far right): GND ~81 mm from the bed's left edge, FUSE ~152, spare ~309 (unconfirmed reading). Lead allowance: ground ~300 mm, heater ~150 mm.
- Below the deck: heater + ground go east along the rear, then down the right to the SSR LOAD 2 and the N/PE Wagos. TB goes forward between the CPAP and the LOP to the Octopus thermistor edge (right long edge).

## DIN rails (2 x 500 mm)
- Rail 1: LRS-350 200 + Octopus 168 + mains Wagos 90 = 458 (v6.2)
- Rail 2: LOP holder 100 + SSR 88 + RS-25 70 = 258 (242 spare)
- Bond EVERY rail segment to PE (ring-lug jumper to the PE Wago). DC 0V star Wago on a printed non-conductive base, not on metal.
- Mains Wagos (v6.2): 4x 221-415 on 221-500 carriers, front to back L, N, PE1, PE2 (PE1+PE2 bridged), rail model X 342..377, Y 234..324. 0V star = 1x 221-413 on an isolated printed base.

## Wire channels (3 x 500 mm, 26 x 23), hanging from the deck; no channel shares mains and LV
- Ch 1, LV left: 346
- Ch 2, mains: front 265 + right 131 (v6.1, ends before the rear outlet fan band)
- Ch 3, DC: right of the Octopus 221 + from the LOP DC end 49
- Motor leads stay in sleeves (left lane, rear sleeves A/B). Offcuts 154 + 230 could make a motor channel.
- PE (v6.2): two daisy chains (rail 1 pieces -> PE1, rail 2 pieces -> PE2), ~1.23 m total; order ~1.4 m green/yellow.

## v6.3 (Fusion stage 4 v27, 2026-11-28): real CPAP blower + printed riser
- CPAP blower is the real BTT WS7040 (70 mm round, 38 tall), not the old 124 mm block. It hangs inlet down in a printed cradle bolted to the rear bottom 2020's front slot (fans thread, build/A13/cpap-bay/README.md). Model: axis X 31.6, Y 384.0, Z -82.9..-45.0; outlet elbow spigot up on the riser axis (X 82, Y 406.45) to Z -34.3, into the 28 mm deck hole and the printed riser base (build/A13/cpap-riser/printed/README.md).
- CPAP driver board block moved 6.4 mm left to model X -51.4..-11.4 (printer 23.6..63.6) to clear the cradle ring: ring 3.2 mm, blower 8.0, Z motor mount 14.0, LV channel 2.0 (Y, unchanged).
- Deck: top Z -38.1 (flush with the bottom extrusions), underside -42.1 in the model (the builder's coroplast is 4.3, so -42.4 real); rear edge 0.5 mm in front of the rear extrusion. Deck supports are not modelled; check the rear extrusion's front slot at printer X 70..125 for the cradle.

## v6.4 DRAFT (2026-12-03): bed supports stay LOW (no +20 raise)
Supports in the frame plane: model X -133..387, Y -13.25..6.75 and 325..345, Z -58.1..-38.1. They cut through the v6
one-piece deck, so the deck becomes 3 pieces between them (build/cad-model/deck/README.md, deck_3piece_v2), top -38.1,
real underside -42.4. Changes vs v6.3 (model coords; pending the builder's deck pick):
- LRS-350 + its DIN rail + PE lug: dZ -10 (rail on 10 mm spacers), dY -2. Top -59.8, 1.7 under the front support.
- LOP-600 + DIN + PE lug: dZ -10, dY -1.5. Bottom -114.8. Set it to 52 V before the bottom panel goes on.
- Mains Wago rail + Wagos + PE lug: dY -1 (rail 2.0 from the rear support).
- CPAP driver board: dZ -18 (top -60.3).
- LV-left channel: Y 9..318. Lanes that cross a support dip under it (~Z -60..-65).
- Screen cable: stay below Z -94.3 under the LRS-350 terminals (X 73..98, Y -113..-55).
Offline check: C:\c\voron-cad\checks\bay_low_check.py (the desktop PC).

## v6.5 (Fusion v60, 2026-12-09): LV channel under SL, 54V motor bundle beside it
- LV-left channel (Ch 1) moves fully under the SL deck strip: model X -80..-54 (deck u 53..79), Y 9..318; fixed to SL only.
  The centre-piece option touched the Octopus, its terminals and the USB lane.
- LANE 54V MOTOR bundle + SLEEVE A/B risers move outboard beside it (the builder 12-09): X -100..-82 (u 33..51), 2.0 gap to the
  channel. Dips to Z -80.1..-60.1 under the front support (Y -15.5..19.5) and rear support (Y 312.5..347). 54V crossover
  extended X -82..-67 to reach it. The Z lead from the slot to the motor lane stays at X -85..-67 and joins at Y -30
  (moving it hits deck clip 01 + the Z motor mount).
- Min clearances: channel / supports / clips 10, 19: 2.0-2.25; BB FL/RL trays 4.2; blowers 6.2; NEMA17 front 6.5, rear 10;
  left Z drive >= 19; side 2020 >= 33; CPAP carrier >= 27. No deck hole changes (risers end 0.2 under the deck).
