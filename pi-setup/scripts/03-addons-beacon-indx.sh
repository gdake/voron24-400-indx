#!/usr/bin/env bash
# A5 step 3: host add-ons on top of Kalico.
#   - Beacon: beacon_klipper module (Kalico does not include it).
#   - INDX: Kalico already contains INDX support. This only fetches Bondtech's
#     macro files (indx.cfg, indx-tc-macros.cfg, indx-cal.cfg, homing.cfg)
#     into ~/printer_data/config/indx/ as a starting point.
#   - Optional: klipper_tmc_autotune (pass --autotune) if A9 decides to use it.
# Run as your normal user after KIAUH has installed Kalico and Moonraker.
set -euo pipefail

AUTOTUNE=0
for arg in "$@"; do
  case "$arg" in
    --autotune) AUTOTUNE=1 ;;
    *) echo "Unknown option: $arg"; exit 1 ;;
  esac
done

[[ $EUID -ne 0 ]] || { echo "Run as your normal user, not root."; exit 1; }
[[ -d "$HOME/klipper" && -d "$HOME/klippy-env" ]] || { echo "Kalico not found at ~/klipper. Run KIAUH first."; exit 1; }

if ! git -C "$HOME/klipper" remote get-url origin | grep -qi kalico; then
  echo "WARNING: ~/klipper does not look like Kalico (origin: $(git -C "$HOME/klipper" remote get-url origin))."
  read -rp "Continue anyway? [y/N] " a; [[ "${a:-n}" == [yY]* ]] || exit 1
fi

CFGDIR="$HOME/printer_data/config"
mkdir -p "$CFGDIR"

echo "== Beacon =="
# Beacon's install.sh links beacon.py into Kalico, installs numpy/scipy into
# klippy-env (10+ minutes on first run), then checks the Beacon's firmware.
# The firmware step only does something if the Beacon is plugged in.
[[ -d "$HOME/beacon_klipper" ]] || git clone https://github.com/beacon3d/beacon_klipper.git "$HOME/beacon_klipper"
"$HOME/beacon_klipper/install.sh"

echo "== INDX macro files =="
[[ -d "$HOME/INDX" ]] || git clone https://github.com/BondtechAB/INDX.git "$HOME/INDX"
mkdir -p "$CFGDIR/indx"
for f in indx.cfg indx-tc-macros.cfg indx-cal.cfg homing.cfg; do
  if [[ -e "$CFGDIR/indx/$f" ]]; then
    echo "  keeping existing $CFGDIR/indx/$f"
  else
    cp "$HOME/INDX/macros/$f" "$CFGDIR/indx/$f"
    echo "  copied $f"
  fi
done
# These are copies, not links, on purpose: indx.cfg and homing.cfg get edited
# (A8 merges sensorless homing into homing.cfg). When Moonraker reports an
# INDX update, diff ~/INDX/macros against config/indx before copying anything.

if [[ $AUTOTUNE -eq 1 ]]; then
  echo "== klipper_tmc_autotune =="
  [[ -d "$HOME/klipper_tmc_autotune" ]] || git clone https://github.com/andrewmcgr/klipper_tmc_autotune.git "$HOME/klipper_tmc_autotune"
  # Its installer detects Kalico's klippy/plugins folder by itself.
  bash "$HOME/klipper_tmc_autotune/install.sh"
fi

echo
echo "Done. Now add the update_manager sections from config/moonraker-update-manager.conf"
echo "to ~/printer_data/config/moonraker.conf, then: sudo systemctl restart moonraker"
