#!/usr/bin/env bash
# A5 step 4: list printer USB devices and print the serial: lines for printer.cfg.
# Safe to run any time; it only reads. Run with boards powered and plugged in.
set -uo pipefail

echo "== lsusb =="
lsusb
echo

declare -A want=(
  ["Octopus Pro (Kalico on STM32H723)"]="stm32h723"
  ["INDX Smart Head"]="Bondtech_INDX"
  ["Beacon RevH"]="Beacon"
)

echo "== /dev/serial/by-id =="
if ! ls /dev/serial/by-id/ >/dev/null 2>&1; then
  echo "No serial devices found. Check power, USB cables (data, not charge-only) and that each board is flashed."
else
  ls -1 /dev/serial/by-id/
fi
echo

for name in "${!want[@]}"; do
  pat=${want[$name]}
  hit=$(ls /dev/serial/by-id/ 2>/dev/null | grep -i "$pat" | head -n1)
  if [[ -n "$hit" ]]; then
    echo "[found]   $name"
    echo "          serial: /dev/serial/by-id/$hit"
  else
    echo "[missing] $name  (looking for '*$pat*')"
  fi
done
echo

# Bootloader / DFU states that show up during flashing (A6)
lsusb | grep -qi '04d8:e483' && echo "INDX is in its BOOTLOADER (04d8:e483). Flash it before Kalico can connect."
lsusb | grep -qi '0483:df11' && echo "An STM32 is in DFU mode (0483:df11), e.g. the Octopus during flashing."
lsusb | grep -qi '1d50:6177' && echo "A Katapult bootloader device (1d50:6177) is present."
exit 0
