# Pi 5 host setup: Kalico, Moonraker, Mainsail, Crowsnest, KlipperScreen

Task A5 of the Voron 2.4 400 + Bondtech INDX build. Written 2026-11-24.
Build plan: (private build plan)

All of the builder's setup answers are filled in (2026-11-24). Remaining
placeholders belong to other tasks (serial IDs after A6 flashing).
Scripts are in `scripts/`, config snippets in `config/`. Copy the
whole `A5` folder to the Pi (for example with WinSCP, or `scp -r`) into
`~/A5` before step 3.

Firmware flashing (Octopus, INDX head, Beacon) is A6. printer.cfg is A7/A8.
This doc stops at "the host is ready and can see the boards".

---

## What gets installed, and why

| Piece | Source | Notes |
|---|---|---|
| Raspberry Pi OS Lite 64-bit | Raspberry Pi Imager | No desktop. Kalico's docs warn desktop images can interfere with printer boards. the builder confirmed: fresh Lite image + KIAUH. |
| KIAUH | github.com/dw-0/kiauh | Installer menu. Script 02 sets it to install Kalico instead of mainline Klipper. |
| Kalico | github.com/KalicoCrew/kalico, branch `main` | INDX host module and INDX head firmware are **built in**. Nothing extra to install for INDX on the host. |
| Moonraker + Mainsail | via KIAUH | Web UI at `http://voron400.local` |
| Crowsnest | via KIAUH | the builder wants a USB webcam (model TBD) |
| KlipperScreen | via KIAUH | For the 7" HDMI touch screen |
| beacon_klipper | github.com/beacon3d/beacon_klipper | Not part of Kalico, installed by script 03 |
| INDX macros | github.com/BondtechAB/INDX `macros/` | Copied to `config/indx/` by script 03 |
| klipper_tmc_autotune | github.com/andrewmcgr/klipper_tmc_autotune | Optional, only if A9 uses it |

---

## Step 1: Prepare the boot drive (on the builder's Windows PC)

1. Install **Raspberry Pi Imager** from raspberrypi.com/software.
2. Device: **Raspberry Pi 5**.
3. OS: **Raspberry Pi OS (other) → Raspberry Pi OS Lite (64-bit)**.
   - If KIAUH or any add-on later complains about the OS version, re-image
     with **Raspberry Pi OS (Legacy, 64-bit) Lite** instead. That's the
     older Debian base that every Klipper tool has been tested on longest.
4. Storage: the **microSD card** (the builder confirmed). Use a 32 GB or larger
   A1/A2-rated card from a known brand; cheap cards are the usual cause of a
   Klipper host corrupting itself.
5. **Edit settings** (OS customisation), when Imager asks:
   - Hostname: `voron400` (the builder confirmed).
   - Username `pi` (the builder confirmed) and a password of the builder's choosing. Keep
     the password even with SSH keys: `sudo` asks for it. The INDX wiki assumes `pi`.
   - Wireless LAN: **WiFi** (the builder confirmed). Enter the network name and
     password, and set your WiFi country. Script 01 turns WiFi power
     saving off, which avoids Mainsail dropouts.
   - Locale: the builder's time zone and keyboard layout.
   - Services tab: **Enable SSH → Allow public-key authentication only**, and
     paste the builder's public key(s) into the box, one per line (each line starts
     with `ssh-ed25519` or `ssh-rsa`). Imager writes them to
     `/home/pi/.ssh/authorized_keys` on the card, so the first login needs no
     password. Key for this build (the builder, 2026-11-24), also in `config/authorized_keys`:
     ```
     ssh-ed25519 AAAA...your-public-key... you@example.com
     ```
     - Imager has a button to fill in the key from `<your folder>`
       if one exists on the PC you're imaging from.
     - Adding a key later, from each PC: `type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh pi@voron400.local "mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys"`
       (PowerShell; needs a working login first).
6. Write the image, put the drive in the Pi.

## Step 2: First boot and SSH in

1. Plug in the 7" screen on **HDMI0** (the
   micro-HDMI port next to the USB-C power port). Power the Pi.
2. Wait about 2 minutes. On the PC, open Windows Terminal and run
   `ssh pi@voron400.local`. With the key in place it logs straight in. (PuTTY
   needs the key converted to .ppk with PuTTYgen; Windows' built-in `ssh` uses
   `~/.ssh` keys directly.)
   - If `.local` doesn't resolve, find the Pi's IP in the router's device list.
3. Expected: a `pi@voron400:~ $` prompt.

## Step 3: Base system (script 01)

```bash
cd ~/A5/scripts
bash 01-base-system.sh --5a-supply
sudo reboot
```

What it does: full OS upgrade, build tools and `libopenblas-dev` (for input
shaper maths), removes ModemManager/brltty if present (they grab USB serial
ports), adds `pi` to the `dialout`, `tty`, `video`, `input` and `render`
groups, and turns WiFi power saving off.

**Pi 5 power and USB current (`--5a-supply`).** Per A4's wiring plan
(`build/A4/wiring-plan.md` §6), the Pi 5 is fed 5V from the RS-25-5 through
its GPIO 5V pins. Fed that way it can't negotiate 5A and caps its USB ports at
600 mA total. `--5a-supply` adds `usb_max_current_enable=1` to
`/boot/firmware/config.txt` and sets `PSU_MAX_CURRENT=5000` in the bootloader
EEPROM, so the ports get the full 1.6 A. Set the RS-25-5 trimpot for about
5.1V at the Pi's pins under load (A4). If the Pi is ever moved to a weaker
supply, undo both settings.

Expected after reboot: `groups` lists `dialout`. `vcgencmd get_throttled`
prints `throttled=0x0` (anything else means under-voltage or heat).

Fit the Pi 5 Active Cooler or a fan: the electronics bay gets warm.

## Step 4: Install Kalico and the rest with KIAUH (script 02 + menu)

```bash
bash ~/A5/scripts/02-prep-kiauh-kalico.sh
~/kiauh/kiauh.sh
```

Script 02 downloads KIAUH and puts `https://github.com/KalicoCrew/kalico, main`
first in `~/kiauh/kiauh.cfg`, so "Install Klipper" installs Kalico.

In the KIAUH menu, choose **1) Install**, then install in this order:

1. **Klipper**: one instance, Python 3. Check the header says the source repo
   is `KalicoCrew/kalico`. If it still shows Klipper3d, go to
   **[S] Settings → Switch Klipper source repository** and pick Kalico.
2. **Moonraker**: one instance. Accept the optional speedups.
3. **Mainsail**: accept adding it to Moonraker's update manager. Say yes to the
   recommended macros (mainsail.cfg) if offered.
4. **Crowsnest**: for the USB webcam.
5. **KlipperScreen**: choose the **Xserver** backend (simplest for touch
   rotation and calibration). Accept the update manager entry.

Quit KIAUH. Expected:

```bash
systemctl is-active klipper moonraker KlipperScreen   # all "active"
git -C ~/klipper remote get-url origin                 # .../KalicoCrew/kalico...
```

Open `http://voron400.local` from the PC. Mainsail loads. Kalico will say it
has no printer.cfg or can't reach the MCU. That's expected until A6/A7.

Kalico's own docs (`build-docs/06-.../Kalico-docs/Migrating_from_Klipper.md`)
cover the manual alternative: `git clone https://github.com/KalicoCrew/kalico.git ~/klipper`
then `~/klipper/scripts/install-debian.sh`. Only use it if KIAUH fails.

## Step 5: Beacon, INDX macros, autotune (script 03)

```bash
bash ~/A5/scripts/03-addons-beacon-indx.sh             # add --autotune if A9 wants it
```

- **Beacon:** clones `~/beacon_klipper` and runs Beacon's own `install.sh`.
  First run installs numpy and scipy into `~/klippy-env` and takes 10+ minutes.
  At the end it tries a Beacon firmware update, which only does anything if
  the Beacon is plugged in (A6 covers Beacon firmware).
- **INDX:** clones Bondtech's repo to `~/INDX` and copies `indx.cfg`,
  `indx-tc-macros.cfg`, `indx-cal.cfg` and `homing.cfg` into
  `~/printer_data/config/indx/`. They're copies, not links, because
  `indx.cfg` (tool count, dock positions) and `homing.cfg` (merged with
  sensorless homing) get edited. A8 will replace these with the drafted versions.
- **autotune** (`--autotune`): links into Kalico's `klippy/plugins` folder,
  so Kalico updates aren't blocked by a "dirty" repo.

## Step 6: Moonraker update manager

1. In Mainsail: **Machine → moonraker.conf**.
2. Paste the sections from `config/moonraker-update-manager.conf` at the end.
   Skip any section that's already there (KIAUH writes mainsail, crowsnest and
   KlipperScreen). Duplicates stop Moonraker from starting.
3. Save & restart.

Expected: **Machine → Update Manager** lists klipper, moonraker, mainsail,
beacon, indx, KlipperScreen (plus crowsnest / klipper_tmc_autotune if
installed). Klipper shows "Unofficial remote url": that is normal for Kalico.

Kalico channel: `stable` follows Kalico's monthly release tags. Switch to
`dev` only if an INDX fix lands on main that you need before the next release.

## Step 7: USB layout, serial IDs and udev

No custom udev rules are needed. Every board gets a stable name under
`/dev/serial/by-id/` and printer.cfg uses that path.

Expected names (exact serial part differs per board):

| Device | `/dev/serial/by-id/...` | Where it shows up |
|---|---|---|
| Octopus Pro v1.1 H723 (Kalico) | `usb-Klipper_stm32h723xx_<serial>-if00` | After A6 flashes it |
| INDX Smart Head (via Link Board) | `usb-Bondtech_INDX_<serial>-if00` | After A6 flashes it. In bootloader it's `lsusb` ID `04d8:e483`, no serial entry |
| Beacon RevH | `usb-Beacon_Beacon_RevH_<serial>-if00` (check) | As soon as it's plugged in |

Run any time to list them and print ready-to-paste `serial:` lines:

```bash
bash ~/A5/scripts/04-check-usb.sh
```

Paste the results into `config/printer-cfg-host-snippets.cfg` (or straight
into printer.cfg once A7 has drafted it). A7 asks the builder for these (task G6).

**Port plan for the Pi 5's four USB ports** (A4 wiring plan §6):

| Pi 5 port | Device |
|---|---|
| USB 2 (black) | Octopus Pro |
| USB 2 (black) | INDX Link Board (USB-C on the Link Board) |
| USB 3 (blue) | USB webcam |
| USB 3 (blue) | Touch screen TOUCH port |

- **Beacon goes on the INDX head's own USB port** (the builder's planned direction,
  not final until tested). It then reaches the Pi through the Link Board and
  still shows up as its own `/dev/serial/by-id/usb-Beacon_...` device.
- If Beacon has to fall back to its own cable to the Pi, a powered USB hub is
  needed for the fifth device.
- The INDX limit is **2 m total**: Pi → Link Board cable plus Link Board →
  head cable. Use a real data cable from a decent brand.
- **Checks for Beacon on the INDX head's USB port:**
  - The head's USB connector labels DP+ and DP− the wrong way round (INDX
    wiki, "USB data pins are swapped"). Wire by function, not silkscreen.
  - The Beacon's traffic would share the Link Board's 12 Mbps Full Speed
    link with the INDX head. Whether that has enough headroom during fast
    scan meshes and accelerometer runs is unverified. Test: run
    `BED_MESH_CALIBRATE` and `TEST_RESONANCES` with Beacon as accel and
    watch `klippy.log` for "Timer too close" or lost-communication errors.
  - It still shows up as its own `/dev/serial/by-id/usb-Beacon_...` device,
    so the config only changes the cable, not the serial path pattern.
  - Beacon's quick start warns its sensor-end connector must not be
    hot-plugged; with this layout, power down before touching the head cable.
  - A custom short cable is needed (Beacon's cable to the head's 5-pin USB).
- Octopus Pro: leave its USB-power jumper off, so the board runs from 24V and
  doesn't back-feed the Pi (A4 confirms).

## Step 8: 7" HDMI touch screen and KlipperScreen

**Screen: ZC070I-C** (from the builder's photos of the box label and board, 2026-11-23).
Generic 7" 1024x600 IPS, 5-point capacitive touch over USB, sold as
"driver free" for Raspberry Pi (Shenzhen Maitell). Board uses a Realtek
RTD2660 HDMI controller. Connectors along one edge: **full-size HDMI**,
micro-USB **TOUCH**, micro-USB **POWER**, and an ON/OFF slide switch. Four
corner mounting tabs (a mount goes on the print list, A1).

Connections (A4 wiring plan §6). Mount: bottom front, in the front skirt.

| From | To | Cable |
|---|---|---|
| Pi 5 **HDMI0** (micro-HDMI, next to USB-C power) | Screen HDMI (full-size) | micro-HDMI to HDMI (the builder has one), 1.5 m or less |
| Pi 5 USB 3 port | Screen **TOUCH** | USB-A to micro-USB **data** cable (charge-only won't carry touch), 1.5 m or less |
| RS-25-5 terminals | Screen **POWER** | micro-USB power pigtail (A4) |

Screen power comes from the RS-25-5, not the Pi, so the backlight stays off the
Pi's USB budget. Measure the screen's current at first power-up (A4 asks for
it; the label doesn't give it). Leave the board's ON/OFF switch on;
KlipperScreen's screen timeout turns the display off when idle.

1. **Check the screen is detected** (KlipperScreen should already show on it):
   ```bash
   cat /sys/class/drm/card*-HDMI-A-1/status    # "connected"
   cat /sys/class/drm/card*-HDMI-A-1/modes     # first line = what the Pi picked
   ```
2. **Wrong or no picture** (cheap panels with bad EDID): force the mode by
   adding to the **end of the single line** in `/boot/firmware/cmdline.txt`:
   ```
   video=HDMI-A-1:1024x600M@60
   ```
   (1024x600 is this panel's native resolution.) On the Pi 5, the old `hdmi_cvt` /
   `hdmi_mode` lines in config.txt are ignored, so use `video=` instead.
   Back up first: `sudo cp /boot/firmware/cmdline.txt /boot/firmware/cmdline.txt.bak`.
3. **Touch works?** Tap a KlipperScreen button. To see the touch device:
   `sudo apt install -y libinput-tools && sudo libinput list-devices | grep -A3 -i touch`.
4. **Rotation** (only if the screen is mounted portrait or upside down):
   - Screen: rotate at the X server level. Get the output name with
     `DISPLAY=:0 xrandr | grep connected` (usually `HDMI-1` or `HDMI-A-1`),
     then create `/etc/X11/xorg.conf.d/90-monitor.conf`
     (`sudo mkdir -p /etc/X11/xorg.conf.d` first):
     ```
     Section "Monitor"
         Identifier "HDMI-1"            # the name xrandr printed
         Option "Rotate" "inverted"     # or "left" / "right"
     EndSection
     ```
   - Touch, to match (`/etc/X11/xorg.conf.d/99-touch.conf`):
     ```
     Section "InputClass"
         Identifier "touch rotation"
         MatchIsTouchscreen "on"
         # inverted: -1 0 1 0 -1 1 0 0 1 | left: 0 -1 1 1 0 0 0 0 1 | right: 0 1 0 -1 0 1 0 0 1
         Option "CalibrationMatrix" "-1 0 1 0 -1 1 0 0 1"
     EndSection
     ```
   - `sudo systemctl restart KlipperScreen`.
5. **Touch is offset or scaled wrong** even unrotated (uncommon on these
   USB-HID panels): post the output of `sudo libinput list-devices` and a
   description of where taps land, and the matrix can be worked out from that.
6. **Screen blanking:** KlipperScreen's own menu (Settings → Screen DPMS /
   timeout) controls this. Leave it on, so the panel isn't lit 24/7.

## Step 9: USB webcam with Crowsnest

Camera: **Logitech C920 or C930e** for now (the builder, 2026-11-24; he has several
and may swap). Both are standard USB UVC webcams that output MJPEG up to
1920x1080 at 30 fps, so they work with Crowsnest on a Pi 5 with no driver.

1. Plug the camera into a blue USB 3 port (port plan, Step 7).
2. Find its stable path and check its modes:
   ```bash
   ls /dev/v4l/by-id/                       # e.g. usb-046d_HD_Pro_Webcam_C920_<serial>-video-index0
   v4l2-ctl --list-formats-ext -d /dev/v4l/by-id/<that name>   # look for MJPG 1280x720 / 1920x1080
   v4l2-ctl -L -d /dev/v4l/by-id/<that name>                   # control names, e.g. focus
   ```
   If `v4l2-ctl` is missing: `sudo apt install -y v4l-utils`.
3. Edit `~/printer_data/config/crowsnest.conf` (Mainsail → Machine), `[cam 1]`:
   ```ini
   [cam 1]
   mode: ustreamer                      # Pi 5 has no hardware H.264 encoder; MJPEG passthrough
   enable_rtsp: false
   port: 8080
   device: /dev/v4l/by-id/usb-046d_..._<serial>-video-index0   # from step 2
   resolution: 1280x720                 # 1920x1080 also works; 720p is lighter on WiFi
   max_fps: 15
   # Autofocus hunts on the C920/C930e. Lock it once the camera is mounted.
   # Use the control names step 2 printed (newer kernels: focus_automatic_continuous,
   # older: focus_auto). Tune focus_absolute (0-255, steps of 5) until the bed is sharp.
   v4l2ctl: focus_automatic_continuous=0,focus_absolute=30
   ```
4. `sudo systemctl restart crowsnest`, then check `~/printer_data/logs/crowsnest.log`
   for errors.
5. Mainsail: **Settings → Webcams → add**. Stream URL `/webcam/?action=stream`,
   snapshot URL `/webcam/?action=snapshot`, service "MJPEG-Streamer".

Expected: live image in Mainsail. Swapping to another of the builder's cameras only
means changing `device:` (and the focus line if it has no autofocus).

## Step 10: Host checks before A6 (flashing)

| Check | Command / where | Pass |
|---|---|---|
| Kalico installed | `git -C ~/klipper remote get-url origin` | `KalicoCrew/kalico` |
| INDX build config present | `ls ~/klipper/board_configs/bondtech_indx_usb.config` | file exists |
| Services up | `systemctl is-active klipper moonraker KlipperScreen` | all `active` |
| Mainsail | `http://voron400.local` | loads |
| Update manager | Mainsail → Machine | all entries listed, none red |
| Beacon module | `ls -l ~/klipper/klippy/extras/beacon.py` | symlink to `~/beacon_klipper/beacon.py` |
| INDX macros | `ls ~/printer_data/config/indx/` | four .cfg files |
| Power/thermal | `vcgencmd get_throttled` | `throttled=0x0` |
| KlipperScreen | on the 7" screen | shows, touch responds |
| USB | `bash ~/A5/scripts/04-check-usb.sh` | Beacon found now; Octopus and INDX after A6 |

Then hand over to A6 (firmware flashing). A6 builds the INDX head firmware
from this Kalico tree with
`KCONFIG_CONFIG=board_configs/bondtech_indx_usb.config make`.

---

## Sources

- Kalico install and migration: `build-docs/06-Klipper-Pi5-host-CAN/Kalico-docs/Installation.md`, `Migrating_from_Klipper.md`, `Kalico_Additions.md` (plugins)
- Kalico INDX page: `build-docs/02-Bondtech-INDX/Kalico-INDX-doc.md`
- INDX wiki: `build-docs/02-Bondtech-INDX/Official-INDX-wiki-repo/README.md` (Software Requirements, Link Board, Flash, INDX macro files, Required Klipper sections, Beacon co-existence)
- Beacon quick start and update manager entry: `build-docs/07-Beacon-probe/Beacon-docs-site-2026-11-24/quickstart.md`, `beacon_klipper/install.sh`
- tmc autotune install: `build-docs/06-Klipper-Pi5-host-CAN/klipper_tmc_autotune/README.md`, `install.sh`
- Input shaper packages: `Kalico-docs/Measuring_Resonances.md`
- KIAUH custom repository config: `default.kiauh.cfg` in github.com/dw-0/kiauh (checked 2026-11-24)
- Moonraker update manager: Moonraker `docs/configuration.md` and `git_deploy.py` (unofficial remote is reported as an anomaly, not a blocker)
