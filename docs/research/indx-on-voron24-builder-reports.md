# INDX on Voron 2.4: builder problems and tips (Google AI Mode, 2026-11-27)

Leads only, from Google AI Mode (search-grounded). Verify before acting.

Problems reported
- Flying gantry: docks are fixed to the frame, so the gantry Z height has to repeat. Gantry sag when motors disable, belt stretch and QGL variance can drift the docking height.
- Bondtech says community 2.4 dock files are unverified. Small geometry errors cause intermittent pick/park failures, not obvious crashes.
- Front docks eat Y travel. Some builders move the front idlers/rails (~35 mm) and add a top hat for the PTFE paths.
- Early docks: weak screw holes that strip. The 3x8 mm magnets are a hard press fit, and some tools/docks shipped with magnets reversed.
- INDX toolhead electronics are rated to 60C ambient, so an enclosed ABS chamber can exceed that.
- Early nozzles were nitrocarburised (~30 HRC), not hardened, so they wear with abrasives. Some coils rubbed or loosened (adhesive).
- Klipper needs patches/forks; several recommend Kalico.
- Community mod named: karasgit/INDX-for-Voron-2.4.

Tips reported
- During dock calibration, hold the toolhead against the dock until the motors engage.
- Tune both belts evenly before calibrating docks; recheck after any belt change.
- Test magnet polarity on every tool/dock pair before pressing, and seat the magnets with a clamp or jig.
- Print docks with 4+ perimeters and 25%+ infill.
- Keep panels on: large open frames oscillate during fast tool changes.

Sources
- https://www.reddit.com/r/VORONDesign/comments/1p5fkug/indx_on_24/
- https://www.reddit.com/r/VORONDesign/comments/1y0si6v/indx_arrives_in_the_morning_and_i_have_a_dilemma/
- https://www.teamfdm.com/forums/topic/6317-bontech-indx-tool-changer/
- https://www.teamfdm.com/blogs/entry/23-voron-toolchangers/
- https://github.com/BondtechAB/INDX
- https://forum.prusa3d.com/forum/prusa-indx-assembly-and-first-prints-troubleshooting/bondtech-indx-conversion-kit-assembly-pain-points-prep-notes/
- https://forum.prusa3d.com/forum/prusa-indx-hardware-firmware-and-software-help/a-summary-of-common-indx-problems/
- https://forum.vorondesign.com/threads/bondtech-indx.2322/
- https://www.facebook.com/groups/voroncorexy/posts/2571655113263039/
- YouTube, 3D Musketeers, "The Surprising Truth About the INDX's Nozzles" (2026-07-24)
