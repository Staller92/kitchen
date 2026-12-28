#!/usr/bin/env bash
# Собрать всё: проверка, DXF, список деталей, файл для ViyarPro, альбомы и сборочный лист.
# ./build.sh [папка результата]     нужны python3, ezdxf, google-chrome (или CHROME=...), шрифт Inter
set -euo pipefail
cd "$(dirname "$0")"
SRC=$PWD; OUT=$(mkdir -p "${1:-../results/2_production}" && cd "${1:-../results/2_production}" && pwd)
CHROME=${CHROME:-google-chrome}; export PYTHONPATH=$SRC PYTHONDONTWRITEBYTECODE=1
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT; cd "$TMP"
python3 "$SRC/check.py"
python3 "$SRC/dxf.py" dxf_all
HINGE=hettich python3 "$SRC/dxf.py" dxf_hettich x
python3 "$SRC/pack.py" Kuhnya_3655 'KUCHNIA 3655 / КУХНЯ 3655'
python3 "$SRC/giblab.py" VP_kuchnia_3655.project
python3 "$SRC/album.py" ru Kuhnya_3655_chertezhi
python3 "$SRC/album.py" pl Kuchnia_3655_rysunki
python3 "$SRC/album.py" ru Kuhnya_3655_sborochnyi big
python3 "$SRC/album.py" pl Kuchnia_3655_zlozeniowy big
for f in *.html; do
  "$CHROME" --headless --no-sandbox --disable-gpu --no-pdf-header-footer --print-to-pdf="${f%.html}.pdf" "file://$TMP/$f" >/dev/null 2>&1
done
mv *.pdf *.zip *.csv *.project "$OUT/"
ls -la "$OUT"
