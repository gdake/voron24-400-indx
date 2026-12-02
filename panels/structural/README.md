# Structural bolted panels (draft 2026-12-01)

Recommendation: 2.0 mm (0.080") 5052-H32 aluminium, sides + back + top, bolted metal-to-metal
to 2020 outer faces. M3x8 + washer + 2020 M3 T-nut, ~75 mm pitch, hole 10 mm from panel edge
(slot centre), corner holes always present. Loctite 222. No VHB, no foam under bolted panels.
Bottom/deck: optional phase 2. Front gussets: skip (doors overlap front face; dock rail 4 mm behind doors).

## Why (back-of-envelope, printer loads ~40 N peak gantry inertia)
- Panel shear stiffness ~G*t: 2 mm Al ~52 kN/mm; 3 mm ACM (2x0.5 mm skins) ~26 kN/mm. Bare 2020 frame racking ~0.1-0.5 kN/mm.
- So panel material is never the limit; the joints are. Stiffness comes from bolt clamp friction
  (clearance holes slip ~0.2-0.4 mm before bearing). Keep preload => no creeping layers under heads.
- ACM PE core creeps under bolt clamp at ~60 C chamber -> preload loss -> slip. Fine non-structural, poor structural.
- PC/acrylic CTE ~3x Al: needs slotted holes over 560 mm -> not structural.
- VHB: 1.1 mm viscoelastic layer under bolts (preload relaxes), eats Y-chain clearance, hard removal. Skip.
- Pitch: friction per M3 (~2 kN preload, mu 0.3) ~0.6 kN; ~30 bolts/panel => >15 kN slip vs ~40 N load.
  50 mm pitch adds little over 75; 100 also OK. 75 = good chamber seal + margin. Corners matter most.
- M5 (~5-6 kN preload) at ~110 mm gives similar clamp with ~25% fewer holes.

## Counts (outer-face panels ~560 x 630 sides/back, 560 x 560 top; confirm by measurement)
- M3 @75: 30/side x2, back 30, top 28 = 118 (+28 deck). Buy/verify ~150 M3x8 + 150 M3 2020 T-nuts + washers.
- M5 @110: 22/22/22/20 = 86 (+20 deck).

## Open
- the builder: measure outer faces W/D/H; photo existing hardware on outer faces; M3 T-nut stock; top opaque OK?
- CAD: Y-chain clearance with flush panel; skirt overlap of bottom extrusion outer face; back panel width +2t to cover side edges.

## CAD hub findings (Fusion v55, 2026-12-01)
- Outer planes: L X -78.0, R 482.0, back Y 522.0, top Z 571.9 -> outer W 560, back face to front face 560 (front -38).
- BLOCKER: stock-model XY joints protrude 0.3 past side planes (sweep full length, all Z); Z joints up to 0.7 at corners; MGN9 carriages/endstop pods flush. Flush panels would rub -> need real Fysetc protrusion from the builder. Fix if proud: SCS-cut 20 mm Al spacer strips (metal, keeps clamp) under panel edges, or panel set out.
- Y chain 8.0 to left plane (OK); E bracket 1.0. Back: drive frame 2.0, gantry wiring 0.5, CPAP elbow 0.0 (static).
- Skirts flush with frame face, Z -129.1..-57.1; 630 panel meets edge to edge -> bottom bolt row OK. Grills proud to -80.4/484.2 below frame.
- Exhaust plate/hood + Pi box move in 2.2 with flush Al. Back grommets X 51-69 Z 496-514; Link side hole Y 491 Z 520.
- Top: 2 mm Al + M3 BHCS top 575.6 (<= today). X-chain ceiling 371.4 above PEI. PTFE entry plate underside must stay >= 568.9 when re-stacked for 2 mm. A/B drives, Z idlers clear.
- Earth bond each Al panel.

## SCS prices (2026-12-01, template rectangle 22.047x24.803 in, 4 holes; per part; real 30-hole DXF will add a little)
| material | qty1 | qty2 each | set est (2 sides+back+top) |
|---|---|---|---|
| 5052 1.6 mm | $68.05 | $46.21 | ~$225 |
| 5052 2.0 mm | $85.41 | $59.57 | ~$285 |
| 5052 3.2 mm | $99.04 | $73.38 | ~$340 |
| ACM black 3 mm | $71.94 | $45.46 | ~$230 |
Lead: Al ships ~Thu Dec 3; ACM ~Mon Dec 7 (if ordered today). Placeholder DXFs on the desktop PC: <your folder>

## Slide-in nut loading (M3, the builder has ~700) — do before Stage 3 closes frame ends
Panel hole rows: sides/back 9 holes per vertical edge (corners land in verticals), 6 per horizontal edge; top 6 per top horizontal (top corners skipped, or tap vertical end bores M5 later).
| extrusion | slot | holes | load (+2 spare) |
|---|---|---|---|
| 2x rear verticals | side face | 9 | 11 each |
| 2x rear verticals | back face | 9 | 11 each |
| 2x front verticals | side face | 9 | 11 each |
| top-left, top-right | side face | 6 | 8 each |
| top-left, top-right | top face | 6 | 8 each |
| bottom-left, bottom-right | side face | 6 | 8 each |
| top-rear | back face + top face | 6+6 | 8+8 |
| top-front | top face | 6 | 8 |
| bottom-rear | back face | 6 | 8 |
Total 114 holes, load 146. Optional deck insurance: bottom horizontals' top (chamber-side) faces 8 each (+32).
Fallback: any slot not loadable -> M3 roll-ins (150 on hand >= 114 holes); mix freely.
