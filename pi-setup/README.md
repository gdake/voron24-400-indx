# A5: Pi 5 host setup (Kalico)

Start with **pi5-host-setup.md**. It walks from imaging the drive to a host
that runs Kalico, Moonraker, Mainsail and KlipperScreen and can see the boards.
Nothing here has been run on the builder's Pi yet.

| File | What it is | Status |
|---|---|---|
| `pi5-host-setup.md` | Step-by-step guide, steps 1–10, with pass checks | Final |
| `scripts/01-base-system.sh` | OS upgrade, packages, groups, WiFi power save off; `--5a-supply` lifts the Pi 5 USB current limit | Final. Run with `--5a-supply` (Pi fed from RS-25-5 via GPIO, per A4) |
| `scripts/02-prep-kiauh-kalico.sh` | Downloads KIAUH and sets Kalico as its Klipper source | Final (tested against KIAUH's current default.kiauh.cfg) |
| `scripts/03-addons-beacon-indx.sh` | Beacon module, INDX macro copies, optional tmc autotune | Final |
| `scripts/04-check-usb.sh` | Read-only check that lists boards and prints `serial:` lines | Final |
| `config/moonraker-update-manager.conf` | update_manager sections for Kalico, Beacon, INDX, plus optional ones | Final |
| `config/authorized_keys` | the builder's SSH public key for the Imager step | Final |
| `config/printer-cfg-host-snippets.cfg` | `[mcu]`, `[mcu indxmcu]`, `[beacon]`, INDX includes | Placeholder serials, filled after A6 flashes (G6) |

## the builder's answers

Answered 2026-11-23/24: fresh Pi OS Lite 64-bit + KIAUH, SD card, WiFi, USB
webcam (Logitech C920 or C930e), explore Beacon on the INDX head's USB port.

Nothing open. Hostname `voron400` and user `pi` confirmed 2026-11-24.

## Hand-offs

- **A4 (settled):** Pi 5 fed from RS-25-5 via GPIO, so `--5a-supply`; screen
  POWER from RS-25-5; Pi USB = Octopus, Link Board, touch, webcam; Beacon on
  the INDX head's USB port (fallback: own cable + powered hub).
- **A6:** INDX head firmware builds from this Kalico tree
  (`board_configs/bondtech_indx_usb.config`). Beacon's installer also runs
  a firmware check.
- **A7/A8:** `config/printer-cfg-host-snippets.cfg`. The INDX macros land in
  `~/printer_data/config/indx/` as copies for A8 to replace.
- **A9:** whether to install klipper_tmc_autotune (`03 ... --autotune`).
