# Front doors (DIY), draft v1 2026-12-02
Thread "Design DIY front doors". Units mm. Sources: build/cad-model/notes/front-face-door-hardware.md, build/A3/layout.md s12.

## Size
2 doors, each **266.5 W x 603 H** (stock 2.4 relations scaled to this frame, per CAD hub). Doors meet at centre X 202 (no gap), outer edges X -64.5 / 468.5, Z -44.6..558.4.
Same size with or without the 27 mm door buffer (buffer only moves the doors forward; hinge/latch spots unchanged).

## Material
Rec: 3 mm (0.118") clear polycarbonate, stock Voron spec. One 24x48 in (610x1219) sheet makes both doors (2x266.5 = 533 < 610).
- Local: Home Depot POLYMERSHAPES 24x48x0.118 PC, $49.93 (12-02).
- SendCutSend quote 12-02 (template rectangle 10.492x23.740 in, R0.118 corners = door_266.5x603_R3.dxf; clear PC, CNC routed, may leave tab nubs): 3.0 mm qty 2 = $43.38/ea = $86.76; 4.5 mm qty 2 = $57.75/ea = $115.50. Arrives as soon as Sat Dec 5. Shipping/tax at checkout not seen. No order placed.
- SendCutSend clear ACRYLIC 3.0 mm qty 2 = $26.88/ea = $53.76 (12-02 17:10Z), same ETA. Acrylic ~33% stiffer than PC (E 3.2 vs 2.4 GPa), clearer, more scratch resistant, but brittle (crack risk on impact/edges); fine at chamber temps.
- TAP Plastics cut-to-size: acrylic + PC 1/8, cut +-1/32, ships 1-2 days; calculator showed 'from $15' but wouldn't compute in browser. eStreet/Interstate: custom size by email quote.
- the builder's 2.2 mm sheets (~2/3 machine width, taller than machine): 1 door per sheet. ~39% as stiff as 3 mm (t^3). Use as test/backup.

## Cut plan (table saw)
1. Leave protective film on. Fine blade (60-80T, TCG or plastics blade), steady medium feed, support full sheet.
2. Rip 2 strips 266.5 wide (cut ~1 over, sand to size), crosscut to 603.
3. Deburr edges: scraper or 220 then 400 sand. Optional corner radius R3-5 (sander).
4. Check both doors same size +-0.5 and square (diagonals equal).
No drilling: stock R2 hinges and handles attach with VHB.

## Assembly
- Hardware already printed (tracker 11-27): 6x door_hinge, 2x handle_a, 2x handle_b, 2x latch. Magnets 3x6: 2 per latch + 1 per handle = 8.
- Hinges screw to frame (or buffer inserts) at X -68/472, Z -25/256.9/539. Latches at X 202, Z -48/562.
- Clean PC with IPA, VHB hinges/handles, press 30 s, 24 h cure before heavy use.
- Seal test: 1.5 mm foam on buffer/frame face where the door closes; check magnets still latch. If not, thinner foam or skip.

## Swing
Rack layout v6: Voron at LEFT end, Qidi ~65+ mm to the right. Left door ~90 deg (rack upright at left front). Right door ~90 deg before Qidi front. 90 deg = full opening for dock access. Verify once on shelf.
