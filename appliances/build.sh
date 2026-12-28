#!/usr/bin/env bash
# Чертежи шкафов под конкретную технику: ./build.sh [папка результата]
set -euo pipefail
cd "$(dirname "$0")"; SRC=$PWD
OUT=$(mkdir -p "${1:-../results/3_appliances}" && cd "${1:-../results/3_appliances}" && pwd); CHROME=${CHROME:-google-chrome}
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT; cd "$TMP"; export PYTHONDONTWRITEBYTECODE=1
for s in hood_elica_lane hood_electrolux_lfg525k dishwasher_bosch dishwasher_plinth; do python3 "$SRC/$s.py"; done
"$CHROME" --headless --no-sandbox --disable-gpu --force-device-scale-factor=1.5 --window-size=1500,800 --screenshot=posudomoyka_uzel_cokolya.png "file://$TMP/posudomoyka_uzel_cokolya.html" >/dev/null 2>&1
rm posudomoyka_uzel_cokolya.html
for f in *.html; do "$CHROME" --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf="${f%.html}.pdf" "file://$TMP/$f" >/dev/null 2>&1; done
mv *.pdf *.png *.dxf "$OUT/"; ls "$OUT"
