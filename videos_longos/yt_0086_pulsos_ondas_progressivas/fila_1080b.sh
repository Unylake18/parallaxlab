#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 FPS3D=30
for L in PB1 PB3; do
  for k in 1 2 3; do
    uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1
    if grep -q "^\[render\] $L" rl1080_$L.txt; then break; fi
    sleep 90
  done
  echo "F1080 $(tail -n 1 rl1080_$L.txt)" >> fila_log.txt
done
echo "F1080b terminou" >> fila_log.txt
