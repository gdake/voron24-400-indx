# Firmware flashing checklist: Octopus Pro H723, INDX head, Beacon RevH

Task A6 of the Voron 2.4 400 + Bondtech INDX build. Written 2026-11-24.

Firmware is **Kalico** on all three boards. Every command below runs over SSH on the Pi 5. Each step ends with **Expect:**, which is what you should see before moving on. If you see something else, stop and send it to me rather than pushing on.

**Checked against:** Kalico `122c70c` (2026-11-23), Katapult `3b973a4`, beacon_klipper `3ccd2e6`, INDX wiki `566e4d1`, BTT Octopus Pro repo `60a01f4`. I built both Kalico firmwares (Octopus and INDX) from that Kalico commit in the cloud, and both compiled cleanly. Nothing has been flashed to real hardware yet.

**Decided (the builder, 2026-11-24):** Octopus first flash by **SD card, no Katapult**. The Octopus is new out of the box, so BTT's stock bootloader should be present. DFU is kept only as the fallback Route B.

---

## Stage 0: Before you start

| # | Step | Expect |
|---|---|---|
| 0.1 | Pi is set up per A5: Kalico in `~/klipper`, Python env in `~/klippy-env`, beacon_klipper cloned and installed in `~/beacon_klipper`. | `ls ~/klipper ~/klippy-env ~/beacon_klipper` lists all three folders. |
| 0.2 | Install the flashing tools. Kalico's Debian install script does not add `dfu-util`, and both the INDX and the Beacon flash through it. The C++ library is needed because the INDX firmware has C++ parts. `sudo apt update && sudo apt install -y dfu-util libstdc++-arm-none-eabi-newlib` | Both packages install, or apt says they are already the newest version. `dfu-util --version` prints a version. |
| 0.3 | Stop Kalico so it does not hold the serial ports: `sudo systemctl stop klipper` | `systemctl is-active klipper` prints `inactive`. |
| 0.4 | Power for flashing: only the **LRS-350-24** (24V logic) and the **RS-25-5** (Pi) on. Keep the **LOP-600-54 off**, and the bed SSR / mains bed heater disconnected. Motors don't need to move to flash, and it removes the risk of the 54V rail or a heater turning on while a board sits in a bootloader. | Octopus power LED on, Pi booted. No 54V present. |
| 0.5 | Octopus **VUSB jumper (MCU power from USB-C) OFF**, since the board is powered from 24V. That jumper is only for bench flashing with no 24V input (manual §4.4). | Jumper not fitted. |

---

## Stage 1: Octopus Pro v1.1 (STM32H723)

### 1A. Build

| # | Step | Expect |
|---|---|---|
| 1.1 | `cd ~/klipper && make clean && make menuconfig` | Kalico's blue menuconfig screen opens. |
| 1.2 | Set exactly this, and leave everything else at its default:<br>`[*] Enable extra low-level configuration options`<br>`Micro-controller Architecture (STMicroelectronics STM32)`<br>`Processor model (STM32H723)`<br>`Bootloader offset (128KiB bootloader)`<br>`Clock Reference (25 MHz crystal)`<br>`Communication interface (USB (on PA11/PA12))`<br>Press `Q`, then `Y` to save. | The "USB ids" submenu shows `0x1d50` / `0x614e` and "USB serial number from CHIPID" ticked. Leave them alone. |
| 1.3 | `make` | Ends with `Creating bin file out/klipper.bin`. My test build was 43,244 bytes, so expect roughly 40–50 KB. |

There's a shortcut if you'd rather skip menuconfig: copy `octopus-pro-h723-kalico.config` from this folder to the Pi and run `make clean && KCONFIG_CONFIG=~/octopus-pro-h723-kalico.config make`. It's the same settings, and it's the file I test-built.

### 1B. Flash: Route A, SD card (recommended for the first flash)

This uses BTT's own bootloader, which the 128KiB offset is built around. It needs no jumpers and never puts the board into DFU mode.

| # | Step | Expect |
|---|---|---|
| 1.4 | Copy `~/klipper/out/klipper.bin` to your PC (WinSCP, or `scp` from PowerShell). | File copied. |
| 1.5 | Format a microSD card as FAT32. Use 32 GB or smaller. BTT recommends the SD Association formatter. Copy the file onto it and **rename it to `firmware.bin`** (the bootloader ignores any other name). | Only `firmware.bin` on the card. |
| 1.6 | Power off, insert the card into the Octopus slot, power on (or press reset). Wait about 30 s. | Board boots normally. |
| 1.7 | Power off and check the card on your PC. | The file has been renamed to **`FIRMWARE.CUR`**, which confirms the flash. If it's still `firmware.bin`, the bootloader didn't take it: see Troubleshooting. |
| 1.8 | Power on with the USB-C cable from the Octopus to the Pi. Run `lsusb` and `ls /dev/serial/by-id/` | `lsusb` shows a line with ID `1d50:614e`. `by-id` shows **`usb-Klipper_stm32h723xx_<serial>-if00`**. |
| 1.9 | Write the full by-id path down. A7 and G6 need it for `[mcu]` `serial:`. | Path saved. |

You can leave the SD card in the slot. Later updates can use it (see 1D).

### 1C. Flash: Route B, DFU (fallback only, if Route A fails)

| # | Step | Expect |
|---|---|---|
| B1 | Stage 0.4 matters most here. BTT says v1.1 fixed the v1.0 problem of the hotend output switching on in DFU, and Kalico's docs still say to disconnect heaters before DFU. | Heaters disconnected, LOP off. |
| B2 | Fit the **BOOT0 jumper**, then press **RESET**. | `lsusb` shows `0483:df11 STMicroelectronics STM Device in DFU Mode`. |
| B3 | `cd ~/klipper && make flash FLASH_DEVICE=0483:df11` | dfu-util runs at address `0x8020000` and prints **`File downloaded successfully`**. A trailing `Error during download get_status` line after that is harmless. |
| B4 | **Remove the BOOT0 jumper**, then press RESET. | Same result as 1.8: `usb-Klipper_stm32h723xx_<serial>-if00`. |

About BTT's warning that "DFU overwrites the bootloader": that only happens if you write at `0x08000000`. Kalico's `make flash` writes at `0x08020000` because of the 128KiB setting, so BTT's SD bootloader stays in place.

### 1D. Later Octopus updates (after Kalico updates)

There are two options. Neither needs jumpers. Stop Kalico first.

- **SD card, remote (recommended):** `cd ~/klipper && make clean && make menuconfig` (the settings are saved), `make`, then
  `./scripts/flash-sdcard.sh /dev/serial/by-id/usb-Klipper_stm32h723xx_<serial>-if00 btt-octopus-pro-h723-v1.1`
  This needs a card in the slot. **Expect:** the script reports the upload and that the board restarted (`btt-octopus-pro-h723-v1.1` is a board Kalico knows; it skips the verify step on this board).
- **DFU, remote:** `make flash FLASH_DEVICE=/dev/serial/by-id/usb-Klipper_stm32h723xx_<serial>-if00`. Kalico reboots the H723 into its built-in DFU mode by itself and writes at `0x8020000`. It briefly puts the board in DFU, so the same heater caution applies. **Expect:** `File downloaded successfully`.

---

## Stage 2: INDX Smart Head (SAME51, USB via Link Board)

| # | Step | Expect |
|---|---|---|
| 2.1 | Set the **communication switch to USB on both** the INDX MCU PCB (inside the head) **and** the Link Board. If they don't match, nothing connects. | Both on USB. |
| 2.2 | INDX Link cable fully seated at both ends. Head fed with **24V only**. Link Board USB to the Pi, with the total USB run 2 m or less. | Head VIN LED (blue) and 3V3 LED (green) on. |
| 2.3 | Check whether the board is already in its bootloader: `lsusb -d 04d8:e483 -v 2>/dev/null \| grep -E "iManufacturer\|iProduct"` | Bootloader mode shows **`INDX Toolboard Bootloader`** / Bondtech AB. A board with no firmware, which is likely when new, may already be in this mode. Signs of that: the heatsink fan runs nonstop, and the front LEDs blink blue in DFU. |
| 2.4 | If 2.3 shows nothing, or shows product `INDX` (firmware already on it): power the head off, **fit the CAN RESET jumper** on the INDX MCU PCB, power on, and repeat 2.3. | `INDX Toolboard Bootloader` shown. Note that `lsusb \| grep 04d8:e483` alone can't tell the two states apart: Kalico's INDX firmware uses the **same 04d8:e483 ID**, so read the product name. |
| 2.5 | Build. This copies Bondtech's config first: I found that building straight from `board_configs/bondtech_indx_usb.config` rewrites that file, which would show Kalico as modified in Moonraker's update manager. The settings are identical to the wiki's.<br>`cd ~/klipper`<br>`cp board_configs/bondtech_indx_usb.config /tmp/indx.config`<br>`make clean KCONFIG_CONFIG=/tmp/indx.config`<br>`KCONFIG_CONFIG=/tmp/indx.config make` | No `make menuconfig` needed. Ends with `Creating bin file out/klipper.bin`. My test build was 53,404 bytes. |
| 2.6 | Flash: `KCONFIG_CONFIG=/tmp/indx.config make flash FLASH_DEVICE=04d8:e483` | It runs `sudo dfu-util -d ,04d8:e483 -D out/klipper.bin`, and ends with **`Download done`** / **`File downloaded successfully`**. Kalico patches the image CRC for the INDX bootloader before upload; that step is automatic. |
| 2.7 | Power the head off, **remove the CAN RESET jumper** if you fitted it, and power it back on. | Front LEDs stop blinking blue. |
| 2.8 | `ls /dev/serial/by-id/` | A new entry **`usb-Bondtech_INDX_<serial>-if00`**. Write it down for `[mcu indxmcu]` `serial:` (A8). |
| 2.9 | `git -C ~/klipper status --short` | Prints nothing, so Kalico is still clean. |

If the head's red STATUS LED shows a slow/fast blink code at boot, look it up in the INDX wiki "Startup error codes" table. The wiki says to reflash on a failed-flash code.

---

## Stage 3: Beacon RevH firmware

The Beacon has no build step. The firmware ships inside beacon_klipper (`firmware/revh.dfu`), and its updater calls dfu-util for you.

| # | Step | Expect |
|---|---|---|
| 3.1 | Beacon USB connected. `ls /dev/serial/by-id/ \| grep Beacon` | **`usb-Beacon_Beacon_RevH_<serial>-if00`**. Write it down for `[beacon]` `serial:` (A7). |
| 3.2 | Check the version: `~/klippy-env/bin/python ~/beacon_klipper/update_firmware.py check /dev/serial/by-id/usb-Beacon_Beacon_RevH_<serial>-if00` | **Silent = up to date.** If it's out of date, it prints `Outdated Beacon firmware version x.y.z, current version is 2.1.0` (2.1.0 is what beacon_klipper `3ccd2e6` bundles). |
| 3.3 | Update (safe to run either way): `~/klippy-env/bin/python ~/beacon_klipper/update_firmware.py update all` | Either `Beacon '<serial>' is already flashed with the current firmware version '2.1.0'. Skipping.` or a dfu-util run ending in `Download done.` |
| 3.4 | Repeat 3.1, then 3.2. | Same by-id path, and 3.2 is silent. |

From then on, any time Moonraker updates beacon_klipper, re-run 3.3 (Beacon's docs say so). Running `~/beacon_klipper/install.sh` does the same thing, because it calls `update all` at the end.

The updater identifies Beacons by product name, so it won't touch the INDX board even though both use Microchip's `04d8` vendor ID.

---

## Stage 4: Wrap-up

| # | Step | Expect |
|---|---|---|
| 4.1 | `ls -l /dev/serial/by-id/` | Exactly three entries: `usb-Klipper_stm32h723xx_…`, `usb-Bondtech_INDX_…`, `usb-Beacon_Beacon_RevH_…`. |
| 4.2 | Send me (or the A7 thread) the three paths. They go into `printer.cfg` and the INDX config. | Paths recorded (G6). |
| 4.3 | `sudo systemctl start klipper` | Kalico starts. Until A7's printer.cfg exists it will complain about the config. That's expected at this point and not a flashing problem. |
| 4.4 | Restore the bench state from 0.4 only when commissioning (A10) says to. | n/a |

---

## When to reflash

- **After every Kalico update:** rebuild and reflash **both** the Octopus (1D) and the INDX head (2.3–2.8). Kalico tells you when the host and MCU firmware don't match.
- **After every beacon_klipper update:** run 3.3.

## Troubleshooting

| Symptom | Likely cause and what to do |
|---|---|
| SD card file still named `firmware.bin` after power-up | The card isn't FAT32, the name is wrong, or the BTT bootloader is missing. Try another card of 32 GB or less, formatted FAT32. If it still fails, do Route B. |
| Flashed fine but no `usb-Klipper_stm32h723xx` appears | Check the USB-C cable carries data. If DFU was used, check that BOOT0 came off. If the board never ran BTT's bootloader, a 128KiB-offset build won't boot: **tell me before changing anything**. The fix is either restoring BTT's bootloader (linked from the Octopus Pro repo README) or rebuilding with "No bootloader", and which one depends on what's on your board. |
| `make flash` says `Error running dfu-util` / `No DFU capable USB device available` | The board isn't in its bootloader. For the Octopus, repeat B2. For the INDX, repeat 2.3–2.4. Check that `dfu-util` is installed (0.2). |
| INDX build fails on `<optional>` / `<numbers>` | The C++ library is missing. Redo 0.2. |
| `usb-Bondtech_INDX` missing after flash | Check both switches are on USB (2.1), the Link cable is seated, and the CAN RESET jumper is removed. See the wiki section "`indxmcu` not connecting". |

## Why no Katapult (decided 2026-11-24)

- The Octopus talks to the Pi over **USB**, not CAN. Over USB, Kalico can already put the H723 into its built-in DFU mode and flash it remotely (1D). Katapult's main payoff is CAN-connected boards, and the INDX isn't on CAN either.
- Installing Katapult on the Octopus **replaces BTT's SD-card bootloader**, and the first install needs DFU at `0x08000000`. You'd lose the SD route and take on a bricking risk for very little benefit.
- The INDX has Bondtech's own bootloader and doesn't take Katapult. The Beacon has its own as well.

If this changes later (for example, CAN toolboards), Katapult can be added then: build settings (STM32H723, 128KiB application offset, 25 MHz, USB PA11/PA12) plus a one-time DFU install.

## Sources

- INDX wiki, "Flash the Bondtech INDX PCB" and "`indxmcu` not connecting": `build-docs/02-Bondtech-INDX/Official-INDX-wiki-repo/README.md`
- Kalico INDX page: `build-docs/02-Bondtech-INDX/Kalico-INDX-doc.md`. Kalico `board_configs/bondtech_indx_usb.config`, `scripts/flash_usb.py` and `scripts/spi_flash/board_defs.py` were read from the Kalico source at `122c70c`.
- Octopus Pro manual, §4.4 and the SD card / DFU notes: `build-docs/05-BTT-Octopus-Pro/BTT_Octopus_pro_EN.pdf`. Board sample config header (H723, 128KiB, 25 MHz): `generic-bigtreetech-octopus-pro-v1.1.cfg`
- Kalico DFU warning: `build-docs/06-Klipper-Pi5-host-CAN/Kalico-docs/Bootloader_Entry.md`. SD updates: `Kalico-docs/SDCard_Updates.md`. dfu-util `get_status` note: `Esoterical-CANBus-guide/mainboard_flashing.md`
- Beacon: `build-docs/07-Beacon-probe/beacon_klipper/update_firmware.py`, `install.sh`; `Beacon-docs-site-2026-11-24/contact.md` §5.1
