#!/usr/bin/env bash
# A5 step 1: base system prep for the Voron 2.4 400 + INDX host (Raspberry Pi 5).
# Run on the Pi, as your normal user (not root), after first boot and SSH login.
#
#   bash 01-base-system.sh             # normal run
#   bash 01-base-system.sh --5a-supply # ALSO lift the Pi 5 USB current limit
#
# --5a-supply: only use this once A4/the builder confirm how the Mean Well RS-25-5 (5V 5A)
# feeds the Pi. It sets usb_max_current_enable=1 in config.txt and
# PSU_MAX_CURRENT=5000 in the bootloader EEPROM, which tells the Pi 5 it may give
# USB devices the full 1.6 A instead of 600 mA. Do NOT use it on a weaker supply.
set -euo pipefail

FIVE_AMP=0
for arg in "$@"; do
  case "$arg" in
    --5a-supply) FIVE_AMP=1 ;;
    *) echo "Unknown option: $arg"; exit 1 ;;
  esac
done

if [[ $EUID -eq 0 ]]; then
  echo "Run this as your normal user (e.g. pi), not with sudo. It calls sudo itself."
  exit 1
fi

model=$(tr -d '\0' </proc/device-tree/model 2>/dev/null || echo unknown)
echo "Host: $model"
if [[ "$model" != *"Raspberry Pi 5"* ]]; then
  read -rp "This script expects a Raspberry Pi 5. Continue anyway? [y/N] " a
  [[ "${a:-n}" == [yY]* ]] || exit 1
fi

echo "== Updating the OS (this can take a while) =="
sudo apt-get update
sudo DEBIAN_FRONTEND=noninteractive apt-get -y full-upgrade

echo "== Installing base packages =="
sudo apt-get install -y git curl wget unzip usbutils htop \
  python3-venv python3-dev build-essential libopenblas-dev
# libatlas-base-dev was dropped from newer Debian releases; install only if it exists.
if apt-cache show libatlas-base-dev >/dev/null 2>&1; then
  sudo apt-get install -y libatlas-base-dev
fi

echo "== Removing packages known to grab printer USB serial ports =="
for pkg in modemmanager brltty; do
  if dpkg -s "$pkg" >/dev/null 2>&1; then
    sudo apt-get purge -y "$pkg"
  fi
done

echo "== User groups for serial, display and touch access =="
sudo usermod -aG dialout,tty,video,input,render "$USER"

echo "== WiFi power saving off (only affects WiFi connections, if any) =="
if command -v nmcli >/dev/null 2>&1; then
  nmcli -t -f NAME,TYPE connection show | awk -F: '$2=="802-11-wireless"{print $1}' |
  while IFS= read -r con; do
    echo "  powersave off for: $con"
    sudo nmcli connection modify "$con" 802-11-wireless.powersave 2
  done
fi

if [[ $FIVE_AMP -eq 1 ]]; then
  CFG=/boot/firmware/config.txt
  echo "== 5A supply: config.txt and EEPROM =="
  sudo cp -n "$CFG" "$CFG.a5-backup"
  if ! grep -q '^usb_max_current_enable=1' "$CFG"; then
    printf '\n# A5 (voron400): RS-25-5 supplies 5A, allow full USB current\n[all]\nusb_max_current_enable=1\n' | sudo tee -a "$CFG" >/dev/null
  fi
  tmp=$(mktemp)
  sudo rpi-eeprom-config >"$tmp"
  if grep -q '^PSU_MAX_CURRENT=' "$tmp"; then
    sed -i 's/^PSU_MAX_CURRENT=.*/PSU_MAX_CURRENT=5000/' "$tmp"
  else
    echo 'PSU_MAX_CURRENT=5000' >>"$tmp"
  fi
  sudo rpi-eeprom-config --apply "$tmp"
  rm -f "$tmp"
fi

echo
echo "Done. Reboot now so the upgrade and group changes take effect:  sudo reboot"
