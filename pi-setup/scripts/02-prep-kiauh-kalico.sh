#!/usr/bin/env bash
# A5 step 2: download KIAUH and point it at Kalico, so its "Install Klipper"
# option installs Kalico directly. Run as your normal user (not root).
# Afterwards run ./kiauh/kiauh.sh and follow the menu steps in pi5-host-setup.md.
set -euo pipefail

KALICO_REPO="https://github.com/KalicoCrew/kalico"
KALICO_BRANCH="main"   # Kalico's stable branch. "bleeding-edge-v2" is the experimental one.

if [[ $EUID -eq 0 ]]; then
  echo "Run as your normal user, not root."; exit 1
fi

cd "$HOME"
if [[ ! -d kiauh ]]; then
  git clone https://github.com/dw-0/kiauh.git
fi

cd kiauh
if [[ ! -f kiauh.cfg ]]; then
  cp default.kiauh.cfg kiauh.cfg
fi

# Put Kalico first in the [klipper] repositories list (first entry = KIAUH default).
python3 - "$KALICO_REPO, $KALICO_BRANCH" <<'PY'
import sys, pathlib
entry = sys.argv[1]
p = pathlib.Path("kiauh.cfg")
lines = p.read_text().splitlines()
if any("KalicoCrew/kalico" in l for l in lines):
    print("kiauh.cfg already lists Kalico, leaving it alone.")
    sys.exit(0)
section = None
for i, line in enumerate(lines):
    s = line.strip()
    if s.startswith("[") and s.endswith("]"):
        section = s
    elif section == "[klipper]" and s.startswith("repositories:"):
        lines.insert(i + 1, "    " + entry)
        p.write_text("\n".join(lines) + "\n")
        print("Added Kalico as the default Klipper source in kiauh.cfg.")
        break
else:
    sys.exit("Could not find 'repositories:' under [klipper] in kiauh.cfg. "
             "Edit it by hand: add '    " + entry + "' as the first entry.")
PY

echo
echo "Next: run  ~/kiauh/kiauh.sh  and install, in this order:"
echo "  Klipper (will be Kalico), Moonraker, Mainsail, Crowsnest (only if you want a webcam), KlipperScreen"
