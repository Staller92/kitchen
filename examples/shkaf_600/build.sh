#!/usr/bin/env bash
# Проверка, DXF, список деталей и .project для ViyarPro. Результат в out/
set -euo pipefail
cd "$(dirname "$0")"; ROOT=$(cd ../../src && pwd); HERE=$PWD
# наша model.py должна найтись раньше, чем src/model.py
export PYTHONPATH=$HERE:$ROOT PYTHONDONTWRITEBYTECODE=1 PYTHONSAFEPATH=1
rm -rf out; mkdir out; cd out
python3 "$ROOT/check.py"
python3 "$ROOT/dxf.py" dxf_all
python3 "$ROOT/pack.py" shkaf_600 'Szafka 600 / Шкаф 600'
python3 "$ROOT/giblab.py" shkaf_600.project
