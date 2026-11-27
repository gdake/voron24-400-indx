# Z chain ends for the builder's JFLO 15x15 chain

The Z chain is needed: on a 2.4 the gantry flies in Z and carries all four LDO AWD motors, so one chain (645 mm stock 400, 715 mm with 570 mm Z rails) runs from the frame to the gantry with the motor cables.

- `jflo15_end_female.stl`: takes the chain's pin end (6.15 mm holes, 19.3 mm inner gap).
- `jflo15_end_male.stl`: takes the chain's hole end (5.85 mm pins, 19.0 mm outer width).
- Each bolts flat to a 2020 extrusion face with 2x M5 + T-nuts, 14 mm apart along the slot.
- `jflo15_chain_ends.py`: CadQuery source, all sizes at the top.

Status: first draft from the builder's caliper readings (2026-11-24). Print one of each and test the snap-fit before relying on them. These replace the stock z_chain_bottom_anchor / z_chain_guide / LDO z_chain_upper_mount, whose pockets are sized for 10x15 chain.
